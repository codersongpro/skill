<!-- 스킬 번들: sp-dispatching-parallel-agents | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-build/references/sp-dispatching-parallel-agents/guide.md -->
---
name: "sp-dispatching-parallel-agents"
description: "병렬작업배정: 서로 의존하지 않는 조사·검토·구현 작업을 나눠 동시에 진행할 수 있게 설계합니다. 한국어 요청 “병렬작업배정”, “병렬작업배정 스킬”에 적용합니다. 이런 말에도 씁니다: 여러 작업 동시에, 병렬로 나눠서 처리, 에이전트 여러 개."
metadata:
  display-name: "병렬작업배정"
  category: "development"
  language: "ko"
  source-skill: "dispatching-parallel-agents"
  source-package: "superpowers"
  source-license: "MIT"
---

# 병렬작업배정

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-dispatching-parallel-agents#skills)

## 역할

서로 의존하지 않는 조사·검토·구현 작업을 나눠 동시에 진행할 수 있게 설계합니다.

이 스킬은 Jesse Vincent의 Superpowers `dispatching-parallel-agents`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `병렬작업배정`만 입력합니다.
- 자연어: “병렬작업배정 스킬을 적용해 주세요.”
- 선택형 화면: **병렬작업배정**를 선택합니다.
- 기술 식별자: `$sp-dispatching-parallel-agents`(Codex), `/sp-dispatching-parallel-agents`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 원문 절차 따르기

이 스킬의 실제 절차는 `references/original-en.md`(영어 원문)에 있습니다. **작업을 시작하기 전에 원문을 끝까지 읽고 그 순서·형식·금지 사항을 그대로 따릅니다.** 아래 '실행 절차'와 '출력 형식'은 한국어 요약이며, 원문과 다르면 원문이 우선입니다. 답변은 한국어로 하되 원문에 나오는 고정 형식(질문 번호, 표, 체크리스트)은 유지합니다.

## 최소 인터뷰와 입력 검증

기존 요청·계획·코드·검증 결과를 먼저 사용하고 이미 답한 내용을 다시 묻지 않습니다. 결과를 바꾸는 미결정 하나만 질문합니다. 비밀키, 실명, 접근 토큰은 입력에서 제외합니다. 실제 파일·브랜치·테스트 결과는 실행 전 상태와 실행 후 결과를 구분합니다.

## 실행 절차

1. **목표와 경계:** 요청의 완료 기준과 현재 상태를 짧게 확인합니다.
2. **핵심 흐름:** 작업 사이의 의존성을 먼저 분리합니다. 각 작업에 범위·입력·완료 기준을 명시합니다. 같은 파일을 동시에 고치지 않도록 경계를 정하고 결과를 하나의 결론으로 통합합니다.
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
- Superpowers 원본의 세션 시작 자동 주입·도구 연동은 호스트별 플러그인 기능입니다. 이 이식본에서는 `병렬작업배정` 호출 또는 자동 선택으로 시작합니다.
- 계획·초안·검토 의견을 실제 실행·검증 완료와 구분해 보고합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "병렬작업배정"
  short_description: "서로 의존하지 않는 조사·검토·구현 작업을 나눠 동시에 진행할 수 있게 설계합니다. 간편 호출어: 병렬작업배정."
  default_prompt: "병렬작업배정 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: dispatching-parallel-agents
description: Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies
---

# Dispatching Parallel Agents

## Overview

You delegate tasks to specialized agents with isolated context. By precisely crafting their instructions and context, you ensure they stay focused and succeed at their task. They should never inherit your session's context or history — you construct exactly what they need. This also preserves your own context for coordination work.

When you have multiple unrelated failures (different test files, different subsystems, different bugs), investigating them sequentially wastes time. Each investigation is independent and can happen in parallel.

**Core principle:** Dispatch one agent per independent problem domain. Let them work concurrently.

## When to Use

```dot
digraph when_to_use {
    "Multiple failures?" [shape=diamond];
    "Are they independent?" [shape=diamond];
    "Single agent investigates all" [shape=box];
    "One agent per problem domain" [shape=box];
    "Can they work in parallel?" [shape=diamond];
    "Sequential agents" [shape=box];
    "Parallel dispatch" [shape=box];

    "Multiple failures?" -> "Are they independent?" [label="yes"];
    "Are they independent?" -> "Single agent investigates all" [label="no - related"];
    "Are they independent?" -> "Can they work in parallel?" [label="yes"];
    "Can they work in parallel?" -> "Parallel dispatch" [label="yes"];
    "Can they work in parallel?" -> "Sequential agents" [label="no - shared state"];
}
```

**Use when:**
- 3+ test files failing with different root causes
- Multiple subsystems broken independently
- Each problem can be understood without context from others
- No shared state between investigations

**Don't use when:**
- Failures are related (fix one might fix others)
- Need to understand full system state
- Agents would interfere with each other

## The Pattern

### 1. Identify Independent Domains

Group failures by what's broken:
- File A tests: Tool approval flow
- File B tests: Batch completion behavior
- File C tests: Abort functionality

Each domain is independent - fixing tool approval doesn't affect abort tests.

### 2. Create Focused Agent Tasks

Each agent gets:
- **Specific scope:** One test file or subsystem
- **Clear goal:** Make these tests pass
- **Constraints:** Don't change other code
- **Expected output:** Summary of what you found and fixed

### 3. Dispatch in Parallel

Issue all three subagent dispatches in the same response — they run in parallel:

```text
Subagent (general-purpose): "Fix agent-tool-abort.test.ts failures"
Subagent (general-purpose): "Fix batch-completion-behavior.test.ts failures"
Subagent (general-purpose): "Fix tool-approval-race-conditions.test.ts failures"
# All three run concurrently.
```

Multiple dispatch calls in one response = parallel execution. One per response = sequential.

### 4. Review and Integrate

When agents return:
- Read each summary
- Verify fixes don't conflict
- Run full test suite
- Integrate all changes

## Agent Prompt Structure

Good agent prompts are:
1. **Focused** - One clear problem domain
2. **Self-contained** - All context needed to understand the problem
3. **Specific about output** - What should the agent return?

```markdown
Fix the 3 failing tests in src/agents/agent-tool-abort.test.ts:

1. "should abort tool with partial output capture" - expects 'interrupted at' in message
2. "should handle mixed completed and aborted tools" - fast tool aborted instead of completed
3. "should properly track pendingToolCount" - expects 3 results but gets 0

These are timing/race condition issues. Your task:

1. Read the test file and understand what each test verifies
2. Identify root cause - timing issues or actual bugs?
3. Fix by:
   - Replacing arbitrary timeouts with event-based waiting
   - Fixing bugs in abort implementation if found
   - Adjusting test expectations if testing changed behavior

Do NOT just increase timeouts - find the real issue.

Return: Summary of what you found and what you fixed.
```

## Common Mistakes

**❌ Too broad:** "Fix all the tests" - agent gets lost
**✅ Specific:** "Fix agent-tool-abort.test.ts" - focused scope

**❌ No context:** "Fix the race condition" - agent doesn't know where
**✅ Context:** Paste the error messages and test names

**❌ No constraints:** Agent might refactor everything
**✅ Constraints:** "Do NOT change production code" or "Fix tests only"

**❌ Vague output:** "Fix it" - you don't know what changed
**✅ Specific:** "Return summary of root cause and changes"

## When NOT to Use

**Related failures:** Fixing one might fix others - investigate together first
**Need full context:** Understanding requires seeing entire system
**Exploratory debugging:** You don't know what's broken yet
**Shared state:** Agents would interfere (editing same files, using same resources)

## Real Example from Session

**Scenario:** 6 test failures across 3 files after major refactoring

**Failures:**
- agent-tool-abort.test.ts: 3 failures (timing issues)
- batch-completion-behavior.test.ts: 2 failures (tools not executing)
- tool-approval-race-conditions.test.ts: 1 failure (execution count = 0)

**Decision:** Independent domains - abort logic separate from batch completion separate from race conditions

**Dispatch:**
```
Agent 1 → Fix agent-tool-abort.test.ts
Agent 2 → Fix batch-completion-behavior.test.ts
Agent 3 → Fix tool-approval-race-conditions.test.ts
```

**Results:**
- Agent 1: Replaced timeouts with event-based waiting
- Agent 2: Fixed event structure bug (threadId in wrong place)
- Agent 3: Added wait for async tool execution to complete

**Integration:** All fixes independent, no conflicts, full suite green

## Verification

After agents return:
1. **Review each summary** - Understand what changed
2. **Check for conflicts** - Did agents edit same code?
3. **Run full suite** - Verify all fixes work together
4. **Spot check** - Agents can make systematic errors


---

# 저작권 및 이용 약관: sp-dispatching-parallel-agents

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
