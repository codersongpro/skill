#!/usr/bin/env python3
"""카드·계좌 지출 분석기: 여러 내역 파일을 합쳐 소비/환불/카드대금·이체를 나누고,
카테고리·월별 합계, 정기결제 후보, 잦은 소액 지출, 중복 의심 거래를 찾는다.

사용 예:
  python spending_tool.py 카드내역.xlsx
  python spending_tool.py 신한카드.xlsx 국민은행.csv --out 지출분석.xlsx
  python spending_tool.py 내역.csv --rules 내분류.csv --months 2026-01,2026-03

인식하는 열(자동): 날짜(거래일·이용일·승인일), 가맹점(가맹점명·이용처·적요·내용·거래처),
  금액(이용금액·승인금액·출금액·금액), 입금(입금액), 상태(취소·승인구분), 할부(할부개월).
분류 규칙 파일(선택): 키워드,카테고리 두 열. 기본 규칙보다 먼저 적용.
개인정보: 카드번호·계좌번호 열은 읽지도 출력하지도 않는다.
"""
import argparse, csv, io, math, re, statistics, sys
from datetime import datetime, date
from pathlib import Path

COL = {
    "날짜": ("거래일", "거래일자", "이용일", "이용일자", "승인일", "승인일자", "거래일시", "이용일시", "날짜", "일자", "결제일"),
    "가맹점": ("가맹점", "가맹점명", "이용처", "이용가맹점", "적요", "내용", "거래처", "사용처", "기재내용", "거래내용", "상호"),
    "금액": ("이용금액", "승인금액", "결제금액", "출금액", "출금", "찾으신금액", "금액", "사용금액", "결제원금", "이용금액(원)"),
    "입금": ("입금액", "입금", "맡기신금액"),
    "상태": ("취소여부", "승인구분", "상태", "구분", "거래구분", "매출구분"),
    "할부": ("할부", "할부개월", "할부기간"),
}
DEFAULT_RULES = [
    ("카드대금|카드결제|카드값|결제대금|신용카드", "카드대금(제외)"),
    ("본인|내계좌|이체|송금|토스|카카오페이 송금", "이체(확인)"),
    ("넷플릭스|NETFLIX|유튜브|YOUTUBE|멜론|지니뮤직|스포티파이|SPOTIFY|디즈니|티빙|웨이브|쿠팡와우|와우멤버십|네이버플러스|애플|APPLE|GOOGLE|구글|ChatGPT|OPENAI|CLAUDE|ANTHROPIC|밀리의서재|리디", "구독"),
    ("배민|배달의민족|요기요|쿠팡이츠|땡겨요", "배달"),
    ("스타벅스|STARBUCKS|투썸|이디야|메가커피|메가MGC|컴포즈|빽다방|폴바셋|커피|카페|공차|블루보틀", "카페"),
    ("GS25|CU|씨유|세븐일레븐|이마트24|편의점|미니스톱", "편의점"),
    ("이마트|홈플러스|롯데마트|코스트코|하나로|마트|식자재|노브랜드|트레이더스|컬리|오아시스", "장보기"),
    ("쿠팡|11번가|G마켓|지마켓|옥션|SSG|무신사|29CM|W컨셉|에이블리|지그재그|알리|ALIEXPRESS|테무|TEMU|네이버페이|스마트스토어", "온라인쇼핑"),
    ("주유|SK에너지|GS칼텍스|S-OIL|에쓰오일|현대오일뱅크|충전소|전기차충전", "주유·충전"),
    ("택시|카카오T|티머니|교통|버스|지하철|코레일|KTX|SRT|고속버스|주차|하이패스|도로공사", "교통"),
    ("SKT|SK텔레콤|KT|LG유플러스|LGU|알뜰폰|통신", "통신"),
    ("한전|전기요금|도시가스|가스|수도|관리비|아파트", "공과금·관리비"),
    ("보험|생명|화재|손해", "보험"),
    ("병원|의원|약국|치과|한의원|정형외과|소아과|안과|피부과", "의료"),
    ("학원|교습|학습지|교육|인강|도서|서점|교보|예스24|알라딘", "교육·도서"),
    ("식당|김밥|국밥|치킨|피자|버거|맥도날드|롯데리아|버거킹|KFC|분식|고기|초밥|스시|반점|짜장|레스토랑|뷔페|푸드", "외식"),
    ("CGV|메가박스|롯데시네마|넷마블|넥슨|스팀|STEAM|플레이스테이션|닌텐도|헬스|필라테스|요가|골프", "여가"),
    ("다이소|올리브영|생활", "생활용품"),
    ("삼성전자|LG전자|하이마트|전자랜드|디지털프라자|베스트샵|애플스토어", "가전·전자"),
]


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_table(path):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit(f"오류: {p.name} 은 .xls(구버전)입니다. 엑셀에서 .xlsx 또는 CSV로 저장해 주세요.")
    if ext in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [[v if isinstance(v, (datetime, date)) else ("" if v is None else str(v).strip()) for v in r]
                for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(str(c) for c in r)]
    # 헤더 = 날짜·금액 별칭이 함께 있는 첫 줄
    for i, r in enumerate(rows[:30]):
        cells = [str(c).replace(" ", "") for c in r]
        if any(c in COL["날짜"] for c in cells) and any(c in COL["금액"] + COL["입금"] for c in cells):
            header = cells
            return header, [dict(zip(header, list(x) + [""] * (len(header) - len(x)))) for x in rows[i + 1:]]
    sys.exit(f"오류: {p.name} 에서 날짜·금액 열을 찾지 못했습니다. 첫 30줄 안에 '이용일', '이용금액' 같은 열 제목이 있어야 합니다.")


def pick(header, key):
    return next((h for h in header if h in COL[key]), None)


def to_date(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = re.sub(r"\s+", " ", str(v)).strip()
    m = re.search(r"(\d{4})[.\-/년 ]+(\d{1,2})[.\-/월 ]+(\d{1,2})", s)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.search(r"^(\d{2})[.\-/](\d{1,2})[.\-/](\d{1,2})", s)
    if m:
        return date(2000 + int(m.group(1)), int(m.group(2)), int(m.group(3)))
    m = re.fullmatch(r"(\d{4})(\d{2})(\d{2}).*", s)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def to_num(v):
    s = re.sub(r"[,원\s₩]", "", str(v))
    if s in ("", "-"):
        return 0.0
    neg = s.startswith("(") and s.endswith(")")
    s = s.strip("()")
    try:
        return -float(s) if neg else float(s)
    except ValueError:
        return 0.0


def norm_merchant(s):
    s = re.sub(r"\(주\)|㈜|주식회사|\d{4,}|[_*#\-]", " ", str(s))
    return re.sub(r"\s+", " ", s).strip()[:20] or "(가맹점 없음)"


def classify(m, rules):
    for pat, cat in rules:
        if re.search(pat, m, re.I):
            return cat
    return "미분류"


def won(x):
    return f"{x:,.0f}원"


def main():
    ap = argparse.ArgumentParser(description="카드·계좌 지출 분석")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--rules", help="분류 규칙 CSV: 키워드,카테고리")
    ap.add_argument("--months", help="분석 기간 'YYYY-MM,YYYY-MM' (시작,끝)")
    ap.add_argument("--small", type=float, default=10000, help="소액 기준(원)")
    ap.add_argument("--out", help="결과 저장(.xlsx)")
    a = ap.parse_args()

    rules = []
    if a.rules:
        _, rr = read_rules(a.rules)
        rules += rr
    rules += DEFAULT_RULES

    tx = []
    for f in a.files:
        header, rows = read_table(f)
        c = {k: pick(header, k) for k in COL}
        if not c["가맹점"]:
            sys.exit(f"오류: {Path(f).name} 에서 가맹점·적요 열을 찾지 못했습니다. 열: {header}")
        for i, r in enumerate(rows, 1):
            d = to_date(r[c["날짜"]])
            if not d:
                continue
            out = to_num(r[c["금액"]]) if c["금액"] else 0.0
            inn = to_num(r[c["입금"]]) if c["입금"] else 0.0
            status = str(r[c["상태"]]) if c["상태"] else ""
            m = str(r[c["가맹점"]])
            cancel = bool(re.search(r"취소|환불|반품", status + m)) or out < 0
            amount = -abs(out) if cancel else (out if out else -inn)  # +: 지출, -: 환불·입금
            inst = re.search(r"\d+", str(r[c["할부"]])) if c["할부"] else None
            tx.append({"파일": Path(f).name, "행": i, "날짜": d, "가맹점": m, "정규화": norm_merchant(m), "금액": amount,
                       "할부": int(inst.group()) if inst and int(inst.group()) > 1 else 0, "취소": cancel,
                       "분류": classify(m, rules)})
    if not tx:
        sys.exit("오류: 읽은 거래가 없습니다.")
    if a.months:
        s, e = a.months.split(",")
        tx = [t for t in tx if s <= t["날짜"].strftime("%Y-%m") <= e]

    # 소비 / 환불 / 제외(카드대금·입금) 나누기
    for t in tx:
        if t["분류"] == "카드대금(제외)":
            t["성격"] = "카드대금(소비 제외)"
        elif t["금액"] < 0 and not t["취소"]:
            t["성격"] = "입금(소비 제외)"
        elif t["금액"] < 0:
            t["성격"] = "환불·취소"
        elif t["분류"] == "이체(확인)":
            t["성격"] = "이체(확인 필요)"
        else:
            t["성격"] = "소비"

    # 같은 날·같은 금액·같은 가맹점 = 중복 의심(삭제하지 않음)
    seen, dup = {}, []
    for t in tx:
        k = (t["날짜"], t["정규화"], t["금액"])
        if k in seen and seen[k]["파일"] != t["파일"]:
            dup.append((seen[k], t))
        seen.setdefault(k, t)

    spend = [t for t in tx if t["성격"] in ("소비", "환불·취소")]
    months = sorted({t["날짜"].strftime("%Y-%m") for t in tx})
    total = sum(t["금액"] for t in spend)
    nmon = len(months)
    d0, d1 = min(t["날짜"] for t in tx), max(t["날짜"] for t in tx)

    by_cat = {}
    for t in spend:
        by_cat.setdefault(t["분류"], {}).setdefault(t["날짜"].strftime("%Y-%m"), 0)
        by_cat[t["분류"]][t["날짜"].strftime("%Y-%m")] += t["금액"]

    # 정기결제 후보: 서로 다른 2개월 이상, 금액 변동 10% 이내
    groups = {}
    for t in spend:
        if t["금액"] > 0:
            groups.setdefault(t["정규화"], []).append(t)
    recurring = []
    for m, lst in groups.items():
        uniq = {(t["날짜"], t["금액"]): t for t in lst}.values()   # 카드·계좌에 같이 찍힌 건은 한 번만
        ms = {t["날짜"].strftime("%Y-%m") for t in uniq}
        amts = [t["금액"] for t in uniq]
        days = sorted(t["날짜"].day for t in uniq)
        # 정기결제 = 2개월 이상, 한 달에 한 번, 비슷한 날짜(±5일), 금액 변동 10% 이내
        if len(ms) >= 2 and len(amts) == len(ms) and max(days) - min(days) <= 10:
            med = statistics.median(amts)
            if all(abs(x - med) <= med * 0.1 for x in amts):
                recurring.append({"가맹점": m, "분류": lst[0]["분류"], "횟수": len(amts), "개월": len(ms), "월평균": sum(amts) / len(ms),
                                  "연환산": sum(amts) / len(ms) * 12, "결제일": f"매월 {statistics.median(days):.0f}일 전후"})
    recurring.sort(key=lambda r: -r["연환산"])

    small = [t for t in spend if 0 < t["금액"] <= a.small]
    small_cat = {}
    for t in small:
        small_cat.setdefault(t["분류"], [0, 0])
        small_cat[t["분류"]][0] += 1
        small_cat[t["분류"]][1] += t["금액"]
    top_m = {}
    for t in spend:
        top_m[t["정규화"]] = top_m.get(t["정규화"], 0) + t["금액"]

    print(f"# 지출 분석\n\n- 기간: {d0} ~ {d1} ({nmon}개월) · 거래 {len(tx)}건 · 파일 {len(a.files)}개")
    print(f"- **순소비 {won(total)}** (월평균 {won(total / max(nmon, 1))}) · 환불 {won(-sum(t['금액'] for t in spend if t['금액'] < 0))}")
    excl = [t for t in tx if t["성격"] not in ("소비", "환불·취소")]
    for k in ("카드대금(소비 제외)", "이체(확인 필요)", "입금(소비 제외)"):
        lst = [t for t in excl if t["성격"] == k]
        if lst:
            print(f"- {k}: {len(lst)}건 {won(sum(abs(t['금액']) for t in lst))}")
    inst = [t for t in spend if t["할부"]]
    if inst:
        print(f"- 할부 거래 {len(inst)}건: 이용금액 기준으로 집계함(월 납부액과 섞지 않음)")
    if dup:
        print(f"- 중복 의심 {len(dup)}건 {won(sum(y['금액'] for _, y in dup))}이 순소비에 포함되어 있음(아래 목록 확인 후 제외 여부 결정)")
    unc = sum(t["금액"] for t in spend if t["분류"] == "미분류")
    if unc:
        print(f"- 미분류 {won(unc)} ({unc / total:.0%}) → 상위 미분류 가맹점을 확인해 규칙에 추가하면 정확해짐")

    print("\n## 카테고리별 (월별)\n\n| 카테고리 | " + " | ".join(months) + " | 합계 | 비중 |\n|---|" + "---|" * (len(months) + 2))
    for cat, mm in sorted(by_cat.items(), key=lambda x: -sum(x[1].values())):
        s = sum(mm.values())
        print(f"| {cat} | " + " | ".join(f"{mm.get(m, 0):,.0f}" for m in months) + f" | {s:,.0f} | {s / total:.0%} |")

    print("\n## 정기결제 후보 (연환산 큰 순)\n")
    if recurring:
        print("| 가맹점 | 분류 | 결제 | 월평균 | 연환산 |\n|---|---|---|---|---|")
        for r in recurring:
            print(f"| {r['가맹점']} | {r['분류']} | {r['개월']}개월 {r['횟수']}회, {r['결제일']} | {won(r['월평균'])} | {won(r['연환산'])} |")
        print(f"\n정기결제 합계: 월 {won(sum(r['월평균'] for r in recurring))} · 연 {won(sum(r['연환산'] for r in recurring))}")
    else:
        print("2개월 이상 내역이 있어야 찾을 수 있습니다." if nmon < 2 else "없음")

    print(f"\n## {a.small:,.0f}원 이하 소액 지출\n")
    for cat, (n, s) in sorted(small_cat.items(), key=lambda x: -x[1][1])[:6]:
        print(f"- {cat}: {n}회 {won(s)} (월 {n / max(nmon, 1):.0f}회)")

    print("\n## 지출 많은 가맹점 TOP 10\n")
    for m, s in sorted(top_m.items(), key=lambda x: -x[1])[:10]:
        print(f"- {m}: {won(s)}")
    unc_m = sorted({t["정규화"] for t in spend if t["분류"] == "미분류"}, key=lambda m: -top_m.get(m, 0))[:10]
    if unc_m:
        print("\n미분류 가맹점(금액 큰 순): " + ", ".join(unc_m))

    if dup:
        print(f"\n## 중복 의심 ({len(dup)}건, 삭제하지 않음)\n")
        for x, y in dup[:15]:
            print(f"- {x['날짜']} {x['정규화']} {won(x['금액'])}: {x['파일']} {x['행']}행 ↔ {y['파일']} {y['행']}행")

    if a.out:
        from openpyxl import Workbook
        from openpyxl.styles import Font
        wb = Workbook()
        ws = wb.active
        ws.title = "거래"
        ws.append(["날짜", "가맹점", "금액", "분류", "성격", "할부", "파일", "행"])
        for t in sorted(tx, key=lambda t: t["날짜"]):
            ws.append([t["날짜"], t["가맹점"], t["금액"], t["분류"], t["성격"], t["할부"] or "", t["파일"], t["행"]])
        s2 = wb.create_sheet("카테고리월별")
        s2.append(["카테고리", *months, "합계"])
        for cat, mm in sorted(by_cat.items(), key=lambda x: -sum(x[1].values())):
            s2.append([cat, *[mm.get(m, 0) for m in months], sum(mm.values())])
        s3 = wb.create_sheet("정기결제")
        s3.append(["가맹점", "분류", "개월", "횟수", "월평균", "연환산", "결제일", "유지/해지(직접 기입)"])
        for r in recurring:
            s3.append([r["가맹점"], r["분류"], r["개월"], r["횟수"], round(r["월평균"]), round(r["연환산"]), r["결제일"], ""])
        for sh in wb.worksheets:
            for c in sh[1]:
                c.font = Font(bold=True)
            sh.freeze_panes = "A2"
        wb.save(a.out)
        print(f"\n저장: {a.out} (거래·카테고리월별·정기결제 시트. '분류' 열을 고쳐 다시 보내면 반영 가능)")


def read_rules(path):
    text = decode(Path(path).read_bytes())
    rows = [r for r in csv.reader(io.StringIO(text)) if len(r) >= 2 and r[0].strip()]
    if rows and rows[0][0].strip() in ("키워드", "keyword"):
        rows = rows[1:]
    return None, [(re.escape(r[0].strip()), r[1].strip()) for r in rows]


if __name__ == "__main__":
    main()
