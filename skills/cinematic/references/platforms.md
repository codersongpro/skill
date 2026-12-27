# ChatGPT · Claude · Gemini 단일 플랫폼 설치 및 실행

동일한 `cinematic/SKILL.md`, `references/`, `assets/`, `scripts/`가 원본이다. [공식 스킬 페이지](https://skill.songpro.app/?skill=cinematic#skills)에서 ZIP과 Markdown 번들을 선택한다. 다른 플랫폼에 작업을 전달해야 하는 스킬이 아니다. 현재 실행 환경에서 허용된 도구를 사용한다.

## Claude

- Claude 웹/데스크톱: 기능이 활성화된 계정에서 Customize → Skills → Create → Upload a skill로 `cinematic.zip` 설치, 활성화. 채팅에서 “시네마틱 모드로 …” 요청.
- Claude Code: 프로젝트의 `.claude/skills/cinematic/` 또는 사용자 `~/.claude/skills/cinematic/`에 스킬 폴더 전체를 배치한다. `/cinematic`으로 호출할 수 있다.
- [Claude 스킬 사용 안내](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Claude Code 스킬](https://code.claude.com/docs/en/skills)

## Gemini

- Gemini CLI: `gemini skills install https://github.com/codersongpro/skill.git --path skills/cinematic` 을 실행한다. 또는 프로젝트의 `.gemini/skills/cinematic/`, 사용자 `~/.gemini/skills/cinematic/`에 폴더 전체를 배치한다. `gemini skills list` / 대화 내 `/skills reload`로 확인. “시네마틱 모드로 …”라고 요청한다. 실제 Blender CLI·FFmpeg가 설치된 시스템이라면 같은 에이전트가 단계별 실행 가능하다.
- Gemini 웹: Customize → Skills → Create → Upload에서 Claude와 동일한 `cinematic.zip` 또는 압축을 푼 `cinematic/` 폴더를 선택하고 검토 후 생성한다. 지원 파일은 Markdown, Python, JS, HTML 등이며 인터넷 요청 스크립트는 지원하지 않는다. 활성화한 뒤 대화에서 / 또는 @로 스킬을 선택하거나 자연어로 요청한다. 해당 UI가 없거나 첨부 형식에 제약이 있으면 공식 사이트의 단일 Markdown 번들을 Gemini 대화/Canvas/Gem 지침에 첨부하고 내용을 따르도록 요청한다. 웹 스킬 파일 설치와 로컬 Blender 실행은 별개이며, 모든 Gemini 웹 계정이 로컬 Blender/FFmpeg 실행을 지원한다고 가정하지 않는다.
- [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/) · [Gemini 앱 스킬 공식 도움말](https://support.google.com/gemini/answer/17094296)

## ChatGPT

- Codex/Agent Skills를 지원하는 환경은 스킬 폴더 전체를 사용 가능한 skills 디렉터리에 설치한다. ChatGPT 대화에서 사용하는 경우 단일 Markdown 파일을 첨부하고 “시네마틱 스킬 지침에 따라 …”라고 요청한다. 실행 도구가 실제 Blender를 사용할 수 있으면 렌더를 진행한다.
- [Agent Skills 명세](https://agentskills.io/specification)

## 실행 능력 확인 (세 플랫폼 공통)

1. 원고와 시안 승인은 웹 채팅만으로도 가능하다.
2. 3D 고품질 원본·실제 FHD MP4·프레젠터를 만들려면 Blender CLI, FFmpeg, 접근 가능한 폰트/에셋 저장소 및 영상 파일 작성 권한이 필요하다. 사전 테스트(버전 확인, 짧은 렌더, 디코딩)를 통과한 환경을 사용한다.
3. 웹 채팅에 해당 실행 권한이 없다면 같은 플랫폼 안에서 Canvas/아티팩트/HTML 미리보기, 소스와 실행 스크립트를 제공한다. 실제 3D 렌더·MP4·배포와는 구별한다. 다른 챗봇을 강제로 열거나 별도 모델로 보내지 않는다.
4. 영상/폰트/음원/서비스 화면 이용 권한을 확인한다. 요청에 없는 인물, 음원, 사적 정보는 포함하지 않는다. 사용자 승인 없는 공개 배포는 금지한다.

예: “시네마틱 모드로 10장. 모든 화면 문구를 먼저 보여 주고 승인받아. Blender가 실행 가능한지 검사한 뒤 장면별 FHD 30fps, 실제 움직이는 3D 배경·데이터·프레젠터로 제작해.”
