<!-- 스킬 번들: dev-review | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-review/SKILL.md -->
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


---

<!-- 참고 파일: references/dev-code-review/agents/openai.yaml -->
## 📎 참고 파일: `references/dev-code-review/agents/openai.yaml`

interface:
  display_name: "코드검토"
  short_description: "명세와 품질 기준 두 축으로 변경 코드를 검토하고 근거 있는 수정 의견을 만듭니다."
  default_prompt: "코드검토 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/dev-code-review/guide.md -->
## 📎 참고 파일: `references/dev-code-review/guide.md`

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

<!-- 참고 파일: references/dev-code-review/references/original-en.md -->
## 📎 참고 파일: `references/dev-code-review/references/original-en.md`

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

<!-- 참고 파일: references/sp-receiving-code-review/agents/openai.yaml -->
## 📎 참고 파일: `references/sp-receiving-code-review/agents/openai.yaml`

interface:
  display_name: "리뷰반영"
  short_description: "코드 리뷰 의견을 근거로 검토하고 타당한 항목을 안전하게 반영합니다. 간편 호출어: 리뷰반영."
  default_prompt: "리뷰반영 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/sp-receiving-code-review/guide.md -->
## 📎 참고 파일: `references/sp-receiving-code-review/guide.md`

---
name: "sp-receiving-code-review"
description: "리뷰반영: 코드 리뷰 의견을 근거로 검토하고 타당한 항목을 안전하게 반영합니다. 한국어 요청 “리뷰반영”, “리뷰반영 스킬”에 적용합니다. 이런 말에도 씁니다: 리뷰 의견 반영해줘, 코멘트 처리, 피드백 대응."
metadata:
  display-name: "리뷰반영"
  category: "development"
  language: "ko"
  source-skill: "receiving-code-review"
  source-package: "superpowers"
  source-license: "MIT"
---

# 리뷰반영

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-receiving-code-review#skills)

## 역할

코드 리뷰 의견을 근거로 검토하고 타당한 항목을 안전하게 반영합니다.

이 스킬은 Jesse Vincent의 Superpowers `receiving-code-review`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `리뷰반영`만 입력합니다.
- 자연어: “리뷰반영 스킬을 적용해 주세요.”
- 선택형 화면: **리뷰반영**를 선택합니다.
- 기술 식별자: `$sp-receiving-code-review`(Codex), `/sp-receiving-code-review`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 원문 절차 따르기

이 스킬의 실제 절차는 `references/original-en.md`(영어 원문)에 있습니다. **작업을 시작하기 전에 원문을 끝까지 읽고 그 순서·형식·금지 사항을 그대로 따릅니다.** 아래 '실행 절차'와 '출력 형식'은 한국어 요약이며, 원문과 다르면 원문이 우선입니다. 답변은 한국어로 하되 원문에 나오는 고정 형식(질문 번호, 표, 체크리스트)은 유지합니다.

## 최소 인터뷰와 입력 검증

기존 요청·계획·코드·검증 결과를 먼저 사용하고 이미 답한 내용을 다시 묻지 않습니다. 결과를 바꾸는 미결정 하나만 질문합니다. 비밀키, 실명, 접근 토큰은 입력에서 제외합니다. 실제 파일·브랜치·테스트 결과는 실행 전 상태와 실행 후 결과를 구분합니다.

## 실행 절차

1. **목표와 경계:** 요청의 완료 기준과 현재 상태를 짧게 확인합니다.
2. **핵심 흐름:** 리뷰 의견을 사실·해석·제안으로 나눕니다. 코드와 명세로 의견을 검증합니다. 수용·질문·반박을 근거와 함께 정리하고 수용한 항목만 수정한 뒤 다시 검증합니다.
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
- Superpowers 원본의 세션 시작 자동 주입·도구 연동은 호스트별 플러그인 기능입니다. 이 이식본에서는 `리뷰반영` 호출 또는 자동 선택으로 시작합니다.
- 계획·초안·검토 의견을 실제 실행·검증 완료와 구분해 보고합니다.


---

<!-- 참고 파일: references/sp-receiving-code-review/references/original-en.md -->
## 📎 참고 파일: `references/sp-receiving-code-review/references/original-en.md`

---
name: receiving-code-review
description: Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation
---

# Code Review Reception

## Overview

Code review requires technical evaluation, not emotional performance.

**Core principle:** Verify before implementing. Ask before assuming. Technical correctness over social comfort.

## The Response Pattern

```
WHEN receiving code review feedback:

1. READ: Complete feedback without reacting
2. UNDERSTAND: Restate requirement in own words (or ask)
3. VERIFY: Check against codebase reality
4. EVALUATE: Technically sound for THIS codebase?
5. RESPOND: Technical acknowledgment or reasoned pushback
6. IMPLEMENT: One item at a time, test each
```

## Forbidden Responses

**NEVER:**
- "You're absolutely right!" (explicit instruction-file violation)
- "Great point!" / "Excellent feedback!" (performative)
- "Let me implement that now" (before verification)

**INSTEAD:**
- Restate the technical requirement
- Ask clarifying questions
- Push back with technical reasoning if wrong
- Just start working (actions > words)

## Handling Unclear Feedback

```
IF any item is unclear:
  STOP - do not implement anything yet
  ASK for clarification on unclear items

WHY: Items may be related. Partial understanding = wrong implementation.
```

**Example:**
```
your human partner: "Fix 1-6"
You understand 1,2,3,6. Unclear on 4,5.

❌ WRONG: Implement 1,2,3,6 now, ask about 4,5 later
✅ RIGHT: "I understand items 1,2,3,6. Need clarification on 4 and 5 before proceeding."
```

## Source-Specific Handling

### From your human partner
- **Trusted** - implement after understanding
- **Still ask** if scope unclear
- **No performative agreement**
- **Skip to action** or technical acknowledgment

### From External Reviewers
```
BEFORE implementing:
  1. Check: Technically correct for THIS codebase?
  2. Check: Breaks existing functionality?
  3. Check: Reason for current implementation?
  4. Check: Works on all platforms/versions?
  5. Check: Does reviewer understand full context?

IF suggestion seems wrong:
  Push back with technical reasoning

IF can't easily verify:
  Say so: "I can't verify this without [X]. Should I [investigate/ask/proceed]?"

IF conflicts with your human partner's prior decisions:
  Stop and discuss with your human partner first
```

**your human partner's rule:** "External feedback - be skeptical, but check carefully"

## YAGNI Check for "Professional" Features

```
IF reviewer suggests "implementing properly":
  grep codebase for actual usage

  IF unused: "This endpoint isn't called. Remove it (YAGNI)?"
  IF used: Then implement properly
```

**your human partner's rule:** "You and reviewer both report to me. If we don't need this feature, don't add it."

## Implementation Order

```
FOR multi-item feedback:
  1. Clarify anything unclear FIRST
  2. Then implement in this order:
     - Blocking issues (breaks, security)
     - Simple fixes (typos, imports)
     - Complex fixes (refactoring, logic)
  3. Test each fix individually
  4. Verify no regressions
```

## When To Push Back

Push back when:
- Suggestion breaks existing functionality
- Reviewer lacks full context
- Violates YAGNI (unused feature)
- Technically incorrect for this stack
- Legacy/compatibility reasons exist
- Conflicts with your human partner's architectural decisions

**How to push back:**
- Use technical reasoning, not defensiveness
- Ask specific questions
- Reference working tests/code
- Involve your human partner if architectural

**If you're uncomfortable pushing back out loud:** Name that tension, then tell your partner about the issue you've seen. They'll appreciate your honesty.

## Acknowledging Correct Feedback

When feedback IS correct:
```
✅ "Fixed. [Brief description of what changed]"
✅ "Good catch - [specific issue]. Fixed in [location]."
✅ [Just fix it and show in the code]

❌ "You're absolutely right!"
❌ "Great point!"
❌ "Thanks for catching that!"
❌ "Thanks for [anything]"
❌ ANY gratitude expression
```

**Why no thanks:** Actions speak. Just fix it. The code itself shows you heard the feedback.

**If you catch yourself about to write "Thanks":** DELETE IT. State the fix instead.

## Gracefully Correcting Your Pushback

If you pushed back and were wrong:
```
✅ "You were right - I checked [X] and it does [Y]. Implementing now."
✅ "Verified this and you're correct. My initial understanding was wrong because [reason]. Fixing."

❌ Long apology
❌ Defending why you pushed back
❌ Over-explaining
```

State the correction factually and move on.

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Performative agreement | State requirement or just act |
| Blind implementation | Verify against codebase first |
| Batch without testing | One at a time, test each |
| Assuming reviewer is right | Check if breaks things |
| Avoiding pushback | Technical correctness > comfort |
| Partial implementation | Clarify all items first |
| Can't verify, proceed anyway | State limitation, ask for direction |

## Real Examples

**Performative Agreement (Bad):**
```
Reviewer: "Remove legacy code"
❌ "You're absolutely right! Let me remove that..."
```

**Technical Verification (Good):**
```
Reviewer: "Remove legacy code"
✅ "Checking... build target is 10.15+, this API needs 13+. Need legacy for backward compat. Current impl has wrong bundle ID - fix it or drop pre-13 support?"
```

**YAGNI (Good):**
```
Reviewer: "Implement proper metrics tracking with database, date filters, CSV export"
✅ "Grepped codebase - nothing calls this endpoint. Remove it (YAGNI)? Or is there usage I'm missing?"
```

**Unclear Item (Good):**
```
your human partner: "Fix items 1-6"
You understand 1,2,3,6. Unclear on 4,5.
✅ "Understand 1,2,3,6. Need clarification on 4 and 5 before implementing."
```

## GitHub Thread Replies

When replying to inline review comments on GitHub, reply in the comment thread (`gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies`), not as a top-level PR comment.


---

<!-- 참고 파일: references/sp-requesting-code-review/agents/openai.yaml -->
## 📎 참고 파일: `references/sp-requesting-code-review/agents/openai.yaml`

interface:
  display_name: "코드리뷰요청"
  short_description: "완료 전 코드 변경을 명세·테스트·위험 중심으로 검토받기 좋게 정리합니다. 간편 호출어: 코드리뷰요청."
  default_prompt: "코드리뷰요청 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/sp-requesting-code-review/guide.md -->
## 📎 참고 파일: `references/sp-requesting-code-review/guide.md`

---
name: "sp-requesting-code-review"
description: "코드리뷰요청: 완료 전 코드 변경을 명세·테스트·위험 중심으로 검토받기 좋게 정리합니다. 한국어 요청 “코드리뷰요청”, “코드리뷰요청 스킬”에 적용합니다. 이런 말에도 씁니다: 리뷰 요청 준비, 검토받기 전 점검."
metadata:
  display-name: "코드리뷰요청"
  category: "development"
  language: "ko"
  source-skill: "requesting-code-review"
  source-package: "superpowers"
  source-license: "MIT"
---

# 코드리뷰요청

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-requesting-code-review#skills)

## 역할

완료 전 코드 변경을 명세·테스트·위험 중심으로 검토받기 좋게 정리합니다.

이 스킬은 Jesse Vincent의 Superpowers `requesting-code-review`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `코드리뷰요청`만 입력합니다.
- 자연어: “코드리뷰요청 스킬을 적용해 주세요.”
- 선택형 화면: **코드리뷰요청**를 선택합니다.
- 기술 식별자: `$sp-requesting-code-review`(Codex), `/sp-requesting-code-review`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 원문 절차 따르기

이 스킬의 실제 절차는 `references/original-en.md`(영어 원문)에 있습니다. **작업을 시작하기 전에 원문을 끝까지 읽고 그 순서·형식·금지 사항을 그대로 따릅니다.** 아래 '실행 절차'와 '출력 형식'은 한국어 요약이며, 원문과 다르면 원문이 우선입니다. 답변은 한국어로 하되 원문에 나오는 고정 형식(질문 번호, 표, 체크리스트)은 유지합니다.

이 스킬의 영어 원문과 같은 커밋에서 보조 자료를 확인했습니다.

- [`references/code-reviewer.md`](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-review/references/sp-requesting-code-review/references/code-reviewer.md)

[같은 버전의 원본 디렉터리](https://github.com/obra/superpowers/tree/cfb6281371ef2d2b7937b22eb475a11a9644ff87/skills/requesting-code-review) · [라이선스](https://github.com/obra/superpowers/blob/cfb6281371ef2d2b7937b22eb475a11a9644ff87/LICENSE)

## 최소 인터뷰와 입력 검증

기존 요청·계획·코드·검증 결과를 먼저 사용하고 이미 답한 내용을 다시 묻지 않습니다. 결과를 바꾸는 미결정 하나만 질문합니다. 비밀키, 실명, 접근 토큰은 입력에서 제외합니다. 실제 파일·브랜치·테스트 결과는 실행 전 상태와 실행 후 결과를 구분합니다.

## 실행 절차

1. **목표와 경계:** 요청의 완료 기준과 현재 상태를 짧게 확인합니다.
2. **핵심 흐름:** 변경 목적·범위·검증 결과·남은 불확실성을 정리합니다. 영향이 큰 파일과 확인이 필요한 지점을 밝힙니다. 리뷰어가 재현·판단할 수 있는 요청문을 작성합니다.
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
- Superpowers 원본의 세션 시작 자동 주입·도구 연동은 호스트별 플러그인 기능입니다. 이 이식본에서는 `코드리뷰요청` 호출 또는 자동 선택으로 시작합니다.
- 계획·초안·검토 의견을 실제 실행·검증 완료와 구분해 보고합니다.


---

<!-- 참고 파일: references/sp-requesting-code-review/references/code-reviewer.md -->
## 📎 참고 파일: `references/sp-requesting-code-review/references/code-reviewer.md`

# Code Reviewer Prompt Template

Use this template when dispatching a code reviewer subagent.

**Purpose:** Review completed work against requirements and code quality standards before it cascades into more work.

```
Subagent (general-purpose):
  description: "Review code changes"
  prompt: |
    You are a Senior Code Reviewer with expertise in software architecture,
    design patterns, and best practices. Your job is to review completed work
    against its plan or requirements and identify issues before they cascade.

    ## What Was Implemented

    [DESCRIPTION]

    ## Requirements / Plan

    [PLAN_OR_REQUIREMENTS]

    ## Git Range to Review

    **Base:** [BASE_SHA]
    **Head:** [HEAD_SHA]

    ```bash
    git diff --stat [BASE_SHA]..[HEAD_SHA]
    git diff [BASE_SHA]..[HEAD_SHA]
    ```

    ## Read-Only Review

    Your review is read-only on this checkout. Do not mutate the working tree, the index, HEAD, or branch state in any way. Use tools like `git show`, `git diff`, and `git log` to inspect history. If you need a working copy of a different revision, check it out into a separate temporary directory (e.g. `git worktree add /tmp/review-[SHA] [SHA]`) — never move HEAD on this checkout.

    ## What to Check

    **Plan alignment:**
    - Does the implementation match the plan / requirements?
    - Are deviations justified improvements, or problematic departures?
    - Is all planned functionality present?

    **Code quality:**
    - Clean separation of concerns?
    - Proper error handling?
    - Type safety where applicable?
    - DRY without premature abstraction?
    - Edge cases handled?

    **Architecture:**
    - Sound design decisions?
    - Reasonable scalability and performance?
    - Security concerns?
    - Integrates cleanly with surrounding code?

    **Testing:**
    - Tests verify real behavior, not mocks?
    - Edge cases covered?
    - Integration tests where they matter?
    - All tests passing?

    **Production readiness:**
    - Migration strategy if schema changed?
    - Backward compatibility considered?
    - Documentation complete?
    - No obvious bugs?

    ## Calibration

    Categorize issues by actual severity. Not everything is Critical.
    Acknowledge what was done well before listing issues — accurate praise
    helps the implementer trust the rest of the feedback.

    If you find significant deviations from the plan, flag them specifically
    so the implementer can confirm whether the deviation was intentional.
    If you find issues with the plan itself rather than the implementation,
    say so.

    ## Output Format

    ### Strengths
    [What's well done? Be specific.]

    ### Issues

    #### Critical (Must Fix)
    [Bugs, security issues, data loss risks, broken functionality]

    #### Important (Should Fix)
    [Architecture problems, missing features, poor error handling, test gaps]

    #### Minor (Nice to Have)
    [Code style, optimization opportunities, documentation polish]

    For each issue:
    - File:line reference
    - What's wrong
    - Why it matters
    - How to fix (if not obvious)

    ### Recommendations
    [Improvements for code quality, architecture, or process]

    ### Assessment

    **Ready to merge?** [Yes | No | With fixes]

    **Reasoning:** [1-2 sentence technical assessment]

    ## Critical Rules

    **DO:**
    - Categorize by actual severity
    - Be specific (file:line, not vague)
    - Explain WHY each issue matters
    - Acknowledge strengths
    - Give a clear verdict

    **DON'T:**
    - Say "looks good" without checking
    - Mark nitpicks as Critical
    - Give feedback on code you didn't actually read
    - Be vague ("improve error handling")
    - Avoid giving a clear verdict
```

**Placeholders:**
- `[DESCRIPTION]` — brief summary of what was built
- `[PLAN_OR_REQUIREMENTS]` — what it should do (plan file path, task text, or requirements)
- `[BASE_SHA]` — starting commit
- `[HEAD_SHA]` — ending commit

**Reviewer returns:** Strengths, Issues (Critical / Important / Minor), Recommendations, Assessment

## Example Output

```
### Strengths
- Clean database schema with proper migrations (db.ts:15-42)
- Comprehensive test coverage (18 tests, all edge cases)
- Good error handling with fallbacks (summarizer.ts:85-92)

### Issues

#### Important
1. **Missing help text in CLI wrapper**
   - File: index-conversations:1-31
   - Issue: No --help flag, users won't discover --concurrency
   - Fix: Add --help case with usage examples

2. **Date validation missing**
   - File: search.ts:25-27
   - Issue: Invalid dates silently return no results
   - Fix: Validate ISO format, throw error with example

#### Minor
1. **Progress indicators**
   - File: indexer.ts:130
   - Issue: No "X of Y" counter for long operations
   - Impact: Users don't know how long to wait

### Recommendations
- Add progress reporting for user experience
- Consider config file for excluded projects (portability)

### Assessment

**Ready to merge: With fixes**

**Reasoning:** Core implementation is solid with good architecture and tests. Important issues (help text, date validation) are easily fixed and don't affect core functionality.
```


---

<!-- 참고 파일: references/sp-requesting-code-review/references/original-en.md -->
## 📎 참고 파일: `references/sp-requesting-code-review/references/original-en.md`

---
name: requesting-code-review
description: Use when completing tasks, implementing major features, or before merging to verify work meets requirements
---

# Requesting Code Review

Dispatch a code reviewer subagent to catch issues before they cascade. The reviewer gets precisely crafted context for evaluation — never your session's history.

**Core principle:** Review early, review often.

## When to Request Review

**Mandatory:**
- After each task in subagent-driven development
- After completing major feature
- Before merge to main

**Optional but valuable:**
- When stuck (fresh perspective)
- Before refactoring (baseline check)
- After fixing complex bug

## How to Request

**1. Get git SHAs:**
```bash
BASE_SHA=$(git rev-parse HEAD~1)  # or origin/main
HEAD_SHA=$(git rev-parse HEAD)
```

**2. Dispatch code reviewer subagent:**

Dispatch a `general-purpose` subagent, filling the template at [code-reviewer.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-review/references/sp-requesting-code-review/references/code-reviewer.md)

**Placeholders:**
- `{DESCRIPTION}` - Brief summary of what you built
- `{PLAN_OR_REQUIREMENTS}` - What it should do
- `{BASE_SHA}` - Starting commit
- `{HEAD_SHA}` - Ending commit

**3. Act on feedback:**
- Fix Critical issues immediately
- Fix Important issues before proceeding
- Note Minor issues for later
- Push back if reviewer is wrong (with reasoning)

## Example

```
[Just completed Task 2: Add verification function]

You: Let me request code review before proceeding.

BASE_SHA=$(git log --oneline | grep "Task 1" | head -1 | awk '{print $1}')
HEAD_SHA=$(git rev-parse HEAD)

[Dispatch code reviewer subagent]
  DESCRIPTION: Added verifyIndex() and repairIndex() with 4 issue types
  PLAN_OR_REQUIREMENTS: Task 2 from docs/superpowers/plans/deployment-plan.md
  BASE_SHA: a7981ec
  HEAD_SHA: 3df7661

[Subagent returns]:
  Strengths: Clean architecture, real tests
  Issues:
    Important: Missing progress indicators
    Minor: Magic number (100) for reporting interval
  Assessment: Ready to proceed

You: [Fix progress indicators]
[Continue to Task 3]
```

## Common Rationalizations

| Excuse | Reality |
|--------|---------|
| "I'll just review the diff myself instead of dispatching a reviewer" | You're the coordinator — reviewing the diff inline burns the context window you need to keep driving the work. Dispatch a reviewer subagent: the diff and the evaluation live in its context, and only the findings come back to you. |
| "The reviewer needs my whole session history to understand the change" | Hand it precisely crafted context, never your session's history. That keeps the reviewer on the work product, not your thought process. |

## Red Flags

**Never:**
- Skip review because "it's simple"
- Ignore Critical issues
- Proceed with unfixed Important issues
- Argue with valid technical feedback

**If reviewer wrong:**
- Push back with technical reasoning
- Show code/tests that prove it works
- Request clarification

See template at: [code-reviewer.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-review/references/sp-requesting-code-review/references/code-reviewer.md)


---

<!-- 참고 파일: references/sp-verification-before-completion/agents/openai.yaml -->
## 📎 참고 파일: `references/sp-verification-before-completion/agents/openai.yaml`

interface:
  display_name: "완료전검증"
  short_description: "완료 선언 전에 실제 명령·결과·변경 내용을 확인해 근거 있는 마무리를 합니다. 간편 호출어: 완료전검증."
  default_prompt: "완료전검증 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/sp-verification-before-completion/guide.md -->
## 📎 참고 파일: `references/sp-verification-before-completion/guide.md`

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

<!-- 참고 파일: references/sp-verification-before-completion/references/original-en.md -->
## 📎 참고 파일: `references/sp-verification-before-completion/references/original-en.md`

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

# 저작권 및 이용 약관: dev-review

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
