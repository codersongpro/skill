# 설치 및 스마트폰 사용

## 프로젝트마다 한 번 설정

스킬 관리 저장소의 `skills/dev-relay/` 전체를 현재 개발 프로젝트의 `.agents/skills/dev-relay/`에 복사한다. Claude Code에서 이 경로를 발견하지 못하면 `.claude/skills/dev-relay/`에도 같은 버전을 복사한다. Codex·Antigravity는 해당 프로젝트의 `.agents/skills/`를 사용한다. 환경에 따라 스킬 자동 탐지가 다르면 SKILL.md와 references 파일을 직접 읽게 한다. 새 대화가 필요할 수 있다.

기존 AGENTS.md/CLAUDE.md/GEMINI.md가 있으면 덮어쓰지 않고 다음 규칙을 적절한 기존 지침에 추가한다. 없으면 사용하는 환경에 맞춰 생성한다. Antigravity의 저장소 규칙은 환경별 지원을 확인한다.

> 개발 세션 시작 시 .ai-relay/HANDOFF.md가 있으면 읽고 실제 Git 상태를 대조한다. 의미 있는 작업 단위마다 dev-relay 스킬의 체크포인트를 갱신한다. 사용자 요청으로 도구를 전환할 때 코드와 기록을 함께 전달한다. 명시적 승인 없이 원격 쓰기나 병합을 하지 않는다.

프로젝트의 민감 정보가 기록에 포함되지 않도록 검토한 뒤, 모바일·클라우드에서도 사용할 스킬과 시작 규칙을 프로젝트 Git에 포함한다. 스킬 관리 저장소는 원본 배포 장소이며, 프로젝트별 작업 기록은 해당 프로젝트 저장소에만 둔다.

## PC → 스마트폰 → PC

1. PC에서 `이어달리기 넘겨 모바일`을 호출하고 원격 전송을 승인한다. 해당 프로젝트의 작업 브랜치에 코드와 기록을 함께 저장하고 GitHub에서 커밋이 보이는지 확인한다.
2. 스마트폰에서 GitHub 앱/웹으로 프로젝트 브랜치의 `.ai-relay/HANDOFF.md`를 조회한다. 실제 개발을 하려면 저장소에 접근 가능한 Codex 클라우드 작업 또는 모바일 ChatGPT Remote(연결된 컴퓨터 필요), 지원되는 Claude Code 웹 환경, Antigravity 원격 작업 환경 중 사용 가능한 것을 연다.
3. 프로젝트와 브랜치를 선택하고 아래 프롬프트를 입력한다. 원격 작업이 별도 브랜치나 PR을 만들면 그 브랜치/PR을 후속 작업의 기준으로 기록한다. 원래 브랜치로 자동 병합하지 않는다.
4. 스마트폰에서 변경·테스트 결과를 검토하고 사용자 승인에 따라 작업 브랜치 또는 PR에 반영한다. PC로 돌아와 실제 변경이 포함된 최신 브랜치를 확인한 후 이어서 실행한다.

```text
이어달리기 계속.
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
