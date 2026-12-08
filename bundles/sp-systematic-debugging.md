<!-- 스킬 번들: sp-systematic-debugging | 원본: https://github.com/codersongpro/skill/tree/main/skills/sp-systematic-debugging -->
---
name: "sp-systematic-debugging"
description: "체계적디버깅: 추측으로 고치지 않고 재현·원인 추적·수정·재발 방지의 순서로 버그를 해결합니다. 한국어 요청 “체계적디버깅”, “체계적디버깅 스킬”에 적용합니다. 이런 말에도 씁니다: 버그 고쳐줘, 테스트가 실패해, 에러 나, 왜 안 되는지 모르겠어."
metadata:
  display-name: "체계적디버깅"
  category: "development"
  language: "ko"
  source-skill: "systematic-debugging"
  source-package: "superpowers"
  source-license: "MIT"
---

# 체계적디버깅

## 역할

추측으로 고치지 않고 재현·원인 추적·수정·재발 방지의 순서로 버그를 해결합니다.

이 스킬은 Jesse Vincent의 Superpowers `systematic-debugging`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `체계적디버깅`만 입력합니다.
- 자연어: “체계적디버깅 스킬을 적용해 주세요.”
- 선택형 화면: **체계적디버깅**를 선택합니다.
- 기술 식별자: `$sp-systematic-debugging`(Codex), `/sp-systematic-debugging`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 핵심 원칙

**수정하기 전에 반드시 근본 원인을 찾는다.** 증상만 고치는 것은 실패다.

**절차의 문구를 어기는 것은 디버깅의 정신을 어기는 것이다.**

## 철칙

```
근본 원인 조사 없이는 수정하지 않는다
```

1단계를 끝내지 않았으면 수정안을 내지 않는다.

## 언제 쓰는가

모든 기술 문제에 쓴다: 테스트 실패, 운영 중 버그, 예상과 다른 동작, 성능 문제, 빌드 실패, 연동 문제.

**특히 이럴 때 반드시 쓴다:**
- 시간에 쫓길 때 (급할수록 추측하고 싶어진다)
- "간단히 하나만 고치면 될 것 같을" 때
- 이미 여러 번 고쳐 봤을 때
- 직전 수정이 효과가 없었을 때
- 문제를 완전히 이해하지 못했을 때

**이럴 때도 건너뛰지 않는다:**
- 문제가 단순해 보일 때 (단순한 버그에도 원인이 있다)
- 서두를 때 (서두르면 반드시 다시 하게 된다)
- 관리자가 "지금 당장" 고치라고 할 때 (체계적인 쪽이 이리저리 시도하는 것보다 빠르다)

## 4단계

각 단계를 끝내야 다음 단계로 간다.

### 1단계: 근본 원인 조사

**어떤 수정이든 시도하기 전에:**

1. **오류 메시지를 꼼꼼히 읽는다**
   - 오류·경고를 건너뛰지 않는다. 정확한 해법이 들어 있는 경우가 많다.
   - 스택 트레이스를 끝까지 읽는다.
   - 줄 번호, 파일 경로, 오류 코드를 적어 둔다.

2. **안정적으로 재현한다**
   - 확실히 일으킬 수 있는가? 정확한 단계는? 매번 일어나는가?
   - 재현되지 않으면 데이터를 더 모은다. 추측하지 않는다.

3. **최근 변경을 확인한다**
   - 원인이 될 만한 변경은? git diff, 최근 커밋
   - 새 의존성, 설정 변경, 환경 차이

4. **여러 구성요소로 된 시스템에서는 증거를 모은다**

   **시스템이 여러 구성요소로 이어질 때(CI → 빌드 → 서명, API → 서비스 → DB) 수정안을 내기 전에 진단 장치를 넣는다:**
   ```
   구성요소 경계마다:
     - 들어오는 데이터를 기록
     - 나가는 데이터를 기록
     - 환경변수·설정이 전달되는지 확인
     - 각 계층의 상태 확인

   한 번 실행해 어디서 깨지는지 보여 주는 증거를 모은다
   그다음 증거를 분석해 고장 난 구성요소를 찾는다
   그다음 그 구성요소만 조사한다
   ```

   **예시 (다층 시스템):**
   ```bash
   # 1층: 워크플로
   echo "=== 워크플로에서 쓸 수 있는 시크릿: ==="
   echo "IDENTITY: ${IDENTITY:+SET}${IDENTITY:-UNSET}"

   # 2층: 빌드 스크립트
   echo "=== 빌드 스크립트의 환경변수: ==="
   env | grep IDENTITY || echo "IDENTITY not in environment"

   # 3층: 서명 스크립트
   echo "=== 키체인 상태: ==="
   security list-keychains
   security find-identity -v

   # 4층: 실제 서명
   codesign --sign "$IDENTITY" --verbose=4 "$APP"
   ```

   **이렇게 하면 드러난다:** 어느 층에서 실패하는지 (시크릿 → 워크플로 ✓, 워크플로 → 빌드 ✗)

5. **데이터 흐름을 거슬러 추적한다**

   **오류가 호출 스택 깊은 곳에서 날 때:**
   - 잘못된 값은 어디서 처음 생겼나?
   - 누가 이 잘못된 값으로 호출했나?
   - 출처를 찾을 때까지 계속 위로 거슬러 올라간다.
   - 증상이 아니라 출처에서 고친다.

### 2단계: 패턴 분석

**고치기 전에 패턴을 찾는다:**

1. **잘 동작하는 예를 찾는다** — 같은 코드베이스에서 비슷하게 동작하는 코드. 고장 난 것과 비슷한데 잘 되는 것은 무엇인가?
2. **참고 구현과 비교한다** — 어떤 패턴을 구현 중이라면 참고 구현을 **끝까지** 읽는다. 훑어보지 말고 한 줄씩 읽어 패턴을 완전히 이해한 뒤 적용한다.
3. **차이를 찾는다** — 동작하는 것과 고장 난 것의 차이를 아무리 작아도 모두 적는다. "그건 상관없겠지"라고 가정하지 않는다.
4. **의존 관계를 이해한다** — 어떤 다른 구성요소·설정·환경이 필요한가? 어떤 가정을 깔고 있는가?

### 3단계: 가설과 검증

**과학적 방법으로:**

1. **가설을 하나만 세운다** — "X가 근본 원인이라고 생각한다. 이유는 Y다"라고 분명히 적는다. 막연하지 않고 구체적으로.
2. **최소한으로 시험한다** — 가설을 시험하는 가장 작은 변경을 한다. 한 번에 변수 하나. 여러 개를 동시에 고치지 않는다.
3. **확인하고 나서 넘어간다** — 효과가 있으면 4단계로. 없으면 **새** 가설을 세운다. 그 위에 수정을 덧쌓지 않는다.
4. **모를 때는** — "X를 이해하지 못했다"고 말한다. 아는 척하지 않는다. 도움을 청하거나 더 조사한다.

### 4단계: 구현

**증상이 아니라 근본 원인을 고친다:**

1. **실패하는 테스트를 먼저 만든다** — 가장 단순한 재현. 가능하면 자동 테스트, 프레임워크가 없으면 일회용 스크립트. 고치기 전에 **반드시** 있어야 한다. 올바른 실패 테스트 작성은 `검증우선개발`(sp-test-driven-development) 스킬을 따른다.
2. **수정은 하나만** — 찾아낸 근본 원인만 다룬다. 한 번에 한 변경. "하는 김에" 개선하지 않고, 리팩터링을 끼워 넣지 않는다.
3. **수정을 확인한다** — 이제 테스트가 통과하는가? 다른 테스트가 깨지지 않았는가? 문제가 실제로 해결됐는가? 성공을 말하기 전에 `완료전검증`(sp-verification-before-completion) 스킬을 따른다.
4. **수정이 효과가 없으면** — 멈춘다. 지금까지 몇 번 고쳤는지 센다.
   - 3번 미만: 새 정보를 가지고 1단계로 돌아가 다시 분석한다.
   - **3번 이상: 멈추고 구조 자체를 의심한다 (아래 5번).**
   - 구조 논의 없이 4번째 수정을 시도하지 않는다.
5. **3번 이상 실패했으면 구조를 의심한다**

   **구조 문제를 가리키는 패턴:**
   - 고칠 때마다 다른 곳에서 새로운 공유 상태·결합·문제가 드러난다.
   - 고치려면 "대규모 리팩터링"이 필요하다.
   - 고칠 때마다 다른 곳에 새 증상이 생긴다.

   **멈추고 근본을 묻는다:**
   - 이 패턴이 근본적으로 타당한가?
   - "관성 때문에 그냥 붙들고 있는" 것은 아닌가?
   - 증상을 계속 고칠지, 구조를 바꿀지?

   **더 고치기 전에 사용자와 논의한다.** 이것은 가설이 틀린 것이 아니라 구조가 틀린 것이다.

## 위험 신호 — 멈추고 절차로 돌아간다

이런 생각이 들면:
- "일단 급한 대로 고치고 나중에 조사하자"
- "X를 바꿔 보고 되는지 보자"
- "여러 개 한꺼번에 바꾸고 테스트 돌리자"
- "테스트는 건너뛰고 직접 확인하자"
- "아마 X일 테니 그걸 고치자"
- "완전히 이해는 못 했지만 이러면 될지도"
- "패턴은 X라고 하지만 내 식으로 바꿔 적용하자"
- "주요 문제는 이렇습니다: [조사 없이 수정 목록 나열]"
- 데이터 흐름을 추적하기 전에 해법을 제안하는 것
- **"한 번만 더 고쳐 보자" (이미 2번 이상 시도했을 때)**
- **고칠 때마다 다른 곳에서 새 문제가 드러남**

**모두 같은 뜻이다: 멈추고 1단계로 돌아간다.** 3번 이상 실패했으면 구조를 의심한다(4단계 5번).

## 사용자가 보내는 "잘못하고 있다"는 신호

- "그게 안 일어나는 거예요?" — 확인 없이 가정했다.
- "그걸로 보여 줄 수 있어요?" — 증거 수집을 넣었어야 했다.
- "추측 그만하세요" — 이해 없이 수정안을 내고 있다.
- "깊이 생각해 보세요" — 증상이 아니라 근본을 물어야 한다.
- "막혔나요?"(답답해하며) — 지금 접근이 통하지 않는다.

**이런 말을 들으면:** 멈추고 1단계로 돌아간다.

## 흔한 자기합리화

| 핑계 | 실제 |
|---|---|
| "문제가 단순해서 절차가 필요 없다" | 단순한 문제에도 근본 원인이 있다. 단순한 버그에선 절차도 빨리 끝난다. |
| "긴급 상황이라 절차를 밟을 시간이 없다" | 체계적 디버깅이 추측·시행착오보다 **빠르다**. |
| "일단 이것부터 해 보고 조사하자" | 첫 수정이 패턴을 정한다. 처음부터 제대로 한다. |
| "수정이 되는 걸 확인하고 테스트를 쓰자" | 테스트 없는 수정은 유지되지 않는다. 테스트를 먼저 쓰면 증명된다. |
| "여러 개를 한꺼번에 고치면 시간이 절약된다" | 무엇이 효과였는지 가를 수 없고, 새 버그를 만든다. |
| "참고 자료가 너무 길어서 패턴만 내 식으로 쓰자" | 부분적 이해는 반드시 버그를 만든다. 끝까지 읽는다. |
| "문제가 보이니 바로 고치자" | 증상이 보이는 것 ≠ 근본 원인을 이해한 것. |
| "한 번만 더 고쳐 보자"(2번 이상 실패 후) | 3번 이상 실패 = 구조 문제. 다시 고치지 말고 패턴을 의심한다. |

## 한눈에 보기

| 단계 | 핵심 활동 | 완료 기준 |
|---|---|---|
| **1. 근본 원인** | 오류 읽기, 재현, 변경 확인, 증거 수집 | 무엇이, 왜 일어나는지 이해 |
| **2. 패턴** | 동작하는 예 찾기, 비교 | 차이 파악 |
| **3. 가설** | 가설 수립, 최소 시험 | 가설 확인 또는 새 가설 |
| **4. 구현** | 테스트 작성, 수정, 확인 | 버그 해결, 테스트 통과 |

## 조사 결과 "근본 원인이 없을" 때

체계적으로 조사했는데 문제가 정말 환경·타이밍·외부 요인 때문이라면:

1. 절차는 끝난 것이다.
2. 무엇을 조사했는지 기록한다.
3. 적절한 처리(재시도, 시간 제한, 오류 메시지)를 구현한다.
4. 다음 조사를 위해 모니터링·로그를 추가한다.

**단,** "근본 원인 없음"의 95%는 조사가 덜 된 경우다.

## 보조 기법

원문 저장소에는 `root-cause-tracing.md`(호출 스택을 거슬러 원래 발생 지점 찾기), `defense-in-depth.md`(원인을 찾은 뒤 여러 계층에 검증 추가), `condition-based-waiting.md`(임의 대기 시간 대신 조건 확인 반복) 문서가 있다. 이 저장소에는 포함하지 않았다. 필요한 내용은 위 1단계 5번과 4단계에 요약되어 있다.

## 환경 차이

- 명령을 실행할 수 없는 채팅 환경이면, 사용자에게 실행할 명령과 확인할 출력을 정확히 알려 주고 결과를 받아 다음 단계로 간다. 받은 결과 없이 "해결됐다"고 말하지 않는다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "체계적디버깅"
  short_description: "추측으로 고치지 않고 재현·원인 추적·수정·재발 방지의 순서로 버그를 해결합니다. 간편 호출어: 체계적디버깅."
  default_prompt: "체계적디버깅 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: systematic-debugging
description: Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes
---

# Systematic Debugging

## Overview

**Core principle:** ALWAYS find root cause before attempting fixes. Symptom fixes are failure.

**Violating the letter of this process is violating the spirit of debugging.**

## The Iron Law

```
NO FIXES WITHOUT ROOT CAUSE INVESTIGATION FIRST
```

If you haven't completed Phase 1, you cannot propose fixes.

## When to Use

Use for ANY technical issue:
- Test failures
- Bugs in production
- Unexpected behavior
- Performance problems
- Build failures
- Integration issues

**Use this ESPECIALLY when:**
- Under time pressure (emergencies make guessing tempting)
- "Just one quick fix" seems obvious
- You've already tried multiple fixes
- Previous fix didn't work
- You don't fully understand the issue

**Don't skip when:**
- Issue seems simple (simple bugs have root causes too)
- You're in a hurry (rushing guarantees rework)
- Manager wants it fixed NOW (systematic is faster than thrashing)

## The Four Phases

You MUST complete each phase before proceeding to the next.

### Phase 1: Root Cause Investigation

**BEFORE attempting ANY fix:**

1. **Read Error Messages Carefully**
   - Don't skip past errors or warnings
   - They often contain the exact solution
   - Read stack traces completely
   - Note line numbers, file paths, error codes

2. **Reproduce Consistently**
   - Can you trigger it reliably?
   - What are the exact steps?
   - Does it happen every time?
   - If not reproducible → gather more data, don't guess

3. **Check Recent Changes**
   - What changed that could cause this?
   - Git diff, recent commits
   - New dependencies, config changes
   - Environmental differences

4. **Gather Evidence in Multi-Component Systems**

   **WHEN system has multiple components (CI → build → signing, API → service → database):**

   **BEFORE proposing fixes, add diagnostic instrumentation:**
   ```
   For EACH component boundary:
     - Log what data enters component
     - Log what data exits component
     - Verify environment/config propagation
     - Check state at each layer

   Run once to gather evidence showing WHERE it breaks
   THEN analyze evidence to identify failing component
   THEN investigate that specific component
   ```

   **Example (multi-layer system):**
   ```bash
   # Layer 1: Workflow
   echo "=== Secrets available in workflow: ==="
   echo "IDENTITY: ${IDENTITY:+SET}${IDENTITY:-UNSET}"

   # Layer 2: Build script
   echo "=== Env vars in build script: ==="
   env | grep IDENTITY || echo "IDENTITY not in environment"

   # Layer 3: Signing script
   echo "=== Keychain state: ==="
   security list-keychains
   security find-identity -v

   # Layer 4: Actual signing
   codesign --sign "$IDENTITY" --verbose=4 "$APP"
   ```

   **This reveals:** Which layer fails (secrets → workflow ✓, workflow → build ✗)

5. **Trace Data Flow**

   **WHEN error is deep in call stack:**

   See `root-cause-tracing.md` in this directory for the complete backward tracing technique.

   **Quick version:**
   - Where does bad value originate?
   - What called this with bad value?
   - Keep tracing up until you find the source
   - Fix at source, not at symptom

### Phase 2: Pattern Analysis

**Find the pattern before fixing:**

1. **Find Working Examples**
   - Locate similar working code in same codebase
   - What works that's similar to what's broken?

2. **Compare Against References**
   - If implementing pattern, read reference implementation COMPLETELY
   - Don't skim - read every line
   - Understand the pattern fully before applying

3. **Identify Differences**
   - What's different between working and broken?
   - List every difference, however small
   - Don't assume "that can't matter"

4. **Understand Dependencies**
   - What other components does this need?
   - What settings, config, environment?
   - What assumptions does it make?

### Phase 3: Hypothesis and Testing

**Scientific method:**

1. **Form Single Hypothesis**
   - State clearly: "I think X is the root cause because Y"
   - Write it down
   - Be specific, not vague

2. **Test Minimally**
   - Make the SMALLEST possible change to test hypothesis
   - One variable at a time
   - Don't fix multiple things at once

3. **Verify Before Continuing**
   - Did it work? Yes → Phase 4
   - Didn't work? Form NEW hypothesis
   - DON'T add more fixes on top

4. **When You Don't Know**
   - Say "I don't understand X"
   - Don't pretend to know
   - Ask for help
   - Research more

### Phase 4: Implementation

**Fix the root cause, not the symptom:**

1. **Create Failing Test Case**
   - Simplest possible reproduction
   - Automated test if possible
   - One-off test script if no framework
   - MUST have before fixing
   - Use the `superpowers:test-driven-development` skill for writing proper failing tests

2. **Implement Single Fix**
   - Address the root cause identified
   - ONE change at a time
   - No "while I'm here" improvements
   - No bundled refactoring

3. **Verify Fix**
   - Test passes now?
   - No other tests broken?
   - Issue actually resolved?
   - Use the `superpowers:verification-before-completion` skill before claiming success

4. **If Fix Doesn't Work**
   - STOP
   - Count: How many fixes have you tried?
   - If < 3: Return to Phase 1, re-analyze with new information
   - **If ≥ 3: STOP and question the architecture (step 5 below)**
   - DON'T attempt Fix #4 without architectural discussion

5. **If 3+ Fixes Failed: Question Architecture**

   **Pattern indicating architectural problem:**
   - Each fix reveals new shared state/coupling/problem in different place
   - Fixes require "massive refactoring" to implement
   - Each fix creates new symptoms elsewhere

   **STOP and question fundamentals:**
   - Is this pattern fundamentally sound?
   - Are we "sticking with it through sheer inertia"?
   - Should we refactor architecture vs. continue fixing symptoms?

   **Discuss with your human partner before attempting more fixes**

   This is NOT a failed hypothesis - this is a wrong architecture.

## Red Flags - STOP and Follow Process

If you catch yourself thinking:
- "Quick fix for now, investigate later"
- "Just try changing X and see if it works"
- "Add multiple changes, run tests"
- "Skip the test, I'll manually verify"
- "It's probably X, let me fix that"
- "I don't fully understand but this might work"
- "Pattern says X but I'll adapt it differently"
- "Here are the main problems: [lists fixes without investigation]"
- Proposing solutions before tracing data flow
- **"One more fix attempt" (when already tried 2+)**
- **Each fix reveals new problem in different place**

**ALL of these mean: STOP. Return to Phase 1.**

**If 3+ fixes failed:** Question the architecture (see Phase 4.5)

## your human partner's Signals You're Doing It Wrong

**Watch for these redirections:**
- "Is that not happening?" - You assumed without verifying
- "Will it show us...?" - You should have added evidence gathering
- "Stop guessing" - You're proposing fixes without understanding
- "Ultra-think this" - Question fundamentals, not just symptoms
- "We're stuck?" (frustrated) - Your approach isn't working

**When you see these:** STOP. Return to Phase 1.

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Issue is simple, don't need process" | Simple issues have root causes too. Process is fast for simple bugs. |
| "Emergency, no time for process" | Systematic debugging is FASTER than guess-and-check thrashing. |
| "Just try this first, then investigate" | First fix sets the pattern. Do it right from the start. |
| "I'll write test after confirming fix works" | Untested fixes don't stick. Test first proves it. |
| "Multiple fixes at once saves time" | Can't isolate what worked. Causes new bugs. |
| "Reference too long, I'll adapt the pattern" | Partial understanding guarantees bugs. Read it completely. |
| "I see the problem, let me fix it" | Seeing symptoms ≠ understanding root cause. |
| "One more fix attempt" (after 2+ failures) | 3+ failures = architectural problem. Question pattern, don't fix again. |

## Quick Reference

| Phase | Key Activities | Success Criteria |
|-------|---------------|------------------|
| **1. Root Cause** | Read errors, reproduce, check changes, gather evidence | Understand WHAT and WHY |
| **2. Pattern** | Find working examples, compare | Identify differences |
| **3. Hypothesis** | Form theory, test minimally | Confirmed or new hypothesis |
| **4. Implementation** | Create test, fix, verify | Bug resolved, tests pass |

## When Process Reveals "No Root Cause"

If systematic investigation reveals issue is truly environmental, timing-dependent, or external:

1. You've completed the process
2. Document what you investigated
3. Implement appropriate handling (retry, timeout, error message)
4. Add monitoring/logging for future investigation

**But:** 95% of "no root cause" cases are incomplete investigation.

## Supporting Techniques

These techniques are part of systematic debugging and available in this directory:

- **`root-cause-tracing.md`** - Trace bugs backward through call stack to find original trigger
- **`defense-in-depth.md`** - Add validation at multiple layers after finding root cause
- **`condition-based-waiting.md`** - Replace arbitrary timeouts with condition polling


---

# 저작권 및 이용 약관: sp-systematic-debugging

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.

이 스킬은 obra/superpowers 의 저작물을 포함·재구성했으며, 해당 부분에는 아래 라이선스가 적용됩니다.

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
