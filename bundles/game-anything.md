<!-- 스킬 번들: game-anything | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/SKILL.md -->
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

원 저작물: [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) (Copyright (c) 2026 Game-Anything contributors, MIT). 원본 하위 스킬 36개를 `references/upstream/`에 원래 폴더 구조대로 담았다. 복사본 밖을 가리키던 상대 링크만 고정 커밋 `3113b38`의 GitHub 주소로 바꿨다. 라이선스와 번들 자산 고지는 [LICENSE](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/LICENSE), [THIRD_PARTY_NOTICES.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/THIRD_PARTY_NOTICES.md)에 있다.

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
4. 자세한 점검(`ga doctor`)과 실패 대처는 [첫 설치 안내](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-start/references/first-local-install.md)를 따른다.

설치할 수 없는 환경(채팅 전용, 명령 실행 불가)에서는 아래 단계 표의 1~3단계(요구사항 인터뷰, 컨셉 카드, 승인)만 채팅으로 진행한다. 이때 "`ga` 검증은 실행하지 않음"이라고 결과에 밝힌다.

## 진행 순서

시작·재개는 [ga-start](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-start/SKILL.md), 전체 단계 기준은 [game-anything 원본](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/SKILL.md)이다. 매번 `ga next <폴더>`가 출력하는 **현재 단계**를 따르고, 그 단계에 필요한 문서만 연다.

```sh
npx --no-install ga start <폴더> "<사용자 요청 원문 그대로>"
npx --no-install ga next <폴더>
```

| 단계 | 할 일 | 원본 문서 |
|---|---|---|
| 1 요구사항 | 처음에 한 번에 묻는다: 다룰 지식, 게임 안의 판단, 학습 효과를 측정할지, 대상, 기기(혼자 플레이·오프라인 파일·학생 링크), 학교 네트워크·가장 낮은 브라우저, 플레이 시간, 분위기 | [인터뷰](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/interview.md) |
| 2 경험 설계 | 근거 자료로 규칙을 확정하고, 보통 예·경계 예(또는 오개념)·눈에 보이는 결과를 컨셉 카드마다 붙인다 | [게임 기획](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/SKILL.md) · [도메인 근거](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/SKILL.md) |
| 3 컨셉 선택 | 추천 하나를 표시한 카드를 보여주고 선택과 답변 원문을 기록한다 | 위와 같음 |
| 4 아트 방향 | 아트 바이블과 제작 경로를 정하고 피드백 연출을 계획한다 | [생성 아트](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/generated-art.md) · [애니메이션 계획](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/planning.md) |
| 5 템플릿 | 지식 구조에 맞는 템플릿·엔진을 고르고 내용을 연결한다. 오프라인 수업이면 런타임 자산을 모두 로컬에 둔다 | [자료 찾기·적용](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/materials.md) |
| 6 스타일 승인 | `ga shots`, `ga checkpoint <폴더> style`로 화면을 보여주고 승인받는다 | [아트 디렉션](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/SKILL.md) |
| 7 첫 플레이 | 빠른 점검 후 두 규칙 예시를 재생하고, 요청자에게 2분 또는 첫 결과까지 플레이를 부탁한다 | [플레이 기록·검토](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/acceptance.md) |
| 8 검증 | `ga verify <폴더>`를 실행하고 실패를 고친다. 끝에 나오는 **Not verified** 블록은 그대로 둔다 | [검증 기준](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/README.md) |
| 9 전달 | 플레이 주소, 컨셉, 가정, 근거, 규칙 점검 결과를 넘기고 **Not verified** 블록을 그대로 붙인다. 무엇을 먼저 고칠지 한 번 묻는다 | [game-anything 원본](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/SKILL.md) |

## 상황별 하위 스킬

필요한 것만 연다. 전체 목록은 `references/upstream/harness/skills/` 폴더에 있다.

| 이런 게 필요하면 | 하위 스킬 |
|---|---|
| 자원·보상·우세 전략 조정 | [ga-economy-balance](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-economy-balance/SKILL.md) |
| 상대·동료 NPC의 판단 | [ga-npc-behavior](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-npc-behavior/SKILL.md) |
| 무작위 맵·문제 생성 | [ga-procedural-content](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-procedural-content/SKILL.md) |
| 카메라·타격감·연출 | [ga-camera-feel](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-camera-feel/SKILL.md) |
| 터치·태블릿 조작 | [ga-input-controls](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-input-controls/SKILL.md) |
| 저장·이어하기·해금 | [ga-save-progression](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-save-progression/SKILL.md) |
| 여러 명이 번갈아·동시에 | [ga-multi-seat](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-multi-seat/SKILL.md) |
| 물리·이동 판정 | [ga-physics-tuning](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-physics-tuning/SKILL.md) |
| 느린 로딩·끊김 | [ga-performance](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-performance/SKILL.md) |
| 사운드·음악 | [ga-audio](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/SKILL.md) |
| 이야기·대사 | [ga-narrative](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/SKILL.md) |
| 레벨 구성 | [ga-level-design](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/SKILL.md) |
| 화면 흐름·UX | [ga-ux-flow](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/SKILL.md) |
| 접근성 | [ga-accessibility](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/SKILL.md) |
| 번역(한국어 추가 등) | [ga-localization](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-localization/SKILL.md) |
| 처음 보는 사람 플레이 테스트 | [ga-blind-playtest](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-blind-playtest/SKILL.md) · [ga-playtest-research](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/SKILL.md) |
| 버그 점검·QA | [ga-qa](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-qa/SKILL.md) · [ga-review](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-review/SKILL.md) |
| 이미 가진 게임 개조 | [ga-mod](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-mod/SKILL.md) |
| Godot·Unity로 만들기 | [ga-engine-godot](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-engine-godot/SKILL.md) · [ga-engine-unity](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-engine-unity/SKILL.md) |
| 배포·공개 | [ga-release](https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-release/SKILL.md) |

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


---

## 🧩 원본 하위 스킬·자료 (링크)

`references/upstream/`의 원본 파일 516개는 번들에 넣지 않고 링크로 둡니다. 본문의 단계 표에서 필요한 문서만 열어 읽습니다. Claude에 zip으로 설치했다면 파일이 이미 들어 있습니다.

- `references/upstream/THIRD_PARTY_NOTICES.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/THIRD_PARTY_NOTICES.md
- `references/upstream/harness/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/README.md
- `references/upstream/harness/skills/ga-accessibility/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/SKILL.md
- `references/upstream/harness/skills/ga-accessibility/references/canvas-equivalents.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/references/canvas-equivalents.md
- `references/upstream/harness/skills/ga-accessibility/references/palettes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/references/palettes.md
- `references/upstream/harness/skills/ga-accessibility/references/sources.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/references/sources.md
- `references/upstream/harness/skills/ga-animation/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/SKILL.md
- `references/upstream/harness/skills/ga-animation/kit/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/README.md
- `references/upstream/harness/skills/ga-animation/kit/families/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/families/README.md
- `references/upstream/harness/skills/ga-animation/references/characters.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/characters.md
- `references/upstream/harness/skills/ga-animation/references/planning.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/planning.md
- `references/upstream/harness/skills/ga-animation/references/sequences.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/sequences.md
- `references/upstream/harness/skills/ga-animation/references/tool-paths.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/tool-paths.md
- `references/upstream/harness/skills/ga-animation/references/verification.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/verification.md
- `references/upstream/harness/skills/ga-animation/references/vfx.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/references/vfx.md
- `references/upstream/harness/skills/ga-art-direction/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/SKILL.md
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/README.md
- `references/upstream/harness/skills/ga-art-direction/kit/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/kit/README.md
- `references/upstream/harness/skills/ga-art-direction/references/ai-3d-techniques.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/ai-3d-techniques.md
- `references/upstream/harness/skills/ga-art-direction/references/art-lines.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/art-lines.md
- `references/upstream/harness/skills/ga-art-direction/references/code-art-craft.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/code-art-craft.md
- `references/upstream/harness/skills/ga-art-direction/references/code-art-recipes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/code-art-recipes.md
- `references/upstream/harness/skills/ga-art-direction/references/open-sources.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/open-sources.md
- `references/upstream/harness/skills/ga-art-direction/references/painterly-and-collage.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/painterly-and-collage.md
- `references/upstream/harness/skills/ga-art-direction/references/retro-pixels.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/retro-pixels.md
- `references/upstream/harness/skills/ga-art-direction/references/staging.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/references/staging.md
- `references/upstream/harness/skills/ga-art-polish/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-polish/SKILL.md
- `references/upstream/harness/skills/ga-art-polish/references/repair-recipes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-polish/references/repair-recipes.md
- `references/upstream/harness/skills/ga-art-review/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-review/SKILL.md
- `references/upstream/harness/skills/ga-art-review/references/rubric.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-review/references/rubric.md
- `references/upstream/harness/skills/ga-art-review/references/visual-judge.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-review/references/visual-judge.md
- `references/upstream/harness/skills/ga-assets/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/SKILL.md
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/README.md
- `references/upstream/harness/skills/ga-assets/modeling/references/blender.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/references/blender.md
- `references/upstream/harness/skills/ga-assets/modeling/references/without-blender.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/references/without-blender.md
- `references/upstream/harness/skills/ga-assets/references/import-recipes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/references/import-recipes.md
- `references/upstream/harness/skills/ga-assets/references/source-catalogue.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/references/source-catalogue.md
- `references/upstream/harness/skills/ga-audio/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/SKILL.md
- `references/upstream/harness/skills/ga-audio/extensions/physical-sfx/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/physical-sfx/README.md
- `references/upstream/harness/skills/ga-audio/extensions/physical-sfx/SOURCES.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/physical-sfx/SOURCES.md
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/README.md
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/listening.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/listening.md
- `references/upstream/harness/skills/ga-audio/packs/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/README.md
- `references/upstream/harness/skills/ga-audio/references/accessibility.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/accessibility.md
- `references/upstream/harness/skills/ga-audio/references/adaptive-music.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/adaptive-music.md
- `references/upstream/harness/skills/ga-audio/references/audio-lines.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/audio-lines.md
- `references/upstream/harness/skills/ga-audio/references/audio-md-template.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/audio-md-template.md
- `references/upstream/harness/skills/ga-audio/references/automated-checks.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/automated-checks.md
- `references/upstream/harness/skills/ga-audio/references/checklist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/checklist.md
- `references/upstream/harness/skills/ga-audio/references/genre-sfx.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/genre-sfx.md
- `references/upstream/harness/skills/ga-audio/references/live-route.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/live-route.md
- `references/upstream/harness/skills/ga-audio/references/mix-and-loudness.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/mix-and-loudness.md
- `references/upstream/harness/skills/ga-audio/references/music-direction.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/music-direction.md
- `references/upstream/harness/skills/ga-audio/references/recipes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/recipes.md
- `references/upstream/harness/skills/ga-audio/references/web-audio-platform.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/references/web-audio-platform.md
- `references/upstream/harness/skills/ga-blind-playtest/PLAYTEST-V2.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-blind-playtest/PLAYTEST-V2.md
- `references/upstream/harness/skills/ga-blind-playtest/PLAYTEST.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-blind-playtest/PLAYTEST.md
- `references/upstream/harness/skills/ga-blind-playtest/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-blind-playtest/SKILL.md
- `references/upstream/harness/skills/ga-blind-playtest/references/evidence-examples.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-blind-playtest/references/evidence-examples.md
- `references/upstream/harness/skills/ga-blind-playtest/references/operator-guide.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-blind-playtest/references/operator-guide.md
- `references/upstream/harness/skills/ga-build/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/SKILL.md
- `references/upstream/harness/skills/ga-build/kit/life/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/README.md
- `references/upstream/harness/skills/ga-build/kit/three/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/README.md
- `references/upstream/harness/skills/ga-build/references/engines-3d.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/references/engines-3d.md
- `references/upstream/harness/skills/ga-build/references/engines-diorama.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/references/engines-diorama.md
- `references/upstream/harness/skills/ga-build/references/engines.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/references/engines.md
- `references/upstream/harness/skills/ga-camera-feel/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-camera-feel/SKILL.md
- `references/upstream/harness/skills/ga-domain/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/SKILL.md
- `references/upstream/harness/skills/ga-domain/references/examples.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/references/examples.md
- `references/upstream/harness/skills/ga-domain/references/professions.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/references/professions.md
- `references/upstream/harness/skills/ga-domain/references/verification.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/references/verification.md
- `references/upstream/harness/skills/ga-economy-balance/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-economy-balance/SKILL.md
- `references/upstream/harness/skills/ga-engine-godot/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-engine-godot/SKILL.md
- `references/upstream/harness/skills/ga-engine-unity/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-engine-unity/SKILL.md
- `references/upstream/harness/skills/ga-environment/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/SKILL.md
- `references/upstream/harness/skills/ga-environment/kit/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/kit/README.md
- `references/upstream/harness/skills/ga-environment/kit/human-ladder.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/kit/human-ladder.md
- `references/upstream/harness/skills/ga-environment/references/capabilities.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/references/capabilities.md
- `references/upstream/harness/skills/ga-environment/templates/env-card.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/templates/env-card.md
- `references/upstream/harness/skills/ga-game-design/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/SKILL.md
- `references/upstream/harness/skills/ga-game-design/genres/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/README.md
- `references/upstream/harness/skills/ga-game-design/genres/action-rpg.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/action-rpg.md
- `references/upstream/harness/skills/ga-game-design/genres/auto-battler.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/auto-battler.md
- `references/upstream/harness/skills/ga-game-design/genres/board-and-abstract.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/board-and-abstract.md
- `references/upstream/harness/skills/ga-game-design/genres/branching-story.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/branching-story.md
- `references/upstream/harness/skills/ga-game-design/genres/builder-route.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/builder-route.md
- `references/upstream/harness/skills/ga-game-design/genres/card-duel.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/card-duel.md
- `references/upstream/harness/skills/ga-game-design/genres/city-builder.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/city-builder.md
- `references/upstream/harness/skills/ga-game-design/genres/fighting.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/fighting.md
- `references/upstream/harness/skills/ga-game-design/genres/fishing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/fishing.md
- `references/upstream/harness/skills/ga-game-design/genres/four-x.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/four-x.md
- `references/upstream/harness/skills/ga-game-design/genres/fps.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/fps.md
- `references/upstream/harness/skills/ga-game-design/genres/investigation.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/investigation.md
- `references/upstream/harness/skills/ga-game-design/genres/logic-puzzle.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/logic-puzzle.md
- `references/upstream/harness/skills/ga-game-design/genres/management-sim.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/management-sim.md
- `references/upstream/harness/skills/ga-game-design/genres/moba.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/moba.md
- `references/upstream/harness/skills/ga-game-design/genres/party-game.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/party-game.md
- `references/upstream/harness/skills/ga-game-design/genres/platformer-metroidvania.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/platformer-metroidvania.md
- `references/upstream/harness/skills/ga-game-design/genres/point-and-click.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/point-and-click.md
- `references/upstream/harness/skills/ga-game-design/genres/production-chain.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/production-chain.md
- `references/upstream/harness/skills/ga-game-design/genres/racing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/racing.md
- `references/upstream/harness/skills/ga-game-design/genres/roguelite-run.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/roguelite-run.md
- `references/upstream/harness/skills/ga-game-design/genres/rts.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/rts.md
- `references/upstream/harness/skills/ga-game-design/genres/sports.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/sports.md
- `references/upstream/harness/skills/ga-game-design/genres/stealth.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/stealth.md
- `references/upstream/harness/skills/ga-game-design/genres/story-rpg.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/story-rpg.md
- `references/upstream/harness/skills/ga-game-design/genres/survival-crafting.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/survival-crafting.md
- `references/upstream/harness/skills/ga-game-design/genres/survival-horror.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/survival-horror.md
- `references/upstream/harness/skills/ga-game-design/genres/system-sandbox.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/system-sandbox.md
- `references/upstream/harness/skills/ga-game-design/genres/third-person-action.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/third-person-action.md
- `references/upstream/harness/skills/ga-game-design/genres/timing-arcade.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/timing-arcade.md
- `references/upstream/harness/skills/ga-game-design/genres/tower-defense.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/tower-defense.md
- `references/upstream/harness/skills/ga-game-design/genres/turn-strategy.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/genres/turn-strategy.md
- `references/upstream/harness/skills/ga-game-design/references/activity-first.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/references/activity-first.md
- `references/upstream/harness/skills/ga-game-design/references/hooks.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/references/hooks.md
- `references/upstream/harness/skills/ga-game-design/references/mda.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/references/mda.md
- `references/upstream/harness/skills/ga-game-design/references/worked-examples.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/references/worked-examples.md
- `references/upstream/harness/skills/ga-game-design/structures/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/README.md
- `references/upstream/harness/skills/ga-game-design/structures/difficulty-check-proposal.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/difficulty-check-proposal.md
- `references/upstream/harness/skills/ga-game-design/teardowns/action-rpg.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/action-rpg.md
- `references/upstream/harness/skills/ga-game-design/teardowns/auto-battler.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/auto-battler.md
- `references/upstream/harness/skills/ga-game-design/teardowns/board-and-abstract.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/board-and-abstract.md
- `references/upstream/harness/skills/ga-game-design/teardowns/branching-story.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/branching-story.md
- `references/upstream/harness/skills/ga-game-design/teardowns/builder-route.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/builder-route.md
- `references/upstream/harness/skills/ga-game-design/teardowns/card-duel.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/card-duel.md
- `references/upstream/harness/skills/ga-game-design/teardowns/city-builder.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/city-builder.md
- `references/upstream/harness/skills/ga-game-design/teardowns/fighting.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/fighting.md
- `references/upstream/harness/skills/ga-game-design/teardowns/fishing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/fishing.md
- `references/upstream/harness/skills/ga-game-design/teardowns/four-x.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/four-x.md
- `references/upstream/harness/skills/ga-game-design/teardowns/fps.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/fps.md
- `references/upstream/harness/skills/ga-game-design/teardowns/investigation.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/investigation.md
- `references/upstream/harness/skills/ga-game-design/teardowns/logic-puzzle.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/logic-puzzle.md
- `references/upstream/harness/skills/ga-game-design/teardowns/management-sim.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/management-sim.md
- `references/upstream/harness/skills/ga-game-design/teardowns/moba.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/moba.md
- `references/upstream/harness/skills/ga-game-design/teardowns/party-game.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/party-game.md
- `references/upstream/harness/skills/ga-game-design/teardowns/platformer-metroidvania.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/platformer-metroidvania.md
- `references/upstream/harness/skills/ga-game-design/teardowns/point-and-click.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/point-and-click.md
- `references/upstream/harness/skills/ga-game-design/teardowns/production-chain.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/production-chain.md
- `references/upstream/harness/skills/ga-game-design/teardowns/racing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/racing.md
- `references/upstream/harness/skills/ga-game-design/teardowns/roguelite-run.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/roguelite-run.md
- `references/upstream/harness/skills/ga-game-design/teardowns/rts.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/rts.md
- `references/upstream/harness/skills/ga-game-design/teardowns/sports.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/sports.md
- `references/upstream/harness/skills/ga-game-design/teardowns/stealth.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/stealth.md
- `references/upstream/harness/skills/ga-game-design/teardowns/story-rpg.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/story-rpg.md
- `references/upstream/harness/skills/ga-game-design/teardowns/survival-crafting.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/survival-crafting.md
- `references/upstream/harness/skills/ga-game-design/teardowns/survival-horror.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/survival-horror.md
- `references/upstream/harness/skills/ga-game-design/teardowns/system-sandbox.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/system-sandbox.md
- `references/upstream/harness/skills/ga-game-design/teardowns/third-person-action.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/third-person-action.md
- `references/upstream/harness/skills/ga-game-design/teardowns/timing-arcade.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/timing-arcade.md
- `references/upstream/harness/skills/ga-game-design/teardowns/tower-defense.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/tower-defense.md
- `references/upstream/harness/skills/ga-game-design/teardowns/turn-strategy.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/teardowns/turn-strategy.md
- `references/upstream/harness/skills/ga-input-controls/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-input-controls/SKILL.md
- `references/upstream/harness/skills/ga-level-design/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/SKILL.md
- `references/upstream/harness/skills/ga-level-design/references/balance-and-economy.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/balance-and-economy.md
- `references/upstream/harness/skills/ga-level-design/references/beats-and-skill-atoms.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/beats-and-skill-atoms.md
- `references/upstream/harness/skills/ga-level-design/references/content-as-data.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/content-as-data.md
- `references/upstream/harness/skills/ga-level-design/references/difficulty.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/difficulty.md
- `references/upstream/harness/skills/ga-level-design/references/encounter-patterns.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/encounter-patterns.md
- `references/upstream/harness/skills/ga-level-design/references/levels-json-and-gates.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/levels-json-and-gates.md
- `references/upstream/harness/skills/ga-level-design/references/pacing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/pacing.md
- `references/upstream/harness/skills/ga-level-design/references/review-and-playtest.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/review-and-playtest.md
- `references/upstream/harness/skills/ga-level-design/references/sources.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/sources.md
- `references/upstream/harness/skills/ga-level-design/references/spatial.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/references/spatial.md
- `references/upstream/harness/skills/ga-localization/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-localization/SKILL.md
- `references/upstream/harness/skills/ga-localization/references/complex-text.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-localization/references/complex-text.md
- `references/upstream/harness/skills/ga-localization/references/native-reader-review.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-localization/references/native-reader-review.md
- `references/upstream/harness/skills/ga-localization/references/toolkit.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-localization/references/toolkit.md
- `references/upstream/harness/skills/ga-mod/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-mod/SKILL.md
- `references/upstream/harness/skills/ga-multi-seat/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-multi-seat/SKILL.md
- `references/upstream/harness/skills/ga-narrative/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/SKILL.md
- `references/upstream/harness/skills/ga-narrative/kit/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/kit/README.md
- `references/upstream/harness/skills/ga-narrative/line-sets/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/line-sets/README.md
- `references/upstream/harness/skills/ga-narrative/references/accuracy-and-culture.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/accuracy-and-culture.md
- `references/upstream/harness/skills/ga-narrative/references/characters.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/characters.md
- `references/upstream/harness/skills/ga-narrative/references/checklist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/checklist.md
- `references/upstream/harness/skills/ga-narrative/references/chinese-ui-copy.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/chinese-ui-copy.md
- `references/upstream/harness/skills/ga-narrative/references/dialogue-production.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/dialogue-production.md
- `references/upstream/harness/skills/ga-narrative/references/environmental-storytelling.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/environmental-storytelling.md
- `references/upstream/harness/skills/ga-narrative/references/failure-and-endings.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/failure-and-endings.md
- `references/upstream/harness/skills/ga-narrative/references/narrative-md-template.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/narrative-md-template.md
- `references/upstream/harness/skills/ga-narrative/references/worldbuilding.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/worldbuilding.md
- `references/upstream/harness/skills/ga-narrative/references/writing-for-games.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/references/writing-for-games.md
- `references/upstream/harness/skills/ga-npc-behavior/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-npc-behavior/SKILL.md
- `references/upstream/harness/skills/ga-performance/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-performance/SKILL.md
- `references/upstream/harness/skills/ga-performance/references/measurement.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-performance/references/measurement.md
- `references/upstream/harness/skills/ga-performance/references/recipes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-performance/references/recipes.md
- `references/upstream/harness/skills/ga-physics-tuning/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-physics-tuning/SKILL.md
- `references/upstream/harness/skills/ga-playtest-research/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/SKILL.md
- `references/upstream/harness/skills/ga-playtest-research/think-aloud.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/think-aloud.md
- `references/upstream/harness/skills/ga-procedural-content/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-procedural-content/SKILL.md
- `references/upstream/harness/skills/ga-production/DATA.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/DATA.md
- `references/upstream/harness/skills/ga-production/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/SKILL.md
- `references/upstream/harness/skills/ga-production/content/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/README.md
- `references/upstream/harness/skills/ga-production/templates/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/README.md
- `references/upstream/harness/skills/ga-production/templates/art.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/art.md
- `references/upstream/harness/skills/ga-production/templates/audio.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/audio.md
- `references/upstream/harness/skills/ga-production/templates/concept.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/concept.md
- `references/upstream/harness/skills/ga-production/templates/gdd.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/gdd.md
- `references/upstream/harness/skills/ga-production/templates/level.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/level.md
- `references/upstream/harness/skills/ga-production/templates/milestone.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/milestone.md
- `references/upstream/harness/skills/ga-production/templates/playtest.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/playtest.md
- `references/upstream/harness/skills/ga-production/templates/prd.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/prd.md
- `references/upstream/harness/skills/ga-production/templates/production.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/production.md
- `references/upstream/harness/skills/ga-production/templates/state.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/state.md
- `references/upstream/harness/skills/ga-production/templates/systems.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/systems.md
- `references/upstream/harness/skills/ga-production/templates/ux.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/ux.md
- `references/upstream/harness/skills/ga-production/templates/world.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/templates/world.md
- `references/upstream/harness/skills/ga-production/workflows/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/README.md
- `references/upstream/harness/skills/ga-production/workflows/action-realtime.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/action-realtime.md
- `references/upstream/harness/skills/ga-production/workflows/branching-story.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/branching-story.md
- `references/upstream/harness/skills/ga-production/workflows/builder-route.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/builder-route.md
- `references/upstream/harness/skills/ga-production/workflows/card-duel.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/card-duel.md
- `references/upstream/harness/skills/ga-production/workflows/city-builder.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/city-builder.md
- `references/upstream/harness/skills/ga-production/workflows/fishing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/fishing.md
- `references/upstream/harness/skills/ga-production/workflows/investigation.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/investigation.md
- `references/upstream/harness/skills/ga-production/workflows/logic-puzzle.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/logic-puzzle.md
- `references/upstream/harness/skills/ga-production/workflows/management-sim.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/management-sim.md
- `references/upstream/harness/skills/ga-production/workflows/platformer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/platformer.md
- `references/upstream/harness/skills/ga-production/workflows/roguelite-run.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/roguelite-run.md
- `references/upstream/harness/skills/ga-production/workflows/rpg.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/rpg.md
- `references/upstream/harness/skills/ga-production/workflows/strategy-4x.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/strategy-4x.md
- `references/upstream/harness/skills/ga-production/workflows/system-sandbox.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/system-sandbox.md
- `references/upstream/harness/skills/ga-production/workflows/timing-arcade.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/timing-arcade.md
- `references/upstream/harness/skills/ga-production/workflows/tower-defense.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/tower-defense.md
- `references/upstream/harness/skills/ga-production/workflows/turn-strategy.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/turn-strategy.md
- `references/upstream/harness/skills/ga-qa/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-qa/SKILL.md
- `references/upstream/harness/skills/ga-release/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-release/SKILL.md
- `references/upstream/harness/skills/ga-release/references/community-feedback.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-release/references/community-feedback.md
- `references/upstream/harness/skills/ga-review/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-review/SKILL.md
- `references/upstream/harness/skills/ga-roles/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/README.md
- `references/upstream/harness/skills/ga-roles/roles/2d-artist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/2d-artist.md
- `references/upstream/harness/skills/ga-roles/roles/3d-modeler.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/3d-modeler.md
- `references/upstream/harness/skills/ga-roles/roles/accessibility-reviewer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/accessibility-reviewer.md
- `references/upstream/harness/skills/ga-roles/roles/art-director.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/art-director.md
- `references/upstream/harness/skills/ga-roles/roles/build-release-engineer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/build-release-engineer.md
- `references/upstream/harness/skills/ga-roles/roles/community-manager.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/community-manager.md
- `references/upstream/harness/skills/ga-roles/roles/composer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/composer.md
- `references/upstream/harness/skills/ga-roles/roles/concept-artist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/concept-artist.md
- `references/upstream/harness/skills/ga-roles/roles/domain-expert.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/domain-expert.md
- `references/upstream/harness/skills/ga-roles/roles/economy-balance.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/economy-balance.md
- `references/upstream/harness/skills/ga-roles/roles/engine-tools-programmer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/engine-tools-programmer.md
- `references/upstream/harness/skills/ga-roles/roles/game-director.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/game-director.md
- `references/upstream/harness/skills/ga-roles/roles/gameplay-programmer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/gameplay-programmer.md
- `references/upstream/harness/skills/ga-roles/roles/level-designer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/level-designer.md
- `references/upstream/harness/skills/ga-roles/roles/localization-lead.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/localization-lead.md
- `references/upstream/harness/skills/ga-roles/roles/material-artist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/material-artist.md
- `references/upstream/harness/skills/ga-roles/roles/narrative.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/narrative.md
- `references/upstream/harness/skills/ga-roles/roles/pixel-artist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/pixel-artist.md
- `references/upstream/harness/skills/ga-roles/roles/playtest-researcher.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/playtest-researcher.md
- `references/upstream/harness/skills/ga-roles/roles/producer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/producer.md
- `references/upstream/harness/skills/ga-roles/roles/qa-tester.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/qa-tester.md
- `references/upstream/harness/skills/ga-roles/roles/rigger-animator.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/rigger-animator.md
- `references/upstream/harness/skills/ga-roles/roles/rl-environment-engineer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/rl-environment-engineer.md
- `references/upstream/harness/skills/ga-roles/roles/sound-designer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/sound-designer.md
- `references/upstream/harness/skills/ga-roles/roles/store-marketing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/store-marketing.md
- `references/upstream/harness/skills/ga-roles/roles/systems-designer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/systems-designer.md
- `references/upstream/harness/skills/ga-roles/roles/technical-artist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/technical-artist.md
- `references/upstream/harness/skills/ga-roles/roles/ui-designer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/ui-designer.md
- `references/upstream/harness/skills/ga-roles/roles/ux-designer.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/ux-designer.md
- `references/upstream/harness/skills/ga-roles/roles/vfx-artist.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/vfx-artist.md
- `references/upstream/harness/skills/ga-roles/roles/voice-director.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roles/voice-director.md
- `references/upstream/harness/skills/ga-save-progression/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-save-progression/SKILL.md
- `references/upstream/harness/skills/ga-start/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-start/SKILL.md
- `references/upstream/harness/skills/ga-start/references/first-local-install.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-start/references/first-local-install.md
- `references/upstream/harness/skills/ga-start/references/recover-review.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-start/references/recover-review.md
- `references/upstream/harness/skills/ga-ux-flow/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/SKILL.md
- `references/upstream/harness/skills/ga-ux-flow/kit/README.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/README.md
- `references/upstream/harness/skills/ga-ux-flow/references/accessibility.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/accessibility.md
- `references/upstream/harness/skills/ga-ux-flow/references/automated-checks.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/automated-checks.md
- `references/upstream/harness/skills/ga-ux-flow/references/flow-doc-template.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/flow-doc-template.md
- `references/upstream/harness/skills/ga-ux-flow/references/game-feel.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/game-feel.md
- `references/upstream/harness/skills/ga-ux-flow/references/hud-ui.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/hud-ui.md
- `references/upstream/harness/skills/ga-ux-flow/references/onboarding.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/onboarding.md
- `references/upstream/harness/skills/ga-ux-flow/references/player-flow.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/player-flow.md
- `references/upstream/harness/skills/ga-ux-flow/references/review-and-testing.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/review-and-testing.md
- `references/upstream/harness/skills/ga-ux-flow/references/sources.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/references/sources.md
- `references/upstream/harness/skills/game-anything/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/SKILL.md
- `references/upstream/harness/skills/game-anything/references/acceptance.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/acceptance.md
- `references/upstream/harness/skills/game-anything/references/generated-art.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/generated-art.md
- `references/upstream/harness/skills/game-anything/references/interview.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/interview.md
- `references/upstream/harness/skills/game-anything/references/materials.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/materials.md
- `references/upstream/harness/skills/game-anything/references/product-rules.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/product-rules.md
- `references/upstream/harness/skills/game-anything/references/working-rules.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/game-anything/references/working-rules.md
- `references/upstream/LICENSE`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/LICENSE
- `references/upstream/harness/skills/ga-accessibility/palette-review.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/palette-review.mjs
- `references/upstream/harness/skills/ga-accessibility/references/palette-overrides.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-accessibility/references/palette-overrides.json
- `references/upstream/harness/skills/ga-animation/gallery/art.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/art.js
- `references/upstream/harness/skills/ga-animation/gallery/gallery.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/gallery.css
- `references/upstream/harness/skills/ga-animation/gallery/gallery.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/gallery.js
- `references/upstream/harness/skills/ga-animation/gallery/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/index.html
- `references/upstream/harness/skills/ga-animation/gallery/locales.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/locales.js
- `references/upstream/harness/skills/ga-animation/gallery/preview.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/preview.mjs
- `references/upstream/harness/skills/ga-animation/gallery/rig-view.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/gallery/rig-view.js
- `references/upstream/harness/skills/ga-animation/kit/actors.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/actors.js
- `references/upstream/harness/skills/ga-animation/kit/camera.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/camera.js
- `references/upstream/harness/skills/ga-animation/kit/character.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/character.js
- `references/upstream/harness/skills/ga-animation/kit/families/Knight.glb`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/families/Knight.glb
- `references/upstream/harness/skills/ga-animation/kit/families/Skeleton_Warrior.glb`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/families/Skeleton_Warrior.glb
- `references/upstream/harness/skills/ga-animation/kit/feel.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/feel.js
- `references/upstream/harness/skills/ga-animation/kit/motion.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/motion.js
- `references/upstream/harness/skills/ga-animation/kit/particles.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/particles.js
- `references/upstream/harness/skills/ga-animation/kit/timeline.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/timeline.js
- `references/upstream/harness/skills/ga-animation/kit/ui.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-animation/kit/ui.js
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/index.html
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/paint.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/paint.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/scene.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/scene.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/scene.test.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/scene.test.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/study.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/study.css
- `references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/study.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/painterly-and-collage/study.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/index.html
- `references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/low3d.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/low3d.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/recipe.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/recipe.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/retro-pixels.test.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/retro-pixels.test.mjs
- `references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/sample.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/sample.css
- `references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/sample.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/examples/retro-pixels/sample.mjs
- `references/upstream/harness/skills/ga-art-direction/kit/unify.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-art-direction/kit/unify.js
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/font-sample.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/font-sample.txt
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/controller.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/controller.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/farm-structures.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/farm-structures.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/farm.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/farm.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/hi-bit.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/hi-bit.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/interior.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/interior.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/isometric.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/isometric.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/model.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/recipes/model.json
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/source-catalogue.test.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/source-catalogue.test.mjs
- `references/upstream/harness/skills/ga-assets/examples/source-catalogue/sources.lock.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/examples/source-catalogue/sources.lock.json
- `references/upstream/harness/skills/ga-assets/kit/model-preview.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/kit/model-preview.mjs
- `references/upstream/harness/skills/ga-assets/modeling/examples/shop-ladder.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/examples/shop-ladder.json
- `references/upstream/harness/skills/ga-assets/modeling/examples/workshop-bench.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/examples/workshop-bench.json
- `references/upstream/harness/skills/ga-assets/modeling/scripts/build_asset.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/scripts/build_asset.py
- `references/upstream/harness/skills/ga-assets/modeling/scripts/contact-sheet.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/scripts/contact-sheet.mjs
- `references/upstream/harness/skills/ga-assets/modeling/scripts/shapes.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-assets/modeling/scripts/shapes.py
- `references/upstream/harness/skills/ga-audio/extensions/physical-sfx/physical-sfx.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/physical-sfx/physical-sfx.mjs
- `references/upstream/harness/skills/ga-audio/extensions/physical-sfx/physical-sfx.test.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/physical-sfx/physical-sfx.test.mjs
- `references/upstream/harness/skills/ga-audio/extensions/physical-sfx/recipes.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/physical-sfx/recipes.mjs
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/barks.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/barks.mjs
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/barks.test.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/barks.test.mjs
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/lines.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/lines.json
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/press.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/press.mjs
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/sample.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/sample.html
- `references/upstream/harness/skills/ga-audio/extensions/voice-barks/sample.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/extensions/voice-barks/sample.mjs
- `references/upstream/harness/skills/ga-audio/kit/compose-score.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/kit/compose-score.mjs
- `references/upstream/harness/skills/ga-audio/kit/ga-audio.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/kit/ga-audio.js
- `references/upstream/harness/skills/ga-audio/kit/ga-score.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/kit/ga-score.mjs
- `references/upstream/harness/skills/ga-audio/kit/vendor/tone/Tone.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/kit/vendor/tone/Tone.js
- `references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/card-fan-1.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/card-fan-1.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/card-shove-2.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/card-shove-2.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/chip-lay-1.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/chip-lay-1.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/dice-throw-2.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/Audio/dice-throw-2.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/License.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/casino-audio/License.txt
- `references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/highUp.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/highUp.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/lowDown.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/lowDown.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/phaseJump2.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/phaseJump2.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/twoTone1.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/Audio/twoTone1.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/License.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/digital-audio/License.txt
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/footstep_wood_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/footstep_wood_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactBell_heavy_004.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactBell_heavy_004.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactGeneric_light_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactGeneric_light_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactGlass_light_002.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactGlass_light_002.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactMetal_light_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactMetal_light_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactWood_heavy_000.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactWood_heavy_000.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactWood_light_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactWood_light_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactWood_light_003.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/Audio/impactWood_light_003.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/License.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/impact-sounds/License.txt
- `references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/click_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/click_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/confirmation_002.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/confirmation_002.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/drop_002.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/drop_002.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/error_003.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/Audio/error_003.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/License.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/interface-sounds/License.txt
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/beltHandle2.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/beltHandle2.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/bookClose.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/bookClose.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/bookPlace1.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/bookPlace1.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/cloth1.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/cloth1.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/cloth4.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/cloth4.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/creak2.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/creak2.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/doorClose_3.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/doorClose_3.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/drawKnife2.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/Audio/drawKnife2.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/License.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/rpg-audio/License.txt
- `references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/doorClose_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/doorClose_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/doorOpen_002.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/doorOpen_002.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/impactMetal_001.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/impactMetal_001.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/laserRetro_002.ogg`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/Audio/laserRetro_002.ogg
- `references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/License.txt`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/assets/sci-fi-sounds/License.txt
- `references/upstream/harness/skills/ga-audio/packs/audition/calm-focus.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/calm-focus.html
- `references/upstream/harness/skills/ga-audio/packs/audition/cozy.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/cozy.html
- `references/upstream/harness/skills/ga-audio/packs/audition/eerie.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/eerie.html
- `references/upstream/harness/skills/ga-audio/packs/audition/heroic.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/heroic.html
- `references/upstream/harness/skills/ga-audio/packs/audition/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/index.html
- `references/upstream/harness/skills/ga-audio/packs/audition/listen.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/listen.css
- `references/upstream/harness/skills/ga-audio/packs/audition/listen.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/listen.mjs
- `references/upstream/harness/skills/ga-audio/packs/audition/noir.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/noir.html
- `references/upstream/harness/skills/ga-audio/packs/audition/playful.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/playful.html
- `references/upstream/harness/skills/ga-audio/packs/audition/retro-arcade.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/retro-arcade.html
- `references/upstream/harness/skills/ga-audio/packs/audition/tense.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/audition/tense.html
- `references/upstream/harness/skills/ga-audio/packs/compose.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/compose.mjs
- `references/upstream/harness/skills/ga-audio/packs/moods.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/moods.mjs
- `references/upstream/harness/skills/ga-audio/packs/player.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/player.mjs
- `references/upstream/harness/skills/ga-audio/packs/sources.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/packs/sources.json
- `references/upstream/harness/skills/ga-audio/probe/audio-probe.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/probe/audio-probe.js
- `references/upstream/harness/skills/ga-audio/probe/route.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-audio/probe/route.js
- `references/upstream/harness/skills/ga-build/kit/life/cast.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/cast.js
- `references/upstream/harness/skills/ga-build/kit/life/dialogue-rules.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/dialogue-rules.js
- `references/upstream/harness/skills/ga-build/kit/life/dialogue.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/dialogue.js
- `references/upstream/harness/skills/ga-build/kit/life/phaser.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/phaser.js
- `references/upstream/harness/skills/ga-build/kit/life/stage.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/stage.js
- `references/upstream/harness/skills/ga-build/kit/life/sync.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/sync.mjs
- `references/upstream/harness/skills/ga-build/kit/life/three.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/life/three.js
- `references/upstream/harness/skills/ga-build/kit/three/camera.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/camera.js
- `references/upstream/harness/skills/ga-build/kit/three/character.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/character.js
- `references/upstream/harness/skills/ga-build/kit/three/controller.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/controller.js
- `references/upstream/harness/skills/ga-build/kit/three/course-layouts.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/course-layouts.js
- `references/upstream/harness/skills/ga-build/kit/three/input.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/input.js
- `references/upstream/harness/skills/ga-build/kit/three/rig.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/rig.js
- `references/upstream/harness/skills/ga-build/kit/three/room-rules.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/room-rules.js
- `references/upstream/harness/skills/ga-build/kit/three/sync.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/sync.mjs
- `references/upstream/harness/skills/ga-build/kit/three/workshop.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-build/kit/three/workshop.js
- `references/upstream/harness/skills/ga-domain/examples/electronics/checks.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/examples/electronics/checks.mjs
- `references/upstream/harness/skills/ga-domain/examples/electronics/knowledge.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/examples/electronics/knowledge.json
- `references/upstream/harness/skills/ga-domain/examples/electronics/rules.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/examples/electronics/rules.js
- `references/upstream/harness/skills/ga-domain/rule-sources.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-domain/rule-sources.mjs
- `references/upstream/harness/skills/ga-environment/kit/agent-seat.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/kit/agent-seat.mjs
- `references/upstream/harness/skills/ga-environment/kit/human-ladder.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-environment/kit/human-ladder.js
- `references/upstream/harness/skills/ga-game-design/structures/action-rpg.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/action-rpg.json
- `references/upstream/harness/skills/ga-game-design/structures/auto-battler.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/auto-battler.json
- `references/upstream/harness/skills/ga-game-design/structures/balance-3d.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/balance-3d.json
- `references/upstream/harness/skills/ga-game-design/structures/branching-story.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/branching-story.json
- `references/upstream/harness/skills/ga-game-design/structures/breeding-sim.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/breeding-sim.json
- `references/upstream/harness/skills/ga-game-design/structures/builder-sandbox.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/builder-sandbox.json
- `references/upstream/harness/skills/ga-game-design/structures/card-duel.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/card-duel.json
- `references/upstream/harness/skills/ga-game-design/structures/card-roguelite.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/card-roguelite.json
- `references/upstream/harness/skills/ga-game-design/structures/city-builder.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/city-builder.json
- `references/upstream/harness/skills/ga-game-design/structures/conveyor-action.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/conveyor-action.json
- `references/upstream/harness/skills/ga-game-design/structures/courtroom-reaction.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/courtroom-reaction.json
- `references/upstream/harness/skills/ga-game-design/structures/fill-claims.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/fill-claims.mjs
- `references/upstream/harness/skills/ga-game-design/structures/fishing.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/fishing.json
- `references/upstream/harness/skills/ga-game-design/structures/forecast-duel.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/forecast-duel.json
- `references/upstream/harness/skills/ga-game-design/structures/grid-tactics.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/grid-tactics.json
- `references/upstream/harness/skills/ga-game-design/structures/investigation.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/investigation.json
- `references/upstream/harness/skills/ga-game-design/structures/logic-puzzle.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/logic-puzzle.json
- `references/upstream/harness/skills/ga-game-design/structures/orbital-puzzle.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/orbital-puzzle.json
- `references/upstream/harness/skills/ga-game-design/structures/platformer.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/platformer.json
- `references/upstream/harness/skills/ga-game-design/structures/policy-turns.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/policy-turns.json
- `references/upstream/harness/skills/ga-game-design/structures/production-chain.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/production-chain.json
- `references/upstream/harness/skills/ga-game-design/structures/racing.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/racing.json
- `references/upstream/harness/skills/ga-game-design/structures/room-management.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/room-management.json
- `references/upstream/harness/skills/ga-game-design/structures/rts-lite.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/rts-lite.json
- `references/upstream/harness/skills/ga-game-design/structures/soaring-race.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/soaring-race.json
- `references/upstream/harness/skills/ga-game-design/structures/sports.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/sports.json
- `references/upstream/harness/skills/ga-game-design/structures/story-rpg.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/story-rpg.json
- `references/upstream/harness/skills/ga-game-design/structures/survival-crafting.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/survival-crafting.json
- `references/upstream/harness/skills/ga-game-design/structures/timing-arcade.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/timing-arcade.json
- `references/upstream/harness/skills/ga-game-design/structures/tower-defense.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/tower-defense.json
- `references/upstream/harness/skills/ga-game-design/structures/traffic-3d.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/traffic-3d.json
- `references/upstream/harness/skills/ga-game-design/structures/truss-bridge.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/truss-bridge.json
- `references/upstream/harness/skills/ga-game-design/structures/validate.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-game-design/structures/validate.mjs
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/design/levels.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/design/levels.json
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/ga.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/ga.json
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/data/levels.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/data/levels.json
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/i18n/en.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/i18n/en.json
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/i18n/zh-CN.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/i18n/zh-CN.json
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/index.html
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/land.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/land.js
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/rules.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/rules.mjs
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/trail.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/trail.css
- `references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/trail.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-level-design/examples/ridge-dispatch/game/trail.js
- `references/upstream/harness/skills/ga-localization/scripts/pseudo.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-localization/scripts/pseudo.mjs
- `references/upstream/harness/skills/ga-narrative/kit/story-runtime.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/kit/story-runtime.js
- `references/upstream/harness/skills/ga-narrative/line-sets/builder-sandbox.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/line-sets/builder-sandbox.json
- `references/upstream/harness/skills/ga-narrative/line-sets/card-roguelite.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/line-sets/card-roguelite.json
- `references/upstream/harness/skills/ga-narrative/line-sets/room-management.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/line-sets/room-management.json
- `references/upstream/harness/skills/ga-narrative/probe/text-audit.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/probe/text-audit.mjs
- `references/upstream/harness/skills/ga-narrative/tools/compile-dialogue.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/tools/compile-dialogue.mjs
- `references/upstream/harness/skills/ga-narrative/vendor/inkjs/ink-full.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/vendor/inkjs/ink-full.mjs
- `references/upstream/harness/skills/ga-narrative/vendor/inkjs/ink.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-narrative/vendor/inkjs/ink.js
- `references/upstream/harness/skills/ga-playtest-research/viewer/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/viewer/index.html
- `references/upstream/harness/skills/ga-playtest-research/viewer/serve.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/viewer/serve.mjs
- `references/upstream/harness/skills/ga-playtest-research/viewer/viewer.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/viewer/viewer.css
- `references/upstream/harness/skills/ga-playtest-research/viewer/viewer.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-playtest-research/viewer/viewer.mjs
- `references/upstream/harness/skills/ga-production/content/city-builder.schema.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/city-builder.schema.json
- `references/upstream/harness/skills/ga-production/content/common.schema.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/common.schema.json
- `references/upstream/harness/skills/ga-production/content/generate.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/generate.mjs
- `references/upstream/harness/skills/ga-production/content/management-sim.schema.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/management-sim.schema.json
- `references/upstream/harness/skills/ga-production/content/rpg.schema.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/rpg.schema.json
- `references/upstream/harness/skills/ga-production/content/schema.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/schema.mjs
- `references/upstream/harness/skills/ga-production/content/strategy-4x.schema.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/strategy-4x.schema.json
- `references/upstream/harness/skills/ga-production/content/system-sandbox.schema.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/system-sandbox.schema.json
- `references/upstream/harness/skills/ga-production/content/validate.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/content/validate.mjs
- `references/upstream/harness/skills/ga-production/workflows/_base.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/_base.json
- `references/upstream/harness/skills/ga-production/workflows/action-realtime.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/action-realtime.json
- `references/upstream/harness/skills/ga-production/workflows/branching-story.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/branching-story.json
- `references/upstream/harness/skills/ga-production/workflows/builder-route.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/builder-route.json
- `references/upstream/harness/skills/ga-production/workflows/card-duel.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/card-duel.json
- `references/upstream/harness/skills/ga-production/workflows/city-builder.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/city-builder.json
- `references/upstream/harness/skills/ga-production/workflows/fishing.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/fishing.json
- `references/upstream/harness/skills/ga-production/workflows/investigation.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/investigation.json
- `references/upstream/harness/skills/ga-production/workflows/logic-puzzle.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/logic-puzzle.json
- `references/upstream/harness/skills/ga-production/workflows/management-sim.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/management-sim.json
- `references/upstream/harness/skills/ga-production/workflows/platformer.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/platformer.json
- `references/upstream/harness/skills/ga-production/workflows/roguelite-run.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/roguelite-run.json
- `references/upstream/harness/skills/ga-production/workflows/rpg.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/rpg.json
- `references/upstream/harness/skills/ga-production/workflows/strategy-4x.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/strategy-4x.json
- `references/upstream/harness/skills/ga-production/workflows/system-sandbox.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/system-sandbox.json
- `references/upstream/harness/skills/ga-production/workflows/timing-arcade.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/timing-arcade.json
- `references/upstream/harness/skills/ga-production/workflows/tower-defense.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/tower-defense.json
- `references/upstream/harness/skills/ga-production/workflows/turn-strategy.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-production/workflows/turn-strategy.json
- `references/upstream/harness/skills/ga-roles/roster.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-roles/roster.json
- `references/upstream/harness/skills/ga-ux-flow/kit/canvas-targets.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/canvas-targets.mjs
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/demo.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/demo.css
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/demo.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/demo.mjs
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/i18n/en.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/i18n/en.json
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/i18n/zh-CN.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/i18n/zh-CN.json
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/index.html
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/railway.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/railway.mjs
- `references/upstream/harness/skills/ga-ux-flow/kit/demo/tutorial.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/demo/tutorial.json
- `references/upstream/harness/skills/ga-ux-flow/kit/tutorial.css`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/tutorial.css
- `references/upstream/harness/skills/ga-ux-flow/kit/tutorial.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/game-anything/references/upstream/harness/skills/ga-ux-flow/kit/tutorial.mjs


---

# 저작권 및 이용 약관: game-anything

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

HKUDS/Game-Anything에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2026 Game-Anything contributors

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
