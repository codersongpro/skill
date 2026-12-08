<!-- 스킬 번들: new-hwpx-master | 원본: https://github.com/codersongpro/skill/tree/main/skills/new-hwpx-master -->
---
name: new-hwpx-master
description: "사용자가 첨부한 한글(HWPX) 공문·기안문·계획서·안내문 양식에 주제에 맞는 내용을 채워 서식이 유지된 .hwpx 파일로 돌려준다. 'hwpx 양식 채워줘', '이 한글 파일에 공문 써줘', '기안문 작성해서 한글 파일로', '양식 그대로 내용만 바꿔줘'처럼 .hwpx 파일이 첨부되었거나 한글 문서 결과물을 요구하면 반드시 이 스킬을 쓴다. .hwp(구버전 바이너리)는 직접 수정할 수 없으므로 한글에서 HWPX로 다시 저장해 달라고 안내한다."
---

# HWPX 공문/기안문 자동 채우기 스킬

## 전체 흐름
`파일 확인 → 문단 목록 추출 → 필드 매핑 → 내용 작성 → edits.json → 채우기·재패키징 → 텍스트 검증 → 전달`

## 0단계: 파일 확인
- `/mnt/user-data/uploads`에서 `.hwpx`를 찾는다. 없으면 첨부를 요청한다.
- `.hwp`만 있으면: 한글에서 `다른 이름으로 저장 → 파일 형식 HWPX`로 저장해 다시 올려 달라고 안내한다.
- 원본은 읽기 전용이므로 작업 폴더로 복사한다.

## 1단계: 문단 목록 추출
```bash
cp /mnt/user-data/uploads/양식.hwpx /home/claude/양식.hwpx
python /mnt/skills/user/new-hwpx-master/scripts/hwpx_tool.py dump /home/claude/양식.hwpx
```
출력: `문단id  표시  텍스트`. `[표]`는 표 셀 안 문단, `[개체포함]`은 표·그림을 품은 문단이다.
(스킬 경로가 다르면 `find /mnt/skills -name hwpx_tool.py`로 찾는다.)

## 2단계: 필드 매핑
dump 결과에서 채울 문단을 찾아 표로 정리한다.
| 필드 | 문단 id | 현재 텍스트 | 채울 내용 |
|---|---|---|---|
| 제목 | s0:5 | OOO 안내 | … |
- 공문 양식은 수신·(경유)·제목·본문·붙임·발신 명의가 표 셀에 나뉘어 있는 경우가 많다.
- 발신 명의, 결재란, 기안자·검토자, 시행 번호, 로고 등 **학교 고유 정보는 바꾸지 않는다.** 사용자가 알려 준 경우만 채운다.
- 모르는 값(날짜·장소·공문 번호)은 지어내지 않고 `○○` 또는 `2026. ○. ○.`로 둔다.

## 3단계: 내용 작성 원칙 (공문)
- 본문은 `합니다`체, 두괄식. 순서: 관련 근거 → 목적·요지 → 세부 내용 → 요청·협조 사항 → 붙임.
- 항목 기호 순서: `1.` → `가.` → `1)` → `가)` → `(1)` → `(가)` → `①` → `㉮`
- 첫 항목이 관련 근거면 `1. 관련: 충청북도교육청 ○○과-○○○○(2026. ○. ○.)` 형태.
- 날짜 `2026. 9. 15.(화)`, 시간 `14:00~16:00`.
- 본문이 끝나면 `끝.`을 붙인다. 붙임이 있으면 붙임 마지막 줄 뒤에 `끝.`
  - 예: `붙임  1. 연수 운영 계획 1부.  끝.`
- 세부 형식(띄어쓰기 칸 수 등)은 기관 양식이 우선이다. 양식 원문의 표기를 따라 한다.

## 4단계: edits.json 작성 → 채우기
```json
{
  "s0:5": "2026 AI 활용 수업 설계 연수 운영 안내",
  "s0:9": ["1. 관련: 충청북도교육청 ○○과-○○○○(2026. ○. ○.)", "2. 위 호와 관련하여 아래와 같이 연수를 운영하고자 합니다."]
}
```
- 값이 문자열이면 해당 문단 텍스트를 교체, **리스트면 문단을 복제해 여러 문단으로** 나눈다. (hp:t 안의 `\n`은 한글에서 줄바꿈으로 보이지 않으므로 줄마다 문단을 나눠야 한다)
- 표·개체를 품은 문단(`[개체포함]`)은 리스트로 나눌 수 없다. 그 안의 셀 문단 id를 쓴다.
```bash
python .../hwpx_tool.py fill /home/claude/양식.hwpx /home/claude/edits.json /mnt/user-data/outputs/결과.hwpx
python .../hwpx_tool.py text /mnt/user-data/outputs/결과.hwpx
```

## 스크립트가 지키는 기술 규칙 (직접 수정할 때도 동일)
- **수정한 모든 `<hp:p>`에서 `<hp:linesegarray>`를 삭제한다.** 줄 배치 캐시가 남으면 한글에서 글자가 겹쳐 보인다. 삭제하면 한글이 열 때 다시 계산한다.
- 한 문단에 run이 여러 개면 첫 `hp:t`에 새 텍스트를 넣고 **나머지 `hp:t`는 비운다.** (기존 텍스트가 뒤에 남는 문제 방지)
- `hp:t` 안의 `hp:tab` 같은 하위 요소는 교체 시 정리한다.
- `Contents/section*.xml` 전부를 대상으로 한다 (구역이 여러 개인 양식).
- 재패키징 시 `mimetype`을 **첫 항목·비압축**으로 넣는다.
- XML은 lxml로만 다룬다. 문자열 조합, `.replace()`, 정규식으로 XML을 고치지 않는다. section 파일을 새로 쓰지 않는다.
- `header.xml`, `BinData/`, `META-INF/`는 수정하지 않는다. `Preview/PrvText.txt`(미리보기 텍스트)는 옛 내용이 남아도 본문에는 영향이 없다.

## 5단계: 검증 후 전달
- `text` 출력에서 `OOO`, `○○`, 양식의 예시 문구가 의도치 않게 남았는지 확인한다.
- 날짜와 요일이 맞는지 직접 계산한다.
- `present_files`로 결과 파일을 전달하고, 채우지 못한 빈칸 목록을 짧게 적는다.
- 서버에서는 한글로 열어 볼 수 없으므로 "한글에서 열어 줄 간격·표 넘침을 확인해 달라"는 한 줄을 붙인다.

## 일괄 생성: 명단 행마다 파일 하나씩 (가정통신문·상담 안내·개별 통지서)
학생별·학급별로 이름·일시만 다른 문서를 여러 개 만들 때 쓴다.

**자리표시 방식(추천)** — 사용자가 한글에서 양식에 `{{이름}}`, `{{반}}`, `{{상담일}}`처럼 적어 저장하고, 같은 이름의 열이 있는 명단(CSV·XLSX)을 준다.
```bash
python .../hwpx_tool.py batch 양식.hwpx 명단.xlsx /mnt/user-data/outputs/상담안내 --name "{반}반_{번호}_{이름}_상담안내"
```
**edits.json 방식** — 자리표시가 없는 기존 양식이면 dump로 문단 id를 찾고, edits.json 문자열 안에 `{열이름}`을 쓴다.
```bash
python .../hwpx_tool.py batch 양식.hwpx 명단.csv 출력폴더 edits.json --name "{반}_{이름}"
```
- 양식의 자리표시가 명단 열에 없으면 실행 전에 멈추고 알려 준다. 빈 값이 있는 행은 결과 목록에 `(빈 값: 열)`로 표시되므로 사용자에게 전달한다.
- 자리표시가 든 문단은 첫 글자 모양으로 통일된다. 문단 안에서 일부만 굵게 하는 등의 서식이 필요하면 자리표시를 별도 문단이나 표 칸에 둔다.
- 결과가 많으면 폴더를 zip으로 묶어 전달한다. 명단의 학생 개인정보는 결과 파일 외에 따로 출력하지 않는다.

## 실행 환경
- 코드 실행이 되는 환경(Claude.ai 코드 실행, Claude Code)에서만 동작한다. 위 경로(`/mnt/user-data/...`)는 Claude.ai 기준이며, Claude Code·로컬에서는 사용자가 준 파일 경로를 그대로 쓴다.
- 코드를 실행할 수 없는 환경이면 파일을 만들 수 없다고 먼저 말하고, 양식에 붙여 넣을 본문 텍스트를 대신 준다.

## 참고 파일

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# HWPX 공문 채우기 참고 자료: 템플릿 · 점검표 · 예시

## 1. 필드 매핑표 템플릿

```text
| 필드 | 문단 id | 현재 텍스트 | 채울 내용 | 비고 |
|---|---|---|---|---|
| 수신 | s0:○ | ○○○ | 수신자 참조 | |
| 제목 | s0:○ | OOO 안내 | | |
| 본문 | s0:○ | (예시 문구) | 리스트로 여러 문단 | |
| 붙임 | s0:○ | | | 마지막 "끝." |
| 발신 명의 | — | — | 변경 안 함 | 학교 고유 정보 |
```

## 2. 공문 본문 뼈대 (edits.json 리스트 값으로 사용)

```json
[
  "1. 관련: ○○교육청 ○○과-○○○○(2026. ○. ○.)",
  "2. 위 호와 관련하여 ○○을 아래와 같이 운영하고자 합니다.",
  "  가. 일시: 2026. ○. ○.(○) 14:00~16:00",
  "  나. 장소: ○○",
  "  다. 대상: ○○",
  "  라. 내용: ○○",
  "3. 각급학교에서는 ○○하여 주시기 바랍니다.",
  "붙임  1. ○○ 운영 계획 1부.",
  "      2. 참가 신청서 1부.  끝."
]
```
들여쓰기·띄어쓰기 칸 수는 기관 양식 원문을 우선한다.

## 3. 항목 기호 순서

`1.` → `가.` → `1)` → `가)` → `(1)` → `(가)` → `①` → `㉮`

## 4. 날짜·시간 표기

| 구분 | 표기 |
|---|---|
| 날짜 | 2026. 9. 15.(화) |
| 기간 | 2026. 9. 15.(화) ~ 9. 18.(금) |
| 시간 | 14:00~16:00 |
| 금액 | 금500,000원(금오십만원) — 기관 양식에 따름 |

## 5. 전달 전 점검표

```text
- [ ] text 출력에 OOO·○○·양식 예시 문구가 의도치 않게 남지 않음
- [ ] 날짜와 요일 직접 계산
- [ ] 발신 명의·결재란·시행 번호·로고 변경 없음
- [ ] 모르는 값은 지어내지 않고 빈칸 표시
- [ ] 본문 끝 또는 붙임 끝에 "끝."
- [ ] 채우지 못한 빈칸 목록 전달
- [ ] "한글에서 열어 줄 간격·표 넘침 확인" 안내
```

## 6. 스크립트

`scripts/hwpx_tool.py` (dump / fill / text). 사용법은 파일 상단 설명 참고.
Claude 이외 환경(ChatGPT 코드 실행 등)에서도 Python 3 + lxml이 있으면 같은 명령으로 쓸 수 있다.


---

<!-- 참고 파일: scripts/hwpx_tool.py -->
## 📎 참고 파일: `scripts/hwpx_tool.py`

#!/usr/bin/env python3
"""HWPX 양식 채우기 도구 (dump / fill / text).

사용:
  python hwpx_tool.py dump 양식.hwpx                     # 문단 id 목록
  python hwpx_tool.py fill 양식.hwpx edits.json 결과.hwpx  # 문단 텍스트 교체
  python hwpx_tool.py text 결과.hwpx                     # 결과 본문 텍스트 확인
  python hwpx_tool.py batch 양식.hwpx 명단.csv 출력폴더 [edits.json] [--name "{반}반_{번호}_{이름}"]
                                                          # 행마다 파일 하나씩 일괄 생성

batch 방식 두 가지:
  1) 자리표시 방식(추천): 한글에서 양식에 {{이름}}, {{반}}, {{상담일}}처럼 적어 두면 명단의 같은 이름 열 값으로 바꾼다.
  2) edits.json 방식: edits.json 의 문자열 안에 {열이름}을 쓰면 행마다 값이 들어간다.
  명단은 CSV(UTF-8/CP949) 또는 XLSX, 첫 줄이 열 이름.

문단 id: "s<구역번호>:<문단번호>" — 구역(Contents/section*.xml) 안 모든 <hp:p>를 문서 순서대로 센 번호.
표시: [표] = 표 셀 안 문단, [개체포함] = 표·그림 등 개체를 품은 문단 (리스트로 나눌 수 없음).

edits.json: {"s0:5": "새 텍스트", "s0:9": ["첫 문단", "둘째 문단"]}
  - 문자열: 해당 문단 텍스트 교체
  - 리스트: 문단을 복제해 여러 문단으로 나눔

지키는 규칙: 수정 문단의 <hp:linesegarray> 삭제, 첫 hp:t만 채우고 나머지 hp:t 비우기,
mimetype 첫 항목·비압축, XML은 lxml로만 처리, header.xml·BinData·META-INF 미수정.
"""
import copy, json, re, sys, zipfile
from lxml import etree

HP = "http://www.hancom.co.kr/hwpml/2011/paragraph"
OBJECT_TAGS = {"tbl", "pic", "container", "ole", "equation", "rect", "ellipse", "arc",
               "polygon", "curve", "line", "connectLine", "textart", "video", "chart"}
SECTION_RE = re.compile(r"^Contents/section(\d+)\.xml$")


def local(el):
    return etree.QName(el).localname if isinstance(el.tag, str) else ""


def q(name):
    return f"{{{HP}}}{name}"


def own_runs(p):
    return [c for c in p if local(c) == "run"]


def own_ts(p):
    return [t for r in own_runs(p) for t in r if local(t) == "t"]


def has_object(p):
    return any(local(c) in OBJECT_TAGS for r in own_runs(p) for c in r)


def in_table(p):
    return any(local(a) == "tc" for a in p.iterancestors())


def p_text(p):
    return "".join("".join(t.itertext()) for t in own_ts(p))


def load_sections(path):
    """{구역번호: (zip 이름, lxml tree)}"""
    out = {}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            m = SECTION_RE.match(name)
            if m:
                out[int(m.group(1))] = (name, etree.fromstring(z.read(name)).getroottree())
    return dict(sorted(out.items()))


def paragraphs(tree):
    return [p for p in tree.iter(q("p"))]


def set_text(p, text):
    """첫 hp:t에 텍스트, 나머지 hp:t 비우기, linesegarray 삭제."""
    ts = own_ts(p)
    if not ts:
        runs = own_runs(p)
        run = runs[0] if runs else etree.SubElement(p, q("run"), charPrIDRef="0")
        t = etree.SubElement(run, q("t"))
        ts = [t]
    for i, t in enumerate(ts):
        for child in list(t):
            t.remove(child)          # hp:tab, hp:lineBreak 등 하위 요소 정리
        t.text = text if i == 0 else ""
    for lsa in [c for c in p if local(c) == "linesegarray"]:
        p.remove(lsa)


def strip_for_copy(p):
    """복제 문단에서 텍스트 외 요소(구역 설정·컨트롤 등) 제거."""
    for r in own_runs(p):
        for c in list(r):
            if local(c) != "t":
                r.remove(c)
    for k in ("pageBreak", "columnBreak"):
        if k in p.attrib:
            p.set(k, "0")


def cmd_dump(path):
    for si, (_, tree) in load_sections(path).items():
        for pi, p in enumerate(paragraphs(tree)):
            tags = ("[표]" if in_table(p) else "") + ("[개체포함]" if has_object(p) else "")
            print(f"s{si}:{pi}\t{tags}\t{p_text(p)}")


def cmd_text(path):
    for _, (_, tree) in load_sections(path).items():
        for p in paragraphs(tree):
            if not has_object(p):
                print(p_text(p))


def cmd_fill(src, edits_path, dst):
    edits = json.load(open(edits_path, encoding="utf-8"))
    n = fill(src, edits, dst)
    print(f"저장: {dst} (수정 {n}건)")


def fill(src, edits, dst, sections=None):
    sections = sections or load_sections(src)
    # 먼저 대상 문단을 모두 찾아 둔다 (리스트 복제로 번호가 밀리지 않게)
    targets = []
    for key, value in edits.items():
        m = re.fullmatch(r"s(\d+):(\d+)", key)
        if not m or int(m.group(1)) not in sections:
            sys.exit(f"오류: 잘못된 문단 id {key}")
        ps = paragraphs(sections[int(m.group(1))][1])
        if int(m.group(2)) >= len(ps):
            sys.exit(f"오류: 없는 문단 {key}")
        targets.append((key, ps[int(m.group(2))], value))

    for key, p, value in targets:
        if isinstance(value, str):
            set_text(p, value)
        elif isinstance(value, list) and value and all(isinstance(v, str) for v in value):
            if has_object(p):
                sys.exit(f"오류: {key}는 [개체포함] 문단이라 리스트로 나눌 수 없습니다. 셀 안 문단 id를 쓰세요.")
            template = copy.deepcopy(p)
            strip_for_copy(template)
            set_text(p, value[0])
            anchor = p
            for line in value[1:]:
                np = copy.deepcopy(template)
                set_text(np, line)
                anchor.addnext(np)
                anchor = np
        else:
            sys.exit(f"오류: {key} 값은 문자열 또는 문자열 리스트여야 합니다.")
    save(src, sections, dst)
    return len(targets)


def save(src, sections, dst):
    changed = {name: etree.tostring(tree, xml_declaration=True, encoding="UTF-8", standalone=True)
               for name, tree in sections.values()}
    with zipfile.ZipFile(src) as zin, zipfile.ZipFile(dst, "w") as zout:
        infos = zin.infolist()
        infos.sort(key=lambda i: i.filename != "mimetype")       # mimetype 첫 항목
        for info in infos:
            data = changed.get(info.filename, zin.read(info.filename))
            ctype = zipfile.ZIP_STORED if info.filename == "mimetype" else info.compress_type
            zout.writestr(info.filename, data, compress_type=ctype)


# ---------- batch: 명단 행마다 파일 생성 ----------
MARK_RE = re.compile(r"\{\{\s*([^{}]+?)\s*\}\}")


def read_rows(path):
    import csv, io
    from pathlib import Path
    p = Path(path)
    if p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽을 수 없습니다. .xlsx 또는 CSV로 저장해 주세요.")
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        raw = p.read_bytes()
        text = next((raw.decode(e) for e in ("utf-8-sig", "cp949") if _ok(raw, e)), None)
        if text is None:
            sys.exit("오류: 명단 파일 인코딩을 알 수 없습니다.")
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(text))]
    rows = [r for r in rows if any(c for c in r)]
    header = rows[0]
    return header, [dict(zip(header, r + [""] * (len(header) - len(r)))) for r in rows[1:]]


def _ok(raw, enc):
    try:
        raw.decode(enc)
        return True
    except UnicodeDecodeError:
        return False


def safe_name(s):
    return re.sub(r'[\\/:*?"<>|\s]+', "_", s).strip("_") or "문서"


def cmd_batch(src, data, outdir, edits_path=None, name_pat=None):
    import os
    header, rows = read_rows(data)
    if not rows:
        sys.exit("오류: 명단에 데이터 행이 없습니다.")
    os.makedirs(outdir, exist_ok=True)
    edits_tpl = json.load(open(edits_path, encoding="utf-8")) if edits_path else None

    # 자리표시 방식이면 양식에 있는 {{열}}을 먼저 모두 찾아 명단 열과 대조
    if not edits_tpl:
        marks = set()
        for _, (_, tree) in load_sections(src).items():
            for p in paragraphs(tree):
                marks |= set(MARK_RE.findall(p_text(p)))
        if not marks:
            sys.exit("오류: 양식에 {{열이름}} 자리표시가 없습니다. 한글에서 {{이름}}처럼 넣거나 edits.json 을 주세요.")
        missing = sorted(m for m in marks if m not in header)
        if missing:
            sys.exit(f"오류: 명단에 없는 자리표시 {missing}. 명단 열: {header}")
        print(f"자리표시 {len(marks)}개: {', '.join(sorted(marks))}")

    name_pat = name_pat or "_".join("{%s}" % h for h in header[:3])
    made, used = [], set()
    for i, row in enumerate(rows, 1):
        try:
            fname = safe_name(name_pat.format(**row))
        except KeyError as e:
            sys.exit(f"오류: 파일 이름 패턴의 {e} 열이 명단에 없습니다.")
        base, k = fname, 2
        while fname in used:
            fname, k = f"{base}_{k}", k + 1
        used.add(fname)
        dst = os.path.join(outdir, fname + ".hwpx")
        if edits_tpl:
            def sub(v):
                try:
                    return v.format(**row)
                except KeyError as e:
                    sys.exit(f"오류: edits.json 의 {e} 열이 명단에 없습니다.")
            edits = {k2: (sub(v) if isinstance(v, str) else [sub(x) for x in v]) for k2, v in edits_tpl.items()}
            fill(src, edits, dst)
        else:
            sections = load_sections(src)
            for _, (_, tree) in sections.items():
                for p in paragraphs(tree):
                    t = p_text(p)
                    if MARK_RE.search(t) and not has_object(p):
                        set_text(p, MARK_RE.sub(lambda m: row.get(m.group(1).strip(), ""), t))
            save(src, sections, dst)
        empty = [h for h in header if not row.get(h)]
        made.append((dst, empty))
    print(f"생성 {len(made)}개 → {outdir}")
    for dst, empty in made:
        print(f"- {os.path.basename(dst)}" + (f"  (빈 값: {', '.join(empty)})" if empty else ""))


def main():
    a = sys.argv[1:]
    if len(a) == 2 and a[0] == "dump":
        cmd_dump(a[1])
    elif len(a) == 2 and a[0] == "text":
        cmd_text(a[1])
    elif len(a) == 4 and a[0] == "fill":
        cmd_fill(a[1], a[2], a[3])
    elif len(a) >= 4 and a[0] == "batch":
        name_pat = None
        if "--name" in a:
            i = a.index("--name")
            name_pat = a[i + 1]
            a = a[:i] + a[i + 2:]
        cmd_batch(a[1], a[2], a[3], a[4] if len(a) > 4 else None, name_pat)
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: new-hwpx-master

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
