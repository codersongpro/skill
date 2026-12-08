<!-- 스킬 번들: loan-savings-calculator | 원본: https://github.com/codersongpro/skill/tree/main/skills/loan-savings-calculator -->
---
name: loan-savings-calculator
description: "대출 상환표(원리금균등·원금균등·만기일시, 거치), 중도상환 이득과 수수료, 상환 방식 비교, 예금·적금 세후 이자, 목표 금액 월 납입액, DSR 간이 계산을 코드로 정확히 계산한다. '주담대 월 얼마 내?', '대출 갚는 게 나아 예금이 나아?', '중도상환하면 얼마 아껴?', '적금 이자 계산', '3년에 3천만원 모으려면 한 달에 얼마', '원리금균등이랑 원금균등 비교', 'DSR 몇 %야'처럼 호출어가 없어도 대출·예적금 숫자 계산이면 이 스킬을 쓴다. 상품 추천·가입 권유는 하지 않는다. 호출어: 대출계산, 적금계산, /대출계산."
---

# 대출·적금 계산

## 목적
금리·기간·상환 방식에 따른 **실제 금액**을 코드로 계산해, 사용자가 대출·저축 결정을 숫자로 비교하게 돕는다. 암산이나 어림 계산을 쓰지 않는다.

## 명령
```bash
python scripts/fin_calc.py loan --principal 3억 --rate 4.2 --years 30 --method 원리금균등 --out 상환표.xlsx
python scripts/fin_calc.py loan --principal 2억 --rate 4.5 --years 30 --method 원금균등 --grace 12
python scripts/fin_calc.py loan --principal 3억 --rate 4.2 --years 30 --prepay 5000만 --prepay-month 24 --prepay-fee 1.2 --keep 기간단축
python scripts/fin_calc.py compare --principal 3억 --rate 4.2 --years 30
python scripts/fin_calc.py saving --monthly 50만 --rate 3.5 --months 12 [--compound] [--tax 0]
python scripts/fin_calc.py deposit --amount 1000만 --rate 3.2 --months 12
python scripts/fin_calc.py goal --target 3000만 --rate 3.5 --months 36
python scripts/fin_calc.py dsr --income 6000만 --payment 120만 --payment 30만
```
- 금액은 `300000000`, `3억`, `1억2000만`, `50만` 모두 된다. 금리는 연 %.
- 코드를 실행할 수 없으면 공식만 보여 주고 "코드 실행 환경에서 정확히 계산 필요"라고 밝힌다. 상환표를 손으로 만들지 않는다.

## 먼저 파악할 것 (없으면 가정)
| 항목 | 기본 가정 |
|---|---|
| 상환 방식 | 원리금균등 (주담대·신용대출에 흔함) |
| 금리 | 고정금리로 계산. 변동금리면 "금리 ±1%p" 시나리오를 같이 돌린다 |
| 세금 | 일반과세 15.4%. 비과세·조합 예탁금 등은 `--tax`로 바꾼다 |
| 중도상환수수료 | 사용자가 준 요율, 면제기간 36개월 슬라이딩. 모르면 0%로 계산하고 "약관 확인 필요" |

## 작업 절차
1. 필요한 값(원금·금리·기간)만 묻고 나머지는 위 가정으로 계산한다.
2. 결정 질문이면 비교 계산을 같이 돌린다.
   - "갚을까 vs 굴릴까": `loan --prepay`의 순이익(이자 절감 − 수수료)과 같은 돈의 세후 예금 이자를 비교한다. 비상금(생활비 3~6개월)을 남기는지도 짚는다.
   - "어떤 상환 방식": `compare`로 첫 달 부담과 총이자를 함께 보여 준다.
   - 변동금리: 금리 +1%p, +2%p로 다시 계산해 월 상환액 변화를 보여 준다.
3. 결과는 핵심 숫자 3개(월 납입·총이자·차이)를 먼저 쓰고, 상환표는 파일로 준다.

## 출력 형식
```text
핵심: 월 ○○원 · 총이자 ○○원 · (비교 시) 차이 ○○원
계산 조건: 원금·금리·기간·방식·세금·가정
비교표 (필요 시)
판단 포인트 2~3개 (현금 여유, 금리 변동, 수수료 면제 시점)
파일: 상환표.xlsx
```

## 하지 말 것
- 특정 금융상품 가입·대출 실행을 권하지 않는다. 계산과 비교까지만 한다.
- DSR·LTV 같은 규제 한도를 확정적으로 말하지 않는다. 스트레스 금리 등 실제 규제 계산은 금융기관 확인이 필요하다고 적는다.
- 은행 앱 금액과 몇 원 차이가 나면 일 단위 이자 계산·원 단위 절사 차이일 수 있다고 설명한다.


---

<!-- 참고 파일: scripts/fin_calc.py -->
## 📎 참고 파일: `scripts/fin_calc.py`

#!/usr/bin/env python3
"""대출·예적금 계산기 (원 단위, 월 단위 계산).

대출
  python fin_calc.py loan --principal 300000000 --rate 4.2 --years 30 --method 원리금균등
  python fin_calc.py loan --principal 2억 --rate 4.5 --months 360 --method 원금균등 --grace 12 --out 상환표.xlsx
  python fin_calc.py loan --principal 3억 --rate 4.2 --years 30 --prepay 5000만 --prepay-month 24 --prepay-fee 1.2 --keep 기간단축
  python fin_calc.py compare --principal 3억 --rate 4.2 --years 30          # 상환 방식 3가지 비교
예적금
  python fin_calc.py saving --monthly 50만 --rate 3.5 --months 12             # 정기적금(단리)
  python fin_calc.py saving --monthly 50만 --rate 3.5 --months 24 --compound  # 월복리 적금
  python fin_calc.py deposit --amount 1000만 --rate 3.2 --months 12 --tax 0   # 정기예금, 비과세
  python fin_calc.py goal --target 3000만 --rate 3.5 --months 36              # 목표 금액에 필요한 월 납입액
  python fin_calc.py dsr --income 6000만 --payment 120만 --payment 30만       # 연 원리금 / 연소득

금액은 300000000, 3억, 5000만, 1억2000만, 50만 모두 가능. 금리는 연 % 입력.
세금: --tax 15.4(일반, 기본) · 0(비과세) · 1.4(조합 예탁금 농특세) 등 직접 지정.
중도상환수수료: 상환액 × 수수료율 × (면제기간 − 경과월)/면제기간 (기본 면제기간 36개월). 은행마다 다르므로 약관 확인 필요.
"""
import argparse, csv, math, re, sys
from pathlib import Path

METHODS = {"원리금균등": "annuity", "원금균등": "principal", "만기일시": "bullet",
           "annuity": "annuity", "principal": "principal", "bullet": "bullet"}


def money(s):
    s = str(s).replace(",", "").replace("원", "").strip()
    if re.fullmatch(r"-?\d+(\.\d+)?", s):
        return float(s)
    total, rest = 0.0, s
    for unit, mul in (("조", 1e12), ("억", 1e8), ("만", 1e4), ("천", 1e3)):
        if unit in rest:
            head, rest = rest.split(unit, 1)
            total += (float(head) if head else 1) * mul
    if rest:
        total += float(rest)
    return total


def won(x):
    return f"{x:,.0f}원"


def man(x):
    eok, r = divmod(round(x), 100_000_000)
    m = r / 10_000
    out = (f"{eok}억 " if eok else "") + (f"{m:,.0f}만원" if m else "")
    return out.strip() + ("원" if not m else "") if out.strip() else "0원"


def schedule(P, rate, n, method, grace=0, prepay=0.0, prepay_month=0, keep="기간단축", fee_rate=0.0, fee_period=36):
    """월별 상환표. 반환: (rows, fee)"""
    r = rate / 100 / 12
    bal, rows, fee = P, [], 0.0
    amort_n = n - grace
    pay = None
    k = 0
    m = 0
    while bal > 0.5 and m < n:
        m += 1
        interest = bal * r
        if m <= grace:
            principal = 0.0
        elif method == "bullet":
            principal = bal if m == n else 0.0
        elif method == "principal":
            remain = n - m + 1
            principal = bal / remain
        else:
            if pay is None:
                remain = n - m + 1
                pay = bal * r / (1 - (1 + r) ** -remain) if r else bal / remain
            principal = min(bal, pay - interest)
        bal -= principal
        extra = 0.0
        if prepay and m == prepay_month:
            extra = min(prepay, bal)
            bal -= extra
            fee = extra * fee_rate / 100 * max(0, fee_period - m) / fee_period
            if method == "annuity" and m >= grace:
                remain = n - m
                if keep == "월상환액감소" and remain > 0:
                    pay = bal * r / (1 - (1 + r) ** -remain) if r else bal / remain
                # 기간단축: pay 유지 → 잔액이 줄어 더 빨리 끝남
            elif method == "principal" and keep == "기간단축":
                # 원금균등 + 기간단축: 매월 원금을 그대로 두고 남은 기간을 줄임
                per = P / amort_n
                n = m + math.ceil(bal / per - 1e-9) if bal > 0 else m
        rows.append({"회차": m, "납입액": principal + interest, "원금": principal, "이자": interest, "중도상환": extra, "잔액": max(bal, 0.0)})
        k += 1
    return rows, fee


def summarize(rows):
    return {"총이자": sum(x["이자"] for x in rows), "총납입": sum(x["납입액"] + x["중도상환"] for x in rows), "개월": len(rows),
            "첫달": rows[0]["납입액"] if rows else 0, "최대월": max(x["납입액"] for x in rows) if rows else 0}


def save_rows(path, rows):
    p = Path(path)
    cols = list(rows[0].keys())
    if p.suffix.lower() == ".xlsx":
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook()
        ws = wb.active
        ws.title = "상환표"
        ws.append(cols)
        for r in rows:
            ws.append([round(r[c]) if isinstance(r[c], float) else r[c] for c in cols])
        for c in ws[1]:
            c.font = Font(bold=True)
        for col in "BCDEF":
            for cell in ws[col][1:]:
                cell.number_format = "#,##0"
            ws.column_dimensions[col].width = 16
        ws.freeze_panes = "A2"
        wb.save(p)
    else:
        with open(p, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(cols)
            for r in rows:
                w.writerow([round(r[c]) if isinstance(r[c], float) else r[c] for c in cols])
    print(f"\n저장: {path}")


def cmd_loan(a):
    P, n = money(a.principal), a.months or a.years * 12
    method = METHODS.get(a.method)
    if not method:
        sys.exit("오류: --method 는 원리금균등 / 원금균등 / 만기일시")
    base, _ = schedule(P, a.rate, n, method, a.grace)
    b = summarize(base)
    print(f"# 대출 상환 계산\n\n- 대출 {won(P)} ({man(P)}) · 연 {a.rate}% · {n}개월 · {a.method}" + (f" · 거치 {a.grace}개월" if a.grace else ""))
    if method == "annuity":
        after = base[a.grace]["납입액"] if a.grace < len(base) else 0
        print(f"- 월 상환액: {won(after)}" + (f" (거치 기간 월 {won(base[0]['납입액'])})" if a.grace else ""))
    elif method == "principal":
        print(f"- 첫 달 {won(base[a.grace]['납입액'])} → 마지막 달 {won(base[-1]['납입액'])} (매달 줄어듦)")
    else:
        print(f"- 매달 이자 {won(base[0]['납입액'])}, 만기에 원금 {won(P)} 일시 상환")
    print(f"- 총이자 {won(b['총이자'])} · 총상환 {won(b['총납입'])}")
    rows = base
    if a.prepay:
        X = money(a.prepay)
        rows, fee = schedule(P, a.rate, n, method, a.grace, X, a.prepay_month, a.keep, a.prepay_fee, a.fee_period)
        s = summarize(rows)
        saved = b["총이자"] - s["총이자"]
        print(f"\n## 중도상환: {a.prepay_month}개월차에 {won(X)} ({a.keep})\n")
        print(f"- 수수료 {won(fee)} (요율 {a.prepay_fee}%, 면제기간 {a.fee_period}개월 기준)")
        print(f"- 이자 절감 {won(saved)} → **순이익 {won(saved - fee)}**")
        if a.keep == "기간단축":
            print(f"- 상환 기간 {n}개월 → {s['개월']}개월 ({n - s['개월']}개월 단축)")
        elif method == "annuity" and a.prepay_month < len(rows):
            print(f"- 월 상환액 {won(base[a.prepay_month]['납입액'])} → {won(rows[a.prepay_month]['납입액'])}")
        print(f"- 참고: 같은 돈을 연 {a.alt_rate}% 예금에 두면 남은 기간 동안 세전 약 {won(X * ((1 + a.alt_rate / 100 / 12) ** (s['개월'] - a.prepay_month) - 1))} (비교용)")
    print("\n## 연도별 요약\n\n| 연차 | 납입 합계 | 원금 | 이자 | 연말 잔액 |\n|---|---|---|---|---|")
    for y in range(0, len(rows), 12):
        ch = rows[y:y + 12]
        print(f"| {y // 12 + 1} | {sum(x['납입액'] + x['중도상환'] for x in ch):,.0f} | {sum(x['원금'] + x['중도상환'] for x in ch):,.0f} | "
              f"{sum(x['이자'] for x in ch):,.0f} | {ch[-1]['잔액']:,.0f} |")
        if y >= 12 * 9 and len(rows) > 12 * 11:
            print(f"| … | (전체는 파일 저장: --out) | | | |")
            break
    if a.out:
        save_rows(a.out, rows)


def cmd_compare(a):
    P, n = money(a.principal), a.months or a.years * 12
    print(f"# 상환 방식 비교\n\n- 대출 {won(P)} · 연 {a.rate}% · {n}개월" + (f" · 거치 {a.grace}개월" if a.grace else "") + "\n")
    print("| 방식 | 첫 달 납입 | 최대 월 납입 | 총이자 | 총상환 |\n|---|---|---|---|---|")
    res = {}
    for name in ("원리금균등", "원금균등", "만기일시"):
        s = summarize(schedule(P, a.rate, n, METHODS[name], a.grace)[0])
        res[name] = s
        print(f"| {name} | {won(s['첫달'])} | {won(s['최대월'])} | {won(s['총이자'])} | {won(s['총납입'])} |")
    d = res["원리금균등"]["총이자"] - res["원금균등"]["총이자"]
    print(f"\n- 원금균등은 원리금균등보다 이자가 {won(d)} 적지만 초기 부담이 {won(res['원금균등']['첫달'] - res['원리금균등']['첫달'])} 큼")


def cmd_saving(a):
    M, n, r = money(a.monthly), a.months, a.rate / 100
    if a.compound:
        interest = sum(M * ((1 + r / 12) ** k - 1) for k in range(1, n + 1))
        kind = "월복리"
    else:
        interest = M * r * n * (n + 1) / 2 / 12
        kind = "단리"
    tax = interest * a.tax / 100
    paid = M * n
    eff = (interest - tax) / paid / (n / 12) * 100 if paid else 0
    print(f"# 정기적금 ({kind})\n\n- 월 {won(M)} × {n}개월 · 연 {a.rate}%")
    print(f"- 원금 {won(paid)} · 세전 이자 {won(interest)} · 세금 {won(tax)} ({a.tax}%) · **세후 수령 {won(paid + interest - tax)}**")
    print(f"- 체감 연수익률(세후 이자 ÷ 원금 ÷ 기간): {eff:.2f}% — 적금은 매달 넣는 돈의 예치 기간이 짧아 표시 금리보다 낮게 느껴짐")
    print(f"- 같은 이자를 받는 예금 금리(원금 전액을 처음에 넣는다고 가정): 약 {interest / paid / (n / 12) * 100:.2f}%")


def cmd_deposit(a):
    A, n, r = money(a.amount), a.months, a.rate / 100
    interest = A * ((1 + r / 12) ** n - 1) if a.compound else A * r * n / 12
    tax = interest * a.tax / 100
    print(f"# 정기예금 ({'월복리' if a.compound else '단리'})\n\n- {won(A)} · {n}개월 · 연 {a.rate}%")
    print(f"- 세전 이자 {won(interest)} · 세금 {won(tax)} ({a.tax}%) · **세후 수령 {won(A + interest - tax)}**")


def cmd_goal(a):
    T, n, r = money(a.target), a.months, a.rate / 100
    tax = a.tax / 100
    # 세후 만기액 = M*n + M*r*n(n+1)/24*(1-tax)
    factor = n + r * n * (n + 1) / 24 * (1 - tax)
    M = T / factor
    print(f"# 목표 금액 적금\n\n- 목표 {won(T)} · {n}개월 · 연 {a.rate}% 단리 · 세금 {a.tax}%")
    print(f"- **필요 월 납입액 {won(math.ceil(M / 1000) * 1000)}** (정확값 {won(M)}, 천원 단위 올림)")
    print(f"- 이자 없이 모을 때 {won(T / n)} → 이자 효과로 월 {won(T / n - M)} 덜 넣어도 됨")


def cmd_dsr(a):
    inc = money(a.income)
    pays = [money(p) for p in a.payment]
    ann = sum(pays) * 12
    ratio = ann / inc * 100 if inc else 0
    print(f"# DSR 간이 계산\n\n- 연소득 {won(inc)} · 월 원리금 합계 {won(sum(pays))} (연 {won(ann)})")
    print(f"- **DSR {ratio:.1f}%**")
    for lim in (40, 50):
        room = inc * lim / 100 / 12 - sum(pays)
        print(f"- {lim}% 기준 월 추가 상환 여력: {won(max(room, 0))}")
    print("- 주의: 실제 DSR은 스트레스 금리·대출 종류별 산정 만기 등 규제 방식으로 계산됨. 금융기관 확인 필요")


def main():
    ap = argparse.ArgumentParser(description="대출·예적금 계산기")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("loan", "compare"):
        p = sub.add_parser(name)
        p.add_argument("--principal", required=True)
        p.add_argument("--rate", type=float, required=True)
        p.add_argument("--years", type=int, default=0)
        p.add_argument("--months", type=int, default=0)
        p.add_argument("--grace", type=int, default=0, help="거치 개월")
        if name == "loan":
            p.add_argument("--method", default="원리금균등")
            p.add_argument("--prepay", help="중도상환 금액")
            p.add_argument("--prepay-month", type=int, default=12)
            p.add_argument("--prepay-fee", type=float, default=0.0, help="중도상환수수료율(%%)")
            p.add_argument("--fee-period", type=int, default=36, help="수수료 부과 기간(개월)")
            p.add_argument("--keep", default="기간단축", choices=("기간단축", "월상환액감소"))
            p.add_argument("--alt-rate", type=float, default=3.0, help="비교용 예금 금리(%%)")
            p.add_argument("--out")
    p = sub.add_parser("saving")
    p.add_argument("--monthly", required=True)
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--months", type=int, required=True)
    p.add_argument("--compound", action="store_true")
    p.add_argument("--tax", type=float, default=15.4)
    p = sub.add_parser("deposit")
    p.add_argument("--amount", required=True)
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--months", type=int, required=True)
    p.add_argument("--compound", action="store_true")
    p.add_argument("--tax", type=float, default=15.4)
    p = sub.add_parser("goal")
    p.add_argument("--target", required=True)
    p.add_argument("--rate", type=float, required=True)
    p.add_argument("--months", type=int, required=True)
    p.add_argument("--tax", type=float, default=15.4)
    p = sub.add_parser("dsr")
    p.add_argument("--income", required=True)
    p.add_argument("--payment", action="append", required=True, help="월 원리금(대출마다 반복)")
    a = ap.parse_args()
    if a.cmd in ("loan", "compare") and not (a.years or a.months):
        sys.exit("오류: --years 또는 --months 를 주세요.")
    {"loan": cmd_loan, "compare": cmd_compare, "saving": cmd_saving, "deposit": cmd_deposit, "goal": cmd_goal, "dsr": cmd_dsr}[a.cmd](a)


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: loan-savings-calculator

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
