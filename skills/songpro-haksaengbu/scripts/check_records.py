#!/usr/bin/env python3
"""학생부 문장 일괄 점검기: NEIS 바이트, 기재 주의 표현, 학생 간 중복 문장, 종결어미, 이름 노출, 표기 오류.

사용 예:
  python check_records.py 세특.xlsx --limit 1500
  python check_records.py 행발.csv --limits "세특:1500,행발:1500,자율:1500,동아리:1500,진로:2100"
  python check_records.py 문장.txt --limit 1500           # 한 줄 = 한 학생
  python check_records.py 세특.xlsx --words 추가금지어.txt --similar 0.75 --out 점검.xlsx

입력 표: 번호(·이름)·영역(선택)·문장 열. 문장 열은 '문장/내용/특기사항/세특/행발/기록' 중 하나이거나 가장 긴 글 열.
바이트 기준(일반적으로 알려진 NEIS 기준): 한글 3, ASCII 1, 줄바꿈 2. 학교 안내가 다르면 상수를 고친다.
주의: 아래 금지·주의 표현은 점검 보조용 목록이다. 해당 연도 학교생활기록부 기재요령이 최종 기준이다.
"""
import argparse, csv, difflib, io, math, re, sys
from pathlib import Path

ASCII_BYTES, NEWLINE_BYTES, OTHER_BYTES = 1, 2, 3

# (정규식, 분류, 설명) — 기재요령 해석이 필요한 것은 '주의'로 둔다
RULES = [
    (r"(대회|경시|올림피아드).{0,8}(수상|입상|금상|은상|동상|대상|최우수|우수상|장려상)", "금지 의심", "교외 대회 수상은 기재 불가(교내 수상은 수상경력 영역에만)"),
    (r"TOEIC|TOEFL|TEPS|토익|토플|텝스|HSK|JLPT|IELTS|DELE|DELF", "금지", "공인어학시험 점수·응시 기재 불가"),
    (r"(자격증|급 취득|급을 취득|인증시험|한국사능력검정|컴퓨터활용능력)", "금지 의심", "자격증·인증 취득 사항은 기재 제한"),
    (r"(아버지|어머니|부모님|부친|모친|삼촌|이모|고모|할아버지|할머니).{0,15}(의사|변호사|교수|판사|검사|사장|대표|CEO|회장|공무원|국회의원|직업|회사)", "금지", "부모·친인척의 사회경제적 지위 암시"),
    (r"[가-힣]{2,}대학교|서울대|연세대|고려대|카이스트|KAIST|포스텍|POSTECH|MIT|하버드|스탠퍼드", "금지 의심", "특정 대학명 기재 제한"),
    (r"(학원|과외|인강|인터넷 강의|사교육|선행학습)", "금지", "사교육 유발 요인 기재 불가"),
    (r"(논문|소논문|학회|등재|특허|출원|출간|출판|저서)", "금지 의심", "논문·도서 출간·특허 등 기재 제한"),
    (r"(해외|어학연수|교환학생|봉사.{0,4}(해외|국외))", "주의", "해외 활동 기재 제한 여부 확인"),
    (r"(장학금|장학생)", "주의", "장학생 선정 여부 기재 제한 확인"),
    (r"(탁월|천재|최고의|완벽|매우 뛰어|아주 뛰어|독보적|압도적)", "주의", "근거 없는 최상급 표현"),
    (r"(적극적으로 참여|열심히|성실하게 참여|최선을 다)", "약한 표현", "관찰 근거가 없는 상투 표현. 구체 행동으로 바꾸기"),
    (r"[!?~♡★☆♥]|ㅋㅋ|ㅎㅎ|\^\^", "표기", "학생부에 맞지 않는 기호"),
    (r"\s{2,}", "표기", "공백 두 칸 이상"),
    (r"[‘’“”]", "표기", "둥근 따옴표: NEIS 입력 시 깨지거나 바이트가 달라질 수 있음"),
]


def nominal_end(sentence):
    """마지막 한글 음절의 받침이 ㅁ이면 명사형 종결(~함, ~임, ~음, ~됨, ~보임)로 본다."""
    tail = sentence.rstrip(" .)\"'")
    for ch in reversed(tail):
        if "가" <= ch <= "힣":
            return (ord(ch) - 0xAC00) % 28 == 16
        if ch.isalnum():
            return False
    return False


def neis_bytes(text):
    text = text.replace("\r\n", "\n")
    return sum(NEWLINE_BYTES if c == "\n" else ASCII_BYTES if ord(c) < 128 else OTHER_BYTES for c in text)


def read_table(path, sheet=None):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit("오류: .xls(구버전 엑셀)은 읽을 수 없습니다. .xlsx 또는 CSV UTF-8로 다시 저장해 주세요.")
    if ext == ".txt":
        lines = [l.strip() for l in decode(p.read_bytes()).splitlines() if l.strip()]
        return ["번호", "문장"], [{"번호": str(i), "문장": l} for i, l in enumerate(lines, 1)]
    if ext in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    if not rows:
        sys.exit("오류: 표가 비어 있습니다.")
    width = max(len(r) for r in rows)
    need = max(2, math.ceil(width / 2))
    hi = next((i for i, r in enumerate(rows) if sum(1 for c in r if c) >= need), 0)
    header = [h or f"열{j + 1}" for j, h in enumerate(rows[hi] + [""] * (width - len(rows[hi])))]
    return header, [dict(zip(header, r + [""] * (width - len(r)))) for r in rows[hi + 1:]]


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 파일 인코딩을 알 수 없습니다. UTF-8로 저장해 주세요.")


def pick(header, names):
    return next((h for h in header if h.strip() in names), None)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.。])\s+|\n+", text) if len(s.strip()) >= 8]


def mask(name):
    return name if len(name) < 2 else name[0] + "○" * (len(name) - 1)


def main():
    ap = argparse.ArgumentParser(description="학생부 문장 일괄 점검")
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--text-col", help="문장 열 이름")
    ap.add_argument("--limit", type=int, help="모든 문장에 같은 바이트 한도")
    ap.add_argument("--limits", help="영역별 바이트 한도 '세특:1500,행발:1500'")
    ap.add_argument("--words", help="추가 금지어 파일(한 줄에 하나)")
    ap.add_argument("--similar", type=float, default=0.8, help="학생 간 문장 유사도 경고 기준(0~1)")
    ap.add_argument("--show-names", action="store_true")
    ap.add_argument("--out", help="결과 저장(.xlsx 또는 .csv)")
    a = ap.parse_args()

    header, rows = read_table(a.file, a.sheet)
    id_col = pick(header, ("번호", "출석번호", "학번"))
    name_col = pick(header, ("이름", "성명", "학생명"))
    area_col = pick(header, ("영역", "항목", "구분", "과목"))
    text_col = a.text_col or pick(header, ("문장", "내용", "특기사항", "세특", "행발", "기록", "종합의견", "세부능력및특기사항"))
    if not text_col:
        lens = {h: sum(len(r[h]) for r in rows) for h in header if h not in (id_col, name_col, area_col)}
        text_col = max(lens, key=lens.get)
    limits = {}
    if a.limits:
        for part in a.limits.split(","):
            k, v = part.split(":")
            limits[k.strip()] = int(v)
    rules = [(re.compile(p), c, d) for p, c, d in RULES]
    if a.words:
        for w in decode(Path(a.words).read_bytes()).splitlines():
            if w.strip():
                rules.append((re.compile(re.escape(w.strip())), "금지(사용자)", "사용자 지정 금지어"))
    names = [r[name_col] for r in rows if name_col and r[name_col]]

    results = []
    for i, r in enumerate(rows, 1):
        text = r[text_col].strip()
        if not text:
            continue
        sid = r[id_col] if id_col else str(i)
        area = r[area_col] if area_col else ""
        b = neis_bytes(text)
        lim = limits.get(area, a.limit)
        issues = []
        if lim and b > lim:
            issues.append(("분량", f"{b - lim}바이트 초과(한도 {lim})"))
        for rx, cat, desc in rules:
            for m in rx.finditer(text):
                issues.append((cat, f"'{m.group().strip() or '공백'}' — {desc}"))
        for nm in names:
            if len(nm) >= 2 and nm in text:
                issues.append(("금지", f"학생 이름 노출 '{nm if a.show_names else mask(nm)}' — 주어(이름)는 쓰지 않음"))
        for s in sentences(text):
            if not nominal_end(s):
                issues.append(("표기", f"명사형 종결 아님: '…{s[-12:]}'"))
        if not text.rstrip().endswith("."):
            issues.append(("표기", "마지막 문장에 마침표 없음"))
        results.append({"번호": sid, "이름": (r[name_col] if a.show_names else mask(r[name_col])) if name_col else "",
                        "영역": area, "글자": len(text), "바이트": b, "한도": lim, "문장": text, "이슈": issues})

    # 학생 간 유사 문장
    sent_index = [(res["번호"], s) for res in results for s in sentences(res["문장"])]
    dup_pairs = []
    for x in range(len(sent_index)):
        for y in range(x + 1, len(sent_index)):
            (ia, sa), (ib, sb) = sent_index[x], sent_index[y]
            if ia == ib:
                continue
            q = difflib.SequenceMatcher(None, sa, sb)
            if q.real_quick_ratio() < a.similar or q.quick_ratio() < a.similar:
                continue
            ratio = q.ratio()
            if ratio >= a.similar:
                dup_pairs.append((ia, ib, ratio, sa, sb))
    for ia, ib, ratio, sa, sb in dup_pairs:
        for res in results:
            if res["번호"] == ia:
                res["이슈"].append(("중복", f"{ib}번과 {ratio:.0%} 유사: '{sa[:30]}…'"))
            elif res["번호"] == ib:
                res["이슈"].append(("중복", f"{ia}번과 {ratio:.0%} 유사: '{sb[:30]}…'"))

    # 문장 시작 어구 쏠림
    starts = {}
    for res in results:
        k = res["문장"][:6]
        starts.setdefault(k, []).append(res["번호"])
    heavy_starts = {k: v for k, v in starts.items() if len(v) >= max(3, len(results) // 5)}

    order = ["금지", "금지(사용자)", "금지 의심", "분량", "중복", "주의", "약한 표현", "표기"]
    cnt = {c: 0 for c in order}
    for res in results:
        for c, _ in res["이슈"]:
            cnt[c] = cnt.get(c, 0) + 1
    clean = sum(1 for r in results if not r["이슈"])
    print(f"# 학생부 문장 점검 결과\n\n- 점검 {len(results)}건 · 문제없음 {clean}건 · 문장 열: '{text_col}'")
    print("- 이슈 수: " + " · ".join(f"{c} {n}" for c, n in cnt.items() if n))
    print("- 금지·주의 목록은 점검 보조용입니다. 해당 연도 학교생활기록부 기재요령으로 최종 확인하세요.\n")
    if heavy_starts:
        print("## 시작 어구가 겹치는 문장\n")
        for k, v in heavy_starts.items():
            print(f"- '{k}…' 로 시작: {', '.join(v)}번")
        print()
    print("## 학생별 이슈 (심각한 순)\n\n| 번호 | 영역 | 글자 | 바이트 | 이슈 |\n|---|---|---|---|---|")
    rank = {c: i for i, c in enumerate(order)}
    for res in sorted(results, key=lambda r: min([rank.get(c, 9) for c, _ in r["이슈"]] or [99])):
        if not res["이슈"]:
            continue
        iss = "<br>".join(f"[{c}] {d}" for c, d in sorted(res["이슈"], key=lambda x: rank.get(x[0], 9)))
        print(f"| {res['번호']} | {res['영역']} | {res['글자']} | {res['바이트']}{'/' + str(res['한도']) if res['한도'] else ''} | {iss} |")
    if clean:
        print(f"\n문제없음: " + ", ".join(r["번호"] for r in results if not r["이슈"]) + "번")

    if a.out:
        rows_out = [["번호", "이름", "영역", "글자", "바이트", "한도", "이슈 수", "이슈", "문장"]]
        for res in results:
            rows_out.append([res["번호"], res["이름"], res["영역"], res["글자"], res["바이트"], res["한도"], len(res["이슈"]),
                             "\n".join(f"[{c}] {d}" for c, d in res["이슈"]), res["문장"]])
        p = Path(a.out)
        if p.suffix.lower() == ".xlsx":
            from openpyxl import Workbook
            from openpyxl.styles import Alignment, Font
            wb = Workbook()
            ws = wb.active
            ws.title = "점검"
            for r in rows_out:
                ws.append(r)
            for c in ws[1]:
                c.font = Font(bold=True)
            for col, w in zip("ABCDEFGHI", (6, 8, 8, 6, 8, 6, 6, 50, 80)):
                ws.column_dimensions[col].width = w
            for row in ws.iter_rows(min_row=2):
                for c in row:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.freeze_panes = "A2"
            wb.save(p)
        else:
            with open(p, "w", newline="", encoding="utf-8-sig") as f:
                csv.writer(f).writerows(rows_out)
        print(f"\n저장: {a.out}")


if __name__ == "__main__":
    main()
