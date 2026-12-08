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
    "songpro-tuja": ("투자", "산업 구조·해자·현금흐름으로 종목 분석", "생활"),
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
    groups = list(dict.fromkeys(r["group"] for r in rows))
    data = json.dumps({"groups": groups, "skills": rows}, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")  # <script> 안에 넣어도 안전하게
    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("/*__SKILLS__*/null", data).replace("__COUNT__", str(len(rows))).replace("__GROUPS__", str(len(groups)))
    OUT.write_text(html, encoding="utf-8")
    print(f"site/index.html: 스킬 {len(rows)}개, 분류 {len(groups)}개")


if __name__ == "__main__":
    main()
