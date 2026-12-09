<!-- 스킬 번들: sp-verification-before-completion | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-review/references/sp-verification-before-completion/guide.md -->
---
name: "sp-verification-before-completion"
description: "완료전검증: 완료 선언 전에 실제 명령·결과·변경 내용을 확인해 근거 있는 마무리를 합니다. 한국어 요청 “완료전검증”, “완료전검증 스킬”에 적용합니다. 이런 말에도 씁니다: 다 됐어? 확인해줘, 완료 전에 검증, 진짜 되는지 테스트."
metadata:
  display-name: "완료전검증"
  category: "development"
  language: "ko"
  source-skill: "verification-before-completion"
  source-package: "superpowers"
  source-license: "MIT"
---

# 완료전검증

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-verification-before-completion#skills)

## 역할

완료 선언 전에 실제 명령·결과·변경 내용을 확인해 근거 있는 마무리를 합니다.

이 스킬은 Jesse Vincent의 Superpowers `verification-before-completion`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `완료전검증`만 입력합니다.
- 자연어: “완료전검증 스킬을 적용해 주세요.”
- 선택형 화면: **완료전검증**를 선택합니다.
- 기술 식별자: `$sp-verification-before-completion`(Codex), `/sp-verification-before-completion`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 개요

**핵심 원칙:** 주장보다 증거가 먼저다. 언제나.

**이 규칙의 문구를 어기는 것은 이 규칙의 정신을 어기는 것이다.**

## 철칙

```
새로 확인한 증거 없이 완료를 주장하지 않는다
```

이번 답변에서 확인 명령을 실행하지 않았다면, 통과했다고 말할 수 없다.

## 관문 절차

```
어떤 상태를 주장하거나 만족을 표현하기 전에:

1. 찾기: 이 주장을 증명하는 명령은 무엇인가?
2. 실행: 그 명령을 처음부터 끝까지 새로 실행한다
3. 읽기: 출력 전체를 읽고, 종료 코드를 보고, 실패 수를 센다
4. 대조: 출력이 주장을 뒷받침하는가?
   - 아니면: 실제 상태를 증거와 함께 말한다
   - 그렇다면: 주장을 증거와 함께 말한다
5. 그때서야: 주장한다

한 단계라도 건너뛰면 확인이 아니라 거짓말이다
```

## 흔한 실패

| 주장 | 필요한 것 | 충분하지 않은 것 |
|---|---|---|
| 테스트 통과 | 테스트 명령 출력: 실패 0 | 이전 실행 결과, "통과할 것이다" |
| 린터 깨끗함 | 린터 출력: 오류 0 | 일부만 확인, 미루어 짐작 |
| 빌드 성공 | 빌드 명령: 종료 코드 0 | 린터 통과, 로그가 괜찮아 보임 |
| 버그 수정됨 | 원래 증상을 시험: 통과 | 코드를 바꿨으니 고쳐졌으리라 가정 |
| 회귀 테스트가 작동함 | 빨강-초록 순환을 확인 | 테스트가 한 번 통과함 |
| 에이전트가 완료함 | 버전 관리 diff에 변경이 보임 | 에이전트가 "성공"이라고 보고 |
| 요구사항 충족 | 한 줄씩 점검표로 확인 | 테스트 통과 |

## 위험 신호 - 멈춘다

- "~일 것이다", "아마", "~인 것 같다"를 쓰고 있다
- 확인 전에 만족을 표현한다 ("좋습니다!", "완벽합니다!", "끝났습니다!" 등)
- 확인 없이 커밋·푸시·PR을 하려 한다
- 에이전트의 성공 보고를 그대로 믿는다
- 일부만 확인하고 끝낸다
- "이번 한 번만"이라고 생각한다
- 지쳐서 빨리 끝내고 싶다
- **확인을 실행하지 않고 성공을 암시하는 어떤 표현이든**

## 합리화 막기

| 핑계 | 실제 |
|---|---|
| "이제 될 거다" | 확인을 실행한다 |
| "자신 있다" | 자신감 ≠ 증거 |
| "이번 한 번만" | 예외 없음 |
| "린터가 통과했다" | 린터 ≠ 컴파일러 |
| "에이전트가 성공이라고 했다" | 따로 확인한다 |
| "피곤하다" | 피로는 핑계가 아니다 |
| "일부 확인이면 충분하다" | 일부는 아무것도 증명하지 못한다 |
| "표현이 다르니 규칙이 적용 안 된다" | 문구보다 정신 |

## 핵심 패턴

**테스트:**
```
✅ [테스트 명령 실행] [확인: 34/34 통과] "모든 테스트가 통과합니다"
❌ "이제 통과할 겁니다" / "맞아 보입니다"
```

**회귀 테스트 (TDD 빨강-초록):**
```
✅ 작성 → 실행(통과) → 수정을 되돌림 → 실행(반드시 실패) → 복원 → 실행(통과)
❌ "회귀 테스트를 작성했습니다" (빨강-초록 확인 없이)
```

**빌드:**
```
✅ [빌드 실행] [확인: 종료 코드 0] "빌드가 통과합니다"
❌ "린터가 통과했습니다" (린터는 컴파일을 확인하지 않는다)
```

**요구사항:**
```
✅ 계획을 다시 읽음 → 점검표 작성 → 항목마다 확인 → 빠진 것 또는 완료를 보고
❌ "테스트 통과, 이 단계 완료"
```

**에이전트에게 맡긴 일:**
```
✅ 에이전트가 성공 보고 → 버전 관리 diff 확인 → 변경 내용 확인 → 실제 상태 보고
❌ 에이전트 보고를 그대로 믿음
```

## 언제 적용하는가

**다음 행동 전에는 언제나:**
- 성공·완료를 주장하는 모든 표현
- 만족을 나타내는 모든 표현
- 작업 상태에 대한 모든 긍정적 진술
- 커밋, PR 생성, 작업 완료 처리
- 다음 작업으로 넘어가기
- 에이전트에게 일 맡기기

**적용 범위:**
- 정확히 그 문구
- 바꿔 말한 표현과 비슷한 말
- 성공을 암시하는 말
- 완료나 정확성을 시사하는 모든 의사소통

## 환경 차이

- 명령을 실행할 수 없는 환경에서는 "확인하지 못했다"고 분명히 적고, 사용자가 실행할 확인 명령과 기대 출력을 함께 준다. 확인하지 않은 것을 완료라고 부르지 않는다.
- 문서·계획서처럼 코드가 아닌 결과물도 같다. 요구사항을 한 줄씩 대조한 점검표를 보여 준 뒤에 완료라고 말한다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "완료전검증"
  short_description: "완료 선언 전에 실제 명령·결과·변경 내용을 확인해 근거 있는 마무리를 합니다. 간편 호출어: 완료전검증."
  default_prompt: "완료전검증 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: verification-before-completion
description: Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
---

# Verification Before Completion

## Overview

**Core principle:** Evidence before claims, always.

**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law

```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```

If you haven't run the verification command in this message, you cannot claim it passes.

## The Gate Function

```
BEFORE claiming any status or expressing satisfaction:

1. IDENTIFY: What command proves this claim?
2. RUN: Execute the FULL command (fresh, complete)
3. READ: Full output, check exit code, count failures
4. VERIFY: Does output confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence
5. ONLY THEN: Make the claim

Skip any step = lying, not verifying
```

## Common Failures

| Claim | Requires | Not Sufficient |
|-------|----------|----------------|
| Tests pass | Test command output: 0 failures | Previous run, "should pass" |
| Linter clean | Linter output: 0 errors | Partial check, extrapolation |
| Build succeeds | Build command: exit 0 | Linter passing, logs look good |
| Bug fixed | Test original symptom: passes | Code changed, assumed fixed |
| Regression test works | Red-green cycle verified | Test passes once |
| Agent completed | VCS diff shows changes | Agent reports "success" |
| Requirements met | Line-by-line checklist | Tests passing |

## Red Flags - STOP

- Using "should", "probably", "seems to"
- Expressing satisfaction before verification ("Great!", "Perfect!", "Done!", etc.)
- About to commit/push/PR without verification
- Trusting agent success reports
- Relying on partial verification
- Thinking "just this once"
- Tired and wanting work over
- **ANY wording implying success without having run verification**

## Rationalization Prevention

| Excuse | Reality |
|--------|---------|
| "Should work now" | RUN the verification |
| "I'm confident" | Confidence ≠ evidence |
| "Just this once" | No exceptions |
| "Linter passed" | Linter ≠ compiler |
| "Agent said success" | Verify independently |
| "I'm tired" | Exhaustion ≠ excuse |
| "Partial check is enough" | Partial proves nothing |
| "Different words so rule doesn't apply" | Spirit over letter |

## Key Patterns

**Tests:**
```
✅ [Run test command] [See: 34/34 pass] "All tests pass"
❌ "Should pass now" / "Looks correct"
```

**Regression tests (TDD Red-Green):**
```
✅ Write → Run (pass) → Revert fix → Run (MUST FAIL) → Restore → Run (pass)
❌ "I've written a regression test" (without red-green verification)
```

**Build:**
```
✅ [Run build] [See: exit 0] "Build passes"
❌ "Linter passed" (linter doesn't check compilation)
```

**Requirements:**
```
✅ Re-read plan → Create checklist → Verify each → Report gaps or completion
❌ "Tests pass, phase complete"
```

**Agent delegation:**
```
✅ Agent reports success → Check VCS diff → Verify changes → Report actual state
❌ Trust agent report
```

## When To Apply

**ALWAYS before:**
- ANY variation of success/completion claims
- ANY expression of satisfaction
- ANY positive statement about work state
- Committing, PR creation, task completion
- Moving to next task
- Delegating to agents

**Rule applies to:**
- Exact phrases
- Paraphrases and synonyms
- Implications of success
- ANY communication suggesting completion/correctness


---

# 저작권 및 이용 약관: sp-verification-before-completion

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

obra/superpowers에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
