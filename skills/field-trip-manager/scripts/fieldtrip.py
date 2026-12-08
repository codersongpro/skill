#!/usr/bin/env python3
"""교외체험학습 관리: 학생별 누적 사용 일수(수업일만), 남은 일수, 신청 기한·보고서 기한·연간 한도 위반, 기간 겹침을 점검한다.

사용 예:
  python fieldtrip.py 신청현황.csv
  python fieldtrip.py 신청현황.csv --limit 20 --apply-before 3 --report-within 7 --today 2026-11-20 --holidays 학사일정휴업일.csv --out 체험학습점검.xlsx

신청 열: 번호(필수), 시작일, 종료일 (선택: 이름, 유형, 신청일, 보고서제출일 또는 보고서(예/아니오))
휴업일 파일: 날짜 열 하나 (재량휴업일·방학 등 수업이 없는 날). 주말과 2026년 공휴일은 자동으로 뺀다.
한도·기한은 학교 규정마다 다르다 → 학교 학업성적관리규정·체험학습 운영 지침으로 확인 후 옵션으로 넣는다.
이름은 기본으로 가린다(김○○). --show-names 는 교사 확인용.
"""
import argparse, csv, io, sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

# 2026년 공휴일·대체공휴일 (확인 필요: 정부 발표·학교 학사일정과 대조)
HOLIDAYS = {date(2026, m, d) for m, d in [
    (1, 1), (2, 16), (2, 17), (2, 18), (3, 2), (5, 5), (5, 25), (6, 3), (8, 17),
    (9, 24), (9, 25), (9, 26), (10, 5), (10, 9), (12, 25)]}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_rows(path, must):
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
    hi = next((i for i, r in enumerate(rows[:10]) if must in r), None)
    if hi is None:
        sys.exit(f"오류: {p.name} 에 '{must}' 열이 필요합니다.")
    h = rows[hi]
    return [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def pdate(s, year=None):
    s = str(s).strip()[:10]
    for f in ("%Y-%m-%d", "%Y.%m.%d", "%Y/%m/%d", "%Y%m%d"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    if year:  # '11/3', '11.3' 처럼 연도 없는 날짜
        for sep in ("/", ".", "-"):
            if sep in s:
                try:
                    m, d = (int(x) for x in s.split(sep)[:2])
                    return date(year, m, d)
                except ValueError:
                    pass
    return None


def mask(name):
    name = name.strip()
    return name[0] + "○" * (len(name) - 1) if len(name) >= 2 else name


def school_dates(a, b, off):
    d, days = a, set()
    while d <= b:
        if d.weekday() < 5 and d not in off:
            days.add(d)
        d += timedelta(days=1)
    return days


def add_school_days(d, n, off, back=False):
    """d 에서 수업일 n 일 앞(back) 또는 뒤의 날짜."""
    step = -1 if back else 1
    while n:
        d += timedelta(days=step)
        if d.weekday() < 5 and d not in off:
            n -= 1
    return d


def main():
    ap = argparse.ArgumentParser(description="교외체험학습 관리")
    ap.add_argument("file")
    ap.add_argument("--limit", type=int, default=20, help="연간 허용 수업일수 (학교 규정, 기본 20 — 확인 필요)")
    ap.add_argument("--max-once", type=int, help="1회 최대 수업일수 (학교 규정이 있을 때)")
    ap.add_argument("--apply-before", type=int, default=3, help="시작 며칠(수업일) 전까지 신청 (기본 3)")
    ap.add_argument("--report-within", type=int, default=7, help="종료 후 며칠(수업일) 안에 보고서 (기본 7)")
    ap.add_argument("--holidays", help="수업 없는 날 목록 파일 (날짜 열)")
    ap.add_argument("--today")
    ap.add_argument("--year", type=int, help="연도 없는 날짜에 붙일 연도 (기본: 기준일 연도)")
    ap.add_argument("--rules-confirmed", action="store_true", help="한도·기한·학사일정을 실제 학교 규정과 대조했을 때 표시")
    ap.add_argument("--show-names", action="store_true")
    ap.add_argument("--out")
    a = ap.parse_args()

    today = pdate(a.today) if a.today else date.today()
    if today is None:
        ap.error("--today는 유효한 날짜여야 합니다.")
    if min(a.limit, a.apply_before, a.report_within) < 0 or (a.max_once is not None and a.max_once < 0):
        ap.error("한도와 기한은 0 이상의 일수를 넣어 주세요.")
    year = a.year or today.year
    off = set(HOLIDAYS)
    if a.holidays:
        for r in read_rows(a.holidays, "날짜"):
            d = pdate(r["날짜"], year)
            if d:
                off.add(d)
    if year != 2026 and not a.holidays:
        print(f"※ {year}년 공휴일은 내장되어 있지 않습니다. --holidays 로 공휴일·휴업일을 넣어 주세요.\n")

    rows = read_rows(a.file, "번호")
    trips, issues = [], defaultdict(list)
    for i, r in enumerate(rows, 2):
        no = r.get("번호", "").strip()
        s, e = pdate(r.get("시작일", ""), year), pdate(r.get("종료일", "") or r.get("시작일", ""), year)
        if not no:
            continue
        if not s or not e or e < s:
            issues[no].append(f"{i}행 날짜를 읽지 못함 ('{r.get('시작일', '')}'~'{r.get('종료일', '')}')")
            continue
        applied = pdate(r.get("신청일", ""), year)
        rep_raw = (r.get("보고서제출일", "") or r.get("보고서", "")).strip()
        rep_date = pdate(rep_raw, year)
        rep_done = bool(rep_date) or rep_raw in ("예", "제출", "O", "o", "✓")
        name = r.get("이름", "").strip()
        trips.append({"no": no, "name": name, "s": s, "e": e, "type": r.get("유형", "").strip(),
                      "dates": school_dates(s, e, off), "applied": applied, "rep": rep_date, "rep_done": rep_done})

    by = defaultdict(list)
    for t in trips:
        by[t["no"]].append(t)
    summary = []
    for no, ts in sorted(by.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 999):
        ts.sort(key=lambda t: t["s"])
        days = set().union(*(t["dates"] for t in ts))
        used = sum(day <= today for day in days)
        planned = len(days) - used
        furthest = ts[0]
        for t in ts:
            count = len(t["dates"])
            if count == 0:
                issues[no].append(f"{t['s']}~{t['e']}: 수업일이 없는 기간 (주말·휴일만) → 신청 불필요인지 확인")
            if a.max_once is not None and count > a.max_once:
                issues[no].append(f"{t['s']}~{t['e']}: {count}일로 1회 한도 {a.max_once}일 초과")
            if t["applied"]:
                due = add_school_days(t["s"], a.apply_before, off, back=True)
                if t["applied"] > due:
                    issues[no].append(f"{t['s']} 시작 건: 신청 {t['applied']} (기한 {due}) 늦음")
            if t["e"] < today and not t["rep_done"]:
                due = add_school_days(t["e"], a.report_within, off)
                if today > due:
                    issues[no].append(f"{t['s']}~{t['e']} 보고서 미제출 (기한 {due} 지남, 해당 기간 출결 처리 확인)")
                else:
                    issues[no].append(f"{t['s']}~{t['e']} 보고서 대기 (기한 {due})")
            elif t["rep"]:
                due = add_school_days(t["e"], a.report_within, off)
                if t["rep"] > due:
                    issues[no].append(f"{t['s']}~{t['e']} 보고서 늦게 제출 ({t['rep']}, 기한 {due})")
            if t is not furthest and t["s"] <= furthest["e"]:
                issues[no].append(f"기간 겹침: {furthest['s']}~{furthest['e']} / {t['s']}~{t['e']} → 중복 신청 확인")
            if t["e"] > furthest["e"]:
                furthest = t
        total = used + planned
        if total > a.limit:
            issues[no].append(f"연간 {total}일로 한도 {a.limit}일을 {total - a.limit}일 넘음 (예정 포함)")
        elif total >= a.limit - 2:
            issues[no].append(f"남은 일수 {a.limit - total}일 — 추가 신청 시 안내 필요")
        nm = ts[0]["name"]
        summary.append({"no": no, "label": (nm if a.show_names else mask(nm)) if nm else f"{no}번",
                        "count": len(ts), "used": used, "planned": planned, "left": a.limit - total})

    rule_status = "학교 규정 확인 입력됨" if a.rules_confirmed else "잠정 집계 · 학교 규정과 학사일정 확인 필요"
    print(f"# 교외체험학습 점검 ({today} 기준 · 연간 한도 {a.limit}일)\n")
    print(f"- {rule_status}\n")
    need = [s for s in summary if issues.get(s["no"])]
    print(f"신청 학생 {len(summary)}명 · 신청 {len(trips)}건 · **확인할 학생 {len(need)}명**\n")
    if need:
        print("## 확인할 것\n")
        for s in need:
            print(f"- **{s['no']}번 {s['label']}**: " + " / ".join(issues[s["no"]]))
        print()
    other = [no for no in issues if no not in by]
    if other:
        print("## 읽지 못한 행\n\n" + "\n".join(f"- {no}번: " + " / ".join(issues[no]) for no in other) + "\n")
    print("## 학생별 사용 일수 (수업일 기준)\n\n| 번호 | 학생 | 건수 | 사용 | 예정 | 남은 일수 |\n|---|---|---:|---:|---:|---:|")
    for s in summary:
        print(f"| {s['no']} | {s['label']} | {s['count']} | {s['used']} | {s['planned']} | {s['left']} |")
    print("\n※ 주말·공휴일·휴업일은 일수에서 뺐습니다. 한도·기한은 학교 규정으로 확인하고 옵션으로 맞춰 주세요.")
    print("※ 출결 처리(교외체험학습 인정 결석)는 NEIS에서 최종 확인합니다.")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook(); ws = wb.active; ws.title = "학생별"
        ws.append(["번호", "학생", "건수", "사용", "예정", "남은 일수", "확인할 것"])
        for s in summary:
            ws.append([s["no"], s["label"], s["count"], s["used"], s["planned"], s["left"], " / ".join(issues.get(s["no"], []))])
        settings = wb.create_sheet("집계 기준")
        settings.append(["기준일", str(today)])
        settings.append(["연간 한도", a.limit])
        settings.append(["학교 규정", rule_status])
        w2 = wb.create_sheet("신청 건별")
        w2.append(["번호", "학생", "유형", "시작일", "종료일", "수업일수", "신청일", "보고서"])
        for t in sorted(trips, key=lambda t: t["s"]):
            w2.append([t["no"], t["name"] if a.show_names else mask(t["name"]) if t["name"] else "", t["type"], str(t["s"]), str(t["e"]),
                       len(t["dates"]), str(t["applied"] or ""), str(t["rep"] or ("제출" if t["rep_done"] else ""))])
        for sh in (ws, w2):
            for c in sh[1]:
                c.font = Font(bold=True)
        ws.column_dimensions["G"].width = 70
        wb.save(a.out)
        print(f"\n파일: {a.out}")


if __name__ == "__main__":
    main()
