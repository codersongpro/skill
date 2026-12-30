#!/usr/bin/env python3
"""site/template.html + 스킬 카탈로그 → site/index.html (songproskill.vercel.app 용)

- 부르는 말·하는 일·분류는 skills/skill-catalog/SKILL.md 표에서 가져온다.
- 표에 없는 스킬은 EXTRA 에서 채운다. 그래도 빠지면 에러로 멈춘다.
- GUIDE.md·LICENSE.md·THIRD_PARTY_NOTICES.md → site/guide.html·license.html·notices.html (site/doc-template.html)
- build.py 가 마지막에 호출한다. 단독 실행도 된다: python3 scripts/build_site.py
"""
import html as H, json, re, shutil, sys
from pathlib import Path
from merge_map import MERGED

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "skills/skill-catalog/SKILL.md"
TEMPLATE = ROOT / "site/template.html"
OUT = ROOT / "site/index.html"

# 카탈로그 표에 없는 스킬: 이름 → (부르는 말, 하는 일, 분류)
EXTRA = {
    "humanize-korean": ("AI문체제거", "AI가 쓴 한글을 사람이 쓴 글처럼 윤문", "문서·발표·기획"),
    "skill-catalog": ("스킬", "내 스킬을 분류별 목록으로 보기", "문서·발표·기획"),
    "songpro-tuja": ("투자", "산업 구조·해자·현금흐름으로 종목 분석", "투자·재무"),
}


def parse_catalog():
    rows, group = [], None
    for line in CATALOG.read_text(encoding="utf-8").splitlines():
        if line.startswith("### "):
            group = line[4:].strip()
        elif group and line.startswith("| ") and not line.startswith("| 부르는 말"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) == 3 and re.fullmatch(r"[a-z0-9-]+", cells[2]):
                rows.append({"call": cells[0].strip('"'), "what": cells[1], "id": cells[2], "group": group})
        elif line.startswith("## ") and group:
            group = None
    return rows


# 참고 파일 표시 이름 (파일명 → 한국어 라벨). 없으면 파일명을 그대로 쓴다.
REF_LABELS = {
    "themes.md": "UI/UX 디자인 테마 24가지",
    "templates.md": "템플릿·점검표·예시",
    "examples.md": "사용 예시",
    "original-en.md": "영어 원문",
    "design-examples.md": "디자인 방향 예시",
    "frontend-design.md": "레이아웃·타이포 원칙",
    "humanize-korean.md": "AI 문체 걷어내기 규칙",
    "humanize-rules.md": "AI 문체 걷어내기 규칙",
    "security-check.md": "보안·개인정보 점검",
    "theme-factory.md": "색 조합 아이디어",
    "doc-types.md": "문서 종류별 문체",
    "count_neis_bytes.py": "NEIS 바이트 계산기",
    "hwpx_tool.py": "HWPX 양식 채우기 도구",
    "check_page.js": "랜딩페이지 자동 점검 도구",
    "theme-showcase.pdf": "색 테마 견본 PDF",
    "platforms.md": "Claude·Gemini·ChatGPT 설치·실행",
    "craft-floor-ko.md": "UI 품질 하한선·AI 슬롭 금지",
    "commands-ko.md": "23개 명령 실행·채점 가이드",
}
DIR_LABELS = {"themes": "색 테마"}


def refs(name):
    """스킬 폴더의 참고 파일 → [라벨, 경로, 폴더여부]. 메타데이터·라이선스는 뺀다."""
    d = ROOT / "skills" / name
    out, dirs = [], set()
    for f in sorted(d.rglob("*")):
        rel = f.relative_to(d).as_posix()
        if not f.is_file() or rel == "SKILL.md" or "agents" in f.parts or "__pycache__" in f.parts \
                or "/licenses/" in rel or f.name.startswith("LICENSE"):
            continue
        parts = rel.split("/")
        if len(parts) > 2 and parts[0] == "references" and MERGED.get(parts[1]) == name:
            if parts[2:] == ["guide.md"]:
                out.append([f"단계별 지침 · {parts[1]}", rel, 0])
            continue
        if len(parts) > 2:  # references/themes/*.md 처럼 하위 폴더는 폴더 하나로 묶는다
            folder = "/".join(parts[:-1])
            if folder not in dirs:
                dirs.add(folder)
                files = sorted(x.relative_to(d).as_posix() for x in (d / folder).glob("*") if x.is_file())
                out.append([f"{DIR_LABELS.get(parts[-2], parts[-2])} 폴더 ({len(files)}개)", folder, 1, files])
            continue
        out.append([REF_LABELS.get(f.name, f.stem), rel, 0])
    return out


# ── 문서 페이지: 외부 라이브러리 없이 쓰는 작은 마크다운 변환기 ──
DOCS = [  # (원본, 출력, 제목, 머리 꼬리표, 설명)
    ("GUIDE.md", "guide", "상황별 안내", "안내", "어떤 상황에 어떤 스킬을 부르면 되는지 한 장으로 정리했습니다."),
    ("LICENSE.md", "license", "저작권 및 이용 약관", "이용 약관", "제작자 스킬의 이용 조건과 공유할 때 필요한 표기를 안내합니다."),
    ("THIRD_PARTY_NOTICES.md", "notices", "외부 저작물 고지", "고지", "스킬에 포함된 외부 자료의 출처와 라이선스를 확인할 수 있습니다."),
]
GH = "https://github.com/codersongpro/skill/blob/main/"
PAGE_OF = {src: "/" + out for src, out, *_ in DOCS}


def slug(t):
    t = re.sub(r"<[^>]+>", "", t).strip().lower()
    t = re.sub(r"[^\w\s가-힣-]", "", t)
    return re.sub(r"\s", "-", t)


def href(u):
    if re.match(r"^(https?:|mailto:|#)", u):
        return u
    path, _, frag = u.partition("#")
    if path in PAGE_OF:
        return PAGE_OF[path] + ("#" + frag if frag else "")
    if path in ("SKILLS.md",):
        return "/#skills"
    return GH + u  # README.md, licenses/, docs/… 는 GitHub 원본으로


def inline(t):
    t = H.escape(t, quote=False)
    codes = []
    t = re.sub(r"`([^`]+)`", lambda m: codes.append(m.group(1)) or f"\0{len(codes) - 1}\0", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{H.escape(href(m.group(2)))}"'
               + (' target="_blank" rel="noopener"' if href(m.group(2)).startswith("http") else "") + f">{m.group(1)}</a>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\0(\d+)\0", lambda m: f"<code>{codes[int(m.group(1))]}</code>", t)


def md_to_html(md):
    out, toc, lines, i = [], [], md.splitlines(), 0
    cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    while i < len(lines):
        l = lines[i]
        if not l.strip():
            i += 1
        elif l.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            code = H.escape("\n".join(lines[i + 1:j]), quote=False)
            out.append(f'<div class="pre"><pre><code>{code}</code></pre><button class="copy" type="button">복사</button></div>')
            i = j + 1
        elif m := re.match(r"^(#{1,4})\s+(.*)", l):
            lv = max(len(m.group(1)), 2)  # 페이지 제목이 h1 이므로 문서의 # 도 h2 이하로
            text = inline(m.group(2))
            if len(m.group(1)) == 1:  # 문서 제목은 페이지 머리에 이미 있다
                i += 1
                continue
            sid = slug(text)
            if lv == 2:
                toc.append((sid, text))
            out.append(f'<h{lv} id="{sid}">{text}</h{lv}>')
            i += 1
        elif re.match(r"^-{3,}\s*$", l):
            out.append("<hr>")
            i += 1
        elif l.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1]):
            head = "".join(f"<th>{inline(c)}</th>" for c in cells(l))
            i += 2
            body = []
            while i < len(lines) and lines[i].startswith("|"):
                body.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells(lines[i])) + "</tr>")
                i += 1
            out.append(f'<div class="tbl"><table><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>')
        elif l.startswith(">"):
            q = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(f"<p>{inline(lines[i].lstrip('>').strip())}</p>")
                i += 1
            out.append("<blockquote>" + "".join(q) + "</blockquote>")
        elif re.match(r"^\s*([-*]|\d+\.)\s+", l):
            tag = "ol" if re.match(r"^\s*\d+\.", l) else "ul"
            items = []
            while i < len(lines):
                if m := re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)", lines[i]):
                    items.append(inline(m.group(1)))
                elif lines[i].startswith("  ") and lines[i].strip() and items:  # 들여 쓴 줄은 앞 항목에 이어 붙인다
                    items[-1] += "<br>" + inline(lines[i].strip())
                else:
                    break
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{x}</li>" for x in items) + f"</{tag}>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|```|\||>|\s*([-*]|\d+\.)\s|-{3,}\s*$)", lines[i]):
                para.append(inline(lines[i].strip()))
                i += 1
            out.append("<p>" + "<br>".join(para) + "</p>")
    return "\n".join(out), toc


def build_docs():
    tpl = (ROOT / "site/doc-template.html").read_text(encoding="utf-8")
    for src, name, title, eyebrow, desc in DOCS:
        body, toc = md_to_html((ROOT / src).read_text(encoding="utf-8"))
        toc_html = ""
        if len(toc) >= 3:
            toc_html = '<nav class="toc" aria-label="목차"><b>목차</b><ol>' + "".join(
                f'<li><a href="#{sid}">{re.sub(r"^\d+\.\s*", "", t)}</a></li>' for sid, t in toc) + "</ol></nav>"
        page = tpl
        for _, n, *_ in DOCS:
            page = page.replace(f"__CUR_{n}__", ' aria-current="page"' if n == name else "")
        page = (page.replace("__TITLE__", title).replace("__EYEBROW__", eyebrow).replace("__DESC__", desc)
                .replace("__ROUTE__", name).replace("__SRC__", src).replace("__TOC__", toc_html).replace("__BODY__", body))
        (ROOT / f"site/{name}.html").write_text(page, encoding="utf-8")
    print("문서 페이지: " + ", ".join(f"site/{n}.html" for _, n, *_ in DOCS))


def copy_packs():
    """묶음 zip·번들을 사이트에 같이 올린다 → 일반 사용자는 GitHub를 거치지 않고 버튼 한 번으로 받는다."""
    dl = ROOT / "site/dl"
    if dl.exists():
        shutil.rmtree(dl)
    dl.mkdir()
    for f in sorted((ROOT / "dist/packs").glob("*.zip")) + sorted((ROOT / "bundles/packs").glob("*.md")):
        shutil.copy2(f, dl / f.name)
    print(f"site/dl: 묶음 파일 {len(list(dl.iterdir()))}개")


def main():
    names = sorted(p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md"))
    rows = parse_catalog()
    seen = {r["id"] for r in rows}
    for n, (call, what, group) in EXTRA.items():
        if n not in seen and n in names:
            rows.append({"call": call, "what": what, "id": n, "group": group})
    missing = set(names) - {r["id"] for r in rows}
    if missing:
        sys.exit(f"사이트에 빠진 스킬: {sorted(missing)} → EXTRA 또는 skill-catalog 표에 추가하세요")
    rows = [r for r in rows if r["id"] in names]
    import build
    for r in rows:
        r["refs"] = refs(r["id"])
        source = ROOT / "skills" / r["id"] / "SKILL.md"
        meta = build.frontmatter(source.read_text(encoding="utf-8"), r["id"])
        r["aliases"] = build.aliases(meta)
        added = str((meta.get("metadata") or {}).get("added", ""))  # 새로 추가 표시 (YYYY-MM-DD)
        if added:
            r["added"] = added
        r.update(build.usage_details(source, names))
    groups = list(dict.fromkeys(r["group"] for r in rows))
    data = json.dumps({"groups": groups, "skills": rows, "legacy": MERGED}, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")  # <script> 안에 넣어도 안전하게
    html = TEMPLATE.read_text(encoding="utf-8")
    import build_packs  # 묶음별 스킬 수 (설치 섹션 버튼)
    for pack, _, pgroups, _ in build_packs.PACKS:
        html = html.replace(f"__N_{pack}__", str(len(build_packs.members(pgroups, build_packs.catalog()))))
    html = html.replace("/*__SKILLS__*/null", data).replace("__COUNT__", str(len(rows))).replace("__GROUPS__", str(len(groups)))
    OUT.write_text(html, encoding="utf-8")
    print(f"site/index.html: 스킬 {len(rows)}개, 분류 {len(groups)}개")
    build_docs()
    copy_packs()
    import build_share  # 스킬별 공유 페이지와 썸네일
    build_share.build(rows)


if __name__ == "__main__":
    main()
