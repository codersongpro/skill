#!/usr/bin/env python3
"""자리배치·모둠 편성: 조건을 지키는 배치를 여러 번 시도해 위반이 가장 적은 안을 고른다.

사용 예:
  python seats.py 명렬.csv --rows 5 --cols 6 --pair                       # 짝 자리 (2명씩 붙은 책상)
  python seats.py 명렬.csv --rows 5 --cols 6 --pair --mix --apart 3-7 --apart 5-12 --history 지난자리.csv
  python seats.py 명렬.csv --groups 6                                       # 모둠 6개 (인원 자동 균등)
  python seats.py 명렬.csv --groups 6 --balance 수준 --out 모둠.xlsx --save-history 이번.csv

명렬 열: 번호(필수), 이름, 성별(남/여), 앞자리(예/빈칸), 키(cm), 수준(상/중/하 등 균형 맞출 열), 결석·전출(예=제외)
--apart  A-B : 두 학생을 짝·앞뒤·옆자리(또는 같은 모둠)에 두지 않는다. 여러 번 쓸 수 있다.
--history    : 지난 배치 파일(번호, 짝 또는 모둠). 지난번 짝·모둠원과 다시 만나지 않게 한다.
이름은 기본으로 가려서(번호만) 출력한다. 화면 확인용으로만 --show-names.
"""
import argparse, csv, io, random, sys
from itertools import combinations
from pathlib import Path


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_rows(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    elif p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽지 못합니다. .xlsx 로 다시 저장해 주세요.")
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(r)]
    hi = next((i for i, r in enumerate(rows[:10]) if "번호" in r), None)
    if hi is None:
        sys.exit(f"오류: {p.name} 에 '번호' 열이 필요합니다.")
    h = rows[hi]
    return [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def yes(v):
    return str(v).strip() in ("예", "y", "Y", "yes", "O", "o", "1", "✓", "v", "V", "true", "TRUE")


def load_students(path):
    out = []
    for r in read_rows(path):
        n = r.get("번호", "").strip()
        if not n or yes(r.get("결석·전출", "")) or yes(r.get("제외", "")):
            continue
        g = r.get("성별", "").strip()[:1]
        try:
            h = float(r.get("키", "") or 0)
        except ValueError:
            h = 0
        out.append({"no": n, "name": r.get("이름", "").strip(), "sex": g if g in ("남", "여") else "",
                    "front": yes(r.get("앞자리", "")), "height": h, "raw": r})
    if len(out) < 2:
        sys.exit("오류: 학생이 2명 이상 필요합니다.")
    return out


def load_history(path):
    """지난 배치 → 다시 만나면 안 되는 쌍 집합. 열: 번호 + (짝 | 모둠 | 자리)."""
    if not path:
        return set()
    rows = read_rows(path)
    pairs = set()
    if rows and "짝" in rows[0]:
        for r in rows:
            if r["번호"] and r["짝"]:
                pairs.add(frozenset((r["번호"].strip(), r["짝"].strip())))
    elif rows and "모둠" in rows[0]:
        by = {}
        for r in rows:
            by.setdefault(r["모둠"].strip(), []).append(r["번호"].strip())
        for m in by.values():
            pairs |= {frozenset(p) for p in combinations(m, 2)}
    else:
        sys.exit("오류: 지난 배치 파일에 '짝' 또는 '모둠' 열이 필요합니다.")
    return pairs


def label(s, show):
    return f"{s['no']} {s['name']}" if show and s["name"] else f"{s['no']}번"


# ── 짝 자리 ──
def seat_layout(rows, cols, pair):
    """자리 목록 [(행, 열)] 과 짝 관계. 1행이 칠판 쪽(앞)."""
    seats = [(r, c) for r in range(rows) for c in range(cols)]
    partner = {}
    if pair:
        for r in range(rows):
            for c in range(0, cols - 1, 2):
                partner[(r, c)], partner[(r, c + 1)] = (r, c + 1), (r, c)
    return seats, partner


def neighbors(a, b, partner):
    (r1, c1), (r2, c2) = a, b
    if partner.get(a) == b:
        return True
    return (r1 == r2 and abs(c1 - c2) == 1) or (c1 == c2 and abs(r1 - r2) == 1)


def seat_cost(assign, a):
    """assign: {자리: 학생}. 위반 점수와 위반 목록."""
    cost, issues = 0, []
    pos = {s["no"]: seat for seat, s in assign.items()}
    for x, y in a.apart:
        if x in pos and y in pos and neighbors(pos[x], pos[y], a.partner):
            cost += 100; issues.append(f"{x}·{y}번이 붙어 앉음")
    for seat, s in assign.items():
        if s["front"] and seat[0] >= a.front_rows:
            cost += 50; issues.append(f"{s['no']}번 앞자리 필요")
        mate = assign.get(a.partner.get(seat))
        if mate and seat < a.partner[seat]:
            pair = frozenset((s["no"], mate["no"]))
            if pair in a.past:
                cost += 30; issues.append(f"{s['no']}·{mate['no']}번 지난번과 같은 짝")
            if a.mix and s["sex"] and mate["sex"] and s["sex"] == mate["sex"]:
                cost += 5
        # 키: 바로 뒤 학생보다 10cm 넘게 크면 감점(뒤 학생 시야)
        back = assign.get((seat[0] + 1, seat[1]))
        if back and s["height"] and back["height"] and s["height"] - back["height"] > 10:
            cost += 2
    return cost, issues


def solve_seats(st, a):
    seats, a.partner = seat_layout(a.rows, a.cols, a.pair)
    if len(st) > len(seats):
        sys.exit(f"오류: 학생 {len(st)}명인데 자리는 {len(seats)}개입니다. --rows·--cols 를 늘려 주세요.")
    # 빈자리는 뒤쪽 끝부터 남긴다
    used = sorted(seats, key=lambda s: (s[0], s[1]))[:len(st)]
    rng = random.Random(a.seed)
    best = None
    for _ in range(a.tries):
        order = st[:]
        rng.shuffle(order)
        order.sort(key=lambda s: (not s["front"], s["height"] if a.by_height else 0))
        assign = dict(zip(used, order))
        cost, _ = seat_cost(assign, a)
        for _ in range(400):  # 두 자리를 바꿔 보며 좋아지면 유지
            p, q = rng.sample(used, 2)
            assign[p], assign[q] = assign[q], assign[p]
            c2, _ = seat_cost(assign, a)
            if c2 <= cost:
                cost = c2
            else:
                assign[p], assign[q] = assign[q], assign[p]
        if best is None or cost < best[0]:
            best = (cost, dict(assign))
        if cost == 0:
            break
    return best[1]


# ── 모둠 ──
def group_cost(groups, a, bal_col):
    cost, issues = 0, []
    where = {s["no"]: i for i, g in enumerate(groups) for s in g}
    for x, y in a.apart:
        if x in where and y in where and where[x] == where[y]:
            cost += 100; issues.append(f"{x}·{y}번이 같은 모둠")
    for i, g in enumerate(groups):
        nos = [s["no"] for s in g]
        for p in combinations(nos, 2):
            if frozenset(p) in a.past:
                cost += 10; issues.append(f"{p[0]}·{p[1]}번 지난번에도 같은 모둠")
        if a.mix:
            m = sum(s["sex"] == "남" for s in g); f = sum(s["sex"] == "여" for s in g)
            cost += 3 * abs(m - f) if m + f == len(g) else 0
        if bal_col:
            vals = [s["raw"].get(bal_col, "") for s in g]
            cost += 4 * (len(vals) - len(set(vals)))  # 같은 수준이 몰리면 감점
    return cost, issues


def solve_groups(st, a, bal_col):
    k = a.groups
    if k < 2 or k > len(st):
        sys.exit("오류: 모둠 수는 2 이상, 학생 수 이하여야 합니다.")
    rng = random.Random(a.seed)
    best = None
    for _ in range(a.tries):
        order = st[:]
        rng.shuffle(order)
        groups = [order[i::k] for i in range(k)]
        cost, _ = group_cost(groups, a, bal_col)
        for _ in range(600):
            i, j = rng.sample(range(k), 2)
            x, y = rng.randrange(len(groups[i])), rng.randrange(len(groups[j]))
            groups[i][x], groups[j][y] = groups[j][y], groups[i][x]
            c2, _ = group_cost(groups, a, bal_col)
            if c2 <= cost:
                cost = c2
            else:
                groups[i][x], groups[j][y] = groups[j][y], groups[i][x]
        if best is None or cost < best[0]:
            best = (cost, [g[:] for g in groups])
        if cost == 0:
            break
    return best[1]


def main():
    ap = argparse.ArgumentParser(description="자리배치·모둠 편성")
    ap.add_argument("file")
    ap.add_argument("--rows", type=int, default=5)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--pair", action="store_true", help="2명씩 붙은 짝 책상")
    ap.add_argument("--groups", type=int, help="모둠 수 (지정하면 모둠 편성)")
    ap.add_argument("--mix", action="store_true", help="짝·모둠 성별 섞기")
    ap.add_argument("--balance", help="모둠마다 고르게 나눌 열 이름 (예: 수준)")
    ap.add_argument("--apart", action="append", default=[], help="떨어뜨릴 두 학생 번호 '3-7'")
    ap.add_argument("--front-rows", type=int, default=2, help="앞자리 필요 학생을 둘 앞쪽 줄 수")
    ap.add_argument("--by-height", action="store_true", help="키 작은 학생부터 앞에서 채우기")
    ap.add_argument("--history", help="지난 배치 파일 (같은 짝·모둠 피하기)")
    ap.add_argument("--seed", type=int, help="같은 결과를 다시 얻을 때 쓰는 숫자")
    ap.add_argument("--tries", type=int, default=60)
    ap.add_argument("--show-names", action="store_true")
    ap.add_argument("--out", help="엑셀로 저장")
    ap.add_argument("--save-history", help="이번 배치를 다음에 쓸 기록 파일(csv)로 저장")
    a = ap.parse_args()

    st = load_students(a.file)
    nos = {s["no"] for s in st}
    raw, a.apart = a.apart, []
    for p in raw:
        x, _, y = p.partition("-")
        if x.strip() not in nos or y.strip() not in nos:
            print(f"※ --apart {p}: 명렬에 없는 번호라 건너뜀")
            continue
        a.apart.append((x.strip(), y.strip()))
    a.past = load_history(a.history)
    if a.seed is None:
        a.seed = random.randrange(10000)
    by = {s["no"]: s for s in st}
    history_rows, grid_rows = [], []

    if a.groups:
        bal = a.balance if a.balance and a.balance in st[0]["raw"] else None
        if a.balance and not bal:
            print(f"※ '{a.balance}' 열이 없어 균형 맞추기를 건너뜀")
        groups = solve_groups(st, a, bal)
        cost, issues = group_cost(groups, a, bal)
        print(f"# 모둠 편성 ({len(st)}명 · {a.groups}모둠 · 재현 번호 {a.seed})\n")
        print("| 모둠 | 구성원 | 인원 | 남/여 |" + (f" {bal} |" if bal else ""))
        print("|---|---|---:|---|" + ("---|" if bal else ""))
        for i, g in enumerate(groups, 1):
            m = sum(s["sex"] == "남" for s in g); f = sum(s["sex"] == "여" for s in g)
            extra = f" {', '.join(s['raw'].get(bal, '') for s in g)} |" if bal else ""
            print(f"| {i}모둠 | {', '.join(label(s, a.show_names) for s in g)} | {len(g)} | {m}/{f} |{extra}")
            history_rows += [{"번호": s["no"], "모둠": i} for s in g]
            grid_rows.append([f"{i}모둠"] + [label(s, a.show_names) for s in g])
    else:
        assign = solve_seats(st, a)
        cost, issues = seat_cost(assign, a)
        print(f"# 자리배치 ({len(st)}명 · {a.rows}줄×{a.cols}칸{' · 짝 책상' if a.pair else ''} · 재현 번호 {a.seed})\n")
        print("교탁·칠판 쪽이 위입니다.\n")
        head = "| 줄 | " + " | ".join(f"{c + 1}" for c in range(a.cols)) + " |"
        print("| | " + " | ".join(["**칠판**" if c == a.cols // 2 else "" for c in range(a.cols)]) + " |")
        print("|---|" + "---|" * a.cols)
        for r in range(a.rows):
            cells = []
            for c in range(a.cols):
                s = assign.get((r, c))
                cells.append(label(s, a.show_names) if s else "·")
            print(f"| {r + 1}줄 | " + " | ".join(cells) + " |")
            grid_rows.append(cells)
        for seat, s in assign.items():
            mate = assign.get(a.partner.get(seat))
            history_rows.append({"번호": s["no"], "짝": mate["no"] if mate else "", "자리": f"{seat[0] + 1}-{seat[1] + 1}"})
        _ = head

    print("\n## 조건 확인\n")
    checks = []
    if a.apart:
        bad = [i for i in issues if "붙어" in i or "같은 모둠" in i and "지난번" not in i]
        checks.append(f"- 떨어뜨리기 {len(a.apart)}쌍: " + ("모두 지킴" if not bad else "지키지 못함 → " + ", ".join(bad)))
    fr = [s for s in st if s["front"]]
    if fr and not a.groups:
        bad = [i for i in issues if "앞자리" in i]
        checks.append(f"- 앞자리 필요 {len(fr)}명: " + ("모두 앞 {0}줄 안".format(a.front_rows) if not bad else ", ".join(bad)))
    if a.past:
        bad = [i for i in issues if "지난번" in i]
        checks.append("- 지난번과 겹침: " + ("없음" if not bad else ", ".join(bad)))
    if a.mix:
        checks.append("- 성별 섞기: 가능한 범위에서 반영 (인원 차이가 있으면 일부 같은 성별)")
    print("\n".join(checks) if checks else "- 지정한 조건 없음 (무작위 배치)")
    if cost >= 100:
        print("\n⚠ 꼭 지켜야 할 조건을 모두 지키지 못했습니다. 자리 수·모둠 수를 바꾸거나 조건을 줄여 다시 돌려 주세요.")
    print(f"\n같은 배치를 다시 만들려면 `--seed {a.seed}` 를 붙입니다. 마음에 들지 않으면 숫자 없이 다시 돌리면 됩니다.")

    if a.save_history:
        keys = list(history_rows[0].keys())
        with open(a.save_history, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(history_rows)
        print(f"기록 저장: {a.save_history} (다음 배치 때 --history 로 넣기)")
    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Border, Font, Side
        wb = Workbook(); ws = wb.active; ws.title = "모둠" if a.groups else "자리"
        thin = Side(style="thin", color="999999")
        ws.append(["칠판 쪽" if not a.groups else "모둠 편성"])
        ws["A1"].font = Font(bold=True, size=14)
        for row in grid_rows:
            ws.append(row)
        for row in ws.iter_rows(min_row=2):
            for c in row:
                c.alignment = Alignment(horizontal="center", vertical="center")
                c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
                c.font = Font(size=14)
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 14
        for r in range(2, ws.max_row + 1):
            ws.row_dimensions[r].height = 36
        wb.save(a.out)
        print(f"엑셀 저장: {a.out}")


if __name__ == "__main__":
    main()
