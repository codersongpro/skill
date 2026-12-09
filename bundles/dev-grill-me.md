<!-- 스킬 번들: dev-grill-me | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-shape/references/dev-grill-me/guide.md -->
---
name: "dev-grill-me"
description: "아이디어검토: 아이디어·계획·문서를 라운드별 질문으로 집요하게 파고들어 결정을 하나씩 확정합니다. 한국어 요청 “아이디어검토”, “아이디어검토 스킬”, “@아이디어검토”에 적용합니다. 이런 말에도 씁니다: 내 아이디어 검증해줘, 계획 허점 찾아줘, 날카롭게 따져줘."
metadata:
  display-name: "아이디어검토"
  category: "development"
  language: "ko"
  source-skill: "grill-me"
  source-license: "MIT"
---

# 아이디어검토

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-grill-me#skills)

## 역할

아이디어·계획·문서를 가정과 위험 중심으로 검토해 더 단단하게 만듭니다.

이 스킬은 첨부된 Matt Pocock Skills의 `grill-me`을 한국어 사용 흐름으로 재구성한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 사용 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `아이디어검토`만 입력합니다.
- 자연어: “아이디어검토 스킬을 적용해 주세요.”
- 선택형 화면: **아이디어검토**를 선택합니다.
- 기술 식별자: `$dev-grill-me`(Codex), `/dev-grill-me`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.
- 한국어 간편 호출어 `아이디어검토`는 공백과 특수문자가 없습니다. 해당 단어만 입력하거나 문장 안에 넣어 요청합니다.

## 이 스킬의 원래 동작

원문(`references/original-en.md`)은 '결정인터뷰'(dev-grilling) 스킬을 부르는 한 줄짜리 진입점이다. 어느 AI에서나 똑같이 쓰도록 그 절차를 아래에 그대로 옮겨 둔다. 아이디어·계획·문서를 받으면 바로 첫 라운드를 시작한다.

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
  display_name: "아이디어검토"
  short_description: "아이디어·계획·문서를 가정과 위험 중심으로 검토해 더 단단하게 만듭니다."
  default_prompt: "아이디어검토 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
---

Call the Skill tool with "grilling".


---

# 저작권 및 이용 약관: dev-grill-me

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
