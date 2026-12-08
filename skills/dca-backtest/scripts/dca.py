#!/usr/bin/env python3
"""적립식 투자 시뮬레이터: 과거 가격 CSV로 '매달 일정 금액을 샀다면'의 결과를 계산한다.

사용 예:
  python dca.py 가격.csv --monthly 50만
  python dca.py SPY.csv --monthly 50만 --start 2015-01 --end 2024-12 --fee 0.25 --fractional
  python dca.py 가격.csv --monthly 30만 --initial 1000만 --window 5 --out 결과.xlsx
  python dca.py A.csv --monthly 50만 --compare B.csv          # 두 자산 같은 조건 비교

가격 CSV: 날짜 + 가격 열. 'Adj Close'(배당 재투자 반영) > 'Close' > '종가' 순으로 고른다.
  야후 파이낸스(Date, Close, Adj Close), 인베스팅닷컴 한국어(날짜, 종가), 증권사 HTS 내보내기 모두 가능.
  해외 자산 가격은 그 나라 통화 기준이다(환율 변동 미반영). 원화 환산 결과가 필요하면 원화 가격 CSV를 넣는다.
계산: 매달 --day 일(휴장이면 다음 거래일)에 매수. 기본은 정수 주(남는 돈은 다음 달로), --fractional 은 소수점 매수.
지표: 투자 원금, 평가액, 수익률, 연환산 수익률(XIRR, 돈 넣은 시점 반영), 최대 낙폭(MDD), 원금 손실 기간, 일시 투자 비교.
과거 결과는 미래 수익을 보장하지 않는다.
"""
import argparse, csv, io, math, re, sys
from datetime import date, datetime
from pathlib import Path


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def money(s):
    s = str(s).replace(",", "").replace("원", "").strip()
    total, rest = 0.0, s
    for u, m in (("억", 1e8), ("만", 1e4)):
        if u in rest:
            head, rest = rest.split(u, 1)
            total += float(head or 1) * m
    return total + (float(rest) if rest else 0)


def to_date(s):
    if isinstance(s, (datetime, date)):
        return s if isinstance(s, date) and not isinstance(s, datetime) else s.date()
    s = str(s)
    m = re.search(r"(\d{4})\D{1,3}(\d{1,2})\D{1,3}(\d{1,2})", s)
    if m:
        return date(*map(int, m.groups()))
    m = re.fullmatch(r"(\d{4})(\d{2})(\d{2})", s.strip())
    if m:
        return date(*map(int, m.groups()))
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", s)  # 미국식 MM/DD/YYYY
    if m:
        return date(int(m.group(3)), int(m.group(1)), int(m.group(2)))
    return None


def load_prices(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [list(r) for r in ws.iter_rows(values_only=True)]
    else:
        rows = list(csv.reader(io.StringIO(decode(p.read_bytes()))))
    rows = [r for r in rows if r and any(str(c or "").strip() for c in r)]
    hi = next((i for i, r in enumerate(rows[:10]) if any(str(c).strip() in ("Date", "날짜", "일자", "date", "기준일") for c in r)), 0)
    h = [str(c or "").strip() for c in rows[hi]]
    dcol = next((j for j, c in enumerate(h) if c in ("Date", "날짜", "일자", "date", "기준일")), 0)
    pcol = next((j for name in ("Adj Close", "adj_close", "수정종가", "Close", "close", "종가", "현재가", "Price", "가격", "기준가")
                 for j, c in enumerate(h) if c == name), None)
    if pcol is None:
        sys.exit(f"오류: {p.name} 에서 가격 열(Adj Close/Close/종가)을 찾지 못했습니다. 열: {h}")
    data = {}
    for r in rows[hi + 1:]:
        if len(r) <= max(dcol, pcol):
            continue
        d = to_date(r[dcol])
        try:
            v = float(str(r[pcol]).replace(",", ""))
        except ValueError:
            continue
        if d and v > 0:
            data[d] = v
    if len(data) < 30:
        sys.exit(f"오류: {p.name} 에서 읽은 가격이 {len(data)}개뿐입니다.")
    return sorted(data.items()), h[pcol]


def xirr(flows):
    """flows: [(date, amount)] 투자는 음수, 평가액은 양수. 이분법."""
    if not flows:
        return None
    d0 = flows[0][0]
    f = lambda r: sum(a / (1 + r) ** ((d - d0).days / 365.25) for d, a in flows)
    lo, hi = -0.99, 10.0
    if f(lo) * f(hi) > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def simulate(prices, monthly, day, fee, fractional, initial=0.0, start=None, end=None):
    pts = [(d, v) for d, v in prices if (not start or d >= start) and (not end or d <= end)]
    if len(pts) < 2:
        return None
    shares, cash, invested = 0.0, 0.0, 0.0
    flows, hist, buys = [], [], []
    bought_months = set()
    first = True
    for d, px in pts:
        key = (d.year, d.month)
        amt = 0.0
        if first and initial:
            amt += initial
        if key not in bought_months and d.day >= min(day, 28) or (key not in bought_months and first):
            amt += monthly
            bought_months.add(key)
        first = False
        if amt:
            invested += amt
            flows.append((d, -amt))
            cash += amt
            unit = px * (1 + fee / 100)
            q = cash / unit if fractional else math.floor(cash / unit)
            if q > 0:
                shares += q
                cash -= q * unit
                buys.append((d, px, q))
        hist.append((d, shares * px + cash, invested, px))
    last_d, last_px = pts[-1]
    value = shares * last_px + cash
    flows.append((last_d, value))
    peak, mdd, mdd_at, peak_at = 0.0, 0.0, None, None
    under, longest, cur_start = 0, (0, None, None), None
    for d, v, inv, _ in hist:
        if v > peak:
            peak, peak_at = v, d
        dd = v / peak - 1 if peak else 0
        if dd < mdd:
            mdd, mdd_at = dd, (peak_at, d)
        if v < inv:
            cur_start = cur_start or d
            span = (d - cur_start).days
            if span > longest[0]:
                longest = (span, cur_start, d)
        else:
            cur_start = None
    avg_cost = (invested - cash) / shares if shares else None
    return {"start": pts[0][0], "end": last_d, "invested": invested, "value": value, "shares": shares, "cash": cash,
            "ret": value / invested - 1 if invested else 0, "xirr": xirr(flows), "mdd": mdd, "mdd_at": mdd_at,
            "underwater": longest, "avg_cost": avg_cost, "last_px": last_px, "hist": hist, "buys": len(buys), "first_px": pts[0][1]}


def lump(prices, total, fee, start, end):
    pts = [(d, v) for d, v in prices if (not start or d >= start) and (not end or d <= end)]
    d0, p0 = pts[0]
    d1, p1 = pts[-1]
    val = total / (p0 * (1 + fee / 100)) * p1
    yrs = (d1 - d0).days / 365.25
    return val, (val / total) ** (1 / yrs) - 1 if yrs > 0 else None


def won(x):
    return f"{x:,.0f}"


def ym(s, endofmonth=False):
    if not s:
        return None
    import calendar
    y, m = map(int, s.split("-")[:2])
    return date(y, m, calendar.monthrange(y, m)[1] if endofmonth else 1)


def report(name, r, monthly, lump_res, col):
    yrs = (r["end"] - r["start"]).days / 365.25
    print(f"## {name} ({col} 기준)\n")
    print(f"- 기간 {r['start']} ~ {r['end']} ({yrs:.1f}년) · 매수 {r['buys']}회 · 매달 {won(monthly)}")
    print(f"- 투자 원금 {won(r['invested'])} → 평가액 **{won(r['value'])}** (수익률 {r['ret']:+.1%}, 손익 {won(r['value'] - r['invested'])})")
    print(f"- 연환산 수익률(XIRR) **{r['xirr']:.2%}**" if r["xirr"] is not None else "- 연환산 수익률: 계산 불가")
    if r["avg_cost"]:
        print(f"- 평균 매수가 {r['avg_cost']:,.2f} · 마지막 가격 {r['last_px']:,.2f} · 첫 가격 {r['first_px']:,.2f}")
    if r["mdd_at"]:
        print(f"- 최대 낙폭(평가액 기준) {r['mdd']:.1%} ({r['mdd_at'][0]} 고점 → {r['mdd_at'][1]} 저점)")
    if r["underwater"][0]:
        print(f"- 원금보다 평가액이 낮았던 가장 긴 기간: {r['underwater'][0] / 30.4:.0f}개월 ({r['underwater'][1]} ~ {r['underwater'][2]})")
    if lump_res:
        print(f"- 비교: 같은 원금 {won(r['invested'])}을 첫날 한 번에 넣었다면 {won(lump_res[0])} (연 {lump_res[1]:.2%})")
    print()


def main():
    ap = argparse.ArgumentParser(description="적립식 투자 시뮬레이터")
    ap.add_argument("prices")
    ap.add_argument("--monthly", required=True, help="월 투자액")
    ap.add_argument("--initial", default="0", help="첫 달 일시 투자액")
    ap.add_argument("--day", type=int, default=1, help="매수일(해당 일 이후 첫 거래일)")
    ap.add_argument("--start", help="시작 YYYY-MM")
    ap.add_argument("--end", help="끝 YYYY-MM")
    ap.add_argument("--fee", type=float, default=0.015, help="매수 수수료(%%)")
    ap.add_argument("--fractional", action="store_true", help="소수점 매수")
    ap.add_argument("--window", type=int, help="N년 적립을 시작 월마다 돌려 결과 분포를 봄")
    ap.add_argument("--compare", help="비교할 두 번째 가격 CSV")
    ap.add_argument("--out", help="월별 기록 저장(.xlsx/.csv)")
    a = ap.parse_args()

    monthly, initial = money(a.monthly), money(a.initial)
    s, e = ym(a.start), ym(a.end, True)
    prices, col = load_prices(a.prices)
    print(f"# 적립식 투자 시뮬레이션\n\n- 자료: {Path(a.prices).name} · {prices[0][0]} ~ {prices[-1][0]} · 매수 수수료 {a.fee}% · "
          f"{'소수점' if a.fractional else '정수 주(남는 돈 이월)'} 매수\n- 세금·환율·배당(Adj Close가 아니면 미반영)은 계산에 없음\n")
    r = simulate(prices, monthly, a.day, a.fee, a.fractional, initial, s, e)
    if not r:
        sys.exit("오류: 기간 안에 가격이 없습니다.")
    report(Path(a.prices).stem, r, monthly, lump(prices, r["invested"], a.fee, s, e), col)

    if a.compare:
        p2, c2 = load_prices(a.compare)
        s2 = max(s or prices[0][0], p2[0][0], prices[0][0])
        e2 = min(e or prices[-1][0], p2[-1][0], prices[-1][0])
        r1 = simulate(prices, monthly, a.day, a.fee, a.fractional, initial, s2, e2)
        r2 = simulate(p2, monthly, a.day, a.fee, a.fractional, initial, s2, e2)
        print(f"## 같은 기간 비교 ({s2} ~ {e2})\n\n| 자산 | 원금 | 평가액 | 수익률 | XIRR | MDD |\n|---|---|---|---|---|---|")
        for n, x in ((Path(a.prices).stem, r1), (Path(a.compare).stem, r2)):
            print(f"| {n} | {won(x['invested'])} | {won(x['value'])} | {x['ret']:+.1%} | {x['xirr']:.2%} | {x['mdd']:.1%} |")
        print()

    if a.window:
        print(f"## {a.window}년 적립, 시작 시점별 결과\n")
        res = []
        months = sorted({(d.year, d.month) for d, _ in prices})
        for y, m in months:
            st = date(y, m, 1)
            en_y, en_m = y + a.window, m
            en = date(en_y, en_m, 1)
            if en > prices[-1][0]:
                break
            x = simulate(prices, monthly, a.day, a.fee, a.fractional, initial, st, en)
            if x and x["xirr"] is not None:
                res.append((st, x["xirr"], x["ret"]))
        if res:
            xs = sorted(v for _, v, _ in res)
            worst, best = min(res, key=lambda t: t[1]), max(res, key=lambda t: t[1])
            loss = sum(1 for _, _, rt in res if rt < 0)
            print(f"- 시작 시점 {len(res)}개 · XIRR 최저 {worst[1]:.2%}({worst[0]:%Y-%m} 시작) · 중앙 {xs[len(xs) // 2]:.2%} · 최고 {best[1]:.2%}({best[0]:%Y-%m} 시작)")
            print(f"- {a.window}년 뒤 원금 손실로 끝난 경우: {loss}개 ({loss / len(res):.0%})\n")
        else:
            print(f"- 자료 기간이 {a.window}년보다 짧아 계산할 수 없음\n")

    yearly = {}
    for d, v, inv, px in r["hist"]:
        yearly[d.year] = (v, inv)
    print("## 연말 기준\n\n| 연도 | 누적 원금 | 평가액 | 누적 수익률 |\n|---|---|---|---|")
    for y, (v, inv) in yearly.items():
        print(f"| {y} | {won(inv)} | {won(v)} | {v / inv - 1:+.1%} |")

    if a.out:
        rows = [["날짜", "가격", "누적 원금", "평가액"]] + [[d, px, round(inv), round(v)] for d, v, inv, px in r["hist"]]
        if a.out.endswith(".xlsx"):
            from openpyxl import Workbook
            wb = Workbook()
            ws = wb.active
            for row in rows:
                ws.append(row)
            wb.save(a.out)
        else:
            with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
                csv.writer(f).writerows(rows)
        print(f"\n저장: {a.out}")


if __name__ == "__main__":
    main()
