#!/usr/bin/env python3
"""여행 일정·예산 점검: 일정표로 하루 시간표(도착·출발 시각), 일정이 너무 빡빡하거나 늦게 끝나는 날, 하루 이동 시간,
분류별 예산·1인당·하루 비용, 예산 대비 남는 돈, 예약이 필요한 곳을 계산한다. 캘린더(.ics)로도 내보낸다.

사용 예:
  python trip_check.py 일정.csv --people 4 --budget 1200000
  python trip_check.py 일정.csv --people 4 --budget 120만 --start 09:00 --end 21:00 --max-move 120 --date 2026-12-24 --ics 여행.ics --out 여행.xlsx

일정 열: 일차, 장소, 머무는시간(분), 이동(분: 이 장소까지 오는 시간), 비용(원: 일행 전체), 분류(숙박/식비/교통/입장/기타)
  선택: 시작(그날 첫 일정 시각 09:30 처럼), 예약(예), 운영시간(10:00-18:00), 메모
"""
import argparse, csv, io, re, sys
from collections import defaultdict
from datetime import date, datetime, timedelta, timezone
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
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(r)]
    hi = next((i for i, r in enumerate(rows[:10]) if "장소" in r), None)
    if hi is None:
        sys.exit("오류: '장소' 열이 필요합니다.")
    h = rows[hi]
    return [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def money(s):
    s = str(s).replace(",", "").replace("원", "").replace(" ", "")
    m = re.fullmatch(r"(?:(\d+(?:\.\d+)?)만)?(\d+)?", s)
    if m and any(m.groups()):
        return float(m.group(1) or 0) * 1e4 + float(m.group(2) or 0)
    try:
        return float(s) if s else 0.0
    except ValueError:
        return 0.0


def minutes(s, default=0):
    s = str(s).strip()
    m = re.fullmatch(r"(?:(\d+(?:\.\d+)?)\s*시간)?\s*(?:(\d+)\s*분?)?", s)
    if s and m and any(m.groups()):
        return int(float(m.group(1) or 0) * 60 + int(m.group(2) or 0))
    return default


def hm(s):
    m = re.match(r"(\d{1,2}):(\d{2})", str(s))
    return int(m.group(1)) * 60 + int(m.group(2)) if m else None


def clock(t):
    return f"{t // 60 % 24:02d}:{t % 60:02d}" + (" (+1)" if t >= 24 * 60 else "")


def main():
    ap = argparse.ArgumentParser(description="여행 일정·예산 점검")
    ap.add_argument("file")
    ap.add_argument("--people", type=int, default=1)
    ap.add_argument("--budget", help="총예산 (120만, 1200000)")
    ap.add_argument("--start", default="09:00", help="하루 첫 일정 기본 시각")
    ap.add_argument("--end", default="21:00", help="이 시각을 넘기면 '늦게 끝남'")
    ap.add_argument("--max-move", type=int, default=150, help="하루 이동 시간 상한(분)")
    ap.add_argument("--buffer", type=int, default=10, help="장소마다 더할 여유 시간(분)")
    ap.add_argument("--date", help="1일차 날짜 (캘린더 내보내기용)")
    ap.add_argument("--ics")
    ap.add_argument("--out")
    a = ap.parse_args()

    rows = read_rows(a.file)
    days = defaultdict(list)
    cost = defaultdict(float)
    reserve, closed, bad = [], [], []
    last_day = 1
    for r in rows:
        place = r.get("장소", "").strip()
        if not place:
            continue
        d = int(re.sub(r"\D", "", r.get("일차", "")) or last_day)
        last_day = d
        item = {"place": place, "stay": minutes(r.get("머무는시간", ""), 60), "move": minutes(r.get("이동", ""), 0),
                "cost": money(r.get("비용", "")), "cat": r.get("분류", "").strip() or "기타",
                "start": hm(r.get("시작", "")), "reserve": r.get("예약", "").strip() in ("예", "O", "필요", "y"),
                "hours": r.get("운영시간", "").strip(), "memo": r.get("메모", "").strip()}
        days[d].append(item)
        cost[item["cat"]] += item["cost"]

    end_lim, base = hm(a.end), hm(a.start)
    timeline, day_stats = [], []
    for d in sorted(days):
        t = None
        move_sum = 0
        for it in days[d]:
            if t is None:
                t = it["start"] if it["start"] is not None else base
            else:
                if it["start"] is not None and it["start"] > t + it["move"]:
                    t = it["start"] - it["move"]  # 정해진 시각(예약 등)까지 기다림
                t += it["move"]
            move_sum += it["move"]
            arrive = t
            leave = t + it["stay"] + (0 if it["cat"] == "숙박" else a.buffer)
            it.update(arrive=arrive, leave=leave)
            if it["hours"] and it["cat"] != "숙박":
                o, c = (hm(x) for x in it["hours"].split("-")) if "-" in it["hours"] else (None, None)
                if o is not None and c is not None and (arrive < o or arrive + it["stay"] > c):
                    closed.append(f"{d}일차 {it['place']}: 도착 {clock(arrive)}, 운영 {it['hours']} → 시간 조정")
            if it["reserve"]:
                reserve.append(f"{d}일차 {clock(arrive)} {it['place']}")
            t = leave if it["cat"] != "숙박" else t
        last = [x for x in days[d] if x["cat"] != "숙박"]
        finish = last[-1]["leave"] if last else base
        day_stats.append({"d": d, "move": move_sum, "finish": finish, "n": len(last), "cost": sum(x["cost"] for x in days[d])})
        if finish > end_lim:
            bad.append(f"{d}일차: {clock(finish)}에 끝남 (기준 {a.end}) → 한 곳 빼거나 다음 날로")
        if move_sum > a.max_move:
            bad.append(f"{d}일차: 이동 {move_sum}분 (기준 {a.max_move}분) → 가까운 곳끼리 묶기")

    total = sum(cost.values())
    budget = money(a.budget) if a.budget else None
    print(f"# 여행 일정·예산 점검 ({len(days)}일 · {a.people}명)\n")
    if budget:
        left = budget - total
        print(f"**총비용 {total:,.0f}원 / 예산 {budget:,.0f}원 ({total / budget * 100:.0f}%)** · "
              + (f"남는 돈 {left:,.0f}원" if left >= 0 else f"⚠ {-left:,.0f}원 초과"))
    else:
        print(f"**총비용 {total:,.0f}원**")
    print(f"- 1인당 {total / a.people:,.0f}원 · 하루 평균 {total / max(len(days), 1):,.0f}원\n")
    print("| 분류 | 금액 | 비중 |\n|---|---:|---:|")
    for c, v in sorted(cost.items(), key=lambda x: -x[1]):
        print(f"| {c} | {v:,.0f} | {v / total * 100 if total else 0:.0f}% |")

    for s in day_stats:
        d = s["d"]
        label = ""
        if a.date:
            dd = datetime.strptime(a.date, "%Y-%m-%d").date() + timedelta(days=d - 1)
            label = f" ({dd.month}/{dd.day} {'월화수목금토일'[dd.weekday()]})"
        print(f"\n## {d}일차{label} · 이동 {s['move']}분 · {clock(s['finish'])} 끝 · {s['cost']:,.0f}원\n")
        print("| 도착 | 장소 | 머묾 | 이동 | 비용 |\n|---|---|---:|---:|---:|")
        for it in days[d]:
            flag = " 📌예약" if it["reserve"] else ""
            print(f"| {clock(it['arrive'])} | {it['place']}{flag} | {it['stay']}분 | {it['move']}분 | {it['cost']:,.0f} |")

    print("\n## 확인할 것\n")
    notes = bad + closed
    if reserve:
        notes.append("예약 필요: " + ", ".join(reserve))
    if budget and total > budget:
        top = sorted((it for d in days for it in days[d]), key=lambda x: -x["cost"])[:3]
        notes.append("예산 초과 → 큰 비용부터 검토: " + ", ".join(f"{x['place']} {x['cost']:,.0f}원" for x in top))
    print("\n".join(f"- {n}" for n in notes) if notes else "- 일정·예산 모두 기준 안입니다.")
    print(f"\n※ 이동 시간은 입력값 기준이며 장소마다 여유 {a.buffer}분을 더했습니다. 운영시간·휴무·가격은 출발 전 공식 안내로 확인하세요.")

    if a.ics:
        if not a.date:
            sys.exit("오류: --ics 는 --date(1일차 날짜)가 필요합니다.")
        d0 = datetime.strptime(a.date, "%Y-%m-%d")
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//songpro//plan-trip//KO", "CALSCALE:GREGORIAN"]
        for d in sorted(days):
            for i, it in enumerate(days[d]):
                if it["cat"] == "숙박":
                    continue
                s = d0 + timedelta(days=d - 1, minutes=it["arrive"])
                e = s + timedelta(minutes=it["stay"])
                esc = lambda x: x.replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")
                lines += ["BEGIN:VEVENT", f"UID:trip-{d}-{i}-{stamp}@songpro", f"DTSTAMP:{stamp}",
                          f"DTSTART;TZID=Asia/Seoul:{s:%Y%m%dT%H%M%S}", f"DTEND;TZID=Asia/Seoul:{e:%Y%m%dT%H%M%S}",
                          f"SUMMARY:{esc(it['place'])}", f"DESCRIPTION:{esc(it['memo'] or it['cat'])}", "END:VEVENT"]
        lines.append("END:VCALENDAR")
        Path(a.ics).write_text("\r\n".join(lines) + "\r\n", encoding="utf-8")
        print(f"캘린더: {a.ics} (구글·아이폰 캘린더에서 가져오기)")
    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook(); ws = wb.active; ws.title = "일정"
        ws.append(["일차", "도착", "장소", "머묾(분)", "이동(분)", "분류", "비용", "예약"])
        for d in sorted(days):
            for it in days[d]:
                ws.append([d, clock(it["arrive"]), it["place"], it["stay"], it["move"], it["cat"], it["cost"], "예" if it["reserve"] else ""])
        w2 = wb.create_sheet("예산")
        w2.append(["분류", "금액"])
        for c, v in cost.items():
            w2.append([c, v])
        w2.append(["합계", total]); w2.append(["1인당", round(total / a.people)])
        if budget:
            w2.append(["예산", budget]); w2.append(["남는 돈", budget - total])
        for sh in (ws, w2):
            for c in sh[1]:
                c.font = Font(bold=True)
        ws.column_dimensions["C"].width = 24
        wb.save(a.out)
        print(f"파일: {a.out}")


if __name__ == "__main__":
    main()
