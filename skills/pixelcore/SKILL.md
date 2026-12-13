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

원 저작물: [xikhar/pixelcore](https://github.com/xikhar/pixelcore) (Copyright (c) 2026 Shikhar, MIT). [codersongpro/pixelcore](https://github.com/codersongpro/pixelcore) 포크의 커밋 `d6ed15e`에 있는 `skills/pixelcore/` 전체(본문, 참고 문서, 엔진, 스크립트, 갤러리)를 [references/upstream/](references/upstream/SKILL.md)에 그대로 담고 [LICENSE](references/upstream/LICENSE)를 함께 두었다. 이 한국어 본문은 원문 사용법을 요약하고 사용 조건을 덧붙인 것이다.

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

전체 절차와 명령은 [원문 본문](references/upstream/SKILL.md)을 따른다. 참고 문서는 결과물 종류에 맞는 것만 `node $S/scripts/ref.mjs --route <kind>`로 뽑아 읽는다.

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
| 그림·말을 평면·덩어리로 옮기기 | [translate.md](references/upstream/references/translate.md) · [primitives.md](references/upstream/references/primitives.md) |
| 표면·재질·무늬 | [surfaces.md](references/upstream/references/surfaces.md) |
| 조명과 그림자 | [light.md](references/upstream/references/light.md) |
| 움직임·루프 | [motion.md](references/upstream/references/motion.md) · [life.md](references/upstream/references/life.md) |
| 사람·동물 캐릭터 | [characters.md](references/upstream/references/characters.md) |
| 결과물 형식(포스터·루프·게임·UI) | [formats.md](references/upstream/references/formats.md) |
| 점검 기준 | [checks.md](references/upstream/references/checks.md) |
| 작업 절차와 시간 배분 | [process.md](references/upstream/references/process.md) |

## 출력

- 진행 중: 지금 단계, 채운 기획서 줄, 다음 명령 하나
- 전달 시: 결과 파일(PNG·GIF·MP4·HTML) 경로, `--handover` 줄, 크기·팔레트 색 수·루프 길이 같은 수치, 부족한 점과 검증하지 못한 점

## 사용 예시와 연결 스킬

> 비 오는 밤 골목 포장마차를 320x180 픽셀아트 루프로 만들어줘. 간판 불빛이 젖은 바닥에 비치고 김이 올라오게, 6초 반복 GIF로.

> 내가 만든 횡스크롤 게임 캡처를 줄게. 같은 픽셀 크기와 팔레트로 숲 스테이지 배경 3겹과 걷는 주인공을 만들어줘.

- `game-anything` — 픽셀 그래픽을 넘어 배우는 내용이 규칙이 되는 학습 게임 전체를 기획·검증할 때
- `ui-ux-design` — 게임 메뉴·HUD의 화면 흐름과 조작 순서를 먼저 정할 때
