# 송프로 스킬 모음 (Songpro Skills)

Claude·ChatGPT·Gemini 어디서든 **이 저장소 링크만 주면** 바로 쓸 수 있는 개인 스킬 83개입니다.

- 📋 전체 목록: [SKILLS.md](SKILLS.md)
- 🤖 AI가 읽는 사용 규칙: [AGENTS.md](AGENTS.md)
- 🗂 프로그램용 인덱스: [skills.json](skills.json)

---

## 1. 가장 빠른 사용법 (모든 AI 공통)

아래 문장을 채팅창에 그대로 붙여넣고, `○○○` 자리에 하고 싶은 일을 적습니다.

```text
https://raw.githubusercontent.com/codersongpro/skill/main/AGENTS.md 를 읽고 그 규칙대로 해줘.
그다음 https://raw.githubusercontent.com/codersongpro/skill/main/SKILLS.md 에서 알맞은 스킬을 골라
그 스킬의 bundle 링크를 읽고 적용해서 ○○○ 해줘.
```

특정 스킬을 바로 지정할 때:

```text
https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-munche.md 를 읽고 이 스킬대로 아래 글을 공문체로 바꿔줘.
```

> 링크를 못 읽는 환경(웹 검색 꺼짐, 일부 모바일 앱)이면 → 아래 **3. 파일로 넣기**를 쓰세요.

---

## 2. 서비스별 설치 (한 번 해두면 계속 사용)

| 서비스 | 방법 | 넣을 파일 |
|---|---|---|
| **Claude (claude.ai / 앱)** | 설정 → 기능(Capabilities) → 스킬 → 스킬 업로드 | `dist/<스킬>.zip` |
| **Claude Code (PC)** | 아래 명령으로 `~/.claude/skills` 에 복사 | `skills/<스킬>/` 폴더 |
| **ChatGPT** | 맞춤형 GPT 만들기 → 지식(Knowledge)에 업로드, 또는 프로젝트 파일에 추가 | `bundles/<스킬>.md` |
| **Gemini** | Gem 만들기 → 지식에 업로드, 또는 대화에 파일 첨부 | `bundles/<스킬>.md` |
| **Codex 등 에이전트 도구** | 저장소를 클론하면 `AGENTS.md` 를 자동으로 읽음 | 저장소 전체 |

Claude Code에 전부 설치 (macOS·Linux):

```bash
git clone https://github.com/codersongpro/skill.git ~/songpro-skill && mkdir -p ~/.claude/skills && cp -r ~/songpro-skill/skills/* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/codersongpro/skill.git $HOME\songpro-skill; New-Item -ItemType Directory -Force $HOME\.claude\skills | Out-Null; Copy-Item -Recurse -Force $HOME\songpro-skill\skills\* $HOME\.claude\skills\
```

업데이트는 `git -C ~/songpro-skill pull` 후 같은 복사 명령을 다시 실행합니다.

---

## 3. 파일로 넣기 (링크를 못 읽을 때)

1. [bundles](bundles) 폴더에서 원하는 스킬의 `.md` 파일을 엽니다.
2. **Raw** 버튼 → 전체 복사 → 채팅창에 붙여넣고 "이 스킬대로 해줘"라고 요청합니다.
   (또는 파일을 내려받아 첨부)

`bundles/*.md` 는 스킬 본문과 참고 파일이 **한 파일에** 합쳐져 있어 이것 하나만 넣으면 됩니다.

---

## 4. 폴더 구조

```text
skills/<이름>/SKILL.md   원본 스킬 (Claude 스킬 표준 형식, 참고 파일 포함)
bundles/<이름>.md        단일 파일 번들 – ChatGPT·Gemini용
dist/<이름>.zip          Claude.ai 업로드용 zip
SKILLS.md / skills.json  자동 생성 목록
AGENTS.md                AI용 사용 규칙
scripts/build.py         목록·번들·zip 재생성 스크립트
```

스킬을 고치거나 추가하면 `skills/` 만 수정하고 아래를 실행한 뒤 커밋합니다.

```bash
python3 scripts/build.py
```

---

## 5. 참고 사항

- Claude 전용 기능(파일 생성 도구, 하위 에이전트, 커넥터 등)을 가정한 단계는 ChatGPT·Gemini에서 **가능한 범위로 대체**해 실행됩니다. 결과 형식(표·문서 초안 등)은 동일하게 받을 수 있습니다.
- 이 저장소는 **공개(public)** 입니다. 스킬에 학생·학부모 개인정보나 API 키를 넣지 마세요.
- Anthropic 기본 제공 스킬(docx, pdf, pptx, xlsx 등)은 Claude에 이미 내장되어 있고 라이선스가 별도라 포함하지 않았습니다.

## 6. 제작자 · 저작권 · 이용 약관

**송동석 (Songpro / Dustin)**
AI Product Builder · Educator · Data Analyst
즐거움은 더하고, 불편함은 덜고.

- © 2026 송동석. 이 저장소의 자체 제작 스킬 저작권은 제작자에게 있습니다.
- 개인·교육 목적(수업, 교사 연수, 개인 업무)의 사용·수정은 자유롭게 허용합니다. 출처(제작자명과 저장소 링크)를 밝혀 주세요.
- 상업적 재배포·판매, 제작자 표기 삭제 후 재게시는 사전 동의가 필요합니다.
- 일부 스킬은 외부 오픈소스를 한국어로 옮기거나 변형했으며, 해당 부분은 원 라이선스를 따릅니다.
  - `sp-*` : [obra/superpowers](https://github.com/obra/superpowers) (MIT)
  - `dev-*` : [mattpocock/skills](https://github.com/mattpocock/skills) 기반 (MIT)
  - `humanize-korean`, `songpro-munche` 일부 : epoko77-ai/im-not-ai (MIT, `skills/songpro-munche/references/LICENSE-humanize-korean`)
  - `karpathy-guidelines` : MIT
- 스킬 결과물은 AI가 생성한 초안입니다. 공문·평가·생활기록부 등 공식 문서는 반드시 사람이 최종 검토하세요.
