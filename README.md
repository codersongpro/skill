# 송프로 스킬 모음 (Songpro Skills)

Claude·ChatGPT·Gemini 어디서든 **이 저장소 링크만 주면** 바로 쓸 수 있는 개인 스킬 65개입니다.

<p align="center"><img src="docs/demo.svg" alt="Claude·ChatGPT·Gemini에서 학부모 문자, 여행계획, 자리배치, 보험정리, 학교예산, 냉장고털기 스킬을 적용하는 장면" width="760"></p>

- 🌐 소개 페이지 (스킬 검색·프롬프트 복사): https://skill.songpro.app
- 🧭 상황별 스킬 안내문: [GUIDE.md](GUIDE.md)
- 🖨 동료 교사 배포용 A4 안내문: [docs/guide-a4.html](docs/guide-a4.html) (내려받아 브라우저로 열기 → 화면에서 수정 → Word·PDF 저장)
- 📋 전체 목록: [SKILLS.md](SKILLS.md)
- 🤖 AI가 읽는 사용 규칙: [AGENTS.md](AGENTS.md)
- 🗂 프로그램용 인덱스: [skills.json](skills.json)

---

## 1. 가장 빠른 사용법 (모든 AI 공통)

아래 문장을 채팅창에 그대로 붙여넣고, `○○○` 자리에 하고 싶은 일을 적습니다.

```text
https://raw.githubusercontent.com/codersongpro/skill/main/AGENTS.md 를 읽고 그 규칙대로 해줘.
그다음 https://raw.githubusercontent.com/codersongpro/skill/main/SKILLS.md 에서 알맞은 스킬을 골라
스킬 본문과 해당 단계에서 필요한 자료만 읽고 ○○○ 해줘.
```

설치했거나 아래 시작 문장을 공유한 상태라면 스킬 이름 없이 평소 말투로 요청하세요. 요청에 맞는 스킬과 단계만 읽습니다. 통합 전 이름으로 공유한 개별 링크와 설치 ZIP도 열 수 있습니다.

특정 스킬을 바로 지정할 때:

```text
https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-munche/SKILL.md 를 읽고 아래 글을 공문체로 바꿔줘.
```

> 링크를 못 읽는 환경(웹 검색 꺼짐, 일부 모바일 앱)이면 → 아래 **3. 파일로 넣기**를 쓰세요.

---

## 2. 서비스별 설치 (한 번 해두면 계속 사용)

### 한 번에 설치: 묶음 고르기 (추천)

스킬을 하나씩 받을 필요가 없습니다. 분야 묶음 하나를 받아 한 번만 올리면 됩니다.
가장 쉬운 방법은 [송프로 스킬 홈페이지](https://skill.songpro.app/#install)의 설치 버튼입니다.

| 묶음 | 담긴 스킬 | Claude 웹·앱 (zip) | ChatGPT·Gemini (파일 1개) | Claude Code |
|---|---|---|---|---|
| 교사 업무 | 학생부·상담·자리배치·체험학습·학교예산·평가·공문 21개 | [받기](https://skill.songpro.app/dl/songpro-school.zip) | [받기](https://skill.songpro.app/dl/songpro-school.md) | `songpro-school` |
| 문서·발표 | 보고서·슬라이드·문체·전문가 분석·비판 11개 | [받기](https://skill.songpro.app/dl/songpro-docs.zip) | [받기](https://skill.songpro.app/dl/songpro-docs.md) | `songpro-docs` |
| 생활 | 여행·보험·장보기·가계부·일정 13개 | [받기](https://skill.songpro.app/dl/songpro-life.zip) | [받기](https://skill.songpro.app/dl/songpro-life.md) | `songpro-life` |
| 투자·재무 | 포트폴리오·세금·연말정산 7개 | [받기](https://skill.songpro.app/dl/songpro-invest.zip) | [받기](https://skill.songpro.app/dl/songpro-invest.md) | `songpro-invest` |
| 개발 | 기획 검토·설계·UX/UI 디자인·TDD·디버깅 13개 | [받기](https://skill.songpro.app/dl/songpro-dev.zip) | [받기](https://skill.songpro.app/dl/songpro-dev.md) | `songpro-dev` |
| 전체 | 위 묶음 모두 65개 | [받기](https://skill.songpro.app/dl/songpro-all.zip) | [받기](https://skill.songpro.app/dl/songpro-all.md) | `songpro-all` |

- **Claude 웹·앱:** 설정 → 기능에서 **코드 실행 및 파일 생성**을 켜고, 스킬 → 스킬 업로드로 zip 하나를 올립니다. 묶음은 스킬 하나로 올라가고, 안의 스킬을 알아서 골라 씁니다.
- **ChatGPT·Gemini:** 홈페이지에서 짧은 링크 목록을 내려받아 GPT 지식·프로젝트 파일·Gem 지식에 올립니다. 지침에 `스킬 이름 없이도 요청에 맞는 스킬과 필요한 단계를 골라 적용한다`를 적습니다. 외부 링크를 열 수 없는 환경에서는 표의 전체 Markdown 묶음을 사용합니다.
- **Claude Code:** 대화창에 두 줄을 입력합니다. 업데이트는 `/plugin marketplace update songpro`.

```text
/plugin marketplace add codersongpro/skill
/plugin install songpro-school@songpro
```

`songpro-school` 자리에 위 표의 묶음 이름을 넣습니다. 여러 묶음을 같이 설치해도 됩니다.
GitHub에서 받으려면 [dist/packs](dist/packs)(zip)와 [bundles/packs](bundles/packs)(파일)에 있습니다.

### 하나씩 설치

| 서비스 | 방법 | 넣을 파일 |
|---|---|---|
| **Claude (claude.ai / 앱)** | 설정 → 기능(Capabilities) → 스킬 → 스킬 업로드 | `dist/<스킬>.zip` |
| **Claude Code (PC)** | 아래 명령으로 `~/.claude/skills` 에 복사 | `skills/<스킬>/` 폴더 |
| **ChatGPT** | 맞춤형 GPT 만들기 → 지식(Knowledge)에 업로드, 또는 프로젝트 파일에 추가 | `bundles/<스킬>.md` |
| **Gemini** | Gem 만들기 → 지식에 업로드, 또는 대화에 파일 첨부 | `bundles/<스킬>.md` |
| **Codex 등 에이전트 도구** | 저장소를 클론하면 `AGENTS.md` 를 자동으로 읽음 | 저장소 전체 |

Claude Code에 폴더째 전부 복사 (macOS·Linux):

```bash
git clone https://github.com/codersongpro/skill.git ~/songpro-skill && mkdir -p ~/.claude/skills && cp -r ~/songpro-skill/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/codersongpro/skill.git $HOME\songpro-skill; New-Item -ItemType Directory -Force $HOME\.claude\skills | Out-Null; Copy-Item -Recurse -Force $HOME\songpro-skill\skills\* $HOME\.claude\skills\
```

업데이트는 `git -C ~/songpro-skill pull` 후 같은 복사 명령을 다시 실행합니다.

### 설치 단계별 안내

**Claude (claude.ai 웹·데스크톱·모바일 앱)**

1. [dist](dist) 폴더에서 쓰고 싶은 스킬의 `.zip`을 내려받습니다. 압축은 풀지 않습니다.
2. claude.ai → **설정 → 기능(Capabilities)** 에서 **코드 실행 및 파일 생성**을 켭니다. 스킬을 쓰려면 이 기능이 켜져 있어야 합니다.
3. 같은 화면의 **스킬 → 스킬 업로드**로 zip을 올리고, 목록에서 스킬이 켜져 있는지 확인합니다.
4. 새 대화에서 부르는 말(예: `학생부`, `학부모`, `대출계산`)로 요청합니다.
5. 스킬을 고치거나 새 버전이 나오면 같은 이름의 zip을 다시 올립니다.

**Claude Code (PC 터미널)**

- 전체 설치: 위 명령. 모든 프로젝트에서 쓰려면 `~/.claude/skills/`, 한 프로젝트에서만 쓰려면 그 프로젝트의 `.claude/skills/`에 넣습니다.
- 하나만 설치 (예: 성적 처리):

```bash
mkdir -p ~/.claude/skills && cp -r ~/songpro-skill/skills/songpro-seongjeok ~/.claude/skills/
```

- 설치 확인: Claude Code에서 `/skills`를 입력하거나 "어떤 스킬이 있어?"라고 묻습니다.

**ChatGPT·Gemini**

1. [bundles](bundles) 폴더에서 `<스킬>.md`를 내려받습니다.
2. ChatGPT는 **GPT 만들기 → 지식** 또는 **프로젝트 → 파일**에, Gemini는 **Gem 만들기 → 지식**에 올립니다.
3. 지침 칸에 `올린 스킬 파일의 절차와 형식을 그대로 따른다`를 적습니다.

### 코드가 들어 있는 스킬 준비물

`scripts/` 폴더가 있는 스킬(성적처리, 문항분석, 학생부 점검, 시간표 점검, 가계부, 대출·적금 계산, 파일 정리, 정산, 캘린더, 자리배치, 체험학습, 학교예산, 보험정리, 여행 일정 점검, 포트폴리오, 재무제표, 적립식 백테스트, 배당 달력, HWPX 등)은 파이썬 코드를 실행합니다.

| 환경 | 준비 |
|---|---|
| Claude (claude.ai·앱) | **코드 실행 및 파일 생성** 켜기. 나머지는 Claude가 알아서 설치 |
| Claude Code | Python 3.9 이상, `pip install openpyxl pillow lxml` |
| ChatGPT | 파일을 올리면 데이터 분석 기능이 코드를 실행. 안 되면 계산 절차만 따라 함 |
| Gemini | 코드 실행이 제한적이라 표·서식 위주로 쓰고, 숫자 계산은 Claude를 권장 |

- 재무제표 스킬의 자동 수집은 OpenDART API 키가 필요합니다. 키는 채팅에 붙여넣지 말고 `DART_API_KEY` 환경 변수로 넣습니다.
- 파일 정리 스킬은 기본이 미리보기이고 파일을 지우지 않습니다. `--apply`를 붙여야 실제로 옮깁니다.

---

## 3. 파일로 넣기 (링크를 못 읽을 때)

1. [bundles](bundles) 폴더에서 원하는 스킬의 `.md` 파일을 엽니다.
2. **Raw** 버튼 → 전체 복사 → 채팅창에 붙여넣고 "이 스킬대로 해줘"라고 요청합니다.
   (또는 파일을 내려받아 첨부)

`bundles/*.md` 는 스킬 본문과 참고 파일이 **한 파일에** 합쳐져 있어 이것 하나만 넣으면 됩니다. 계산 코드와 예시 데이터는 번들을 가볍게 하려고 본문 대신 원본 링크로 들어 있습니다. 코드를 실행할 수 있는 AI는 그 링크에서 내려받아 실행합니다.

---

## 4. 스마트폰에서 쓰기

스마트폰의 Claude·ChatGPT·Gemini 앱에서도 쓸 수 있습니다. 스킬 설치와 파일 관리는 PC에서 하는 편이 쉽습니다.

| 앱 | 방법 | 주의 |
|---|---|---|
| **Claude 앱** | PC 웹(claude.ai)에서 `dist/<스킬>.zip`을 업로드해 두면 같은 계정의 앱에서도 부르는 말만으로 사용 | 앱에서 스킬이 잡히지 않으면 아래 링크 문장 방식으로 사용 |
| **ChatGPT 앱** | 1번의 링크 문장을 그대로 붙여넣기 | 웹 검색이 켜져 있어야 링크를 읽음 |
| **Gemini 앱** | 1번의 링크 문장을 붙여넣기 | 링크를 못 읽으면 아래 복사 방식으로 |

**링크를 못 읽을 때 (복사해서 붙여넣기)**

1. 휴대폰 브라우저에서 `https://raw.githubusercontent.com/codersongpro/skill/main/bundles/<스킬이름>.md` 를 엽니다.
2. 화면을 길게 눌러 **전체 선택 → 복사**합니다.
3. AI 앱에 붙여넣고 "이 스킬대로 ○○ 해줘"라고 씁니다.

**긴 문장을 짧게 입력하기 (키보드 단축 문구)**

자주 쓰는 링크 문장을 키보드에 등록해 두면 `;스킬`만 쳐도 전체 문장이 나옵니다.

- 아이폰: 설정 → 일반 → 키보드 → 텍스트 대치 → `+`
- 갤럭시: 삼성 키보드 설정 → 스마트 입력 → 텍스트 바로가기 (메뉴 이름은 기종마다 조금 다를 수 있음)

등록할 문장 (단축어 예: `;스킬`):

```text
https://raw.githubusercontent.com/codersongpro/skill/main/AGENTS.md 규칙대로 SKILLS.md에서 알맞은 스킬을 골라 bundle 링크를 읽고 적용해서 
```

**A4 안내문 (`docs/guide-a4.html`)**: 휴대폰에서도 열어서 고치고 Word로 내려받을 수 있습니다. 인쇄·PDF 저장은 PC를 권장합니다.

---

## 5. 폴더 구조

```text
skills/<이름>/SKILL.md   원본 스킬 (Claude 스킬 표준 형식)
skills/<이름>/references/ 템플릿·점검표·예시 (모든 스킬)
skills/<이름>/scripts/    실행 도구 (성적·문항 분석, 학생부 점검, HWPX 채우기, 가계부, 대출 계산 등)
bundles/<이름>.md        단일 파일 번들 – ChatGPT·Gemini용 (코드는 링크로)
dist/<이름>.zip          Claude.ai 업로드용 zip
dist/packs/<묶음>.zip     Claude.ai 묶음 설치용 zip (분야별·전체)
bundles/packs/<묶음>.md   ChatGPT·Gemini 묶음 파일 (분야별·전체)
.claude-plugin/          Claude Code 플러그인 마켓플레이스 (묶음 설치)
site/                    홈페이지 (site/dl 에 묶음 파일 사본)
SKILLS.md / skills.json  자동 생성 목록
AGENTS.md                AI용 사용 규칙
GUIDE.md                 상황별 스킬 안내문
docs/guide-a4.html       배포용 A4 안내문 (편집·Word 저장)
scripts/build.py         목록·번들·zip·묶음·홈페이지 재생성 스크립트
```

스킬을 고치거나 추가하면 `skills/` 만 수정하고 아래를 실행한 뒤 커밋합니다.

```bash
python3 -m pip install -r scripts/requirements.txt
python3 scripts/build.py
python3 -m unittest discover -s tests
```

---

## 6. 참고 사항

- Claude 전용 기능(파일 생성 도구, 하위 에이전트, 커넥터 등)을 가정한 단계는 ChatGPT·Gemini에서 **가능한 범위로 대체**해 실행됩니다. 결과 형식(표·문서 초안 등)은 동일하게 받을 수 있습니다.
- 이 저장소는 **공개(public)** 입니다. 스킬에 학생·학부모 개인정보나 API 키를 넣지 마세요.
- Anthropic 기본 제공 스킬(docx, pdf, pptx, xlsx 등)은 Claude에 이미 내장되어 있고 라이선스가 별도라 포함하지 않았습니다.

## 7. 제작자 · 저작권 · 이용 약관

```text
송동석 (Songpro / Dustin)
AI Product Builder · Educator · Data Analyst
즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro). CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요
```

제작자 스킬은 **CC BY-NC 4.0**(저작자표시-비영리)으로 공개합니다. 전문과 표준 제작자 표기: [LICENSE.md](LICENSE.md)

| 구분 | 내용 |
|---|---|
| ✅ 자유롭게 | 개인 업무·수업·학교 업무·교사 연수에서 사용, 수정·번역, 비영리 공유 |
| ✍️ 원제작자 표기 필수 | 다른 곳에 공유하거나 변형해서 쓰거나 변형본을 공유할 때는 **원제작자 `송동석 (Songpro)`** 이름을 반드시 넣고, 고쳤다면 고친 사람과 내용을 함께 적기 |
| ⚠️ 사전 동의 | 스킬(또는 수정본)의 판매·유료 상품 포함, 영리 서비스 탑재, 제작자 표시 삭제 |
| 📎 외부 저작물 | `sp-*`, `dev-*`, `humanize-korean`, `karpathy-guidelines` 등은 원 저작물의 MIT License 적용 → [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) |
| ⚖️ 면책 | 결과물은 AI 초안입니다. 공문·평가·생활기록부 등 공식 문서는 사용자가 최종 검토하고 책임집니다. 결과물의 권리는 사용자에게 있습니다. |

표기 예시 (자세한 방법: [LICENSE.md 5항](LICENSE.md#5-원제작자-표기-필수)):

```text
원제작자: 송동석 (Songpro) · 출처: 송프로 스킬 모음 https://github.com/codersongpro/skill (CC BY-NC 4.0)
수정: ○○○ · 수정 내용: ○○○   ← 변형했을 때만
```
