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
from urllib.parse import quote, unquote, urlsplit, urlunsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REPO = "codersongpro/skill"
BRANCH = "main"
RAW = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}"
# 번들에 본문을 넣지 않고 원본 링크로만 안내하는 폴더 (실행 코드·예시 데이터)
LINK_DIRS = ("scripts/", "examples/")
TEXT_EXT = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".js", ".ts", ".html", ".css", ".sh", ".csv", ""}

# 이름 접두어 → 분류
CATEGORIES = [
    ("songpro-", "송프로 업무 스킬 (교사·교육)"),
    ("dev-", "개발 워크플로"),
    ("ui-ux-", "개발 워크플로"),
]
SCHOOL = {"lesson-design", "transform-learning-material", "canva-create", "new-hwpx-master",
          "summarize-meeting-decisions", "build-work-checklist", "automation-advisor", "item-analysis",
          "form-response-organizer", "timetable-checker", "performance-assessment", "questionnaire",
          "seat-planner", "field-trip-manager", "school-budget"}
LIFE = {"choose", "coach-message-reply", "cook-from-fridge", "coordinate-family-schedule", "decide-purchase",
        "find-spending-leaks", "plan-trip", "prepare-secondhand-sale", "loan-savings-calculator", "file-organizer",
        "trip-expense-settlement", "calendar-ics-maker", "insurance-organizer"}
INVEST = {"portfolio-check", "financial-statement-analyzer", "dca-backtest", "dividend-calendar",
          "overseas-stock-tax", "year-end-tax"}


def category(name):
    for prefix, label in CATEGORIES:
        if name.startswith(prefix):
            return label
    if name in SCHOOL:
        return "학교·업무"
    if name in LIFE:
        return "생활·의사결정"
    if name in INVEST:
        return "투자·재무"
    return "글쓰기·기획·도구"


def frontmatter(text, expected_name=None):
    """Agent Skills 명세의 필수 필드와 폴더 이름을 검증한다."""
    match = re.match(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    label = expected_name or "SKILL.md"
    if not match:
        raise ValueError(f"{label}: YAML 프런트매터가 필요합니다.")
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as error:
        raise ValueError(f"{label}: YAML 프런트매터 오류: {error}") from error
    if not isinstance(meta, dict):
        raise ValueError(f"{label}: YAML 프런트매터는 매핑이어야 합니다.")
    name, description = meta.get("name"), meta.get("description")
    if not isinstance(name, str) or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError(f"{label}: name은 1~64자의 영문 소문자·숫자·하이픈이어야 합니다.")
    if expected_name is not None and name != expected_name:
        raise ValueError(f"{label}: name '{name}'이 스킬 폴더 이름과 다릅니다.")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError(f"{label}: description은 비어 있지 않은 1~1024자의 문자열이어야 합니다.")
    return meta


def aliases(meta):
    """호출 별칭은 metadata.aliases의 쉼표 구분 문자열로 관리한다."""
    raw = meta.get("metadata", {}).get("aliases", "")
    return [alias.strip() for alias in raw.split(",") if alias.strip()]


def write_zip_entry(archive, name, data, executable=False):
    info = zipfile.ZipInfo(name)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = (0o100755 if executable else 0o100644) << 16
    archive.writestr(info, data)


def skill_files(directory):
    return sorted(path for path in directory.rglob("*")
                  if path.is_file() and "__pycache__" not in path.parts)


# 외부 MIT 저작물 기반 스킬 → licenses/ 의 원문 파일
def merged_from(name):
    """병합으로 들어온 옛 스킬 이름들 (references/<옛이름>/ 폴더)."""
    d = ROOT / "skills" / name / "references"
    return {x.name for x in d.iterdir() if x.is_dir()} if d.exists() else set()


THIRD_PARTY = [
    (lambda n: any(m.startswith("sp-") for m in merged_from(n)), "MIT-superpowers.txt", "obra/superpowers"),
    (lambda n: n == "dev-research" or any(m.startswith("dev-") for m in merged_from(n)),
     "MIT-mattpocock-skills.txt", "mattpocock/skills"),
    (lambda n: n in {"songpro-munche", "songpro-landing"}, "MIT-im-not-ai.txt", "epoko77-ai/im-not-ai"),
    (lambda n: n == "songpro-landing", "Apache-2.0-anthropic-skills.txt", "Anthropic 예제 스킬(frontend-design, theme-factory)"),
    (lambda n: "karpathy-guidelines" in merged_from(n), "MIT-andrej-karpathy-skills.txt", "forrestchang/andrej-karpathy-skills"),
]
OWN_NOTICE = ("송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.\n"
              "© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요"
              f" · 전문: https://github.com/{REPO}/blob/{BRANCH}/LICENSE.md\n"
              "다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.")


def license_notice(name):
    """스킬별 저작권 고지 문자열 (번들 끝과 zip 안에 넣는다)."""
    text = f"# 저작권 및 이용 약관: {name}\n\n{OWN_NOTICE}\n"
    for match, fname, src in THIRD_PARTY:
        if match(name):
            mit = (ROOT / "licenses" / fname).read_text(encoding="utf-8")
            text += (f"\n이 스킬은 {src} 의 저작물을 포함·재구성했으며, 해당 부분에는 아래 라이선스가 적용됩니다.\n\n"
                     f"```text\n{mit.strip()}\n```\n")
    return text


def code_links(name, rels):
    """번들 끝에 붙이는 '실행 코드 링크' 절. 코드 본문은 넣지 않아 번들이 가벼워진다."""
    base = f"{RAW}/skills/{name}"
    rows = "\n".join(f"- `{r}`: {base}/{quote(r)}" for r in rels)
    return ("\n\n---\n\n## 🧰 실행 코드·예시 파일 (링크)\n\n"
            "이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.\n\n"
            f"{rows}\n\n"
            "쓰는 법\n"
            "1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. "
            "예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. "
            "본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.\n"
            "2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.\n"
            "3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. "
            "기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.\n"
            "4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.\n")


def binary_reference_links(name, rels):
    rows = "\n".join(f"- [`{rel}`]({RAW}/skills/{name}/{quote(rel)})" for rel in rels)
    return f"\n\n---\n\n## 📎 다운로드용 참고 파일\n\n{rows}\n"


def bundle_links(text, source, skill_dir):
    """원본 파일 상대 링크를 이동 가능한 번들에서 열 수 있도록 변환한다."""
    def resolve(match):
        link = urlsplit(match[1])
        if link.scheme or link.netloc or not link.path or link.path.startswith("/"):
            return match[0]
        target = (source.parent / unquote(link.path)).resolve()
        if not target.is_relative_to(skill_dir) or not target.is_file():
            return match[0]
        rel = target.relative_to(ROOT).as_posix()
        url = urlunsplit(("https", "raw.githubusercontent.com", f"/{REPO}/{BRANCH}/{quote(rel)}",
                         link.query, link.fragment))
        return f"]({url})"

    # 코드 블록의 예시 링크는 원래 텍스트를 보존한다.
    parts = re.split(r"(^ {0,3}`{3,}[^\n]*\n.*?^ {0,3}`{3,}[ \t]*(?:\n|$)|"
                     r"^ {0,3}~{3,}[^\n]*\n.*?^ {0,3}~{3,}[ \t]*(?:\n|$))",
                     text, flags=re.M | re.S)
    for index in range(0, len(parts), 2):
        parts[index] = re.sub(r"\]\(([^\s()]+)\)", resolve, parts[index])
    return "".join(parts)


def main():
    (ROOT / "bundles").mkdir(exist_ok=True)
    (ROOT / "dist").mkdir(exist_ok=True)
    # 없어진(병합된) 스킬의 옛 번들·zip 정리
    live = {p.name for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()}
    for old in list((ROOT / "bundles").glob("*.md")) + list((ROOT / "dist").glob("*.zip")):
        if old.stem not in live:
            old.unlink()
    index = []
    for d in sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file()):
        name = d.name
        source = (d / "SKILL.md").read_text(encoding="utf-8")
        meta = frontmatter(source, name)
        desc = meta["description"]
        matched_aliases = aliases(meta)
        assets = skill_files(d)
        files = [p.relative_to(d).as_posix() for p in assets]

        # 단일 파일 번들: SKILL.md 먼저, 나머지 참고 파일 뒤에
        parts = [f"<!-- 스킬 번들: {name} | 원본: https://github.com/{REPO}/tree/{BRANCH}/skills/{name} -->\n",
                 bundle_links(source, d / "SKILL.md", d)]
        linked, binary_refs = [], []
        for rel in files:
            if rel == "SKILL.md":
                continue
            if rel.startswith(LINK_DIRS):
                linked.append(rel)  # 코드는 본문 대신 링크로
                continue
            if rel.startswith(("references/licenses/", "references/LICENSE")) and not rel.endswith(".md"):
                continue  # 라이선스 원문은 번들 끝 고지에 한 번만 (zip에는 그대로 포함)
            if Path(rel).suffix.lower() not in TEXT_EXT:
                binary_refs.append(rel)
                continue
            body = (d / rel).read_text(encoding="utf-8", errors="replace")
            if rel.endswith(".md"):
                body = bundle_links(body, d / rel, d)
            parts.append(f"\n\n---\n\n<!-- 참고 파일: {rel} -->\n## 📎 참고 파일: `{rel}`\n\n{body}")
        if linked:
            parts.append(code_links(name, linked))
        if binary_refs:
            parts.append(binary_reference_links(name, binary_refs))
        notice = license_notice(name)
        parts.append(f"\n\n---\n\n{notice}")
        (ROOT / "bundles" / f"{name}.md").write_text("".join(parts), encoding="utf-8")

        # Claude.ai 업로드용 zip (폴더째 압축 + 저작권 고지)
        with zipfile.ZipFile(ROOT / "dist" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for p in assets:
                write_zip_entry(z, f"{name}/{p.relative_to(d).as_posix()}", p.read_bytes(),
                                executable=bool(p.stat().st_mode & 0o111))
            write_zip_entry(z, f"{name}/LICENSE.md", notice)

        index.append({
            "name": name,
            "category": category(name),
            "description": desc,
            **({"aliases": matched_aliases} if matched_aliases else {}),
            "skill_md": f"{RAW}/skills/{name}/SKILL.md",
            "bundle": f"{RAW}/bundles/{name}.md",
            "zip": f"https://github.com/{REPO}/raw/{BRANCH}/dist/{name}.zip",
            "files": files,
        })

    (ROOT / "skills.json").write_text(json.dumps({"repo": REPO, "count": len(index), "skills": index},
                                                 ensure_ascii=False, indent=2), encoding="utf-8")

    # 사람·AI 공용 목록
    lines = ["# 스킬 목록", "",
             f"총 {len(index)}개. 각 스킬의 **번들**에 본문과 텍스트 참고 자료가 있습니다. 실행 코드, 예시 데이터, PDF 등 다운로드가 필요한 자료는 원본 링크로 제공합니다.",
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
    import subprocess, sys
    subprocess.run([sys.executable, str(Path(__file__).with_name("build_packs.py"))], check=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name("make_demo_svg.py"))], check=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name("build_site.py"))], check=True)
