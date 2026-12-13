---
name: "dev-build"
description: "구현: 승인된 계획·명세대로 테스트를 먼저 쓰고(실패 확인) 최소 구현 후 정리하는 방식으로 코드를 만든다. 범위를 넘지 않고, 필요하면 작업을 하위 에이전트에 병렬로 나누거나 별도 git worktree에서 진행한다. '이대로 구현해줘', '계획대로 실행', '테스트 먼저 작성하고 개발', 'TDD로', '에이전트 여러 개로 나눠서', '워크트리 만들어' 요청이면 호출어가 없어도 이 스킬을 쓴다. 호출어: 구현, 검증구현, 계획실행, 테스트주도개발, 검증우선개발, 병렬작업배정, 에이전트협업개발, 작업공간분리."
metadata:
  display-name: "구현"
  category: "development"
  language: "ko"
  source-skills: "dev-implement, sp-executing-plans, dev-tdd, sp-test-driven-development, sp-subagent-driven-development, sp-dispatching-parallel-agents, sp-using-git-worktrees, karpathy-guidelines"
  source-license: "MIT (THIRD_PARTY_NOTICES.md)"
---

# 구현 (개발 4단계)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-build#skills)

`docs/plan.md`의 작업을 하나씩 테스트로 고정하고 구현한다. 계획이 없고 일이 작으면 완료 기준 한 줄을 먼저 합의하고 시작한다.

## 코딩 원칙 (항상)

1. **생각 먼저:** 가정을 말한다. 해석이 둘이면 묻는다. 더 단순한 방법이 있으면 말한다.
2. **단순하게:** 요청하지 않은 기능·추상화·설정을 넣지 않는다.
3. **바꿀 곳만:** 요청과 관련 없는 코드·주석·포맷을 건드리지 않는다. 내 변경이 만든 미사용 코드만 지운다.
4. **목표로 검증:** 각 단계에 확인 방법을 붙이고 통과할 때까지 반복한다.

출처: `references/karpathy-guidelines/guide.md`

## 작업 하나의 순서 (TDD)

1. **빨강:** 원하는 행동 하나를 테스트로 쓴다. 실행해서 **실패하는 것을 눈으로 확인**한다. 이유가 맞게 실패해야 한다.
2. **초록:** 테스트를 통과시키는 가장 작은 코드를 쓴다. 다시 실행해 통과 확인.
3. **정리:** 이름·중복·구조를 다듬고 관련 테스트를 다시 돌린다.
4. **기록:** `docs/plan.md` 체크박스를 채우고 한 줄 메모(바뀐 파일, 확인 명령 결과).
5. 막히면 추측으로 고치지 말고 `dev-debug`로 넘긴다.

테스트가 어려운 경우(UI, 외부 API)는 수동 확인 절차를 먼저 적어 두고 진행한다. 자세히: `references/sp-test-driven-development/guide.md`, `references/dev-tdd/guide.md`

## 실행 방식 고르기

| 상황 | 방식 | 상세 |
|---|---|---|
| 기본 | 한 작업씩 순서대로, 작업마다 확인 | `references/sp-executing-plans/guide.md`, `references/dev-implement/guide.md` |
| 서로 독립인 작업 3개 이상 | 하위 에이전트에 병렬 배정 (각자 파일 범위 겹치지 않게) | `references/sp-dispatching-parallel-agents/guide.md` |
| 큰 계획 | 작업별 에이전트 구현 → 명세 검토 → 품질 검토 두 단계 | `references/sp-subagent-driven-development/guide.md` |
| 현재 작업을 건드리면 안 됨 | 별도 `git worktree`에서 진행 | `references/sp-using-git-worktrees/guide.md` |

하위 에이전트가 없는 환경(ChatGPT·Gemini 등)에서는 같은 작업을 순서대로 하고 그 사실을 한 줄로 알린다.

## 끝낼 때

- 전체 테스트(또는 계획의 확인 명령)를 실제로 돌린 출력을 보여 준다.
- 계획에서 벗어난 것, 남은 작업, 새로 발견한 위험을 적는다.
- 다음 단계: `dev-review`.

## 사용 예시와 연결 스킬

> 이 계획대로 빈 검색 결과를 표시하는 기능을 구현하고 회귀 테스트를 돌려줘.

> 가계부 앱에 '이번 달 남은 예산' 계산을 넣어줘. 월말·윤년 같은 경계 상황 테스트부터 먼저 써줘.

- `dev-debug` — 테스트 실패 원인을 재현하고 좁힐 때
- `dev-review` — 완성한 변경을 명세와 정상 흐름에 대조할 때
