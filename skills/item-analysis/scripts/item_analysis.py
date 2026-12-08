#!/usr/bin/env python3
"""문항 분석기: 학생 응답표로 문항별 정답률·변별도·선택지 분포·정답 키 오류 의심을 계산한다.

사용 예:
  python item_analysis.py 응답.xlsx --key "3,1,4,2,5,2,3,1,4,2"
  python item_analysis.py 응답.csv                      # '정답' 행이 표 안에 있을 때
  python item_analysis.py 응답.csv --key-file 정답.csv --points "1:2,5:3" --out 분석.xlsx
  python item_analysis.py 채점.csv --scored               # 이미 O/X·1/0으로 채점된 표

입력: 한 행 = 한 학생. 번호·이름 열 + 문항 열(1, 2, 문1, Q1 …). 칸에는 고른 선택지 번호(①도 가능).
  - 이름 칸이 '정답'인 행이 있으면 그 행을 정답 키로 쓴다.
  - 복수 정답 문항은 키를 '2/4' 처럼 쓴다.
지표:
  - 정답률 p (난이도): 0.3 미만 어려움, 0.9 초과 쉬움
  - 변별도 D: 상위 27% 정답률 - 하위 27% 정답률. 0.2 미만 낮음, 0 미만이면 정답 키·문항 오류 의심
  - 점이연 상관 r: 문항 정답 여부와 (해당 문항 제외) 총점의 상관
필요: Python 3.8+, xlsx 입출력에는 openpyxl.
"""
import argparse, csv, io, math, re, statistics, sys
from pathlib import Path

NAME_ALIASES = ("이름", "성명", "학생명", "학생", "name", "Name")
ID_ALIASES = ("번호", "출석번호", "학번", "no", "No", "NO")
CIRCLED = {"①": "1", "②": "2", "③": "3", "④": "4", "⑤": "5", "⑥": "6"}


def read_table(path, sheet=None):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit("오류: .xls(구버전 엑셀)은 읽을 수 없습니다. .xlsx 또는 CSV UTF-8로 다시 저장해 주세요.")
    if ext in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        raw = p.read_bytes()
        for enc in ("utf-8-sig", "cp949"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        else:
            sys.exit("오류: 파일 인코딩을 알 수 없습니다. CSV UTF-8로 저장해 주세요.")
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(text))]
    rows = [r for r in rows if any(c for c in r)]
    if not rows:
        sys.exit("오류: 표가 비어 있습니다.")
    width = max(len(r) for r in rows)
    need = max(2, math.ceil(width / 2))
    hi = next((i for i, r in enumerate(rows) if sum(1 for c in r if c) >= need), 0)
    header = [h or f"열{j + 1}" for j, h in enumerate(rows[hi] + [""] * (width - len(rows[hi])))]
    return header, [dict(zip(header, r + [""] * (width - len(r)))) for r in rows[hi + 1:]]


def norm(v):
    s = str(v).strip()
    for k, d in CIRCLED.items():
        s = s.replace(k, d)
    if re.fullmatch(r"\d+\.0", s):
        s = s[:-2]
    return s


def find_col(header, aliases):
    return next((h for h in header if h.strip() in aliases), None)


def is_item_col(h):
    return bool(re.fullmatch(r"(문항?|Q|q|문제)?\s*\d+(번)?", h.strip()))


def item_label(h):
    m = re.search(r"\d+", h)
    return m.group() if m else h


def pearson(x, y):
    if len(x) < 3:
        return None
    mx, my = statistics.mean(x), statistics.mean(y)
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0 or sy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def f2(x):
    return "-" if x is None else f"{x:.2f}"


def main():
    ap = argparse.ArgumentParser(description="문항 분석기")
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--key", help="정답 키 '3,1,4,2,...' (문항 순서대로)")
    ap.add_argument("--key-file", help="정답 키 파일: 문항,정답 두 열")
    ap.add_argument("--items", help="문항 열 지정(쉼표). 생략하면 '1','문1','Q1' 같은 열 자동 선택")
    ap.add_argument("--points", help="문항별 배점 '1:2,5:3' (생략한 문항은 1점)")
    ap.add_argument("--scored", action="store_true", help="이미 채점된 표(O/X, 1/0)")
    ap.add_argument("--group", type=float, default=27, help="상·하위 집단 비율(%%)")
    ap.add_argument("--out", help="결과 저장(.xlsx 또는 .csv)")
    a = ap.parse_args()

    header, rows = read_table(a.file, a.sheet)
    name_col = find_col(header, NAME_ALIASES)
    id_col = find_col(header, ID_ALIASES)
    items = [c.strip() for c in a.items.split(",")] if a.items else [h for h in header if is_item_col(h) and h not in (id_col,)]
    if not items:
        sys.exit(f"오류: 문항 열을 찾지 못했습니다. --items 로 지정해 주세요. 열: {header}")

    key = {}
    key_row = None
    for r in rows:
        tag = (r.get(name_col, "") if name_col else "") + (r.get(id_col, "") if id_col else "")
        if "정답" in tag:
            key_row = r
    if key_row:
        rows = [r for r in rows if r is not key_row]
        key = {it: norm(key_row[it]) for it in items}
    if a.key:
        parts = [norm(x) for x in a.key.split(",")]
        if len(parts) != len(items):
            sys.exit(f"오류: 정답 {len(parts)}개, 문항 {len(items)}개로 개수가 다릅니다.")
        key = dict(zip(items, parts))
    if a.key_file:
        kh, kr = read_table(a.key_file)
        lab = {item_label(it): it for it in items}
        for r in kr:
            vals = list(r.values())
            it = lab.get(item_label(vals[0]))
            if it:
                key[it] = norm(vals[1])
    if not a.scored and not key:
        sys.exit("오류: 정답 키가 없습니다. --key, --key-file 을 주거나 표에 '정답' 행을 넣어 주세요. 채점된 표면 --scored.")
    if not a.scored:
        nokey = [it for it in items if not key.get(it)]
        if nokey:
            sys.exit(f"오류: 정답이 비어 있는 문항: {nokey}")

    points = {it: 1.0 for it in items}
    if a.points:
        lab = {item_label(it): it for it in items}
        for part in a.points.split(","):
            k, v = part.split(":")
            if item_label(k) not in lab:
                sys.exit(f"오류: 배점의 문항 '{k}' 가 없습니다.")
            points[lab[item_label(k)]] = float(v)

    def correct(it, resp):
        resp = norm(resp)
        if a.scored:
            return 1 if resp.upper() in ("O", "1", "○", "TRUE", "정답") else 0
        return 1 if resp and resp in key[it].split("/") else 0

    studs = []
    for i, r in enumerate(rows, 1):
        resp = {it: norm(r[it]) for it in items}
        if not any(resp.values()):
            continue
        cor = {it: correct(it, resp[it]) for it in items}
        studs.append({"번호": r[id_col] if id_col else str(i), "응답": resp, "정오": cor,
                      "점수": sum(points[it] for it in items if cor[it]), "무응답": [it for it in items if not resp[it]]})
    n = len(studs)
    if n < 5:
        sys.exit("오류: 학생이 5명 미만이라 문항 분석이 의미가 없습니다.")

    ordered = sorted(studs, key=lambda s: -s["점수"])
    g = max(1, round(n * a.group / 100))
    upper, lower = ordered[:g], ordered[-g:]
    total = sum(points.values())
    scores = [s["점수"] for s in studs]

    res = []
    for it in items:
        cs = [s["정오"][it] for s in studs]
        p = sum(cs) / n
        d = sum(s["정오"][it] for s in upper) / g - sum(s["정오"][it] for s in lower) / g
        r = pearson(cs, [s["점수"] - points[it] * s["정오"][it] for s in studs])
        dist = {}
        for s in studs:
            dist[s["응답"][it] or "무응답"] = dist.get(s["응답"][it] or "무응답", 0) + 1
        wrong = {k: v for k, v in dist.items() if not a.scored and k not in key[it].split("/") and k != "무응답"}
        top_wrong = max(wrong, key=wrong.get) if wrong else None
        flags = []
        if p < 0.3:
            flags.append("어려움")
        if p > 0.9:
            flags.append("쉬움")
        if d < 0:
            flags.append("변별도 음수: 정답 키·문항 오류 확인")
        elif d < 0.2:
            flags.append("변별도 낮음")
        if top_wrong and wrong[top_wrong] > sum(cs):
            flags.append(f"오답 {top_wrong}번이 정답보다 많음")
        if top_wrong and not a.scored:
            upper_wrong = sum(1 for s in upper if s["응답"][it] == top_wrong)
            if upper_wrong >= max(2, g * 0.3):
                flags.append(f"상위권도 {top_wrong}번 선택({upper_wrong}명)")
        res.append({"문항": item_label(it), "정답": "" if a.scored else key[it], "배점": points[it], "정답률": p, "변별도": d,
                    "점이연": r, "분포": dict(sorted(dist.items())), "매력오답": top_wrong, "확인": ", ".join(flags)})

    # 신뢰도 KR-20(배점 무관, 정오 기준)
    k = len(items)
    var = statistics.pvariance([sum(s["정오"].values()) for s in studs])
    kr20 = None
    if k > 1 and var > 0:
        kr20 = k / (k - 1) * (1 - sum(r["정답률"] * (1 - r["정답률"]) for r in res) / var)

    print(f"# 문항 분석 결과\n\n- 응시 {n}명 · 문항 {k}개 · 총점 {total:g}점 · 상·하위 집단 각 {g}명({a.group:g}%)")
    print(f"- 평균 {statistics.mean(scores):.1f}점 · 표준편차 {statistics.pstdev(scores):.1f} · 최고 {max(scores):g} · 최저 {min(scores):g}")
    print(f"- 신뢰도 KR-20: {f2(kr20)} (0.7 이상이면 양호, 문항 수가 적으면 낮게 나옴)\n")
    print("## 문항별 지표\n\n| 문항 | 정답 | 정답률 | 변별도 | 점이연 | 선택 분포 | 매력 오답 | 확인 |\n|---|---|---|---|---|---|---|---|")
    for r in res:
        dist = " ".join(f"{k}:{v}" for k, v in r["분포"].items())
        print(f"| {r['문항']} | {r['정답']} | {r['정답률']:.2f} | {r['변별도']:.2f} | {f2(r['점이연'])} | {dist} | {r['매력오답'] or '-'} | {r['확인'] or ''} |")

    print("\n## 우선 재지도 문항 (정답률 낮은 순)\n")
    for r in sorted(res, key=lambda r: r["정답률"])[:5]:
        print(f"- {r['문항']}번: 정답률 {r['정답률']:.0%}" + (f", 가장 많이 고른 오답 {r['매력오답']}번" if r["매력오답"] else ""))
    bad = [r for r in res if r["변별도"] < 0]
    if bad:
        print("\n## 정답 키·문항 점검 필요\n")
        for r in bad:
            print(f"- {r['문항']}번: 하위 집단이 상위 집단보다 더 많이 맞힘 (D={r['변별도']:.2f}). 정답 키 입력, 문항 오류, 복수 정답 여부 확인")

    low = [s for s in studs if s["점수"] < total * 0.6]
    print(f"\n## 60% 미만 학생 ({len(low)}명)\n")
    for s in sorted(low, key=lambda s: s["점수"]):
        miss = [item_label(it) for it in items if not s["정오"][it]]
        print(f"- {s['번호']}번: {s['점수']:g}점 · 틀린 문항 {', '.join(miss)}" + (f" · 무응답 {len(s['무응답'])}개" if s["무응답"] else ""))

    if a.out:
        opts = sorted({o for r in res for o in r["분포"]})
        t1 = [["문항", "정답", "배점", "정답률", "변별도", "점이연", *[f"선택 {o}" for o in opts], "매력 오답", "확인"]]
        for r in res:
            t1.append([r["문항"], r["정답"], r["배점"], round(r["정답률"], 3), round(r["변별도"], 3),
                       None if r["점이연"] is None else round(r["점이연"], 3), *[r["분포"].get(o, 0) for o in opts], r["매력오답"], r["확인"]])
        t2 = [["번호", "점수", *[item_label(it) for it in items]]]
        for s in studs:
            t2.append([s["번호"], s["점수"], *["O" if s["정오"][it] else "X" for it in items]])
        write_out(a.out, {"문항분석": t1, "학생별정오": t2})
        print(f"\n저장: {a.out}")


def write_out(path, sheets):
    p = Path(path)
    if p.suffix.lower() == ".xlsx":
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill
        wb = Workbook()
        wb.remove(wb.active)
        for name, rows in sheets.items():
            ws = wb.create_sheet(name)
            for r in rows:
                ws.append(r)
            for c in ws[1]:
                c.font = Font(bold=True)
                c.fill = PatternFill("solid", fgColor="DDEBF7")
            ws.freeze_panes = "A2"
        wb.save(p)
    else:
        with open(p, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(next(iter(sheets.values())))


if __name__ == "__main__":
    main()
