---
name: "dev-flow"
description: "개발길잡이: '앱을 만들려는데 뭐부터 할까?', '이슈가 쌓였어 뭐부터?', '지금 어디까지 했지?', '개발 스킬 설정해줘'처럼 다음 단계가 모호하거나 이슈 분류·맥락 확인·설정이 필요한 개발 요청에 자연스럽게 적용한다. 명세·계획·구현·디버깅·리뷰처럼 결과물이 이미 정해졌으면 해당 스킬로 바로 진행한다. 호출어는 개발길잡이, 개발시작, 이슈우선순위, 맥락점검."
metadata:
  display-name: "개발길잡이"
  category: "development"
  language: "ko"
  source-skills: "dev-ask-matt, sp-using-superpowers, dev-setup-matt-pocock-skills, dev-triage, dev-wait-what"
  source-license: "MIT (THIRD_PARTY_NOTICES.md)"
---

# 개발길잡이 (개발 워크플로 입구)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-flow#skills)

현재 단계가 모호한 개발 작업의 다음 행동을 고른다. 요청과 결과물이 정해진 작은 일은 해당 단계 스킬로 직행한다.

## 전체 흐름

| 단계 | 스킬 (부르는 말) | 남기는 파일 | 건너뛰는 경우 |
|---|---|---|---|
| 1 | `dev-shape` 아이디어검토 | `docs/decisions.md` | 무엇을 만들지 이미 확정 |
| 2 | `prd` 명세 | `docs/spec.md` | 한 파일·한 시간 안의 수정 |
| 3 | `dev-plan` 구현계획 | `docs/plan.md` (체크박스 작업) | 수정 지점이 1~2곳 |
| 4 | `dev-build` 구현 | 코드 + 테스트, plan 체크 | — |
| ↺ | `dev-debug` 디버깅 | 원인·재현 기록 | 버그가 없을 때 |
| 5 | `dev-review` 코드검토 | 검토 의견·완료 근거 | — (생략 금지) |
| 6 | `dev-ship` 마무리 | PR 설명, `HANDOFF.md` | — |
| 옆 | `dev-research` 기술조사 · `component-builder` UI · `songpro-boan` 보안 · `dev-agent-docs` 에이전트 문서 | | 필요할 때만 |

## 절차

1. **상태 읽기:** 저장소가 있으면 `git status`, 최근 커밋, `docs/` 의 decisions·spec·plan 파일, 열린 이슈를 먼저 본다. 대화만 있으면 대화에서 찾는다.
2. **단계 판정:** 아래 질문 순서로 첫 번째 "아니오"가 지금 단계다.
   - 무엇을 왜 만드는지 한 문장으로 말할 수 있는가? → 아니면 1단계
   - 완료 기준이 적혀 있는가? → 아니면 2단계 (작은 일은 완료 기준 한 줄로 대신)
   - 바꿀 파일과 순서가 정해졌는가? → 아니면 3단계
   - 구현이 끝났는가? → 아니면 4단계 (실패·버그면 ↺)
   - 테스트·검토 근거가 있는가? → 아니면 5단계
   - 아니면 6단계
3. **크기 판정:** 작음(한 시간 이내·파일 1~2개) / 보통 / 큼(여러 날·여러 모듈). 작음은 4→5→6만 한다.
4. **적용:** 해당 단계의 본문과 필요한 가이드만 읽고 요청을 처리한다. 다음 단계가 필요하면 완료 기준을 확인하고 목표·제약·결정 사항·산출물 위치·검증 상태만 넘긴다. 이미 읽은 지침은 다시 불러오지 않는다.

## 함께 들어 있는 기능

- **이슈 우선순위 (dev-triage):** 이슈·PR·요청이 여러 개면 영향(사용자 수·데이터 손실·보안)과 긴급도(기한·막힘)로 4칸 분류하고, 각 항목에 다음 단계 스킬을 붙인다. 자세히: `references/dev-triage/guide.md`
- **맥락점검 (dev-wait-what):** 대화가 길어져 길을 잃었으면 목표·확정된 결정·열린 질문·다음 한 걸음만 5줄 이내로 다시 적는다. 자세히: `references/dev-wait-what/guide.md`
- **개발 스킬 설정 (dev-setup):** 이 스킬 묶음을 Claude Code·Codex 프로젝트에 연결하는 방법과 현재 상태 점검. 자세히: `references/dev-setup-matt-pocock-skills/guide.md`
- 원래 길잡이 두 개의 절차: `references/dev-ask-matt/guide.md`, `references/sp-using-superpowers/guide.md` (영어 원문은 각 폴더의 `original-en.md`)

## 규칙

- 단계는 순서가 아니라 판단 도구다. 사용자가 단계를 지정하면 그대로 따른다.
- 코드검토(5단계)와 완료 근거는 크기와 상관없이 생략하지 않는다.
- 비밀키·개인정보가 보이면 단계와 상관없이 먼저 `songpro-boan`으로 넘긴다.

## 사용 예시와 연결 스킬

> 학급 알림 앱 아이디어와 이슈가 뒤섞여 있어. 지금 무엇부터 할지 정리해줘.

> 엑셀 가계부로 시작한 게 웹앱 아이디어로 커졌어. 지금 어느 단계인지, 다음에 뭘 해야 하는지 알려줘.

- `dev-shape` — 아이디어의 목표와 범위를 먼저 확정할 때
- `dev-plan` — 목표는 확정됐고 구현 순서가 필요할 때
