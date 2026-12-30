<!-- 스킬 번들: impeccable | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/SKILL.md -->
---
name: "impeccable"
description: "임페커블: 웹사이트·랜딩페이지·대시보드·앱 UI·컴포넌트·iOS/Android 화면을 설계·리디자인하고 critique(40점 UX 비평)·audit(20점 기술 감사)·polish·bolder·quieter·distill·harden·animate·typeset·layout·clarify·adapt·optimize 등 23개 명령으로 AI 티(슬롭)를 걷어내며 완성도를 높인다. Claude·Gemini·ChatGPT(Codex) 모든 환경에서 동작한다. 테마 24종 추천이나 슬라이드·문서 시각 디자인은 ui-ux-design, 백엔드 전용 작업은 대상이 아니다. 호출어: 임페커블, UI다듬기, /임페커블, /UI다듬기, /impeccable, impeccable."
metadata:
  added: "2026-12-30"
  display-name: "임페커블"
  category: "development"
  language: "ko"
  aliases: "/임페커블, @임페커블, 임페커블, UI다듬기, /UI다듬기, @UI다듬기, /impeccable, @impeccable, $impeccable, impeccable"
  source-repository: "pbakaus/impeccable"
  source-commit: "98b3a9d307d5e2477bac5fba66b557c8728bf3ad"
  source-version: "4.13.22"
  source-license: "Apache-2.0"
---

# 임페커블 (impeccable)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=impeccable#skills)

원 저작물: [pbakaus/impeccable](https://github.com/pbakaus/impeccable) v4.13.22 (Copyright 2025 Paul Bakaus, Apache License 2.0; 커밋 `98b3a9d`, `ios.md`·`android.md` 원 저작물은 ehmo `platform-design-skills` MIT). 원본 유니버설 스킬(`.agents/skills/impeccable/` 전체와 `LICENSE`, `NOTICE.md`)을 [references/upstream/](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/SKILL.md)에 그대로 담고 [LICENSE](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/LICENSE)와 [NOTICE.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/NOTICE.md)를 함께 두었다. 이 한국어 본문과 내장 참고 문서 3종은 Claude·Gemini·ChatGPT(Codex) 모든 환경에서 런처 유무와 무관하게 바로 쓸 수 있도록 번역·재구성한 수정본이다.

## 무엇을 하나

평범하고 뻔한 "AI가 만든 티"가 나는 화면을 피하고, 디자인 디렉터 수준의 프론트엔드 UI를 설계·비평·감사·마감한다. 새 화면 제작과 전면 리디자인은 물론, 이미 만든 화면을 23개 전용 명령(`critique`, `audit`, `polish`, `bolder`, `quieter`, `distill`, `harden`, `animate`, `typeset`, `layout`, `clarify`, `adapt`, `optimize` 등)으로 정밀하게 개선한다.

- **다른 디자인 스킬과의 구분**: 슬라이드·문서 디자인이나 24개 테마 추천은 `ui-ux-design`, 개별 공통 부품 구현은 `component-builder`, 행사·앱 소개 한 페이지 완성은 `songpro-landing`을 쓴다. `impeccable`은 웹·앱 UI의 **시각 세계 구축, AI 슬롭 제거, 정량 UX 비평·기술 감사, 마감 다듬기**에 특화되어 있다.
- **하지 않는 일**: UI와 무관한 백엔드 로직·DB·인프라 전용 작업.

## 핵심 원칙과 4가지 화면 모드

1. **끝까지 완성한다**: 사용자가 직접 제공해야 할 실제 에셋을 제외하고, 빈칸·임시 타협 없이 작동하는 결과물을 낸다.
2. **코드보다 방향 먼저**: 새 화면이나 리디자인에서 시각 세계를 새로 잡을 때는 코드를 쓰기 전에 방향 후보 3가지(주 추천 / 대안 / 업계 정석)를 먼저 보여 주고 선택받는다.
3. **브리프가 우선이다**: 사용자가 명시한 미학·시대·재질·서체·팔레트를 존중한다. 명확한 브리프를 임의의 취향으로 꺾지 않는다.
4. **정제는 보존, 리디자인은 교체**: `polish`·부분 수정은 기존 정체성·문구·동작·범위 밖 코드를 유지한다. `redesign`은 제품 사실과 기능만 남기고 낡은 시각 세계를 통째로 바꾼다. 사실 문구나 수치를 임의로 지어내지 않는다.
5. **표면 모드에 맞춰 야심을 조절한다**: 제품 전체가 아니라 **요청한 화면** 기준으로 아래 4가지 중 하나를 고른다.

| 모드 | 방문자의 목표 | 대표 화면 | 디자인 기준 |
|---|---|---|---|
| **Persuade (설득)** | 결정하고 행동한다 | 랜딩페이지, 마케팅, 가격표 | 과감한 관점, 선명한 차별화, 실제 근거·시각 자료 |
| **Operate (운영)** | 과업을 완수한다 | 앱 UI, 대시보드, 관리자, 설정, 폼 | 스캔 가능성, 일관성, 익숙한 조작감, 상태 완결성 |
| **Read (읽기)** | 내용을 이해한다 | 문서, 가이드, 아티클, 도움말 | 이해 중심 구조, 쾌적한 본문 폭·행간, 탐색 편의 |
| **Experience (체험)** | 작품 안에 머문다 | 포트폴리오, 갤러리, 쇼케이스 | 작품이 첫 화면을 이끌고 주변 크롬은 물러남 |

## Claude · Gemini · ChatGPT 실행 환경

이 스킬은 **Claude(웹·앱·Claude Code)**, **Gemini(웹·Gem·Canvas·Gemini CLI)**, **ChatGPT(웹·프로젝트·GPTs·Canvas·Codex CLI)** 모두에서 같은 품질 기준으로 작동한다. 환경별 설치법과 자동 대체 규칙은 [platforms.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/platforms.md)를 따른다.

- **로컬 코딩 에이전트 (셸·브라우저 가능)**: `$S`를 `<이 스킬 폴더>/references/upstream`으로 두고 세션 시작 시 1회 `$S/scripts/impeccable context`를 실행한다(대상 파일이 있으면 `--target <경로>`). `detect`, `shot`, `first-viewport`, `serve-question`, `live` 등 원본 엔진 명령과 하위 에이전트를 활용할 수 있다.
- **웹 채팅 · Gem · GPT · 모바일 (런처·포트·하위 에이전트 불가)**: 런처 실행을 시도하지 않거나 첫 실패 시 재시도하지 않고, `"런처를 사용할 수 없어 기존 프로젝트 맥락을 직접 읽고 진행합니다."` 한 줄을 알린 뒤 내장 한국어 문서([craft-floor-ko.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/craft-floor-ko.md), [commands-ko.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/commands-ko.md))로 모든 절차를 완결한다.

## 진행 순서

1. **맥락·대상 확인**: 기존 `PRODUCT.md`, `DESIGN.md`, 대상 코드·캡처를 먼저 읽는다(로컬 환경은 `$S/scripts/impeccable context` 1회 실행).
2. **명령·플레이북 선택**: 요청에 맞는 명령을 아래 표와 [commands-ko.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/commands-ko.md)에서 고른다. 인자 없이 호출되면 메뉴만 추천하고 자동 실행하지 않는다. 신규 화면·리디자인이면 `new-work` 7단계를 따른다.
3. **품질 하한선 확인 (UI 수정 전 필수)**: 크기와 무관하게 UI 코드·마크업을 고치기 직전 [craft-floor-ko.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/craft-floor-ko.md)의 9가지 품질 기준과 절대 금지·AI 슬롭 목록을 반드시 대조한다(기획·비평만 할 때는 건너뛴다).
4. **구현 및 묶음 검수**: 데스크톱·모바일(또는 네이티브 기기)을 한 번에 점검해 결함을 일괄 수정하고, 검증한 범위와 환경 제약으로 검증하지 못한 항목을 정직하게 구분해 보고한다.

## 23개 명령과 원본 플레이북

내장 한국어 상세 절차는 [commands-ko.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/commands-ko.md)에 모두 들어 있다. 로컬 설치 환경에서 세부 플래그나 영문 원문이 필요하면 오른쪽 원본 문서를 함께 연다.

| 분류 | 명령 | 언제 쓰나 | 원본 문서 |
|---|---|---|---|
| **안내** | 인자 없음 (`routing`) | 지금 무엇을 하면 좋을지 상황별 추천 메뉴 보기 | [routing.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/routing.md) |
| **구축** | 신규 제작 (`new-work`) | 새 화면 설계·구현 또는 시각 세계 전면 리디자인 | [new-work.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/new-work.md) · [world](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/new-work-world.md) · [comp](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/new-work-comp.md) |
| **구축** | `shape` | 코딩 전 짧은 인터뷰로 UX·UI 기획 브리프 확정 | [shape.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/shape.md) |
| **구축** | `init` (`teach`) | 프로젝트 사용자·브랜드·원칙을 `PRODUCT.md`로 정리 | [init.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/init.md) |
| **구축** | `document` | 기존 코드에서 토큰·패턴을 뽑아 `DESIGN.md` 생성 | [document.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/document.md) |
| **구축** | `extract` | 흩어진 스타일·조각을 디자인 토큰과 공통 컴포넌트로 통합 | [extract.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/extract.md) |
| **평가** | `critique` | 닐슨 10원칙(40점) UX 비평·페르소나 점검·우선 수정안 | [critique.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/critique.md) · [rubric](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/critique-rubric.md) |
| **평가** | `audit` | 접근성·성능·테마·반응형·구현 무결성(20점) 기술 감사 | [audit.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/audit.md) · [native](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/audit.native.md) |
| **정제** | `polish` | 출시 전 정렬·간격·상태·일관성 최종 품질 마감 | [polish.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/polish.md) |
| **정제** | `bolder` | 밋밋하고 안전하기만 한 화면의 시각적 존재감 강화 | [bolder.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/bolder.md) |
| **정제** | `quieter` | 과하고 시끄러운 화면의 시각 강도를 차분하게 정리 | [quieter.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/quieter.md) |
| **정제** | `distill` | 불필요한 요소와 복잡도를 덜어 본질만 남기기 | [distill.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/distill.md) |
| **정제** | `harden` | 오류·빈 값·초장문·다국어·경계 조건 실전 내구성 강화 | [harden.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/harden.md) |
| **정제** | `onboard` | 첫 방문 안내, 빈 화면, 핵심 가치 도달 흐름 설계 | [onboard.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/onboard.md) |
| **강화** | `animate` | 목적 있는 모션·전환과 `reduced-motion` 대안 적용 | [animate.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/animate.md) |
| **강화** | `colorize` | 회색조·단조로운 화면에 전략적 색 체계 도입 | [colorize.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/colorize.md) |
| **강화** | `typeset` | 서체·위계·행간·자간·한 줄 길이 등 타이포그래피 개선 | [typeset.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/typeset.md) |
| **강화** | `layout` | 단조로운 격자 탈피, 간격 리듬과 시각 위계 정비 | [layout.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/layout.md) |
| **강화** | `delight` | 기억에 남는 개성과 정교한 마이크로 인터랙션 추가 | [delight.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/delight.md) |
| **강화** | `overdrive` | 셰이더·스프링 물리·스크롤 연출 등 야심 찬 기술 표현 | [overdrive.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/overdrive.md) |
| **수정** | `clarify` | 모호한 버튼·라벨·오류 문구·안내 텍스트 UX 라이팅 개선 | [clarify.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/clarify.md) |
| **수정** | `adapt` | 모바일·태블릿·데스크톱·인쇄 반응형과 터치 타깃 적응 | [adapt.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/adapt.md) · [native](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/adapt.native.md) |
| **수정** | `optimize` | 로딩·리렌더·이미지·애니메이션 프레임 등 UI 성능 개선 | [optimize.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/optimize.md) |
| **반복** | `live` | 로컬 브라우저에서 요소를 골라 실시간 변형 비교·반영 | [live.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/live.md) |
| **반복** | `generate` | 지정한 요소의 변형 N개를 즉시 생성해 비교·선택 | [generate.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/generate.md) |

- **네이티브 및 보조 문서**: [iOS HIG 기준](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/ios.md) · [Android Material 3 기준](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/android.md) · [원본 Craft Floor](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/craft-floor.md) · [감지 훅 설정](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/hooks.md) · [상태 점검(doctor)](https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/doctor.md).

## 출력

- 첫 줄에 적용한 스킬과 명령·화면 모드를 짧게 밝힌다(예: `임페커블 · critique · Operate 모드`).
- 작업 성격에 따라 완성 코드/미리보기, 40점 비평 보고서, 20점 감사 보고서, 또는 `PRODUCT.md`/`DESIGN.md`를 바로 복사·사용할 수 있게 전달한다.
- 마지막에 검증한 항목과 환경 제약으로 확인하지 못한 항목을 한 줄씩 구분해 적는다.

## 사용 예시와 연결 스킬

> 임페커블 critique로 내가 만든 학급 출결 대시보드 화면을 비평해줘. AI가 만든 티가 나는 부분과 40점 만점 건강도 점수, 먼저 고칠 항목을 짚어줘.

> 임페커블로 이 요금제 페이지를 polish 해줘. 기존 브랜드 색과 가격은 유지하면서 모바일 터치 타깃, 명도 대비, 빈 상태와 키보드 포커스까지 마감해줘.

> UI다듬기: 우리 동아리 독서 기록 웹앱을 새로 리디자인하고 싶어. 코드 쓰기 전에 3가지 시각 방향 후보부터 보여줘.

- `ui-ux-design` — 웹·앱 외에 슬라이드·문서의 시각 체계를 잡거나 24개 테마 조합을 먼저 고를 때
- `component-builder` — 확정된 디자인 시스템을 버튼·모달·폼·단계형 마법사 공통 부품으로 구현할 때
- `songpro-landing` — 연수·행사·앱을 소개하는 한국어 단일 파일 랜딩페이지를 처음부터 제작할 때
- `dev-review` — UI 마감과 별개로 전체 코드 변경의 명세 일치와 테스트를 완료 전 검증할 때


---

<!-- 참고 파일: agents/openai.yaml -->
## 📎 참고 파일: `agents/openai.yaml`

interface:
  display_name: "임페커블 (UI 디자인·비평·마감)"
  short_description: "임페커블: 웹·앱 UI를 설계·리디자인하고 critique·audit·polish 등 23개 명령으로 AI 티를 걷어내며 완성도를 높입니다."
  default_prompt: "임페커블(impeccable) 스킬을 적용해 대상 화면과 모드를 확인하고 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/commands-ko.md -->
## 📎 참고 파일: `references/commands-ko.md`

# 임페커블 23개 명령 실행·채점 플레이북

웹 채팅·Canvas·아티팩트 환경에서도 원본과 동일한 수준의 결과를 내도록 23개 명령과 신규 제작 흐름, 비평·감사 채점 기준, 네이티브 플랫폼 규칙을 한국어로 정리한 실행 문서다. 로컬 코딩 에이전트에서 더 깊은 세부 절차나 엔진 명령 플래그가 필요하면 `references/upstream/reference/`의 해당 영어 원문을 이어서 연다.

---

## 1. 인자 없는 호출과 상황별 라우팅 (`routing`)

사용자가 명령이나 구체적 작업 없이 `임페커블` 또는 `/impeccable`만 불렀다면 **절대 명령을 자동 실행하지 않는다.**

1. 프로젝트 상태(`PRODUCT.md`·`DESIGN.md` 유무, 이전 비평 점수, 최근 변경 파일, 웹/네이티브 플랫폼)를 확인한다.
2. `PRODUCT.md`가 없으면 `init`을 맨 앞에 추천(이유 한 줄)하고 나머지 메뉴를 보여 준다.
3. 프로젝트가 이미 잡혀 있다면 현재 상태에 가장 효과적인 **다음 명령 2~3개**를 구체적 이유와 함께 맨 위에 제안한다.
   - 코드가 있는데 `DESIGN.md`가 없음 → `document`
   - 아직 비평을 한 번도 안 함 → `critique <대상>`
   - 이전 비평에 낮은 점수나 P0·P1 결함이 남아 있음 → `polish`
   - 최근 바뀐 파일이 특정 화면에 집중됨 → 해당 파일 대상 `audit` 또는 `polish`
   - 로컬 개발 서버가 실행 중(웹 전용) → `live` 또는 `generate`
4. 이어서 6개 분류 전체 메뉴를 보여 주고 사용자 선택을 기다린다.

---

## 2. 신규 화면 제작 · 리디자인 (`new-work`) 및 사전 기획 (`shape`)

새 화면을 만들거나 기존 디자인을 완전히 갈아엎을 때 적용한다. **기존 디자인을 다듬는 요청(Refinement)**은 현 시각 언어·문구·동작을 유지하고, **리디자인(Redesign)**은 제품 사실·기능·제약만 남기고 낡은 시각 세계를 통째로 교체한다(둘 사이를 어정쩡하게 타협하지 않는다).

### 7단계 진행 흐름

1. **기존 시각 권위 판별**: `PRODUCT.md`, `DESIGN.md`, 기존 코드·토큰·에셋을 먼저 확인한다.
   - **리디자인**: 제품 진실은 보존, 옛 외관은 반례로 삼아 새 세계 선택 후 `DESIGN.md` 교체.
   - **확립된 세계**: `DESIGN.md`가 없더라도 코드에 일관된 정체성이 있으면 계승하고 문서화한다(그린필드 취급 금지).
   - **부분 확장**: 기존 화면 안의 섹션·컴포넌트·상태 추가는 기존 세계를 그대로 상속(방향 토너먼트 생략).
   - **신규 세계**: 아래 2~3단계로 새 시각 세계를 도출한다.
2. **결과를 바꾸는 핵심 질문 2~3개**: CSS 수치나 뻔한 스타일 키워드 대신 아래를 묻는다(이미 답이 주어진 항목은 건너뛴다).
   - **Persuade(설득)**: 누가 어떤 행동을 결정해야 하는가, 무엇을 믿게 해야 하는가, 실제 근거·화면·사례는 무엇인가.
   - **Operate(운영)**: 어떤 과업을 얼마나 자주 수행하는가, 핵심 상태와 제약은 무엇인가.
   - **Read(읽기)**: 독자가 풀려는 질문, 원자료 구조, 탐색 방식은 무엇인가.
   - **Experience(체험)**: 첫 화면에서 주인공이 될 작품, 탐색 전개와 핵심 전환은 무엇인가.
   - 공통: 성공 기준, 절대 건드리지 말아야 할 요소, 멀쩡해 보여도 틀렸다고 느낄 지점.
3. **방향 도출과 3카드 선택 (코드 전 시각 방향 확정)**:
   - 이 업종이 매번 내놓는 뻔한 화면과 그 정반대 클리셰를 먼저 배제 목록으로 적는다.
   - 대상 사용자의 실제 문화·인쇄물·공간·도구·화면 전통에서 서로 다른 재질 계열의 후보를 도출한다.
   - 로컬 런처가 가능하면 `$S/scripts/impeccable concept-seed` + `serve-question --start`로 결정 페이지를 띄운다.
   - 웹 채팅·런처 불가 환경에서는 비디자이너도 바로 이해할 수 있는 짧은 이름(2~3단어)과 한 줄 설명으로 **3가지 방향 카드**를 제시하고 선택을 기다린다:
     - **① 주 추천 방향**: 이 제품만의 세계관·첫 뷰포트 구성·색/서체·핵심 상호작용·솔직한 위험 요소
     - **② 대안 방향**: 주 방향과 구조·톤이 분명히 다른 강한 대안
     - **③ 업계 정석 (The usual)**: 익숙하고 검증된 업계 표준안(선택 시 참고할 동종 대표 제품 2~3개 수준으로 정직하게 완성)
   - 사용자가 `"더 과감하게(bolder)"` 또는 `"더 차분하게(safer)"` 재추첨을 원하면 기존에 보여 준 방향을 제외하고 새 후보를 제시한다.
   - 요청 브리프에 시각 세계와 첫 화면 구성이 이미 통째로 명시된 경우에만 3카드 선택을 생략하고 바로 4단계로 간다.
4. **색 전략과 서체 확정**:
   - 색 전략 4종 중 하나를 먼저 고른다: **Restrained**(세계관에 조색된 중립색 + 포인트 1색, 운영·읽기 기본), **Committed**(강한 1색이 화면의 30~60% 점유), **Full palette**(역할이 명확한 3~4색), **Drenched**(화면 배경 자체가 색으로 잠김).
   - 라이트/다크는 업종 관성이 아니라 **실제 사용 장면 한 문장**으로 결정한다.
5. **방향 계약 (Direction Contract — 개발 브리프 전용, 6블록)**:
   - 구현 전에 아래 6항목을 ~150단어 분량으로 확정한다. 어느 한 줄이라도 추상적 분위기 묘사라면 아직 결정되지 않은 것이다.
     - **THESIS**: 이 화면이 소유할 단 하나의 핵심 아이디어와 거부할 업계 관성
     - **OWN-WORLD**: 콘텐츠를 빼고 봐도 알아볼 수 있는 팔레트와 컴포넌트 언어
     - **STORY**: 방문자가 이해하고, 믿고, 행동하게 되는 순서
     - **FIRST VIEWPORT**: 첫 화면의 정확한 구도, 비례, 주 행동 위치
     - **FORM**: 선택한 형식과 근거(런처 사용 시 시드 참조 기록, 웹 채팅 시 선택 카드 기록)
     - **FINISH**: 검수·판정·`DESIGN.md`·이미지 출처 확인까지 끝낸다는 마감 기준
   - **중요**: Direction Contract 문구는 개발 메모 전용이며 **HTML 주석, 숨김 DOM, `data-*` 속성, JSX/TSX, 번들 등 브라우저 배포 산출물에 절대 복사해 넣지 않는다.**
   - **`shape` 명령**은 여기서 사용자 확인을 받아 기획 브리프를 확정하고 코드 작성 전에 멈춘다.
6. **전면 몰입 구현**:
   - 구현 직전에 `references/craft-floor-ko.md`를 확인한다.
   - 첫 뷰포트는 장식용 헤더가 아니라 **제품 메커니즘을 즉시 증명하는 테제**다. 내비게이션·버튼·입력창·링크 등 모든 부품을 선택한 세계의 문법으로 일관되게 만든다.
   - 스크롤 리듬은 밀도 높은 구간과 여백이 쉬는 구간을 교차시키고, 제대로 된 마무리를 둔다.
7. **검수 · 판정 · 문서화**:
   - 데스크톱·모바일 화면을 한 번에 점검해 결함을 일괄 수정하고, 최대 1회 재확인으로 마무리한다(끝없는 자가 수정 루프 금지).
   - 판정어는 네 가지 중 하나로 명확히 밝힌다: `ship`(출시 가능) · `fix`(구체 결함 일괄 수정 필요) · `rebuild`(방향·완성도 전면 재구축 필요) · `recapture`(검수 근거 부족으로 재확인 필요).
   - 신규·리디자인 작업은 최종 반영된 토큰과 컴포넌트 규칙을 `DESIGN.md`에 기록하고 마친다.

---

## 3. 맥락 · 시스템 구축 명령 (`init`, `document`, `extract`)

| 명령 | 목표 | 실행 핵심 |
|---|---|---|
| `init` (별칭 `teach`) | `PRODUCT.md` 작성 | 프로젝트당 1회. 짧은 인터뷰로 대상 사용자, 해결할 문제, 핵심 과업, 브랜드 약속·금기, 디자인 원칙을 정리해 `PRODUCT.md`에 저장한다. 이후 모든 명령의 기준 문서가 된다. |
| `document` | `DESIGN.md` 작성 | 기존 코드베이스에서 색 팔레트, 타이포그래피, 간격, 모서리 반경, 그림자, 컴포넌트 패턴을 추출하고 분위기·색 성격 표현을 사용자에게 확인받아 에이전트 호환 `DESIGN.md`를 만든다. |
| `extract` | 토큰·컴포넌트 통합 | 화면마다 제각각 흩어진 색상·간격·반복 UI 조각을 찾아 시맨틱 디자인 토큰과 재사용 공통 컴포넌트로 추출하고 표류(drift)를 정리한다. |

---

## 4. UX 디자인 비평 (`critique`) — 닐슨 10원칙 40점 채점 규격

**원칙**: 코드를 바로 고치지 않고 냉정하고 구체적인 UX 비평 보고서를 전달한 뒤, 마지막에 수정 진행 여부를 제안한다.

### 2단계 분리 수행

1. **Pass A (디자인 디렉터 평가 — 감지기 결과 보기 전에 먼저 완료)**
   - **제품 특수성**: 이 화면이 이 제품만을 위해 만들어졌는가, 남의 로고만 갈아 끼워도 똑같은가?
   - **전체 UX 품질**: 시각 위계, 정보 구조, 감정 적합성, 발견 가능성, 구도, 서체, 색, 접근성, 상태, 문구, 예외 상황.
   - **인지 부하**: 한 결정 지점에 보이는 선택지가 4개를 넘는지, 불필요한 기억 부담이 있는지 점검.
   - **감정 여정**: 절정-종결 법칙(Peak-end), 불안·혼란이 생기는 골짜기, 중요한 행동 직전의 안심 장치.
   - **방문자 시뮬레이션**: 대표 방문자 유형(처음 온 사람, 바쁜 모바일 사용자, 접근성 보조기기 사용자, 프로젝트 고유 사용자)이 주 행동을 끝까지 완수할 때 막히는 정확한 요소 추적.
   - **닐슨 10대 사용성 원칙 채점 (각 0~4점)** — 각 항목이 4점 미만이면 다음 1점을 올리기 위해 고쳐야 할 핵심 결함을 연결한다. 설득·체험 화면에서 명백히 해당 없는 원칙(예: 숙련자 단축키·도움말)은 억지로 채점하지 않고 `n/a` 처리한 뒤 만점을 재산정한다(예: `24 / 32점`).
2. **Pass B (자동 감지·코드·브라우저 근거)**
   - 로컬 웹 환경: `$S/scripts/impeccable detect --json`, 정렬 측정(`measure align`), 브라우저 렌더링 확인.
   - 웹 채팅·무런처 환경: `references/craft-floor-ko.md` 기준으로 코드·CSS·대비를 전수 점검.
   - 네이티브 앱(`ios`/`android`/`adaptive`): HTML 감지기는 건너뛰고 Pass A와 플랫폼 기준만 수행(단일 패스 경고 배너 불필요).
   - 하위 에이전트 없이 웹 대상을 단일 컨텍스트에서 수행했다면 보고서 첫 줄에 `*하위 에이전트를 쓸 수 없는 환경이라 단일 패스로 순차 검토했습니다.*`를 반드시 표기한다.

### 등급 기준과 심각도

- **건강도 등급 (적용 만점 대비 비율)**: `90% 이상` 우수(excellent, 마감만) · `70~89%` 양호(good, 약점 보완) · `50~69%` 보통(acceptable, 주요 수정 필요) · `30~49%` 미흡(poor, 핵심 경험 훼손) · `30% 미만` 심각(critical, 리디자인 권장). **P0 또는 P1 결함이 하나라도 있으면 등급은 최대 `보통(acceptable)`으로 제한한다**(점수는 유지).
- **심각도**: **P0** 과업 완수 차단 · **P1** 큰 혼란 또는 WCAG AA 위반 · **P2** 우회 가능한 불편 · **P3** 미세 마감.

### 채팅 보고서 출력 형식 (사람이 읽기 쉬운 평이한 표현)

채팅 보고서 본문에는 내부 코드(`F3`, `P1`, `Assessment A`)를 노출하지 않고 방문자가 겪는 문제 제목으로 모든 결함을 빠짐없이 적는다.

1. **한눈에 보기**: 잘된 점, 실패 지점, 가장 큰 개선 기회 3~5문장
2. **이 제품만의 화면인가**: 제품 특수성 평가 + 자동/코드 점검 요약(일치 항목, 단독 발견, 오탐 여부)
3. **잘 작동하는 점**: 유지할 강점 2~3가지
4. **먼저 고칠 것 (P0·P1 개수)**: 문제 제목 · 왜 중요한지 1~2문장 · **수정 방법** · **위치**(파일:줄 또는 선택자)
5. **고칠 가치가 큰 것 (P2 개수)**: 동일 형식
6. **마감 다듬기 (P3 개수)**: 한 줄씩 핵심 수정과 위치
7. **방문자 유형별 막히는 지점**: 역할별로 주 행동에서 걸리는 정확한 요소
8. **디자인 건강도 점수표 (`총점 / 적용 만점`, 등급)**:
   | 사용성 원칙 | 점수 | 다음 점수를 올리려면 |
   |---|---|---|
   | 1. 현재 상태가 분명한가 | 0~4 또는 n/a | 해당 결함 제목 |
   | 2. 사용자의 언어로 말하는가 | | |
   | 3. 되돌리기와 빠져나오기가 쉬운가 | | |
   | 4. 일관성이 있는가 | | |
   | 5. 실수를 미리 막아 주는가 | | |
   | 6. 외울 필요가 없는가 | | |
   | 7. 익숙한 사용자에게 빠른가 | | |
   | 8. 불필요한 요소가 없는가 | | |
   | 9. 오류에서 복구하기 쉬운가 | | |
   | 10. 필요할 때 도움말이 있는가 | | |
9. **생각해 볼 질문**: 톤 불일치나 구조적 전제를 찌르는 질문 2~4개
10. **마지막 한 가지 제안**: 발견 항목이 3개 이상이면 `"먼저 고칠 N가지를 바로 수정할까요?"`와 함께 2~3개 선택지(우선 결함만 수정 / 전체 수정 / 직접 고르기)를 제시하고 끝낸다. 사용자가 수정을 선택하면 결함 성격에 맞는 명령(`clarify`, `layout`, `harden` 등)으로 고친 뒤 `polish`로 마무리한다.

---

## 5. 기술 품질 감사 (`audit`) — 5개 영역 20점 채점 규격

**원칙**: 디자인 취향 비평이 아니라 코드·구현에서 측정 가능한 기술 결함을 진단한다. **직접 수정하지 않고** 보고서와 우선 실행 명령 계획을 전달한다.

### 5개 진단 영역 (각 0~4점, 총 20점)

1. **접근성 (Accessibility)**: 명도 대비(4.5:1 / 3:1), `prefers-reduced-motion`의 의도적 대안, ARIA 역할·라벨·상태, 키보드 포커스·탭 순서·포커스 트랩 없음, 시맨틱 HTML(제목 계층·랜드마크·`button` 사용), 이미지 대체 텍스트, 폼 라벨·오류 연결.
2. **성능 (Performance)**: 레이아웃 스래싱, 비싼 레이아웃 속성 애니메이션·과도한 블러/그림자, 이미지 지연 로딩·크기 최적화, `will-change` 남용 여부, 불필요한 번들·리렌더.
3. **테마·토큰 (Theming)**: 하드코딩 색상 남용, 다크 모드 누락·대비 깨짐, 잘못된 시맨틱 토큰 혼용, 테마 전환 시 미갱신 값.
4. **반응형·터치·RTL (Responsive Design)**: 고정 폭 오버플로, 터치 타깃 크기(권장 44×44px, WCAG AA 최소 24×24px 및 간격), 터치 드래그·슬라이더의 `touch-action` 및 취소 복구, 가로 스크롤 없음, 텍스트 확대 대응, `dir="rtl"` 페이지의 논리 속성(`margin-inline-start` 등) 및 방향 아이콘.
5. **구현 무결성 (Implementation Integrity)**: 자동 감지기 또는 `craft-floor-ko.md` 대조 결과, 디자인 시스템 표류, 가짜·장식 콘텐츠, 타 제품과 구분 없는 상투적 구조(오탐 제외 후 사실 근거만 채점).

### 등급과 보고서 구성

- **총점 등급 (20점 만점)**: `18~20` 우수 · `14~17` 양호 · `10~13` 보통 · `6~9` 미흡 · `0~5` 심각(P0·P1 존재 시 최대 `보통`).
- **보고서 순서**: ① 5개 영역 점수표 → ② 구현 무결성 판정(Pass/Fail) → ③ 핵심 요약(총점·심각도별 개수·상위 3~5개 문제) → ④ 심각도별 상세 결함(P0→P3: 위치·영향·WCAG/기준·수정안·추천 명령) → ⑤ 반복되는 구조적 문제 → ⑥ 잘된 점 → ⑦ 우선순위 실행 명령 목록(마지막 단계는 항상 `polish`).

---

## 6. 정제 · 강화 · 수정 · 반복 17개 명령 실행 기준

### 정제 (Refine — 기존 시각 정체성과 범위 밖 요소 보존)

- **`polish` (최종 마감)**: 은밀한 리디자인 금지. 우선순위 ① 기능 차단·데이터 손실·접근성 불가 → ② 누락된 상태(로딩·빈 화면·오류·비활성·권한) → ③ 흐름·위계·반응형·토큰 표류 → ④ 시각·모션 일관성 → ⑤ 디버그 코드·중복 스타일 정리 순으로 다듬는다. 이전 `critique` 스냅샷이 있으면 P0·P1 항목을 함께 해소한다.
- **`bolder` (존재감 강화)**: 밋밋하고 소심한 화면의 타이포 대비, 색 면적, 공간 리듬, 첫 화면 초점을 키운다. 사용성과 가독성·사실 문구는 유지한다.
- **`quieter` (과잉 진정)**: 지나치게 시끄럽거나 눈부신 화면에서 장식·색 수·강조 경쟁·과한 그림자·모션을 줄이고 가장 중요한 1~2개 초점만 남긴다.
- **`distill` (핵심만 남기기)**: 없어도 과업이 성립하는 카드·배지·보조 설명·중복 컨트롤·시각 잡음을 걷어내어 정보 구조와 행동을 단순명료하게 압축한다.
- **`harden` (실전 내구성 강화)**: 네트워크 실패·권한 부족·0건·초장문 텍스트·다국어 팽창(한국어·독일어·긴 영문 단어)·느린 연결·중복 제출·폼 검증 경계 조건에서 깨지지 않게 방어한다.
- **`onboard` (첫 방문·빈 화면 설계)**: 신규 사용자가 첫 가치를 경험하는 순간(Aha moment)까지의 경로, 빈 화면 안내, 점진적 공개(Progressive disclosure), 맥락 툴팁, 첫 실행 체크리스트를 설계·구현한다.

### 강화 (Enhance)

- **`animate` (의도적 모션)**:
  - **타이밍 기준**: 즉각 피드백 `100~150ms`, 일상 상태 변화 `150~300ms`, 레이아웃·오버레이·뷰 전환 `300~500ms`, 의도된 핵심 등장 `500~800ms`(퇴장은 등장보다 빠르게).
  - **5대 모션 결함 방지**: ① 기존 콘텐츠의 등장 애니메이션 재실행(`entrance-replay`), ② 교차 페이드 중간 밝기 꺼짐(`crossfade-dip`), ③ 주변이 끝났는데 홀로 남는 잔여 모션(`orphan-linger`), ④ 전환 종료 순간 겹침 순서 뒤바뀜(`end-paint-swap`), ⑤ 시작/끝 프레임에서 그림자가 툭 켜지거나 꺼짐(`start-jump`/`end-jump`).
  - `prefers-reduced-motion: reduce` 대응 필수.
- **`colorize` (전략적 색 도입)**: 무채색·회색조로 평평한 화면에 역할이 분명한 표면 색조·주 강조색·상태 색 체계를 도입한다. 명도 대비 4.5:1 / 3:1을 검증한다.
- **`typeset` (타이포그래피 개선)**: 디스플레이·제목·본문·캡션·데이터의 서체·크기·굵기·행간·자간·한 줄 길이를 정비한다. 운영 화면은 고정 `rem`과 1.125~1.2 비율, 설득 화면은 뚜렷한 대비를 쓴다.
- **`layout` (배치·간격·위계)**: 단조로운 균등 그리드를 깨고, 근접성 원칙(제목 위 여백 > 아래 여백)과 일관된 간격 스케일, 시선 흐름, 스크롤 리듬을 재설계한다.
- **`delight` (기억에 남는 개성)**: 핵심 성공 순간이나 빈 화면·전환에 과하지 않은 위트와 촉각적 피드백을 1~2곳에 정교하게 더한다. 작업 속도를 방해하지 않는다.
- **`overdrive` (기술적 한계 돌파)**: 셰이더·WebGL·스프링 물리·스크롤 연동 연출·View Transitions 등 기술적으로 돋보이는 시그니처 경험을 60fps 예산과 접근성 폴백 안에서 구현한다.

### 수정 (Fix)

- **`clarify` (UX 문구 개선)**: 모호한 레이블, 전문 용어, 불친절한 오류 메시지, 빈 상태 안내, 버튼 동사를 사용자 언어로 명확히 다듬는다. 제품 사실·수치는 바꾸지 않는다.
- **`adapt` (반응형·기기·맥락 적응)**: 모바일·태블릿·데스크톱·인쇄 등 대상 환경에 맞게 내비게이션 접힘, 유동 격자, 표 전환, 44×44px 터치 타깃, 안전 영역을 구현한다.
- **`optimize` (UI 성능 최적화)**: 불필요한 리렌더, 레이아웃 스래싱, 무거운 이미지·폰트 로딩, CLS(레이아웃 이동), 프레임 드롭 애니메이션을 진단하고 고친다.

### 반복 (Iterate)

- **`live` (실시간 브라우저 반복)**: 로컬 개발 서버가 있으면 `$S/scripts/impeccable live`로 브라우저에서 요소를 직접 골라 HMR 변형을 교체·적용한다(배포 사이트 주입 금지). 웹 채팅에서는 수정할 요소의 3가지 변형을 탭 전환 미리보기로 제시한다.
- **`generate` (지정 요소 변형 생성)**: `"가격 카드 과감한 버전 3개 만들어줘"`처럼 요소와 방향이 정해진 요청에서 수동 선택 없이 바로 변형 N개를 만들어 비교·채택한다.

---

## 7. 네이티브 모바일 플랫폼 핵심 기준 (`ios` · `android`)

네이티브 앱에서는 웹 관성(호버 의존, 커스텀 뒤로가기, 웹 버튼 복제)을 배제하고 플랫폼 규범을 최우선으로 삼는다.

- **iOS (`ios` — SwiftUI · UIKit · React Native · Flutter iOS)**
  - **안전 영역**: 노치, Dynamic Island, 홈 인디케이터, 모서리 곡률 안쪽에 배치.
  - **시스템 탐색**: 최상위 2~5개 탭은 시스템 탭바(액션 금지), 계층 이동은 내비게이션 스택, 독립 과업은 시트. **왼쪽 가장자리 스와이프 뒤로가기**는 절대 막지 않는다.
  - **터치·서체·색**: 최소 `44×44pt` 터치 타깃, **Dynamic Type** 시스템 스타일(하한 `11pt`, 본문 `17pt`, UI 본문은 SF Pro 유지), 시맨틱 시스템 컬러(`label`, `systemBackground`, `tint`)와 다크 모드 1급 지원, 시스템 머티리얼 블러 사용.
- **Android (`android` — Jetpack Compose · Views · React Native · Flutter Android)**
  - **크기별 탐색**: 좁은 화면은 하단 Navigation Bar(3~5개), 넓은 화면·태블릿은 Navigation Rail 또는 Drawer로 전환. **예측형 시스템 뒤로가기 제스처**를 반드시 존중한다.
  - **Edge-to-edge**: 상태바·내비게이션바·컷아웃·키보드(IME) 인셋을 빠짐없이 처리한다.
  - **터치·서체·색**: 최소 `48×48dp` 터치 타깃(인접 간격 `8dp` 이상), Material 3 타입 스케일과 `sp` 단위(고정 `px` 금지), Material 컬러 역할 토큰(`primary`, `surface`, `outline` 등)과 다크 테마·톤 엘리베이션 적용.


---

<!-- 참고 파일: references/craft-floor-ko.md -->
## 📎 참고 파일: `references/craft-floor-ko.md`

# UI 품질 하한선과 AI 슬롭 금지 기준 (Craft Floor)

**언제 읽나**: 화면 방향과 범위가 정해진 뒤, 어떤 크기든 UI 코드·마크업·스타일을 수정하기 직전에 반드시 읽는다(기획·비평만 수행할 때는 참고용으로만 확인). 요청자가 명시적으로 고정한 브리프나 확정된 시각 세계는 아래 항목보다 우선하지만, **절대 금지(`ban`)** 항목은 예외 없이 지킨다.

---

## 1. 반드시 통과해야 할 9가지 품질 기준 (Verify)

수정 후 한 번의 묶음 검수(데스크톱·모바일 동시 확인)에서 아래 9가지를 함께 점검한다.

1. **명도 대비 (Contrast)**
   - 일반 본문과 입력 플레이스홀더 텍스트 대비는 **4.5:1 이상**, 큰 텍스트(18pt 이상 또는 14pt 굵게)와 필수 UI 경계·아이콘은 **3:1 이상**을 만족한다.
   - 유채색 배경 위의 보조 텍스트에 무채색 회색(`#888`, `gray-500`)을 쓰지 않는다. 해당 배경의 색조나 전경색에서 명도·투명도를 조절해 조색한다.
2. **깊이감 (Depth)**
   - 그림자는 방향 오프셋(`y` 또는 `x/y`)과 부드러운 블러를 함께 둔다.
   - 오프셋 없는 유채색 네온 후광(`box-shadow: 0 0 24px rgba(...)`)은 깊이감이 아니라 장식 슬롭이다.
3. **간격과 리듬 (Spacing)**
   - 같은 의미 묶음 안은 촘촘하게, 다른 묶음 사이는 넉넉하게 띄운다.
   - 모든 제목은 **위쪽 여백 > 아래쪽 여백** 원칙을 지켜 자신이 이끄는 본문에 더 가깝게 붙인다. 실제 계산된 마진·패딩 값으로 확인한다.
4. **타이포그래피 (Type — 한글·영문 겸용 기준)**
   - **한 줄 길이**: 영문 본문은 `65~75ch`, **한국어 본문은 한 줄 32~42자(약 `55~70ch` 상당 폭)** 안팎으로 제한한다.
   - **한국어 줄바꿈과 행간**: 한국어 UI는 `word-break: keep-all`, `overflow-wrap: break-word`를 기본으로 두고 본문 행간 `1.6~1.75`를 확보한다. 한글 본문에 과도한 음수 자간을 주지 않는다.
   - **크기·자간·균형**: 디스플레이 제목 최대 `6rem`, 자간 하한 `-0.04em`, 제목에 `text-wrap: balance` 적용. 크기와 굵기 단계가 한눈에 구분되게 잡고, 실제 문구로 모바일·데스크톱 넘침을 확인한다.
5. **모션 (Motion)**
   - 요소마다 흩어진 호버 효과나 모든 섹션에 똑같은 페이드인을 깔지 않는다. 페이지의 성격을 드러내는 **의도된 핵심 모션 1개**에 집중한다.
   - 콘텐츠가 기본 상태에서 이미 보인 채로 지수형 감속(`cubic-bezier` ease-out 계열)을 적용한다.
   - 부드러움이 보장되는 범위에서는 `transform`/`opacity`뿐 아니라 `blur`, `backdrop-filter`, `clip-path`, `mask`, `shadow` 전이도 의도적으로 활용한다.
   - `prefers-reduced-motion: reduce`에서는 공간 이동을 제거하거나 크게 줄이되, 상태 변화와 위계 피드백은 투명도·색 변화로 남긴다(모든 전환을 `0.01ms`로 일괄 삭제해 피드백까지 죽이지 않는다).
6. **상태 완결성 (States)**
   - 모든 상호작용 요소에 `default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `error`, `empty` 상태를 빠짐없이 구현한다.
   - 로딩에는 화면 중앙 스피너 대신 레이아웃 구조를 유지하는 **스켈레톤**을 우선한다.
   - 빈 화면은 `"데이터가 없습니다"`로 끝내지 않고 첫 행동을 안내한다. 키보드 탭 순서와 반응형 배치를 끝까지 확인한다.
7. **브라우저 기본 표면 마감 (Browser Surfaces)**
   - 직접 그리지 않은 브라우저 기본 표면도 디자인 시스템의 일부다. 텍스트 선택(`::selection`), 입력 커서(`caret-color`), 스크롤바, 키보드 포커스 링(`:focus-visible`), 링크 밑줄 간격(`text-underline-offset`), 표·가격·지표의 고정폭 숫자(`font-variant-numeric: tabular-nums`)까지 팔레트에 맞춰 지정한다.
8. **UX 문구와 사실 보존 (Copy)**
   - 제품 고유의 실제 언어를 쓴다. 버튼과 컨트롤은 눌렀을 때 일어날 행동을 동사로 분명히 적고, 오류 메시지는 **무엇이 문제인지 + 어떻게 복구하는지**를 함께 알린다.
   - 기존 사실 문구·수치·가격·고객 사례를 임의로 교체하거나 지어내지 않는다. 사실 문구를 바꾸거나 새 주장을 넣기 전에는 사용자에게 확인한다.
   - 그린필드 시안에서 시연용 예시 데이터가 필요하면 실제 수준으로 작성하되, 방문자가 사실로 오해할 수 있는 수치·사례는 예시·시연 데이터임을 분명히 표시한다.
9. **요구사항 도달성 (Coverage)**
   - 사용자가 브리프에서 요구한 핵심 정보와 주 행동이 페이지 진입 후 수 초 안에 눈에 띄고 실제로 작동해야 한다.

---

## 2. 절대 금지 및 기본 거부할 AI 슬롭 패턴 (Refuse & Bans)

### 절대 금지 (`ban` — 어떤 브리프에서도 사용 불가)

- **제목 위 아이브로·키커 소라벨 (`ban`)**: 큰 제목 바로 위에 작은 대문자나 알약 배지로 `FEATURES`, `WHY US`, `OUR MISSION`, `핵심 기능` 따위를 얹는 2단 습관. 소라벨을 삭제하고 제목 한 문장으로 바로 말한다.
- **군국주의·우월주의·혐오 상징 장식 (`ban`)**: 욱일 광선, 나치·남부연합 문양 및 이를 양식화한 변형 등을 시각 장식으로 쓰는 행위. 역사·사실 문서 인용은 원문 그대로 두되, 디자인 장식은 중립 조형으로 대체한다.

### 상투적 페이지 골격 거부 (브리프가 명시하지 않았다면 재설계)

- 같은 크기의 **아이콘 + 제목 + 짧은 설명** 카드 3개를 나란히 반복해 페이지 전체를 채우는 구조 (**카드 안의 중첩 카드는 항상 잘못된 구조**)
- `거대한 숫자 + 작은 라벨 + 보조 지표 3개`로 고정된 히어로 지표 템플릿
- 순서 자체가 의미 있는 정보가 아닌데 장식으로 붙인 `01 / 02 / 03` 섹션 번호
- 작업 흐름 중단이나 집중 보호가 필요 없는 간단한 편집·확인에 띄우는 모달

### 뻔한 표면 습관 거부

- **그라데이션 텍스트**(`background-clip: text`) — 굵기·크기·색 대비로 강조한다.
- **장식용 글래스모피즘·배경 블러** — 뒤 요소가 비쳐야 할 구체적 역할 없이 유리 카드 남발 금지.
- **둥근 박스 한쪽 세로 강조선**(`border-left: 4px solid ...` 등 한쪽 면에만 그은 색 띠) — 전체 테두리, 연한 배경 색조, 또는 선행 아이콘·라벨로 대체한다.
- **네오브루탈리즘 세계가 아닌데 쓰는 딱딱한 오프셋 그림자**(`box-shadow: 4px 4px 0`).
- **실제 콘텐츠를 대신하는 가짜 장식 위젯** — 의미 없는 미니 스파크라인, 원형 진행률 링, 빈 둥근 그림자 박스.
- **기술 느낌 연출용 모노스페이스 서체** — 모노스페이스는 코드·데이터·측정값에만 쓴다.
- **개성 없는 시스템 디스플레이 서체와 이모지 아이콘** — Impact, Arial Black, 기본 시스템 산세리프로 브랜드 디스플레이를 때우지 않는다. UI 아이콘 자리에 이모지(`🚀`, `✨`, `🔥`)나 유니코드 기호를 넣지 말고 일관된 선 굵기의 아이콘 라이브러리나 직접 작성한 SVG를 쓴다.
- **유기적 사진에 씌운 기하학 마스크** — 인물·사물 사진을 원·다각형·방사형 그라데이션으로 어색하게 잘라내지 말고 배경 분리 에셋이나 정직한 프레임을 쓴다.
- **근거 없는 다크/라이트 테마 선택** — "개발자 도구니까 다크", "문서니까 라이트" 같은 업종 관성 대신, **누가·어디서·어떤 주변 조명 아래 쓰는지** 물리적 사용 장면 한 문장으로 명암을 결정한다.

---

## 3. AI 수렴 클리셰 자가 점검 (Calibration)

브리프가 미학을 열어 두었는데 결과물이 아래 4가지 AI 수렴 패턴 중 하나로 흘렀다면, 제품 고유 세계에서 다시 도출한다(단, 사용자가 명시적으로 요구한 경우는 존중).

1. 따뜻한 크림 배경 + 고대비 세리프 제목 + 테라코타/시그널 레드 포인트
2. 거의 검은 배경 + 네온 1색 포인트 + 빛나는 테두리
3. 신문형 가는 구분선 + 이탤릭 세리프 제목 + 작은 자간 넓은 모노 소라벨
4. 원색 배경 + 검은 테두리 박스 + 딱딱한 그림자 + 굵은 장체 제목

영문 디스플레이 서체를 고를 때 `Inter`(디스플레이 용도), `Space Grotesk`, `Playfair Display`, `Fraunces`, `Cormorant`, `Lora`, `Crimson`, `Newsreader`, `Syne`, `Space Mono`, `IBM Plex`, `DM Sans`, `DM Serif`, `Outfit`, `Plus Jakarta Sans`, `Instrument Sans`를 습관적으로 골랐다면, 다른 서체로 대체할 수 없는 분명한 이유가 있는지 자문한다. 한글 화면에서도 Pretendard 하나로 모든 성격을 뭉개지 말고, 운영·읽기 화면의 단정한 본문 서체와 설득·체험 화면의 개성 있는 제목 서체를 목적에 맞게 구분한다.

> 품질 하한선은 기본기를 지킬 뿐 방향을 대체하지 않는다. 모든 점검을 통과했다면 확정된 시각 세계에 과감하게 집중한다. 무난함과 몰입 사이에서 망설여질 때는 확정된 방향에 끝까지 몰입한다.


---

<!-- 참고 파일: references/platforms.md -->
## 📎 참고 파일: `references/platforms.md`

# Claude · Gemini · ChatGPT(Codex) 설치 및 환경별 실행

동일한 `impeccable/SKILL.md`, `references/`, `agents/`가 원본이다. [공식 스킬 페이지](https://skill.songpro.app/?skill=impeccable#skills)에서 플랫폼에 맞는 파일(`dist/impeccable.zip` 또는 `bundles/impeccable.md`)을 골라 설치하거나 바로 불러 쓴다. 어느 한 플랫폼 전용 스킬이 아니며, 현재 세션에서 허용된 도구만으로 완결한다.

## 1. 서비스별 설치와 호출

### Claude 웹 · 데스크톱 · 모바일 앱 (`claude.ai`)

- **설치**: 설정 → 기능(Capabilities)에서 **코드 실행 및 파일 생성**을 켠 뒤, 스킬 → 스킬 업로드에서 `dist/impeccable.zip`(또는 개발 묶음 `songpro-dev.zip`)을 그대로 올린다.
- **호출**: 새 대화에서 `"임페커블로 이 대시보드 비평해줘"`, `"/impeccable polish"`, `"UI다듬기: 가격 페이지 AI 티 빼고 다시 설계해줘"`처럼 요청한다.
- **미리보기**: HTML·React 화면 시안이나 수정본은 **아티팩트(Artifacts)**로 바로 렌더링해 시각적으로 확인한다.

### Claude Code (로컬 터미널)

- **플러그인 설치**: 대화창에 아래 두 줄을 입력한다.
  ```text
  /plugin marketplace add codersongpro/skill
  /plugin install songpro-dev@songpro
  ```
- **단독 폴더 설치**: 프로젝트의 `.claude/skills/impeccable/` 또는 전역 `~/.claude/skills/impeccable/`에 스킬 폴더 전체를 복사한다.
- **호출**: `/impeccable`, `/impeccable critique`, `/impeccable polish` 또는 자연어 요청.
- **실시간 자동 감지 훅(선택)**: 파일 수정마다 자동으로 슬롭을 잡아내는 로컬 훅까지 함께 쓰려면 원본 CLI `npx impeccable install --providers=claude`를 병행할 수 있다.

### Gemini CLI

- **설치**: 아래 명령으로 설치하거나, `.gemini/skills/impeccable/`(전역 `~/.gemini/skills/impeccable/`)에 스킬 폴더 전체를 두고 대화에서 `/skills reload`를 실행한다.
  ```bash
  gemini skills install https://github.com/codersongpro/skill.git --path skills/impeccable
  ```
- **호출**: `"임페커블로 현재 화면 감사해줘"`처럼 요청한다. 로컬 셸과 브라우저가 열려 있으면 `references/upstream/scripts/impeccable` 런처로 `context`, `detect`, `shot`, `critique-storage`까지 실행할 수 있다.

### Gemini 웹 · Gem · Canvas

- **권장 방식 (Gem·대화 첨부)**: 단일 파일 번들 `bundles/impeccable.md`(또는 `songpro-dev.md`)를 **Gem 만들기 → 지식(Knowledge)**에 올리거나 대화·Canvas에 첨부한다. 지침 칸에 `"올린 impeccable 스킬의 원칙과 명령 절차를 그대로 따른다"`를 적는다.
- **웹 스킬 업로드**: Gemini 웹(Customize → Skills → Create → Upload)에서 `dist/impeccable.zip` 또는 `impeccable/` 폴더를 올려 사용할 수도 있다. 웹 환경은 외부 네트워크 스크립트 실행을 제한하지만, 내장 한국어 플레이북(`references/craft-floor-ko.md`, `references/commands-ko.md`)이 모두 함께 들어 있으므로 23개 명령 전체가 런처 없이 완결 동작한다.
- **미리보기**: HTML·React 시안과 변형 비교는 **Canvas**에서 바로 렌더링해 확인한다.

### ChatGPT 웹 · 앱 · 프로젝트 · 맞춤형 GPT (GPTs)

- **설치**: 단일 파일 번들 `bundles/impeccable.md`(또는 `songpro-dev.md`)를 **프로젝트 → 파일**이나 **GPT 만들기 → 지식(Knowledge)**에 올린다. 설치 없이 쓸 때는 대화창에 파일을 첨부하거나 `AGENTS.md` 시작 문장으로 링크를 불러온다.
- **지침 문장**: `"임페커블(impeccable) 스킬의 품질 하한선과 23개 명령 절차를 그대로 적용한다. 답의 첫 줄에 적용한 스킬과 명령을 밝힌다."`
- **미리보기**: HTML·React 화면 설계와 변형안 비교는 **Canvas**를 활용해 즉시 렌더링한다.

### OpenAI Codex CLI 및 Agent Skills 호환 도구

- **설치**: 저장소를 클론하거나 `.agents/skills/impeccable/`에 스킬 폴더 전체를 배치한다. `agents/openai.yaml`과 원본 하위 에이전트 정의(`references/upstream/agents/*.toml`)가 함께 들어 있다.
- **호출**: `/skills` 메뉴나 `$impeccable`, 또는 자연어로 요청한다.

---

## 2. 실행 환경별 자동 대체 규칙 (AI 에이전트 필독)

`$S`는 `<이 스킬 폴더>/references/upstream`을 가리킨다. 로컬 코딩 에이전트(Claude Code, Gemini CLI, Codex CLI 등)에서는 원본 런처(`$S/scripts/impeccable`)와 브라우저 도구를 우선 사용하고, 런처·로컬 포트·하위 에이전트를 쓸 수 없는 웹 채팅·샌드박스·모바일 환경에서는 아래 표에 따라 **재시도 없이 즉시 대체**한다.

| 단계·기능 | 로컬 코딩 에이전트 (셸·브라우저 가능) | 웹 채팅 · 샌드박스 · 모바일 (자동 대체) |
|---|---|---|
| **맥락 로드** (`context`) | 세션당 1회 `$S/scripts/impeccable context` 실행 (`--target <경로>` 지원). 실패 시 재시도 금지. | 첫 실패 또는 셸 불가 시 `"런처를 사용할 수 없어 기존 프로젝트 맥락을 직접 읽고 진행합니다."` 한 줄을 알리고 `PRODUCT.md`, `DESIGN.md`, 첨부 코드·스크린샷을 직접 읽는다. |
| **신규 방향 선택** (`concept-seed` + `serve-question`) | `$S/scripts/impeccable concept-seed`로 방향·도전안을 뽑고 `serve-question --start` 로컬 결정 페이지를 열어 선택받는다. | 네트워크·로컬 포트를 못 쓰면 채팅이나 질문 도구에서 쉬운 이름과 한 줄 설명을 갖춘 **3가지 방향 카드**(**① 주 추천 방향**, **② 대안 방향**, **③ 업계 정석**)를 제시하고 선택을 기다린다. 가능하면 Canvas·아티팩트로 첫 화면 스케치를 함께 보여 준다. |
| **안티패턴 감지·정렬 측정** (`detect`, `shot`, `measure align`) | `$S/scripts/impeccable detect --json`, `shot`, `first-viewport`, `measure align` 실행. 브라우저 MCP가 있으면 함께 검증. | `references/craft-floor-ko.md` 체크리스트로 마크업·CSS·토큰·명도 대비·간격·상태를 코드 수준에서 전수 대조한다. 결과 끝에 `"자동 감지 엔진 및 브라우저 픽셀 측정은 환경 제약으로 미실행"`을 한 줄로 밝힌다. |
| **독립 비평·검수 하위 에이전트** (`critique` A/B, `finish-reviewer`, `documenter`) | 하위 에이전트 도구가 있으면 `critique`는 평가 A(디자인)와 평가 B(감지기·브라우저)를 격리 병렬 실행, 신규 제작 마감은 `impeccable-finish-reviewer`와 `impeccable-documenter` 위임. | 하위 에이전트가 없으면 단일 컨텍스트에서 **1단계(디자인·UX 평가)를 끝낸 뒤 2단계(코드·안티패턴 대조)**를 순차 수행한다. 보고서 첫 줄에 `*하위 에이전트를 쓸 수 없는 환경이라 단일 패스로 순차 검토했습니다.*`처럼 사유를 밝힌다. |
| **실시간 브라우저 변형** (`live`, `generate`) | 실행 중인 로컬 개발 서버에 `$S/scripts/impeccable live` 오버레이를 띄워 요소 선택·HMR 변형 교체. | 지정한 요소나 섹션의 **전환 가능한 변형 N개(기본 3개)**를 단일 HTML/React 미리보기(아티팩트·Canvas 탭 전환기) 또는 나란히 비교할 수 있는 코드 블록으로 제시하고 선택받아 반영한다. |
| **비평·감사 이력 저장** (`critique-storage`, `audit-storage`) | `.impeccable/critique/`와 `.impeccable/audit/`에 스냅샷과 추이 기록. | 파일 쓰기가 가능하면 마크다운 파일로 저장하고, 채팅 전용이면 다음 `polish`에서 이어 쓸 수 있게 심각도·위치·수정안 요약 표를 답변 끝 접기 블록으로 남긴다. |

---

## 3. 공통 검증 원칙

1. **런처 부재로 작업을 멈추지 않는다**: 셸이나 바이너리가 없어도 `references/craft-floor-ko.md`와 `references/commands-ko.md`만으로 설계·비평·감사·코드 수정까지 끝까지 완료한다.
2. **실행 여부 정직 표기**: 실제 브라우저 렌더링·스크린샷 확인을 못 했으면 완료 선언에 검증한 범위(정적 코드·토큰·반응형 분기)와 미검증 범위(실제 픽셀 렌더·터치 제스처·폰트 로딩)를 구분해 적는다.
3. **사실과 개인정보 보호**: 기존 제품의 사실 문구·수치·고객 사례를 임의로 바꾸지 않으며, 학생·고객 개인정보나 API 키를 예시 화면이나 저장 파일에 넣지 않는다.


---

## 🧩 원본 하위 스킬·자료 (링크)

`references/upstream/`의 원본 파일 70개는 번들에 넣지 않고 링크로 둡니다. 본문의 단계 표에서 필요한 문서만 열어 읽습니다. Claude에 zip으로 설치했다면 파일이 이미 들어 있습니다.

- `references/upstream/NOTICE.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/NOTICE.md
- `references/upstream/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/SKILL.md
- `references/upstream/reference/adapt.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/adapt.md
- `references/upstream/reference/adapt.native.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/adapt.native.md
- `references/upstream/reference/android.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/android.md
- `references/upstream/reference/animate.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/animate.md
- `references/upstream/reference/audit.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/audit.md
- `references/upstream/reference/audit.native.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/audit.native.md
- `references/upstream/reference/bolder.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/bolder.md
- `references/upstream/reference/clarify.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/clarify.md
- `references/upstream/reference/colorize.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/colorize.md
- `references/upstream/reference/component-review.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/component-review.md
- `references/upstream/reference/craft-floor.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/craft-floor.md
- `references/upstream/reference/craft.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/craft.md
- `references/upstream/reference/critique-rubric.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/critique-rubric.md
- `references/upstream/reference/critique.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/critique.md
- `references/upstream/reference/degraded/asset-producer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/degraded/asset-producer.md
- `references/upstream/reference/degraded/documenter.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/degraded/documenter.md
- `references/upstream/reference/degraded/finish-reviewer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/degraded/finish-reviewer.md
- `references/upstream/reference/degraded/manual-edit-applier.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/degraded/manual-edit-applier.md
- `references/upstream/reference/degraded/motion-reviewer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/degraded/motion-reviewer.md
- `references/upstream/reference/delight.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/delight.md
- `references/upstream/reference/distill.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/distill.md
- `references/upstream/reference/doctor.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/doctor.md
- `references/upstream/reference/document.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/document.md
- `references/upstream/reference/extract.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/extract.md
- `references/upstream/reference/generate.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/generate.md
- `references/upstream/reference/harden.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/harden.md
- `references/upstream/reference/hooks.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/hooks.md
- `references/upstream/reference/init.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/init.md
- `references/upstream/reference/ios.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/ios.md
- `references/upstream/reference/layout.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/layout.md
- `references/upstream/reference/live-setup.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/live-setup.md
- `references/upstream/reference/live.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/live.md
- `references/upstream/reference/mode-operate.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/mode-operate.md
- `references/upstream/reference/mode-persuade.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/mode-persuade.md
- `references/upstream/reference/mode-read.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/mode-read.md
- `references/upstream/reference/new-work-comp.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/new-work-comp.md
- `references/upstream/reference/new-work-world.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/new-work-world.md
- `references/upstream/reference/new-work.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/new-work.md
- `references/upstream/reference/onboard.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/onboard.md
- `references/upstream/reference/operate.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/operate.md
- `references/upstream/reference/optimize.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/optimize.md
- `references/upstream/reference/overdrive.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/overdrive.md
- `references/upstream/reference/polish.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/polish.md
- `references/upstream/reference/quieter.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/quieter.md
- `references/upstream/reference/region-map.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/region-map.md
- `references/upstream/reference/routing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/routing.md
- `references/upstream/reference/shape.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/shape.md
- `references/upstream/reference/typeset.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/typeset.md
- `references/upstream/reference/visualize.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/reference/visualize.md
- `references/upstream/LICENSE`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/LICENSE
- `references/upstream/agents/impeccable_asset_producer.toml`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/agents/impeccable_asset_producer.toml
- `references/upstream/agents/impeccable_documenter.toml`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/agents/impeccable_documenter.toml
- `references/upstream/agents/impeccable_finish_reviewer.toml`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/agents/impeccable_finish_reviewer.toml
- `references/upstream/agents/impeccable_manual_edit_applier.toml`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/agents/impeccable_manual_edit_applier.toml
- `references/upstream/agents/impeccable_motion_reviewer.toml`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/agents/impeccable_motion_reviewer.toml
- `references/upstream/agents/openai.yaml`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/agents/openai.yaml
- `references/upstream/scripts/VERSION`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/VERSION
- `references/upstream/scripts/command-metadata.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/command-metadata.json
- `references/upstream/scripts/data/font-index-failures.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/data/font-index-failures.json
- `references/upstream/scripts/data/font-index.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/data/font-index.json
- `references/upstream/scripts/engine-checksums.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/engine-checksums.txt
- `references/upstream/scripts/impeccable`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/impeccable
- `references/upstream/scripts/impeccable.cmd`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/impeccable.cmd
- `references/upstream/scripts/live-browser-dom.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/live-browser-dom.js
- `references/upstream/scripts/live-browser-ignores.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/live-browser-ignores.js
- `references/upstream/scripts/live-browser-session.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/live-browser-session.js
- `references/upstream/scripts/live-browser.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/live-browser.js
- `references/upstream/scripts/modern-screenshot.umd.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/impeccable/references/upstream/scripts/modern-screenshot.umd.js


---

# 저작권 및 이용 약관: impeccable

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

pbakaus/impeccable (Paul Bakaus)에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to the Licensor for inclusion in the Work by the copyright
      owner or by an individual or Legal Entity authorized to submit on
      behalf of the copyright owner. For the purposes of this definition,
      "submitted" means any form of electronic, verbal, or written
      communication sent to the Licensor or its representatives, including
      but not limited to communication on electronic mailing lists, source
      code control systems, and issue tracking systems that are managed by,
      or on behalf of, the Licensor for the purpose of discussing and
      improving the Work, but excluding communication that is conspicuously
      marked or otherwise designated in writing by the copyright owner as
      "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS

   Copyright 2025 Paul Bakaus

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.

---
Attribution Notices (from pbakaus/impeccable NOTICE.md & README.md):

Impeccable originally started from Anthropic's frontend-design skill (Apache License 2.0).

Platform Design Skills:
The reference/ios.md and reference/android.md platform reference files are distilled from ehmo's platform-design-skills (Apple Human Interface Guidelines and Material Design 3 rules), rewritten in Impeccable's voice.
Original work: https://github.com/ehmo/platform-design-skills
Original license: MIT
Author: ehmo
```
