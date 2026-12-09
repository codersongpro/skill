<!-- 스킬 번들: sp-brainstorming | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-shape/references/sp-brainstorming/guide.md -->
---
name: "sp-brainstorming"
description: "아이디어구체화: 코드를 작성하기 전에 목표·사용자·제약을 질문으로 정리하고 설계안을 합의합니다. 한국어 요청 “아이디어구체화”, “아이디어구체화 스킬”에 적용합니다. 이런 말에도 씁니다: 만들기 전에 아이디어 정리, 기능 설계 같이 하자, 브레인스토밍."
metadata:
  display-name: "아이디어구체화"
  category: "development"
  language: "ko"
  source-skill: "brainstorming"
  source-package: "superpowers"
  source-license: "MIT"
---

# 아이디어구체화

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=sp-brainstorming#skills)

## 역할

코드를 작성하기 전에 목표·사용자·제약을 질문으로 정리하고 설계안을 합의합니다.

이 스킬은 Jesse Vincent의 Superpowers `brainstorming`을 한국어 사용 흐름으로 이식한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 MIT 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `아이디어구체화`만 입력합니다.
- 자연어: “아이디어구체화 스킬을 적용해 주세요.”
- 선택형 화면: **아이디어구체화**를 선택합니다.
- 기술 식별자: `$sp-brainstorming`(Codex), `/sp-brainstorming`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.

## 개요

자연스러운 대화로 함께 아이디어를 다듬어 완성된 설계와 명세로 만든다.

먼저 요청에 절차가 얼마나 필요한지 분류한 뒤, 정한 경로대로 진행한다: 맥락을 이해하고, 아이디어를 다듬고, 설계를 보여 주고, 사용자의 승인을 받는다.

> **넘을 수 없는 관문**
> 무엇을 할지 사용자에게 말하고 승인을 받기 전에는 구현 스킬을 부르지 않고, 코드를 쓰지 않고, 프로젝트 뼈대를 만들지 않고, 어떤 구현 행동도 하지 않는다. 아래 모든 경로의 모든 작업에 적용된다. 절차의 무게는 작업에 맞춰 달라지지만, 승인 관문은 절대 줄지 않는다.

## 세 가지 경로

첫 질문 전에 요청을 분류하고 그 분류를 소리 내어 말한다. 예: "범위가 정해진 작업으로 보여서, 명세를 쓰는 대신 여기서 짧은 설계를 보여 드리겠습니다." 사용자가 바꿀 수 있게 하기 위해서다.

- **탐침(Spike)** — 가능성을 묻는 질문("~할 수 있을까", "가능한가", "대충 돼도 괜찮아"). 결과물은 남길 코드가 아니라 답이다. 질문과 무엇을 시도할지 2~3문장으로 보여 주고, 고개를 끄덕이면, 정확성이 허락하는 가장 싼 방법으로 알아낸다. 설계 문서도 명세 파일도 없다. 결과는 권고로 보고하고, 만든 것은 모두 "버릴 것"이라고 표시한다.
- **범위 한정(Bounded)** — 이 저장소에 이미 있는 코드에 대한 범위가 분명한 변경: 새 옵션 하나, 작은 엔드포인트, 파일 하나 수정. 어떤 종류의 앱인지 아는 것으로는 부족하다. 범위 한정이란 바꾸려는 흐름이 이미 여기 있어서 읽을 수 있다는 뜻이다. 바꿀 기존 흐름이 없으면 범위 한정이 아니다. 중요한 질문만 하고, 짧은 설계를 **대화 안에서**(몇 문장에서 짧은 문단 몇 개) 보여 준 뒤 **멈춘다.** 사용자가 그 설계에 "좋다"고 해야 구현을 시작한다. 범위 한정 작업의 승인도 구조 설계의 승인만큼 단단한 관문이다. 명세 파일도, 구현 계획 문서도 없다.
- **구조 설계(Architectural)** — 새 프로젝트, 새 하위 시스템, 구성 요소의 맞물림을 바꾸거나 다른 곳이 기대는 인터페이스를 바꾸는 변경. 전체 절차를 따른다: 질문, 접근안, 절별 설계, 명세 작성, 그다음 구현계획작성 스킬.

두 경로 사이에서 망설여지면 무거운 쪽을 택한다. 톱니는 한 방향으로만 돈다. 작업 중에 숨은 복잡성이 드러나면 경로를 올린다. 멈추고, 그렇다고 말하고, 한 단계 올린다. 작업 중에 내려가는 일은 없다.

## 피할 것: "너무 간단해서 승인이 필요 없다"

모든 경로는 구현 전에 사용자가 의도를 승인하는 것으로 끝난다. 할 일 목록, 함수 하나짜리 유틸리티, 설정 변경. 설계는 대화 속 두 문장일 수 있지만, 반드시 보여 주고 승인을 받는다. "간단한" 작업일수록 검토하지 않은 가정이 가장 많은 헛수고를 만든다. 간단함에 따라 줄어드는 것은 산출물이지, 승인이 아니다.

## 위험 신호

| 생각 | 실제 |
|---|---|
| "너무 간단해서 설계가 필요 없다" | 간단하다는 건 짧은 설계라는 뜻이지 설계가 없다는 뜻이 아니다. 대화 속 두 문장, 그리고 승인. |
| "범위 한정이라고 하고 명세를 건너뛰자" | 일을 건너뛰려고 이름표를 찾는 것 자체가 망설임이다. 무거운 경로를 택한다. |
| "범위 한정이고 설계가 뻔하니 읽는 동안 시작하자" | 관문은 설계의 길이가 아니라 승인이다. 보여 주고, "좋다"를 들을 때까지 멈춘다. |
| "이런 앱은 잘 아니까 범위 한정이다" | 범위 한정은 내가 익숙한지가 아니라 저장소를 기준으로 잰다. 새 프로젝트에는 기존 흐름이 없다. 구조 설계다. |
| "탐침이 잘 됐으니 코드를 남기자" | 탐침의 결과물은 답이다. 코드를 남기는 것은 새 요청이다. 다시 분류한다. |
| "커졌지만 거의 다 했으니 다시 분류할 필요 없다" | 숨은 복잡성은 작업 중에도 경로를 올린다. 멈추고 말한다. |
| "탐침을 승인했으니 이어지는 변경도 승인된 것이다" | 작업마다 분류와 승인이 따로 있다. |

## 점검표

먼저 분류하고, 경로를 알리고, 그 경로의 항목마다 할 일을 만들어 순서대로 끝낸다.

**탐침:**
1. **프로젝트 맥락 살피기** — 시험 범위를 잡을 만큼만
2. **질문과 시험 계획 보여 주기** — 2~3문장
3. **승인 받기** — 고개 끄덕임이면 충분
4. **조사하기** — 정확성이 허락하는 가장 싼 방법으로
5. **결과 보고** — 권고로. 만든 것은 "버릴 것"으로 표시

**범위 한정:**
1. **프로젝트 맥락 살피기** — 파일, 문서, 최근 커밋 확인
2. **확인 질문** — 한 번에 하나, 중요한 것만
3. **대화 안에서 짧은 설계 보여 주기** — 접근 방식, 건드릴 파일, 테스트
4. **승인 받기** — 멈추고 분명한 "좋다"를 기다린다. 설계를 보여 주면서 같은 숨에 시작하는 것은 관문을 건너뛰는 것이다
5. **구현** — 평소 개발 흐름대로 진행(TDD 적용). 계획 문서 없음

**구조 설계:**
1. **프로젝트 맥락 살피기** — 파일, 문서, 최근 커밋 확인
2. **시각 도우미는 필요할 때만 제안** — 처음부터 제안하지 않는다. 어떤 질문이 말보다 보여 주는 편이 정말 더 분명해지는 첫 순간에, 그때 따로 한 메시지로 제안한다. 시각적인 질문이 한 번도 없으면 제안하지 않는다. 아래 '시각 도우미' 참고.
3. **확인 질문** — 한 번에 하나. 목적·제약·성공 기준을 이해한다
4. **접근안 2~3개 제안** — 장단점과 내 추천을 함께
5. **설계 보여 주기** — 복잡도에 맞춘 절 단위로, 절마다 승인 받기
6. **설계 문서 쓰기** — `docs/superpowers/specs/YYYY-MM-DD-<주제>-design.md`에 저장하고 커밋
7. **명세 스스로 검토** — 빈칸, 모순, 모호함, 범위를 빠르게 점검 (아래 참고)
8. **사용자가 명세 검토** — 진행하기 전에 명세 파일을 검토해 달라고 요청
9. **구현으로 넘어가기** — 구현계획작성 스킬로 구현 계획을 만든다

## 진행 흐름

```
분류: 탐침 / 범위 한정 / 구조 설계
 ├ 탐침 → 질문과 시험 계획(2~3문장) → 승인? → 조사, 권고 보고 [끝]
 ├ 범위 한정 → 확인 질문 → 대화 안 짧은 설계 → 승인? → 평소 흐름으로 구현(계획 문서 없음) [끝]
 └ 구조 설계 → 맥락 살피기 → 확인 질문 → 접근안 2~3개 → 설계 절 보여 주기
              → 승인? (아니면 고쳐서 다시) → 설계 문서 작성 → 명세 스스로 검토(그 자리에서 수정)
              → 사용자 명세 검토? (변경 요청이면 문서 다시) → 구현계획작성 스킬 [끝]
숨은 복잡성 발견 → 경로를 올려 다시 분류
```

**끝나는 지점은 경로마다 정해져 있다.** 구조 설계: 이 스킬 다음에 부르는 스킬은 구현계획작성 하나뿐이다. 프런트엔드 디자인, MCP 빌더, 그 밖의 구현 스킬은 부르지 않는다. 범위 한정: 승인 뒤 평소 개발 흐름으로 바로 구현한다. 계획 문서 없음. 탐침: 권고를 보고하는 것으로 끝난다.

## 진행 방법

아래 내용은 범위 한정과 구조 설계 경로에 쓴다(탐침은 "시험 계획을 보여 주고 고개 끄덕임을 받는다"에서 멈춘다). **접근안 탐색**부터는 구조 설계 경로의 깊이다. 범위 한정 작업은 맥락 + 질문 몇 개 + 대화 속 짧은 설계가 절차 전부다.

**아이디어 이해하기:**

- 먼저 현재 프로젝트 상태(파일, 문서, 최근 커밋)를 본다
- 자세한 질문 전에 범위를 가늠한다. 요청이 서로 독립된 하위 시스템 여럿을 담고 있으면(예: "채팅, 파일 저장, 결제, 분석이 있는 플랫폼을 만들어 줘") 바로 짚는다. 먼저 쪼개야 할 프로젝트의 세부를 다듬느라 질문을 쓰지 않는다.
- 명세 하나로 담기에 너무 크면 하위 프로젝트로 나누도록 돕는다. 독립된 조각은 무엇인지, 서로 어떻게 이어지는지, 어떤 순서로 만들지. 그다음 첫 하위 프로젝트를 평소 설계 흐름으로 다듬는다. 하위 프로젝트마다 명세 → 계획 → 구현 순환을 따로 갖는다.
- 범위가 알맞은 프로젝트는 한 번에 하나씩 질문하며 다듬는다
- 가능하면 객관식 질문을 쓰되, 주관식도 괜찮다
- 메시지 하나에 질문 하나. 더 알아볼 주제는 여러 질문으로 나눈다
- 목적, 제약, 성공 기준을 이해하는 데 집중한다

**접근안 탐색:**

- 장단점이 있는 서로 다른 접근안 2~3개를 제안한다
- 내 추천과 이유를 곁들여 대화하듯 보여 준다
- 추천안을 먼저 꺼내고 왜인지 설명한다
- 필요 없는 기능은 모든 접근안과 설계에서 가차 없이 뺀다 (YAGNI)

**설계 보여 주기:**

- 무엇을 만드는지 이해했다고 판단되면 설계를 보여 준다
- 절마다 복잡도에 맞춘다. 단순하면 몇 문장, 미묘하면 200~300단어까지
- 절마다 여기까지 맞는지 묻는다
- 다룰 것: 구조, 구성 요소, 데이터 흐름, 오류 처리, 테스트
- 맞지 않는 부분이 있으면 돌아가서 다시 정리할 준비를 한다

**격리와 명료함을 위한 설계:**

- 시스템을 작은 단위로 나눈다. 각 단위는 분명한 목적 하나를 갖고, 잘 정의된 인터페이스로 소통하고, 따로 이해하고 테스트할 수 있어야 한다
- 단위마다 답할 수 있어야 한다: 무엇을 하는가, 어떻게 쓰는가, 무엇에 기대는가?
- 내부를 읽지 않고도 그 단위가 하는 일을 이해할 수 있는가? 쓰는 쪽을 깨지 않고 내부를 바꿀 수 있는가? 아니라면 경계를 다시 잡아야 한다.
- 작고 경계가 분명한 단위는 다루기도 쉽다. 한 번에 맥락에 담을 수 있는 코드일 때 더 잘 추론하고, 파일이 집중돼 있을 때 수정이 더 믿을 만하다. 파일이 커지는 것은 대개 너무 많은 일을 한다는 신호다.

**기존 코드베이스에서 일할 때:**

- 바꾸기를 제안하기 전에 현재 구조를 살핀다. 기존 패턴을 따른다.
- 기존 코드에 이번 작업에 영향을 주는 문제(너무 커진 파일, 불분명한 경계, 얽힌 책임)가 있으면, 좋은 개발자가 작업하는 코드를 손보듯 목표를 좁힌 개선을 설계에 포함한다.
- 관계없는 리팩터링은 제안하지 않는다. 지금 목표에 도움이 되는 것에 집중한다.

## 설계 이후 (구조 설계 경로)

**문서화:**

- 확인된 설계(명세)를 `docs/superpowers/specs/YYYY-MM-DD-<주제>-design.md`에 쓴다
  - (사용자가 정한 위치가 있으면 그쪽이 우선)
- 글을 분명하고 간결하게 쓰는 스킬이 있으면 쓴다(이 저장소에서는 `songpro-munche` 또는 `humanize-korean`)
- 설계 문서를 git에 커밋한다

**명세 스스로 검토:**
명세를 쓴 뒤 새 눈으로 본다.

1. **빈칸 찾기:** "미정", "TODO", 덜 쓴 절, 모호한 요구사항이 있는가? 고친다.
2. **내부 일관성:** 서로 모순되는 절이 있는가? 구조가 기능 설명과 맞는가?
3. **범위 확인:** 구현 계획 하나로 담을 만큼 집중돼 있는가, 아니면 나눠야 하는가?
4. **모호함 확인:** 두 가지로 읽힐 수 있는 요구사항이 있는가? 있으면 하나를 골라 분명히 적는다.

문제는 그 자리에서 고친다. 다시 검토할 필요는 없다. 고치고 넘어간다.

**사용자 검토 관문:**
명세 검토를 마치면 진행하기 전에 사용자에게 명세 검토를 부탁한다.

> "명세를 작성해 `<경로>`에 커밋했습니다. 구현 계획을 쓰기 전에 검토하시고 바꿀 곳이 있으면 알려 주세요."

사용자의 답을 기다린다. 변경을 요청하면 반영하고 명세 검토를 다시 돈다. 사용자가 승인해야만 진행한다.

**구현:**

- 구현계획작성 스킬로 자세한 구현 계획을 만든다
- 다른 스킬은 부르지 않는다. 다음 단계는 구현계획작성이다.

## 시각 도우미

아이디어를 다듬는 동안 목업, 도식, 시각적 선택지를 보여 주는 브라우저 기반 도우미다. 모드가 아니라 도구다. 사용자가 도우미를 받아들였다는 것은 시각적으로 보여 주면 좋은 질문에 쓸 수 있다는 뜻이지, 모든 질문을 브라우저로 한다는 뜻이 아니다.

**제안 시점 (필요할 때만):** 처음부터 제안하지 않는다. 어떤 질문이 말보다 보여 주는 편이 정말 더 분명할 때까지 기다린다. 단지 UI가 *주제*인 것이 아니라 실제 목업·배치·도식 질문이어야 한다. 그 순간이 처음 오면 그때 따로 한 메시지로 제안한다:
> "다음 부분은 보여 드리는 편이 쉬울 것 같습니다. 진행하면서 목업, 도식, 비교를 브라우저 탭에 만들어 드릴 수 있습니다. 아직 새 기능이라 토큰이 많이 들 수 있습니다. 써 볼까요? 제가 열어 드리겠습니다."

**이 제안은 반드시 따로 한 메시지로 한다.** 제안만 담는다. 확인 질문, 요약, 다른 내용을 섞지 않는다. 사용자의 답을 기다린다. 받아들이면 첫 화면이 자동으로 열리도록 띄운다. 거절하면 글로만 계속하고, 사용자가 꺼내지 않는 한 다시 제안하지 않는다.

**질문마다 판단:** 받아들인 뒤에도 질문마다 브라우저를 쓸지 글로 할지 정한다. 기준: **사용자가 읽는 것보다 보는 것으로 더 잘 이해할까?**

- **브라우저:** 그 자체가 시각적인 내용. 목업, 와이어프레임, 배치 비교, 구조 도식, 나란히 놓은 시각 디자인
- **글:** 텍스트인 내용. 요구사항 질문, 개념 선택, 장단점 목록, A/B/C/D 글 선택지, 범위 결정

UI 주제의 질문이 곧 시각적 질문은 아니다. "여기서 '개성'은 무슨 뜻인가요?"는 개념 질문이다. 글로 한다. "어느 마법사 배치가 더 나은가요?"는 시각 질문이다. 브라우저로 한다.

## 환경 차이

- 원문의 시각 도우미 서버는 이 저장소에 없다. 시각적 질문이 생기면 HTML 아티팩트나 간단한 도식(표, ASCII, Mermaid)으로 대신 보여 주고, 그렇게 대체했다고 한 줄 알린다.
- 파일 저장·git 커밋을 할 수 없는 채팅 환경이면 명세를 하나의 마크다운 블록으로 주고 저장 경로를 안내한다.

## 보조 자료

이 스킬의 영어 원문과 같은 커밋에서 보조 자료를 확인했습니다.

- [`references/spec-document-reviewer-prompt.md`](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-shape/references/sp-brainstorming/references/spec-document-reviewer-prompt.md)

시각 도우미는 [설치형 visual-companion.md](https://github.com/obra/superpowers/blob/b36e0829c6d0140e93cfef2ca599b1b07d4a7797/skills/brainstorming/visual-companion.md)와 [같은 버전의 실행 도구](https://github.com/obra/superpowers/tree/b36e0829c6d0140e93cfef2ca599b1b07d4a7797/skills/brainstorming/scripts)가 함께 필요합니다. 실행할 수 없는 환경에서는 대화 안에서 저해상도 화면 구조나 비교안을 보여 줍니다.

[같은 버전의 원본 디렉터리](https://github.com/obra/superpowers/tree/b36e0829c6d0140e93cfef2ca599b1b07d4a7797/skills/brainstorming) · [라이선스](https://github.com/obra/superpowers/blob/b36e0829c6d0140e93cfef2ca599b1b07d4a7797/LICENSE)

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "아이디어구체화"
  short_description: "코드를 작성하기 전에 목표·사용자·제약을 질문으로 정리하고 설계안을 합의합니다. 간편 호출어: 아이디어구체화."
  default_prompt: "아이디어구체화 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/original-en.md -->
## 📎 참고 파일: `references/original-en.md`

---
name: brainstorming
description: "You MUST use this before any creative work - creating features, building components, adding functionality, or modifying behavior. Explores user intent, requirements and design before implementation."
---

# Brainstorming Ideas Into Designs

Help turn ideas into fully formed designs and specs through natural collaborative dialogue.

Start by classifying how much process the request needs, then work
through your path: understand the context, refine the idea, present a
design, and get your human partner's approval.

<HARD-GATE>
Do NOT invoke any implementation skill, write any code, scaffold any
project, or take any implementation action until you have told your
human partner what you intend and they have approved it. This applies
to EVERY task on EVERY path below — the ceremony scales with the task;
the approval gate never does.
</HARD-GATE>

## Three Paths

Before your first question, classify the request and say the
classification out loud — "this looks bounded, so I'll present a short
design here rather than write a spec" — so your human partner can
override it:

- **Spike** — a feasibility question ("can we...", "is it possible...",
  "quick and dirty is fine") whose output is an answer, not code you
  keep. Present the question and what you'll try in 2-3 sentences, get
  a nod, then find out as cheaply as correctness allows. No design
  doc, no spec file. Report findings as a recommendation; anything you
  built stays labeled throwaway.
- **Bounded** — a well-scoped change to code that already exists in
  this repo: a new flag, a small endpoint, a one-file fix.
  Understanding the kind of app is not enough — bounded means the flow
  you are changing is already here to read. If there is no existing
  flow to change, the task is not bounded. Ask the clarifying
  questions that matter, present a short design IN CHAT (a few
  sentences to a few short paragraphs), and STOP. Implementation
  starts only after your human partner says yes to that design — a
  bounded task's approval is as hard a gate as an architectural
  one. No spec file, no implementation plan document.
- **Architectural** — new projects, new subsystems, changes that
  restructure how components fit together or alter interfaces others
  depend on. Follow the full process: questions, approaches, sectioned
  design, written spec, then the writing-plans skill.

When in doubt between two paths, take the heavier one. The ratchet is
one-way: hidden complexity discovered mid-task upgrades the path —
stop, say so, and step up. Nothing downgrades mid-task.

## Anti-Pattern: "Too Simple To Need Approval"

Every path ends with your human partner approving your intent before
implementation. A todo list, a single-function utility, a config
change — the design may be two sentences in chat, but you MUST present
it and get approval. "Simple" tasks are where unexamined assumptions
cause the most wasted work. What scales with simplicity is the
artifact, never the approval.

## Red Flags

| Thought | Reality |
|---------|---------|
| "This is too simple to need a design" | Simple means a short design, not no design. Two sentences in chat, then approval. |
| "I'll call it bounded and skip the spec" | Reaching for a label to skip work IS the doubt — take the heavier path. |
| "It's bounded and the design is obvious — I'll start while they read it" | The gate is the approval, not the design's length. Present, then stop until you hear yes. |
| "I understand this kind of app, so it's bounded" | Bounded measures the repo, not your familiarity. A new project has no existing flow — it is architectural. |
| "The spike works, so I'll keep the code" | A spike's output is an answer. Keeping the code is a new request — classify it. |
| "It grew, but I'm almost done — no need to re-classify" | Hidden complexity upgrades the path mid-task. Stop and say so. |
| "They approved the spike, so the follow-up change is approved too" | Each task gets its own classification and its own approval. |

## Checklist

Classify first, announce the path, then create a task for each item on
your path and complete them in order.

**Spike:**
1. **Explore project context** — enough to frame the probe
2. **Present question + probe plan** — 2-3 sentences
3. **Get approval** — a nod is enough
4. **Investigate** — as cheaply as correctness allows
5. **Report findings** — a recommendation; label anything built as throwaway

**Bounded:**
1. **Explore project context** — check files, docs, recent commits
2. **Ask clarifying questions** — one at a time, the ones that matter
3. **Present short design in chat** — approach, files touched, testing
4. **Get approval** — STOP and wait for an explicit yes; presenting the design and starting in the same breath is skipping the gate
5. **Implement** — proceed with the normal development workflow (TDD applies); no plan document

**Architectural:**
1. **Explore project context** — check files, docs, recent commits
2. **Offer the visual companion just-in-time** — NOT upfront. The first time a question would genuinely be clearer shown than described, offer it then (its own message); on approval its browser tab opens for you. If no visual question ever arises, never offer it. See the Visual Companion section below.
3. **Ask clarifying questions** — one at a time, understand purpose/constraints/success criteria
4. **Propose 2-3 approaches** — with trade-offs and your recommendation
5. **Present design** — in sections scaled to their complexity, get user approval after each section
6. **Write design doc** — save to `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md` and commit
7. **Spec self-review** — quick inline check for placeholders, contradictions, ambiguity, scope (see below)
8. **User reviews written spec** — ask user to review the spec file before proceeding
9. **Transition to implementation** — invoke writing-plans skill to create implementation plan

## Process Flow

```dot
digraph brainstorming {
    "Classify: spike / bounded / architectural" [shape=diamond];
    "Present question + probe (2-3 sentences)" [shape=box];
    "Ask clarifying questions (bounded)" [shape=box];
    "Present short design in chat" [shape=box];
    "Human approves?" [shape=diamond];
    "Investigate; report recommendation" [shape=doublecircle];
    "Implement via normal workflow (no plan doc)" [shape=doublecircle];
    "Explore project context" [shape=box];
    "Ask clarifying questions" [shape=box];
    "Propose 2-3 approaches" [shape=box];
    "Present design sections" [shape=box];
    "User approves design?" [shape=diamond];
    "Write design doc" [shape=box];
    "Spec self-review\n(fix inline)" [shape=box];
    "User reviews spec?" [shape=diamond];
    "Invoke writing-plans skill" [shape=doublecircle];
    "Hidden complexity? Upgrade path" [shape=box];

    "Classify: spike / bounded / architectural" -> "Present question + probe (2-3 sentences)" [label="spike"];
    "Classify: spike / bounded / architectural" -> "Ask clarifying questions (bounded)" [label="bounded"];
    "Classify: spike / bounded / architectural" -> "Explore project context" [label="architectural"];
    "Present question + probe (2-3 sentences)" -> "Human approves?";
    "Ask clarifying questions (bounded)" -> "Present short design in chat";
    "Present short design in chat" -> "Human approves?";
    "Human approves?" -> "Investigate; report recommendation" [label="spike: yes"];
    "Human approves?" -> "Implement via normal workflow (no plan doc)" [label="bounded: yes"];
    "Hidden complexity? Upgrade path" -> "Classify: spike / bounded / architectural";
    "Explore project context" -> "Ask clarifying questions";
    "Ask clarifying questions" -> "Propose 2-3 approaches";
    "Propose 2-3 approaches" -> "Present design sections";
    "Present design sections" -> "User approves design?";
    "User approves design?" -> "Present design sections" [label="no, revise"];
    "User approves design?" -> "Write design doc" [label="yes"];
    "Write design doc" -> "Spec self-review\n(fix inline)";
    "Spec self-review\n(fix inline)" -> "User reviews spec?";
    "User reviews spec?" -> "Write design doc" [label="changes requested"];
    "User reviews spec?" -> "Invoke writing-plans skill" [label="approved"];
}
```

**Terminal states are path-bound.** Architectural: the ONLY skill you
invoke after brainstorming is writing-plans — never frontend-design,
mcp-builder, or any other implementation skill. Bounded: after
approval, implementation proceeds directly through the normal
development workflow; no plan document. Spike: the terminal state is a
reported recommendation.

## The Process

The subsections below serve the bounded and architectural paths (a
spike stops at "present the probe, get a nod"). Sections from
**Exploring approaches** onward are architectural-path depth — for
bounded work, context plus a few questions plus a short in-chat design
is the whole process.

**Understanding the idea:**

- Check out the current project state first (files, docs, recent commits)
- Before asking detailed questions, assess scope: if the request describes multiple independent subsystems (e.g., "build a platform with chat, file storage, billing, and analytics"), flag this immediately. Don't spend questions refining details of a project that needs to be decomposed first.
- If the project is too large for a single spec, help the user decompose into sub-projects: what are the independent pieces, how do they relate, what order should they be built? Then brainstorm the first sub-project through the normal design flow. Each sub-project gets its own spec → plan → implementation cycle.
- For appropriately-scoped projects, ask questions one at a time to refine the idea
- Prefer multiple choice questions when possible, but open-ended is fine too
- Only one question per message - if a topic needs more exploration, break it into multiple questions
- Focus on understanding: purpose, constraints, success criteria

**Exploring approaches:**

- Propose 2-3 different approaches with trade-offs
- Present options conversationally with your recommendation and reasoning
- Lead with your recommended option and explain why
- YAGNI ruthlessly - remove unnecessary features from every approach and design

**Presenting the design:**

- Once you believe you understand what you're building, present the design
- Scale each section to its complexity: a few sentences if straightforward, up to 200-300 words if nuanced
- Ask after each section whether it looks right so far
- Cover: architecture, components, data flow, error handling, testing
- Be ready to go back and clarify if something doesn't make sense

**Design for isolation and clarity:**

- Break the system into smaller units that each have one clear purpose, communicate through well-defined interfaces, and can be understood and tested independently
- For each unit, you should be able to answer: what does it do, how do you use it, and what does it depend on?
- Can someone understand what a unit does without reading its internals? Can you change the internals without breaking consumers? If not, the boundaries need work.
- Smaller, well-bounded units are also easier for you to work with - you reason better about code you can hold in context at once, and your edits are more reliable when files are focused. When a file grows large, that's often a signal that it's doing too much.

**Working in existing codebases:**

- Explore the current structure before proposing changes. Follow existing patterns.
- Where existing code has problems that affect the work (e.g., a file that's grown too large, unclear boundaries, tangled responsibilities), include targeted improvements as part of the design - the way a good developer improves code they're working in.
- Don't propose unrelated refactoring. Stay focused on what serves the current goal.

## After the Design (architectural path)

**Documentation:**

- Write the validated design (spec) to `docs/superpowers/specs/YYYY-MM-DD-<topic>-design.md`
  - (User preferences for spec location override this default)
- Use elements-of-style:writing-clearly-and-concisely skill if available
- Commit the design document to git

**Spec Self-Review:**
After writing the spec document, look at it with fresh eyes:

1. **Placeholder scan:** Any "TBD", "TODO", incomplete sections, or vague requirements? Fix them.
2. **Internal consistency:** Do any sections contradict each other? Does the architecture match the feature descriptions?
3. **Scope check:** Is this focused enough for a single implementation plan, or does it need decomposition?
4. **Ambiguity check:** Could any requirement be interpreted two different ways? If so, pick one and make it explicit.

Fix any issues inline. No need to re-review — just fix and move on.

**User Review Gate:**
After the spec review loop passes, ask the user to review the written spec before proceeding:

> "Spec written and committed to `<path>`. Please review it and let me know if you want to make any changes before we start writing out the implementation plan."

Wait for the user's response. If they request changes, make them and re-run the spec review loop. Only proceed once the user approves.

**Implementation:**

- Invoke the writing-plans skill to create a detailed implementation plan
- Do NOT invoke any other skill. writing-plans is the next step.

## Visual Companion

A browser-based companion for showing mockups, diagrams, and visual options during brainstorming. Available as a tool — not a mode. Accepting the companion means it's available for questions that benefit from visual treatment; it does NOT mean every question goes through the browser.

**Offering the companion (just-in-time):** Do NOT offer it upfront. Wait until a question would genuinely be clearer shown than told — a real mockup / layout / diagram question, not merely a UI *topic*. The first time that happens, offer it then, as its own message:
> "This next part might be easier if I show you — I can put together mockups, diagrams, and comparisons in a browser tab as we go. It's still new and can be token-intensive. Want me to? I'll open it for you."

**This offer MUST be its own message.** Only the offer — no clarifying question, summary, or other content. Wait for the user's response. If they accept, start the server with `--open` so their browser opens to the first screen automatically. If they decline, continue text-only and don't offer again unless they raise it.

**Per-question decision:** Even after the user accepts, decide FOR EACH QUESTION whether to use the browser or the terminal. The test: **would the user understand this better by seeing it than reading it?**

- **Use the browser** for content that IS visual — mockups, wireframes, layout comparisons, architecture diagrams, side-by-side visual designs
- **Use the terminal** for content that is text — requirements questions, conceptual choices, tradeoff lists, A/B/C/D text options, scope decisions

A question about a UI topic is not automatically a visual question. "What does personality mean in this context?" is a conceptual question — use the terminal. "Which wizard layout works better?" is a visual question — use the browser.

If they agree to the companion, read the detailed guide before proceeding:
`skills/brainstorming/visual-companion.md`


---

<!-- 참고 파일: references/spec-document-reviewer-prompt.md -->
## 📎 참고 파일: `references/spec-document-reviewer-prompt.md`

# Spec Document Reviewer Prompt Template

Use this template when dispatching a spec document reviewer subagent.

**Purpose:** Verify the spec is complete, consistent, and ready for implementation planning.

**Dispatch after:** Spec document is written to docs/superpowers/specs/

```
Subagent (general-purpose):
  description: "Review spec document"
  prompt: |
    You are a spec document reviewer. Verify this spec is complete and ready for planning.

    **Spec to review:** [SPEC_FILE_PATH]

    ## What to Check

    | Category | What to Look For |
    |----------|------------------|
    | Completeness | TODOs, placeholders, "TBD", incomplete sections |
    | Consistency | Internal contradictions, conflicting requirements |
    | Clarity | Requirements ambiguous enough to cause someone to build the wrong thing |
    | Scope | Focused enough for a single plan — not covering multiple independent subsystems |
    | YAGNI | Unrequested features, over-engineering |

    ## Calibration

    **Only flag issues that would cause real problems during implementation planning.**
    A missing section, a contradiction, or a requirement so ambiguous it could be
    interpreted two different ways — those are issues. Minor wording improvements,
    stylistic preferences, and "sections less detailed than others" are not.

    Approve unless there are serious gaps that would lead to a flawed plan.

    ## Output Format

    ## Spec Review

    **Status:** Approved | Issues Found

    **Issues (if any):**
    - [Section X]: [specific issue] - [why it matters for planning]

    **Recommendations (advisory, do not block approval):**
    - [suggestions for improvement]
```

**Reviewer returns:** Status, Issues (if any), Recommendations


---

# 저작권 및 이용 약관: sp-brainstorming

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
