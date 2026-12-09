<!-- 스킬 번들: sp-test-driven-development | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-build/references/sp-test-driven-development/guide.md -->
---
name: "sp-test-driven-development"
description: "검증우선개발: 실패하는 테스트를 먼저 만든 뒤 최소 구현과 정리를 반복하는 개발 방식을 적용합니다. 한국어 요청 “검증우선개발”, “검증우선개발 스킬”에 적용합니다. 이런 말에도 씁니다: 테스트 먼저, 기능 추가 전에 테스트, TDD."
metadata:
  display-name: "검증우선개발"
  category: "development"
  language: "ko"
  source-skill: "test-driven-development"
  source-package: "superpowers"
  source-license: "MIT"
---

# 검증우선개발

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-test-driven-development#skills)

## 역할

실패하는 테스트를 먼저 만든 뒤 최소 구현과 정리를 반복하는 개발 방식을 적용합니다.

이 스킬은 Jesse Vincent의 Superpowers `test-driven-development`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `검증우선개발`만 입력합니다.
- 자연어: “검증우선개발 스킬을 적용해 주세요.”
- 선택형 화면: **검증우선개발**를 선택합니다.
- 기술 식별자: `$sp-test-driven-development`(Codex), `/sp-test-driven-development`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 개요

테스트를 먼저 쓴다. 실패하는 것을 눈으로 본다. 통과할 만큼만 코드를 쓴다.

**핵심 원칙:** 테스트가 실패하는 것을 보지 않았다면, 그 테스트가 제대로 된 것을 검사하는지 알 수 없다.

**규칙의 문구를 어기는 것은 규칙의 정신을 어기는 것이다.**

## 언제 쓰는가

**항상:**
- 새 기능
- 버그 수정
- 리팩터링
- 동작 변경

**예외 (사용자에게 먼저 묻는다):**
- 버릴 프로토타입
- 자동 생성 코드
- 설정 파일

"이번 한 번만 TDD 건너뛰자"는 생각이 들면 멈춘다. 그것은 합리화다.

## 철칙

```
실패하는 테스트 없이 제품 코드를 쓰지 않는다
```

테스트보다 코드를 먼저 썼다면? 지운다. 처음부터 다시 한다.

**예외 없음:**
- "참고용"으로 남겨 두지 않는다
- 테스트를 쓰면서 그 코드를 "고쳐 쓰지" 않는다
- 쳐다보지도 않는다
- 지운다는 것은 정말 지우는 것이다

테스트에서 출발해 새로 구현한다. 끝.

## 빨강-초록-정리 (Red-Green-Refactor)

```
빨강: 실패하는 테스트 작성 → 제대로 실패하는지 확인 (엉뚱하게 실패하면 테스트를 다시)
초록: 최소한의 코드 → 전부 통과하는지 확인 (아니면 코드를 다시)
정리: 코드 다듬기 → 계속 초록인지 확인 → 다음 테스트로
```

### 빨강 - 실패하는 테스트 쓰기

일어나야 할 일을 보여 주는 최소한의 테스트 하나를 쓴다.

좋은 예:
```typescript
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };

  const result = await retryOperation(operation);

  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```
이름이 분명하고, 실제 동작을 검사하고, 한 가지만 본다.

나쁜 예:
```typescript
test('retry works', async () => {
  const mock = jest.fn()
    .mockRejectedValueOnce(new Error())
    .mockRejectedValueOnce(new Error())
    .mockResolvedValueOnce('success');
  await retryOperation(mock);
  expect(mock).toHaveBeenCalledTimes(3);
});
```
이름이 모호하고, 코드가 아니라 목(mock)을 검사한다.

**요건:**
- 동작 하나
- 분명한 이름
- 실제 코드 (피할 수 없을 때만 목 사용)

### 빨강 확인 - 실패하는 것을 본다

**필수. 절대 건너뛰지 않는다.**

```bash
npm test path/to/test.test.ts
```

확인할 것:
- 테스트가 실패한다 (오류로 멈추는 것이 아니라)
- 실패 메시지가 예상한 그대로다
- 기능이 없어서 실패한다 (오타 때문이 아니라)

**테스트가 통과한다?** 이미 있는 동작을 검사하고 있다. 테스트를 고친다.

**테스트가 오류로 멈춘다?** 오류를 고치고, 제대로 실패할 때까지 다시 돌린다.

### 초록 - 최소한의 코드

테스트를 통과하는 가장 단순한 코드를 쓴다.

좋은 예:
```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === 2) throw e;
    }
  }
  throw new Error('unreachable');
}
```
통과할 만큼만.

나쁜 예:
```typescript
async function retryOperation<T>(
  fn: () => Promise<T>,
  options?: {
    maxRetries?: number;
    backoff?: 'linear' | 'exponential';
    onRetry?: (attempt: number) => void;
  }
): Promise<T> {
  // YAGNI
}
```
과하게 설계했다.

기능을 더하거나, 다른 코드를 리팩터링하거나, 테스트 범위를 넘어 "개선"하지 않는다.

### 초록 확인 - 통과하는 것을 본다

**필수.**

```bash
npm test path/to/test.test.ts
```

확인할 것:
- 테스트가 통과한다
- 다른 테스트도 여전히 통과한다
- 출력이 깨끗하다 (오류·경고 없음)

**테스트가 실패한다?** 테스트가 아니라 코드를 고친다.

**다른 테스트가 실패한다?** 지금 고친다.

### 정리 - 다듬기

초록일 때만:
- 중복 제거
- 이름 개선
- 도우미 함수 추출

테스트는 계속 초록으로 유지한다. 동작을 더하지 않는다.

### 반복

다음 기능을 위한 다음 실패 테스트로 간다.

## 좋은 테스트

| 성질 | 좋음 | 나쁨 |
|---|---|---|
| **최소** | 한 가지만. 이름에 "그리고"가 있으면 나눈다. | `test('validates email and domain and whitespace')` |
| **분명** | 이름이 동작을 설명한다 | `test('test1')` |
| **의도 표현** | 원하는 API를 보여 준다 | 코드가 해야 할 일을 흐린다 |

테스트를 쓰거나 고칠 때는 테스트를 정직하게 유지하는 규칙을 지킨다:
- 테스트를 쓰기 전에, 어떤 제품 코드 변경이 이 테스트를 실패하게 만들지 말로 적는다
- 목의 동작이 아니라 실제 동작을 단언한다
- 테스트 전용 코드는 제품 클래스가 아니라 테스트 유틸리티에 둔다
- 의존성을 목으로 바꾸기 전에 그 의존성의 부수 효과를 이해한다

## 흔한 합리화

| 핑계 | 실제 |
|---|---|
| "너무 단순해서 테스트할 필요 없다" | 단순한 코드도 깨진다. 테스트는 30초면 쓴다. |
| "나중에 테스트하겠다" | 나중에 쓴 테스트는 바로 통과한다. 그건 아무것도 증명하지 못한다. 엉뚱한 것을 검사하거나, 동작 대신 구현을 검사하거나, 잊어버린 경계 사례를 놓칠 수 있다. 실패하는 것을 본 적이 없으니 버그를 잡을 수 있다는 증명도 없다. 테스트를 먼저 쓰면 그 실패를 반드시 보게 된다. |
| "나중에 써도 목적은 같다 (형식보다 정신)" | 나중 테스트는 "이 코드는 무엇을 하나?"에 답하고, 먼저 쓴 테스트는 "이 코드는 무엇을 해야 하나?"에 답한다. 나중 테스트는 이미 쓴 코드에 끌려가서, 발견했어야 할 사례가 아니라 기억나는 사례만 확인한다. 테스트가 제대로 작동한다는 증거 없는 커버리지일 뿐이다. |
| "이미 손으로 테스트했다" | 손 테스트는 즉흥적이다. 무엇을 확인했는지 기록이 없고, 코드가 바뀌면 다시 돌릴 방법이 없고, 급하면 사례를 빠뜨리기 쉽다. "해 봤더니 됐다"는 충분한 확인이 아니다. 자동 테스트는 매번 똑같이 돈다. |
| "X시간 쓴 코드를 지우는 건 낭비다" | 매몰 비용의 오류다. 그 시간은 어느 쪽이든 이미 썼다. 진짜 선택은 TDD로 다시 쓰기(높은 신뢰) 대 그대로 두고 테스트를 덧붙이기(낮은 신뢰, 버그 가능성)다. 믿을 수 없는 코드를 남기는 것이 낭비다. |
| "참고용으로 두고 테스트를 먼저 쓰겠다" | 결국 그 코드를 고쳐 쓰게 된다. 그건 나중 테스트다. 지운다는 것은 지우는 것이다. |
| "먼저 탐색이 필요하다" | 좋다. 탐색한 코드는 버리고 TDD로 시작한다. |
| "테스트하기 어렵다 = 설계가 불분명하다" | 테스트의 말을 듣는다. 테스트하기 어려운 코드는 쓰기도 어렵다. |
| "TDD는 느리다" | TDD가 실용적인 길이다. 커밋 전에 버그를 잡고, 회귀를 막고, 두려움 없이 리팩터링하게 한다. "실용적" 지름길은 운영 환경에서 디버깅하는 것이고, 그게 더 느리다. |
| "손 테스트가 더 빠르다" | 손 테스트는 경계 사례를 증명하지 못한다. 바꿀 때마다 다시 테스트해야 한다. |
| "기존 코드에 테스트가 없다" | 지금 개선하는 중이다. 기존 코드에 테스트를 더한다. |

## 위험 신호 - 멈추고 처음부터

- 테스트보다 코드를 먼저 썼다
- 구현 뒤에 테스트를 썼다
- 테스트가 바로 통과했다
- 테스트가 왜 실패했는지 설명하지 못한다
- 테스트를 "나중에" 더했다
- "이번 한 번만"이라고 합리화한다
- "이미 손으로 테스트했다"
- "나중 테스트도 목적은 같다"
- "형식이 아니라 정신이 중요하다"
- "참고용으로 둔다", "기존 코드를 고쳐 쓴다"
- "이미 X시간 썼는데 지우면 낭비다"
- "TDD는 교조적이고 나는 실용적이다"
- "이번 경우는 달라서…"

**이 모두가 뜻하는 것: 코드를 지우고 TDD로 다시 시작한다.**

## 예시: 버그 수정

**버그:** 빈 이메일이 통과된다

**빨강**
```typescript
test('rejects empty email', async () => {
  const result = await submitForm({ email: '' });
  expect(result.error).toBe('Email required');
});
```

**빨강 확인**
```bash
$ npm test
FAIL: expected 'Email required', got undefined
```

**초록**
```typescript
function submitForm(data: FormData) {
  if (!data.email?.trim()) {
    return { error: 'Email required' };
  }
  // ...
}
```

**초록 확인**
```bash
$ npm test
PASS
```

**정리**
필요하면 여러 필드의 검증을 함수로 뽑는다.

## 완료 전 점검표

작업을 끝났다고 하기 전에:

- [ ] 새 함수·메서드마다 테스트가 있다
- [ ] 구현 전에 각 테스트가 실패하는 것을 보았다
- [ ] 각 테스트가 예상한 이유로 실패했다 (오타가 아니라 기능이 없어서)
- [ ] 각 테스트를 통과할 최소한의 코드만 썼다
- [ ] 모든 테스트가 통과한다
- [ ] 출력이 깨끗하다 (오류·경고 없음)
- [ ] 테스트가 실제 코드를 쓴다 (목은 피할 수 없을 때만)
- [ ] 경계 사례와 오류 경우를 다룬다

하나라도 체크하지 못하면 TDD를 건너뛴 것이다. 처음부터 다시 한다.

## 막혔을 때

| 문제 | 해결 |
|---|---|
| 어떻게 테스트할지 모르겠다 | 있었으면 하는 API를 먼저 쓴다. 단언문부터 쓴다. 사용자에게 묻는다. |
| 테스트가 너무 복잡하다 | 설계가 너무 복잡하다. 인터페이스를 단순하게 한다. |
| 모든 것을 목으로 바꿔야 한다 | 코드가 너무 얽혀 있다. 의존성 주입을 쓴다. |
| 테스트 준비 코드가 거대하다 | 도우미를 뽑는다. 그래도 복잡하면 설계를 단순하게 한다. |

## 디버깅과 함께 쓰기

버그를 찾았나? 그 버그를 재현하는 실패 테스트를 쓴다. TDD 순환을 따른다. 테스트가 수정을 증명하고 회귀를 막는다.

테스트 없이 버그를 고치지 않는다.

## 마지막 규칙

```
제품 코드 → 테스트가 있고, 먼저 실패했다
그렇지 않으면 → TDD가 아니다
```

사용자의 허락 없이는 예외가 없다.

## 환경 차이

- 테스트를 실행할 수 없는 채팅 환경(ChatGPT·Gemini 웹 등)에서는 테스트 코드와 실행 명령, 예상 실패 메시지를 먼저 제시하고 사용자가 돌린 결과를 받은 뒤 다음 단계로 넘어간다. 실행하지 않은 테스트를 통과했다고 말하지 않는다.

## 보조 자료

이 스킬의 영어 원문과 같은 커밋에서 보조 자료를 확인했습니다.

- [`references/writing-good-tests.md`](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-build/references/sp-test-driven-development/references/writing-good-tests.md)

[같은 버전의 원본 디렉터리](https://github.com/obra/superpowers/tree/b9e75dddec7a384f42ce08532ec17bb1ef5d9459/skills/test-driven-development) · [라이선스](https://github.com/obra/superpowers/blob/b9e75dddec7a384f42ce08532ec17bb1ef5d9459/LICENSE)

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "검증우선개발"
  short_description: "실패하는 테스트를 먼저 만든 뒤 최소 구현과 정리를 반복하는 개발 방식을 적용합니다. 간편 호출어: 검증우선개발."
  default_prompt: "검증우선개발 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: test-driven-development
description: Use when implementing any feature or bugfix, before writing implementation code
---

# Test-Driven Development (TDD)

## Overview

Write the test first. Watch it fail. Write minimal code to pass.

**Core principle:** If you didn't watch the test fail, you don't know if it tests the right thing.

**Violating the letter of the rules is violating the spirit of the rules.**

## When to Use

**Always:**
- New features
- Bug fixes
- Refactoring
- Behavior changes

**Exceptions (ask your human partner):**
- Throwaway prototypes
- Generated code
- Configuration files

Thinking "skip TDD just this once"? Stop. That's rationalization.

## The Iron Law

```
NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST
```

Write code before the test? Delete it. Start over.

**No exceptions:**
- Don't keep it as "reference"
- Don't "adapt" it while writing tests
- Don't look at it
- Delete means delete

Implement fresh from tests. Period.

## Red-Green-Refactor

```dot
digraph tdd_cycle {
    rankdir=LR;
    red [label="RED\nWrite failing test", shape=box, style=filled, fillcolor="#ffcccc"];
    verify_red [label="Verify fails\ncorrectly", shape=diamond];
    green [label="GREEN\nMinimal code", shape=box, style=filled, fillcolor="#ccffcc"];
    verify_green [label="Verify passes\nAll green", shape=diamond];
    refactor [label="REFACTOR\nClean up", shape=box, style=filled, fillcolor="#ccccff"];
    next [label="Next", shape=ellipse];

    red -> verify_red;
    verify_red -> green [label="yes"];
    verify_red -> red [label="wrong\nfailure"];
    green -> verify_green;
    verify_green -> refactor [label="yes"];
    verify_green -> green [label="no"];
    refactor -> verify_green [label="stay\ngreen"];
    verify_green -> next;
    next -> red;
}
```

### RED - Write Failing Test

Write one minimal test showing what should happen.

<Good>
```typescript
test('retries failed operations 3 times', async () => {
  let attempts = 0;
  const operation = () => {
    attempts++;
    if (attempts < 3) throw new Error('fail');
    return 'success';
  };

  const result = await retryOperation(operation);

  expect(result).toBe('success');
  expect(attempts).toBe(3);
});
```
Clear name, tests real behavior, one thing
</Good>

<Bad>
```typescript
test('retry works', async () => {
  const mock = jest.fn()
    .mockRejectedValueOnce(new Error())
    .mockRejectedValueOnce(new Error())
    .mockResolvedValueOnce('success');
  await retryOperation(mock);
  expect(mock).toHaveBeenCalledTimes(3);
});
```
Vague name, tests mock not code
</Bad>

**Requirements:**
- One behavior
- Clear name
- Real code (no mocks unless unavoidable)

### Verify RED - Watch It Fail

**MANDATORY. Never skip.**

```bash
npm test path/to/test.test.ts
```

Confirm:
- Test fails (not errors)
- Failure message is expected
- Fails because feature missing (not typos)

**Test passes?** You're testing existing behavior. Fix test.

**Test errors?** Fix error, re-run until it fails correctly.

### GREEN - Minimal Code

Write simplest code to pass the test.

<Good>
```typescript
async function retryOperation<T>(fn: () => Promise<T>): Promise<T> {
  for (let i = 0; i < 3; i++) {
    try {
      return await fn();
    } catch (e) {
      if (i === 2) throw e;
    }
  }
  throw new Error('unreachable');
}
```
Just enough to pass
</Good>

<Bad>
```typescript
async function retryOperation<T>(
  fn: () => Promise<T>,
  options?: {
    maxRetries?: number;
    backoff?: 'linear' | 'exponential';
    onRetry?: (attempt: number) => void;
  }
): Promise<T> {
  // YAGNI
}
```
Over-engineered
</Bad>

Don't add features, refactor other code, or "improve" beyond the test.

### Verify GREEN - Watch It Pass

**MANDATORY.**

```bash
npm test path/to/test.test.ts
```

Confirm:
- Test passes
- Other tests still pass
- Output pristine (no errors, warnings)

**Test fails?** Fix code, not test.

**Other tests fail?** Fix now.

### REFACTOR - Clean Up

After green only:
- Remove duplication
- Improve names
- Extract helpers

Keep tests green. Don't add behavior.

### Repeat

Next failing test for next feature.

## Good Tests

| Quality | Good | Bad |
|---------|------|-----|
| **Minimal** | One thing. "and" in name? Split it. | `test('validates email and domain and whitespace')` |
| **Clear** | Name describes behavior | `test('test1')` |
| **Shows intent** | Demonstrates desired API | Obscures what code should do |

When writing or changing any test, read [writing-good-tests.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-build/references/sp-test-driven-development/references/writing-good-tests.md) for the rules that keep tests honest:
- Name the production change that would make the test fail — before writing it
- Assert on real behavior, never on mock behavior
- Keep test-only code in test utilities, out of production classes
- Understand a dependency's side effects before mocking it

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "Too simple to test" | Simple code breaks. Test takes 30 seconds. |
| "I'll test after" | Tests written after pass immediately — which proves nothing. They may test the wrong thing, test the implementation instead of the behavior, or miss the edge case you forgot. You never watched it fail, so you never proved it can catch the bug. Test-first forces that failure. |
| "Tests after achieve same goals (spirit not ritual)" | Tests-after answer "what does this do?"; tests-first answer "what should this do?" Tests written after are biased by the code you already wrote — you verify the cases you remembered, not the ones you'd have discovered. Coverage without proof the tests work. |
| "Already manually tested" | Manual testing is ad-hoc: no record of what you covered, no way to re-run it when the code changes, easy to forget cases under pressure. "Worked when I tried it" ≠ comprehensive. Automated tests run the same way every time. |
| "Deleting X hours is wasteful" | Sunk cost fallacy — that time is already spent either way. The real choice: rewrite with TDD (high confidence) vs. keep it and bolt tests on after (low confidence, likely bugs). Keeping code you can't trust is the waste. |
| "Keep as reference, write tests first" | You'll adapt it. That's testing after. Delete means delete. |
| "Need to explore first" | Fine. Throw away exploration, start with TDD. |
| "Test hard = design unclear" | Listen to test. Hard to test = hard to use. |
| "TDD will slow me down" | TDD IS the pragmatic path: catches bugs before commit, prevents regressions, lets you refactor without fear. "Pragmatic" shortcuts mean debugging in production — slower, not faster. |
| "Manual test faster" | Manual doesn't prove edge cases. You'll re-test every change. |
| "Existing code has no tests" | You're improving it. Add tests for existing code. |

## Red Flags - STOP and Start Over

- Code before test
- Test after implementation
- Test passes immediately
- Can't explain why test failed
- Tests added "later"
- Rationalizing "just this once"
- "I already manually tested it"
- "Tests after achieve the same purpose"
- "It's about spirit not ritual"
- "Keep as reference" or "adapt existing code"
- "Already spent X hours, deleting is wasteful"
- "TDD is dogmatic, I'm being pragmatic"
- "This is different because..."

**All of these mean: Delete code. Start over with TDD.**

## Example: Bug Fix

**Bug:** Empty email accepted

**RED**
```typescript
test('rejects empty email', async () => {
  const result = await submitForm({ email: '' });
  expect(result.error).toBe('Email required');
});
```

**Verify RED**
```bash
$ npm test
FAIL: expected 'Email required', got undefined
```

**GREEN**
```typescript
function submitForm(data: FormData) {
  if (!data.email?.trim()) {
    return { error: 'Email required' };
  }
  // ...
}
```

**Verify GREEN**
```bash
$ npm test
PASS
```

**REFACTOR**
Extract validation for multiple fields if needed.

## Verification Checklist

Before marking work complete:

- [ ] Every new function/method has a test
- [ ] Watched each test fail before implementing
- [ ] Each test failed for expected reason (feature missing, not typo)
- [ ] Wrote minimal code to pass each test
- [ ] All tests pass
- [ ] Output pristine (no errors, warnings)
- [ ] Tests use real code (mocks only if unavoidable)
- [ ] Edge cases and errors covered

Can't check all boxes? You skipped TDD. Start over.

## When Stuck

| Problem | Solution |
|---------|----------|
| Don't know how to test | Write wished-for API. Write assertion first. Ask your human partner. |
| Test too complicated | Design too complicated. Simplify interface. |
| Must mock everything | Code too coupled. Use dependency injection. |
| Test setup huge | Extract helpers. Still complex? Simplify design. |

## Debugging Integration

Bug found? Write failing test reproducing it. Follow TDD cycle. Test proves fix and prevents regression.

Never fix bugs without a test.

## Final Rule

```
Production code → test exists and failed first
Otherwise → not TDD
```

No exceptions without your human partner's permission.


---

<!-- 참고 파일: references/writing-good-tests.md -->
## 📎 참고 파일: `references/writing-good-tests.md`

# Writing Good Tests

**Load this reference when:** writing or changing tests, adding mocks, or
adding cleanup/helper methods for tests.

## Overview

A test exists to catch a specific break. Two principles govern everything
here:

```
1. Every test names the break it catches
2. Every test exercises the real thing
```

Strict TDD produces both naturally: a test written first and watched
failing against real code has already proven it can fail, and only earns
a mock when the real dependency proves slow or external.

## Principle 1: Name the Break

Before writing the test body, answer: **what production change should
make this test fail — and is that change a bug or a decision?** A test
earns its place by catching a wrong branch, missing side effect, wrong
argument, boundary case, or broken contract.

**Derive expectations independently.** Use literals and hand-checked
fixtures; table-driven tests with literal `want` values are the preferred
shape. An expectation computed by the code under test — or its helpers —
passes no matter what that code does:

```typescript
// ❌ Mirror assertion: the same builder computes both sides — always true
const expected = buildSearchQuery({ tag: 'urgent' });
expect(buildSearchQuery({ tag: 'urgent' })).toBe(expected);

// ✅ Hand-derived literal
expect(buildSearchQuery({ tag: 'urgent' })).toBe('tag:"urgent"');
```

**No change detectors.** If only intentional decisions can fail a test —
a constant's value, exact message wording, private structure — it fires
on redesign and sleeps through bugs. Test the behavior that depends on
the decision: not `expect(MAX_RETRIES).toBe(5)` but "a failing call is
retried 5 times and the 6th attempt never happens."

**Behavior, not text.** Asserting that a script, skill, or config
contains an exact line proves only that the source is the source. Run
scripts against controlled inputs and assert outputs, side effects, or
exit codes. Documents that instruct agents are tested by the consuming
agent's behavior (superpowers:writing-skills); prose for humans earns no
test at all.

**Your code, not the framework.** Test the contract your code makes at
its boundaries — the route you register, the query you emit, the payload
you produce. Upstream mechanics are their maintainers' tests to write
(the classic: asserting your router invokes a registered handler — that
is the framework's test, not yours). When upstream behavior genuinely
surprised you, write one narrow characterization test naming the
assumption. The same boundary applies inside your code: constructors,
getters, constants, and trivial forwarding earn tests only when they
validate, normalize, default, derive, enforce, or cause side effects —
otherwise assert the first consumer-visible result that depends on them.

### Gate Function

```
BEFORE writing the test body:
  Name the production change that would make this test fail.

  Cannot name one            → redesign around an observable behavior
  "The source text changed"  → run the artifact and assert its effects
  Only intentional decisions → change detector; test the behavior
                               that depends on the decision

  Confirm the expected value is derived without the code under test.
  IF it reuses the code's logic or helpers:
    Replace it with a literal or hand-checked fixture
```

## Principle 2: Exercise the Real Thing

**The mock earns no assertions.** A mock assertion passes when the mock
is present and fails when it is absent — it says nothing about the
component. Assert the real component's behavior; if the mock is what you
are checking, unmock it or delete the assertion.

```typescript
// ✅ Real behavior
expect(screen.getByRole('navigation')).toBeInTheDocument();

// ❌ Mock existence
expect(screen.getByTestId('sidebar-mock')).toBeInTheDocument();
```

**your human partner's correction:** "Are we testing the behavior of a
mock?"

**Mock at the right level.** Learn every side effect of the real method
before replacing it; mock the slow or external operation and keep what
the test depends on real. When unsure, run the test against the real
implementation first and observe what actually needs to happen.

```typescript
// ❌ The mock swallows the config write that duplicate detection reads
vi.mock('ToolCatalog', () => ({
  discoverAndCacheTools: vi.fn().mockResolvedValue(undefined)
}));

// ✅ Mock only the slow server startup; the config write stays real
vi.mock('MCPServerManager');
```

**Make doubles specific.** When arguments, call counts, or ordering are
part of the contract, assert them — a fake that accepts anything verifies
nothing. Give each branch (success, error, malformed) its own fixture or
spy, so the wrong branch cannot satisfy the expectation.

**Mirror real data completely.** Mock the complete structure as it exists
in reality — all documented fields — not just the ones your test reads.
Partial mocks fail silently when downstream code reads an omitted field:
the test passes while integration breaks.

**Production classes carry production methods only.** Cleanup that only
tests need lives in test utilities, never as a `destroy()` on the
production class. Ask: is this method called only from tests? Does this
class own this resource's lifecycle? Wrong answers → test utility.

**Prefer real components over complex mocks.** When mock setup outgrows
the test logic, mocks miss methods the real components have, or tests
break when the mock changes, switch to an integration test with real
components. **your human partner's question:** "Do we need to be using a
mock here?"

### Gate Function

```
BEFORE adding a mock or test helper:
  List the real method's side effects; keep the ones the test
  depends on real — mock the slow/external level below them.

  Mock responses mirror the complete real structure.

  A method only tests call lives in test utilities, not production.

  About to assert on the mock itself?
    Unmock it or delete the assertion.
```

## Tests Ship With the Implementation

The TDD cycle — failing test, minimal implementation, refactor — is what
"complete" means. Ship the tests the behavior needs and only those:
trivial code and human prose earn none, and a test written to satisfy
process costs maintenance forever.

## The Mutation Check

Before finishing, mentally mutate the production code; at least one test
should fail for each realistic mutation:

- Wrong constant or argument
- Wrong branch handler
- Missing state change or side effect
- Empty or default return
- Missing validation for zero, empty, nil, unauthorized, or malformed input

A mutation nothing catches marks the behavior as unprotected — or the
test as tautological.

## Quick Reference

| When you... | Do |
|-------------|-----|
| Write any test | Name the break it catches — a bug, not a decision |
| Build an expected value | Derive it by hand; never with the code under test |
| Test a script or document | Run it / pressure-test its consumer; never grep its text |
| Reach for a dependency test | Test your boundary contract, not their documented mechanics |
| Want to assert on a mocked element | Test the real component, or unmock it |
| Are about to mock a method | Learn its side effects; mock the slow/external level |
| Build a mock response | Mirror the real structure completely |
| Need cleanup only tests use | Put it in test utilities |
| Watch mock setup balloon | Switch to an integration test with real components |
| Finish a test file | Run the mutation check |

## Warning Signs

- Setup and assertion share the same object, guaranteeing equality
- The test can fail only through a panic, crash, or missing selector
- The test fails on every intentional change, never on accidental breakage
- Expected values are hidden behind loops, builders, or helpers
- The test greps source text, or asserts a removed symbol stays removed
- The test would still matter if only the framework remained
- The test exists for coverage, checking no side effect or outcome
- An assertion checks a `*-mock` test ID, or fails if you remove the mock
- A method is called only from test files
- Mock setup is more than half the test, or you can't explain why the mock is needed
- Mocking "just to be safe"


---

# 저작권 및 이용 약관: sp-test-driven-development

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
