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
