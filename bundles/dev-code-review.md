<!-- 스킬 번들: dev-code-review | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-review/references/dev-code-review/guide.md -->
---
name: "dev-code-review"
description: "코드검토: 명세와 품질 기준 두 축으로 변경 코드를 검토하고 근거 있는 수정 의견을 만듭니다. 한국어 요청 “코드검토”, “코드검토 스킬”, “@코드검토”에 적용합니다. 이런 말에도 씁니다: 코드 리뷰해줘, 이 변경 검토해줘, PR 봐줘, diff 확인해줘."
metadata:
  display-name: "코드검토"
  category: "development"
  language: "ko"
  source-skill: "code-review"
  source-license: "MIT"
---

# 코드검토

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-code-review#skills)

## 역할

명세와 품질 기준 두 축으로 변경 코드를 검토하고 근거 있는 수정 의견을 만듭니다.

이 스킬은 첨부된 Matt Pocock Skills의 `code-review`을 한국어 사용 흐름으로 재구성한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 사용 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `코드검토`만 입력합니다.
- 자연어: “코드검토 스킬을 적용해 주세요.”
- 선택형 화면: **코드검토**를 선택합니다.
- 기술 식별자: `$dev-code-review`(Codex), `/dev-code-review`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.
- 한국어 간편 호출어 `코드검토`는 공백과 특수문자가 없습니다. 해당 단어만 입력하거나 문장 안에 넣어 요청합니다.

## 개요

`HEAD`와 사용자가 정한 기준점 사이의 변경(diff)을 두 축으로 검토한다.

- **기준(Standards)**: 코드가 이 저장소에 문서로 정한 코딩 기준을 따르는가?
- **명세(Spec)**: 코드가 출발점이 된 이슈·명세를 충실히 구현했는가?

두 축은 서로의 맥락을 오염시키지 않도록 **병렬 하위 에이전트**로 돌리고, 이 스킬이 결과를 모은다.

이슈 트래커 정보가 주어져 있어야 한다. `docs/agents/issue-tracker.md`가 없으면 사용자에게 `개발스킬설정안내`(dev-setup-matt-pocock-skills)를 먼저 실행하라고 알린다.

## 절차

### 1. 기준점 고정

사용자가 말한 것이 기준점이다(커밋 SHA, 브랜치 이름, 태그, `main`, `HEAD~5` 등). 말하지 않았으면 묻는다.

diff 명령을 한 번 정해 둔다: `git diff <기준점>...HEAD` (점 세 개. 병합 기준(merge-base)과 비교한다). 커밋 목록도 `git log <기준점>..HEAD --oneline`으로 적어 둔다.

더 나가기 전에 기준점이 실제로 풀리는지(`git rev-parse <기준점>`), diff가 비어 있지 않은지 확인한다. 잘못된 참조나 빈 diff는 병렬 하위 에이전트 두 개 안에서가 아니라 여기서 실패해야 한다.

### 2. 명세 찾기

출발점이 된 명세를 다음 순서로 찾는다.

1. 커밋 메시지의 이슈 참조(`#123`, `Closes #45`, GitLab `!67` 등). `docs/agents/issue-tracker.md`의 방법으로 가져온다.
2. 사용자가 인자로 준 경로.
3. `docs/`, `specs/`, `.scratch/` 아래에서 브랜치 이름이나 기능과 맞는 명세 파일.
4. 아무것도 없으면 명세가 어디 있는지 사용자에게 묻는다. 없다고 하면 **명세** 하위 에이전트는 건너뛰고 "명세 없음"으로 보고한다.

### 3. 기준 찾기

저장소 안에서 코드를 어떻게 써야 하는지 적어 둔 문서. 예: `CODING_STANDARDS.md`, `CONTRIBUTING.md`.

저장소가 무엇을 적어 두었든, 기준 축에는 아래 **냄새 기본선**이 항상 따라간다. 파울러의 코드 냄새(『리팩터링』 3장) 중 고정된 묶음으로, 저장소에 문서가 하나도 없어도 적용한다. 두 규칙이 묶여 있다.

- **저장소가 우선한다.** 문서로 정한 저장소 기준이 언제나 이긴다. 기본선이 지적할 것을 저장소 기준이 허용하면 그 냄새는 지적하지 않는다.
- **언제나 판단의 문제다.** 각 냄새는 "Feature Envy 가능성"처럼 이름 붙은 경험칙이지 확정 위반이 아니다. 다른 기준과 마찬가지로, 도구가 이미 강제하는 것은 건너뛴다.

각 냄새는 *무엇인가* → *어떻게 고치나* 순서다. diff와 대조한다.

- **수수께끼 이름 (Mysterious Name)**: 하는 일이나 담는 것을 이름이 드러내지 못하는 함수·변수·타입. → 이름을 바꾼다. 정직한 이름이 떠오르지 않으면 설계가 흐린 것이다.
- **중복 코드 (Duplicated Code)**: 같은 모양의 로직이 변경 안의 여러 덩어리나 파일에 나온다. → 공통 모양을 뽑아 양쪽에서 부른다.
- **기능 욕심 (Feature Envy)**: 자기 데이터보다 다른 객체의 데이터에 더 많이 손대는 메서드. → 부러워하는 데이터 쪽으로 메서드를 옮긴다.
- **데이터 뭉치 (Data Clumps)**: 같은 필드나 매개변수 몇 개가 늘 함께 다닌다(태어나고 싶은 타입). → 하나의 타입으로 묶어 그것을 넘긴다.
- **기본형 집착 (Primitive Obsession)**: 자기 타입을 가질 만한 도메인 개념을 기본형이나 문자열이 대신한다. → 그 개념에 작은 타입을 준다.
- **반복되는 분기 (Repeated Switches)**: 같은 타입에 대한 같은 `switch`/`if` 연쇄가 변경 곳곳에 되풀이된다. → 다형성이나 양쪽이 함께 쓰는 맵 하나로 바꾼다.
- **산탄총 수술 (Shotgun Surgery)**: 논리적 변경 하나 때문에 diff 안 여러 파일을 흩어서 고친다. → 함께 바뀌는 것을 한 모듈로 모은다.
- **엇갈린 변경 (Divergent Change)**: 파일이나 모듈 하나가 서로 관계없는 여러 이유로 고쳐진다. → 모듈마다 바뀌는 이유가 하나가 되도록 나눈다.
- **추측성 일반화 (Speculative Generality)**: 명세에 없는 필요를 위해 더한 추상화·매개변수·훅. → 지운다. 실제 필요가 나타날 때까지 다시 안으로 넣는다.
- **메시지 체인 (Message Chains)**: 호출하는 쪽이 의존하면 안 되는 긴 `a.b().c().d()` 탐색. → 첫 객체의 메서드 하나 뒤로 숨긴다.
- **중개자 (Middle Man)**: 대부분 다른 곳으로 넘기기만 하는 클래스나 함수. → 없애고 진짜 대상을 바로 부른다.
- **상속 거부 (Refused Bequest)**: 물려받은 것 대부분을 무시하거나 덮어쓰는 하위 클래스·구현체. → 상속을 버리고 합성을 쓴다.

### 4. 두 하위 에이전트를 병렬로 보내기

**기준 하위 에이전트 프롬프트**에 넣을 것:

- diff 명령 전체와 커밋 목록.
- 3단계에서 찾은 기준 문서 목록, **그리고 3단계의 냄새 기본선 전문**(하위 에이전트는 이것을 달리 볼 방법이 없다).
- 지시: "파일·덩어리별로 보고한다. (가) diff가 문서화된 기준을 어긴 모든 곳: 그 기준(파일 + 규칙)을 인용한다. (나) 눈에 띈 기본선 냄새: 이름을 대고 해당 덩어리를 인용한다. 확정 위반과 판단의 문제를 구분한다. 문서화된 기준 위반은 확정일 수 있지만, 기본선 냄새는 언제나 판단의 문제이고, 문서화된 저장소 기준이 기본선보다 우선한다. 도구가 강제하는 것은 건너뛴다. 400단어 이내."

**명세 하위 에이전트 프롬프트**에 넣을 것:

- diff 명령과 커밋 목록.
- 명세의 경로 또는 가져온 내용.
- 지시: "보고한다. (가) 명세가 요구했는데 빠졌거나 일부만 된 요구사항, (나) 요구하지 않았는데 diff에 들어간 동작(범위 넘침), (다) 구현된 것처럼 보이지만 구현이 틀려 보이는 요구사항. 발견마다 명세 문장을 인용한다. 400단어 이내."

명세가 없으면 명세 하위 에이전트는 건너뛰고 최종 보고에 그 사실을 적는다.

### 5. 모으기

두 보고서를 `## 기준`과 `## 명세` 제목 아래 그대로, 또는 가볍게 다듬어 보여 준다. 발견을 합치거나 순위를 다시 매기지 **않는다.** 두 축은 일부러 나눠 둔 것이다(아래 '왜 두 축인가').

마지막에 한 줄 요약을 붙인다: 축별 발견 수, 그리고 *각 축 안에서* 가장 심각한 문제(있으면). 축을 넘어 하나의 승자를 고르지 않는다. 그것이 바로 분리로 막으려는 재순위 매기기다.

## 왜 두 축인가

변경은 한 축을 통과하고 다른 축에서 떨어질 수 있다.

- 모든 기준을 지켰지만 엉뚱한 것을 구현한 코드 → **기준 통과, 명세 실패.**
- 이슈가 요구한 그대로 하지만 프로젝트 관례를 깬 코드 → **명세 통과, 기준 실패.**

따로 보고해야 한 축이 다른 축을 가리지 않는다.

## 환경 차이

- 하위 에이전트가 없는 환경이면 두 축을 차례로 직접 검토한다. 기준 축을 먼저 끝내 보고서를 쓰고, 그 내용을 잊은 셈 치고 명세 축을 새로 검토한다. 두 보고서는 여전히 따로 둔다.
- git을 실행할 수 없는 채팅 환경이면 사용자에게 `git diff <기준점>...HEAD` 출력과 명세를 붙여넣어 달라고 한다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "코드검토"
  short_description: "명세와 품질 기준 두 축으로 변경 코드를 검토하고 근거 있는 수정 의견을 만듭니다."
  default_prompt: "코드검토 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: code-review
description: "Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\"."
---

Two-axis review of the diff between `HEAD` and a fixed point the user supplies:

- **Standards**: does the code conform to this repo's documented coding standards?
- **Spec**: does the code faithfully implement the originating issue / spec?

Both axes run as **parallel sub-agents** so they don't pollute each other's context, then this skill aggregates their findings.

The issue tracker should have been provided to you. If `docs/agents/issue-tracker.md` is missing, tell the user to run `/setup-matt-pocock-skills`.

## Process

### 1. Pin the fixed point

Whatever the user said is the fixed point (a commit SHA, branch name, tag, `main`, `HEAD~5`, etc.). If they didn't specify one, ask for it.

Capture the diff command once: `git diff <fixed-point>...HEAD` (three-dot, so the comparison is against the merge-base). Also note the list of commits via `git log <fixed-point>..HEAD --oneline`.

Before going further, confirm the fixed point resolves (`git rev-parse <fixed-point>`) and the diff is non-empty. A bad ref or empty diff should fail here, not inside two parallel sub-agents.

### 2. Identify the spec source

Look for the originating spec, in this order:

1. Issue references in the commit messages (`#123`, `Closes #45`, GitLab `!67`, etc.), fetched via the workflow in `docs/agents/issue-tracker.md`.
2. A path the user passed as an argument.
3. A spec file under `docs/`, `specs/`, or `.scratch/` matching the branch name or feature.
4. If nothing is found, ask the user where the spec is. If they say there isn't one, the **Spec** sub-agent will skip and report "no spec available".

### 3. Identify the standards sources

Anything in the repo that documents how code should be written, such as `CODING_STANDARDS.md` or `CONTRIBUTING.md`.

On top of whatever the repo documents, the Standards axis always carries the **smell baseline** below: a fixed set of Fowler code smells (_Refactoring_, ch.3) that applies even when a repo documents nothing. Two rules bind it:

- **The repo overrides.** A documented repo standard always wins; where it endorses something the baseline would flag, suppress the smell.
- **Always a judgement call.** Each smell is a labelled heuristic ("possible Feature Envy"), never a hard violation. Like any standard here, skip anything tooling already enforces.

Each smell reads *what it is* → *how to fix*; match it against the diff:

- **Mysterious Name**: a function, variable, or type whose name doesn't reveal what it does or holds. → rename it; if no honest name comes, the design's murky.
- **Duplicated Code**: the same logic shape appears in more than one hunk or file in the change. → extract the shared shape, call it from both.
- **Feature Envy**: a method that reaches into another object's data more than its own. → move the method onto the data it envies.
- **Data Clumps**: the same few fields or params keep travelling together (a type wanting to be born). → bundle them into one type, pass that.
- **Primitive Obsession**: a primitive or string standing in for a domain concept that deserves its own type. → give the concept its own small type.
- **Repeated Switches**: the same `switch`/`if`-cascade on the same type recurs across the change. → replace with polymorphism, or one map both sites share.
- **Shotgun Surgery**: one logical change forces scattered edits across many files in the diff. → gather what changes together into one module.
- **Divergent Change**: one file or module is edited for several unrelated reasons. → split so each module changes for one reason.
- **Speculative Generality**: abstraction, parameters, or hooks added for needs the spec doesn't have. → delete it; inline back until a real need shows.
- **Message Chains**: long `a.b().c().d()` navigation the caller shouldn't depend on. → hide the walk behind one method on the first object.
- **Middle Man**: a class or function that mostly just delegates onward. → cut it, call the real target direct.
- **Refused Bequest**: a subclass or implementer that ignores or overrides most of what it inherits. → drop the inheritance, use composition.

### 4. Spawn both sub-agents in parallel

**Standards sub-agent prompt** should include:

- The full diff command and commit list.
- The list of standards-source files you found in step 3, **plus the smell baseline from step 3** pasted in full (the sub-agent has no other access to it).
- The brief: "Report, per file/hunk where relevant, (a) every place the diff violates a documented standard: cite the standard (file + the rule); and (b) any baseline smell you spot: name it and quote the hunk. Distinguish hard violations from judgement calls: documented-standard breaches can be hard, but baseline smells are always judgement calls, and a documented repo standard overrides the baseline. Skip anything tooling enforces. Under 400 words."

**Spec sub-agent prompt** should include:

- The diff command and commit list.
- The path or fetched contents of the spec.
- The brief: "Report: (a) requirements the spec asked for that are missing or partial; (b) behaviour in the diff that wasn't asked for (scope creep); (c) requirements that look implemented but where the implementation looks wrong. Quote the spec line for each finding. Under 400 words."

If the spec is missing, skip the Spec sub-agent and note this in the final report.

### 5. Aggregate

Present the two reports under `## Standards` and `## Spec` headings, verbatim or lightly cleaned. Do **not** merge or rerank findings, because the two axes are deliberately separate (see _Why two axes_).

End with a one-line summary: total findings per axis, and the worst issue _within each axis_ (if any). Don't pick a single winner across axes: that's the reranking the separation exists to prevent.

## Why two axes

A change can pass one axis and fail the other:

- Code that follows every standard but implements the wrong thing → **Standards pass, Spec fail.**
- Code that does exactly what the issue asked but breaks the project's conventions → **Spec pass, Standards fail.**

Reporting them separately stops one axis from masking the other.


---

# 저작권 및 이용 약관: dev-code-review

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

mattpocock/skills에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2026 Matt Pocock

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
