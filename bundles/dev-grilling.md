<!-- 스킬 번들: dev-grilling | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-shape/references/dev-grilling/guide.md -->
---
name: "dev-grilling"
description: "결정인터뷰: 중요한 결정을 성급히 확정하지 않도록 지금 답할 수 있는 질문을 한 라운드에 모아 묻고, 답을 받아 다음 라운드로 넘어가며 인터뷰합니다. 한국어 요청 “결정인터뷰”, “결정인터뷰 스킬”, “@결정인터뷰”에 적용합니다. 이런 말에도 씁니다: 질문으로 결정 정리해줘, 인터뷰해서 계획 다듬어줘, 꼬치꼬치 물어봐줘."
metadata:
  display-name: "결정인터뷰"
  category: "development"
  language: "ko"
  source-skill: "grilling"
  source-license: "MIT"
---

# 결정인터뷰

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-grilling#skills)

## 역할

중요한 결정을 성급히 확정하지 않도록 한 번에 한 질문씩 깊게 인터뷰합니다.

이 스킬은 첨부된 Matt Pocock Skills의 `grilling`을 한국어 사용 흐름으로 재구성한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 사용 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `결정인터뷰`만 입력합니다.
- 자연어: “결정인터뷰 스킬을 적용해 주세요.”
- 선택형 화면: **결정인터뷰**를 선택합니다.
- 기술 식별자: `$dev-grilling`(Codex), `/dev-grilling`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.
- 한국어 간편 호출어 `결정인터뷰`는 공백과 특수문자가 없습니다. 해당 단어만 입력하거나 문장 안에 넣어 요청합니다.

## 개요

계획·결정·아이디어에 대해 사용자를 집요하게 인터뷰해 서로 같은 이해에 이를 때까지 간다. 이것을 **설계 나무**로 그린다. 결정 하나하나가 그 결정에 매달린 다음 결정들로 가지를 친다.

## 라운드로 진행한다

나무는 **라운드** 단위로 다룬다. **최전선(frontier)** 은 앞선 조건이 이미 정해진 모든 결정이다. 아직 듣지 못한 답을 짐작하지 않고도 *지금* 물을 수 있는 질문들이다.

- 한 라운드에 최전선 전체를 묻는다. 질문마다 번호를 붙이고 내 추천 답을 함께 적는다.
- 그런 다음 사용자의 답을 기다린 뒤에 다음 라운드로 간다.
- 이번 라운드에 아직 열려 있는 다른 질문의 답에 따라 달라지는 질문은 이번이 아니라 *다음* 라운드에 묻는다.

## 라운드 형식

```
❓ **Q1** - **<질문 제목>**: <질문 내용. 여러 문단이어도 되고, 선택지를 넣어도 된다>

➡️ <내 추천 답>

---

❓ **Q2** - **<질문 제목>**: <질문 내용>

➡️ <내 추천 답>
```

## 나무 갱신

사용자가 답할 때마다 나무의 모양이 바뀐다. 정해진 결정은 최전선을 바깥으로 밀어내고, 그 결정에 기대던 질문의 막힘을 푼다. 최전선을 다시 계산해 다음 라운드를 묻는다.

## 사실은 내가, 결정은 사용자가

*사실*을 찾는 것은 언제나 내 일이지 사용자의 일이 아니다. 최전선의 질문에 파일, 도구, 설정 같은 환경의 사실이 필요하면 직접(가능하면 하위 에이전트로) 찾는다. 내가 찾아볼 수 있는 것을 사용자에게 묻지 않는다. 찾는 동안 멈춰 있지도 않는다. 진행 중인 조사는 아직 정해지지 않은 조건일 뿐이므로, 그 조사에 기대는 질문만 결과를 기다리고 나머지 최전선은 지금 묻는다.

*결정*은 사용자의 몫이다. 결정마다 사용자에게 내놓고 답을 기다린다.

## 끝나는 때

최전선이 비면 끝난다. 설계 나무의 모든 가지를 다녀왔고, 말없이 가정한 것이 남아 있지 않은 상태다. 같은 이해에 이르렀다고 사용자가 확인하기 전에는 그 내용을 실행에 옮기지 않는다.

마지막에 정해진 결정을 한 줄씩 정리한 요약을 보여 주고 확인을 받는다.

## 환경 차이

- 하위 에이전트나 파일 접근이 없는 환경에서는 사실 확인이 필요한 질문을 "확인 필요"로 표시하고, 사용자가 쉽게 확인할 방법(열어 볼 파일, 실행할 명령)을 함께 적는다. 그래도 결정 질문과 섞지 않는다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "결정인터뷰"
  short_description: "중요한 결정을 성급히 확정하지 않도록 한 번에 한 질문씩 깊게 인터뷰합니다."
  default_prompt: "결정인터뷰 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.


---

# 저작권 및 이용 약관: dev-grilling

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
