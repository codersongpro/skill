#!/usr/bin/env python3
"""스킬 저장소 빌드 스크립트.

skills/<이름>/SKILL.md 를 읽어 다음을 다시 만든다.
  - SKILLS.md          : 사람·AI가 읽는 스킬 목록(분류·호출어·링크)
  - skills.json        : 프로그램용 인덱스
  - bundles/<이름>.md   : SKILL.md + 참고 파일을 한 파일로 합친 것 (ChatGPT·Gemini 붙여넣기/업로드용)
  - dist/<이름>.zip     : Claude.ai '스킬 업로드'용 zip

사용: python3 scripts/build.py   (스킬을 고친 뒤 다시 실행)
"""
import json, re, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REPO = "codersongpro/skill"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
TEXT_EXT = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".js", ".ts", ".html", ".css", ".sh", ".csv", ""}

# 이름 접두어 → 분류
CATEGORIES = [
    ("songpro-", "송프로 업무 스킬 (교사·교육)"),
    ("dev-", "개발 워크플로"),
    ("sp-", "개발 워크플로 (Superpowers)"),
]
SCHOOL = {"convert-school-notice", "draft-school-plan", "extract-official-tasks", "prepare-parent-meeting",
          "redesign-lesson", "review-assessment-items", "transform-learning-material",
          "write-student-observations", "canva-create", "new-hwpx-master", "summarize-meeting-decisions",
          "build-work-checklist", "automation-advisor"}
LIFE = {"build-packing-list", "choose", "coach-message-reply", "compare-total-prices", "cook-from-fridge",
        "coordinate-family-schedule", "decide-purchase", "find-spending-leaks", "plan-booking", "plan-trip",
        "prepare-secondhand-sale"}


def category(name):
    for prefix, label in CATEGORIES:
        if name.startswith(prefix):
            return label
    if name in SCHOOL:
        return "학교·업무"
    if name in LIFE:
        return "생활·의사결정"
    return "글쓰기·기획·도구"


def frontmatter(text):
    """SKILL.md 상단 YAML에서 name/description 만 단순 추출."""
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    meta = {}
    if m:
        for key in ("name", "description"):
            km = re.search(rf'^{key}:\s*"?(.*?)"?\s*$', m.group(1), re.M)
            if km:
                meta[key] = km.group(1)
    return meta


def text_files(d):
    for p in sorted(d.rglob("*")):
        if p.is_file() and p.suffix.lower() in TEXT_EXT:
            yield p


def main():
    (ROOT / "bundles").mkdir(exist_ok=True)
    (ROOT / "dist").mkdir(exist_ok=True)
    index = []
    for d in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
        name = d.name
        meta = frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
        desc = meta.get("description", "")
        files = [p.relative_to(d).as_posix() for p in text_files(d)]

        # 단일 파일 번들: SKILL.md 먼저, 나머지 참고 파일 뒤에
        parts = [f"<!-- 스킬 번들: {name} | 원본: https://github.com/{REPO}/tree/{BRANCH}/skills/{name} -->\n",
                 (d / "SKILL.md").read_text(encoding="utf-8")]
        for rel in files:
            if rel == "SKILL.md":
                continue
            body = (d / rel).read_text(encoding="utf-8", errors="replace")
            parts.append(f"\n\n---\n\n<!-- 참고 파일: {rel} -->\n## 📎 참고 파일: `{rel}`\n\n{body}")
        (ROOT / "bundles" / f"{name}.md").write_text("".join(parts), encoding="utf-8")

        # Claude.ai 업로드용 zip (폴더째 압축)
        with zipfile.ZipFile(ROOT / "dist" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(d.rglob("*")):
                if p.is_file():
                    z.write(p, f"{name}/{p.relative_to(d).as_posix()}")

        index.append({
            "name": name,
            "category": category(name),
            "description": desc,
            "skill_md": f"{RAW}/skills/{name}/SKILL.md",
            "bundle": f"{RAW}/bundles/{name}.md",
            "zip": f"https://github.com/{REPO}/raw/{BRANCH}/dist/{name}.zip",
            "files": files,
        })

    (ROOT / "skills.json").write_text(json.dumps({"repo": REPO, "count": len(index), "skills": index},
                                                 ensure_ascii=False, indent=2), encoding="utf-8")

    # 사람·AI 공용 목록
    lines = ["# 스킬 목록", "",
             f"총 {len(index)}개. 각 스킬의 **번들** 링크 하나만 읽으면 해당 스킬 전체(본문+참고 파일)를 쓸 수 있습니다.",
             "", "> 이 파일은 `python3 scripts/build.py` 로 자동 생성됩니다. 직접 고치지 마세요.", ""]
    for cat in dict.fromkeys(s["category"] for s in sorted(index, key=lambda s: s["category"])):
        lines += [f"## {cat}", "", "| 스킬 | 설명 | 번들(한 파일) |", "|---|---|---|"]
        for s in index:
            if s["category"] == cat:
                short = s["description"].replace("|", "/")
                short = short if len(short) <= 160 else short[:157] + "…"
                lines.append(f"| [`{s['name']}`](skills/{s['name']}/SKILL.md) | {short} | [bundle]({s['bundle']}) |")
        lines.append("")
    (ROOT / "SKILLS.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"built {len(index)} skills")


if __name__ == "__main__":
    main()
