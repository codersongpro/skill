# 디자인 플러그인 5종 (선택 사용)

랜딩 제작 절차의 특정 단계에서 꺼내 쓰는 외부 디자인 도구다. 쓸 수 있는 환경일 때만 쓰고, 없으면 이 스킬의 기본 절차대로 진행한다.

- 정리 기준일: 2026-12-10. 명령어·요금은 바뀔 수 있으니 설치 전에 각 공식 링크에서 다시 확인한다.
- 출처: 각 도구 공식 사이트·저장소를 기준으로 정리했다.
- 각 도구의 저작권과 라이선스는 해당 제작사·저장소를 따른다. 이 파일은 설치·사용 순서만 요약한다.

## 쓸 수 있는 조건 (먼저 확인)

| 항목 | 조건 |
|---|---|
| 실행 환경 | 컴퓨터에 설치한 코딩 에이전트: Claude Code(5개 모두), Codex(5개 모두 공식 설치법 있음). Claude 채팅창·ChatGPT·휴대폰에서는 안 된다. Gemini CLI는 공식 문서에 없다 |
| 운영체제 | 공식 안내는 macOS 기준. Windows는 다섯 도구 모두 공식 문서에 없다(시도는 가능하나 보장 안 됨) |
| 준비물 | Node.js. Astryx는 22.13 이상, `npx skills` 설치 도구는 22.20 이상 |
| 비용 | Astryx·Hallmark·Hairline·Unslop 무료 공개. 21st는 로그인 필요, 검색 무료, 무료 플랜은 하루 2회 복사(무제한은 Builder 요금제부터) |
| 설치 위치 | 터미널에서 랜딩페이지를 만들 폴더로 이동한 뒤 설치. 설치 후 에이전트를 껐다가 같은 폴더에서 다시 연다 |

조건이 맞지 않으면 이 파일은 건너뛰고, 사용자에게 "디자인 플러그인은 로컬 Claude Code·Codex에서만 동작해 기본 절차로 진행한다"고 한 줄로 알린다.

## 절차별로 쓰는 도구

| 랜딩 절차 단계 | 도구 | 하는 일 | 언제 쓰나 |
|---|---|---|---|
| 2. 디자인 고르기 | ② Hallmark | 종이·글꼴·색까지 정한 테마 50개 중 3개를 추천하고 하나로 화면을 만든다 | 빈 화면에서 시작하고 참고 앱·포스터가 없을 때. 후보 3개를 "방향 후보 2~3개"로 쓴다 |
| 2. 디자인 고르기 / 4. 만들기 | ① Astryx (Meta, Beta) | 메타 디자인 시스템의 화면 부품 190여 개와 테마를 꺼내 쓴다 | npm 프로젝트(React 등)로 만들 때만. HTML 파일 하나로 만들면 쓰지 않는다 |
| 4. 만들기 | ③ 21st MCP | 버튼·가격표·메뉴 등 화면 부품 1만 2천여 개를 검색해 가져온다 | 가격표·FAQ·후기처럼 특정 섹션 부품이 필요할 때. 하루 2회 복사 제한을 감안해 꼭 필요한 섹션에만 |
| 4. 만들기 | ④ Hairline | 마우스에 반응해 기울고 도는 선 그림 33종 + 같은 규칙으로 새 그림을 그리는 스킬 | 히어로 그림, 사용 순서·신청 과정 도식이 필요하고 사진·스크린샷이 없을 때 |
| 5. 확인 | ⑤ Unslop | 다 만든 화면에서 AI 흔적을 먼저 찾고 간격·색·아이콘·문구·글꼴·배치·세부·그림·움직임 9가지를 차례로 고친다 | `check_page.js` 자동 점검을 통과한 뒤 마지막 다듬기 |

5개를 다 깔 필요는 없다. 빈 화면에서 시작하면 Hallmark, 다 만든 화면을 다듬으려면 Unslop 하나부터 쓴다.

## 설치 명령과 요청 문장

설치는 사용자 컴퓨터에 외부 패키지를 들이는 일이다. 에이전트가 임의로 설치하지 않고, 쓸 도구와 아래 명령을 보여 준 뒤 사용자 승인을 받고 실행한다.

### ① Astryx — astryx.atmeta.com

Claude Code
```
npm install @astryxdesign/core @astryxdesign/theme-neutral @stylexjs/stylex
npm install -D @astryxdesign/cli
npx @astryxdesign/cli init --agent claude
```
Codex
```
npx @astryxdesign/cli init --agent codex
```
요청 문장
```
Astryx로 [소개할 대상] 랜딩페이지를 만들어 줘. [대상]에 어울리는 Astryx 테마도 골라서 적용해 줘.
```
- 요청에 「파일 하나로」를 붙이면 Astryx를 건너뛰고 직접 짜 버린다. Astryx를 쓸 때는 빼고 요청한다.
- 결과가 npm 프로젝트가 되므로 이 스킬 4단계의 "HTML 파일 하나" 원칙 대신 빌드 결과물(`dist/` 등)을 전달·배포한다.

### ② Hallmark — usehallmark.com

Claude Code
```
npx skills add nutlope/hallmark -g --agent claude-code
```
Codex
```
npx skills add nutlope/hallmark -g --agent codex
```
요청 문장 (Codex는 `/hallmark` 대신 `$hallmark`)
```
/hallmark [만들 사이트 설명, 예: 학급 독서기록 앱 소개 페이지]
```
- 추천받은 테마 3개는 2단계 "방향 후보"로 다루고, 이 스킬의 금지 조합(크림+세리프+테라코타, 보라 그라데이션+유리 카드)과 대비 기준으로 거른다.
- 테마의 영문 폰트는 한글 폰트 원칙에 맞게 바꾼다.

### ③ 21st MCP — 21st.dev/mcp

Claude Code
```
npx @21st-dev/cli@latest init --client claude
```
Codex
```
npx @21st-dev/cli@latest init --client codex
```
요청 문장
```
21st에서 [가격표] 부품 찾아서 내 페이지에 넣어 줘
```
- 처음 쓸 때 로그인 창이 뜬다. 로그인은 사용자가 직접 한다.
- 가져온 부품은 이 스킬의 디자인 토큰(`:root` 변수)과 글씨 원칙(본문 16px+, 보조 14px+)에 맞게 고친다.

### ④ Hairline — hairline.lucasmarkes.com

Claude Code
```
npx skills add lucasmarkes/hairline --agent claude-code
```
Codex
```
npx skills add lucasmarkes/hairline --agent codex
```
요청 문장
```
/hairline-create [그리고 싶은 것, 예: 교사가 앱으로 공문을 정리하는 과정]
```
- 움직이는 그림이므로 `prefers-reduced-motion`이면 멈추게 한다. 장식용이면 `aria-hidden="true"`.

### ⑤ Unslop — github.com/heydamir/unslop

Claude Code
```
claude plugin install unslop --marketplace heydamir/unslop
```
예전 버전 Claude Code
```
claude plugin marketplace add heydamir/unslop
claude plugin install unslop@heydamir
```
Codex
```
$skill-installer install https://github.com/heydamir/unslop/tree/main/skills/unslop
```
요청 문장
```
/unslop 이 화면
```
- Unslop이 문구를 고치면 이 스킬의 문체 원칙과 `humanize-korean.md`로 다시 확인한다. 내용·수치·고유명사는 바꾸지 않는다.
- 고친 뒤 `check_page.js`를 한 번 더 돌린다.

## 문제 해결

- 설치했는데 에이전트가 도구를 모른다: 에이전트를 끄고 같은 폴더에서 다시 연다.
- Windows에서 설치가 실패한다: 공식 지원 범위 밖이다. 해당 도구 없이 기본 절차로 진행한다.
- 21st 복사 한도를 넘었다: 그 섹션은 직접 만든다.
