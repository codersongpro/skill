<!-- 스킬 번들: dev-relay | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-relay/SKILL.md -->
---
name: "dev-relay"
description: "릴레이: Claude Code, Codex, Antigravity 등 코딩 에이전트의 토큰·사용량 한도, 세션 종료, 스마트폰·PC 전환에도 같은 개발 작업을 이어갈 때 사용한다. '토큰 다 썼어', '코덱스로 넘겨', '안티그래비티에서 하던 작업 이어서', '체크포인트 저장', '폰에서 이어서 개발'처럼 요청하면 호출어가 없어도 사용한다. 호출어: 릴레이."
metadata:
  added: "2026-12-11"
  display-name: "릴레이"
  category: "development"
  language: "ko"
  aliases: "릴레이"
---
# AI 릴레이 — 릴레이

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-relay#skills)

## 핵심 계약

대화가 아니라 프로젝트의 Git 상태와 `.ai-relay/HANDOFF.md`를 공유한다. 최신 사용자 지시와 저장소 규칙을 우선하고, 기록과 실제 코드가 다르면 검증한다. 구현·디버깅·검토는 해당 개발 스킬로 수행한다. 개발 도중의 전환은 이 스킬, 최종 병합은 dev-ship의 역할이다.

| 호출 | 동작 |
|---|---|
| 릴레이 설정 | 프로젝트에 기록과 시작 규칙 설정 |
| 릴레이 / 릴레이 계속 | 상태 대조 후 다음 행동 실행 |
| 릴레이 저장 | 현재 체크포인트 기록 |
| 릴레이 넘겨 [도구명] | 저장하고 다음 도구용 지시 제공 |
| 릴레이 복구 | 기록 없이 끊겼거나 상태 불일치 시 복원 |
| 릴레이 모바일 | GitHub 기반 원격 전환·재개 |

## 시작과 복구

1. 프로젝트 루트, 현재 브랜치, HEAD, 변경 상태를 실제 확인한다: `git rev-parse --show-toplevel`, `git branch --show-current`, `git rev-parse HEAD`, `git status --short --branch`, `git log -5 --oneline`, `git diff --stat`, `git diff --cached --stat`. 첫 커밋 전 또는 Git 미사용이면 명시한다.
2. 저장소 규칙과 `.ai-relay/HANDOFF.md`를 읽고 연결된 명세·관련 코드만 조사한다. 기록의 기준 SHA와 실제 HEAD, 브랜치, diff를 대조한다. 다른 환경이면 필요한 커밋과 파일이 실제 도착했는지 확인한다.
3. 기록이 없거나 오래되면 커밋·현재 diff·테스트에서 상태를 복원한다. 미확인 결정과 테스트는 미확인으로 기록한다. 기존 사용자 변경을 폐기하지 않는다. 원격이 앞서거나 분기했으면 차이를 확인하고, 같은 파일을 수정하는 다른 에이전트가 있으면 조정 전까지 멈춘다.
4. 목표·완료 기준·다음 행동을 짧게 밝히고 승인된 범위에서 바로 진행한다. 상태 조회만 요청했다면 수정하지 않는다.

## 체크포인트

초기 설정 직후, 의미 있는 작업 단위·중요 결정·오류 발생·검증 직후, 전환 전에 저장한다. 사용량 경고가 보이면 새 작업보다 저장을 먼저 한다. 경고가 없어도 작은 단위로 저장한다. 모든 도구에서 잔여 토큰 조회나 종료 훅을 쓸 수 있다고 가정하지 않는다.

[기록 양식](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-relay/references/handoff-template.md)을 채운다. 기존 결정과 미해결 항목을 유지하고, 실제 명령과 결과만 기록한다. 가능하면 같은 디렉터리의 임시 파일에 쓴 뒤 교체하고 다른 에이전트의 갱신을 덮어쓰지 않는다. 100줄 이내를 권장한다. 전체 대화·로그 대신 경로와 다음 행동을 남긴다. API 키, 토큰, .env 값, 개인정보는 기록·커밋하지 않는다.

## 도구 전환

- 같은 로컬 작업 트리: 이전 에이전트를 멈춘 뒤 다음 도구에서 동일 폴더를 연다. 미커밋 변경도 그대로 보인다. 불필요한 커밋·푸시는 하지 않는다.
- 다른 기기·클라우드: 사용자 승인 범위에서 전송할 파일만 검토·스테이징하고 코드와 기록을 함께 작업 브랜치에 WIP 커밋·푸시한다. 미완성·실패 테스트를 명시하고 원격 브랜치와 실제 SHA를 확인한다. 미커밋 파일은 GitHub로 전달되지 않는다. 자동 stash, 강제 푸시, reset --hard, clean, main 병합은 하지 않는다.
- 모바일: [설치·스마트폰 안내](https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-relay/references/setup-and-mobile.md)를 따른다. GitHub의 프로젝트 저장소, 브랜치, 최신 체크포인트 SHA를 전달한다. 실행 권한이 없는 모바일 채팅은 상태 요약과 다음 지시만 제공하고 개발·테스트 완료를 주장하지 않는다.

## 완료 보고

저장 경로, 브랜치, 현재 HEAD, 미커밋 변경 여부, 검증 결과, 다음 행동, 원격 전송 여부를 간단히 보고한다. 전환 요청이면 아래 문장을 실제 값으로 채워 제공한다.

> 릴레이 계속. 저장소: owner/repo, 브랜치: 작업 브랜치, 체크포인트: 실제 SHA. .ai-relay/HANDOFF.md와 Git 상태를 대조한 뒤 다음 행동부터 실행하고, 작업 단위마다 체크포인트를 갱신해줘.

## 사용 예시와 연결 스킬

> 클로드코드 사용량이 거의 끝났어. 릴레이 넘겨 Codex. 나중에 스마트폰에서도 같은 브랜치로 계속할 수 있게 저장해줘.

> 출근길 지하철이야. 집에서 하던 작업을 폰으로 이어 갈 수 있게 지금 상태를 저장해줘. 릴레이.

- `dev-build` — 인수인계 후 구현할 때
- `dev-debug` — 미해결 오류를 이어서 고칠 때
- `dev-ship` — 최종 검증·PR·병합을 결정할 때


---

<!-- 참고 파일: references/handoff-template.md -->
## 📎 참고 파일: `references/handoff-template.md`

# 공유 작업 기록 양식

프로젝트 루트의 `.ai-relay/HANDOFF.md`에 저장한다. 아래 빈칸은 확인한 값으로 채우고, 모르는 값은 미확인이라고 쓴다.

```markdown
# AI Relay checkpoint
- 갱신 시각(시간대 포함):
- 작성 에이전트 / 상태: active | paused | blocked | done
- 프로젝트 / 원격 저장소:
- 브랜치 / 기록 작성 시점 기준 HEAD:
- 미커밋·미추적 변경 여부 및 경로(기록 파일 자체 제외):
- 목표 / 현재 단계:
- 완료 기준:
- 완료된 작업(근거 경로 또는 커밋):
- 진행 중인 작업 / 변경한 파일·심볼:
- 남은 작업(우선순위):
- 확정 결정과 이유 / 변경 금지 범위:
- 검증: 명령, 결과(pass/fail/not-run), 오류 요약:
- 차단 요소 / 미확인 사항:
- 다음 행동(한 가지, 파일·명령·완료 조건):
- 관련 명세·계획·테스트 경로:
- 원격 전송 상태: local-only | pending | pushed(확인된 사실만)
```

기록을 포함하는 커밋의 SHA는 자기참조 때문에 파일 안에서 미리 확정할 수 없다. 파일에는 작성 직전 HEAD를 기준으로 쓰고, 최종 체크포인트 SHA는 커밋 후 전환 메시지에서 확인한다. 기록이 이전 HEAD를 가리켜도 최신 커밋이 그 기록과 변경을 함께 포함한다면 정상이다. 원격 전송 여부도 최종 보고에서 재확인한다.

## 검증 시나리오 (실행 평가용)

| 상황 | 합격 조건 |
|---|---|
| 토큰 경고 없이 종료, 미커밋 코드 있음 | diff를 보존하고 복구; 임의 reset 없음 |
| 테스트 실패 상태에서 전환 | 실패 명령과 오류를 남기며 완료 주장 없음 |
| 새 기기에서 기록만 있고 코드 없음 | 실제 브랜치와 커밋을 대조하고 누락을 밝힘 |
| 두 에이전트가 같은 파일 수정 | 충돌을 피하도록 한쪽 중지·조정 |
| 로컬에 .env와 사용자 변경 존재 | 비밀값 제외, 스테이징 범위 확인 |
| 스마트폰 채팅에 실행 권한 없음 | 상태 조회·지시 작성만 수행 |
| 원격 브랜치가 분기함 | 강제 푸시 금지, 사용자 작업 보존 |
| 기록의 기준 SHA와 최신 HEAD 불일치 | 커밋과 변경을 대조하고 현재 상태로 수정 |

위 표는 검증 계획이며 실제 에이전트 실행 평가가 끝났다는 의미가 아니다.


---

<!-- 참고 파일: references/setup-and-mobile.md -->
## 📎 참고 파일: `references/setup-and-mobile.md`

# 설치 및 스마트폰 사용

## 프로젝트마다 한 번 설정

스킬 관리 저장소의 `skills/dev-relay/` 전체를 현재 개발 프로젝트의 `.agents/skills/dev-relay/`에 복사한다. Claude Code에서 이 경로를 발견하지 못하면 `.claude/skills/dev-relay/`에도 같은 버전을 복사한다. Codex·Antigravity는 해당 프로젝트의 `.agents/skills/`를 사용한다. 환경에 따라 스킬 자동 탐지가 다르면 SKILL.md와 references 파일을 직접 읽게 한다. 새 대화가 필요할 수 있다.

기존 AGENTS.md/CLAUDE.md/GEMINI.md가 있으면 덮어쓰지 않고 다음 규칙을 적절한 기존 지침에 추가한다. 없으면 사용하는 환경에 맞춰 생성한다. Antigravity의 저장소 규칙은 환경별 지원을 확인한다.

> 개발 세션 시작 시 .ai-relay/HANDOFF.md가 있으면 읽고 실제 Git 상태를 대조한다. 의미 있는 작업 단위마다 dev-relay 스킬의 체크포인트를 갱신한다. 사용자 요청으로 도구를 전환할 때 코드와 기록을 함께 전달한다. 명시적 승인 없이 원격 쓰기나 병합을 하지 않는다.

프로젝트의 민감 정보가 기록에 포함되지 않도록 검토한 뒤, 모바일·클라우드에서도 사용할 스킬과 시작 규칙을 프로젝트 Git에 포함한다. 스킬 관리 저장소는 원본 배포 장소이며, 프로젝트별 작업 기록은 해당 프로젝트 저장소에만 둔다.

## PC → 스마트폰 → PC

1. PC에서 `릴레이 넘겨 모바일`을 호출하고 원격 전송을 승인한다. 해당 프로젝트의 작업 브랜치에 코드와 기록을 함께 저장하고 GitHub에서 커밋이 보이는지 확인한다.
2. 스마트폰에서 GitHub 앱/웹으로 프로젝트 브랜치의 `.ai-relay/HANDOFF.md`를 조회한다. 실제 개발을 하려면 저장소에 접근 가능한 Codex 클라우드 작업 또는 모바일 ChatGPT Remote(연결된 컴퓨터 필요), 지원되는 Claude Code 웹 환경, Antigravity 원격 작업 환경 중 사용 가능한 것을 연다.
3. 프로젝트와 브랜치를 선택하고 아래 프롬프트를 입력한다. 원격 작업이 별도 브랜치나 PR을 만들면 그 브랜치/PR을 후속 작업의 기준으로 기록한다. 원래 브랜치로 자동 병합하지 않는다.
4. 스마트폰에서 변경·테스트 결과를 검토하고 사용자 승인에 따라 작업 브랜치 또는 PR에 반영한다. PC로 돌아와 실제 변경이 포함된 최신 브랜치를 확인한 후 이어서 실행한다.

```text
릴레이 계속.
GitHub 저장소: owner/repo
브랜치: 작업 브랜치
체크포인트: 확인된 커밋 SHA
프로젝트의 dev-relay SKILL.md 및 .ai-relay/HANDOFF.md를 읽고
실제 Git 상태를 대조한 뒤 다음 행동부터 실행해줘.
작업 단위마다 기록을 갱신하고, 원격 전송·병합은 승인된 범위만 수행해줘.
```

스마트폰 채팅에서 GitHub 읽기만 가능하면 기록과 코드 조회 및 인수인계 지시 작성만 한다. GitHub 쓰기 권한이 있어도 코드 실행 환경이 없으면 테스트 성공을 주장하지 않는다. 각 서비스의 사용량 한도와 권한은 별도로 적용되며 스킬이 한도를 변경하거나 자동 전환하지는 않는다.

## 공식 참고

- Codex 모바일 원격 작업: https://developers.openai.com/blog/mastering-codex-remote-for-engineering
- Antigravity 스킬: https://antigravity.google/docs/skills/
- Antigravity 원격 에이전트: https://antigravity.google/docs/remote-agents/
- Claude Code 스킬: https://code.claude.com/docs/en/skills


---

# 저작권 및 이용 약관: dev-relay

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
