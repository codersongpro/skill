<!-- 스킬 번들: timetable-checker | 원본: https://github.com/codersongpro/skill/tree/main/skills/timetable-checker -->
---
name: timetable-checker
description: "학교 시간표(엑셀·CSV)를 코드로 검사해 교사 중복 배정, 특별실·강당 중복, 학급 칸 충돌, 기준 시수 과부족, 교사 연속·하루 수업 과다, 같은 날 같은 과목 몰림을 찾고 교사별 주간표를 만든다. 시간표 편성·변경, 강사·전담 시간 조정, 특별실 배정 확인 때 '시간표 겹치는 거 있나 봐줘', '시수 맞는지 확인', '전담 시간표 충돌', '강당 사용 겹쳐?', '시간표 바꿨는데 문제없어?'처럼 호출어가 없어도 시간표 점검이면 이 스킬을 쓴다. 호출어: 시간표검사, /시간표검사."
---

# 시간표검사

## 목적
시간표 편성·변경 뒤 사람이 눈으로 찾기 어려운 **겹침과 시수 오류**를 코드로 전수 검사하고, 고칠 수 있는 대안을 제안한다.

## 입력 (둘 중 하나, 자동 판별)
1. **학급별 시트(넓은 표)**: 시트 이름 = 학급(`5-3`), 첫 열 = 교시, 나머지 열 = 월~금. 칸은 `수학(김철수)`, `과학(이영희,과학실)`, `수학/김철수`, `과학 이영희`.
   - 교사·장소가 없는 칸(담임 수업)은 교사 중복 검사에서 빠진다. 전담·강사·특별실 수업에만 괄호로 적으면 된다.
2. **긴 표**: `요일, 교시, 학급, 과목, 교사, 장소` 열, 한 행 = 한 수업.

기준 시수(선택): `학급, 과목, 시수` 표. 학급을 `전체`로 쓰면 모든 학급에 적용.
`.xls`, 한글 파일, 이미지 시간표는 엑셀로 옮겨 달라고 하거나, 이미지라면 AI가 긴 표 CSV로 옮긴 뒤 **사용자 확인을 받고** 검사한다.

## 실행
```bash
python scripts/timetable_check.py 시간표.xlsx
python scripts/timetable_check.py 시간표.xlsx --hours 기준시수.csv --max-consec 4 --max-day 5 --out 검사.xlsx
python scripts/timetable_check.py 시간표.csv --ignore-teacher "담임,협력강사"
```

## 결과 읽는 법
| 심각도 | 뜻 |
|---|---|
| 충돌 | 반드시 고쳐야 함: 한 교사가 같은 시간 두 학급, 한 장소에 두 학급, 한 학급 칸에 두 과목, 기준 시수 부족 |
| 확인 | 의도일 수 있음: 같은 교사·같은 과목·같은 장소(합반), 기준 시수 초과 |
| 주의 | 운영상 부담: 연속·하루 수업 과다, 같은 날 같은 과목 3시간 이상 |

`--out` 파일에는 검사 결과와 **교사별 주간표**(겹친 칸 빨간색)가 들어 있어 전담·강사에게 그대로 보낼 수 있다.

## 작업 절차
1. 실행 후 "수업 ○건 · 학급 ○개 · 교사 ○명"이 실제와 맞는지 먼저 확인한다. 적게 읽혔으면 칸 형식을 확인한다.
2. **충돌**마다 바꿀 수 있는 대안 1~2개를 제시한다. 대안은 같은 학급의 다른 칸 중 그 교사·장소가 비어 있는 칸과 맞바꾸는 방식으로 찾고, 바꾼 뒤 다시 실행해 새 충돌이 없는지 확인한다.
3. 합반·블록 수업처럼 의도된 `확인` 항목은 사용자에게 의도 여부만 묻는다.
4. 변경안이 확정되면 변경 전후 표와 관련 교사 안내 문구(짧게)를 준다.

## 출력 형식
```text
1. 요약: 충돌 ○건 · 확인 ○건 · 주의 ○건
2. 충돌 표: 내용 | 대안(맞바꿀 칸) | 대안 적용 후 재검사 결과
3. 확인 필요(의도 여부)
4. 교사 부담 표
5. 파일: 검사.xlsx
```

## 하지 말 것
- 재검사 없이 "대안을 적용하면 해결됩니다"라고 말하지 않는다.
- 기준 시수를 추측해 채우지 않는다. 학교 교육과정 편제표 값을 받는다.

예시: `examples/sample_timetable.xlsx`(학급별 시트 2개), `examples/sample_hours.csv`


---

<!-- 참고 파일: examples/sample_hours.csv -->
## 📎 참고 파일: `examples/sample_hours.csv`

﻿학급,과목,시수
전체,국어,6
전체,수학,5
전체,과학,3
전체,영어,3


---

<!-- 참고 파일: scripts/timetable_check.py -->
## 📎 참고 파일: `scripts/timetable_check.py`

#!/usr/bin/env python3
"""시간표 검사기: 교사·교실 중복 배정, 학급 칸 충돌, 기준 시수 과부족, 교사 연속·일일 수업 과다를 찾는다.

사용 예:
  python timetable_check.py 시간표.xlsx
  python timetable_check.py 시간표.xlsx --hours 기준시수.csv --max-consec 4 --max-day 5 --out 검사.xlsx

입력 형식 두 가지 (자동 판별):
  1) 긴 표: 요일, 교시, 학급, 과목, 교사, (장소) 열. 한 행 = 한 수업.
  2) 학급별 시트(넓은 표): 시트 이름 = 학급(예: 5-3), 첫 열 = 교시, 나머지 열 = 월~금.
     칸 예: '수학(김철수)', '수학/김철수', '수학 김철수', '과학(이영희,과학실)', 줄바꿈으로 '과학\\n이영희'.
기준 시수 파일: 학급, 과목, 시수 (학급을 '전체'로 쓰면 모든 학급에 적용).
"""
import argparse, csv, io, re, sys
from pathlib import Path

DAYS = ["월", "화", "수", "목", "금", "토"]
COLS = {"요일": ("요일", "day"), "교시": ("교시", "시간", "period"), "학급": ("학급", "반", "학년반", "class"),
        "과목": ("과목", "교과", "subject"), "교사": ("교사", "담당", "담당교사", "선생님", "teacher"),
        "장소": ("장소", "교실", "특별실", "room")}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def load_sheets(path):
    p = Path(path)
    if p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽을 수 없습니다. .xlsx 또는 CSV로 저장해 주세요.")
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        return {ws.title: [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
                for ws in wb.worksheets}
    return {p.stem: [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]}


def day_of(s):
    s = s.strip()
    for d in DAYS:
        if s.startswith(d):
            return d
    return None


def period_of(s):
    m = re.search(r"\d+", s)
    return int(m.group()) if m else None


def parse_cell(text):
    """'수학(김철수)' → (과목, 교사, 장소)"""
    t = text.replace("\n", " ").strip()
    if not t or t in ("-", "x", "X"):
        return None
    m = re.match(r"^(.+?)\s*[\(\[](.+?)[\)\]]\s*$", t)
    if m:
        subj, rest = m.group(1).strip(), [x.strip() for x in re.split(r"[,/·]", m.group(2))]
        return subj, rest[0], (rest[1] if len(rest) > 1 else "")
    parts = [x for x in re.split(r"\s*/\s*|\s+", t) if x]
    return parts[0], (parts[1] if len(parts) > 1 else ""), (parts[2] if len(parts) > 2 else "")


def to_long(sheets):
    rows = []
    for name, data in sheets.items():
        data = [r for r in data if any(r)]
        if not data:
            continue
        hi = next((i for i, r in enumerate(data[:10]) if sum(1 for c in r if day_of(c) or c in COLS["요일"]) >= 3
                   or sum(1 for c in r if any(c.strip() in v for v in COLS.values())) >= 3), None)
        if hi is None:
            continue
        head = data[hi]
        if sum(1 for c in head if day_of(c)) >= 3:  # 넓은 표
            day_cols = {j: day_of(c) for j, c in enumerate(head) if day_of(c)}
            cls = name
            for r in data[hi + 1:]:
                per = period_of(r[0]) if r else None
                if per is None:
                    continue
                for j, d in day_cols.items():
                    if j < len(r):
                        cell = parse_cell(r[j])
                        if cell:
                            rows.append({"요일": d, "교시": per, "학급": cls, "과목": cell[0], "교사": cell[1], "장소": cell[2], "출처": name})
        else:  # 긴 표
            idx = {}
            for k, al in COLS.items():
                idx[k] = next((j for j, c in enumerate(head) if c.strip() in al), None)
            miss = [k for k in ("요일", "교시", "학급", "과목") if idx[k] is None]
            if miss:
                sys.exit(f"오류: '{name}' 시트에서 {miss} 열을 찾지 못했습니다. 열: {head}")
            for r in data[hi + 1:]:
                g = lambda k: r[idx[k]].strip() if idx[k] is not None and idx[k] < len(r) else ""
                d, per = day_of(g("요일")), period_of(g("교시"))
                if d and per:
                    rows.append({"요일": d, "교시": per, "학급": g("학급"), "과목": g("과목"), "교사": g("교사"), "장소": g("장소"), "출처": name})
    if not rows:
        sys.exit("오류: 시간표에서 수업을 하나도 읽지 못했습니다. 형식을 확인해 주세요.")
    return rows


def main():
    ap = argparse.ArgumentParser(description="시간표 검사기")
    ap.add_argument("file")
    ap.add_argument("--hours", help="기준 시수 파일(학급,과목,시수)")
    ap.add_argument("--max-consec", type=int, default=4, help="교사 연속 수업 경고 기준(교시)")
    ap.add_argument("--max-day", type=int, default=5, help="교사 하루 수업 경고 기준")
    ap.add_argument("--ignore-teacher", default="", help="중복 검사에서 뺄 교사(쉼표). 예: 담임,학급")
    ap.add_argument("--out", help="결과 저장(.xlsx)")
    a = ap.parse_args()

    rows = to_long(load_sheets(a.file))
    ignore = {x.strip() for x in a.ignore_teacher.split(",") if x.strip()} | {"", "담임"}
    day_order = {d: i for i, d in enumerate(DAYS)}
    problems = []  # (심각도, 분류, 내용)

    slots = {}
    for r in rows:
        slots.setdefault((r["요일"], r["교시"]), []).append(r)
    for (d, p), lst in sorted(slots.items(), key=lambda x: (day_order[x[0][0]], x[0][1])):
        by_t, by_room, by_cls = {}, {}, {}
        for r in lst:
            if r["교사"] not in ignore:
                by_t.setdefault(r["교사"], []).append(r)
            if r["장소"]:
                by_room.setdefault(r["장소"], []).append(r)
            by_cls.setdefault(r["학급"], []).append(r)
        for t, l in by_t.items():
            if len({r["학급"] for r in l}) > 1:
                same = len({r["과목"] for r in l}) == 1 and len({r["장소"] for r in l}) == 1 and l[0]["장소"]
                problems.append(("확인" if same else "충돌", "교사 중복",
                                 f"{d} {p}교시 {t}: " + ", ".join(f"{r['학급']} {r['과목']}" for r in l) + (" (같은 과목·장소: 합반이면 정상)" if same else "")))
        for room, l in by_room.items():
            if len({r["학급"] for r in l}) > 1:
                joint = len({r["과목"] for r in l}) == 1 and len({r["교사"] for r in l}) == 1
                problems.append(("확인" if joint else "충돌", "장소 중복", f"{d} {p}교시 {room}: " + ", ".join(f"{r['학급']} {r['과목']}" for r in l)))
        for c, l in by_cls.items():
            if len(l) > 1:
                problems.append(("충돌", "학급 칸 중복", f"{d} {p}교시 {c}: " + ", ".join(r["과목"] for r in l)))

    # 교사 부담
    teachers = {}
    for r in rows:
        if r["교사"] not in ignore:
            teachers.setdefault(r["교사"], []).append(r)
    t_summary = []
    for t, l in sorted(teachers.items()):
        per_day = {}
        for r in l:
            per_day.setdefault(r["요일"], set()).add(r["교시"])
        maxday = max(len(v) for v in per_day.values())
        consec = 0
        for d, ps in per_day.items():
            run = best = 0
            for p in range(1, max(ps) + 1):
                run = run + 1 if p in ps else 0
                best = max(best, run)
            consec = max(consec, best)
            if best >= a.max_consec:
                problems.append(("주의", "연속 수업", f"{t}: {d}요일 {best}교시 연속"))
            if len(ps) >= a.max_day:
                problems.append(("주의", "하루 수업 과다", f"{t}: {d}요일 {len(ps)}시간"))
        t_summary.append((t, len({(r['요일'], r['교시']) for r in l}), maxday, consec))

    # 학급별 시수·같은 날 같은 과목 반복
    cls_hours = {}
    for r in rows:
        cls_hours.setdefault(r["학급"], {}).setdefault(r["과목"], 0)
        cls_hours[r["학급"]][r["과목"]] += 1
        day_subj = sum(1 for x in rows if x["학급"] == r["학급"] and x["요일"] == r["요일"] and x["과목"] == r["과목"])
        if day_subj >= 3:
            problems.append(("주의", "같은 날 같은 과목", f"{r['학급']} {r['요일']}요일 {r['과목']} {day_subj}시간"))
    if a.hours:
        sheets = load_sheets(a.hours)
        data = [r for r in next(iter(sheets.values())) if any(r)]
        head = data[0]
        ic, isub, ih = (next(j for j, c in enumerate(head) if c in al) for al in (COLS["학급"], COLS["과목"], ("시수", "기준시수", "주당시수")))
        for r in data[1:]:
            cls, subj, h = r[ic], r[isub], float(r[ih])
            targets = cls_hours if cls == "전체" else {cls: cls_hours.get(cls, {})}
            for c, hs in targets.items():
                got = hs.get(subj, 0)
                if got != h:
                    problems.append(("충돌" if got < h else "확인", "시수 과부족", f"{c} {subj}: 배정 {got}시간 / 기준 {h:g}시간 ({got - h:+g})"))

    problems = list(dict.fromkeys(problems))
    sev = {"충돌": 0, "확인": 1, "주의": 2}
    problems.sort(key=lambda x: (sev[x[0]], x[1]))
    n_conf = sum(1 for p in problems if p[0] == "충돌")
    print(f"# 시간표 검사 결과\n\n- 수업 {len(rows)}건 · 학급 {len(cls_hours)}개 · 교사 {len(teachers)}명")
    print(f"- 충돌 {n_conf}건 · 확인 {sum(1 for p in problems if p[0] == '확인')}건 · 주의 {sum(1 for p in problems if p[0] == '주의')}건\n")
    if problems:
        print("| 심각도 | 분류 | 내용 |\n|---|---|---|")
        for s, c, d in problems:
            print(f"| {s} | {c} | {d} |")
    else:
        print("문제가 발견되지 않았습니다.")
    print("\n## 교사별 주간 수업\n\n| 교사 | 주간 시수 | 하루 최대 | 최대 연속 |\n|---|---|---|---|")
    for t, w, md, cs in sorted(t_summary, key=lambda x: -x[1]):
        print(f"| {t} | {w} | {md} | {cs} |")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Font, PatternFill
        wb = Workbook()
        ws = wb.active
        ws.title = "검사 결과"
        ws.append(["심각도", "분류", "내용"])
        fills = {"충돌": "F8CBAD", "확인": "FFE699", "주의": "DDEBF7"}
        for p in problems:
            ws.append(list(p))
            ws.cell(ws.max_row, 1).fill = PatternFill("solid", fgColor=fills[p[0]])
        ws.column_dimensions["C"].width = 80
        used_days = [d for d in DAYS if any(r["요일"] == d for r in rows)]
        max_p = max(r["교시"] for r in rows)
        for t, l in sorted(teachers.items()):
            s = wb.create_sheet(re.sub(r"[\[\]:*?/\\]", "_", f"교사_{t}")[:31])
            s.append(["교시"] + used_days)
            for p in range(1, max_p + 1):
                line = [f"{p}교시"]
                for d in used_days:
                    line.append("\n".join(f"{r['학급']} {r['과목']}" for r in l if r["요일"] == d and r["교시"] == p))
                s.append(line)
            for row in s.iter_rows(min_row=2):
                for c in row[1:]:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
                    if "\n" in (c.value or ""):
                        c.fill = PatternFill("solid", fgColor="F8CBAD")
            for c in s[1]:
                c.font = Font(bold=True)
        wb.save(a.out)
        print(f"\n저장: {a.out} (검사 결과 + 교사별 주간표, 겹친 칸은 빨간색)")


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: timetable-checker

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
