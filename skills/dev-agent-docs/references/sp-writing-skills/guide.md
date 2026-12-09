---
name: "sp-writing-skills"
description: "스킬작성: 반복 업무를 안정적으로 처리하는 새 Agent Skill을 설계·작성·검증합니다. 한국어 요청 “스킬작성”, “스킬작성 스킬”에 적용합니다. 이런 말에도 씁니다: 스킬 만들어줘, SKILL.md 작성, 새 스킬 설계."
metadata:
  display-name: "스킬작성"
  category: "development"
  language: "ko"
  source-skill: "writing-skills"
  source-package: "superpowers"
  source-license: "MIT"
---

# 스킬작성

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-writing-skills#skills)

## 역할

반복 업무를 안정적으로 처리하는 새 Agent Skill을 설계·작성·검증합니다.

이 스킬은 Jesse Vincent의 Superpowers `writing-skills`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `스킬작성`만 입력합니다.
- 자연어: “스킬작성 스킬을 적용해 주세요.”
- 선택형 화면: **스킬작성**를 선택합니다.
- 기술 식별자: `$sp-writing-skills`(Codex), `/sp-writing-skills`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 원문 절차 따르기

이 스킬의 실제 절차는 `references/original-en.md`(영어 원문)에 있습니다. **작업을 시작하기 전에 원문을 끝까지 읽고 그 순서·형식·금지 사항을 그대로 따릅니다.** 아래 '실행 절차'와 '출력 형식'은 한국어 요약이며, 원문과 다르면 원문이 우선입니다. 답변은 한국어로 하되 원문에 나오는 고정 형식(질문 번호, 표, 체크리스트)은 유지합니다.

이 스킬의 영어 원문과 같은 커밋에서 보조 자료를 확인했습니다.

- [`references/persuasion-principles.md`](references/persuasion-principles.md)
- [`references/testing-skills-with-subagents.md`](references/testing-skills-with-subagents.md)
- [`scripts/graphviz-conventions.dot`](scripts/graphviz-conventions.dot)
- [`scripts/render-graphs.js`](scripts/render-graphs.js)

공식 작성 요건은 [Claude 스킬 작성 가이드](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)와 [Agent Skills 명세](https://agentskills.io/specification)를 확인합니다. Graphviz가 있으면 `node scripts/render-graphs.js <그림을 만들 스킬 폴더>`로 도식을 만듭니다. 하위 에이전트 검증은 세션이 지원하고 허용된 경우에만 수행합니다.

[같은 버전의 원본 디렉터리](https://github.com/obra/superpowers/tree/d238a48f5d6b8f51f822fea17d646cfe177747ee/skills/writing-skills) · [라이선스](https://github.com/obra/superpowers/blob/d238a48f5d6b8f51f822fea17d646cfe177747ee/LICENSE)

## 최소 인터뷰와 입력 검증

기존 요청·계획·코드·검증 결과를 먼저 사용하고 이미 답한 내용을 다시 묻지 않습니다. 결과를 바꾸는 미결정 하나만 질문합니다. 비밀키, 실명, 접근 토큰은 입력에서 제외합니다. 실제 파일·브랜치·테스트 결과는 실행 전 상태와 실행 후 결과를 구분합니다.

## 실행 절차

1. **목표와 경계:** 요청의 완료 기준과 현재 상태를 짧게 확인합니다.
2. **핵심 흐름:** 반복되는 사용자 문제와 성공 기준을 정합니다. 최소 인터뷰·입력 검증·실행 절차·출력 형식을 설계합니다. 예시와 예외 사례로 스킬을 점검하고 필요한 지원 파일만 추가합니다.
3. **검증:** 변경·계획·주장을 실제 확인 결과와 대조합니다.
4. **다음 행동:** 결과, 남은 위험, 사용자가 결정할 항목을 짧게 정리합니다.

## 출력 형식

1. **현재 판단:** 지금 적용할 흐름과 이유
2. **실행 단계:** 순서, 관련 파일 또는 자료, 완료 기준
3. **검증 결과:** 확인한 사실과 미확인 항목
4. **다음 행동:** 바로 진행할 한 가지 행동 또는 필요한 결정

## 예외와 안전 규칙

- 원인이 확인되기 전에는 추측으로 코드를 바꾸지 않습니다.
- 브랜치·파일·외부 시스템을 삭제, 병합, 게시, 전송하기 전에는 대상과 영향을 확인합니다.
- Superpowers 원본의 세션 시작 자동 주입·도구 연동은 호스트별 플러그인 기능입니다. 이 이식본에서는 `스킬작성` 호출 또는 자동 선택으로 시작합니다.
- 계획·초안·검토 의견을 실제 실행·검증 완료와 구분해 보고합니다.
