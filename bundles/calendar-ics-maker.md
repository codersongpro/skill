<!-- 스킬 번들: calendar-ics-maker | 원본: https://github.com/codersongpro/skill/tree/main/skills/calendar-ics-maker -->
---
name: calendar-ics-maker
description: "학사일정표·가정통신문 일정·학원/가족 일정·연수 일정을 캘린더 파일(.ics)로 바꿔 구글·애플·아웃룩·삼성 캘린더에 한 번에 등록하게 한다. '2026. 3. 2.(월)', '3/16~3/20', '오후 2시~4시'처럼 제각각인 날짜·시간을 코드로 해석하고, 알림(하루 전 등), 기간 일정, 대상별(엄마·아빠·첫째, 학년별) 파일 나누기를 지원한다. '이 일정 캘린더에 넣어줘', '학사일정 구글캘린더로', '가정통신문 일정 등록', '한꺼번에 캘린더 등록', 'ics 만들어줘'처럼 호출어가 없어도 일정을 캘린더로 옮기는 요청이면 이 스킬을 쓴다. 일정 충돌 조정은 coordinate-family-schedule을 쓴다. 호출어: 캘린더변환, /캘린더변환."
---

# 캘린더변환

## 목적
일정을 하나씩 캘린더 앱에 입력하는 대신, **파일 하나를 가져오기로 한 번에 등록**한다.

## 입력
표(CSV·XLSX)면 그대로 쓴다. 가정통신문·학사일정 문서·사진·메시지면 AI가 아래 표로 옮기고, **사용자에게 표를 보여 주고 확인받은 뒤** 변환한다.
```csv
날짜,제목,시작,종료,장소,메모,대상
2026. 3. 2.(월),입학식,10:00,11:30,강당,"실내화 지참",첫째
3/16~3/20,상담 주간,,,,,엄마
3월 24일,현장체험학습,8:30,15:00,과학관,도시락,첫째
```
- 시간이 없으면 종일 일정, 종료가 없으면 시작 + 60분(`--duration`).
- 연도가 없는 날짜는 `--year`(기본: 올해). 학년도가 해를 넘기면(2월) 연도를 적어 둔다.
- `오후 2시~4시`, `14:00-15:30`처럼 시작 칸에 범위를 써도 된다. 오전·오후가 없는 `2시~4시`의 종료는 오후로 맞춘다.

## 실행
```bash
python scripts/make_ics.py 일정.csv --year 2026 --check                    # 해석 결과만 확인
python scripts/make_ics.py 학사일정.xlsx --year 2026 --alarm 1440 --out 학사일정.ics
python scripts/make_ics.py 가족일정.csv --split 대상 --alarm 60 --outdir 캘린더   # 사람별 파일
```
코드를 실행할 수 없으면 .ics를 손으로 만들지 않는다(형식 오류 위험). 일정 표만 정리해 주고, 캘린더 앱에 직접 입력하거나 코드 실행 환경에서 다시 요청하도록 안내한다.

## 작업 절차
1. 먼저 `--check`로 해석 결과 표를 사용자에게 보여 준다. 요일이 함께 표시되므로 원문 요일과 다르면 연도 오류다.
2. `확인 필요`(읽지 못한 날짜, 없는 날짜, 종료가 시작보다 빠름)를 고친 뒤 파일을 만든다.
3. 가져오기 방법을 짧게 안내한다.
   - 구글 캘린더(PC 웹): 설정 → 가져오기/내보내기 → 파일 선택 → 추가할 캘린더 선택. **새 캘린더를 하나 만들어 거기에 넣으면** 나중에 통째로 지울 수 있다.
   - 아이폰·맥: 파일을 열면 캘린더 앱이 추가 여부를 묻는다.
   - 아웃룩: 파일 → 열기 및 내보내기 → 가져오기/내보내기 → iCalendar.
   - 갤럭시: 삼성 캘린더는 .ics 직접 가져오기가 제한적이므로 구글 캘린더에 넣고 동기화한다.
4. 같은 파일을 두 번 가져오면 앱에 따라 중복될 수 있다고 알린다(일정마다 고정 UID를 넣어 두었지만 앱마다 처리가 다르다).

## 출력 형식
```text
해석 결과 표 (날짜·요일 · 시간 · 제목 · 장소)
확인 필요 항목
파일: ○○.ics (또는 대상별 파일 목록)
가져오기 방법 2~3줄
```

## 하지 말 것
- 원문에 없는 시간·장소를 채우지 않는다. 모르면 종일 일정으로 둔다.
- 학생 이름·연락처를 일정 제목에 넣지 않는다(공유 캘린더에 노출될 수 있음).

예시: `examples/sample_schedule.csv`


---

<!-- 참고 파일: examples/sample_schedule.csv -->
## 📎 참고 파일: `examples/sample_schedule.csv`

날짜,제목,시작,종료,장소,메모,대상
2026. 3. 2.(월),입학식·개학식,10:00,11:30,강당,"실내화, 필통 지참",첫째
3/6,학부모 총회,오후 2시,4시,각 교실,,"엄마,아빠"
3.16~3.20,상담 주간,,,,"상담 신청은 하이클래스에서; 15분씩",엄마
3월 24일,현장체험학습,8:30,15:00,국립과천과학관,도시락 필요,첫째
4/2,치과 정기검진,오후 4시 30분,,○○치과,,둘째
4/31,잘못된 날짜,,,,,
12/30~1/2,가족 여행,,,강릉,,"엄마,아빠,첫째,둘째"


---

<!-- 참고 파일: scripts/make_ics.py -->
## 📎 참고 파일: `scripts/make_ics.py`

#!/usr/bin/env python3
"""일정표 → 캘린더 파일(.ics) 변환기. 구글·애플·아웃룩·삼성 캘린더에서 '가져오기'로 한 번에 등록한다.

사용 예:
  python make_ics.py 학사일정.xlsx --year 2026 --out 학사일정.ics
  python make_ics.py 가족일정.csv --alarm 1440 --alarm 60 --split 대상 --outdir 캘린더
  python make_ics.py 일정.csv --check                       # 변환 결과만 확인(파일 안 만듦)

입력 열(자동 인식): 날짜, 제목, (시작) (종료) (장소) (메모) (대상)
  날짜 예: 2026-03-02 · 2026. 3. 2.(월) · 3/2 · 3월 2일 · 3.2~3.4 (기간) · 2026-03-02~2026-03-04
  시간 예: 09:00 · 9시 · 오후 2시 30분 · 14:00~15:30 (시작 칸에 범위로 써도 됨)
  시간이 없으면 종일 일정. 종료가 없으면 시작 + --duration 분.
시간대: Asia/Seoul (VTIMEZONE 포함).
"""
import argparse, csv, hashlib, io, re, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

COLS = {"날짜": ("날짜", "일자", "일시", "기간", "date"), "제목": ("제목", "일정", "행사", "내용", "행사명", "title"),
        "시작": ("시작", "시작시간", "시간", "start"), "종료": ("종료", "종료시간", "끝", "end"),
        "장소": ("장소", "위치", "place", "location"), "메모": ("메모", "비고", "설명", "준비물", "note"),
        "대상": ("대상", "누구", "구성원", "학년", "참여")}
VTZ = """BEGIN:VTIMEZONE\r\nTZID:Asia/Seoul\r\nBEGIN:STANDARD\r\nDTSTART:19700101T000000\r\nTZOFFSETFROM:+0900\r\nTZOFFSETTO:+0900\r\nTZNAME:KST\r\nEND:STANDARD\r\nEND:VTIMEZONE\r\n"""


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_table(path):
    p = Path(path)
    if p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽을 수 없습니다. .xlsx 또는 CSV로 저장해 주세요.")
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [[v if isinstance(v, (datetime, date)) else ("" if v is None else str(v).strip()) for v in r]
                for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(str(c) for c in r)]
    hi = next((i for i, r in enumerate(rows[:20]) if any(str(c) in COLS["날짜"] for c in r) and any(str(c) in COLS["제목"] for c in r)), None)
    if hi is None:
        sys.exit("오류: '날짜'와 '제목'(또는 일정·행사) 열을 찾지 못했습니다.")
    h = [str(c) for c in rows[hi]]
    return h, [dict(zip(h, list(r) + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def parse_one_date(s, year, prev=None):
    try:
        return _parse_one_date(s, year, prev)
    except ValueError:  # 4/31 처럼 없는 날짜
        return None


def _parse_one_date(s, year, prev=None):
    s = str(s).strip()
    m = re.search(r"(\d{4})\s*[.\-/년]\s*(\d{1,2})\s*[.\-/월]\s*(\d{1,2})", s)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r"(\d{1,2})\s*[.\-/월]\s*(\d{1,2})", s)
    if m:
        return date(year, int(m.group(1)), int(m.group(2)))
    m = re.fullmatch(r"(\d{1,2})일?", s)
    if m and prev:  # '3.2~4' 처럼 끝 날짜에 일만 적은 경우
        return date(prev.year, prev.month, int(m.group(1)))
    return None


def parse_dates(v, year):
    if isinstance(v, datetime):
        return v.date(), v.date(), (v.time() if v.time() != datetime.min.time() else None)
    if isinstance(v, date):
        return v, v, None
    s = re.sub(r"\([월화수목금토일]\)", "", str(v)).strip()
    parts = re.split(r"\s*[~∼〜–]\s*|\s+-\s+", s)
    d1 = parse_one_date(parts[0], year)
    if not d1:
        return None, None, None
    d2 = parse_one_date(parts[1], year, d1) if len(parts) > 1 else d1
    if d2 and d2 < d1:
        d2 = d2.replace(year=d2.year + 1)  # 12/30~1/2
    return d1, d2 or d1, None


def parse_time(s):
    s = str(s).strip()
    if not s:
        return None
    pm = "오후" in s or "PM" in s.upper()
    am = "오전" in s or "AM" in s.upper()
    m = re.search(r"(\d{1,2})\s*(?:[:시]\s*(\d{1,2})?)?\s*(분|반)?", s)
    if not m:
        return None
    hh = int(m.group(1))
    mm = int(m.group(2)) if m.group(2) else (30 if m.group(3) == "반" else 0)
    if pm and hh < 12:
        hh += 12
    if am and hh == 12:
        hh = 0
    if not (0 <= hh < 24 and 0 <= mm < 60):
        return None
    return hh, mm


def esc(t):
    return str(t).replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,").replace("\r", "").replace("\n", "\\n")


def fold(line):
    """75옥텟 줄 접기(RFC 5545). 한글이 잘리지 않게 문자 단위로."""
    out, cur = [], ""
    for ch in line:
        if len((cur + ch).encode("utf-8")) > (75 if not out else 74):
            out.append(cur)
            cur = ch
        else:
            cur += ch
    out.append(cur)
    return "\r\n ".join(out)


def build(events, name, alarms):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//songpro skill//calendar-ics-maker//KO", "CALSCALE:GREGORIAN",
             "METHOD:PUBLISH", f"X-WR-CALNAME:{esc(name)}", "X-WR-TIMEZONE:Asia/Seoul"]
    body = "\r\n".join(fold(l) for l in lines) + "\r\n" + VTZ
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    for e in events:
        uid = hashlib.sha1(f"{e['제목']}|{e['start']}|{e.get('장소', '')}".encode()).hexdigest()[:16] + "@songpro-skill"
        ev = ["BEGIN:VEVENT", f"UID:{uid}", f"DTSTAMP:{stamp}", f"SUMMARY:{esc(e['제목'])}"]
        if e["allday"]:
            ev += [f"DTSTART;VALUE=DATE:{e['start']:%Y%m%d}", f"DTEND;VALUE=DATE:{e['end'] + timedelta(days=1):%Y%m%d}"]
        else:
            ev += [f"DTSTART;TZID=Asia/Seoul:{e['start']:%Y%m%dT%H%M%S}", f"DTEND;TZID=Asia/Seoul:{e['end']:%Y%m%dT%H%M%S}"]
        if e.get("장소"):
            ev.append(f"LOCATION:{esc(e['장소'])}")
        if e.get("메모"):
            ev.append(f"DESCRIPTION:{esc(e['메모'])}")
        for mins in alarms:
            ev += ["BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc(e['제목'])}", f"TRIGGER:-PT{mins}M", "END:VALARM"]
        ev.append("END:VEVENT")
        body += "\r\n".join(fold(l) for l in ev) + "\r\n"
    return body + "END:VCALENDAR\r\n"


def main():
    ap = argparse.ArgumentParser(description="일정표 → .ics")
    ap.add_argument("file")
    ap.add_argument("--year", type=int, default=date.today().year, help="연도가 없는 날짜에 쓸 연도")
    ap.add_argument("--duration", type=int, default=60, help="종료 시간이 없을 때 길이(분)")
    ap.add_argument("--alarm", type=int, action="append", default=[], help="알림(분 전). 여러 번 가능. 1440=하루 전")
    ap.add_argument("--name", help="캘린더 이름")
    ap.add_argument("--split", help="이 열 값마다 파일을 나눔(예: 대상)")
    ap.add_argument("--out", help="출력 .ics (기본: 입력 이름.ics)")
    ap.add_argument("--outdir", help="--split 때 출력 폴더")
    ap.add_argument("--check", action="store_true", help="파일을 만들지 않고 변환 결과만 출력")
    a = ap.parse_args()

    h, rows = read_table(a.file)
    c = {k: next((x for x in h if x in v), None) for k, v in COLS.items()}
    events, errors = [], []
    for i, r in enumerate(rows, 2):
        title = str(r[c["제목"]]).strip()
        if not title:
            continue
        d1, d2, t_in_date = parse_dates(r[c["날짜"]], a.year)
        if not d1:
            errors.append(f"{i}행 '{title}': 날짜 '{r[c['날짜']]}' 를 읽지 못함")
            continue
        st_raw = str(r[c["시작"]]) if c["시작"] else ""
        en_raw = str(r[c["종료"]]) if c["종료"] else ""
        if re.search(r"[~∼〜–-]", st_raw) and not en_raw:
            st_raw, en_raw = re.split(r"\s*[~∼〜–-]\s*", st_raw, maxsplit=1)
        if not st_raw:  # 날짜 칸에 '3/2 14:00' 처럼 시간이 같이 있는 경우
            m = re.search(r"(오전|오후)?\s*\d{1,2}\s*[:시]\s*\d{0,2}", str(r[c["날짜"]]))
            st_raw = m.group() if m else ""
        st = parse_time(st_raw) if st_raw else ((t_in_date.hour, t_in_date.minute) if t_in_date else None)
        en = parse_time(en_raw) if en_raw else None
        ev = {"제목": title, "장소": r[c["장소"]] if c["장소"] else "", "메모": r[c["메모"]] if c["메모"] else "",
              "대상": str(r[c["대상"]]) if c["대상"] else "", "행": i}
        if a.split and a.split in r:
            ev["대상"] = str(r[a.split])
        if st is None:
            ev.update(allday=True, start=d1, end=d2)
        else:
            s = datetime(d1.year, d1.month, d1.day, *st)
            if en:
                e = datetime(d2.year, d2.month, d2.day, *en)
                if en and "오후" not in en_raw and "오전" not in en_raw and e <= s and en[0] < 12:
                    e += timedelta(hours=12)  # '2시~4시' 같이 오후 생략
            else:
                e = s + timedelta(minutes=a.duration)
            if e <= s:
                errors.append(f"{i}행 '{title}': 종료가 시작보다 빠름 → 길이 {a.duration}분으로 처리")
                e = s + timedelta(minutes=a.duration)
            ev.update(allday=False, start=s, end=e)
        events.append(ev)

    if not events:
        sys.exit("오류: 변환된 일정이 없습니다.\n" + "\n".join(errors))
    events.sort(key=lambda e: (e["start"] if isinstance(e["start"], datetime) else datetime.combine(e["start"], datetime.min.time())))
    print(f"# 캘린더 변환\n\n- 일정 {len(events)}건 (종일 {sum(e['allday'] for e in events)} · 시간 지정 {sum(not e['allday'] for e in events)})"
          + (f" · 알림 {', '.join(f'{m}분 전' for m in a.alarm)}" if a.alarm else ""))
    for err in errors:
        print(f"- 확인 필요: {err}")
    print("\n| 날짜 | 시간 | 제목 | 장소 |\n|---|---|---|---|")
    wd = "월화수목금토일"
    for e in events:
        if e["allday"]:
            dd = f"{e['start']:%Y-%m-%d}({wd[e['start'].weekday()]})" + (f" ~ {e['end']:%m-%d}" if e["end"] != e["start"] else "")
            tt = "종일"
        else:
            dd, tt = f"{e['start']:%Y-%m-%d}({wd[e['start'].weekday()]})", f"{e['start']:%H:%M}~{e['end']:%H:%M}"
        print(f"| {dd} | {tt} | {e['제목']} | {e['장소']} |")
    if a.check:
        return

    groups = {"": events}
    if a.split:
        groups = {}
        for e in events:
            for who in [x.strip() for x in re.split(r"[,/·]", e["대상"]) if x.strip()] or ["공통"]:
                groups.setdefault(who, []).append(e)
    base = Path(a.file).stem
    for g, evs in groups.items():
        if a.split:
            outdir = Path(a.outdir or f"{base}_캘린더")
            outdir.mkdir(parents=True, exist_ok=True)
            path = outdir / f"{re.sub(r'[^0-9A-Za-z가-힣_-]', '_', g)}.ics"
        else:
            path = Path(a.out or f"{base}.ics")
        path.write_bytes(build(evs, (a.name or base) + (f" - {g}" if g else ""), a.alarm).encode("utf-8"))
        print(f"\n저장: {path} ({len(evs)}건)")


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: calendar-ics-maker

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
