#!/usr/bin/env python3
"""학교예산 집행 점검: 세부사업별 예산·집행·품의중·잔액·집행률, 회계연도 경과율 대비 늦거나 넘친 사업, 마감까지 월별로 써야 할 금액, 구입 계획이 잔액에 맞는지.

사용 예:
  python budget.py 예산.csv 집행.csv
  python budget.py 예산.csv 집행.csv --today 2026-11-20 --deadline 2027-01-31 --plan 구입계획.csv --out 예산점검.xlsx

예산 열: 사업명(또는 세부사업), 예산액 (선택: 담당, 비목)
집행 열: 일자, 사업명, 금액 (선택: 적요, 상태=집행/품의/예정)  ← 에듀파인 집행내역을 엑셀로 내려받아 열 이름만 맞추면 된다
구입계획 열: 사업명, 품목, 예상금액
학교회계연도는 3월 1일 ~ 다음 해 2월 말일. --deadline 은 학교가 정한 집행 마감일(기본: 회계연도 말일 1개월 전).
"""
import argparse, csv, io, re, sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

C = {"사업": ("사업명", "세부사업", "세부사업명", "단위사업", "예산과목", "사업"),
     "예산": ("예산액", "예산", "배정액", "예산현액"),
     "일자": ("일자", "집행일", "지출일", "품의일", "날짜"),
     "금액": ("금액", "집행액", "지출액", "품의액", "예상금액"),
     "상태": ("상태", "구분", "진행"), "적요": ("적요", "내용", "품명", "품목", "건명"), "담당": ("담당", "담당자", "부서")}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_rows(path, need):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else (v.strftime("%Y-%m-%d") if isinstance(v, datetime) else str(v).strip()) for v in r]
                for r in ws.iter_rows(values_only=True)]
    elif p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽지 못합니다. .xlsx 로 다시 저장해 주세요.")
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(r)]
    hi = next((i for i, r in enumerate(rows[:15]) if any(c in C[need] for c in r)), None)
    if hi is None:
        sys.exit(f"오류: {p.name} 에서 {C[need][0]} 열을 찾지 못했습니다.")
    h = rows[hi]
    col = {k: next((x for x in h if x in v), None) for k, v in C.items()}
    return col, [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def money(s):
    s = str(s).replace(",", "").replace("원", "").strip()
    m = re.fullmatch(r"(?:(\d+(?:\.\d+)?)억)?\s*(?:(\d+(?:\.\d+)?)천만)?\s*(?:(\d+(?:\.\d+)?)만)?\s*(\d+)?", s)
    if m and any(m.groups()) and not re.fullmatch(r"-?\d+(\.\d+)?", s):
        a, b, c, d = (float(x) if x else 0 for x in m.groups())
        return a * 1e8 + b * 1e7 + c * 1e4 + d
    try:
        return float(s) if s else 0.0
    except ValueError:
        return 0.0


def pdate(s):
    s = str(s).strip()[:10]
    for f in ("%Y-%m-%d", "%Y.%m.%d", "%Y/%m/%d", "%Y%m%d"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None


def fiscal(d):
    """d 가 속한 학교회계연도 (시작일, 끝일)."""
    y = d.year if d.month >= 3 else d.year - 1
    end = date(y + 1, 3, 1) - timedelta(days=1)
    return date(y, 3, 1), end


def key(s):
    return re.sub(r"[\s·()\[\]-]", "", s)


def main():
    ap = argparse.ArgumentParser(description="학교예산 집행 점검")
    ap.add_argument("budget")
    ap.add_argument("spend")
    ap.add_argument("--today", help="기준일 (기본: 오늘)")
    ap.add_argument("--deadline", help="집행 마감일 (기본: 회계연도 말일 1개월 전)")
    ap.add_argument("--plan", help="남은 구입 계획 (사업명, 품목, 예상금액)")
    ap.add_argument("--slow", type=float, default=20, help="경과율보다 이만큼(%%p) 낮으면 '늦음' 표시")
    ap.add_argument("--out")
    a = ap.parse_args()

    today = pdate(a.today) if a.today else date.today()
    fs, fe = fiscal(today)
    deadline = pdate(a.deadline) if a.deadline else (fe.replace(day=1) - timedelta(days=1))
    elapsed = min(max((today - fs).days / ((deadline - fs).days or 1), 0), 1)

    bc, brows = read_rows(a.budget, "예산")
    if not bc["사업"]:
        sys.exit("오류: 예산 파일에 '사업명' 열이 필요합니다.")
    budget, owner, names = defaultdict(float), {}, {}
    for r in brows:
        n = r[bc["사업"]].strip()
        if not n or n in ("합계", "계", "총계"):
            continue
        budget[key(n)] += money(r[bc["예산"]])
        names[key(n)] = n
        if bc["담당"]:
            owner[key(n)] = r[bc["담당"]]
    sc, srows = read_rows(a.spend, "금액")
    if not sc["사업"]:
        sys.exit("오류: 집행 파일에 '사업명' 열이 필요합니다.")
    done, pend, months, unmatched, out_of_year = defaultdict(float), defaultdict(float), defaultdict(float), defaultdict(float), 0
    for r in srows:
        k = key(r[sc["사업"]])
        amt = money(r[sc["금액"]])
        if not k or not amt:
            continue
        d = pdate(r[sc["일자"]]) if sc["일자"] else None
        if d and not (fs <= d <= fe):
            out_of_year += 1
            continue
        if k not in budget:
            unmatched[r[sc["사업"]].strip()] += amt
            continue
        st = r[sc["상태"]] if sc["상태"] else ""
        if re.search(r"품의|예정|진행|요청", st):
            pend[k] += amt
        else:
            done[k] += amt
            if d:
                months[d.strftime("%Y-%m")] += amt

    plan = defaultdict(list)
    if a.plan:
        pc, prows = read_rows(a.plan, "금액")
        for r in prows:
            k = key(r[pc["사업"]]) if pc["사업"] else ""
            if k:
                plan[k].append((r[pc["적요"]] if pc["적요"] else "", money(r[pc["금액"]])))

    months_left = max((deadline.year - today.year) * 12 + deadline.month - today.month + (1 if deadline.day >= today.day else 0), 1)
    rows, tot = [], defaultdict(float)
    for k, b in budget.items():
        e, p = done[k], pend[k]
        left = b - e - p
        rate = (e + p) / b * 100 if b else 0
        planned = sum(x for _, x in plan.get(k, []))
        if left < 0:
            flag = "초과"
        elif b and rate < elapsed * 100 - a.slow:
            flag = "늦음"
        elif b and left / b < 0.03:
            flag = "거의 소진"
        else:
            flag = ""
        rows.append({"k": k, "name": names[k], "owner": owner.get(k, ""), "b": b, "e": e, "p": p, "left": left,
                     "rate": rate, "flag": flag, "planned": planned, "per_month": max(left, 0) / months_left})
        for f, v in (("b", b), ("e", e), ("p", p), ("left", left)):
            tot[f] += v
    rows.sort(key=lambda x: ({"초과": 0, "늦음": 1, "거의 소진": 2, "": 3}[x["flag"]], -x["left"]))
    trate = (tot["e"] + tot["p"]) / tot["b"] * 100 if tot["b"] else 0

    print(f"# 학교예산 집행 점검 ({today} 기준)\n")
    print(f"**전체 집행률 {trate:.1f}%** (품의 중 포함) · 잔액 {tot['left']:,.0f}원 · 회계연도 {fs}~{fe}")
    print(f"- 집행 마감 {deadline}까지 경과율 {elapsed * 100:.0f}% · 남은 달 {months_left}개월 → 매달 평균 {max(tot['left'], 0) / months_left:,.0f}원 집행 필요\n")
    print("| 상태 | 세부사업 | 예산 | 집행 | 품의 중 | 잔액 | 집행률 | 월 필요액 |" + (" 계획 대비 |" if plan else ""))
    print("|---|---|---:|---:|---:|---:|---:|---:|" + ("---:|" if plan else ""))
    for x in rows:
        mark = {"초과": "🔴 초과", "늦음": "🟠 늦음", "거의 소진": "🟢 소진"}.get(x["flag"], "")
        extra = ""
        if plan:
            extra = f" {x['left'] - x['planned']:+,.0f} |" if x["planned"] else " - |"
        print(f"| {mark} | {x['name']}{' (' + x['owner'] + ')' if x['owner'] else ''} | {x['b']:,.0f} | {x['e']:,.0f} | {x['p']:,.0f} | "
              f"{x['left']:,.0f} | {x['rate']:.0f}% | {x['per_month']:,.0f} |{extra}")

    print("\n## 할 일\n")
    todo = []
    for x in rows:
        if x["flag"] == "초과":
            todo.append(f"- **{x['name']}**: {-x['left']:,.0f}원 초과. 품의 취소·조정 또는 예산 변경(전용·추경) 검토 — 학교 규정과 행정실 확인 필요")
        elif x["flag"] == "늦음":
            todo.append(f"- **{x['name']}**: 집행률 {x['rate']:.0f}% (경과율 {elapsed * 100:.0f}%). 남은 {x['left']:,.0f}원 구입 계획을 {deadline} 전에 품의")
        if x["planned"] and x["planned"] > max(x["left"], 0):
            todo.append(f"- **{x['name']}**: 구입 계획 {x['planned']:,.0f}원이 잔액보다 {x['planned'] - x['left']:,.0f}원 많음 → 품목 줄이기")
        elif x["planned"] and x["left"] - x["planned"] > x["b"] * 0.1:
            todo.append(f"- **{x['name']}**: 계획대로 사도 {x['left'] - x['planned']:,.0f}원 남음 → 추가 구입 품목 정하기")
    print("\n".join(todo) if todo else "- 특이 사항 없음. 계획대로 집행 중입니다.")
    if unmatched:
        print("\n## 예산 파일에 없는 사업명 (집계에서 뺌)\n")
        for n, v in sorted(unmatched.items(), key=lambda x: -x[1]):
            print(f"- {n}: {v:,.0f}원 → 예산 파일의 사업명과 맞춰 주세요")
    if out_of_year:
        print(f"\n※ 이번 회계연도({fs}~{fe}) 밖 날짜 {out_of_year}건은 뺐습니다.")
    if months:
        print("\n## 월별 집행 (품의 중 제외)\n\n| 월 | 집행액 |\n|---|---:|")
        for m in sorted(months):
            print(f"| {m} | {months[m]:,.0f} |")
    print("\n※ 점검용 계산입니다. 공식 수치는 에듀파인과 행정실 장부로 확인하세요.")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill
        wb = Workbook(); ws = wb.active; ws.title = "사업별"
        ws.append(["상태", "세부사업", "담당", "예산", "집행", "품의 중", "잔액", "집행률(%)", "월 필요액", "구입 계획"])
        fill = {"초과": "F8CBAD", "늦음": "FFE699", "거의 소진": "C6E0B4"}
        for x in rows:
            ws.append([x["flag"], x["name"], x["owner"], round(x["b"]), round(x["e"]), round(x["p"]), round(x["left"]),
                       round(x["rate"], 1), round(x["per_month"]), round(x["planned"])])
            if x["flag"]:
                ws.cell(ws.max_row, 1).fill = PatternFill("solid", fgColor=fill[x["flag"]])
        ws.append(["합계", "", "", round(tot["b"]), round(tot["e"]), round(tot["p"]), round(tot["left"]), round(trate, 1)])
        for c in ws[1]:
            c.font = Font(bold=True)
        ws.column_dimensions["B"].width = 28
        wb.save(a.out)
        print(f"\n파일: {a.out}")


if __name__ == "__main__":
    main()
