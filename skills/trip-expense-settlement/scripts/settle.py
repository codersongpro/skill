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
