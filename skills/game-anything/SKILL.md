---
name: "game-anything"
description: "게임제작: 배우려는 지식이 실제 규칙으로 작동하는 오리지널 브라우저 학습 게임을 기획·제작·검증해 플레이 가능한 파일이나 링크로 넘긴다. HKUDS Game-Anything의 36개 하위 스킬(기획·도메인 근거·아트·애니메이션·사운드·레벨·밸런스·접근성·QA·릴리스)을 `ga` 도구 흐름대로 쓴다. '수업용 게임 만들어줘', '이 개념을 게임으로', '학습 게임 기획', '만든 게임 다듬어줘' 요청이면 호출어가 없어도 이 스킬을 쓴다. 퀴즈·활동지는 transform-learning-material, 기존 게임 복제는 하지 않는다. 호출어: 게임제작, 게임화, /게임제작, /게임화."
metadata:
  added: "2026-12-12"
  display-name: "게임제작"
  category: "school"
  language: "ko"
  source-repository: "HKUDS/Game-Anything"
  source-commit: "3113b38da01c259f2a541d277dbff3f97f07a36f"
  source-license: "MIT"
---

# 게임제작 (Game-Anything)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=game-anything#skills)

원 저작물: [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) (Copyright (c) 2026 Game-Anything contributors, MIT). 원본 하위 스킬 36개를 `references/upstream/`에 원래 폴더 구조대로 담았다. 복사본 밖을 가리키던 상대 링크만 고정 커밋 `3113b38`의 GitHub 주소로 바꿨다. 라이선스와 번들 자산 고지는 [LICENSE](references/upstream/LICENSE), [THIRD_PARTY_NOTICES.md](references/upstream/THIRD_PARTY_NOTICES.md)에 있다.

## 무엇을 하나

외워서 맞히는 퀴즈 대신, 학습 내용이 게임 규칙 자체가 되는 브라우저 게임을 만든다. 예: 기타 코드를 바꿔 잡을 때마다 실제 화음이 울리고, 박자를 놓치면 관객 열기가 식는 공연 게임. 제작 과정마다 요청자(교사·학습자)의 승인을 받고, 마지막에 자동 검증 결과와 **검증하지 못한 항목**을 함께 넘긴다.

하지 않는 일: 특정 기존 게임의 이름·캐릭터·그림·음악·레벨을 베끼는 것, 게임 결과물이 없는 일반 코딩.

## 준비물과 설치

원본 흐름은 `ga` 명령 도구가 있어야 돌아간다. 스킬 파일만으로는 제작·검증 명령을 실행할 수 없다.

1. 필요한 것: Node.js 20.10 이상, npm, git. `node --version`, `npm --version`, `git --version`으로 확인하고, 하나라도 없으면 무엇이 없는지 알리고 멈춘다.
2. 게임을 만들 작업 폴더에서 원본 설치 스크립트를 실행한다. 원본 저장소의 설치 스크립트(`install.sh`)를 받아 실행하는 방식이므로, 처음이면 사용자에게 무엇을 설치하는지(CLI, 호스트별 스킬 폴더, 스크린샷용 브라우저) 먼저 알린다.

   ```sh
   ga_source=$(mktemp -d) &&
     git clone --depth 1 https://github.com/HKUDS/Game-Anything.git "$ga_source" &&
     bash "$ga_source/scripts/install.sh" "$(pwd -P)"
   ```

3. 확인: `npx --no-install ga where`가 이 폴더의 `node_modules/game-anything`을 가리켜야 한다. 이후 `ga`는 모두 `npx --no-install ga`를 뜻한다.
4. 자세한 점검(`ga doctor`)과 실패 대처는 [첫 설치 안내](references/upstream/harness/skills/ga-start/references/first-local-install.md)를 따른다.

설치할 수 없는 환경(채팅 전용, 명령 실행 불가)에서는 아래 단계 표의 1~3단계(요구사항 인터뷰, 컨셉 카드, 승인)만 채팅으로 진행한다. 이때 "`ga` 검증은 실행하지 않음"이라고 결과에 밝힌다.

## 진행 순서

시작·재개는 [ga-start](references/upstream/harness/skills/ga-start/SKILL.md), 전체 단계 기준은 [game-anything 원본](references/upstream/harness/skills/game-anything/SKILL.md)이다. 매번 `ga next <폴더>`가 출력하는 **현재 단계**를 따르고, 그 단계에 필요한 문서만 연다.

```sh
npx --no-install ga start <폴더> "<사용자 요청 원문 그대로>"
npx --no-install ga next <폴더>
```

| 단계 | 할 일 | 원본 문서 |
|---|---|---|
| 1 요구사항 | 처음에 한 번에 묻는다: 다룰 지식, 게임 안의 판단, 학습 효과를 측정할지, 대상, 기기(혼자 플레이·오프라인 파일·학생 링크), 학교 네트워크·가장 낮은 브라우저, 플레이 시간, 분위기 | [인터뷰](references/upstream/harness/skills/game-anything/references/interview.md) |
| 2 경험 설계 | 근거 자료로 규칙을 확정하고, 보통 예·경계 예(또는 오개념)·눈에 보이는 결과를 컨셉 카드마다 붙인다 | [게임 기획](references/upstream/harness/skills/ga-game-design/SKILL.md) · [도메인 근거](references/upstream/harness/skills/ga-domain/SKILL.md) |
| 3 컨셉 선택 | 추천 하나를 표시한 카드를 보여주고 선택과 답변 원문을 기록한다 | 위와 같음 |
| 4 아트 방향 | 아트 바이블과 제작 경로를 정하고 피드백 연출을 계획한다 | [생성 아트](references/upstream/harness/skills/game-anything/references/generated-art.md) · [애니메이션 계획](references/upstream/harness/skills/ga-animation/references/planning.md) |
| 5 템플릿 | 지식 구조에 맞는 템플릿·엔진을 고르고 내용을 연결한다. 오프라인 수업이면 런타임 자산을 모두 로컬에 둔다 | [자료 찾기·적용](references/upstream/harness/skills/game-anything/references/materials.md) |
| 6 스타일 승인 | `ga shots`, `ga checkpoint <폴더> style`로 화면을 보여주고 승인받는다 | [아트 디렉션](references/upstream/harness/skills/ga-art-direction/SKILL.md) |
| 7 첫 플레이 | 빠른 점검 후 두 규칙 예시를 재생하고, 요청자에게 2분 또는 첫 결과까지 플레이를 부탁한다 | [플레이 기록·검토](references/upstream/harness/skills/game-anything/references/acceptance.md) |
| 8 검증 | `ga verify <폴더>`를 실행하고 실패를 고친다. 끝에 나오는 **Not verified** 블록은 그대로 둔다 | [검증 기준](references/upstream/harness/README.md) |
| 9 전달 | 플레이 주소, 컨셉, 가정, 근거, 규칙 점검 결과를 넘기고 **Not verified** 블록을 그대로 붙인다. 무엇을 먼저 고칠지 한 번 묻는다 | [game-anything 원본](references/upstream/harness/skills/game-anything/SKILL.md) |

## 상황별 하위 스킬

필요한 것만 연다. 전체 목록은 `references/upstream/harness/skills/` 폴더에 있다.

| 이런 게 필요하면 | 하위 스킬 |
|---|---|
| 자원·보상·우세 전략 조정 | [ga-economy-balance](references/upstream/harness/skills/ga-economy-balance/SKILL.md) |
| 상대·동료 NPC의 판단 | [ga-npc-behavior](references/upstream/harness/skills/ga-npc-behavior/SKILL.md) |
| 무작위 맵·문제 생성 | [ga-procedural-content](references/upstream/harness/skills/ga-procedural-content/SKILL.md) |
| 카메라·타격감·연출 | [ga-camera-feel](references/upstream/harness/skills/ga-camera-feel/SKILL.md) |
| 터치·태블릿 조작 | [ga-input-controls](references/upstream/harness/skills/ga-input-controls/SKILL.md) |
| 저장·이어하기·해금 | [ga-save-progression](references/upstream/harness/skills/ga-save-progression/SKILL.md) |
| 여러 명이 번갈아·동시에 | [ga-multi-seat](references/upstream/harness/skills/ga-multi-seat/SKILL.md) |
| 물리·이동 판정 | [ga-physics-tuning](references/upstream/harness/skills/ga-physics-tuning/SKILL.md) |
| 느린 로딩·끊김 | [ga-performance](references/upstream/harness/skills/ga-performance/SKILL.md) |
| 사운드·음악 | [ga-audio](references/upstream/harness/skills/ga-audio/SKILL.md) |
| 이야기·대사 | [ga-narrative](references/upstream/harness/skills/ga-narrative/SKILL.md) |
| 레벨 구성 | [ga-level-design](references/upstream/harness/skills/ga-level-design/SKILL.md) |
| 화면 흐름·UX | [ga-ux-flow](references/upstream/harness/skills/ga-ux-flow/SKILL.md) |
| 접근성 | [ga-accessibility](references/upstream/harness/skills/ga-accessibility/SKILL.md) |
| 번역(한국어 추가 등) | [ga-localization](references/upstream/harness/skills/ga-localization/SKILL.md) |
| 처음 보는 사람 플레이 테스트 | [ga-blind-playtest](references/upstream/harness/skills/ga-blind-playtest/SKILL.md) · [ga-playtest-research](references/upstream/harness/skills/ga-playtest-research/SKILL.md) |
| 버그 점검·QA | [ga-qa](references/upstream/harness/skills/ga-qa/SKILL.md) · [ga-review](references/upstream/harness/skills/ga-review/SKILL.md) |
| 이미 가진 게임 개조 | [ga-mod](references/upstream/harness/skills/ga-mod/SKILL.md) |
| Godot·Unity로 만들기 | [ga-engine-godot](references/upstream/harness/skills/ga-engine-godot/SKILL.md) · [ga-engine-unity](references/upstream/harness/skills/ga-engine-unity/SKILL.md) |
| 배포·공개 | [ga-release](references/upstream/harness/skills/ga-release/SKILL.md) |

## 수업에 쓸 때

- 학생에게는 오프라인 파일(`ga next <폴더> --classroom-export zip` 또는 `html`)이나 학교망에서 열리는 링크(`--classroom-link <주소>`)로 준다. 가장 낮은 사양 기기와 실제 학교망에서 첫 조작·결과·다시하기를 확인한다.
- 학생 이름·점수 같은 개인정보는 게임에 저장하거나 외부로 보내지 않는다. 플레이 기록이 필요하면 가명으로 받는다.
- "학습 효과가 있다"는 주장은 측정(같은 학생의 1회·5회 플레이 비교, 게임 밖 짧은 평가)을 했을 때만 쓴다. 측정하지 않았으면 전달문에 그렇게 밝힌다.
- 설치 스크립트와 생성 이미지 도구는 외부 네트워크를 쓴다. 학교 기기에서 실행하기 전에 정보부서 정책을 확인하라고 안내한다.

## 출력

- 진행 중: 현재 단계, 승인받을 것 한 가지, 다음에 실행할 `ga` 명령
- 전달 시: 플레이 주소(파일·링크), 컨셉과 가정, 규칙 근거와 정확도 한계, 검증 결과, **Not verified** 블록 원문, 수업용이면 테스트한 기기·언어·두 단계 사용법

## 사용 예시와 연결 스킬

> 피아노를 배우는 초등 2학년 아이가 계이름을 익히도록 리듬 게임을 만들어줘. 떨어지는 음표를 맞는 건반으로 치면 콤보가 쌓이고, 한 곡을 끝까지 치면 보스 곡이 열리는 식으로, 태블릿에서 할 거야.

> 핸드드립 커피의 추출 원리를 배우는 카페 경영 게임을 만들어줘. 손님 주문마다 분쇄도·물 온도·추출 시간을 고르면 실제 원리대로 쓴맛·신맛이 나서 단골이 늘거나 떠나고, 하루 영업이 한 스테이지야. 휴대폰에서 할 거야.

- `expert-mode` — 계이름·추출 원리처럼 게임 규칙이 실제와 맞는지 원자료로 확인할 때
- `ui-ux-design` — 터치 조작감과 화면 흐름을 게임답게 다듬을 때
