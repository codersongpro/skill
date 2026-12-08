# 스킬 호출 평가 보고서 (2026-12-08)

이 기록은 62개 스킬로 평가한 시점의 역사적 결과다. 이후 65개 활성 스킬, 선택적 지침 로딩과 실행 오류 분류를 추가했다. 현재 버전의 모델 호출률, 토큰 절감, 산출물 품질을 평가한 결과는 이 표에 포함되어 있지 않다.

## 결론

- 비슷한 스킬을 단계형 워크플로로 합쳐 **103개 → 62개**로 줄였다.
- 같은 문장 206개로 다시 재 보니 **맞는 기능이 불린 비율 72% → 83%**, **스킬을 아예 안 부른 경우 54 → 30건**이었다.
- 스킬이 필요 없는 문장 12개에서는 전후 모두 스킬을 부르지 않았다(12/12).
- 남은 큰 문제는 설명이 아니라 **환경**이다. claude.ai 계정에 동기화된 옛 스킬 사본이 새 스킬과 경쟁한다.

## 결과 (Claude Code 헤드리스, Sonnet, 문장마다 새 세션 1턴)

| 시점 | 스킬 수 | 양성 적중 | 이 저장소 플러그인으로 적중 | 스킬 안 부름 | (그중 다른 도구 먼저) | 다른 스킬 | 음성 정확 | 비용 |
|---|---:|---|---|---:|---:|---:|---|---|
| 병합 전 | 103 | 148/206 (72%) | 133/206 (65%) | 54 | 20 | 4 | 12/12 | $14.00 |
| 병합 후 | 62 | 170/206 (83%) | 127/206 (62%) | 30 | 13 | 6 | 12/12 | $15.80 |

- 채점 기준은 같다. 병합 전 정답도 `scripts/merge_map.py`로 지금 이름에 맞췄다.
- 병합 전 결과는 문장별 원자료 파일이 실수로 덮어써졌다. 위 합계는 덮어쓰기 전 채점 출력을 옮긴 것이다. 평가기는 이제 기존 결과를 덮어쓰지 않는다.
- Haiku로도 한 번 돌렸다(`results/haiku-before.jsonl`, 1회 $0.004). Haiku는 대부분 스킬 없이 바로 답해 측정 도구로 쓰지 않았다.

## 해석

1. **"안 부름"이 주된 실패였다.** 병합 전 실패 58건 중 54건은 다른 스킬로 간 것이 아니라 스킬을 아예 안 부른 경우였다. 모델이 스스로 할 수 있다고 본 일(학부모 문자, 문체 다듬기)에서 특히 그랬다.
2. **합친 뒤 줄었다.** 설명 맨 앞에 하는 일, 이어서 실제 사용자 말 예시, 그다음 "호출어가 없어도 이 요청이면 쓴다"를 두는 형식으로 통일했다. 그 뒤 안 부름이 24건 줄었다.
3. **옛 사본이 경쟁한다.** 병합 후 적중 170건 중 43건은 이 저장소의 새 스킬이 아니었다. claude.ai 계정에 남아 있던 옛 스킬(`anthropic-skills:dev-handoff` 등)이 불렸다. 그래서 "플러그인으로 적중"은 오히려 3%p 내려갔다. 실제 사용자 환경에서도 똑같이 생긴다.
4. **남은 안 부름 30건 중 13건은 측정 한계다.** "이 보고서", "첨부한 문서" 같은 문장에서 모델이 빈 폴더부터 Bash로 찾았다. 1턴만 보는 평가에서는 실패로 잡힌다.

## 바로 할 일

1. **claude.ai에 올려 둔 옛 스킬을 지우고 새 묶음으로 바꾼다.** 설정 → 기능 → 스킬에서 지운다. 대상은 `dev-*`·`sp-*` 개별 스킬과 이번에 합쳐진 11개다. 그 뒤 `songpro-all.zip`(또는 필요한 묶음)을 올린다. 이렇게 해야 Claude Code에도 같은 목록이 동기화된다.
2. **다음 평가는 실제 문장으로 한다.** 최근 대화에서 스킬을 썼거나 썼어야 했던 요청 50개를 가명 처리해 `cases.csv`에 더한다. 지금 문장은 스킬을 만든 쪽이 써서 낙관적으로 나올 수 있다.
3. **문장별로 정답이 갈리는 곳만 다시 본다.** "리뷰 받기 전 정리"가 개발마무리로 가는 경계는 이번에 설명을 고쳤다(재평가 전). 스킬 만들기 요청은 Anthropic 기본 `skill-creator`로 갔는데, 정상 동작으로 본다.

## 병합 내역

| 지금 스킬 | 합쳐진 스킬 |
|---|---|
| `dev-flow` 개발길잡이 | dev-ask-matt, sp-using-superpowers, dev-setup-matt-pocock-skills, dev-triage, dev-wait-what |
| `dev-shape` 아이디어검토 | sp-brainstorming, dev-grill-me, dev-grilling, dev-grill-with-docs, dev-domain-modeling, dev-prototype |
| `prd` 명세 | dev-to-spec |
| `dev-plan` 구현계획 | dev-codebase-design, dev-wayfinder, sp-writing-plans, dev-to-tickets, dev-improve-codebase-architecture |
| `dev-build` 구현 | dev-implement, sp-executing-plans, dev-tdd, sp-test-driven-development, sp-subagent-driven-development, sp-dispatching-parallel-agents, sp-using-git-worktrees, karpathy-guidelines |
| `dev-debug` 디버깅 | dev-diagnosing-bugs, sp-systematic-debugging |
| `dev-review` 코드검토 | dev-code-review, sp-requesting-code-review, sp-receiving-code-review, sp-verification-before-completion |
| `dev-ship` 개발마무리 | sp-finishing-a-development-branch, dev-resolving-merge-conflicts, dev-handoff |
| `dev-agent-docs` 에이전트문서 | dev-writing-for-agents, sp-writing-skills |
| `component-builder` | dev-wizard |
| `questionnaire` 질문지제작 | dev-to-questionnaire |
| `lesson-design` 수업설계 | redesign-lesson, dev-teach |
| `songpro-munche` 문체 | humanize-korean |
| `songpro-hakbumo` 학부모 | convert-school-notice |
| `songpro-gyehoek` 계획서 | draft-school-plan |
| `songpro-haksaengbu` 학생부 | write-student-observations |
| `songpro-sangdam` 상담 | prepare-parent-meeting |
| `performance-assessment` 평가 | review-assessment-items |
| `build-work-checklist` 업무정리 | extract-official-tasks |
| `plan-trip` 여행 | plan-booking, build-packing-list |
| `decide-purchase` 구매판단 | compare-total-prices |
| `portfolio-check` 포트폴리오 | etf-overlap |

합쳐진 스킬의 본문과 영어 원문은 `skills/<지금 스킬>/references/<옛 이름>/`에 그대로 두었다. 옛 호출어도 새 스킬의 설명과 카탈로그에 남겨 계속 통한다.
