<!-- 스킬 번들: trip-expense-settlement | 원본: https://github.com/codersongpro/skill/tree/main/skills/trip-expense-settlement -->
---
name: trip-expense-settlement
description: "여행·모임·동호회·학년 협의회 경비를 코드로 정산한다. 누가 얼마를 냈는지와 항목별로 누가 함께 썼는지(일부만 참여, 어른·아이 가중치, 특정인 제외, 환불), 외화 환율을 반영해 1인 부담액과 송금 횟수가 가장 적은 송금 목록, 단톡방 공유 문구, 정산표 엑셀을 만든다. '여행 경비 정산해줘', 'N빵 계산', '누가 누구한테 얼마 보내야 해?', '회비 정산', '엔화로 쓴 것도 같이 나눠줘'처럼 호출어가 없어도 여러 사람 비용 나누기면 이 스킬을 쓴다. 호출어: 경비정산, 정산, /정산."
---

# 경비정산

## 목적
영수증 메모만 있으면 **누가 누구에게 얼마를 보내면 끝나는지**를 정확히 계산해 바로 단톡방에 붙여 넣을 수 있게 한다.

## 입력
사용자가 표를 주면 그대로 쓰고, 말이나 메모로 주면 AI가 아래 CSV로 옮긴 뒤 **사용자에게 한 번 보여 주고** 실행한다.
```csv
항목,결제자,금액,통화,참여자,메모
숙소 2박,민수,480000,KRW,전체,
이자카야,민수,15400,JPY,"민수,지영,현우",서연 먼저 들어감
입장권,서연,34800,JPY,"민수:1,지영:1,현우:1,서연:0.5",아이 반값
렌터카,현우,15만,KRW,제외:서연,
보증금 환불,민수,-50000,KRW,전체,
```
- 참여자: 빈칸·`전체` = 모두, `이름,이름` = 그 사람만, `이름:2` = 가중치, `제외:이름` = 그 사람 빼고.
- 금액 음수 = 환불·공동 수입. `15만`처럼 써도 된다.
- 외화는 `--rates "JPY=9.21,USD=1385"`. 카드 실제 청구액(원화)을 알면 원화로 적는 것이 가장 정확하다고 알린다.

## 실행
```bash
python scripts/settle.py 경비.csv --rates "JPY=9.21" --round 100 --out 정산.xlsx
python scripts/settle.py 경비.xlsx --people "민수,지영,현우,서연"    # 지출이 없는 참가자도 포함
```
코드를 실행할 수 없으면 사람별 낸 돈·부담할 돈 표까지 계산하고 "수기 계산, 검산 필요"를 붙인다.

## 작업 절차
1. 참가자 명단을 확정한다. 표에 한 번도 안 나온 사람(돈을 안 낸 참가자)이 있으면 `--people`에 넣는다.
2. 실행 결과의 **사람별 차액 합이 0**인지 확인한다(스크립트가 맞춰 줌). 이름 오타는 스크립트가 멈추고 알려 준다.
3. 송금 목록과 단톡방 문구를 준다. 반올림 단위(기본 10원)는 모임 성격에 맞게 묻지 않고 100원으로 써도 된다.
4. "왜 내가 이만큼이야?" 질문에 답할 수 있게 그 사람이 참여한 항목만 골라 설명한다.

## 출력 형식
```text
요약: 총액 · 인원 · 송금 ○번
송금 목록 (굵게)
단톡방 공유용 코드블록
사람별 표 (낸 돈 · 부담할 돈 · 차액)
파일: 정산.xlsx (내역·사람별·송금 시트)
```

## 하지 말 것
- 환율을 추측해 넣지 않는다. 모르면 사용자에게 묻거나, 카드 청구 원화 금액을 쓰자고 제안한다.
- 계좌번호를 결과에 넣지 않는다.


---

<!-- 참고 파일: examples/sample_trip.csv -->
## 📎 참고 파일: `examples/sample_trip.csv`

항목,결제자,금액,통화,참여자,메모
숙소 2박,민수,480000,KRW,전체,
항공권 수수료,지영,36000,KRW,전체,
라멘 저녁,현우,6800,JPY,전체,
이자카야,민수,15400,JPY,"민수,지영,현우",서연 먼저 숙소 들어감
유니버설 입장권,서연,"34,800",JPY,"민수:1,지영:1,현우:1,서연:1",
기념품(지영 개인),지영,3200,JPY,지영,
렌터카,현우,15만,KRW,제외:서연,서연 운전 안 함
숙소 보증금 환불,민수,-50000,KRW,전체,


---

<!-- 참고 파일: scripts/settle.py -->
## 📎 참고 파일: `scripts/settle.py`

#!/usr/bin/env python3
"""여행·모임 경비 정산기: 누가 얼마를 냈고 누가 함께 썼는지로 1인 부담액과 최소 송금 목록을 계산한다.

사용 예:
  python settle.py 경비.csv
  python settle.py 경비.xlsx --rates "USD=1385,JPY=9.21" --round 100 --out 정산.xlsx
  python settle.py 경비.csv --people "민수,지영,현우,서연"

경비 표 열: 항목, 결제자, 금액, (통화), (참여자), (메모)
  - 참여자 칸: 비우거나 '전체' → 모두. '민수,지영' → 그 사람들만. '민수:2,지영:1' → 가중치(어른·아이 등).
  - '제외:현우' → 현우만 빼고 전체.
  - 금액이 음수면 환불·공동 수입(나눠서 돌려받음).
  - 통화가 원화가 아니면 --rates 로 환율 지정(1단위당 원). 카드 실제 청구액을 알면 원화로 적는 편이 정확하다.
"""
import argparse, csv, io, math, re, sys
from pathlib import Path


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
    hi = next((i for i, r in enumerate(rows) if any(c in ("결제자", "낸 사람", "낸사람", "지불") for c in r)), None)
    if hi is None:
        sys.exit("오류: '결제자' 열을 찾지 못했습니다. 열: 항목, 결제자, 금액, 통화, 참여자")
    h = rows[hi]
    return h, [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def col(h, *names):
    return next((c for c in h if c in names), None)


def amount(s):
    s = str(s).replace(",", "").replace("원", "").strip()
    m = re.fullmatch(r"(-?[\d.]+)\s*(만)?", s)
    if not m:
        return None
    v = float(m.group(1))
    return v * 10000 if m.group(2) else v


def main():
    ap = argparse.ArgumentParser(description="경비 정산")
    ap.add_argument("file")
    ap.add_argument("--people", help="참가자 전체(쉼표). 생략하면 표에 나온 이름 전체")
    ap.add_argument("--rates", default="", help="환율 'USD=1385,JPY=9.21' (1단위당 원)")
    ap.add_argument("--round", type=int, default=10, help="송금액 반올림 단위(원)")
    ap.add_argument("--out", help="결과 저장(.xlsx)")
    a = ap.parse_args()

    h, rows = read_table(a.file)
    c_item, c_payer, c_amt = col(h, "항목", "내용", "사용처"), col(h, "결제자", "낸 사람", "낸사람", "지불"), col(h, "금액", "비용", "결제금액")
    c_cur, c_part, c_memo = col(h, "통화", "화폐"), col(h, "참여자", "대상", "나눌 사람", "참여"), col(h, "메모", "비고")
    if not c_amt:
        sys.exit("오류: '금액' 열이 없습니다.")
    rates = {"KRW": 1.0, "원": 1.0, "": 1.0}
    for part in filter(None, a.rates.split(",")):
        k, v = part.split("=")
        rates[k.strip().upper()] = float(v)

    names_in = set()
    for r in rows:
        if r[c_payer]:
            names_in.add(r[c_payer])
        if c_part:
            for x in re.split(r"[,/·\s]+", re.sub(r"제외[:：]?", "", r[c_part])):
                x = re.sub(r"[:：][\d.]+$", "", x).strip()
                if x and x != "전체":
                    names_in.add(x)
    people = [p.strip() for p in a.people.split(",")] if a.people else sorted(names_in)
    unknown = names_in - set(people)
    if unknown:
        sys.exit(f"오류: 참가자 목록에 없는 이름 {sorted(unknown)}. 오타인지 확인하거나 --people 에 추가해 주세요.")

    paid = {p: 0.0 for p in people}
    owe = {p: 0.0 for p in people}
    items, warn = [], []
    for i, r in enumerate(rows, 2):
        if not r[c_amt]:
            continue
        v = amount(r[c_amt])
        if v is None:
            warn.append(f"{i}행 금액 '{r[c_amt]}' 을 읽지 못해 제외")
            continue
        cur = (r[c_cur] if c_cur else "").upper()
        if cur not in rates:
            sys.exit(f"오류: {i}행 통화 {cur} 의 환율이 없습니다. --rates \"{cur}=값\" 을 주세요.")
        krw = v * rates[cur]
        payer = r[c_payer]
        if payer not in paid:
            sys.exit(f"오류: {i}행 결제자가 비어 있거나 목록에 없습니다: '{payer}'")
        spec = (r[c_part] if c_part else "").strip()
        weights = {}
        if not spec or spec == "전체":
            weights = {p: 1.0 for p in people}
        elif spec.startswith("제외"):
            ex = {x.strip() for x in re.split(r"[,/·\s]+", re.sub(r"제외[:：]?", "", spec)) if x.strip()}
            weights = {p: 1.0 for p in people if p not in ex}
        else:
            for x in re.split(r"[,/·]+|\s+", spec):
                if not x.strip():
                    continue
                m = re.match(r"(.+?)[:：]([\d.]+)$", x.strip())
                weights[m.group(1) if m else x.strip()] = float(m.group(2)) if m else 1.0
        tw = sum(weights.values())
        if tw == 0:
            sys.exit(f"오류: {i}행 참여자가 없습니다.")
        paid[payer] += krw
        for p, w in weights.items():
            owe[p] += krw * w / tw
        items.append((r[c_item] if c_item else f"{i}행", payer, v, cur or "KRW", krw, ", ".join(f"{p}{'' if w == 1 else f'×{w:g}'}" for p, w in weights.items()) if len(weights) < len(people) or any(w != 1 for w in weights.values()) else "전체"))

    bal = {p: paid[p] - owe[p] for p in people}  # +: 받을 돈, -: 낼 돈
    # 최소 송금: 가장 많이 받을 사람 ↔ 가장 많이 낼 사람 매칭
    cred = sorted([[p, b] for p, b in bal.items() if b > 0.5], key=lambda x: -x[1])
    debt = sorted([[p, -b] for p, b in bal.items() if b < -0.5], key=lambda x: -x[1])
    transfers = []
    while cred and debt:
        c, d = cred[0], debt[0]
        x = min(c[1], d[1])
        transfers.append((d[0], c[0], x))
        c[1] -= x
        d[1] -= x
        if c[1] < 0.5:
            cred.pop(0)
        if d[1] < 0.5:
            debt.pop(0)
        cred.sort(key=lambda x: -x[1])
        debt.sort(key=lambda x: -x[1])
    R = a.round
    rnd = lambda x: int(math.floor(x / R + 0.5) * R)

    total = sum(i[4] for i in items)
    print(f"# 경비 정산\n\n- 참가 {len(people)}명 · 지출 {len(items)}건 · 총 {total:,.0f}원 · 1인 평균 {total / len(people):,.0f}원")
    if any(i[3] != "KRW" for i in items):
        print("- 환율: " + ", ".join(f"{k} {v:g}원" for k, v in rates.items() if k not in ("KRW", "원", "")))
    for w in warn:
        print(f"- 주의: {w}")
    print("\n## 사람별\n\n| 이름 | 낸 돈 | 부담할 돈 | 차액 |\n|---|---|---|---|")
    for p in people:
        print(f"| {p} | {paid[p]:,.0f} | {owe[p]:,.0f} | {'+' if bal[p] >= 0 else ''}{bal[p]:,.0f} |")
    print(f"\n## 송금 목록 ({len(transfers)}번이면 끝, {R}원 단위 반올림)\n")
    for f, t, x in transfers:
        print(f"- **{f} → {t}: {rnd(x):,}원**")
    diff = sum(rnd(x) for *_, x in transfers) - sum(x for *_, x in transfers)
    if abs(diff) >= 1:
        print(f"\n(반올림 때문에 합계가 {diff:+,.0f}원 달라짐)")

    print("\n## 단톡방 공유용\n\n```")
    print(f"[정산] 총 {total:,.0f}원 / {len(people)}명")
    for f, t, x in transfers:
        print(f"{f} → {t} {rnd(x):,}원")
    print("항목별 내역은 정산표 참고")
    print("```")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook()
        ws = wb.active
        ws.title = "내역"
        ws.append(["항목", "결제자", "금액", "통화", "원화", "나눈 사람"])
        for it in items:
            ws.append([it[0], it[1], it[2], it[3], round(it[4]), it[5]])
        s2 = wb.create_sheet("사람별")
        s2.append(["이름", "낸 돈", "부담할 돈", "차액(+받을/-낼)"])
        for p in people:
            s2.append([p, round(paid[p]), round(owe[p]), round(bal[p])])
        s3 = wb.create_sheet("송금")
        s3.append(["보내는 사람", "받는 사람", "금액"])
        for f, t, x in transfers:
            s3.append([f, t, rnd(x)])
        for sh in wb.worksheets:
            for c in sh[1]:
                c.font = Font(bold=True)
        wb.save(a.out)
        print(f"\n저장: {a.out}")


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: trip-expense-settlement

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
