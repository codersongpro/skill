---
name: "dev-agent-docs"
description: "에이전트문서: 사람과 AI 에이전트가 같은 방식으로 실행할 수 있는 작업 문서(AGENTS.md, CLAUDE.md, 작업 지침)와 새 Agent Skill(SKILL.md)을 설계·작성·검증한다. 'AGENTS.md 써줘', '에이전트가 따라 할 지침', '스킬 만들어줘', 'SKILL.md 작성', '반복 업무를 스킬로' 요청이면 호출어가 없어도 이 스킬을 쓴다. 호출어: 에이전트문서작성, 스킬작성."
metadata:
  display-name: "에이전트문서"
  category: "development"
  language: "ko"
  source-skills: "dev-writing-for-agents, sp-writing-skills"
  source-license: "MIT (THIRD_PARTY_NOTICES.md)"
---

# 에이전트문서·스킬 작성

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-agent-docs#skills)

## 모드

| 만들 것 | 상세 |
|---|---|
| AGENTS.md·CLAUDE.md·작업 지침 | `references/dev-writing-for-agents/guide.md` |
| 새 스킬(SKILL.md + 참고 파일 + 스크립트) | `references/sp-writing-skills/guide.md` |

## 공통 원칙

1. **실패부터:** 지침 없이 에이전트가 실제로 틀리는 사례 2~3개를 먼저 모은다. 그 실패를 막는 문장만 쓴다.
2. **명령형·검증 가능:** "잘 해라" 대신 "~하면 ~한다, 확인: <명령>".
3. **짧은 본문 + 참고 파일:** 자주 쓰는 절차만 본문에, 긴 표·예시는 `references/`로.
4. **스킬 설명(description):** 맨 앞에 무엇을 하는지, 이어서 사용자가 실제로 쓸 말 3~5개, "호출어가 없어도 이 요청이면 쓴다", 호출어 순. 1024자 이하, 200~400자 권장.
5. **검증:** 실패 사례를 다시 넣어 고쳐졌는지 본다. 스킬은 호출 문장 10개(호출어 없는 자연어 포함)로 실제 불리는지 확인한다. 이 저장소에서는 `evals/routing/`의 평가기를 쓴다.

## 이 저장소에 스킬을 추가할 때

- 폴더 `skills/<영문-소문자-하이픈>/`, 프런트매터 `name`, `description`.
- 카탈로그 `skills/skill-catalog/SKILL.md` 표에 한 줄 추가 후 `python3 scripts/build.py`.
- 기존 스킬과 겹치면 새로 만들지 말고 기존 스킬에 모드로 넣는다.

## 사용 예시와 연결 스킬

> 이 저장소의 테스트와 빌드 명령을 확인해서 작업 규칙을 AGENTS.md에 정리해줘.

> 매주 블로그 글을 다듬는 내 방식을 나만의 스킬로 만들어줘. 다음부터는 한 줄로 부를 수 있게.

- `dev-research` — 스킬 명세나 사용하는 도구의 공식 문서를 확인할 때
- `dev-review` — 작성한 지침이 실제 파일과 실행 흐름에 맞는지 대조할 때
