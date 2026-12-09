#!/usr/bin/env python3
"""해외주식 양도소득세 계산: 결제일 기준환율로 원화 환산, 선입선출(또는 이동평균) 취득가, 주가 차익과 환차손익 분리,
연간 손익 통산, 기본공제 250만원, 세율 22%(지방소득세 포함), 국내시장 복귀계좌(RIA) 감면(선택), 남은 공제 활용 계산.

사용 예:
  python fx_tax.py 거래내역.csv --rates 환율.csv
  python fx_tax.py 거래내역.csv --rates 환율.csv --year 2026 --method avg --out 양도세.xlsx
  python fx_tax.py 거래내역.csv --rates 환율.csv --price AAPL=232.5 --price TSLA=410 --fx-now 1398

거래내역 열: 체결일, (결제일), 종목, 구분(매수/매도), 수량, 단가, (통화: 기본 USD), (수수료: 외화), (환율), (계좌: RIA 표시)
  - 결제일이 없으면 체결일에서 계산한다: USD T+1(2024-05-28 이후), 그 전과 다른 통화 T+2. 주말만 건너뛰고 휴일은 모른다 → 확인 필요.
  - 환율 열이 있으면 그 값을 쓰고, 없으면 --rates 파일(날짜, 환율)에서 결제일 환율을 찾는다. 결제일 환율이 없으면 직전 영업일 값을 쓰고 표시한다.
환율 파일 열: 날짜, (통화), 환율  ← 서울외국환중개 매매기준율 권장
세율·공제는 RULES 에 모아 두었다. 신고용 확정 계산이 아니다. 증권사 양도세 계산서·국세청 안내로 확인한다.
"""
import argparse, csv, io, re, sys
from collections import defaultdict, deque
from datetime import date, datetime, timedelta
from math import isfinite
from pathlib import Path

RULES = {
    "기본공제": 2_500_000,          # 국내 과세대상 주식 양도분과 합쳐 연 1회
    "세율": 0.20, "지방세율": 0.02,
    "T1_시작": date(2024, 5, 28),   # 미국 T+1 결제 시작일
    # RIA(국내시장 복귀계좌) 감면율: 매도일 구간별 양도소득금액 공제율 ※ 확인 필요
    "RIA_구간": [((1, 1), (5, 31), 1.0), ((6, 1), (7, 31), 0.8), ((8, 1), (12, 31), 0.5)],
    "RIA_연도": 2026, "RIA_매도한도": 50_000_000,
}
C = {"체결일": ("체결일", "거래일", "매매일", "일자", "날짜"), "결제일": ("결제일",), "종목": ("종목", "종목명", "티커", "Ticker", "Symbol"),
     "구분": ("구분", "매매구분", "거래구분", "Side"), "수량": ("수량", "Qty", "Quantity"), "단가": ("단가", "가격", "체결단가", "Price"),
     "통화": ("통화", "Currency"), "수수료": ("수수료", "Fee", "Commission", "수수료+세금"), "환율": ("환율", "적용환율"), "계좌": ("계좌", "계좌구분")}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_table(path, need):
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
    rows = [r for r in rows if any(c for c in r)]
    hi = next((i for i, r in enumerate(rows[:20]) if any(c in need for c in r)), None)
    if hi is None:
        sys.exit(f"오류: {p.name} 에서 '{need[0]}' 열을 찾지 못했습니다.")
    h = rows[hi]
    return h, [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def num(s):
    s = str(s).replace(",", "").replace("$", "").replace("원", "").strip()
    try:
        return float(s) if s else None
    except ValueError:
        return None


def pdate(s):
    s = str(s).strip()[:10]
    for f in ("%Y-%m-%d", "%Y.%m.%d", "%Y/%m/%d", "%Y%m%d"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None


def settle(trade, cur):
    days = 1 if cur == "USD" and trade >= RULES["T1_시작"] else 2
    d = trade
    while days:
        d += timedelta(days=1)
        if d.weekday() < 5:
            days -= 1
    return d


def load_rates(path):
    rates = defaultdict(dict)
    if not path:
        return rates
    h, rows = read_table(path, ("날짜", "일자", "Date"))
    cd = next(c for c in h if c in ("날짜", "일자", "Date"))
    cr = next((c for c in h if c in ("환율", "매매기준율", "기준환율", "Rate")), None)
    cc = next((c for c in h if c in ("통화", "Currency")), None)
    if not cr:
        sys.exit("오류: 환율 파일에 '환율'(또는 매매기준율) 열이 필요합니다.")
    for r in rows:
        d, v = pdate(r[cd]), num(r[cr])
        if d and v:
            rates[(r[cc].upper() if cc and r[cc] else "USD")][d] = v
    return rates


def rate_on(rates, cur, d):
    table = rates.get(cur, {})
    if d in table:
        return table[d], False
    prev = [x for x in table if x <= d]
    if prev and (d - max(prev)).days <= 7:
        return table[max(prev)], True
    return None, False


def ria_rate(d):
    if d.year != RULES["RIA_연도"]:
        return 0.0
    for (m1, d1), (m2, d2), r in RULES["RIA_구간"]:
        if date(d.year, m1, d1) <= d <= date(d.year, m2, d2):
            return r
    return 0.0


def main():
    ap = argparse.ArgumentParser(description="해외주식 양도소득세 계산")
    ap.add_argument("file")
    ap.add_argument("--rates", help="환율 파일(날짜, 환율)")
    ap.add_argument("--year", type=int, help="과세연도(기본: 마지막 매도 결제일의 연도)")
    ap.add_argument("--method", choices=["fifo", "avg"], default="fifo", help="fifo=선입선출(기본), avg=이동평균")
    ap.add_argument("--other-gain", type=float, default=0, help="같은 해 국내 과세대상 주식 양도차익(원). 기본공제를 함께 쓴다")
    ap.add_argument("--ria-scenario", action="store_true", help="RIA 요건을 충족한다고 가정한 별도 참고 세액 표시")
    ap.add_argument("--price", action="append", default=[], help="남은 보유 현재가 'AAPL=232.5'")
    ap.add_argument("--fx-now", type=float, help="현재 환율(남은 보유 평가용)")
    ap.add_argument("--out")
    a = ap.parse_args()

    h, rows = read_table(a.file, C["체결일"])
    c = {k: next((x for x in h if x in v), None) for k, v in C.items()}
    for k in ("체결일", "종목", "구분", "수량", "단가"):
        if not c[k]:
            sys.exit(f"오류: 거래내역에 '{k}' 열이 필요합니다.")
    rates = load_rates(a.rates)
    trades, warn, invalid, need_rates = [], [], [], set()
    for i, r in enumerate(rows, 1):
        td = pdate(r[c["체결일"]])
        ticker = r[c["종목"]].upper()
        if not td:
            if r[c["체결일"]] in ("합계", "총계", "소계") and not r[c["구분"]]:
                continue
            invalid.append(f"{i}번째 거래: 체결일을 확인해 주세요.")
            continue
        cur = (r[c["통화"]].upper() if c["통화"] and r[c["통화"]] else "USD")
        sd = pdate(r[c["결제일"]]) if c["결제일"] and r[c["결제일"]] else None
        guessed = sd is None
        sd = sd or settle(td, cur)
        side = r[c["구분"]]
        side = "매수" if re.search(r"매수|buy|입고", side, re.I) else "매도" if re.search(r"매도|sell|출고", side, re.I) else None
        if not side:
            invalid.append(f"{i}번째 거래: 구분 '{r[c['구분']]}'을 매수·매도로 읽지 못했습니다.")
            continue
        qty, px = num(r[c["수량"]]), num(r[c["단가"]])
        if not ticker or any(value is None or not isfinite(value) or value <= 0 for value in (qty, px)):
            invalid.append(f"{i}번째 거래: 종목, 수량, 단가를 확인해 주세요.")
            continue
        fee = num(r[c["수수료"]]) if c["수수료"] else 0
        fx = num(r[c["환율"]]) if c["환율"] else None
        if c["수수료"] and r[c["수수료"]] and (fee is None or not isfinite(fee) or fee < 0):
            invalid.append(f"{i}번째 거래: 수수료를 확인해 주세요.")
            continue
        approx = False
        if not fx:
            fx, approx = rate_on(rates, cur, sd)
        if not fx:
            need_rates.add((cur, sd))
            continue
        if not isfinite(fx) or fx <= 0:
            invalid.append(f"{i}번째 거래: 양수 환율이 필요합니다.")
            continue
        if approx:
            warn.append(f"{i}행 {r[c['종목']]}: {sd} 환율이 없어 직전 영업일 환율 사용")
        trades.append({"i": i, "td": td, "sd": sd, "guessed": guessed, "tic": ticker, "side": side,
                       "qty": qty, "px": px, "fee": fee or 0, "fx": fx, "cur": cur,
                       "ria": bool(c["계좌"] and "RIA" in r[c["계좌"]].upper())})
    if invalid:
        sys.exit("산출 보류: 거래내역을 수정한 뒤 다시 계산해 주세요.\n" + "\n".join(invalid))
    if need_rates:
        miss = sorted(need_rates)
        sys.exit("오류: 다음 결제일의 환율이 없습니다. 환율 파일에 추가하거나 거래내역에 '환율' 열을 넣어 주세요.\n"
                 + "\n".join(f"  {cur} {d}" for cur, d in miss[:30]))
    trades.sort(key=lambda t: (t["sd"], t["td"], 0 if t["side"] == "매수" else 1, t["i"]))
    year = a.year or max((t["sd"].year for t in trades if t["side"] == "매도"), default=date.today().year)

    lots = defaultdict(deque)   # fifo: [qty, 원화단가(수수료 포함), 외화단가]
    avg = defaultdict(lambda: [0.0, 0.0, 0.0])  # avg: 수량, 원화 총취득가, 외화 총취득가
    sales, missing_cost = [], []
    for t in trades:
        k = t["tic"]
        if t["side"] == "매수":
            krw = (t["qty"] * t["px"] + t["fee"]) * t["fx"]
            fc = t["qty"] * t["px"] + t["fee"]
            if a.method == "fifo":
                lots[k].append([t["qty"], krw / t["qty"], fc / t["qty"]])
            else:
                s = avg[k]
                s[0] += t["qty"]; s[1] += krw; s[2] += fc
            continue
        q = t["qty"]
        cost_krw = cost_fc = 0.0
        if a.method == "fifo":
            while q > 1e-9 and lots[k]:
                lot = lots[k][0]
                take = min(q, lot[0])
                cost_krw += take * lot[1]; cost_fc += take * lot[2]
                lot[0] -= take; q -= take
                if lot[0] <= 1e-9:
                    lots[k].popleft()
        else:
            s = avg[k]
            take = min(q, s[0])
            if take > 0:
                cost_krw += s[1] * take / s[0]; cost_fc += s[2] * take / s[0]
                s[1] -= s[1] * take / s[0]; s[2] -= s[2] * take / s[0]; s[0] -= take
            q -= take
        if q > 1e-9:
            message = f"{t['sd']} {k}: {q:g}주의 취득가를 확인할 수 없습니다 ({t['i']}번째 거래)."
            if t["sd"].year == year:
                missing_cost.append(message)
            else:
                warn.append(message)
            continue
        proceeds_fc = t["qty"] * t["px"]
        proceeds = proceeds_fc * t["fx"]
        sell_fee = t["fee"] * t["fx"]
        gain = proceeds - cost_krw - sell_fee
        # 분리: 주가 차익 = (매도 외화 - 매수 외화 - 매도수수료 외화) × 매도 환율, 나머지 = 환차손익
        price_part = (proceeds_fc - cost_fc - t["fee"]) * t["fx"]
        sales.append({**t, "proceeds": proceeds, "cost": cost_krw, "fee_krw": sell_fee, "gain": gain,
                      "price_part": price_part, "fx_part": gain - price_part})

    if missing_cost:
        sys.exit(
            f"산출 보류: {year}년 매도의 취득가가 누락됐습니다.\n"
            + "\n".join(missing_cost)
            + "\n과세연도 이전 매수·입고 내역과 원래 취득가를 추가한 뒤 다시 계산해 주세요."
        )

    ys = [s for s in sales if s["sd"].year == year]
    other = [s for s in sales if s["sd"].year != year]
    gains = sum(s["gain"] for s in ys if s["gain"] > 0)
    losses = sum(s["gain"] for s in ys if s["gain"] < 0)
    net = gains + losses
    # RIA 감면(양도소득금액 공제): RIA 표시 매도의 이익에 매도일 구간 공제율, 매도대금 5천만원 한도 비례
    ria_cut, ria_used = 0.0, 0.0
    for s in sorted((s for s in ys if s["ria"] and s["gain"] > 0), key=lambda s: s["sd"]):
        room = max(RULES["RIA_매도한도"] - ria_used, 0)
        share = min(s["proceeds"], room) / s["proceeds"] if s["proceeds"] else 0
        ria_used += min(s["proceeds"], room)
        ria_cut += s["gain"] * share * ria_rate(s["td"])
    income = max(net + a.other_gain, 0)
    taxable = max(income - RULES["기본공제"], 0)
    tax = taxable * RULES["세율"]
    local = taxable * RULES["지방세율"]

    print(f"# 해외주식 양도소득세 ({year}년 매도분 · 결제일 기준)\n")
    print(f"**납부 예상 세액: {tax + local:,.0f}원** (양도소득세 {tax:,.0f} + 지방소득세 {local:,.0f}) · 신고 기간 {year + 1}년 5월 1~31일\n")
    print(f"- 이익 합계 {gains:,.0f}원 · 손실 합계 {losses:,.0f}원 · 통산 양도차익 {net:,.0f}원")
    if a.other_gain:
        print(f"- 국내 과세대상 주식 양도차익 {a.other_gain:,.0f}원 합산 (기본공제 250만원을 함께 씀)")
    if a.ria_scenario and ria_cut:
        ria_taxable = max(taxable - ria_cut, 0)
        ria_tax = ria_taxable * (RULES["세율"] + RULES["지방세율"])
        print(f"- RIA 가정 시나리오: 예상 세액 {ria_tax:,.0f}원, 소득금액 공제 {ria_cut:,.0f}원. 요건과 감면율 확인 필요.")
    print(f"- 기본공제 {RULES['기본공제']:,.0f}원 → 과세표준 {taxable:,.0f}원 · 세율 {(RULES['세율'] + RULES['지방세율']) * 100:.0f}%")
    if ys:
        fxsum, pxsum = sum(s["fx_part"] for s in ys), sum(s["price_part"] for s in ys)
        print(f"- 차익의 출처: 주가 {pxsum:,.0f}원 · 환율 {fxsum:,.0f}원" + (" ← 환율 상승분도 과세 대상" if fxsum > 0 else ""))
    method = "선입선출" if a.method == "fifo" else "이동평균"
    print(f"\n## 매도 건별 ({method})\n\n| 결제일 | 종목 | 수량 | 매도 환율 | 양도가액 | 취득가액 | 매도비용 | 양도차익 | 주가분 | 환율분 |\n|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for s in ys:
        print(f"| {s['sd']}{'*' if s['guessed'] else ''} | {s['tic']}{' (RIA)' if s['ria'] else ''} | {s['qty']:g} | {s['fx']:,.2f} | {s['proceeds']:,.0f} | "
              f"{s['cost']:,.0f} | {s['fee_krw']:,.0f} | {s['gain']:,.0f} | {s['price_part']:,.0f} | {s['fx_part']:,.0f} |")
    if any(s["guessed"] for s in ys):
        print("\n\\* 결제일을 체결일에서 계산한 건(휴일 미반영). 증권사 거래내역의 결제일로 확인하세요.")
    if other:
        print(f"\n※ {year}년이 아닌 해에 결제된 매도 {len(other)}건은 제외 (연말 체결·다음 해 결제 건은 다음 해 소득)")

    # 남은 보유와 공제 여유
    left = {}
    for k in set(list(lots) + list(avg)):
        if a.method == "fifo":
            q = sum(l[0] for l in lots[k]); krw = sum(l[0] * l[1] for l in lots[k])
        else:
            q, krw = avg[k][0], avg[k][1]
        if q > 1e-9:
            left[k] = (q, krw)
    prices = {p.split("=")[0].strip().upper(): float(p.split("=")[1]) for p in a.price}
    if left:
        print("\n## 남은 보유\n\n| 종목 | 수량 | 원화 취득가 | 평가액 | 평가손익 |\n|---|---:|---:|---:|---:|")
        unreal = {}
        for k, (q, krw) in sorted(left.items()):
            if k in prices and a.fx_now:
                val = q * prices[k] * a.fx_now
                unreal[k] = val - krw
                print(f"| {k} | {q:g} | {krw:,.0f} | {val:,.0f} | {val - krw:,.0f} |")
            else:
                print(f"| {k} | {q:g} | {krw:,.0f} | - | - |")
        room = max(RULES["기본공제"] - income, 0)
        print("\n## 연말 전에 확인할 것\n")
        if room > 0:
            print(f"- 기본공제가 {room:,.0f}원 남음. 올해 결제되도록 팔면 이 금액까지 이익은 세금 0원 (미국 주식은 마지막 거래일 전날까지 체결해야 연내 결제)")
        if taxable > 0:
            loss_left = {k: v for k, v in unreal.items() if v < 0}
            if loss_left:
                tot = sum(loss_left.values())
                print(f"- 평가손실 종목 {', '.join(loss_left)} 합계 {tot:,.0f}원. 올해 안에 실현하면 손익 통산으로 세금 최대 {min(-tot, taxable) * (RULES['세율'] + RULES['지방세율']):,.0f}원 감소 (손실은 다음 해로 이월되지 않음)")
        if not unreal:
            print("- 남은 보유의 현재가를 `--price 종목=가격 --fx-now 환율`로 넣으면 공제 활용·손실 통산 효과를 계산합니다.")
    if warn:
        print("\n## 확인할 것\n\n" + "\n".join(f"- {w}" for w in warn))
    print("\n※ 신고용 확정 계산이 아닙니다. 증권사의 양도소득세 계산서(대부분 신고 대행 제공)와 비교하고, 금액이 크면 세무사와 확인하세요.")

    if a.out:
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.title = f"{year} 매도"
        ws.append(["체결일", "결제일", "종목", "수량", "단가(외화)", "매도환율", "양도가액", "취득가액", "매도비용", "양도차익", "주가분", "환율분", "RIA"])
        for s in ys:
            ws.append([str(s["td"]), str(s["sd"]), s["tic"], s["qty"], s["px"], s["fx"], round(s["proceeds"]), round(s["cost"]),
                       round(s["fee_krw"]), round(s["gain"]), round(s["price_part"]), round(s["fx_part"]), "예" if s["ria"] else ""])
        ws.append([])
        for k, v in (("통산 양도차익", net), ("기본공제", RULES["기본공제"]), ("과세표준", taxable),
                     ("양도소득세", tax), ("지방소득세", local), ("합계", tax + local)):
            ws.append([k, "", "", "", "", "", round(v)])
        if a.ria_scenario and ria_cut:
            ws.append(["RIA 가정 세액 (요건 미검증)", "", "", "", "", "", round(ria_tax)])
        wb.save(a.out)
        print(f"\n파일: {a.out}")


if __name__ == "__main__":
    main()
