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

from merge_map import MERGED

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
    ("sp-", "개발 워크플로 (Superpowers)"),
]
SCHOOL = {"convert-school-notice", "draft-school-plan", "extract-official-tasks", "prepare-parent-meeting",
          "redesign-lesson", "review-assessment-items", "transform-learning-material",
          "write-student-observations", "canva-create", "new-hwpx-master", "summarize-meeting-decisions",
          "build-work-checklist", "automation-advisor", "item-analysis", "form-response-organizer",
          "timetable-checker", "performance-assessment",
          "seat-planner", "field-trip-manager", "school-budget", "game-anything"}
LIFE = {"build-packing-list", "choose", "coach-message-reply", "compare-total-prices", "cook-from-fridge",
        "coordinate-family-schedule", "decide-purchase", "find-spending-leaks", "plan-booking", "plan-trip",
        "prepare-secondhand-sale", "loan-savings-calculator", "file-organizer", "trip-expense-settlement",
        "calendar-ics-maker", "insurance-organizer"}
INVEST = {"portfolio-check", "financial-statement-analyzer", "dca-backtest", "dividend-calendar", "etf-overlap",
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


def usage_details(source, active_names):
    """Read the short example and related skills from the skill's usage section."""
    _, heading, section = source.read_text(encoding="utf-8").partition("\n## 사용 예시와 연결 스킬\n")
    lines = list(filter(str.strip, re.split(r"^#{1,2} ", section, maxsplit=1, flags=re.M)[0].strip().splitlines()))
    examples = []
    while lines and lines[0].startswith("> "):  # 인용문 하나가 예시 하나 (여러 개 가능)
        examples.append(lines.pop(0)[2:].strip())
    if not heading or not examples or not all(examples):
        raise ValueError(f"{source}: '사용 예시와 연결 스킬' 아래에 인용문 예시가 필요합니다.")

    related = []
    seen = {source.parent.name}
    for line in lines:
        match = re.fullmatch(r"- `([a-z0-9-]+)` — (\S.*)", line)
        if not match or match[1] not in active_names or match[1] in seen:
            raise ValueError(f"{source}: 잘못된 연결 스킬 항목: {line}")
        related.append({"id": match[1], "reason": match[2]})
        seen.add(match[1])
    if not related:
        raise ValueError(f"{source}: 연결할 스킬과 사용 상황을 하나 이상 적어 주세요.")
    return {"example": examples[0], "examples": examples, "related": related}


def write_zip_entry(archive, name, data, executable=False):
    info = zipfile.ZipInfo(name)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.create_system = 3
    info.external_attr = (0o100755 if executable else 0o100644) << 16
    archive.writestr(info, data)


def skill_files(directory):
    return sorted(path for path in directory.rglob("*")
                  if path.is_file() and "__pycache__" not in path.parts)


# 외부 저작물을 포함한 스킬과 licenses/의 원문 파일
THIRD_PARTY = [
    (lambda n: n.startswith("sp-") or any(old.startswith("sp-") and new == n for old, new in MERGED.items()), "MIT-superpowers.txt", "obra/superpowers"),
    (lambda n: n == "dev-research" or (n.startswith("dev-") and n not in MERGED.values())
     or any(old.startswith("dev-") and new == n for old, new in MERGED.items()), "MIT-mattpocock-skills.txt", "mattpocock/skills"),
    (lambda n: n in {"humanize-korean", "songpro-munche", "songpro-landing"}, "MIT-im-not-ai.txt", "epoko77-ai/im-not-ai"),
    (lambda n: n == "songpro-landing", "Apache-2.0-anthropic-skills.txt", "Anthropic 예제 스킬(frontend-design, theme-factory)"),
    (lambda n: n in {"karpathy-guidelines", MERGED["karpathy-guidelines"]}, "MIT-andrej-karpathy-skills.txt", "forrestchang/andrej-karpathy-skills"),
    (lambda n: n == "game-anything", "MIT-game-anything.txt", "HKUDS/Game-Anything"),
    (lambda n: n == "bro", "MIT-pstack.txt", "cursor/plugins pstack (Lauren Tan)"),
    (lambda n: n == "pixelcore", "MIT-pixelcore.txt", "xikhar/pixelcore (Shikhar)"),
    (lambda n: n == "impeccable", "Apache-2.0-impeccable.txt", "pbakaus/impeccable (Paul Bakaus)"),
]
# 외부 저장소를 통째로 담은 폴더: 번들에는 본문 대신 원본 링크만 둔다 (zip에는 모두 포함).
UPSTREAM_DIR = "references/upstream/"
TERMS_URL = f"https://github.com/{REPO}/blob/{BRANCH}/LICENSE.md"
PERMISSION_NOTICE = (
    "제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.\n"
    "문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · "
    f"[이용 약관과 이전 버전 안내]({TERMS_URL})"
)
OWN_NOTICE = (
    "송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.\n"
    "\n© 2026 송동석 (Songpro).\n"
    f"{PERMISSION_NOTICE}\n"
    "허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요."
)


def license_notice(name):
    """스킬별 저작권 고지 문자열 (번들 끝과 zip 안에 넣는다)."""
    text = f"# 저작권 및 이용 약관: {name}\n\n{OWN_NOTICE}\n"
    for match, fname, src in THIRD_PARTY:
        if match(name):
            license_text = (ROOT / "licenses" / fname).read_text(encoding="utf-8")
            text += (f"\n{src}에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.\n\n"
                     f"```text\n{license_text.strip()}\n```\n")
    return text


def code_links(base, rels):
    """번들 끝에 붙이는 '실행 코드 링크' 절. 코드 본문은 넣지 않아 번들이 가벼워진다."""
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


def binary_reference_links(base, rels):
    rows = "\n".join(f"- [`{rel}`]({base}/{quote(rel)})" for rel in rels)
    return f"\n\n---\n\n## 📎 다운로드용 참고 파일\n\n{rows}\n"


def upstream_links(base, rels):
    """외부 저장소 원본 파일 목록. 번들이 너무 커지지 않도록 본문은 넣지 않는다."""
    docs = [r for r in rels if r.endswith(".md")]
    others = [r for r in rels if not r.endswith(".md")]
    rows = "\n".join(f"- `{r}`: {base}/{quote(r)}" for r in docs + others)
    return ("\n\n---\n\n## 🧩 원본 하위 스킬·자료 (링크)\n\n"
            f"`{UPSTREAM_DIR}`의 원본 파일 {len(rels)}개는 번들에 넣지 않고 링크로 둡니다. "
            "본문의 단계 표에서 필요한 문서만 열어 읽습니다. Claude에 zip으로 설치했다면 파일이 이미 들어 있습니다.\n\n"
            f"{rows}\n")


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


def publish_skill(name, directory, entry):
    source = entry.read_text(encoding="utf-8")
    meta = frontmatter(source, name)
    matched_aliases = aliases(meta)
    assets = skill_files(directory)
    relative_directory = directory.relative_to(ROOT).as_posix()
    base = f"{RAW}/{quote(relative_directory)}"
    files = [p.relative_to(directory).as_posix() for p in assets]
    parts = [f"<!-- 스킬 번들: {name} | 원본: {base}/{entry.name} -->\n",
             bundle_links(source, entry, directory)]
    linked, binary_refs, upstream = [], [], []
    for file, relative in zip(assets, files):
        if file == entry:
            continue
        if relative.startswith(UPSTREAM_DIR):
            upstream.append(relative)
            continue
        if {"scripts", "examples"} & set(file.relative_to(directory).parts[:-1]):
            linked.append(relative)
            continue
        if relative.startswith(("references/licenses/", "references/LICENSE")) and file.suffix != ".md":
            continue
        if file.suffix.lower() not in TEXT_EXT:
            binary_refs.append(relative)
            continue
        body = file.read_text(encoding="utf-8", errors="replace")
        if file.suffix == ".md":
            body = bundle_links(body, file, directory)
        parts.append(f"\n\n---\n\n<!-- 참고 파일: {relative} -->\n## 📎 참고 파일: `{relative}`\n\n{body}")
    if linked:
        parts.append(code_links(base, linked))
    if binary_refs:
        parts.append(binary_reference_links(base, binary_refs))
    if upstream:
        parts.append(upstream_links(base, upstream))
    notice = license_notice(name)
    parts.append(f"\n\n---\n\n{notice}")
    # Preserve Markdown hard breaks (two spaces); remove stray single trailing spaces.
    bundle = re.sub(r"(?<=\S) (?=\n)", "", "".join(parts))
    (ROOT / "bundles" / f"{name}.md").write_text(bundle, encoding="utf-8")

    # Compatibility ZIPs preserve the previous skill name, entry point, and relative asset paths.
    with zipfile.ZipFile(ROOT / "dist" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for file, relative in zip(assets, files):
            write_zip_entry(archive, f"{name}/{('SKILL.md' if file == entry else relative)}", file.read_bytes(),
                            executable=bool(file.stat().st_mode & 0o111))
        write_zip_entry(archive, f"{name}/LICENSE.md", notice)
    return {
        "name": name,
        "category": category(name),
        "description": meta["description"],
        **({"aliases": matched_aliases} if matched_aliases else {}),
        "skill_md": f"{base}/{entry.name}",
        "bundle": f"{RAW}/bundles/{name}.md",
        "zip": f"https://github.com/{REPO}/raw/{BRANCH}/dist/{name}.zip",
        "files": files,
    }


def main():
    (ROOT / "bundles").mkdir(exist_ok=True)
    (ROOT / "dist").mkdir(exist_ok=True)
    sources = sorted(SKILLS.glob("*/SKILL.md"))
    active_names = {source.parent.name for source in sources}
    usage = {source: usage_details(source, active_names) for source in sources}
    index = [
        {**publish_skill(source.parent.name, source.parent, source), **usage[source]}
        for source in sources
    ]
    legacy = {}
    for old, current in sorted(MERGED.items()):
        stage = SKILLS / current / "references" / old
        published = publish_skill(old, stage, stage / "guide.md")
        legacy[old] = {"skill": current, **{key: published[key] for key in ("skill_md", "bundle", "zip")}}

    (ROOT / "skills.json").write_text(json.dumps(
        {"repo": REPO, "count": len(index), "skills": index, "legacy": legacy},
        ensure_ascii=False, indent=2), encoding="utf-8")

    # 사람·AI 공용 목록
    lines = ["# 스킬 목록", "",
             f"총 {len(index)}개. 요청과 가장 가까운 스킬의 **본문**을 먼저 열고, 선택한 단계에 필요한 자료를 이어서 읽으세요. 번들은 오프라인에서 본문과 참고 자료를 함께 쓸 때 받습니다.",
             "", "> 이 파일은 `python3 scripts/build.py` 로 자동 생성됩니다. 직접 고치지 마세요.", ""]
    for cat in dict.fromkeys(s["category"] for s in sorted(index, key=lambda s: s["category"])):
        lines += [f"## {cat}", "", "| 스킬 본문 | 설명 | 번들(한 파일) |", "|---|---|---|"]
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
