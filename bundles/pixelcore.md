<!-- 스킬 번들: pixelcore | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/SKILL.md -->
---
name: "pixelcore"
description: "픽셀아트: 빛과 그림자, 깊이감, 움직임이 살아 있는 픽셀아트 장면·포스터·반복 루프(GIF·MP4)·2D 게임·캐릭터 애니메이션·게임 UI를 만든다. 스프라이트 시트 없이 함께 담긴 WebGL2 엔진으로 평면·표면·재질·조명·움직임을 조합하고, 말로만 설명하거나 사진·그림·스케치·내 게임 화면을 주어도 된다. '픽셀아트 만들어줘', '레트로 16비트 느낌', '횡스크롤·플랫포머 게임', '걷는 캐릭터 애니메이션', '픽셀 배경화면 루프', '픽셀 메뉴·HUD'처럼 호출어가 없어도 픽셀 그래픽 요청이면 이 스킬을 쓴다. 벡터·3D·실사 그림은 대상이 아니다. 배우는 내용이 규칙이 되는 학습 게임 전체 제작은 game-anything. 호출어: 픽셀아트, /픽셀아트, pixelcore."
metadata:
  added: "2026-12-13"
  display-name: "픽셀아트"
  category: "development"
  language: "ko"
  aliases: "/픽셀아트, @픽셀아트, 픽셀아트, /pixelcore, pixelcore"
  source-repository: "xikhar/pixelcore (codersongpro/pixelcore 포크)"
  source-commit: "d6ed15e496217985402e6ef0f6c37bb6d35d7b42"
  source-license: "MIT"
---

# 픽셀아트 (pixelcore)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=pixelcore#skills)

원 저작물: [xikhar/pixelcore](https://github.com/xikhar/pixelcore) (Copyright (c) 2026 Shikhar, MIT). [codersongpro/pixelcore](https://github.com/codersongpro/pixelcore) 포크의 커밋 `d6ed15e`에 있는 `skills/pixelcore/` 전체(본문, 참고 문서, 엔진, 스크립트, 갤러리)를 [references/upstream/](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/SKILL.md)에 그대로 담고 [LICENSE](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/LICENSE)를 함께 두었다. 이 한국어 본문은 원문 사용법을 요약하고 사용 조건을 덧붙인 것이다.

## 무엇을 하나

픽셀아트를 그려 붙이지 않고 계산해서 만든다. 한 장면을 깊이 평면 여러 겹으로 나누고, 각 평면 위의 물체를 모양·형태(빛 받는 방향)·재질로 정한다. 그 위에 조명(주광, 보조광, 램프, 그림자, 안개, 반사, 광택, 블룸)과 움직임(바람, 물결, 관절)을 얹은 뒤 정해 둔 팔레트로 색을 맞춘다. 그래서 빛과 그림자가 그림에 박혀 있지 않고 장면을 따라 움직인다.

| 결과물 (`--kind`) | 예 |
|---|---|
| still | 포스터, 한 장짜리 장면, 배경 그림 |
| loop, film | 끊김 없이 반복되는 GIF·MP4, 짧은 영상 |
| game | 횡스크롤·플랫포머·탑다운 2D 게임 |
| character | 걷기·대기 동작이 있는 캐릭터 모델 시트 |
| ui | 픽셀 메뉴, 인벤토리, HUD 화면 |

## 지킬 원칙

- 요청자의 설명이 언제나 우선이다. 엔진에는 정해진 소재·색·배치가 없으니 요청에서 정한다.
- 그림 한 칸(아트 픽셀)은 화면 픽셀 하나다. 늘릴 때는 2배, 3배처럼 정수배로만 키운다.
- 큰 덩어리와 빛이 틀린 상태에서 세부를 다듬지 않는다. 정하기 → 덩어리 잡기 → 조명 → 움직임 → 살펴보기 순서를 지킨다.
- 특정 게임·작품의 캐릭터나 그림을 그대로 베끼지 않는다. 참고 그림은 구도·색감·픽셀 크기 같은 성질만 가져온다.

## 준비물

- Node.js 22 이상, Chrome 또는 Chromium. 영상 저장에는 ffmpeg가 필요하다(선택). npm 패키지나 CDN은 쓰지 않는다.
- 아래 명령의 `$S`는 원본 스킬 폴더 `<이 스킬 폴더>/references/upstream`의 절대 경로다.
- 기계마다 처음 한 번 `node $S/scripts/selftest.mjs`로 점검한다. Chrome 경로를 못 찾으면 `CHROME=/경로` 환경 변수를 준다.
- 명령을 실행할 수 없는 채팅 환경에서는 아래 4번 기획서(DECISIONS.md)와 팔레트·구성안까지만 만든다. 이때 결과에 "엔진으로 렌더링·검증하지 않음"이라고 밝힌다.

## 진행 순서

전체 절차와 명령은 [원문 본문](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/SKILL.md)을 따른다. 참고 문서는 결과물 종류에 맞는 것만 `node $S/scripts/ref.mjs --route <kind>`로 뽑아 읽는다.

1. **시간 재기**: `node $S/scripts/round.mjs --start --budget 45 --kind still`. 결과물 종류별로 읽을 문서를 알려 준다.
2. **새 작업 만들기**: `node $S/scripts/new-project.mjs my-work --kind still --size 480x270` (크기·비율은 자유). 이어서 `cd my-work`, 출력된 포트로 `export PX_PORT=<포트>`, `node $S/scripts/serve.mjs --port $PX_PORT --detach`를 실행한다.
3. **입력 나누기**: 말·사진·그림·스케치·내 게임 화면·영상이 각각 무엇의 기준인지 정한다. 그림이 있으면 `refkit.mjs plan`으로 `plan.json` 초안을 만든다.
4. **기획서**: 코드 전에 `DECISIONS.md`의 FRAME, PLANES, SHAPES, FORMS, MATERIALS, LIGHT, MOTION, PALETTE, FORMAT 줄을 숫자로 채운다. 비슷한 요청 아무 데나 쓸 수 있는 기획이면 이 소재만의 재질·색·움직임 쪽으로 다시 민다.
5. **첫 화면과 점검 띠**: 계획을 조명된 첫 화면으로 띄운다. `shot.mjs`의 `albedo`, `normal`, `light`, `occluder` 보기로 덩어리·명암 순서·주광 방향을 확인한다.
6. **형태와 재질**(큰 영역부터) → **조명은 한 번에 하나씩**(주광 → 보조광 → 램프 → 그림자 → 공기 → 반사 → 블룸 → 팔레트) → **움직임**(평면마다 하나 이상, 바람은 하나).
7. **살펴보기 반복**: 2~3번 고칠 때마다 `node $S/scripts/round.mjs`를 실행한다. 가장 큰 차이 세 가지를 `--note "문제 -> 고칠 것"`으로 적고, `CAPTURE NOW`가 나올 때까지 반복한다.
8. **저장과 전달**: `shot.mjs`(PNG)나 `record.mjs`(MP4·GIF)로 한 번 저장한다. 필요하면 `build-single.mjs`로 HTML 파일 하나를 만든다. `round.mjs --handover`가 출력한 줄을 맨 앞에 두고, 만든 것, 중요한 수치, 부족한 점, 확인하지 못한 점을 솔직하게 적는다.

## 자주 여는 참고 문서

| 필요할 때 | 문서 |
|---|---|
| 그림·말을 평면·덩어리로 옮기기 | [translate.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/translate.md) · [primitives.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/primitives.md) |
| 표면·재질·무늬 | [surfaces.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/surfaces.md) |
| 조명과 그림자 | [light.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/light.md) |
| 움직임·루프 | [motion.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/motion.md) · [life.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/life.md) |
| 사람·동물 캐릭터 | [characters.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/characters.md) |
| 결과물 형식(포스터·루프·게임·UI) | [formats.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/formats.md) |
| 점검 기준 | [checks.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/checks.md) |
| 작업 절차와 시간 배분 | [process.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/process.md) |

## 출력

- 진행 중: 지금 단계, 채운 기획서 줄, 다음 명령 하나
- 전달 시: 결과 파일(PNG·GIF·MP4·HTML) 경로, `--handover` 줄, 크기·팔레트 색 수·루프 길이 같은 수치, 부족한 점과 검증하지 못한 점

## 사용 예시와 연결 스킬

> 비 오는 밤 골목 포장마차를 320x180 픽셀아트 루프로 만들어줘. 간판 불빛이 젖은 바닥에 비치고 김이 올라오게, 6초 반복 GIF로.

> 내가 만든 횡스크롤 게임 캡처를 줄게. 같은 픽셀 크기와 팔레트로 숲 스테이지 배경 3겹과 걷는 주인공을 만들어줘.

- `game-anything` — 픽셀 그래픽을 넘어 배우는 내용이 규칙이 되는 학습 게임 전체를 기획·검증할 때
- `ui-ux-design` — 게임 메뉴·HUD의 화면 흐름과 조작 순서를 먼저 정할 때


---

## 🧩 원본 하위 스킬·자료 (링크)

`references/upstream/`의 원본 파일 257개는 번들에 넣지 않고 링크로 둡니다. 본문의 단계 표에서 필요한 문서만 열어 읽습니다. Claude에 zip으로 설치했다면 파일이 이미 들어 있습니다.

- `references/upstream/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/SKILL.md
- `references/upstream/assets/starter/DECISIONS.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/starter/DECISIONS.md
- `references/upstream/references/characters.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/characters.md
- `references/upstream/references/checks.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/checks.md
- `references/upstream/references/formats.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/formats.md
- `references/upstream/references/framework.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/framework.md
- `references/upstream/references/gallery.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/gallery.md
- `references/upstream/references/life.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/life.md
- `references/upstream/references/light.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/light.md
- `references/upstream/references/motion.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/motion.md
- `references/upstream/references/primitives.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/primitives.md
- `references/upstream/references/process.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/process.md
- `references/upstream/references/references.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/references.md
- `references/upstream/references/scenes.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/scenes.md
- `references/upstream/references/sound.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/sound.md
- `references/upstream/references/style.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/style.md
- `references/upstream/references/surfaces.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/surfaces.md
- `references/upstream/references/translate.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/references/translate.md
- `references/upstream/LICENSE`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/LICENSE
- `references/upstream/assets/engine/anim/actors.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/actors.js
- `references/upstream/assets/engine/anim/body.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/body.js
- `references/upstream/assets/engine/anim/bodyplan.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/bodyplan.js
- `references/upstream/assets/engine/anim/chain.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/chain.js
- `references/upstream/assets/engine/anim/cloth.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/cloth.js
- `references/upstream/assets/engine/anim/creature.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/creature.js
- `references/upstream/assets/engine/anim/figure.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/figure.js
- `references/upstream/assets/engine/anim/flight.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/flight.js
- `references/upstream/assets/engine/anim/gait.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/gait.js
- `references/upstream/assets/engine/anim/gloss.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/gloss.js
- `references/upstream/assets/engine/anim/ik.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/ik.js
- `references/upstream/assets/engine/anim/index.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/index.js
- `references/upstream/assets/engine/anim/keys.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/keys.js
- `references/upstream/assets/engine/anim/motion.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/motion.js
- `references/upstream/assets/engine/anim/plan.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/plan.js
- `references/upstream/assets/engine/anim/readable.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/readable.js
- `references/upstream/assets/engine/anim/rig.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/rig.js
- `references/upstream/assets/engine/anim/shadow.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/shadow.js
- `references/upstream/assets/engine/anim/sheet.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/sheet.js
- `references/upstream/assets/engine/anim/spring.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/spring.js
- `references/upstream/assets/engine/anim/states.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/states.js
- `references/upstream/assets/engine/anim/tiny.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/anim/tiny.js
- `references/upstream/assets/engine/app/app.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/app/app.js
- `references/upstream/assets/engine/app/debug.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/app/debug.js
- `references/upstream/assets/engine/app/feel.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/app/feel.js
- `references/upstream/assets/engine/app/headless.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/app/headless.js
- `references/upstream/assets/engine/app/store.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/app/store.js
- `references/upstream/assets/engine/audio/audio.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/audio.js
- `references/upstream/assets/engine/audio/looper.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/looper.js
- `references/upstream/assets/engine/audio/mix.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/mix.js
- `references/upstream/assets/engine/audio/offline.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/offline.js
- `references/upstream/assets/engine/audio/score.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/score.js
- `references/upstream/assets/engine/audio/sequencer.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/sequencer.js
- `references/upstream/assets/engine/audio/stream.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/stream.js
- `references/upstream/assets/engine/audio/synth.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/audio/synth.js
- `references/upstream/assets/engine/core/events.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/events.js
- `references/upstream/assets/engine/core/input.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/input.js
- `references/upstream/assets/engine/core/loop.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/loop.js
- `references/upstream/assets/engine/core/math.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/math.js
- `references/upstream/assets/engine/core/period.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/period.js
- `references/upstream/assets/engine/core/rng.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/rng.js
- `references/upstream/assets/engine/core/scale.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/core/scale.js
- `references/upstream/assets/engine/fxkit/cells.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/fxkit/cells.js
- `references/upstream/assets/engine/fxkit/collide.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/fxkit/collide.js
- `references/upstream/assets/engine/fxkit/emitters.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/fxkit/emitters.js
- `references/upstream/assets/engine/fxkit/plane.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/fxkit/plane.js
- `references/upstream/assets/engine/fxkit/water.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/fxkit/water.js
- `references/upstream/assets/engine/gfx/arealight.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/arealight.js
- `references/upstream/assets/engine/gfx/batch.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/batch.js
- `references/upstream/assets/engine/gfx/depth.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/depth.js
- `references/upstream/assets/engine/gfx/gl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/gl.js
- `references/upstream/assets/engine/gfx/governor.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/governor.js
- `references/upstream/assets/engine/gfx/lightenv.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/lightenv.js
- `references/upstream/assets/engine/gfx/material.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/material.js
- `references/upstream/assets/engine/gfx/palette.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/palette.js
- `references/upstream/assets/engine/gfx/passes/bloom.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/bloom.js
- `references/upstream/assets/engine/gfx/passes/composite.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/composite.js
- `references/upstream/assets/engine/gfx/passes/extract.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/extract.js
- `references/upstream/assets/engine/gfx/passes/fx.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/fx.js
- `references/upstream/assets/engine/gfx/passes/gbuffer.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/gbuffer.js
- `references/upstream/assets/engine/gfx/passes/gi-glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/gi-glsl.js
- `references/upstream/assets/engine/gfx/passes/gi-sky.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/gi-sky.js
- `references/upstream/assets/engine/gfx/passes/gi.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/gi.js
- `references/upstream/assets/engine/gfx/passes/lut.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/lut.js
- `references/upstream/assets/engine/gfx/passes/present.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/present.js
- `references/upstream/assets/engine/gfx/passes/shafts.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/shafts.js
- `references/upstream/assets/engine/gfx/passes/sun.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/sun.js
- `references/upstream/assets/engine/gfx/passes/uipass.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/passes/uipass.js
- `references/upstream/assets/engine/gfx/pixelbuf.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/pixelbuf.js
- `references/upstream/assets/engine/gfx/reflect.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/reflect.js
- `references/upstream/assets/engine/gfx/renderer.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/renderer.js
- `references/upstream/assets/engine/gfx/shade.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shade.js
- `references/upstream/assets/engine/gfx/shaders/batch.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/batch.glsl.js
- `references/upstream/assets/engine/gfx/shaders/common.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/common.glsl.js
- `references/upstream/assets/engine/gfx/shaders/composite.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/composite.glsl.js
- `references/upstream/assets/engine/gfx/shaders/extract.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/extract.glsl.js
- `references/upstream/assets/engine/gfx/shaders/fx.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/fx.glsl.js
- `references/upstream/assets/engine/gfx/shaders/gbuffer.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/gbuffer.glsl.js
- `references/upstream/assets/engine/gfx/shaders/lut.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/lut.glsl.js
- `references/upstream/assets/engine/gfx/shaders/ui.glsl.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/gfx/shaders/ui.glsl.js
- `references/upstream/assets/engine/live/ambience.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/ambience.js
- `references/upstream/assets/engine/live/bridge.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/bridge.js
- `references/upstream/assets/engine/live/core.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/core.js
- `references/upstream/assets/engine/live/critters.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/critters.js
- `references/upstream/assets/engine/live/field.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/field.js
- `references/upstream/assets/engine/live/foliage.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/foliage.js
- `references/upstream/assets/engine/live/hang.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/hang.js
- `references/upstream/assets/engine/live/lamps.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/lamps.js
- `references/upstream/assets/engine/live/life.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/life.js
- `references/upstream/assets/engine/live/movers.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/movers.js
- `references/upstream/assets/engine/live/painted.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/painted.js
- `references/upstream/assets/engine/live/rides.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/live/rides.js
- `references/upstream/assets/engine/paint/air.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/air.js
- `references/upstream/assets/engine/paint/backdrop.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/backdrop.js
- `references/upstream/assets/engine/paint/build.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/build.js
- `references/upstream/assets/engine/paint/calm.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/calm.js
- `references/upstream/assets/engine/paint/cliff.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/cliff.js
- `references/upstream/assets/engine/paint/clock.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/clock.js
- `references/upstream/assets/engine/paint/compose-field.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/compose-field.js
- `references/upstream/assets/engine/paint/compose-recipe.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/compose-recipe.js
- `references/upstream/assets/engine/paint/dither.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/dither.js
- `references/upstream/assets/engine/paint/emissive.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/emissive.js
- `references/upstream/assets/engine/paint/form-frame.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/form-frame.js
- `references/upstream/assets/engine/paint/form-likeness.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/form-likeness.js
- `references/upstream/assets/engine/paint/form-material.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/form-material.js
- `references/upstream/assets/engine/paint/form-shape.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/form-shape.js
- `references/upstream/assets/engine/paint/form-surface.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/form-surface.js
- `references/upstream/assets/engine/paint/frame.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/frame.js
- `references/upstream/assets/engine/paint/hang.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/hang.js
- `references/upstream/assets/engine/paint/heap.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/heap.js
- `references/upstream/assets/engine/paint/heapfloor.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/heapfloor.js
- `references/upstream/assets/engine/paint/index.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/index.js
- `references/upstream/assets/engine/paint/ink.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/ink.js
- `references/upstream/assets/engine/paint/noise.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/noise.js
- `references/upstream/assets/engine/paint/pattern.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/pattern.js
- `references/upstream/assets/engine/paint/plate.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/plate.js
- `references/upstream/assets/engine/paint/prop.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/prop.js
- `references/upstream/assets/engine/paint/rimbake.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/rimbake.js
- `references/upstream/assets/engine/paint/room.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/room.js
- `references/upstream/assets/engine/paint/scatter.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/scatter.js
- `references/upstream/assets/engine/paint/shape.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/shape.js
- `references/upstream/assets/engine/paint/surface.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/surface.js
- `references/upstream/assets/engine/paint/tone.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/tone.js
- `references/upstream/assets/engine/paint/tree.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/tree.js
- `references/upstream/assets/engine/paint/water.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/paint/water.js
- `references/upstream/assets/engine/phys/heightfield.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/heightfield.js
- `references/upstream/assets/engine/phys/mover.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/mover.js
- `references/upstream/assets/engine/phys/particles.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/particles.js
- `references/upstream/assets/engine/phys/pilot.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/pilot.js
- `references/upstream/assets/engine/phys/platformer.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/platformer.js
- `references/upstream/assets/engine/phys/ride.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/ride.js
- `references/upstream/assets/engine/phys/tilemap.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/tilemap.js
- `references/upstream/assets/engine/phys/triggers.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/triggers.js
- `references/upstream/assets/engine/phys/verlet.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/phys/verlet.js
- `references/upstream/assets/engine/pixelcore.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/pixelcore.js
- `references/upstream/assets/engine/ui/font.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/ui/font.js
- `references/upstream/assets/engine/ui/ui.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/ui/ui.js
- `references/upstream/assets/engine/ui/uimock.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/ui/uimock.js
- `references/upstream/assets/engine/world/bake.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/bake.js
- `references/upstream/assets/engine/world/blockout.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/blockout.js
- `references/upstream/assets/engine/world/camera.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/camera.js
- `references/upstream/assets/engine/world/entity.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/entity.js
- `references/upstream/assets/engine/world/grid.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/grid.js
- `references/upstream/assets/engine/world/lanes.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/lanes.js
- `references/upstream/assets/engine/world/registry.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/registry.js
- `references/upstream/assets/engine/world/stack.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/engine/world/stack.js
- `references/upstream/assets/gallery/generated/autumn-market-dusk.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/autumn-market-dusk.png
- `references/upstream/assets/gallery/generated/autumn-market-dusk@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/autumn-market-dusk%402x.png
- `references/upstream/assets/gallery/generated/creature-turnaround-sheet.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/creature-turnaround-sheet.png
- `references/upstream/assets/gallery/generated/creature-turnaround-sheet@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/creature-turnaround-sheet%402x.png
- `references/upstream/assets/gallery/generated/desert-courtyard-late-sun.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/desert-courtyard-late-sun.png
- `references/upstream/assets/gallery/generated/desert-courtyard-late-sun@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/desert-courtyard-late-sun%402x.png
- `references/upstream/assets/gallery/generated/hangar-ship-floodlights.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/hangar-ship-floodlights.png
- `references/upstream/assets/gallery/generated/hangar-ship-floodlights@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/hangar-ship-floodlights%402x.png
- `references/upstream/assets/gallery/generated/inventory-screen-ui-original.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/inventory-screen-ui-original.png
- `references/upstream/assets/gallery/generated/inventory-screen-ui.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/inventory-screen-ui.png
- `references/upstream/assets/gallery/generated/inventory-screen-ui@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/inventory-screen-ui%402x.png
- `references/upstream/assets/gallery/generated/isometric-floating-teahouse.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/isometric-floating-teahouse.png
- `references/upstream/assets/gallery/generated/isometric-floating-teahouse@3x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/isometric-floating-teahouse%403x.png
- `references/upstream/assets/gallery/generated/kitchen-dawn-window-light.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/kitchen-dawn-window-light.png
- `references/upstream/assets/gallery/generated/kitchen-dawn-window-light@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/kitchen-dawn-window-light%402x.png
- `references/upstream/assets/gallery/generated/rain-neon-night-street.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/rain-neon-night-street.png
- `references/upstream/assets/gallery/generated/rain-neon-night-street@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/rain-neon-night-street%402x.png
- `references/upstream/assets/gallery/generated/snowy-dome-interior.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/snowy-dome-interior.png
- `references/upstream/assets/gallery/generated/snowy-dome-interior@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/snowy-dome-interior%402x.png
- `references/upstream/assets/gallery/generated/storm-lighthouse-poster.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/storm-lighthouse-poster.png
- `references/upstream/assets/gallery/generated/storm-lighthouse-poster@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/storm-lighthouse-poster%402x.png
- `references/upstream/assets/gallery/generated/underwater-station-floodlights.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/underwater-station-floodlights.png
- `references/upstream/assets/gallery/generated/underwater-station-floodlights@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/underwater-station-floodlights%402x.png
- `references/upstream/assets/gallery/generated/windowsill-still-life.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/windowsill-still-life.png
- `references/upstream/assets/gallery/generated/windowsill-still-life@3x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/generated/windowsill-still-life%403x.png
- `references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk-loop.gif`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk-loop.gif
- `references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk-loop.mp4`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk-loop.mp4
- `references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk.png
- `references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/clocktower-interior-dusk%402x.png
- `references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon-loop.gif`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon-loop.gif
- `references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon-loop.mp4`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon-loop.mp4
- `references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon.png
- `references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/made-with-engine/glasshouse-afternoon%402x.png
- `references/upstream/assets/gallery/source/arena-creature-emitter.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/arena-creature-emitter.png
- `references/upstream/assets/gallery/source/arena-creature-emitter@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/arena-creature-emitter%402x.png
- `references/upstream/assets/gallery/source/cave-haze-hanging-lantern.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/cave-haze-hanging-lantern.png
- `references/upstream/assets/gallery/source/cave-haze-hanging-lantern@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/cave-haze-hanging-lantern%402x.png
- `references/upstream/assets/gallery/source/cave-village-warm-windows.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/cave-village-warm-windows.png
- `references/upstream/assets/gallery/source/cave-village-warm-windows@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/cave-village-warm-windows%402x.png
- `references/upstream/assets/gallery/source/creature-closeup.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/creature-closeup.png
- `references/upstream/assets/gallery/source/creature-closeup@4x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/creature-closeup%404x.png
- `references/upstream/assets/gallery/source/dark-cave-single-warm-light.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/dark-cave-single-warm-light.png
- `references/upstream/assets/gallery/source/dark-cave-single-warm-light@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/dark-cave-single-warm-light%402x.png
- `references/upstream/assets/gallery/source/daylight-fog-layers.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/daylight-fog-layers.png
- `references/upstream/assets/gallery/source/daylight-fog-layers@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/daylight-fog-layers%402x.png
- `references/upstream/assets/gallery/source/render-passes-sheet.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/render-passes-sheet.png
- `references/upstream/assets/gallery/source/ui-menu-over-scene.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/ui-menu-over-scene.png
- `references/upstream/assets/gallery/source/ui-menu-over-scene@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/ui-menu-over-scene%402x.png
- `references/upstream/assets/gallery/source/vertical-shaft-light-column.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/vertical-shaft-light-column.png
- `references/upstream/assets/gallery/source/vertical-shaft-light-column@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/vertical-shaft-light-column%402x.png
- `references/upstream/assets/gallery/source/warm-interior-lamplight.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/warm-interior-lamplight.png
- `references/upstream/assets/gallery/source/warm-interior-lamplight@2x.png`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/gallery/source/warm-interior-lamplight%402x.png
- `references/upstream/assets/pages/character.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/pages/character.js
- `references/upstream/assets/pages/game.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/pages/game.js
- `references/upstream/assets/pages/loop.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/pages/loop.js
- `references/upstream/assets/pages/still.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/pages/still.js
- `references/upstream/assets/pages/ui.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/pages/ui.js
- `references/upstream/assets/starter/index.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/starter/index.html
- `references/upstream/assets/starter/main.js`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/assets/starter/main.js
- `references/upstream/scripts/build-single.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/build-single.mjs
- `references/upstream/scripts/harness.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/harness.mjs
- `references/upstream/scripts/lib/busy.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/busy.mjs
- `references/upstream/scripts/lib/cam.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/cam.mjs
- `references/upstream/scripts/lib/cli.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/cli.mjs
- `references/upstream/scripts/lib/clock.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/clock.mjs
- `references/upstream/scripts/lib/coverage.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/coverage.mjs
- `references/upstream/scripts/lib/ffmpeg.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/ffmpeg.mjs
- `references/upstream/scripts/lib/frame.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/frame.mjs
- `references/upstream/scripts/lib/grid.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/grid.mjs
- `references/upstream/scripts/lib/image.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/image.mjs
- `references/upstream/scripts/lib/kind.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/kind.mjs
- `references/upstream/scripts/lib/measure.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/measure.mjs
- `references/upstream/scripts/lib/plan.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/plan.mjs
- `references/upstream/scripts/lib/png.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/png.mjs
- `references/upstream/scripts/lib/px.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/px.mjs
- `references/upstream/scripts/lib/quant.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/quant.mjs
- `references/upstream/scripts/lib/region.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/region.mjs
- `references/upstream/scripts/lib/routes.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/lib/routes.mjs
- `references/upstream/scripts/look.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/look.mjs
- `references/upstream/scripts/new-project.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/new-project.mjs
- `references/upstream/scripts/node-run.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/node-run.mjs
- `references/upstream/scripts/record.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/record.mjs
- `references/upstream/scripts/ref.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/ref.mjs
- `references/upstream/scripts/refkit.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/refkit.mjs
- `references/upstream/scripts/rigid.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/rigid.mjs
- `references/upstream/scripts/round.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/round.mjs
- `references/upstream/scripts/selftest/fixture.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/selftest/fixture.html
- `references/upstream/scripts/selftest/steps.json`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/selftest/steps.json
- `references/upstream/scripts/selftest/webgl2.html`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/selftest/webgl2.html
- `references/upstream/scripts/selftest.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/selftest.mjs
- `references/upstream/scripts/serve.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/serve.mjs
- `references/upstream/scripts/shot.mjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/pixelcore/references/upstream/scripts/shot.mjs


---

# 저작권 및 이용 약관: pixelcore

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

xikhar/pixelcore (Shikhar)에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2026 Shikhar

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
