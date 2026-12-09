<!-- 스킬 번들: sp-writing-plans | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-plan/references/sp-writing-plans/guide.md -->
---
name: "sp-writing-plans"
description: "구현계획작성: 승인된 설계를 실제 파일·작업·검증 단위로 나눈 실행 계획으로 만듭니다. 한국어 요청 “구현계획작성”, “구현계획작성 스킬”에 적용합니다. 이런 말에도 씁니다: 구현 계획 써줘, 작업 순서 계획, 플랜 문서 작성."
metadata:
  display-name: "구현계획작성"
  category: "development"
  language: "ko"
  source-skill: "writing-plans"
  source-package: "superpowers"
  source-license: "MIT"
---

# 구현계획작성

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-writing-plans#skills)

## 역할

승인된 설계를 실제 파일·작업·검증 단위로 나눈 실행 계획으로 만듭니다.

이 스킬은 Jesse Vincent의 Superpowers `writing-plans`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `구현계획작성`만 입력합니다.
- 자연어: “구현계획작성 스킬을 적용해 주세요.”
- 선택형 화면: **구현계획작성**를 선택합니다.
- 기술 식별자: `$sp-writing-plans`(Codex), `/sp-writing-plans`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 개요

구현 계획을 빠짐없이 쓴다. 읽는 엔지니어는 이 코드베이스에 대한 맥락이 전혀 없고 판단력도 믿기 어렵다고 가정한다. 알아야 할 것을 모두 적는다: 작업마다 건드릴 파일, 코드, 테스트, 확인해야 할 문서, 시험 방법. 계획 전체를 한입 크기 작업으로 나눠 준다. 중복 금지(DRY), 필요 없는 기능 금지(YAGNI), 테스트 먼저(TDD), 자주 커밋.

읽는 사람은 실력 있는 개발자지만, 우리 도구와 문제 영역은 거의 모른다고 가정한다. 좋은 테스트 설계도 잘 모른다고 가정한다.

**시작할 때 알린다:** "구현계획작성 스킬로 구현 계획을 만듭니다."

**맥락:** 별도 작업공간(git worktree)에서 일한다면, 그 작업공간은 실행 시점에 `작업공간분리`(sp-using-git-worktrees) 스킬로 만든 것이어야 한다.

**저장 위치:** `docs/superpowers/plans/YYYY-MM-DD-<기능이름>.md`
- (사용자가 정한 위치가 있으면 그쪽이 우선)

## 범위 확인

명세가 서로 독립된 하위 시스템 여러 개를 다룬다면, 아이디어구체화 단계에서 하위 프로젝트별 명세로 나뉘었어야 한다. 나뉘지 않았다면 하위 시스템마다 계획을 따로 쓰자고 제안한다. 계획 하나하나가 그 자체로 동작하고 테스트할 수 있는 소프트웨어를 만들어야 한다.

## 파일 구조

작업을 정하기 전에, 만들거나 고칠 파일과 각 파일의 책임을 먼저 그린다. 분해에 대한 결정은 여기서 굳어진다.

- 경계가 분명하고 인터페이스가 잘 정의된 단위로 설계한다. 파일마다 분명한 책임 하나.
- 한 번에 머릿속(맥락)에 담을 수 있는 코드일 때 가장 잘 추론하고, 파일이 집중돼 있을 때 수정도 더 믿을 만하다. 너무 많은 일을 하는 큰 파일보다 작고 집중된 파일을 택한다.
- 함께 바뀌는 파일은 함께 둔다. 기술 계층이 아니라 책임으로 나눈다.
- 기존 코드베이스에서는 이미 있는 패턴을 따른다. 큰 파일을 쓰는 코드베이스라면 혼자 구조를 뒤엎지 않는다. 다만 고치려는 파일이 감당하기 어려울 만큼 커졌다면 계획에 분리를 넣는 것은 괜찮다.

이 구조가 작업 분해의 바탕이 된다. 각 작업은 그 자체로 의미가 있는 독립된 변경을 만들어야 한다.

## 작업 크기 맞추기

작업은 자기 테스트 순환을 갖고, 새 검토자가 한 번 관문을 세울 가치가 있는 가장 작은 단위다. 작업 경계를 그을 때: 준비, 설정, 뼈대, 문서 단계는 그것이 필요한 결과물의 작업에 합친다. 검토자가 이웃 작업은 승인하면서 이 작업만 의미 있게 반려할 수 있는 곳에서만 나눈다. 모든 작업은 독립적으로 테스트할 수 있는 결과물로 끝난다.

## 한입 크기 단계

**단계 하나는 행동 하나 (2~5분):**
- "실패하는 테스트를 쓴다" - 한 단계
- "실행해서 실패하는지 확인한다" - 한 단계
- "테스트를 통과할 최소한의 코드를 쓴다" - 한 단계
- "테스트를 실행해서 통과하는지 확인한다" - 한 단계
- "커밋한다" - 한 단계

## 계획 문서 머리말

**모든 계획은 반드시 이 머리말로 시작한다:**

```markdown
# [기능 이름] 구현 계획

> **에이전트 작업자에게:** 필수 하위 스킬: 이 계획을 작업 단위로 구현할 때 에이전트협업개발(sp-subagent-driven-development, 권장) 또는 계획실행(sp-executing-plans)을 쓴다. 단계는 진행 추적을 위해 체크박스(`- [ ]`) 문법을 쓴다.

**목표:** [무엇을 만드는지 한 문장]

**구조:** [접근 방식 2~3문장]

**기술 스택:** [주요 기술·라이브러리]

**명세:** [이 계획이 구현하는 명세·설계 문서 경로. 계획은 명세를 근거로 하므로 명세와 함께 다닌다. 실행자는 둘 다 읽는다.]

## 전역 제약

[명세의 프로젝트 전체 요구사항: 최소 버전, 의존성 제한, 이름·문구 규칙, 플랫폼 요구사항. 한 줄에 하나씩, 정확한 값은 명세에서 그대로 옮긴다. 모든 작업의 요구사항에는 이 절이 암묵적으로 포함된다.]

---
```

## 작업 구조

````markdown
### 작업 N: [구성 요소 이름]

**파일:**
- 만들기: `exact/path/to/file.py`
- 고치기: `exact/path/to/existing.py:123-145`
- 테스트: `tests/exact/path/to/test.py`

**인터페이스:**
- 사용: [앞 작업에서 가져다 쓰는 것. 정확한 시그니처]
- 제공: [뒤 작업이 기대는 것. 정확한 함수 이름, 매개변수와 반환 타입. 작업 구현자는 자기 작업만 본다. 이웃 작업이 쓰는 이름과 타입은 이 칸으로만 알 수 있다.]

- [ ] **1단계: 실패하는 테스트 쓰기**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **2단계: 실행해서 실패 확인**

실행: `pytest tests/path/test.py::test_name -v`
예상: "function not defined"로 FAIL

- [ ] **3단계: 최소한의 구현 쓰기**

```python
def function(input):
    return expected
```

- [ ] **4단계: 실행해서 통과 확인**

실행: `pytest tests/path/test.py::test_name -v`
예상: PASS

- [ ] **5단계: 커밋**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
````

## 빈칸 금지

모든 단계에는 엔지니어에게 필요한 실제 내용이 들어 있어야 한다. 다음은 **계획 실패**다. 절대 쓰지 않는다:
- "미정", "TODO", "나중에 구현", "세부 사항 채우기"
- "적절한 오류 처리 추가" / "검증 추가" / "경계 사례 처리"
- "위 내용에 대한 테스트 작성" (실제 테스트 코드 없이)
- "작업 N과 비슷하게" (코드를 다시 쓴다. 엔지니어는 작업을 순서 없이 읽을 수 있다)
- 어떻게 하는지 보여 주지 않고 무엇을 할지만 적은 단계 (코드 단계에는 코드 블록 필수)
- 어느 작업에서도 정의하지 않은 타입·함수·메서드를 가리키는 것

## 스스로 검토

계획을 다 쓴 뒤 새 눈으로 명세를 보고 계획과 대조한다. 내가 직접 도는 점검표다. 하위 에이전트에게 맡기지 않는다.

**1. 명세 반영:** 명세의 절·요구사항을 훑는다. 각각을 구현하는 작업을 짚을 수 있는가? 빠진 것을 적는다.

**2. 빈칸 찾기:** 위 '빈칸 금지'의 패턴이 계획에 있는지 찾아 고친다.

**3. 타입 일관성:** 뒤 작업에서 쓴 타입, 메서드 시그니처, 속성 이름이 앞 작업에서 정의한 것과 같은가? 작업 3에서는 `clearLayers()`, 작업 7에서는 `clearFullLayers()`라면 버그다.

문제를 찾으면 그 자리에서 고친다. 다시 검토할 필요는 없다. 고치고 넘어간다. 작업이 없는 명세 요구사항을 찾으면 작업을 더한다.

## 실행 넘기기

계획을 저장한 뒤 실행 방식을 고르게 한다:

**"계획을 `docs/superpowers/plans/<파일이름>.md`에 저장했습니다. 실행 방식은 두 가지입니다.**

**1. 에이전트 협업 (권장)** - 작업마다 새 하위 에이전트를 보내고, 작업 사이에 검토합니다. 빠르게 반복합니다.

**2. 이 대화에서 실행** - 계획실행 스킬로 이 세션에서 작업을 묶어 실행하고, 중간 확인 지점을 둡니다.

**어느 쪽으로 할까요?"**

**에이전트 협업을 고르면:**
- **필수 하위 스킬:** 에이전트협업개발(sp-subagent-driven-development)
- 작업마다 새 하위 에이전트 + 두 단계 검토

**이 대화에서 실행을 고르면:**
- **필수 하위 스킬:** 계획실행(sp-executing-plans)
- 확인 지점을 둔 묶음 실행

## 환경 차이

- 파일을 저장할 수 없는 채팅 환경이면 계획 전체를 하나의 마크다운 블록으로 주고, 사용자가 저장할 경로를 함께 알려 준다.
- 하위 에이전트가 없는 환경에서는 실행 방식으로 2번(이 대화에서 실행)만 제시한다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "구현계획작성"
  short_description: "승인된 설계를 실제 파일·작업·검증 단위로 나눈 실행 계획으로 만듭니다. 간편 호출어: 구현계획작성."
  default_prompt: "구현계획작성 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: writing-plans
description: Use when you have a spec or requirements for a multi-step task, before touching code
---

# Writing Plans

## Overview

Write comprehensive implementation plans assuming the engineer has zero context for our codebase and questionable taste. Document everything they need to know: which files to touch for each task, code, testing, docs they might need to check, how to test it. Give them the whole plan as bite-sized tasks. DRY. YAGNI. TDD. Frequent commits.

Assume they are a skilled developer, but know almost nothing about our toolset or problem domain. Assume they don't know good test design very well.

**Announce at start:** "I'm using the writing-plans skill to create the implementation plan."

**Context:** If working in an isolated worktree, it should have been created via the `superpowers:using-git-worktrees` skill at execution time.

**Save plans to:** `docs/superpowers/plans/YYYY-MM-DD-<feature-name>.md`
- (User preferences for plan location override this default)

## Scope Check

If the spec covers multiple independent subsystems, it should have been broken into sub-project specs during brainstorming. If it wasn't, suggest breaking this into separate plans — one per subsystem. Each plan should produce working, testable software on its own.

## File Structure

Before defining tasks, map out which files will be created or modified and what each one is responsible for. This is where decomposition decisions get locked in.

- Design units with clear boundaries and well-defined interfaces. Each file should have one clear responsibility.
- You reason best about code you can hold in context at once, and your edits are more reliable when files are focused. Prefer smaller, focused files over large ones that do too much.
- Files that change together should live together. Split by responsibility, not by technical layer.
- In existing codebases, follow established patterns. If the codebase uses large files, don't unilaterally restructure - but if a file you're modifying has grown unwieldy, including a split in the plan is reasonable.

This structure informs the task decomposition. Each task should produce self-contained changes that make sense independently.

## Task Right-Sizing

A task is the smallest unit that carries its own test cycle and is worth a
fresh reviewer's gate. When drawing task boundaries: fold setup,
configuration, scaffolding, and documentation steps into the task whose
deliverable needs them; split only where a reviewer could meaningfully
reject one task while approving its neighbor. Each task ends with an
independently testable deliverable.

## Bite-Sized Task Granularity

**Each step is one action (2-5 minutes):**
- "Write the failing test" - step
- "Run it to make sure it fails" - step
- "Implement the minimal code to make the test pass" - step
- "Run the tests and make sure they pass" - step
- "Commit" - step

## Plan Document Header

**Every plan MUST start with this header:**

```markdown
# [Feature Name] Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** [One sentence describing what this builds]

**Architecture:** [2-3 sentences about approach]

**Tech Stack:** [Key technologies/libraries]

**Spec:** [path to the spec/design doc this plan implements — the plan
argues from the spec, so the spec travels with it; executors read both]

## Global Constraints

[The spec's project-wide requirements — version floors, dependency limits,
naming and copy rules, platform requirements — one line each, with exact
values copied verbatim from the spec. Every task's requirements implicitly
include this section.]

---
```

## Task Structure

````markdown
### Task N: [Component Name]

**Files:**
- Create: `exact/path/to/file.py`
- Modify: `exact/path/to/existing.py:123-145`
- Test: `tests/exact/path/to/test.py`

**Interfaces:**
- Consumes: [what this task uses from earlier tasks — exact signatures]
- Produces: [what later tasks rely on — exact function names, parameter
  and return types. A task's implementer sees only their own task; this
  block is how they learn the names and types neighboring tasks use.]

- [ ] **Step 1: Write the failing test**

```python
def test_specific_behavior():
    result = function(input)
    assert result == expected
```

- [ ] **Step 2: Run test to verify it fails**

Run: `pytest tests/path/test.py::test_name -v`
Expected: FAIL with "function not defined"

- [ ] **Step 3: Write minimal implementation**

```python
def function(input):
    return expected
```

- [ ] **Step 4: Run test to verify it passes**

Run: `pytest tests/path/test.py::test_name -v`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tests/path/test.py src/path/file.py
git commit -m "feat: add specific feature"
```
````

## No Placeholders

Every step must contain the actual content an engineer needs. These are **plan failures** — never write them:
- "TBD", "TODO", "implement later", "fill in details"
- "Add appropriate error handling" / "add validation" / "handle edge cases"
- "Write tests for the above" (without actual test code)
- "Similar to Task N" (repeat the code — the engineer may be reading tasks out of order)
- Steps that describe what to do without showing how (code blocks required for code steps)
- References to types, functions, or methods not defined in any task

## Self-Review

After writing the complete plan, look at the spec with fresh eyes and check the plan against it. This is a checklist you run yourself — not a subagent dispatch.

**1. Spec coverage:** Skim each section/requirement in the spec. Can you point to a task that implements it? List any gaps.

**2. Placeholder scan:** Search your plan for red flags — any of the patterns from the "No Placeholders" section above. Fix them.

**3. Type consistency:** Do the types, method signatures, and property names you used in later tasks match what you defined in earlier tasks? A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

If you find issues, fix them inline. No need to re-review — just fix and move on. If you find a spec requirement with no task, add the task.

## Execution Handoff

After saving the plan, offer execution choice:

**"Plan complete and saved to `docs/superpowers/plans/<filename>.md`. Two execution options:**

**1. Subagent-Driven (recommended)** - I dispatch a fresh subagent per task, review between tasks, fast iteration

**2. Inline Execution** - Execute tasks in this session using executing-plans, batch execution with checkpoints

**Which approach?"**

**If Subagent-Driven chosen:**
- **REQUIRED SUB-SKILL:** Use superpowers:subagent-driven-development
- Fresh subagent per task + two-stage review

**If Inline Execution chosen:**
- **REQUIRED SUB-SKILL:** Use superpowers:executing-plans
- Batch execution with checkpoints for review


---

# 저작권 및 이용 약관: sp-writing-plans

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
