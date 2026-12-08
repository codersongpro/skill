#!/usr/bin/env python3
"""ETF·종목 겹침 분석: 보유 ETF의 구성종목을 펼쳐(look-through) 실제로 어느 종목에 얼마가 들어가 있는지,
ETF끼리 얼마나 겹치는지, 집중도가 어느 정도인지 계산한다.

사용 예:
  python overlap.py 보유.csv --constituents 구성종목폴더/
  python overlap.py 보유.csv --constituents 구성종목.csv --top 20 --out 겹침분석.xlsx

보유 파일 열: 종목명(ETF 이름 또는 개별 종목), 평가금액   (또는 수량 + 현재가)
구성종목:
  - 폴더: ETF마다 파일 하나. 파일 이름(확장자 뺀 것)이 보유 파일의 ETF 이름과 같아야 한다.
          운용사 홈페이지에서 받은 CSV·XLSX를 그대로 넣어도 된다(머리글 줄 위의 안내 문구는 건너뜀).
  - 파일 하나: ETF, 종목명, 비중 세 열(긴 표).
  구성종목 열 이름: 종목명/Name/Holding/구성종목명, 비중/Weight/Weight (%)/비중(%), (티커/Ticker/종목코드), (섹터/Sector), (국가/Location)
보유 파일에 있지만 구성종목 자료가 없는 이름은 개별 종목(자기 자신 100%)으로 본다.
"""
import argparse, csv, io, re, sys
from collections import defaultdict
from pathlib import Path

NAME = ("종목명", "구성종목명", "구성종목", "종목", "Name", "Holding", "Holdings", "Security Name", "Description", "이름")
WEIGHT = ("비중", "비중(%)", "비중 (%)", "Weight", "Weight (%)", "Weight(%)", "% of Net Assets", "% Weight", "Weight %", "구성비중", "평가비중(%)")
TICKER = ("티커", "Ticker", "Symbol", "종목코드", "코드", "ISIN")
SECTOR = ("섹터", "Sector", "업종", "GICS Sector")
COUNTRY = ("국가", "Location", "Country", "지역")
ETFCOL = ("ETF", "ETF명", "펀드명", "상품명")
AMOUNT = ("평가금액", "금액", "평가액", "Market Value")
QTY, PRICE = ("수량", "보유수량", "Shares"), ("현재가", "가격", "Price")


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
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    elif p.suffix.lower() == ".xls":
        sys.exit(f"오류: {p.name} 은 .xls 입니다. 엑셀에서 .xlsx 로 다시 저장해 주세요.")
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    hi = next((i for i, r in enumerate(rows[:30]) if any(c in need for c in r)), None)
    if hi is None:
        sys.exit(f"오류: {p.name} 에서 {need[0]} 열을 찾지 못했습니다.")
    h = rows[hi]
    return h, [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def col(h, names):
    return next((c for c in h if c in names), None)


def num(s):
    s = str(s).replace(",", "").replace("%", "").replace("원", "").replace("$", "").strip()
    if not s or s in ("-", "--"):
        return None
    total, rest = 0.0, s
    for u, m in (("억", 1e8), ("만", 1e4)):
        if u in rest:
            head, rest = rest.split(u, 1)
            total += float(head or 1) * m
    try:
        return total + (float(rest) if rest else 0)
    except ValueError:
        return None


SUFFIX = re.compile(r"\b(inc|corp|corporation|co|ltd|plc|company|holdings?|group|sa|nv|ag|se)\b\.?", re.I)
OTHER = re.compile(r"^\s*(기타|그\s*외|나머지|other|others|all others)\b", re.I)
CLASS = re.compile(r"\b(class|cl)\s*[abc]\b|\s[abc]$", re.I)


def norm(name, merge_classes=True):
    """'Apple Inc.' ↔ 'APPLE INC' ↔ '애플' 같은 표기 차이를 줄인다(한글·영문 이름끼리는 별칭 파일로)."""
    n = name.strip()
    n = re.sub(r"\(주\)|㈜|주식회사|보통주", "", n)
    if merge_classes:
        n = CLASS.sub("", n)
    n = SUFFIX.sub("", n)
    n = re.sub(r"[\s.,&'\-/]+", "", n).lower()
    return n


def load_aliases(path):
    """별칭 파일: 이름,대표이름 (예: 애플,Apple)"""
    al = {}
    if path:
        _, rows = read_table(path, ("이름", "별칭"))
        for r in rows:
            vals = [v for v in r.values() if v]
            if len(vals) >= 2:
                al[norm(vals[0])] = vals[1]
    return al


def load_constituents(path):
    """→ {ETF이름: [ {name, key, w, ticker, sector, country} ]}"""
    p = Path(path)
    out = {}
    files = sorted(x for x in p.iterdir() if x.suffix.lower() in (".csv", ".xlsx", ".xlsm")) if p.is_dir() else [p]
    for f in files:
        h, rows = read_table(f, NAME + ETFCOL)
        cn, cw = col(h, NAME), col(h, WEIGHT)
        if not cn or not cw:
            sys.exit(f"오류: {f.name} 에 종목명·비중 열이 없습니다. (열: {h[:8]})")
        ce, ct, cs, cc = col(h, ETFCOL), col(h, TICKER), col(h, SECTOR), col(h, COUNTRY)
        for r in rows:
            w = num(r[cw])
            name = r[cn]
            if w is None or not name or name.lower() in ("cash", "현금", "원화예금", "설정현금액"):
                continue
            if OTHER.match(name):  # '기타 490종목', 'Other' → 공개 안 된 나머지로 처리
                continue
            etf = r[ce] if ce and r[ce] else f.stem
            out.setdefault(etf, []).append({"name": name, "w": w, "ticker": r.get(ct, "") if ct else "",
                                             "sector": r.get(cs, "") if cs else "", "country": r.get(cc, "") if cc else ""})
    # 비중이 0~1 소수로 적힌 파일이면 %로 바꾼다
    for etf, items in out.items():
        tot = sum(i["w"] for i in items)
        if 0 < tot <= 1.5:
            for i in items:
                i["w"] *= 100
    return out


def main():
    ap = argparse.ArgumentParser(description="ETF·종목 겹침 분석")
    ap.add_argument("holdings")
    ap.add_argument("--constituents", required=True, help="구성종목 폴더 또는 긴 표 파일")
    ap.add_argument("--aliases", help="별칭 파일(이름,대표이름)")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--limit-one", type=float, default=10.0, help="한 종목 실질 비중 경고 기준(%%)")
    ap.add_argument("--keep-classes", action="store_true", help="Class A/C 같은 주식 종류를 합치지 않음")
    ap.add_argument("--out")
    a = ap.parse_args()

    merge = not a.keep_classes
    alias = load_aliases(a.aliases)
    key = lambda n: norm(alias.get(norm(n, merge), n), merge)
    cons = load_constituents(a.constituents)
    cons_by_key = {norm(k, False): k for k in cons}

    h, rows = read_table(a.holdings, NAME + ETFCOL)
    cn, ca, cq, cp = col(h, NAME + ETFCOL), col(h, AMOUNT), col(h, QTY), col(h, PRICE)
    hold = []
    for r in rows:
        name = r[cn]
        if not name:
            continue
        amt = num(r[ca]) if ca else None
        if amt is None and cq and cp and num(r[cq]) is not None and num(r[cp]) is not None:
            amt = num(r[cq]) * num(r[cp])
        if not amt:
            continue
        hold.append((name, amt))
    if not hold:
        sys.exit("오류: 보유 파일에서 '평가금액'(또는 수량·현재가)을 읽지 못했습니다.")
    total = sum(x for _, x in hold)

    expo = defaultdict(lambda: {"amt": 0.0, "via": defaultdict(float), "label": "", "sector": "", "country": ""})
    etf_vec, notes = {}, []
    for name, amt in hold:
        etf = cons.get(name) or (cons.get(cons_by_key.get(norm(name, False), "")) if norm(name, False) in cons_by_key else None)
        if etf:
            cover = sum(i["w"] for i in etf)
            vec = defaultdict(float)
            for i in etf:
                k = key(i["name"])
                vec[k] += i["w"]
                e = expo[k]
                e["amt"] += amt * i["w"] / 100
                e["via"][name] += amt * i["w"] / 100
                e["label"] = e["label"] or i["name"]
                e["sector"] = e["sector"] or i["sector"]
                e["country"] = e["country"] or i["country"]
            if cover < 95:
                rest = amt * (100 - cover) / 100
                e = expo[f"__기타__{name}"]
                e["amt"] += rest
                e["via"][name] += rest
                e["label"] = f"(공개 안 된 나머지: {name})"
                notes.append(f"{name}: 구성종목 비중 합이 {cover:.1f}%뿐 → 나머지 {100 - cover:.1f}%는 '공개 안 된 나머지'로 따로 둠. 전체 구성종목 파일을 받으면 더 정확함")
            elif cover > 105:
                notes.append(f"{name}: 비중 합이 {cover:.1f}% (레버리지·파생 포함일 수 있음)")
            etf_vec[name] = vec
        else:
            k = key(name)
            e = expo[k]
            e["amt"] += amt
            e["via"]["직접 보유"] += amt
            e["label"] = e["label"] or name

    real = {k: v for k, v in expo.items() if not k.startswith("__기타__")}
    ranked = sorted(real.items(), key=lambda kv: -kv[1]["amt"])
    shares = [v["amt"] / total for _, v in ranked]
    hhi = sum(s * s for s in shares)
    top10 = sum(shares[:10]) * 100

    print(f"# ETF·종목 겹침 분석\n\n총 평가금액 {total:,.0f}원 · 보유 {len(hold)}개(ETF {len(etf_vec)}개) · 펼친 종목 {len(real)}개")
    print(f"상위 10종목 실질 비중 {top10:.1f}% · 실질 분산 종목 수(1/HHI) {1 / hhi:.0f}개" if hhi else "")
    print(f"\n## 실질 보유 상위 {a.top}종목\n\n| 순위 | 종목 | 실질 금액 | 비중 | 어디서 |\n|---:|---|---:|---:|---|")
    warn = []
    for i, (k, v) in enumerate(ranked[:a.top], 1):
        pct = v["amt"] / total * 100
        via = ", ".join(f"{n} {x / v['amt'] * 100:.0f}%" for n, x in sorted(v["via"].items(), key=lambda t: -t[1]))
        print(f"| {i} | {v['label']} | {v['amt']:,.0f} | {pct:.1f}% | {via} |")
        if pct >= a.limit_one:
            warn.append(f"{v['label']} 실질 비중 {pct:.1f}% (기준 {a.limit_one:g}%)")
        if len(v["via"]) >= 3:
            warn.append(f"{v['label']}: {len(v['via'])}곳에서 중복 보유")

    names = list(etf_vec)
    pairs = []
    if len(names) >= 2:
        print("\n## ETF끼리 겹치는 정도\n\n겹침 = 두 ETF에서 같은 종목 비중의 작은 쪽을 모두 더한 값. 100%면 사실상 같은 ETF.\n")
        print("| | " + " | ".join(names) + " |\n|---|" + "---:|" * len(names))
        for x in names:
            cells = []
            for y in names:
                if x == y:
                    cells.append("-")
                    continue
                ov = sum(min(w, etf_vec[y].get(k, 0)) for k, w in etf_vec[x].items())
                cells.append(f"{ov:.0f}%")
                if x < y:
                    common = len(set(etf_vec[x]) & set(etf_vec[y]))
                    pairs.append((x, y, ov, common))
            print(f"| {x} | " + " | ".join(cells) + " |")
        partial = [n for n in names if sum(etf_vec[n].values()) < 95]
        if partial:
            print(f"\n※ {', '.join(partial)}은(는) 구성종목 일부만 있어 겹침은 **최소값**입니다. 전체 목록이면 더 커질 수 있습니다.")
        for x, y, ov, common in sorted(pairs, key=lambda t: -t[2]):
            if ov >= 50:
                warn.append(f"{x} ↔ {y} 겹침 {ov:.0f}% (공통 종목 {common}개): 둘을 함께 들 이유(수수료·환헤지·세금 계좌)가 없다면 하나로 줄일 수 있음")
    for label, field in (("섹터", "sector"), ("국가", "country")):
        agg = defaultdict(float)
        for k, v in real.items():
            if v[field]:
                agg[v[field]] += v["amt"]
        if agg and sum(agg.values()) / total > .5:
            print(f"\n## {label}별 실질 비중 (자료가 있는 부분)\n\n| {label} | 비중 |\n|---|---:|")
            for s, x in sorted(agg.items(), key=lambda t: -t[1])[:10]:
                print(f"| {s} | {x / total * 100:.1f}% |")
    print("\n## 확인할 것\n")
    for w in warn + notes or ["특별히 걸리는 점 없음"]:
        print(f"- {w}")
    print("\n※ 구성종목 비중은 받은 날짜 기준이며 매일 바뀝니다. 투자 권유가 아니라 현재 보유의 구조를 보여 주는 계산입니다.")

    if a.out:
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "실질 보유"
        ws.append(["종목", "실질 금액", "비중(%)", "섹터", "국가"] + [n for n, _ in hold])
        for k, v in sorted(expo.items(), key=lambda kv: -kv[1]["amt"]):
            ws.append([v["label"], round(v["amt"]), round(v["amt"] / total * 100, 2), v["sector"], v["country"]]
                      + [round(v["via"].get(n, 0) + (v["via"].get("직접 보유", 0) if n not in etf_vec and key(n) == k else 0)) for n, _ in hold])
        if pairs:
            ws2 = wb.create_sheet("ETF 겹침")
            ws2.append(["ETF A", "ETF B", "겹침(%)", "공통 종목 수"])
            for p in sorted(pairs, key=lambda t: -t[2]):
                ws2.append([p[0], p[1], round(p[2], 1), p[3]])
        wb.save(a.out)
        print(f"\n파일: {a.out}")


if __name__ == "__main__":
    main()
