---
name: "dev-plan"
description: "구현계획: 코드를 바꾸기 전에 구조·경계·데이터 흐름을 설계하고, 파일별 작업과 검증 방법이 있는 실행 계획과 작은 티켓으로 나눈다. 기존 코드의 구조 문제 진단과 단계적 리팩터링 계획도 한다. '설계해줘', '구현 계획 써줘', '이슈로 쪼개줘', '리팩터링 어디부터', '모듈 어떻게 나눠' 요청이면 호출어가 없어도 이 스킬을 쓴다. 호출어: 구현계획, 코드베이스설계, 구현계획지도, 개발티켓분할, 코드구조개선."
metadata:
  display-name: "구현계획"
  category: "development"
  language: "ko"
  source-skills: "dev-codebase-design, dev-wayfinder, sp-writing-plans, dev-to-tickets, dev-improve-codebase-architecture"
  source-license: "MIT (THIRD_PARTY_NOTICES.md)"
---

# 구현계획 (개발 3단계)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-plan#skills)

명세(`docs/spec.md`, PRD)나 결정 기록을 받아, 다른 사람이나 에이전트가 그대로 따라 구현할 수 있는 계획을 만든다.

## 절차

1. **현재 지도:** 관련 코드를 직접 읽는다. 진입점, 바뀔 모듈, 데이터 흐름, 기존 테스트 위치를 5~10줄로 적는다. 추측한 부분은 "미확인"으로 표시.
2. **설계 (필요할 때만):** 새 모듈·경계가 생기면 대안 2개를 비교하고 하나를 고른다. 기준: 바뀌는 곳이 한 군데에 모이는가, 테스트하기 쉬운가, 되돌리기 쉬운가. 자세히: `references/dev-codebase-design/guide.md`
3. **작업 쪼개기:** 각 작업은 한 번에 검증 가능한 크기(대략 30분~2시간)로. 작업마다 바꿀 파일, 먼저 쓸 테스트, 완료 확인 명령을 적는다. 자세히: `references/sp-writing-plans/guide.md`
4. **순서:** 위험이 큰 것·다른 작업을 막는 것을 앞에. 병렬 가능한 작업에 표시.
5. **확인:** 계획을 사용자에게 보여 주고 승인을 받은 뒤 `dev-build`로 넘긴다.

## 남기는 결과 (`docs/plan.md`)

```
# 구현 계획 — <기능> (<날짜>)
근거: docs/spec.md (또는 결정 기록)
현재 구조: …
목표 구조: …   (설계 결정과 이유)
## 작업
- [ ] T1 <제목> — 파일: a.py, test_a.py — 테스트 먼저: <행동> — 확인: `pytest -k a`
- [ ] T2 … (병렬 가능)
## 검증
전체 확인 명령: … / 수동 확인: …
## 위험과 되돌리기
…
```

## 함께 들어 있는 모드

- **티켓 분할:** 작업을 이슈 트래커용 티켓(제목·배경·완료 기준·의존)으로 바꾼다. `references/dev-to-tickets/guide.md`
- **한 장 지도:** 큰 변경 전 현재/목적지/결정/검증을 한 장으로. `references/dev-wayfinder/guide.md`
- **구조 개선 진단:** 기존 코드의 결합·중복·경계 문제를 근거(파일·줄)와 함께 찾고, 동작을 바꾸지 않는 단계별 리팩터링 계획을 만든다. `references/dev-improve-codebase-architecture/guide.md`

영어 원문은 각 폴더의 `original-en.md`.

## 규칙

- 명세에 없는 기능을 계획에 넣지 않는다. 필요해 보이면 "제안"으로 따로 적는다.
- 확인 명령이 없는 작업은 계획에 넣지 않는다.
- 계획이 10개 작업을 넘으면 마일스톤으로 나누고 첫 마일스톤만 자세히 쓴다.

## 사용 예시와 연결 스킬

> 승인한 명세를 기준으로 이 저장소의 변경 위치와 테스트 순서를 정리해줘.

> 주말에 만든 개인 블로그에 다크 모드를 넣고 싶어. 어느 파일을 어떤 순서로 고칠지 계획해줘.

- `dev-research` — 구현 전에 라이브러리나 API 선택을 확인할 때
- `dev-build` — 계획에 따라 구현하고 테스트할 때
