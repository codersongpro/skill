<!-- 스킬 번들: dividend-calendar | 원본: https://github.com/codersongpro/skill/tree/main/skills/dividend-calendar -->
---
name: dividend-calendar
description: "보유 배당주·배당 ETF의 월별 배당 현금흐름(세전·세후), 연 배당, 배당수익률, 배당이 비는 달, 계좌(일반·ISA·연금)·국가(국내·미국)별 세금, 금융소득 2천만원 기준 점검, 목표 월배당까지 필요한 투자금을 코드로 계산하고 월별 캘린더 엑셀을 만든다. '배당금 월별로 얼마 들어와?', '배당 캘린더 만들어줘', '월배당 100만원 받으려면 얼마 필요해?', '배당 비는 달 채우고 싶어', '금융소득종합과세 걸려?'처럼 호출어가 없어도 배당 현금흐름 계산이면 이 스킬을 쓴다. 종목 추천은 하지 않는다. 호출어: 배당캘린더, /배당."
---

# 배당캘린더

## 목적
"배당으로 한 달에 얼마 들어오나"를 **월별·세후 기준으로 정확히** 보여 주고, 비는 달과 세금 기준을 함께 점검한다.

## 입력
```csv
종목명,수량,주당배당금,지급주기,지급월,통화,국가,계좌,현재가,평균단가
KB금융,100,795,분기,"2,5,8,11",KRW,KR,일반,85000,62000
SCHD,150,0.26,분기,"3,6,9,12",USD,US,일반,28.5,26
TIGER 미국배당다우존스,1000,55,월,,KRW,KR,연금,12500,11200
```
- `주당배당금`은 **1회 지급액**. 연간 금액이면 열 이름을 `연배당금`으로 쓴다.
- 지급월을 모르면 주기 기본값(분기 3·6·9·12월, 반기 6·12월, 연 4월)을 쓰고 결과에 "가정"으로 표시한다. 검색 도구가 있으면 최근 지급월과 금액을 확인해 출처·기준일과 함께 채운다.
- 해외 원화 환산은 `--fx USD=1385`. 국내 상장 해외 ETF는 원화·국가 KR로 둔다.

## 실행
```bash
python scripts/dividend.py 배당.csv --fx USD=1385
python scripts/dividend.py 배당.csv --fx USD=1385 --goal 100만 --other-income 300만 --out 배당캘린더.xlsx
python scripts/dividend.py 배당.csv --tax "KR=15.4,US=15"          # 세율 직접 지정
```

## 세금 가정 (결과에 항상 표시, 바뀔 수 있으므로 기준일 확인)
| 계좌·국가 | 이 도구의 기본 처리 |
|---|---|
| 일반계좌 국내 배당 | 15.4% 원천징수 |
| 일반계좌 미국 주식 배당 | 15% 현지 원천징수 |
| ISA·연금(IRP·연금저축) | 세전 = 세후로 계산 (ISA 비과세 한도, 연금 수령 시 과세는 별도) |
| 금융소득종합과세 | 일반계좌 배당 + `--other-income` 이자 등이 연 2천만원 초과인지 점검 |

## 작업 절차
1. 연 세후 합계와 월평균을 먼저 말한다. 월평균과 실제 월별 편차가 크면 그 점을 짚는다.
2. 비는 달·적은 달이 있으면 "지급월이 다른 자산으로 메우는 방법이 있다"는 구조만 설명한다(특정 종목 추천 아님).
3. 목표 월배당이 있으면 필요한 추가 투자금을 보여 주고, 고배당만 좇을 때의 위험(배당 삭감, 원금 하락)을 함께 적는다.
4. 2천만원 기준에 가까우면 계좌 활용(ISA·연금)과 세무 확인을 권한다. 확정적인 절세 조언은 하지 않는다.

## 출력 형식
```text
요약: 연 세후 ○원 · 월평균 ○원 · 수익률 ○%
월별 표 (세전·세후)
종목별 표
금융소득 기준 점검
(선택) 목표까지 필요한 금액
가정: 세율·지급월·환율 기준일
```

## 하지 말 것
- 미래 배당을 확정된 것처럼 말하지 않는다. 최근 배당 유지 가정이라고 쓴다.
- 특정 종목 매수를 권하지 않는다.


---

<!-- 참고 파일: examples/sample_dividends.csv -->
## 📎 참고 파일: `examples/sample_dividends.csv`

종목명,수량,주당배당금,지급주기,지급월,통화,국가,계좌,현재가,평균단가
삼성전자 우,300,361,분기,"4,5,8,11",KRW,KR,일반,52000,48000
KB금융,100,795,분기,"2,5,8,11",KRW,KR,일반,85000,62000
TIGER 미국배당다우존스,1000,55,월,,KRW,KR,연금,12500,11200
SCHD,150,0.26,분기,"3,6,9,12",USD,US,일반,28.5,26
리얼티인컴,80,0.268,월,,USD,US,일반,57,55
맥쿼리인프라,500,380,반기,,KRW,KR,ISA,11800,11000


---

<!-- 참고 파일: scripts/dividend.py -->
## 📎 참고 파일: `scripts/dividend.py`

#!/usr/bin/env python3
"""배당 캘린더: 보유 종목의 월별 배당 현금흐름(세전·세후), 연 배당, 배당수익률, 비는 달, 금융소득 2천만원 점검, 목표 월배당까지 필요한 금액.

사용 예:
  python dividend.py 배당.csv --fx USD=1385
  python dividend.py 배당.xlsx --fx USD=1385 --goal 100만 --out 배당캘린더.xlsx
  python dividend.py 배당.csv --tax "KR=15.4,US=15" --other-income 500만

입력 열: 종목명, 수량, 주당배당금, (지급주기: 월/분기/반기/연), (지급월: '3,6,9,12'), (통화), (국가: KR/US…), (계좌: 일반/ISA/연금),
        (현재가), (평균단가)
  - 주당배당금은 '1회 지급액'이다. 연간 금액을 적었으면 열 이름을 '연배당금'으로 쓴다.
  - 지급월이 없으면 주기로 기본값: 월=매달, 분기=3·6·9·12월, 반기=6·12월, 연=4월(국내 결산배당 지급 시기 가정).
세금 기본값(바뀔 수 있음, 확인 필요): 일반계좌 국내 15.4%, 미국 15%(현지 원천징수), 그 외 국가 15.4%.
  ISA·연금 계좌는 이 계산에서 세전 = 세후로 둔다(ISA 비과세 한도·연금 수령 시 과세는 별도).
배당금 예측이 아니다. 최근 배당을 그대로 유지한다고 가정한 계산이다.
"""
import argparse, csv, io, re, sys
from pathlib import Path

DEFAULT_MONTHS = {"월": list(range(1, 13)), "분기": [3, 6, 9, 12], "반기": [6, 12], "연": [4]}
C = {"이름": ("종목명", "종목", "이름"), "수량": ("수량", "보유수량", "주수"), "회당": ("주당배당금", "배당금", "회당배당금", "DPS"),
     "연간": ("연배당금", "연간배당금", "연간 주당배당금"), "주기": ("지급주기", "주기", "배당주기"), "월": ("지급월", "배당월", "지급 월"),
     "통화": ("통화",), "국가": ("국가", "지역"), "계좌": ("계좌", "계좌유형"), "현재가": ("현재가", "가격", "종가"), "단가": ("평균단가", "매입단가", "평단")}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    hi = next((i for i, r in enumerate(rows[:10]) if any(c in C["이름"] for c in r)), None)
    if hi is None:
        sys.exit("오류: '종목명' 열을 찾지 못했습니다.")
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


def won(x):
    return f"{x:,.0f}"


def main():
    ap = argparse.ArgumentParser(description="배당 캘린더")
    ap.add_argument("file")
    ap.add_argument("--fx", default="", help="환율 'USD=1385'")
    ap.add_argument("--tax", default="KR=15.4,US=15", help="일반계좌 국가별 세율(%%)")
    ap.add_argument("--goal", help="목표 월 배당(세후, 원)")
    ap.add_argument("--other-income", default="0", help="같은 해 이자 등 다른 금융소득(원)")
    ap.add_argument("--out")
    a = ap.parse_args()

    h, rows = read(a.file)
    c = {k: next((x for x in h if x in v), None) for k, v in C.items()}
    if not c["수량"] or not (c["회당"] or c["연간"]):
        sys.exit("오류: '수량'과 '주당배당금'(또는 '연배당금') 열이 필요합니다.")
    fx = {"KRW": 1.0, "": 1.0, "원": 1.0}
    for part in filter(None, a.fx.split(",")):
        k, v = part.split("=")
        fx[k.strip().upper()] = float(v)
    tax = {k.strip().upper(): float(v) / 100 for k, v in (x.split("=") for x in a.tax.split(","))}

    items, gross_m, net_m, warn = [], [0.0] * 12, [0.0] * 12, []
    for r in rows:
        name = r[c["이름"]]
        if not name:
            continue
        qty = money(r[c["수량"]])
        cycle = (r[c["주기"]] if c["주기"] else "").strip() or None
        months = [int(m) for m in re.findall(r"\d+", r[c["월"]])] if c["월"] and r[c["월"]] else None
        if months and any(not 1 <= m <= 12 for m in months):
            sys.exit(f"오류: '{name}' 지급월 {months} 가 잘못되었습니다.")
        if not months:
            if not cycle:
                warn.append(f"{name}: 지급주기·지급월이 없어 연 1회(4월)로 가정")
                cycle = "연"
            cy = next((k for k in DEFAULT_MONTHS if cycle.startswith(k)), None)
            if not cy:
                sys.exit(f"오류: '{name}' 지급주기 '{cycle}' 를 알 수 없습니다(월/분기/반기/연).")
            months = DEFAULT_MONTHS[cy]
            if cy != "월":
                warn.append(f"{name}: 지급월 미입력 → {cy} 기본값 {months}월로 가정")
        cur = (r[c["통화"]] if c["통화"] else "").upper()
        if cur not in fx:
            sys.exit(f"오류: '{name}' 통화 {cur} 환율이 없습니다. --fx \"{cur}=값\"")
        country = ((r[c["국가"]] if c["국가"] else "") or ("US" if cur == "USD" else "KR")).upper()
        acct = (r[c["계좌"]] if c["계좌"] else "") or "일반"
        per = money(r[c["회당"]]) if c["회당"] and r[c["회당"]] else money(r[c["연간"]]) / len(months)
        pay = qty * per * fx[cur]
        rate = 0.0 if acct in ("ISA", "연금", "IRP", "연금저축") else tax.get(country, 0.154)
        price = money(r[c["현재가"]]) if c["현재가"] else 0
        cost = money(r[c["단가"]]) if c["단가"] else 0
        it = {"종목": name, "계좌": acct, "국가": country, "월": months, "회당": pay, "세율": rate,
              "연세전": pay * len(months), "연세후": pay * len(months) * (1 - rate),
              "평가액": qty * price * fx[cur] if price else None, "매입액": qty * cost * fx[cur] if cost else None, "월별": [0.0] * 12}
        for m in months:
            it["월별"][m - 1] += pay
            gross_m[m - 1] += pay
            net_m[m - 1] += pay * (1 - rate)
        items.append(it)

    G, N = sum(gross_m), sum(net_m)
    val = sum(i["평가액"] or 0 for i in items)
    cost = sum(i["매입액"] or 0 for i in items)
    print(f"# 배당 캘린더\n\n- 종목 {len(items)}개 · 연 배당 세전 **{won(G)}원** · 세후 **{won(N)}원** · 월평균 세후 {won(N / 12)}원")
    if val:
        print(f"- 현재 배당수익률(세전) {G / val:.2%} (평가액 {won(val)}원)" + (f" · 매입가 대비 {G / cost:.2%}" if cost else ""))
    print(f"- 세율 가정: 일반계좌 " + ", ".join(f"{k} {v:.1%}" for k, v in tax.items()) + " · ISA·연금은 세전=세후로 계산 (현재 세법 확인 필요)")
    for w in warn:
        print(f"- 가정: {w}")

    mn = "1월 2월 3월 4월 5월 6월 7월 8월 9월 10월 11월 12월".split()
    print("\n## 월별 (원)\n\n| 월 | 세전 | 세후 | 막대(세후) |\n|---|---|---|---|")
    mx = max(net_m) or 1
    for i in range(12):
        print(f"| {mn[i]} | {won(gross_m[i])} | {won(net_m[i])} | {'■' * round(net_m[i] / mx * 20)} |")
    zero = [mn[i] for i in range(12) if net_m[i] == 0]
    print(f"\n- 배당이 없는 달: {', '.join(zero) if zero else '없음'} · 가장 적은 달 {mn[net_m.index(min(net_m))]} {won(min(net_m))}원 · 가장 많은 달 {mn[net_m.index(max(net_m))]} {won(max(net_m))}원")

    print("\n## 종목별\n\n| 종목 | 계좌 | 지급월 | 1회 | 연 세전 | 연 세후 | 비중 |\n|---|---|---|---|---|---|---|")
    for it in sorted(items, key=lambda i: -i["연세전"]):
        print(f"| {it['종목']} | {it['계좌']} | {','.join(map(str, it['월']))} | {won(it['회당'])} | {won(it['연세전'])} | {won(it['연세후'])} | {it['연세전'] / G:.0%} |")

    # 금융소득종합과세 점검(일반계좌 배당 + 다른 금융소득, 세전)
    general = sum(i["연세전"] for i in items if i["세율"] > 0) + money(a.other_income)
    print(f"\n## 금융소득 2천만원 기준 점검\n\n- 일반계좌 배당 세전 {won(general - money(a.other_income))}원 + 다른 금융소득 {won(money(a.other_income))}원 = {won(general)}원")
    if general > 2e7:
        print(f"- **2천만원 초과 {won(general - 2e7)}원** → 금융소득종합과세 대상 가능성. ISA·연금 계좌 활용, 지급 시기 분산 등을 세무 전문가와 확인")
    else:
        print(f"- 기준까지 {won(2e7 - general)}원 여유 (기준 금액·과세 방식은 현재 세법 확인 필요)")

    if a.goal:
        goal = money(a.goal)
        need = goal * 12 - N
        print(f"\n## 목표: 월 세후 {won(goal)}원\n")
        if need <= 0:
            print("- 이미 목표를 넘습니다(연평균 기준). 비는 달을 채우려면 지급월이 다른 종목을 보완")
        elif val:
            y = N / val
            print(f"- 부족한 연 세후 배당 {won(need)}원 → 지금 포트폴리오의 세후 수익률({y:.2%})이 유지된다면 약 **{won(need / y)}원** 추가 투자가 필요")
            for yy in (0.03, 0.05):
                print(f"  - 세후 수익률 {yy:.0%} 자산으로 채운다면 {won(need / yy)}원")
        else:
            print(f"- 부족한 연 세후 배당 {won(need)}원 (현재가를 넣으면 필요 투자금도 계산)")
            for yy in (0.03, 0.05):
                print(f"  - 세후 수익률 {yy:.0%} 자산으로 채운다면 {won(need / yy)}원")
        print("- 고배당일수록 배당 삭감·주가 하락 위험이 클 수 있으므로 배당 지속성(배당성향·현금흐름)을 함께 확인")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook()
        ws = wb.active
        ws.title = "월별 캘린더"
        ws.append(["종목", "계좌", *mn, "연 세전", "연 세후"])
        for it in items:
            ws.append([it["종목"], it["계좌"], *[round(x) for x in it["월별"]], round(it["연세전"]), round(it["연세후"])])
        ws.append(["합계(세전)", "", *[round(x) for x in gross_m], round(G), ""])
        ws.append(["합계(세후)", "", *[round(x) for x in net_m], "", round(N)])
        for cc in ws[1]:
            cc.font = Font(bold=True)
        wb.save(a.out)
        print(f"\n저장: {a.out}")


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: dividend-calendar

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
