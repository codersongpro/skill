#!/usr/bin/env python3
"""포트폴리오 점검기: 보유 종목표로 평가액·손익·비중·자산군/섹터/국가/통화 쏠림·집중도·리밸런싱 수량을 계산한다.

사용 예:
  python portfolio.py 보유종목.xlsx --fx USD=1385
  python portfolio.py 보유종목.csv --fx USD=1385 --cash 300만 --out 점검.xlsx
  python portfolio.py 보유종목.csv --fx USD=1385 --target 목표비중.csv --no-sell
  python portfolio.py 보유종목.csv --target-by 자산군 --target "주식:60,채권:30,현금성:10"

보유표 열: 종목명, (티커), 수량, 평균단가, 현재가, (통화: KRW/USD/JPY…), (자산군), (섹터), (국가), (계좌), (목표비중)
  - 현재가는 사용자가 넣는다(이 도구는 인터넷 시세를 가져오지 않음). 기준일을 함께 기록할 것.
목표 비중: 보유표의 '목표비중' 열, 또는 --target 파일(종목명,목표비중) / 문자열.
리밸런싱: 정수 주 단위. --no-sell 이면 추가 현금(--cash)으로 매수만 해서 맞춘다.
투자 조언이 아니다. 계산 결과는 판단 자료다.
"""
import argparse, csv, io, math, re, sys
from pathlib import Path

C = {"이름": ("종목명", "종목", "이름", "name"), "티커": ("티커", "종목코드", "코드", "ticker", "symbol"),
     "수량": ("수량", "보유수량", "주수", "qty", "shares"), "단가": ("평균단가", "매입단가", "매수가", "평단", "avg"),
     "현재가": ("현재가", "종가", "가격", "price"), "통화": ("통화", "currency"), "자산군": ("자산군", "자산", "asset"),
     "섹터": ("섹터", "업종", "sector"), "국가": ("국가", "지역", "country"), "계좌": ("계좌", "account"),
     "목표": ("목표비중", "목표", "target")}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_table(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    hi = next((i for i, r in enumerate(rows[:15]) if any(c in C["이름"] for c in r) and any(c in C["수량"] for c in r)), None)
    if hi is None:
        sys.exit("오류: '종목명'과 '수량' 열을 찾지 못했습니다.")
    h = rows[hi]
    return h, [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def money(s):
    s = str(s).replace(",", "").replace("원", "").replace("$", "").strip()
    if not s:
        return 0.0
    total, rest = 0.0, s
    for u, m in (("억", 1e8), ("만", 1e4)):
        if u in rest:
            head, rest = rest.split(u, 1)
            total += float(head or 1) * m
    return total + (float(rest) if rest else 0)


def pct(s):
    s = str(s).replace("%", "").strip()
    if not s:
        return None
    v = float(s)
    return v / 100 if v > 1 else v


def fmt_ret(x):
    return "-" if x is None else f"{x:+.1%}"


def won(x):
    return f"{x:,.0f}원"


def main():
    ap = argparse.ArgumentParser(description="포트폴리오 점검")
    ap.add_argument("file")
    ap.add_argument("--fx", default="", help="환율 'USD=1385,JPY=9.2'")
    ap.add_argument("--cash", default="0", help="추가 투입(또는 보유) 현금(원)")
    ap.add_argument("--target", help="목표 비중: 파일(종목명,목표비중) 또는 '이름:비중,…'")
    ap.add_argument("--target-by", default="종목", help="목표 기준: 종목 / 자산군 / 섹터 / 국가")
    ap.add_argument("--no-sell", action="store_true", help="매도 없이 매수만으로 맞춤")
    ap.add_argument("--limit-one", type=float, default=20, help="한 종목 비중 경고(%%)")
    ap.add_argument("--limit-group", type=float, default=40, help="한 섹터·국가 비중 경고(%%)")
    ap.add_argument("--asof", default="", help="현재가 기준일(출력에 표시)")
    ap.add_argument("--out")
    a = ap.parse_args()

    h, rows = read_table(a.file)
    c = {k: next((x for x in h if x.strip().lower() in [v.lower() for v in vs]), None) for k, vs in C.items()}
    for need in ("수량", "현재가"):
        if not c[need]:
            sys.exit(f"오류: '{need}' 열이 없습니다. 현재가는 직접 넣어 주세요(기준일 함께).")
    fx = {"KRW": 1.0, "": 1.0, "원": 1.0}
    for part in filter(None, a.fx.split(",")):
        k, v = part.split("=")
        fx[k.strip().upper()] = float(v)

    pos = []
    for r in rows:
        name = r[c["이름"]]
        if not name or name in ("합계", "총계"):
            continue
        qty = money(r[c["수량"]])
        price = money(r[c["현재가"]])
        cur = (r[c["통화"]] if c["통화"] else "").upper().strip()
        if cur not in fx:
            sys.exit(f"오류: '{name}' 의 통화 {cur} 환율이 없습니다. --fx \"{cur}=값\"")
        rate = fx[cur]
        avg = money(r[c["단가"]]) if c["단가"] else 0
        g = lambda k: (r[c[k]].strip() if c[k] else "") or "미기재"
        pos.append({"종목": name, "티커": r[c["티커"]] if c["티커"] else "", "수량": qty, "현재가": price, "통화": cur or "KRW",
                    "환율": rate, "평가액": qty * price * rate, "매입액": qty * avg * rate if avg else None,
                    "자산군": g("자산군"), "섹터": g("섹터"), "국가": g("국가"), "계좌": g("계좌"),
                    "목표": pct(r[c["목표"]]) if c["목표"] else None})
    cash = money(a.cash)
    total = sum(p["평가액"] for p in pos)
    port = total + cash
    for p in pos:
        p["비중"] = p["평가액"] / port if port else 0
        p["손익"] = p["평가액"] - p["매입액"] if p["매입액"] else None
        p["수익률"] = p["손익"] / p["매입액"] if p["매입액"] else None

    inv = sum(p["매입액"] or 0 for p in pos if p["매입액"])
    pl = sum(p["손익"] or 0 for p in pos if p["손익"] is not None)
    print(f"# 포트폴리오 점검" + (f" (현재가 기준일 {a.asof})" if a.asof else " (현재가 기준일: 확인 필요)"))
    print(f"\n- 종목 {len(pos)}개 · 평가액 {won(total)}" + (f" + 현금 {won(cash)} = {won(port)}" if cash else ""))
    if inv:
        print(f"- 매입액 {won(inv)} · 평가손익 {won(pl)} ({pl / inv:+.1%}) — 세금·수수료·배당 제외")
    if len(fx) > 3:
        print("- 환율: " + ", ".join(f"{k} {v:g}" for k, v in fx.items() if k not in ("KRW", "", "원")))

    print("\n## 종목별\n\n| 종목 | 평가액 | 비중 | 수익률 | 자산군 | 섹터 | 국가 |\n|---|---|---|---|---|---|---|")
    for p in sorted(pos, key=lambda p: -p["평가액"]):
        print(f"| {p['종목']} | {p['평가액']:,.0f} | {p['비중']:.1%} | {fmt_ret(p['수익률'])} | {p['자산군']} | {p['섹터']} | {p['국가']} |")

    warns = []
    for dim in ("자산군", "섹터", "국가", "통화", "계좌"):
        agg = {}
        for p in pos:
            agg[p[dim]] = agg.get(p[dim], 0) + p["평가액"]
        if cash and dim == "자산군":
            agg["현금"] = agg.get("현금", 0) + cash
        if len(agg) <= 1 and "미기재" in agg:
            continue
        print(f"\n## {dim}별\n")
        for k, v in sorted(agg.items(), key=lambda x: -x[1]):
            bar = "■" * round(v / port * 40) if port else ""
            print(f"- {k}: {v / port:.1%} {bar}")
            if dim in ("섹터", "국가") and k != "미기재" and v / port * 100 > a.limit_group:
                warns.append(f"{dim} '{k}' {v / port:.0%} (기준 {a.limit_group:g}%)")

    w = sorted((p["비중"] for p in pos), reverse=True)
    hhi = sum(x * x for x in w)
    print(f"\n## 집중도\n\n- 1위 {w[0]:.1%} · 상위 3개 {sum(w[:3]):.1%} · 상위 5개 {sum(w[:5]):.1%}")
    print(f"- HHI {hhi:.3f} → 실질 분산 종목 수 약 {1 / hhi:.1f}개 (보유 {len(pos)}개)" if hhi else "")
    for p in pos:
        if p["비중"] * 100 > a.limit_one:
            warns.append(f"종목 '{p['종목']}' {p['비중']:.0%} (기준 {a.limit_one:g}%)")
    etf_like = [p["종목"] for p in pos if re.search(r"ETF|KODEX|TIGER|ACE|SOL|RISE|KBSTAR|HANARO|ARIRANG|PLUS|SPY|QQQ|VOO|VTI|SCHD|IVV", p["종목"], re.I)]
    if etf_like:
        print(f"- ETF로 보이는 종목 {len(etf_like)}개: ETF 안의 종목이 겹치면 실제 쏠림은 더 클 수 있음(구성 종목 확인 필요)")
    if warns:
        print("\n## 쏠림 경고\n\n" + "\n".join(f"- {x}" for x in warns))

    # 목표 비중 · 리밸런싱
    targets = {}
    if a.target:
        if Path(a.target).exists():
            th, tr = read_table_simple(a.target)
            targets = {r[0]: pct(r[1]) for r in tr if len(r) >= 2 and r[0]}
        else:
            targets = {k.strip(): pct(v) for k, v in (x.split(":") for x in a.target.split(","))}
    elif any(p["목표"] is not None for p in pos):
        targets = {p["종목"]: p["목표"] or 0 for p in pos}
    plan = []
    if targets:
        ts = sum(targets.values())
        if abs(ts - 1) > 0.01:
            print(f"\n주의: 목표 비중 합이 {ts:.0%} 입니다. 합이 100%가 되도록 비례 조정합니다.")
            targets = {k: v / ts for k, v in targets.items()}
        if a.target_by != "종목":
            # 그룹 목표 → 그룹 안에서 현재 비중대로 나눠 종목 목표로 환산
            grp = {}
            for p in pos:
                grp.setdefault(p[a.target_by], []).append(p)
            missing = [g for g in grp if g not in targets]
            if missing:
                print(f"주의: 목표가 없는 {a.target_by} {missing} 는 목표 0%로 봅니다.")
            for gname, lst in grp.items():
                gv = sum(p["평가액"] for p in lst)
                for p in lst:
                    p["목표"] = targets.get(gname, 0) * (p["평가액"] / gv if gv else 1 / len(lst))
        else:
            unknown = [k for k in targets if k not in {p["종목"] for p in pos}]
            if unknown:
                sys.exit(f"오류: 목표 비중의 종목 {unknown} 이 보유표에 없습니다(새로 살 종목은 보유표에 수량 0, 현재가와 함께 넣어 주세요).")
            for p in pos:
                p["목표"] = targets.get(p["종목"], 0)
        base = port  # 매수만일 때: 부족분만 사고, 현금이 모자라면 부족분 비율대로 나눠 산다
        print(f"\n## 리밸런싱 ({'매수만' if a.no_sell else '매수·매도'}, 기준 금액 {won(base)})\n")
        print("| 종목 | 현재 | 목표 | 차이 금액 | 주문 | 주문 후 비중 |\n|---|---|---|---|---|---|")
        used = 0.0
        for p in sorted(pos, key=lambda p: -(p["목표"] or 0)):
            unit = p["현재가"] * p["환율"]
            diff = base * (p["목표"] or 0) - p["평가액"]
            q = math.floor(diff / unit) if diff > 0 else -math.floor(-diff / unit)
            if a.no_sell and q < 0:
                q = 0
            used += q * unit
            plan.append((p, q, diff))
        # 현금 한도: (매수 − 매도) ≤ 보유·추가 현금. 넘으면 목표 대비 가장 덜 급한 매수부터 1주씩 줄인다
        plan = [[p, q, d] for p, q, d in plan]
        unit = lambda p: p["현재가"] * p["환율"]
        net = lambda: sum(q * unit(p) for p, q, _ in plan)
        while net() > cash + 0.5:
            buys = [x for x in plan if x[1] > 0]
            if not buys:
                break
            x = max(buys, key=lambda x: (x[0]["평가액"] + x[1] * unit(x[0])) / port - (x[0]["목표"] or 0))
            x[1] -= 1
        used = net()
        after_total = total + cash
        for p, q, diff in plan:
            after = (p["평가액"] + q * p["현재가"] * p["환율"]) / after_total
            order = "-" if q == 0 else (f"매수 {q:,.0f}주" if q > 0 else f"매도 {-q:,.0f}주")
            print(f"| {p['종목']} | {p['비중']:.1%} | {p['목표']:.1%} | {diff:+,.0f} | {order} | {after:.1%} |")
        print(f"\n- 매수 합계 {won(sum(q * p['현재가'] * p['환율'] for p, q, _ in plan if q > 0))} · 매도 합계 {won(-sum(q * p['현재가'] * p['환율'] for p, q, _ in plan if q < 0))} · 남는 현금 {won(cash - used)}")
        print("- 주문 수량은 정수 주 기준 내림. 매도 시 세금(해외 양도세 등)·수수료·과세 계좌 여부를 먼저 확인할 것")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook()
        ws = wb.active
        ws.title = "종목별"
        cols = ["종목", "티커", "수량", "현재가", "통화", "평가액", "비중", "매입액", "손익", "수익률", "자산군", "섹터", "국가", "계좌", "목표"]
        ws.append(cols)
        for p in pos:
            ws.append([round(p[k], 4) if isinstance(p[k], float) else p[k] for k in cols])
        if plan:
            s2 = wb.create_sheet("리밸런싱")
            s2.append(["종목", "현재 비중", "목표 비중", "차이 금액", "주문 수량(+매수/-매도)"])
            for p, q, d in plan:
                s2.append([p["종목"], round(p["비중"], 4), round(p["목표"] or 0, 4), round(d), q])
        for sh in wb.worksheets:
            for cc in sh[1]:
                cc.font = Font(bold=True)
        wb.save(a.out)
        print(f"\n저장: {a.out}")


def read_table_simple(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    return rows[0], rows[1:]


if __name__ == "__main__":
    main()
