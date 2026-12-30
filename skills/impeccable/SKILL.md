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

원 저작물: [pbakaus/impeccable](https://github.com/pbakaus/impeccable) v4.13.22 (Copyright 2025 Paul Bakaus, Apache License 2.0; 커밋 `98b3a9d`, `ios.md`·`android.md` 원 저작물은 ehmo `platform-design-skills` MIT). 원본 유니버설 스킬(`.agents/skills/impeccable/` 전체와 `LICENSE`, `NOTICE.md`)을 [references/upstream/](references/upstream/SKILL.md)에 그대로 담고 [LICENSE](references/upstream/LICENSE)와 [NOTICE.md](references/upstream/NOTICE.md)를 함께 두었다. 이 한국어 본문과 내장 참고 문서 3종은 Claude·Gemini·ChatGPT(Codex) 모든 환경에서 런처 유무와 무관하게 바로 쓸 수 있도록 번역·재구성한 수정본이다.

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

이 스킬은 **Claude(웹·앱·Claude Code)**, **Gemini(웹·Gem·Canvas·Gemini CLI)**, **ChatGPT(웹·프로젝트·GPTs·Canvas·Codex CLI)** 모두에서 같은 품질 기준으로 작동한다. 환경별 설치법과 자동 대체 규칙은 [platforms.md](references/platforms.md)를 따른다.

- **로컬 코딩 에이전트 (셸·브라우저 가능)**: `$S`를 `<이 스킬 폴더>/references/upstream`으로 두고 세션 시작 시 1회 `$S/scripts/impeccable context`를 실행한다(대상 파일이 있으면 `--target <경로>`). `detect`, `shot`, `first-viewport`, `serve-question`, `live` 등 원본 엔진 명령과 하위 에이전트를 활용할 수 있다.
- **웹 채팅 · Gem · GPT · 모바일 (런처·포트·하위 에이전트 불가)**: 런처 실행을 시도하지 않거나 첫 실패 시 재시도하지 않고, `"런처를 사용할 수 없어 기존 프로젝트 맥락을 직접 읽고 진행합니다."` 한 줄을 알린 뒤 내장 한국어 문서([craft-floor-ko.md](references/craft-floor-ko.md), [commands-ko.md](references/commands-ko.md))로 모든 절차를 완결한다.

## 진행 순서

1. **맥락·대상 확인**: 기존 `PRODUCT.md`, `DESIGN.md`, 대상 코드·캡처를 먼저 읽는다(로컬 환경은 `$S/scripts/impeccable context` 1회 실행).
2. **명령·플레이북 선택**: 요청에 맞는 명령을 아래 표와 [commands-ko.md](references/commands-ko.md)에서 고른다. 인자 없이 호출되면 메뉴만 추천하고 자동 실행하지 않는다. 신규 화면·리디자인이면 `new-work` 7단계를 따른다.
3. **품질 하한선 확인 (UI 수정 전 필수)**: 크기와 무관하게 UI 코드·마크업을 고치기 직전 [craft-floor-ko.md](references/craft-floor-ko.md)의 9가지 품질 기준과 절대 금지·AI 슬롭 목록을 반드시 대조한다(기획·비평만 할 때는 건너뛴다).
4. **구현 및 묶음 검수**: 데스크톱·모바일(또는 네이티브 기기)을 한 번에 점검해 결함을 일괄 수정하고, 검증한 범위와 환경 제약으로 검증하지 못한 항목을 정직하게 구분해 보고한다.

## 23개 명령과 원본 플레이북

내장 한국어 상세 절차는 [commands-ko.md](references/commands-ko.md)에 모두 들어 있다. 로컬 설치 환경에서 세부 플래그나 영문 원문이 필요하면 오른쪽 원본 문서를 함께 연다.

| 분류 | 명령 | 언제 쓰나 | 원본 문서 |
|---|---|---|---|
| **안내** | 인자 없음 (`routing`) | 지금 무엇을 하면 좋을지 상황별 추천 메뉴 보기 | [routing.md](references/upstream/reference/routing.md) |
| **구축** | 신규 제작 (`new-work`) | 새 화면 설계·구현 또는 시각 세계 전면 리디자인 | [new-work.md](references/upstream/reference/new-work.md) · [world](references/upstream/reference/new-work-world.md) · [comp](references/upstream/reference/new-work-comp.md) |
| **구축** | `shape` | 코딩 전 짧은 인터뷰로 UX·UI 기획 브리프 확정 | [shape.md](references/upstream/reference/shape.md) |
| **구축** | `init` (`teach`) | 프로젝트 사용자·브랜드·원칙을 `PRODUCT.md`로 정리 | [init.md](references/upstream/reference/init.md) |
| **구축** | `document` | 기존 코드에서 토큰·패턴을 뽑아 `DESIGN.md` 생성 | [document.md](references/upstream/reference/document.md) |
| **구축** | `extract` | 흩어진 스타일·조각을 디자인 토큰과 공통 컴포넌트로 통합 | [extract.md](references/upstream/reference/extract.md) |
| **평가** | `critique` | 닐슨 10원칙(40점) UX 비평·페르소나 점검·우선 수정안 | [critique.md](references/upstream/reference/critique.md) · [rubric](references/upstream/reference/critique-rubric.md) |
| **평가** | `audit` | 접근성·성능·테마·반응형·구현 무결성(20점) 기술 감사 | [audit.md](references/upstream/reference/audit.md) · [native](references/upstream/reference/audit.native.md) |
| **정제** | `polish` | 출시 전 정렬·간격·상태·일관성 최종 품질 마감 | [polish.md](references/upstream/reference/polish.md) |
| **정제** | `bolder` | 밋밋하고 안전하기만 한 화면의 시각적 존재감 강화 | [bolder.md](references/upstream/reference/bolder.md) |
| **정제** | `quieter` | 과하고 시끄러운 화면의 시각 강도를 차분하게 정리 | [quieter.md](references/upstream/reference/quieter.md) |
| **정제** | `distill` | 불필요한 요소와 복잡도를 덜어 본질만 남기기 | [distill.md](references/upstream/reference/distill.md) |
| **정제** | `harden` | 오류·빈 값·초장문·다국어·경계 조건 실전 내구성 강화 | [harden.md](references/upstream/reference/harden.md) |
| **정제** | `onboard` | 첫 방문 안내, 빈 화면, 핵심 가치 도달 흐름 설계 | [onboard.md](references/upstream/reference/onboard.md) |
| **강화** | `animate` | 목적 있는 모션·전환과 `reduced-motion` 대안 적용 | [animate.md](references/upstream/reference/animate.md) |
| **강화** | `colorize` | 회색조·단조로운 화면에 전략적 색 체계 도입 | [colorize.md](references/upstream/reference/colorize.md) |
| **강화** | `typeset` | 서체·위계·행간·자간·한 줄 길이 등 타이포그래피 개선 | [typeset.md](references/upstream/reference/typeset.md) |
| **강화** | `layout` | 단조로운 격자 탈피, 간격 리듬과 시각 위계 정비 | [layout.md](references/upstream/reference/layout.md) |
| **강화** | `delight` | 기억에 남는 개성과 정교한 마이크로 인터랙션 추가 | [delight.md](references/upstream/reference/delight.md) |
| **강화** | `overdrive` | 셰이더·스프링 물리·스크롤 연출 등 야심 찬 기술 표현 | [overdrive.md](references/upstream/reference/overdrive.md) |
| **수정** | `clarify` | 모호한 버튼·라벨·오류 문구·안내 텍스트 UX 라이팅 개선 | [clarify.md](references/upstream/reference/clarify.md) |
| **수정** | `adapt` | 모바일·태블릿·데스크톱·인쇄 반응형과 터치 타깃 적응 | [adapt.md](references/upstream/reference/adapt.md) · [native](references/upstream/reference/adapt.native.md) |
| **수정** | `optimize` | 로딩·리렌더·이미지·애니메이션 프레임 등 UI 성능 개선 | [optimize.md](references/upstream/reference/optimize.md) |
| **반복** | `live` | 로컬 브라우저에서 요소를 골라 실시간 변형 비교·반영 | [live.md](references/upstream/reference/live.md) |
| **반복** | `generate` | 지정한 요소의 변형 N개를 즉시 생성해 비교·선택 | [generate.md](references/upstream/reference/generate.md) |

- **네이티브 및 보조 문서**: [iOS HIG 기준](references/upstream/reference/ios.md) · [Android Material 3 기준](references/upstream/reference/android.md) · [원본 Craft Floor](references/upstream/reference/craft-floor.md) · [감지 훅 설정](references/upstream/reference/hooks.md) · [상태 점검(doctor)](references/upstream/reference/doctor.md).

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
