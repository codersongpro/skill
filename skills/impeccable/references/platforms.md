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
