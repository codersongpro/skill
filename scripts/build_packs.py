#!/usr/bin/env python3
"""스킬 묶음(팩) 만들기: 하나하나 받지 않고 한 번에 설치하도록.

- .claude-plugin/marketplace.json : Claude Code 플러그인 마켓플레이스 (팩마다 플러그인 하나)
- dist/packs/<팩>.zip            : Claude.ai '스킬 업로드'용 묶음 스킬 1개 (안에 여러 스킬 + 안내 표)
- bundles/packs/<팩>.md           : ChatGPT·Gemini 지식 파일용 묶음 번들 1개

팩 구성은 skills/skill-catalog/SKILL.md 의 분류(### 제목)를 따른다. build.py 가 호출한다.
"""
import json, zipfile
from pathlib import Path

import build
import build_site

ROOT = Path(__file__).resolve().parent.parent
REPO = build.REPO
EXPERT_RULE = ("전문가 모드를 명시하면 요청에 맞는 분야 스킬로 작업하고, "
               "`expert-mode`의 원자료·방법·독립 검증 기준을 함께 적용합니다. "
               "이 묶음에 전문가 모드가 없으면 "
               f"[전문가 스킬 본문]({build.RAW}/skills/expert-mode/SKILL.md)을 읽습니다. "
               "분야 스킬이 없으면 전문가 모드만 적용합니다.")

# (팩 이름, 표시 이름, 카탈로그 분류들 / None=전체, 한 줄 설명)
PACKS = [
    ("songpro-all", "전체", None, "학교·문서·생활·투자·개발 스킬 모두"),
    ("songpro-school", "교사 업무", ["학교 기록·상담", "수업·평가", "학교 업무"], "학생부·상담·학부모·수업·평가·공문 등 교사 업무"),
    ("songpro-docs", "문서·발표·기획", ["문서·발표·기획"], "보고서·발표자료·기획서·문체 다듬기"),
    ("songpro-life", "생활", ["생활"], "여행·장보기·가계부·일정 등 생활"),
    ("songpro-invest", "투자·재무", ["투자·재무"], "포트폴리오·재무제표·세금 계산"),
    ("songpro-dev", "개발", ["개발"], "기획 검토·설계·TDD·디버깅 등 개발 워크플로"),
]
INSTR = "instructions.md"  # 묶음 zip 안에서는 하위 SKILL.md 이름을 바꾼다 (스킬 1개로 인식되도록)


def catalog():
    rows = build_site.parse_catalog()
    seen = {r["id"] for r in rows}
    for n, (call, what, group) in build_site.EXTRA.items():
        if n not in seen:
            rows.append({"call": call, "what": what, "id": n, "group": group})
    names = {p.parent.name for p in (ROOT / "skills").glob("*/SKILL.md")}
    return [r for r in rows if r["id"] in names]


def members(groups, rows):
    return [r for r in rows if groups is None or r["group"] in groups]


def description(label, summary, items):
    head = f"송프로 {label} 스킬 팩({len(items)}개): {summary}. 부르는 말: "
    tail = ". 이 말을 하거나 이런 일을 요청하면 이 스킬의 안내 표에서 알맞은 스킬을 골라 쓴다."
    calls = []
    for r in items:
        if len(head + ", ".join(calls + [r["call"]]) + tail) > 1000:
            calls.append("등")
            break
        calls.append(r["call"])
    return head + ", ".join(calls) + tail


def table(items, path):
    lines = ["| 부르는 말 | 하는 일 | 읽을 파일 |", "|---|---|---|"]
    lines += [f"| {r['call']} | {r['what']} | `{path(r['id'])}` |" for r in items]
    return "\n".join(lines)


def router(pack, label, summary, items):
    desc = description(label, summary, items)
    return f"""---
name: {pack}
description: "{desc.replace('"', "'")}"
---

# 송프로 {label} 스킬 팩

스킬 {len(items)}개를 한 번에 설치한 묶음입니다. 요청이 오면 아래 순서를 따릅니다.

1. 요청의 결과물과 현재 단계로 아래 표에서 스킬을 하나 고릅니다. 사용자가 스킬 이름을 말하지 않아도 적용합니다. 해당하는 일이 없으면 일반 답변으로 처리합니다.
2. 선택한 `skills/<이름>/{INSTR}`와 실제로 필요한 단계의 참고 파일만 읽습니다. 읽은 지침은 같은 대화에서 재사용합니다.
3. 상대 경로는 지침 파일이 있는 폴더 기준입니다. 합쳐진 기능의 `guide.md`에서 `scripts/`를 가리키면 그 가이드의 폴더에서 찾습니다.
4. 답의 첫 줄에 어떤 스킬을 썼는지 짧게 밝힙니다.
5. 완료를 알리기 전에 요청한 형식, 핵심 조건, 실제 계산·출처·실행 결과를 확인합니다. 확인하지 못한 부분은 짧게 밝힙니다.
6. {EXPERT_RULE}

{table(items, lambda n: f"skills/{n}/{INSTR}")}

---

원제작자: 송동석 (Songpro) · 출처: 송프로 스킬 모음 https://github.com/{REPO} (CC BY-NC 4.0)
각 스킬의 저작권·외부 저작물 고지는 `skills/<이름>/LICENSE.md`에 있습니다.
"""


def write_zip(pack, label, summary, items):
    out = ROOT / "dist" / "packs" / f"{pack}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        build.write_zip_entry(z, f"{pack}/SKILL.md", router(pack, label, summary, items))
        for r in items:
            d = ROOT / "skills" / r["id"]
            for p in build.skill_files(d):
                rel = p.relative_to(d).as_posix()
                target = INSTR if rel == "SKILL.md" else rel
                build.write_zip_entry(z, f"{pack}/skills/{r['id']}/{target}", p.read_bytes(),
                                      executable=bool(p.stat().st_mode & 0o111))
            build.write_zip_entry(z, f"{pack}/skills/{r['id']}/LICENSE.md", build.license_notice(r["id"]))
    return out


def write_bundle(pack, label, summary, items):
    out = ROOT / "bundles" / "packs" / f"{pack}.md"
    parts = [f"""<!-- 묶음 번들: {pack} | 원본: https://github.com/{REPO} -->
# 송프로 {label} 스킬 묶음 ({len(items)}개)

{summary}. 이 파일 하나에 스킬 {len(items)}개가 모두 들어 있습니다.

## 쓰는 법 (AI에게)

1. 스킬 이름 없이 자연어로 요청해도 결과물과 현재 단계에 맞는 스킬을 고릅니다.
2. `# 스킬: <이름>` 절의 본문과 필요한 참고 자료만 읽고 절차·형식·점검 기준을 따릅니다.
3. 실행 코드는 각 절 끝 "🧰 실행 코드·예시 파일" 링크에 있습니다.
4. 답의 첫 줄에 어떤 스킬을 썼는지 짧게 밝힙니다.
5. {EXPERT_RULE}

{table(items, lambda n: f"# 스킬: {n}")}
"""]
    for r in items:
        body = (ROOT / "bundles" / f"{r['id']}.md").read_text(encoding="utf-8")
        parts.append(f"\n\n<!-- ============================================================ -->\n\n# 스킬: {r['id']}\n\n{body}")
    out.write_text("".join(parts), encoding="utf-8")
    return out


def write_link_bundle(pack, label, items):
    out = ROOT / "bundles" / "packs" / f"{pack}-links.md"
    lines = [
        f"# 송프로 {label} 스킬 링크 목록",
        "",
        "사용자가 평소 말투로 요청하면, 원하는 결과물과 현재 단계에 맞는 스킬을 아래에서 하나 고릅니다.",
        "선택한 스킬 본문 링크를 열고, 그 문서에서 실제로 필요한 단계의 자료만 따라갑니다.",
        "이미 읽은 지침은 같은 대화에서 재사용합니다. 작업 후 결과물·계산·출처·실행 결과를 확인합니다.",
        "이 목록에 맞는 스킬이 없으면 요청을 직접 처리합니다. 링크를 열 수 없는 환경에서는 전체 Markdown 묶음을 사용합니다.",
        "",
        "| 부르는 말 | 하는 일 | 본문 |",
        "|---|---|---|",
        *(f"| {r['call']} | {r['what']} | [{r['id']}]({build.RAW}/skills/{r['id']}/SKILL.md) |" for r in items),
        "",
        f"원제작자 송동석 (Songpro) · [송프로 스킬 모음](https://github.com/{REPO}) · CC BY-NC 4.0",
    ]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def write_marketplace(packs):
    mp = {
        "name": "songpro",
        "owner": {"name": "송동석 (Songpro)"},
        "metadata": {"description": "교사가 만든 업무·생활·투자·개발 스킬 모음. 분야별로 골라 한 번에 설치합니다."},
        "plugins": [],
    }
    for pack, label, summary, items, groups in packs:
        e = {"name": pack, "source": "./", "description": f"{summary} 스킬 {len(items)}개",
             "version": "2.0.0", "author": {"name": "송동석 (Songpro)"}, "license": "CC-BY-NC-4.0",
             "homepage": f"https://github.com/{REPO}", "strict": False}
        if groups is not None:
            e["skills"] = [f"./skills/{r['id']}" for r in items]
        mp["plugins"].append(e)
    p = ROOT / ".claude-plugin" / "marketplace.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(json.dumps(mp, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    (ROOT / "dist" / "packs").mkdir(parents=True, exist_ok=True)
    (ROOT / "bundles" / "packs").mkdir(parents=True, exist_ok=True)
    rows = catalog()
    built = []
    for pack, label, groups, summary in PACKS:
        items = members(groups, rows)
        z = write_zip(pack, label, summary, items)
        b = write_bundle(pack, label, summary, items)
        write_link_bundle(pack, label, items)
        built.append((pack, label, summary, items, groups))
        print(f"{pack}: 스킬 {len(items)}개 · zip {z.stat().st_size // 1024}KB · 번들 {b.stat().st_size // 1024}KB")
    covered = {r["id"] for r in rows}
    in_area = {r["id"] for _, _, _, items, g in built if g is not None for r in items}
    if covered - in_area:
        print(f"주의: 분야 팩에 안 들어간 스킬 {sorted(covered - in_area)} → PACKS 분류를 확인하세요")
    write_marketplace(built)
    print(".claude-plugin/marketplace.json: 플러그인", len(built), "개")


if __name__ == "__main__":
    main()
