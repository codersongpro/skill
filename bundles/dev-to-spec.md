<!-- 스킬 번들: dev-to-spec | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/prd/references/dev-to-spec/guide.md -->
---
name: "dev-to-spec"
description: "구현명세작성: 모호한 요청을 개발 가능한 문제 정의·해결안·사용자 이야기·검증 기준으로 정리합니다. 한국어 요청 “구현명세작성”, “구현명세작성 스킬”, “@구현명세작성”에 적용합니다. 이런 말에도 씁니다: 명세서 써줘, PRD로 정리, 요구사항 문서화, 기획을 스펙으로."
metadata:
  display-name: "구현명세작성"
  category: "development"
  language: "ko"
  source-skill: "to-spec"
  source-license: "MIT"
---

# 구현명세작성

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-to-spec#skills)

## 역할

모호한 요청을 개발 가능한 문제 정의·해결안·사용자 이야기·검증 기준으로 정리합니다.

이 스킬은 첨부된 Matt Pocock Skills의 `to-spec`을 한국어 사용 흐름으로 재구성한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 사용 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `구현명세작성`만 입력합니다.
- 자연어: “구현명세작성 스킬을 적용해 주세요.”
- 선택형 화면: **구현명세작성**를 선택합니다.
- 기술 식별자: `$dev-to-spec`(Codex), `/dev-to-spec`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.
- 한국어 간편 호출어 `구현명세작성`는 공백과 특수문자가 없습니다. 해당 단어만 입력하거나 문장 안에 넣어 요청합니다.

## 개요

이 스킬은 지금까지의 대화 맥락과 코드베이스 이해를 바탕으로 명세를 만든다. 사용자를 **인터뷰하지 않는다.** 이미 아는 것을 종합하기만 한다.

이슈 트래커와 분류 라벨 정보가 주어져 있어야 한다. 없으면 사용자에게 `개발스킬설정안내`(dev-setup-matt-pocock-skills)를 먼저 실행하라고 알린다.

## 절차

1. 아직 보지 않았다면 저장소를 살펴 코드베이스의 현재 상태를 이해한다. 명세 전체에서 프로젝트 도메인 용어집의 말을 쓰고, 건드리는 영역의 ADR(구조 결정 기록)을 존중한다.

2. 기능을 테스트할 이음매(seam)를 스케치한다. 새 이음매보다 기존 이음매를 우선한다. 가능한 가장 높은 이음매를 쓴다. 새 이음매가 필요하면 가능한 가장 높은 지점에 제안한다. 코드베이스를 가로지르는 이음매는 적을수록 좋다. 이상적인 수는 하나다.

   이 이음매가 기대와 맞는지 사용자에게 확인한다. (이 스킬에서 묻는 것은 이것 하나뿐이다.)

3. 아래 틀로 명세를 쓰고 프로젝트 이슈 트래커에 올린다. `ready-for-agent` 분류 라벨을 붙인다. 추가 분류는 필요 없다.

## 명세 틀

```markdown
## 문제 정의

사용자가 겪는 문제를 사용자 관점에서.

## 해결책

문제의 해결책을 사용자 관점에서.

## 사용자 이야기

번호를 붙인 **긴** 사용자 이야기 목록. 각 이야기는 다음 형식으로 쓴다.

1. <행위자>로서, 나는 <기능>을 원한다. 그래야 <이익>을 얻을 수 있다.

예)
1. 모바일 은행 고객으로서, 나는 내 계좌 잔액을 보고 싶다. 그래야 지출을 더 잘 판단할 수 있다.

이 목록은 기능의 모든 측면을 다룰 만큼 아주 넓어야 한다.

## 구현 결정

내린 구현 결정의 목록. 다음을 포함할 수 있다.

- 만들거나 고칠 모듈
- 고칠 모듈의 인터페이스
- 개발자가 밝힌 기술적 설명
- 구조 결정
- 스키마 변경
- API 계약
- 구체적인 상호작용

구체적인 파일 경로나 코드 조각은 넣지 **않는다.** 금방 낡을 수 있다.

예외: 프로토타입이 만든 코드 조각이 글보다 결정을 더 정확히 담고 있다면(상태 기계, 리듀서, 스키마, 타입 모양) 해당 결정 안에 넣고, 프로토타입에서 왔다고 짧게 적는다. 동작하는 데모가 아니라 결정이 담긴 부분만 남긴다.

## 테스트 결정

내린 테스트 결정의 목록. 포함할 것:

- 좋은 테스트의 조건 (구현 세부가 아니라 바깥 동작만 테스트)
- 테스트할 모듈
- 참고할 기존 테스트 (코드베이스의 비슷한 테스트)

## 범위 밖

이 명세에서 다루지 않는 것.

## 추가 메모

기능에 대한 그 밖의 메모.
```

## 환경 차이

- 이슈 트래커에 올릴 수 없는 환경이면 명세를 하나의 마크다운 블록으로 주고, 이슈 제목과 붙일 라벨(`ready-for-agent`)을 함께 적어 사용자가 복사해 올리게 한다.
- 코드베이스를 볼 수 없는 채팅 환경이면 대화에 나온 정보만으로 쓰고, 코드에서 확인해야 할 가정은 '추가 메모'에 따로 적는다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "구현명세작성"
  short_description: "모호한 요청을 개발 가능한 문제 정의·해결안·사용자 이야기·검증 기준으로 정리합니다."
  default_prompt: "구현명세작성 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below, then publish it to the project issue tracker. Apply the `ready-for-agent` triage label - no need for additional triage.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>


---

# 저작권 및 이용 약관: dev-to-spec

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
