#!/usr/bin/env python3
"""보험정리: 가족 보험 보장 내역 표로 사람별 보장 지도, 겹치는 보장(실손·배상책임은 중복 보상 안 됨), 점검 항목에서 빈 곳, 보험료 합계·갱신형 비중·만기를 정리한다.
상품 추천은 하지 않는다. 보장 금액·조건은 보험증권과 약관으로 확인한다.

사용 예:
  python insurance.py 보장내역.csv
  python insurance.py 보장내역.csv --income 6000000 --today 2026-12-01 --out 보험정리.xlsx

보장내역 열: 보험명, 피보험자, 보장항목, 보장금액 (선택: 월보험료, 갱신(갱신형/비갱신형), 만기(2045-03 또는 80세), 납입만기, 생년(피보험자 나이 계산용))
  - 한 보험의 여러 보장은 행을 나눠 쓰고, 월보험료는 그 보험의 첫 행에만 적는다.
  - 증권 PDF·사진은 AI가 읽어 이 표로 옮긴 뒤 사용자에게 확인받는다.
"""
import argparse, csv, io, re, sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

# 보장 분류: 위에서부터 처음 맞는 것 (수술·입원을 진단비보다 먼저 본다). (분류, 정규식, 성격) 성격 = 실손(비례보상) / 정액 / 배상(비례보상)
CATS = [
    ("실손의료비", r"실손|실비|의료비\s*(보상|실손)|상해.*의료비|질병.*의료비", "실손"),
    ("일상생활배상책임", r"배상책임|일상생활배상|가족일상", "배상"),
    ("운전자(벌금·합의금·변호사)", r"교통사고처리|형사합의|벌금|변호사선임|운전자", "정액"),
    ("수술비", r"수술", "정액"),
    ("입원일당", r"입원\s*일당|입원비|입원\s*급여", "정액"),
    ("유사암 진단비", r"유사암|갑상선암|제자리암|경계성|기타피부암", "정액"),
    ("암 진단비", r"(?<!유사)암\s*진단|일반암|고액암|암진단", "정액"),
    ("뇌혈관 진단비", r"뇌혈관|뇌졸중|뇌출혈|뇌경색", "정액"),
    ("심장 진단비", r"허혈성|급성심근|심근경색|심혈관|심장", "정액"),
    ("사망", r"사망", "정액"),
    ("후유장해", r"후유장해|장해", "정액"),
    ("치아", r"치아|보철|임플란트", "정액"),
    ("화재·주택", r"화재|주택|누수", "정액"),
    ("자동차(대인·대물 등)", r"대인|대물|자기신체|자동차상해|자기차량|자차", "정액"),
]
# 점검 항목: 비어 있으면 "확인해 볼 곳"으로만 알린다 (가입 권유 아님)
CHECK = ["실손의료비", "일상생활배상책임", "암 진단비", "뇌혈관 진단비", "심장 진단비"]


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
        rows = [["" if v is None else (v.strftime("%Y-%m-%d") if isinstance(v, datetime) else str(v).strip()) for v in r]
                for r in ws.iter_rows(values_only=True)]
    elif p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽지 못합니다. .xlsx 로 다시 저장해 주세요.")
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(r)]
    hi = next((i for i, r in enumerate(rows[:10]) if "보장항목" in r or "담보" in r), None)
    if hi is None:
        sys.exit("오류: '보장항목'(또는 담보) 열이 필요합니다.")
    h = ["보장항목" if c == "담보" else c for c in rows[hi]]
    return [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def money(s):
    s = str(s).replace(",", "").replace("원", "").replace(" ", "").strip()
    if not s:
        return 0.0
    m = re.fullmatch(r"(?:(\d+(?:\.\d+)?)억)?(?:(\d+(?:\.\d+)?)천만)?(?:(\d+(?:\.\d+)?)백만)?(?:(\d+(?:\.\d+)?)만)?(\d+)?", s)
    if m and any(m.groups()):
        a, b, c, d, e = (float(x) if x else 0 for x in m.groups())
        return a * 1e8 + b * 1e7 + c * 1e6 + d * 1e4 + e
    try:
        return float(s)
    except ValueError:
        return 0.0


def classify(item):
    for name, rx, kind in CATS:
        if re.search(rx, item):
            return name, kind
    return "기타", "정액"


def fmt(v):
    if v >= 1e8 and v % 1e7 == 0:
        return f"{v / 1e8:g}억"
    if v >= 1e4:
        return f"{v / 1e4:,.0f}만"
    return f"{v:,.0f}"


def main():
    ap = argparse.ArgumentParser(description="보험 보장 정리")
    ap.add_argument("file")
    ap.add_argument("--income", type=float, help="가구 월 소득(세후, 원). 보험료 비중 계산용")
    ap.add_argument("--today")
    ap.add_argument("--out")
    a = ap.parse_args()
    today = datetime.strptime(a.today, "%Y-%m-%d").date() if a.today else date.today()

    rows = read_rows(a.file)
    data, premium, renew, expiry, born = [], {}, {}, {}, {}
    last_policy = ""
    for r in rows:
        pol = r.get("보험명", "").strip() or last_policy
        last_policy = pol
        who = r.get("피보험자", "").strip() or "본인"
        item = r.get("보장항목", "").strip()
        if not item:
            continue
        cat, kind = classify(item)
        amt = money(r.get("보장금액", ""))
        data.append({"pol": pol, "who": who, "item": item, "cat": cat, "kind": kind, "amt": amt})
        p = money(r.get("월보험료", ""))
        if p and (pol, who) not in premium:
            premium[(pol, who)] = p
        if r.get("갱신", ""):
            renew[pol] = "비갱신" not in r["갱신"] and "갱신" in r["갱신"]
        if r.get("만기", "") and pol not in expiry:
            expiry[pol] = r["만기"].strip()
        if r.get("생년", "") and who not in born:
            born[who] = int(re.sub(r"\D", "", r["생년"])[:4] or 0)

    people = list(dict.fromkeys(d["who"] for d in data))
    # 가족형 배상책임: 계약자 한 명의 보험으로 가족 모두 보장되는 경우가 많다 → 다른 가족 칸에도 '가족형'으로 표시
    fam = [d for d in data if d["cat"] == "일상생활배상책임" and "가족" in d["item"]]
    print("# 보험 보장 정리\n")
    total_p = sum(premium.values())
    rp = sum(v for (pol, _), v in premium.items() if renew.get(pol))
    print(f"- 보험 {len(set(d['pol'] for d in data))}개 · 피보험자 {len(people)}명 · **월 보험료 {total_p:,.0f}원**"
          + (f" (가구 소득의 {total_p / a.income * 100:.1f}%)" if a.income else ""))
    if rp:
        print(f"- 갱신형 보험료 {rp:,.0f}원 ({rp / total_p * 100:.0f}%) → 갱신 때 오를 수 있음")

    # 사람별 보장 지도
    cats = [c for c, _, _ in CATS] + ["기타"]
    grid = defaultdict(lambda: defaultdict(list))
    for d in data:
        grid[d["who"]][d["cat"]].append(d)
    covered_by_family = {p for p in people if fam and not grid[p]["일상생활배상책임"]}
    print("\n## 사람별 보장 지도\n")
    print("| 보장 | " + " | ".join(people) + " |\n|---|" + "---|" * len(people))
    for c in cats:
        if not any(grid[p][c] for p in people):
            continue
        cells = []
        for p in people:
            ds = grid[p][c]
            if not ds:
                cells.append("가족형(확인 필요)" if c == "일상생활배상책임" and p in covered_by_family else "—")
            elif ds[0]["kind"] == "정액":
                cells.append(f"{fmt(sum(d['amt'] for d in ds))} ({len(ds)}건)" if len(ds) > 1 else fmt(ds[0]["amt"]))
            else:
                cells.append(f"{len(ds)}건 가입" if len(ds) > 1 else "가입")
        print(f"| {c} | " + " | ".join(cells) + " |")

    # 겹침
    print("\n## 겹치는 보장\n")
    dup = []
    for p in people:
        for c in ("실손의료비", "일상생활배상책임"):
            pols = sorted(set(d["pol"] for d in grid[p][c]))
            if len(pols) > 1:
                dup.append(f"- **{p} · {c}** {len(pols)}개 ({', '.join(pols)}): 실제 손해만큼만 나눠 보상(비례보상). "
                           "보험료만 더 낼 수 있음 → 보장 범위·자기부담금·갱신 조건 비교 확인 필요")
        for c in ("입원일당", "수술비", "암 진단비"):
            pols = sorted(set(d["pol"] for d in grid[p][c]))
            if len(pols) > 1:
                dup.append(f"- {p} · {c} {len(pols)}개: 정액이라 각각 받음 (합계 {fmt(sum(d['amt'] for d in grid[p][c]))}). 의도한 수준인지 확인")
    fam_liab = [d for d in data if d["cat"] == "일상생활배상책임"]
    if len(set(d["pol"] for d in fam_liab)) > 1:
        dup.append("- 가족형 일상생활배상책임은 한 명이 가입해도 가족이 함께 보장될 수 있음 → 가족 전체 중복 여부 확인 필요")
    print("\n".join(dup) if dup else "- 비례보상 보장(실손·배상책임)의 중복은 없습니다.")

    # 점검 항목
    print("\n## 확인해 볼 곳 (가입 권유 아님)\n")
    gaps = []
    for p in people:
        miss = [c for c in CHECK if not grid[p][c] and not (c == "일상생활배상책임" and p in covered_by_family)]
        if miss:
            gaps.append(f"- {p}: {', '.join(miss)} 항목이 표에 없음 → 다른 증권에 있는지, 필요한지 확인")
    car = any(re.search(r"자동차", d["pol"]) for d in data)
    if car and not any(d["cat"].startswith("운전자") for d in data):
        gaps.append("- 자동차보험은 있으나 운전자 비용(벌금·합의금) 보장이 표에 없음 → 자동차보험 특약에 있는지 확인")
    print("\n".join(gaps) if gaps else "- 점검 항목이 모두 있습니다.")

    # 만기
    exp_lines = []
    for pol, e in expiry.items():
        who = next(d["who"] for d in data if d["pol"] == pol)
        m = re.match(r"(\d{4})", e)
        age_m = re.match(r"(\d+)\s*세", e)
        if m and int(m.group(1)) - today.year <= 10:
            exp_lines.append(f"- {pol} ({who}): {e} 만기 — 10년 안에 끝남")
        elif age_m and int(age_m.group(1)) <= 80:
            exp_lines.append(f"- {pol} ({who}): {e} 만기 — 그 나이 이후에는 보장이 없음")
    if exp_lines:
        print("\n## 만기 확인\n\n" + "\n".join(exp_lines))
    other = [d for d in data if d["cat"] == "기타"]
    if other:
        print("\n## 분류하지 못한 보장 (직접 확인)\n\n" + "\n".join(f"- {d['pol']} · {d['who']}: {d['item']} {fmt(d['amt'])}" for d in other))
    print("\n※ 보장 금액·지급 조건·면책기간은 약관마다 다릅니다. 해지·변경 전에는 보험사·설계사와 조건을 확인하세요."
          "\n※ 기존 보험을 해지하고 새로 가입하면 나이·건강 상태 때문에 보험료가 오르거나 가입이 거절될 수 있습니다.")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook(); ws = wb.active; ws.title = "보장 지도"
        ws.append(["보장"] + people)
        for c in cats:
            if any(grid[p][c] for p in people):
                ws.append([c] + [sum(d["amt"] for d in grid[p][c]) or ("가입" if grid[p][c] else "") for p in people])
        w2 = wb.create_sheet("보장 목록")
        w2.append(["보험명", "피보험자", "보장항목", "분류", "보장금액", "월보험료"])
        for d in data:
            w2.append([d["pol"], d["who"], d["item"], d["cat"], d["amt"], premium.get((d["pol"], d["who"]), "")])
        for sh in (ws, w2):
            for c in sh[1]:
                c.font = Font(bold=True)
            sh.column_dimensions["A"].width = 26
        wb.save(a.out)
        print(f"\n파일: {a.out}")


if __name__ == "__main__":
    main()
