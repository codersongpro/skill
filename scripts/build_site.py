#!/usr/bin/env python3
"""site/template.html + 스킬 카탈로그 → site/index.html (songproskill.vercel.app 용)

- 부르는 말·하는 일·분류는 skills/skill-catalog/SKILL.md 표에서 가져온다.
- 표에 없는 스킬은 EXTRA 에서 채운다. 그래도 빠지면 에러로 멈춘다.
- build.py 가 마지막에 호출한다. 단독 실행도 된다: python3 scripts/build_site.py
"""
import json, re, sys
from pathlib import Path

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
}
DIR_LABELS = {"themes": "색 테마"}


def refs(name):
    """스킬 폴더의 참고 파일 → [라벨, 경로, 폴더여부]. 메타데이터·라이선스는 뺀다."""
    d = ROOT / "skills" / name
    out, dirs = [], set()
    for f in sorted(d.rglob("*")):
        rel = f.relative_to(d).as_posix()
        if not f.is_file() or rel == "SKILL.md" or rel.startswith("agents/") \
                or "/licenses/" in rel or f.name.startswith("LICENSE"):
            continue
        parts = rel.split("/")
        if len(parts) > 2:  # references/themes/*.md 처럼 하위 폴더는 폴더 하나로 묶는다
            folder = "/".join(parts[:-1])
            if folder not in dirs:
                dirs.add(folder)
                files = sorted(x.relative_to(d).as_posix() for x in (d / folder).glob("*") if x.is_file())
                out.append([f"{DIR_LABELS.get(parts[-2], parts[-2])} 폴더 ({len(files)}개)", folder, 1, files])
            continue
        out.append([REF_LABELS.get(f.name, f.stem), rel, 0])
    return out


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
    for r in rows:
        r["refs"] = refs(r["id"])
    groups = list(dict.fromkeys(r["group"] for r in rows))
    data = json.dumps({"groups": groups, "skills": rows}, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")  # <script> 안에 넣어도 안전하게
    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("/*__SKILLS__*/null", data).replace("__COUNT__", str(len(rows))).replace("__GROUPS__", str(len(groups)))
    OUT.write_text(html, encoding="utf-8")
    print(f"site/index.html: 스킬 {len(rows)}개, 분류 {len(groups)}개")


if __name__ == "__main__":
    main()
