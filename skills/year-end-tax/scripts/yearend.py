#!/usr/bin/env python3
"""연말정산 미리보기: 근로소득자의 결정세액과 환급(추가납부)액을 계산하고, 남은 기간에 할 수 있는 절세 행동의 효과를 숫자로 보여 준다.

사용 예:
  python yearend.py template 입력.csv              # 빈 입력표 만들기
  python yearend.py calc 입력.csv                  # 계산
  python yearend.py calc 입력.csv --out 연말정산.xlsx
  python yearend.py calc 입력.csv --what-if "IRP=+300만" --what-if "체크카드=+200만"

입력: '항목,값' 두 열(CSV·XLSX). 같은 항목을 여러 줄 쓰면 더한다. 교육비_유초중고·교육비_대학은 자녀 한 명당 한 줄.
세법 수치는 아래 RULES(2026년 귀속 기준)에 모아 두었다. 바뀌면 여기만 고친다.
결과는 미리보기다. 실제 정산은 회사·홈택스 간소화 자료와 다를 수 있다.
"""
import argparse, copy, csv, io, sys
from pathlib import Path

# ── 2026년 귀속(2027년 1~2월 정산) 규칙 ───────────────────────────────
# ※ 표시는 출처마다 설명이 달라 국세청 안내로 확인이 필요한 값
RULES = {
    "세율": [(14_000_000, .06), (50_000_000, .15), (88_000_000, .24), (150_000_000, .35),
            (300_000_000, .38), (500_000_000, .40), (1_000_000_000, .42), (float("inf"), .45)],
    "근로소득공제": [(5_000_000, .70, 0), (15_000_000, .40, 3_500_000), (45_000_000, .15, 7_500_000),
                (100_000_000, .05, 12_000_000), (float("inf"), .02, 14_750_000)],
    "근로소득공제_한도": 20_000_000,
    "기본공제_1인": 1_500_000, "경로우대": 1_000_000, "장애인": 2_000_000, "부녀자": 500_000, "한부모": 1_000_000,
    # 신용카드 등: 총급여 25% 초과분부터. 공제율과 한도
    "카드_최저비율": .25,
    "카드_공제율": {"신용카드": .15, "체크카드현금영수증": .30, "문화체육": .30, "전통시장": .40, "대중교통": .40},
    "카드_기본한도": {"7천이하": 3_000_000, "7천초과": 2_500_000},
    "카드_자녀추가": {"7천이하": (500_000, 1_000_000), "7천초과": (250_000, 500_000)},  # (자녀1명, 2명이상) ※
    "카드_추가한도": {"7천이하": 3_000_000, "7천초과": 2_000_000},  # 전통시장·대중교통(·문화체육)
    "주택청약_율": .40, "주택청약_납입한도": 3_000_000,
    # 세액공제
    "자녀세액공제": (250_000, 550_000, 400_000),  # 1명, 2명, 3명째부터 1명당 ※ 대상 나이(2026년 귀속 9세 이상 등) 확인
    "출산입양": (300_000, 500_000, 700_000),  # 첫째, 둘째, 셋째 이상
    "연금_저축한도": 6_000_000, "연금_합산한도": 9_000_000, "연금_율": (.15, .12), "연금_기준급여": 55_000_000,
    "보험_한도": 1_000_000, "보험_율": .12, "장애인보험_율": .15,
    "의료비_문턱": .03, "의료비_일반한도": 7_000_000, "의료비_율": .15, "난임_율": .30, "미숙아_율": .20,
    "교육비_율": .15, "교육비_유초중고한도": 3_000_000, "교육비_대학한도": 9_000_000,
    "기부_소액율": 100 / 110, "기부_소액한도": 100_000, "기부_1천이하율": .15, "기부_1천초과율": .30,
    "월세_한도": 10_000_000, "월세_율": (.17, .15), "월세_급여상한": 80_000_000, "월세_고율기준": 55_000_000,
    "표준세액공제": 130_000, "혼인세액공제": 500_000,
    "지방소득세율": .10,
}

FIELDS = [  # (항목, 설명) 입력표 순서
    ("총급여", "비과세 제외 연간 급여(원). 원천징수영수증 '총급여'"),
    ("기납부소득세", "올해 월급에서 뗀 소득세 합계(지방소득세 제외)"),
    ("배우자공제", "예/아니오. 배우자 연 소득금액 100만원 이하(근로소득만이면 총급여 500만원 이하)"),
    ("부양가족수", "본인·배우자 제외 기본공제 대상 인원(자녀·부모 등)"),
    ("경로우대인원", "기본공제 대상 중 70세 이상"),
    ("장애인인원", "기본공제 대상 중 장애인(본인 포함)"),
    ("부녀자", "예/아니오"), ("한부모", "예/아니오"),
    ("국민연금", "본인 부담분"), ("건강보험", "장기요양 포함 본인 부담분"), ("고용보험", "본인 부담분"),
    ("주택청약", "무주택 세대주·총급여 7천만원 이하만 입력"), ("주택자금공제", "주택임차차입금·장기주택저당 이자 공제액(직접 계산한 공제액)"),
    ("신용카드", "일반 신용카드 사용액(아래 항목 제외)"), ("체크카드현금영수증", "체크카드·현금영수증"),
    ("문화체육", "도서·공연·박물관·미술관·신문·수영장 등(총급여 7천 초과면 신용카드로 합산)"),
    ("전통시장", ""), ("대중교통", ""),
    ("카드한도자녀수", "신용카드 한도 상향 대상 자녀 수(20세 이하 등, 요건 확인)"),
    ("자녀세액공제대상", "자녀세액공제 대상 자녀 수(나이 요건 확인)"),
    ("출산입양순번", "올해 출산·입양한 아이가 몇째인지(1/2/3). 여러 명이면 여러 줄"),
    ("연금저축", ""), ("IRP", "퇴직연금 개인 납입분"),
    ("보장성보험", ""), ("장애인전용보험", ""),
    ("의료비_일반", "부양가족 의료비(한도 700만원 대상)"),
    ("의료비_본인등", "본인·65세 이상·장애인·6세 이하·산정특례자"),
    ("의료비_난임", ""), ("의료비_미숙아", "미숙아·선천성이상아"),
    ("교육비_본인", ""), ("교육비_유초중고", "자녀 1명당 한 줄"), ("교육비_대학", "자녀 1명당 한 줄"),
    ("기부금_정치", ""), ("기부금_고향사랑", ""), ("기부금_특례", "국가·지자체·재난 등"), ("기부금_일반", "종교 외 지정기부금"), ("기부금_종교", ""),
    ("월세", "연간 지급액. 무주택 세대주·총급여 8천만원 이하"),
    ("혼인세액공제", "예/아니오. 2024~2026년 혼인신고, 생애 1회"),
]
YES = {"예", "y", "yes", "o", "true", "1", "네", "해당"}
MULTI = {"교육비_유초중고", "교육비_대학", "출산입양순번"}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def money(s):
    """'3억', '5,000만', '1200000', '+300만' → 숫자"""
    s = str(s).replace(",", "").replace("원", "").replace(" ", "").strip()
    if not s:
        return 0.0
    sign = -1 if s.startswith("-") else 1
    s = s.lstrip("+-")
    total, rest = 0.0, s
    for u, m in (("억", 1e8), ("천만", 1e7), ("만", 1e4)):
        if u in rest:
            head, rest = rest.split(u, 1)
            total += float(head or 1) * m
    return sign * (total + (float(rest) if rest else 0))


def read_input(path):
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    known = {k for k, _ in FIELDS}
    d, unknown = {}, []
    for r in rows:
        if len(r) < 2 or not r[0] or r[0] in ("항목",):
            continue
        k, v = r[0].replace(" ", ""), r[1]
        if k not in known:
            unknown.append(k)
            continue
        if k in MULTI:
            d.setdefault(k, []).append(money(v))
        elif k in ("배우자공제", "부녀자", "한부모", "혼인세액공제"):
            d[k] = v.strip().lower() in YES
        else:
            d[k] = d.get(k, 0) + money(v)
    return d, unknown


def g(d, k):
    v = d.get(k, 0)
    return sum(v) if isinstance(v, list) else (v or 0)


def progressive(base, R):
    tax, prev = 0.0, 0.0
    for top, rate in R["세율"]:
        if base > prev:
            tax += (min(base, top) - prev) * rate
        prev = top
    return tax


def earned_deduction(pay, R):
    """근로소득공제: 구간별 (상한, 율, 앞 구간까지 누적 공제액)"""
    prev_top = 0
    for top, rate, fixed in R["근로소득공제"]:
        if pay <= top:
            return min(fixed + (pay - prev_top) * rate, R["근로소득공제_한도"])
        prev_top = top
    return R["근로소득공제_한도"]


def card_deduction(d, pay, R):
    """신용카드 등 소득공제. 최저사용금액을 공제율 낮은 수단부터 차감(신용→체크·문화→전통시장·대중교통)."""
    hi = pay > 70_000_000
    key = "7천초과" if hi else "7천이하"
    use = {k: g(d, k) for k in R["카드_공제율"]}
    if hi:  # 총급여 7천 초과: 문화체육은 별도 공제율 없음 → 신용카드로 합산
        use["신용카드"] += use.pop("문화체육")
    total_use = sum(use.values())
    floor = pay * R["카드_최저비율"]
    info = {"사용액합계": total_use, "최저사용금액": floor}
    if total_use <= floor:
        info.update(공제=0.0, 메모=f"사용액이 총급여의 25%({floor:,.0f}원)에 못 미쳐 공제 없음. 남은 문턱 {floor - total_use:,.0f}원")
        return 0.0, info
    rest, ded = floor, {}
    for grp in (["신용카드"], ["체크카드현금영수증", "문화체육"], ["전통시장", "대중교통"]):
        for k in grp:
            if k not in use:
                continue
            take = min(use[k], rest)
            rest -= take
            ded[k] = (use[k] - take) * R["카드_공제율"][k]
    gross = sum(ded.values())
    kids = int(g(d, "카드한도자녀수"))
    add1, add2 = R["카드_자녀추가"][key]
    base_limit = R["카드_기본한도"][key] + (add2 if kids >= 2 else add1 if kids == 1 else 0)
    basic = min(gross, base_limit)
    extra_pool = sum(ded.get(k, 0) for k in ("전통시장", "대중교통", "문화체육"))
    extra = min(gross - basic, extra_pool, R["카드_추가한도"][key])
    info.update(공제전금액=gross, 기본한도=base_limit, 추가공제=extra, 공제=basic + extra,
                한도까지남은공제=max(base_limit - gross, 0))
    return basic + extra, info


def compute(d, R=RULES):
    pay = g(d, "총급여")
    steps = []
    s = lambda k, v, note="": steps.append((k, round(v), note))
    ed = earned_deduction(pay, R)
    s("총급여", pay)
    s("근로소득공제", -ed)
    income = pay - ed
    s("근로소득금액", income)

    people = 1 + (1 if d.get("배우자공제") else 0) + int(g(d, "부양가족수"))
    personal = people * R["기본공제_1인"] + int(g(d, "경로우대인원")) * R["경로우대"] + int(g(d, "장애인인원")) * R["장애인"]
    if d.get("한부모"):
        personal += R["한부모"]
    elif d.get("부녀자") and income <= 30_000_000:
        personal += R["부녀자"]
    pension_ins = g(d, "국민연금")
    social = g(d, "건강보험") + g(d, "고용보험")
    house = min(g(d, "주택청약"), R["주택청약_납입한도"]) * R["주택청약_율"] if pay <= 70_000_000 else 0
    house += g(d, "주택자금공제")
    card, cinfo = card_deduction(d, pay, R)

    def tax_for(itemized):
        """itemized=False: 특별소득공제·특별세액공제·월세 대신 표준세액공제 13만원"""
        ded = personal + pension_ins + card + ((social + house) if itemized else 0)
        base = max(income - ded, 0)
        calc = progressive(base, R)
        # 근로소득세액공제
        ec = calc * .55 if calc <= 1_300_000 else 715_000 + (calc - 1_300_000) * .30
        if pay <= 33_000_000:
            cap = 740_000
        elif pay <= 70_000_000:
            cap = max(740_000 - (pay - 33_000_000) * .008, 660_000)
        elif pay <= 120_000_000:
            cap = max(660_000 - (pay - 70_000_000) / 2, 500_000)
        else:
            cap = max(500_000 - (pay - 120_000_000) / 2, 200_000)
        credits = {"근로소득세액공제": min(ec, cap)}
        n = int(g(d, "자녀세액공제대상"))
        c1, c2, c3 = R["자녀세액공제"]
        credits["자녀세액공제"] = 0 if n == 0 else c1 if n == 1 else c2 + (n - 2) * c3
        b1, b2, b3 = R["출산입양"]
        credits["출산입양"] = sum(b1 if x == 1 else b2 if x == 2 else b3 for x in map(int, d.get("출산입양순번", [])))
        ps = min(g(d, "연금저축"), R["연금_저축한도"])
        pens = min(ps + g(d, "IRP"), R["연금_합산한도"])
        credits["연금계좌"] = pens * (R["연금_율"][0] if pay <= R["연금_기준급여"] else R["연금_율"][1])
        # 소액 기부(정치자금·고향사랑)는 표준세액공제와 함께 받을 수 있다
        small = 0.0
        for k in ("기부금_정치", "기부금_고향사랑"):
            amt = g(d, k)
            small += min(amt, R["기부_소액한도"]) * R["기부_소액율"] + max(amt - R["기부_소액한도"], 0) * R["기부_1천이하율"]
        credits["정치·고향사랑기부"] = small
        if itemized:
            credits["보험료"] = min(g(d, "보장성보험"), R["보험_한도"]) * R["보험_율"] + min(g(d, "장애인전용보험"), R["보험_한도"]) * R["장애인보험_율"]
            # 의료비: 문턱(총급여 3%)을 일반 → 본인등 → 미숙아 → 난임 순으로 차감
            floor = pay * R["의료비_문턱"]
            med = [("의료비_일반", R["의료비_율"], R["의료비_일반한도"]), ("의료비_본인등", R["의료비_율"], None),
                   ("의료비_미숙아", R["미숙아_율"], None), ("의료비_난임", R["난임_율"], None)]
            mc = 0.0
            for k, rate, cap_ in med:
                amt = g(d, k)
                take = min(amt, floor)
                floor -= take
                left = amt - take
                if cap_ is not None:
                    left = min(left, cap_)
                mc += left * rate
            credits["의료비"] = mc
            edu = g(d, "교육비_본인") + sum(min(x, R["교육비_유초중고한도"]) for x in d.get("교육비_유초중고", [])) \
                + sum(min(x, R["교육비_대학한도"]) for x in d.get("교육비_대학", []))
            credits["교육비"] = edu * R["교육비_율"]
            don = g(d, "기부금_특례") + g(d, "기부금_일반") + g(d, "기부금_종교")
            credits["기부금"] = min(don, 10_000_000) * R["기부_1천이하율"] + max(don - 10_000_000, 0) * R["기부_1천초과율"]
            rent = 0.0
            if pay <= R["월세_급여상한"]:
                rent = min(g(d, "월세"), R["월세_한도"]) * (R["월세_율"][0] if pay <= R["월세_고율기준"] else R["월세_율"][1])
            credits["월세"] = rent
        else:
            credits["표준세액공제"] = R["표준세액공제"]
        if d.get("혼인세액공제"):
            credits["혼인세액공제"] = R["혼인세액공제"]
        total_credit = sum(credits.values())
        final = max(calc - total_credit, 0)
        return {"소득공제합계": ded, "과세표준": base, "산출세액": calc, "세액공제": credits,
                "세액공제합계": total_credit, "결정세액": final, "공제못받은세액공제": max(total_credit - calc, 0)}

    a, b = tax_for(True), tax_for(False)
    best = a if a["결정세액"] <= b["결정세액"] else b
    chosen = "항목별 공제" if best is a else "표준세액공제(13만원)"
    s("인적공제", -personal, f"기본공제 {people}명")
    s("연금보험료공제", -pension_ins)
    if best is a:
        s("건강·고용보험료", -social)
        if house:
            s("주택자금·청약", -house)
    s("신용카드 등", -card, cinfo.get("메모", ""))
    s("과세표준", best["과세표준"])
    s("산출세액", best["산출세액"])
    for k, v in best["세액공제"].items():
        if v:
            s(k, -v)
    s("결정세액(소득세)", best["결정세액"])
    local = best["결정세액"] * R["지방소득세율"]
    s("지방소득세", local)
    paid = g(d, "기납부소득세")
    refund = paid * (1 + R["지방소득세율"]) - best["결정세액"] - local
    return {"steps": steps, "best": best, "chosen": chosen, "card": cinfo, "local": local, "paid": paid,
            "refund": refund, "pay": pay, "alt": b if best is a else a}


def apply_whatif(d, spec):
    d = copy.deepcopy(d)
    k, v = spec.split("=", 1)
    k = k.strip()
    if k in MULTI:
        d.setdefault(k, []).append(money(v))
    elif v.strip().startswith(("+", "-")):
        d[k] = g(d, k) + money(v)
    else:
        d[k] = money(v)
    return d


def auto_tips(d, res):
    """남은 기간에 할 만한 행동을 자동으로 계산해 효과가 큰 순으로."""
    tips, pay = [], res["pay"]
    base = res["refund"]
    pens_room = RULES["연금_합산한도"] - min(min(g(d, "연금저축"), RULES["연금_저축한도"]) + g(d, "IRP"), RULES["연금_합산한도"])
    if pens_room > 0:
        rate = RULES["연금_율"][0] if pay <= RULES["연금_기준급여"] else RULES["연금_율"][1]
        useful = min(pens_room, -(-res["best"]["결정세액"] // rate))  # 결정세액을 0으로 만드는 데 필요한 만큼만 효과
        if useful > 0:
            gain = compute(apply_whatif(d, f"IRP=+{useful:.0f}"))["refund"] - base
            more = "" if useful >= pens_room else f" 그보다 더 넣으면 결정세액이 0이라 올해 세금 효과는 없음."
            tips.append((gain, f"연금저축·IRP를 {useful:,.0f}원 더 넣으면 환급 {gain:+,.0f}원(공제율 {rate * 110:.1f}%, 지방세 포함).{more} 55세 전 인출 시 불이익이 있으니 여윳돈만"))
    c = res["card"]
    if c["사용액합계"] <= c["최저사용금액"]:
        tips.append((0, f"카드 사용액이 총급여 25% 문턱까지 {c['최저사용금액'] - c['사용액합계']:,.0f}원 남음. 문턱까지는 어떤 수단이든 공제 0원이므로 혜택 많은 신용카드를 써도 됨"))
    elif c.get("한도까지남은공제", 0) > 0:
        g1 = compute(apply_whatif(d, "체크카드현금영수증=+100만"))["refund"] - base
        g2 = compute(apply_whatif(d, "신용카드=+100만"))["refund"] - base
        tips.append((g1, f"문턱을 넘었음. 남은 기간 100만원을 쓴다면 체크카드·현금영수증 {g1:+,.0f}원, 신용카드 {g2:+,.0f}원"
                         + (" (문턱이 신용카드부터 차감되므로 지금은 신용카드 사용도 체크카드와 같은 효과)" if abs(g1 - g2) < 1 else "")))
    if pay <= RULES["월세_급여상한"] and g(d, "월세") == 0:
        tips.append((0, "무주택 세대주로 월세를 내고 있다면 월세 세액공제(15~17%)를 놓치지 말 것. 임대차계약서 주소로 전입신고 필요"))
    if res["best"]["공제못받은세액공제"] > 0:
        tips.append((0, f"세액공제가 산출세액보다 {res['best']['공제못받은세액공제']:,.0f}원 많아 일부를 못 받음. 맞벌이라면 의료비·기부금·보험료를 배우자 쪽으로 돌릴 수 있는지 확인"))
    return sorted(tips, key=lambda t: -t[0])


def won(x):
    return f"{x:,.0f}원"


def report(d, res, unknown, whatifs):
    b = res["best"]
    out = []
    verdict = "환급 예상" if res["refund"] >= 0 else "추가 납부 예상"
    out.append(f"# 연말정산 미리보기 (2026년 귀속)\n\n**{verdict}: {won(abs(res['refund']))}** (지방소득세 포함)\n")
    out.append(f"- 결정세액 {won(b['결정세액'])} + 지방소득세 {won(res['local'])} = {won(b['결정세액'] + res['local'])}")
    out.append(f"- 이미 낸 세금 {won(res['paid'] * 1.1)} (소득세 {won(res['paid'])} + 지방소득세 10% 가정)")
    out.append(f"- 실효세율(결정세액÷총급여) {b['결정세액'] / res['pay'] * 100 if res['pay'] else 0:.2f}%")
    out.append(f"- 적용 방식: {res['chosen']} (다른 방식이면 결정세액 {won(res['alt']['결정세액'])})\n")
    out.append("## 계산 단계\n\n| 단계 | 금액 | 메모 |\n|---|---:|---|")
    for k, v, note in res["steps"]:
        out.append(f"| {k} | {v:,} | {note} |")
    c = res["card"]
    if c["사용액합계"]:
        out.append(f"\n## 신용카드 등\n\n사용액 {won(c['사용액합계'])} · 문턱(총급여 25%) {won(c['최저사용금액'])} · 공제 {won(c['공제'])}"
                   + (f" · 기본한도 {won(c['기본한도'])}, 한도까지 {won(c['한도까지남은공제'])} 남음" if "기본한도" in c else ""))
    tips = auto_tips(d, res)
    if tips:
        out.append("\n## 남은 기간에 할 수 있는 것\n")
        out += [f"- {t}" for _, t in tips]
    if whatifs:
        out.append("\n## 직접 넣은 가정\n\n| 가정 | 환급(추가납부) | 차이 |\n|---|---:|---:|")
        for w in whatifs:
            r2 = compute(apply_whatif(d, w))
            out.append(f"| {w} | {r2['refund']:,.0f} | {r2['refund'] - res['refund']:+,.0f} |")
    if unknown:
        out.append(f"\n※ 알 수 없는 항목이라 뺀 줄: {', '.join(unknown)}")
    out.append("\n※ 미리보기 계산입니다. 기부금 한도(소득금액 대비), 주택자금 세부 요건, 중소기업 취업자 감면, 자녀 나이 요건, "
               "부양가족 소득 요건은 반영하지 않았거나 입력값을 그대로 믿었습니다. 실제 금액은 회사 정산·홈택스 간소화 자료로 확인하세요.")
    return "\n".join(out)


def save_xlsx(path, res, report_text):
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = "계산 단계"
    ws.append(["단계", "금액", "메모"])
    for r in res["steps"]:
        ws.append(list(r))
    ws.append([])
    ws.append(["환급(+)/추가납부(-)", round(res["refund"]), "지방소득세 포함"])
    for c in ws[1]:
        c.font = Font(bold=True)
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width, ws.column_dimensions["C"].width = 22, 16, 60
    for row in ws.iter_rows(min_row=2, min_col=2, max_col=2):
        row[0].number_format = "#,##0"
    ws2 = wb.create_sheet("보고서")
    for line in report_text.splitlines():
        ws2.append([line])
    ws2.column_dimensions["A"].width = 120
    wb.save(path)


def main():
    ap = argparse.ArgumentParser(description="연말정산 미리보기 (2026년 귀속)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("template", help="빈 입력표 만들기")
    t.add_argument("out")
    c = sub.add_parser("calc", help="계산")
    c.add_argument("file")
    c.add_argument("--what-if", action="append", default=[], help="'IRP=+300만', '월세=600만' 처럼. 여러 번 가능")
    c.add_argument("--out", help="결과 xlsx")
    a = ap.parse_args()

    if a.cmd == "template":
        with open(a.out, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.writer(f)
            w.writerow(["항목", "값", "설명"])
            for k, note in FIELDS:
                w.writerow([k, "", note])
        print(f"입력표를 만들었습니다: {a.out}  (값 칸만 채우세요. 모르는 칸은 비워 둡니다)")
        return
    d, unknown = read_input(a.file)
    if not g(d, "총급여"):
        sys.exit("오류: '총급여' 값이 필요합니다.")
    res = compute(d)
    text = report(d, res, unknown, a.what_if)
    print(text)
    if a.out:
        save_xlsx(a.out, res, text)
        print(f"\n파일: {a.out}")


if __name__ == "__main__":
    main()
