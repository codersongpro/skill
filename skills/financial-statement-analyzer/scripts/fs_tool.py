#!/usr/bin/env python3
"""재무제표 분석기: OpenDART에서 사업보고서 재무제표를 받아(선택) 수익성·성장·안정성·현금흐름 지표와 경고 신호를 계산한다.

1) 받기 (OpenDART API 키 필요, 무료: https://opendart.fss.or.kr → 인증키 신청)
   Windows:  set DART_API_KEY=발급받은키      macOS/Linux: export DART_API_KEY=발급받은키
   python fs_tool.py fetch --corp 삼성전자 --years 2021-2025 --out 삼성전자.csv
   python fs_tool.py fetch --corp 005930 --years 2022-2025 --fs OFS --out 삼성전자_별도.csv
2) 분석 (받은 CSV 또는 직접 만든 표)
   python fs_tool.py analyze 삼성전자.csv
   python fs_tool.py analyze 삼성전자.csv --price 58000 --shares 5969782550 --out 분석.xlsx

직접 만든 표 형식: 첫 열 '항목', 나머지 열은 연도(2022, 2023 …). 단위는 원(또는 --unit 억/백만/천).
  항목 예: 매출액, 영업이익, 당기순이익, 자산총계, 부채총계, 자본총계, 유동자산, 유동부채,
          영업활동현금흐름, 유형자산의 취득, 무형자산의 취득, 이자비용, 현금및현금성자산
보안: API 키는 환경변수로만 읽고 화면·파일에 출력하지 않는다.
"""
import argparse, csv, io, json, os, re, sys, time, urllib.parse, urllib.request, zipfile
from pathlib import Path

API = "https://opendart.fss.or.kr/api"
ALIASES = {
    "매출액": ["매출액", "수익(매출액)", "매출", "영업수익", "매출및지분법손익", "수익"],
    "영업이익": ["영업이익", "영업이익(손실)", "영업손익"],
    "당기순이익": ["당기순이익", "당기순이익(손실)", "연결당기순이익", "당기순손익", "연결당기순이익(손실)"],
    "지배순이익": ["지배기업의소유주에게귀속되는당기순이익", "지배기업소유주지분", "지배기업의소유주지분"],
    "자산총계": ["자산총계"], "부채총계": ["부채총계"], "자본총계": ["자본총계"],
    "유동자산": ["유동자산"], "유동부채": ["유동부채"], "현금": ["현금및현금성자산"],
    "영업현금흐름": ["영업활동현금흐름", "영업활동으로인한현금흐름", "영업활동순현금흐름"],
    "유형자산취득": ["유형자산의취득", "유형자산취득"], "무형자산취득": ["무형자산의취득", "무형자산취득"],
    "이자비용": ["이자비용", "금융비용", "금융원가"],
}
SJ_PREF = {"매출액": "IS", "영업이익": "IS", "당기순이익": "IS", "지배순이익": "IS", "이자비용": "IS",
           "영업현금흐름": "CF", "유형자산취득": "CF", "무형자산취득": "CF"}
UNIT = {"원": 1, "천": 1e3, "백만": 1e6, "억": 1e8}


def norm(s):
    return re.sub(r"[\s·ㆍ]", "", str(s)).replace("（", "(").replace("）", ")")


def amount(s):
    s = str(s).replace(",", "").strip()
    if s in ("", "-"):
        return None
    neg = s.startswith("(") and s.endswith(")")
    try:
        v = float(s.strip("()"))
    except ValueError:
        return None
    return -v if neg else v


# ---------------- fetch ----------------
def get(url, params):
    q = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(3):
        try:
            with urllib.request.urlopen(q, timeout=30) as r:
                return r.read()
        except Exception as e:
            if attempt == 2:
                sys.exit(f"오류: OpenDART 접속 실패({type(e).__name__}). 인터넷 연결·회사 방화벽을 확인해 주세요.")
            time.sleep(2 * (attempt + 1))


def corp_list(key):
    cache = Path.home() / ".cache" / "fs_tool" / "corpCode.xml"
    if not cache.exists() or time.time() - cache.stat().st_mtime > 7 * 86400:
        raw = get(f"{API}/corpCode.xml", {"crtfc_key": key})
        if raw[:2] != b"PK":
            msg = raw.decode("utf-8", "replace")
            sys.exit("오류: 회사 목록을 받지 못했습니다. API 키를 확인해 주세요. 응답: " + re.sub(r"\s+", " ", msg)[:200])
        cache.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            cache.write_bytes(z.read(z.namelist()[0]))
    import xml.etree.ElementTree as ET
    out = []
    for el in ET.parse(cache).getroot().iter("list"):
        out.append({k: (el.findtext(k) or "").strip() for k in ("corp_code", "corp_name", "stock_code")})
    return out


def find_corp(key, q):
    cs = corp_list(key)
    if re.fullmatch(r"\d{6}", q):
        hit = [c for c in cs if c["stock_code"] == q]
    elif re.fullmatch(r"\d{8}", q):
        hit = [c for c in cs if c["corp_code"] == q]
    else:
        hit = [c for c in cs if c["corp_name"] == q] or [c for c in cs if q in c["corp_name"]]
        listed = [c for c in hit if c["stock_code"]]
        hit = listed or hit
    if not hit:
        sys.exit(f"오류: '{q}' 회사를 찾지 못했습니다. 정확한 회사명이나 종목코드 6자리를 넣어 주세요.")
    if len(hit) > 1 and not any(c["corp_name"] == q for c in hit):
        print("여러 회사가 검색되었습니다. 정확한 이름이나 종목코드로 다시 실행해 주세요:")
        for c in hit[:15]:
            print(f"- {c['corp_name']} (종목코드 {c['stock_code'] or '비상장'}, 고유번호 {c['corp_code']})")
        sys.exit(1)
    return next((c for c in hit if c["corp_name"] == q), hit[0])


def fetch_year(key, corp_code, year, fs):
    raw = get(f"{API}/fnlttSinglAcntAll.json", {"crtfc_key": key, "corp_code": corp_code, "bsns_year": str(year),
                                                  "reprt_code": "11011", "fs_div": fs})
    data = json.loads(raw.decode("utf-8"))
    st = data.get("status")
    if st == "013":
        return None  # 해당 연도 자료 없음
    if st != "000":
        sys.exit(f"오류: OpenDART {st} {data.get('message', '')} (020: 요청 한도 초과, 010/011: 키 문제)")
    return data["list"]


def cmd_fetch(a):
    key = os.environ.get("DART_API_KEY", "").strip()
    if not key:
        sys.exit("오류: 환경변수 DART_API_KEY 가 없습니다. https://opendart.fss.or.kr 에서 인증키를 받아 설정해 주세요.")
    corp = find_corp(key, a.corp)
    y1, y2 = map(int, a.years.split("-")) if "-" in a.years else (int(a.years), int(a.years))
    table, order = {}, []
    got = []
    for y in range(y1, y2 + 1):
        rows = fetch_year(key, corp["corp_code"], y, a.fs)
        if rows is None and a.fs == "CFS":
            rows = fetch_year(key, corp["corp_code"], y, "OFS")  # 연결 없는 회사
        if rows is None:
            print(f"- {y}: 사업보고서 재무제표 없음(아직 공시 전이거나 비상장)")
            continue
        got.append(y)
        for r in rows:
            k = (r.get("sj_div", ""), r.get("account_nm", "").strip())
            if k not in table:
                table[k] = {}
                order.append(k)
            table[k][y] = r.get("thstrm_amount", "")
            if y == y1 and r.get("frmtrm_amount"):
                table[k].setdefault(y - 1, r.get("frmtrm_amount", ""))
        time.sleep(0.3)
    if not got:
        sys.exit("오류: 받은 재무제표가 없습니다.")
    years = sorted({y for v in table.values() for y in v})
    out = Path(a.out or f"{corp['corp_name']}_{a.fs}.csv")
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["구분", "항목", *years])
        for k in order:
            w.writerow([k[0], k[1], *[table[k].get(y, "") for y in years]])
    print(f"저장: {out} · {corp['corp_name']} ({corp['stock_code'] or '비상장'}) · {'연결' if a.fs == 'CFS' else '별도'} · {years[0]}~{years[-1]} · 단위: 원")


# ---------------- analyze ----------------
def load_wide(path, unit):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        raw = p.read_bytes()
        text = next(raw.decode(e) for e in ("utf-8-sig", "cp949") if _ok(raw, e))
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(text))]
    rows = [r for r in rows if any(c for c in r)]
    h = rows[0]
    ycols = [(j, int(re.search(r"(19|20)\d{2}", c).group())) for j, c in enumerate(h) if re.search(r"(19|20)\d{2}", c)]
    if not ycols:
        sys.exit("오류: 연도 열(2023, 2024 …)을 찾지 못했습니다.")
    sj = h.index("구분") if "구분" in h else None
    name_col = h.index("항목") if "항목" in h else (1 if sj == 0 else 0)
    items = []
    for r in rows[1:]:
        vals = {y: amount(r[j]) for j, y in ycols if j < len(r)}
        vals = {y: v * UNIT[unit] for y, v in vals.items() if v is not None}
        items.append((r[sj] if sj is not None else "", norm(r[name_col]), vals))
    return sorted({y for _, y in ycols}), items


def _ok(raw, enc):
    try:
        raw.decode(enc)
        return True
    except UnicodeDecodeError:
        return False


def pick(items, key):
    names = [norm(x) for x in ALIASES[key]]
    pref = SJ_PREF.get(key, "BS")
    cands = [(sj, n, v) for sj, n, v in items if n in names or re.sub(r"\(.*?\)", "", n) in names]
    if not cands:
        return {}
    cands.sort(key=lambda x: (0 if x[0] in (pref, "CIS" if pref == "IS" else pref) else 1, names.index(x[1]) if x[1] in names else 99))
    return cands[0][2]


def cmd_analyze(a):
    years, items = load_wide(a.file, a.unit)
    d = {k: pick(items, k) for k in ALIASES}
    missing = [k for k in ("매출액", "영업이익", "당기순이익", "자본총계") if not d[k]]
    eok = lambda v: "-" if v is None else f"{v / 1e8:,.0f}"
    pc = lambda v: "-" if v is None else f"{v:.1%}"
    x = lambda v: "-" if v is None else f"{v:.1f}배"
    div = lambda p, q: (p / q) if p is not None and q not in (None, 0) else None

    rows, flags = [], []
    for i, y in enumerate(years):
        g = lambda k: d[k].get(y)
        prev = years[i - 1] if i else None
        ni = g("지배순이익") or g("당기순이익")
        eq_avg = (g("자본총계") + d["자본총계"][prev]) / 2 if prev and g("자본총계") and d["자본총계"].get(prev) else g("자본총계")
        capex = abs(g("유형자산취득") or 0) + abs(g("무형자산취득") or 0) if (g("유형자산취득") is not None or g("무형자산취득") is not None) else None
        fcf = g("영업현금흐름") - capex if g("영업현금흐름") is not None and capex is not None else None
        rev_prev = d["매출액"].get(prev) if prev else None
        rows.append({
            "연도": y, "매출액": g("매출액"), "영업이익": g("영업이익"), "순이익": ni, "영업CF": g("영업현금흐름"), "CAPEX": capex, "FCF": fcf,
            "매출성장": div(g("매출액") - rev_prev, abs(rev_prev)) if g("매출액") is not None and rev_prev else None,
            "영업이익률": div(g("영업이익"), g("매출액")), "순이익률": div(ni, g("매출액")),
            "ROE": div(ni, eq_avg), "ROA": div(ni, g("자산총계")),
            "부채비율": div(g("부채총계"), g("자본총계")), "유동비율": div(g("유동자산"), g("유동부채")),
            "FCF마진": div(fcf, g("매출액")), "현금전환": div(g("영업현금흐름"), ni) if ni and ni > 0 else None,
            "이자보상": div(g("영업이익"), abs(g("이자비용"))) if g("이자비용") else None,
        })
    rows = [r for r in rows if r["매출액"] is not None or r["순이익"] is not None]
    if not rows:
        sys.exit("오류: 매출액·순이익을 찾지 못했습니다. 항목 이름을 확인해 주세요.")

    last = rows[-1]
    print(f"# 재무 분석 ({rows[0]['연도']}~{last['연도']}, 단위: 억원)")
    if missing:
        print(f"\n- 찾지 못한 항목: {', '.join(missing)} → 관련 지표는 '-'")
    print("\n## 손익·현금흐름\n\n| 연도 | 매출액 | 성장률 | 영업이익 | 영업이익률 | 순이익 | 영업CF | CAPEX | FCF |\n|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['연도']} | {eok(r['매출액'])} | {pc(r['매출성장'])} | {eok(r['영업이익'])} | {pc(r['영업이익률'])} | {eok(r['순이익'])} | "
              f"{eok(r['영업CF'])} | {eok(r['CAPEX'])} | {eok(r['FCF'])} |")
    print("\n## 수익성·안정성\n\n| 연도 | ROE | ROA | 부채비율 | 유동비율 | FCF마진 | 영업CF/순이익 | 이자보상배율 |\n|---|---|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['연도']} | {pc(r['ROE'])} | {pc(r['ROA'])} | {pc(r['부채비율'])} | {pc(r['유동비율'])} | {pc(r['FCF마진'])} | "
              f"{x(r['현금전환'])} | {x(r['이자보상'])} |")

    def cagr(k):
        f, l = rows[0][k], rows[-1][k]
        n = rows[-1]["연도"] - rows[0]["연도"]
        return (l / f) ** (1 / n) - 1 if f and l and f > 0 and l > 0 and n > 0 else None
    print(f"\n- 연평균 성장률(CAGR): 매출 {pc(cagr('매출액'))} · 영업이익 {pc(cagr('영업이익'))} · FCF {pc(cagr('FCF'))}")

    # 경고 신호
    if any(r["영업이익"] is not None and r["영업이익"] < 0 for r in rows[-2:]):
        flags.append("최근 2년 안에 영업적자")
    if last["부채비율"] and last["부채비율"] > 2:
        flags.append(f"부채비율 {last['부채비율']:.0%} (200% 초과, 업종 확인: 금융·건설은 원래 높음)")
    if last["유동비율"] and last["유동비율"] < 1:
        flags.append(f"유동비율 {last['유동비율']:.0%} (100% 미만: 단기 지급 여력 확인)")
    low_cash = [r["연도"] for r in rows if r["현금전환"] is not None and r["현금전환"] < 0.8]
    if len(low_cash) >= 2:
        flags.append(f"영업현금흐름이 순이익의 80% 미만인 해: {low_cash} (이익의 질 확인: 매출채권·재고 증가 여부)")
    neg_fcf = [r["연도"] for r in rows if r["FCF"] is not None and r["FCF"] < 0]
    if len(neg_fcf) >= 2:
        flags.append(f"FCF 적자인 해: {neg_fcf} (투자 확대기인지, 자금 조달은 어떻게 했는지 확인)")
    if last["이자보상"] is not None and last["이자보상"] < 1.5:
        flags.append(f"이자보상배율 {last['이자보상']:.1f}배 (1.5배 미만)")
    margins = [r["영업이익률"] for r in rows if r["영업이익률"] is not None]
    if len(margins) >= 3 and margins[-1] < min(margins[:-1]) * 0.7:
        flags.append("최근 영업이익률이 과거 최저보다 30% 이상 낮음")
    print("\n## 확인할 신호\n")
    print("\n".join(f"- {f}" for f in flags) if flags else "- 기계적 경고 신호 없음 (업종 특성·일회성 항목은 별도 확인)")

    if a.price and a.shares:
        cap = a.price * a.shares
        ni, eq, fcf = last["순이익"], d["자본총계"].get(last["연도"]), last["FCF"]
        print(f"\n## 밸류에이션 (주가 {a.price:,.0f}원 × {a.shares:,.0f}주 = 시가총액 {cap / 1e8:,.0f}억원, {last['연도']} 실적 기준)\n")
        print(f"- PER {x(div(cap, ni)) if ni and ni > 0 else '적자'} · PBR {x(div(cap, eq))} · FCF 수익률 {pc(div(fcf, cap))} · 이익 수익률 {pc(div(ni, cap))}")
        print("- 과거 실적 기준이다. 업종 평균·과거 자기 밴드와 비교해서만 의미가 있다.")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook()
        ws = wb.active
        ws.title = "지표"
        cols = list(rows[0].keys())
        ws.append(cols)
        for r in rows:
            ws.append([r[c] for c in cols])
        for c in ws[1]:
            c.font = Font(bold=True)
        s2 = wb.create_sheet("경고")
        for f in flags or ["없음"]:
            s2.append([f])
        wb.save(a.out)
        print(f"\n저장: {a.out}")


def main():
    ap = argparse.ArgumentParser(description="재무제표 분석기")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("fetch")
    p.add_argument("--corp", required=True, help="회사명 또는 종목코드 6자리")
    p.add_argument("--years", required=True, help="예: 2021-2025")
    p.add_argument("--fs", default="CFS", choices=("CFS", "OFS"), help="CFS 연결(기본) / OFS 별도")
    p.add_argument("--out")
    p = sub.add_parser("analyze")
    p.add_argument("file")
    p.add_argument("--unit", default="원", choices=list(UNIT), help="표의 금액 단위")
    p.add_argument("--price", type=float, help="현재 주가(원)")
    p.add_argument("--shares", type=float, help="발행주식수(보통주)")
    p.add_argument("--out")
    a = ap.parse_args()
    (cmd_fetch if a.cmd == "fetch" else cmd_analyze)(a)


if __name__ == "__main__":
    main()
