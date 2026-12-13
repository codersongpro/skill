---
name: "dev-review"
description: "코드검토: 변경 코드를 명세 충족과 품질 두 축으로 검토하고, 받은 리뷰 의견을 근거로 따져 반영하고, 완료를 말하기 전에 실제 명령 결과로 검증한다. '코드 리뷰해줘', 'PR 검토', '리뷰 의견 반영해줘', '코멘트 처리', '리뷰 받기 전에 변경사항 정리', '리뷰 요청 준비', '다 됐어? 확인해줘', '정말 완료됐어?' 요청이면 호출어가 없어도 이 스킬을 쓴다. 호출어: 코드검토, 코드리뷰요청, 리뷰반영, 완료전검증."
metadata:
  display-name: "코드검토"
  category: "development"
  language: "ko"
  source-skills: "dev-code-review, sp-requesting-code-review, sp-receiving-code-review, sp-verification-before-completion"
  source-license: "MIT (THIRD_PARTY_NOTICES.md)"
---

# 코드검토 (개발 5단계)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-review#skills)

## 모드 고르기

| 상황 | 모드 | 상세 |
|---|---|---|
| 변경을 검토해 달라 | **검토하기** | `references/dev-code-review/guide.md` |
| 남에게 리뷰 받기 전 | **요청 준비** | `references/sp-requesting-code-review/guide.md` |
| 받은 리뷰 의견 처리 | **반영하기** | `references/sp-receiving-code-review/guide.md` |
| "다 됐다"고 말하기 전 | **완료 검증** (모든 모드의 마지막에도 실행) | `references/sp-verification-before-completion/guide.md` |

## 검토하기

1. 기준을 먼저 읽는다: `docs/spec.md`·`docs/plan.md`·이슈. 없으면 사용자에게 완료 기준 한 줄을 받는다.
2. 변경 전체를 읽는다 (`git diff <base>...HEAD`). 바뀐 함수의 호출부도 본다.
3. **축 1 명세:** 완료 기준마다 충족/부분/누락과 근거 위치.
4. **축 2 품질:** 정확성 버그 → 보안·개인정보 → 테스트 빈틈 → 읽기 쉬움 순. 취향 문제는 "선택"으로 분리.
5. 의견마다 `파일:줄`, 문제, 실제로 어떤 입력에서 틀리는지, 수정안을 적는다. 근거 없는 의견은 쓰지 않는다.

## 반영하기

의견을 그대로 따르지 않는다. 각 의견을 코드로 확인해 **타당/부분 타당/반대(근거 제시)/질문** 중 하나로 분류하고, 타당한 것부터 고친 뒤 테스트를 다시 돌린다. 반대 의견은 정중하게 근거와 함께 답한다.

## 완료 검증 (항상 마지막)

- "될 것이다", "아마"로 완료를 말하지 않는다. 검증 명령을 **지금 실행한 출력**만 근거로 쓴다.
- 확인: 테스트 전체, 빌드·린트, 요청한 동작의 직접 확인(실행·화면), `git status`로 의도하지 않은 파일 없음.
- 확인하지 못한 항목은 "미확인"으로 적는다.

## 보고 형식

```
결론: 병합 가능 / 수정 후 가능 / 다시 설계 필요
명세: ✅ … ⚠️ … ❌ …
반드시 고칠 것: 1) 파일:줄 — 문제 — 수정안
고치면 좋을 것: …
검증 근거: <명령> → <결과 요약>
```

다음 단계: `dev-ship`.

## 사용 예시와 연결 스킬

> 이 PR이 요청대로 동작하는지 검토해줘. 문제가 생길 수 있는 경우와 판단 근거도 알려줘.

> AI가 짜 준 코드를 그대로 붙였는데 불안해. 내가 이해 못 한 부분과 위험한 부분을 짚어줘.

- `songpro-boan` — 비밀값 노출이나 개인정보·권한 처리가 검토에 포함될 때
- `dev-ship` — 검토와 수정이 끝나 병합 준비나 인수인계가 필요할 때
