<!-- 스킬 번들: cartoon-shorts | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/SKILL.md -->
---
name: "cartoon-shorts"
description: "만화쇼츠: 어떤 주제든(수업 개념, 역사·실화, 전설, '만약에' 이야기, 학교·행사·앱 홍보, AI·기술 해설) 60~90초 세로 손그림 만화 쇼츠로 만든다. 이야기 아이디어 → 대본·제목 → 인물·무대 디자인 시트 → 샷 리스트를 단계마다 승인받고, 클로드 코드에서는 파이썬·ffmpeg로 1080x1920 영상까지 렌더한다. 그림은 코드로 직접 그리거나, 그림 AI로 장면을 그려 받아 움직임만 코드로 입힌다. '만화 쇼츠 만들어줘', '이 개념을 애니메이션 쇼츠로', '유튜브 쇼츠 대본과 영상', '손그림 애니 영상'처럼 호출어가 없어도 짧은 만화 영상 제작 요청이면 이 스킬을 쓴다. 슬라이드는 songpro-slide, 게임은 game-anything. 호출어: 만화쇼츠, /만화쇼츠, 만화 쇼츠."
metadata:
  added: "2026-12-13"
  display-name: "만화쇼츠"
  category: "docs"
  language: "ko"
  aliases: "/만화쇼츠, @만화쇼츠, 만화쇼츠, 만화 쇼츠, /cartoon-shorts"
---

# 만화쇼츠

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=cartoon-shorts#skills)

참고한 공개 자료: @treyscalez가 X에 무료로 공개한 만화 쇼츠 프롬프트([원문](https://x.com/treyscalez/status/2126041304421323256))와 이를 정리한 AI TREND의 [만화 쇼츠 안내](https://aitrend-library.pages.dev/g/claude-cartoon-shorts/)(2026-12-04 기준). 이 스킬은 두 자료의 문장을 옮기지 않았다. 방법만 참고해 어떤 주제에도 쓸 수 있게 새로 썼고, 그림체 프리셋과 렌더 도구(`scripts/shorts_kit.py`)를 더했다.

## 무엇을 하나

주제 하나를 받아 "가장 이상하거나 결정적인 순간"에서 시작하는 짧은 이야기로 바꾼다. 그 이야기를 계속 움직이는 세로 만화 영상으로 만든다. 정보를 나열하는 영상이 아니라, 인물이 연기하고 소품이 보이며 카메라가 쉬지 않는 영상이다.

## 먼저 정할 것 (한 번에 묻기)

아래를 한 메시지로 묻는다. 항목마다 추천값을 붙여서, 사용자가 "추천대로"라고만 답해도 진행되게 한다.

1. **주제 또는 이야기**: 정해진 이야기가 없으면 주제만 받아 이야기 후보 5개를 제안한다. 후보 유형은 [이야기 만들기](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/story-and-shots.md) 참고.
2. **길이**: 기본 60~90초. 처음이면 10초 시험 장면을 권한다.
3. **목소리**: 직접 녹음한 내레이션 파일 / 녹음할 대본만 받기 / 목소리 없이 자막만.
4. **그림 만드는 방법**: A 코드로 직접 그리기(기본, 클로드 코드) / B 그림 AI로 장면을 그려 받아 움직임만 코드로 / C 채팅에서 기획·프롬프트까지만.
5. **그림체**: [그림체 프리셋](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/styles.md)에서 주제·대상에 맞는 하나를 추천한다. 기본은 `손그림 잉크`.

효과음 묶음, 참고 장면, 대상(초등학생·교사·일반)은 있으면 받는다. 인물·시대·무대·색은 이야기에 맞게 직접 정한다. 참고 그림을 받으면 그리기 전에 원래 크기와 확대 모두로 자세히 본다.

## 진행 순서와 승인 지점

단계마다 결과를 보여 주고 승인을 받은 뒤 넘어간다. 승인 없이 렌더하지 않는다.

| 단계 | 할 일 | 보여 줄 것 | 참고 |
|---|---|---|---|
| 1 대본 | 결정적 순간을 현재형 한 줄로 시작한다 → 누구인지·무엇을 원했는지 → 전환 → 반전 → 핵심을 꽂는 마지막 한 줄. 한국어 기준 초당 약 4~5음절, 60초는 약 250~300자 | 대본, 제목 후보 3개, 확인하지 못한 사실 목록 | [대본 공식](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/story-and-shots.md) |
| 2 디자인 시트 | 인물마다 실루엣 하나와 특징 하나, 주인공 표정 5개 이상, 무대, 고정 색 조합 4~5색 | 인물·무대 시트 그림 한 장(또는 표) | [그림체](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/styles.md) |
| 3 샷 리스트 | 대본을 절로 나누고 절마다 샷 하나: 누가·무엇이, 표정, 몸동작, 카메라 | 샷 표와 샷마다 정지 장면을 모은 미리 보기 시트 | [샷 규칙](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/story-and-shots.md) |
| 4 렌더 | 모드 A: 코드로 그린 프레임 / 모드 B: 그림 파일 + 카메라. `plan.json`을 쓰고 `shorts_kit.py render` | 영상 파일, 계획보다 약하게 나온 점 | [렌더](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/render.md) |
| 5 올리기 | 제목·설명·해시태그, 썸네일 장면 추천 | 업로드용 문안 | [올리기](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/render.md) |

모드 C(채팅)는 1~3단계와 [그림 AI 프롬프트](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/image-prompts.md), 편집 지시문까지만 만든다. 결과에 "영상은 렌더하지 않음"이라고 밝힌다.

### 그림 AI로 만들 때: 3단계로 시작하기 (모드 B)

그림을 더 곱게 만들고 싶으면 아래 세 단계를 같은 대화에서 이어 간다. 사용자가 단계를 건너뛰어 그림 폴더부터 주면 1단계 승인 항목(대본·샷 리스트)이 있는지 먼저 확인한다.

| 단계 | 사용자가 할 일 | 내가 할 일 |
|---|---|---|
| STEP 1 기획 | 이야기·길이·목소리를 정하고 단계마다 승인 | 위 표의 1~3단계(대본·제목 → 디자인 시트 → 샷 리스트) |
| STEP 2 그림 | 그림 AI로 장면을 한 장씩 그려 한 폴더에 모음 | 샷마다 [그림 AI 프롬프트](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/image-prompts.md) 작성, 기준 그림 → 나머지 장면 → 표정·자세 변형 순서 안내 |
| STEP 3 보완 문장 | 그림 폴더 위치와 보완 문장([그림 AI 프롬프트](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/image-prompts.md)의 STEP 3)을 보냄 | 그림은 다시 그리지 않고 움직임만 코드로: 인물 오려 내기·시차·숨쉬기·표정 바꾸기·흔들림·연기·전환·자막 |

STEP 3을 받으면 "모든 그림을 코드로 그린다"는 모드 A 원칙은 이번 영상에 쓰지 않는다고 한 줄로 밝힌다. 그림 파일 이름·장 수가 샷 리스트와 맞는지 먼저 대조하고, 빠진 장면은 렌더 전에 알린다.

## 지킬 원칙

- **오리지널만**: 이야기마다 새 인물과 무대를 디자인한다. 기존 채널·애니·게임 캐릭터를 베끼지 않고, 살아 있는 실제 인물은 그리지 않는다. 역사 인물은 캐리커처로 그려도 되며, 그렸다고 결과에 밝힌다.
- **사실 확인**: 실화·과학·역사 내용은 사실을 확인하고, 확인하지 못한 것을 따로 적는다. 수업용이면 교육과정 용어와 맞는지 본다.
- **글자 대신 그림**: 대본에 나오는 명사(돈, 편지, 도구, 동물, 실험 기구)는 화면에 그림으로 보여 준다. 화면 속 글씨에 설명을 맡기지 않는다.
- **늘 움직이게**: 그림은 약 2~2.5초마다 바뀌고, 1초마다 새 움직임이 시작되며, 카메라는 멈추지 않는다. 딱 끊는 컷 대신 짧은 줌·흐림 전환을 쓴다.
- **자막은 읽히게**: 화면 아래 가운데, 한 번에 1~3단어(한국어는 2~8자 덩어리), 말하는 시간에 맞춘다. 얼굴과 손을 가리지 않는다.
- **개인정보**: 학생 얼굴 사진, 실명, 목소리를 넣지 않는다. 학교 홍보는 학교 공개 범위를 확인하라고 안내한다.

## 준비물 (모드 A·B)

- 클로드 코드(Pro 이상) 같은 명령 실행 환경, Python 3.10+, `pip install pillow numpy`, ffmpeg.
- 점검: `python3 scripts/shorts_kit.py check` (ffmpeg, 한글 글꼴). 예시: `python3 scripts/shorts_kit.py demo demo-out`.
- 없는 프로그램은 설치 전에 무엇을 왜 설치하는지 한 줄로 알린다. 맥 `brew install ffmpeg`, 윈도우 `winget install Gyan.FFmpeg`.

## 출력

- 단계 1~3: 대본(시간 표시), 제목 3개, 디자인 시트, 샷 표, 미리 보기 시트, 미확인 사실 목록
- 단계 4: `output.mp4`(1080x1920, 30fps) 경로, 길이, 샷 수, 렌더 시간, 계획보다 약한 부분을 솔직하게 적은 목록
- 모드 C: 위 1~3단계 + 장면별 그림 AI 프롬프트 + 편집 앱(캡컷 등)에서 따라 할 움직임·자막 지시문

## 사용 예시와 연결 스킬

> 초등 4학년 과학 '물의 상태 변화'를 60초 만화 쇼츠로 만들어줘. 목소리 없이 자막만, 그림체는 아이들이 좋아할 걸로 추천해 줘.

> 우리 동네 빵집이 50년 동안 문을 연 이야기를 90초 손그림 만화로 만들고 싶어. 내레이션은 내가 녹음할 테니 대본부터 써 줘.

- `expert-mode` — 실화·과학 내용이 사실과 맞는지 원자료로 확인할 때
- `songpro-munche` — 대본과 유튜브 설명 문안을 대상에 맞는 문체로 다듬을 때


---

<!-- 참고 파일: references/image-prompts.md -->
## 📎 참고 파일: `references/image-prompts.md`

# 그림 AI 프롬프트 (모드 B)

그림 AI(제미나이, 힉스필드, ChatGPT 이미지 등)로 장면을 한 장씩 그린다. 장면 그림은 같은 인물이 같은 얼굴로 나와야 하므로 순서가 중요하다.

## 그리는 순서

1. **기준 그림 1장**: 주인공 얼굴이 크게 나오는 클로즈업을 먼저 뽑는다. 마음에 들 때까지 이것만 다시 뽑는다.
2. **나머지 장면**: 기준 그림을 참고 그림으로 올리고 그린다. 인물 설명 문장은 매번 글자 하나 바꾸지 않고 똑같이 넣는다.
3. **표정·자세만 바뀐 그림**: 바꿀 장면 그림을 참고 그림으로 올리고 아래 `[EDITS]` 틀을 쓴다.
4. 파일 이름은 샷 번호로 맞춘다: `s01_station.png`, `s01b_shocked.png`.

그림 AI는 영어를 더 잘 따른다. 빈칸 내용을 한국어로 정한 뒤 영어로 바꿔 넣는다. `[STYLE]` 줄은 [그림체 프리셋](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/styles.md)의 "그림 AI 문장"을 그대로 쓰고 장면마다 바꾸지 않는다.

## 장면 틀

```text
[SUBJECT] <who: age, face, hair, clothes, expression — the same sentence every time for the same character>
[SETTING] <place, era, weather, time of day>
[COMPOSITION] Vertical 9:16 <close-up | medium shot | wide shot>, <where the character stands>. Keep the bottom fifth of the frame quiet for captions.
[LIGHTING] <light direction and time of day>
[STYLE] <the chosen preset's sentence from styles.md>
[TEXT] No text, letters, numbers, signs or logos anywhere in the image.
```

## 표정·자세만 바꾸는 틀

```text
[EDITS] Keep everything in this image the same: framing, background, lighting, line style, colors, and the position and size of every character. Change only <the new expression or pose>.
[TEXT] No text, letters, numbers, signs or logos anywhere in the image.
```

## 장면 수 정하기

| 길이 | 장면 그림 | 표정·자세 변형 |
|---|---|---|
| 10초 시험 | 3~4장 | 1~2장 |
| 60초 | 12~18장 | 6~10장 |
| 90초 | 18~26장 | 8~14장 |

## 주의

- 실제 인물, 다른 채널·작품의 캐릭터, 브랜드 로고를 그리지 않는다.
- 국기·문자·간판이 섞여 나오면 `[TEXT]` 줄에 그 대상을 콕 집어 더한다(예: `No flags, no signboards.`).
- 그림 AI 서비스의 이용 약관(상업 이용, 생성물 표시)을 확인하라고 안내한다.

## 인물 오려 내기 준비

인물이 배경보다 더 움직여 거리감이 나려면 장면마다 두 장이 필요하다. 두 그림은 가로·세로 픽셀 크기가 같아야 겹쳐진다.

| 파일 | 만드는 법 |
|---|---|
| 배경판 `s01_bg.png` | 장면 그림을 참고 그림으로 올리고 `[EDITS] Keep everything the same. Remove only the character and fill the empty area with the background behind them.` 클로드 코드에서 직접 메울 때는 OpenCV 인페인팅(`cv2.inpaint`)을 쓴다 |
| 오린 인물 `s01_cut.png` | 장면 그림에서 배경을 지운 투명 PNG. 캔바·그림 AI의 배경 제거, 또는 클로드 코드에서 `rembg`(설치 전에 용량과 목적을 알린다) |

오려 내기가 어렵거나 결과가 지저분하면 그 장면은 한 장 그림으로 두고 카메라 움직임만 준다. 억지로 오린 가장자리가 더 티 난다.

## STEP 3 보완 문장

STEP 1을 진행한 같은 대화에서, 그림 파일을 한 폴더에 넣고 그 위치를 적은 뒤 아래 문장을 보낸다. `[ ]` 안만 내 장면에 맞게 바꾼다. 사용자가 요청하면 이 문장을 장면 이름까지 채워서 준다.

```text
이번 영상은 그림을 코드로 그리지 말고, [그림 폴더 위치]에 있는 내 그림 파일을 써. 앞에서 정한 "코드로만 그린다"는 규칙은 이번에는 빼.
장면 그림 [4]장: [한낮 운동장, 물방울 얼굴, 끓는 주전자, 물방울과 구름]
표정·자세만 바꾼 그림 [2]장: [놀란 물방울, 손 흔드는 구름]
움직임만 코드로 만들어 줘.
1. 인물이 있는 장면은 인물을 오려 내고, 빈자리는 주변 배경으로 자연스럽게 메워. 오린 가장자리가 지저분하면 그 장면은 한 장 그대로 써.
2. 카메라는 장면마다 멈추지 않고 천천히 움직여. 인물은 배경보다 조금 더 움직여 거리감을 주고, 숨 쉬듯 아주 조금 커졌다 작아지게 해. 화면 가장자리에 검은 띠가 생기면 안 돼.
3. 표정이나 자세가 바뀌는 순간에는 바뀐 그림으로 딱 바꾸고, 그때 화면을 살짝 당겼다 놓아.
4. [끓는 주전자] 장면은 화면을 잘게 흔들고, [주둥이에서 나오는 김]을 코드로 그려 계속 피어오르게 해.
5. 장면이 바뀔 때는 4~5프레임 동안 흐려지며 확 당기는 전환을 써.
6. 자막은 [앞에서 만든 영상과 같은 시간·모양으로 / 대본 시간에 맞춰 위 자막 규칙대로].
```

- 첫 줄이 필요한 이유: 앞 단계에 "코드로만 그린다"는 원칙이 있어서, 그림 파일을 쓰라는 말과 부딪히지 않게 한다.
- 6번: STEP 1에서 이미 영상을 한 번 렌더했다면 앞의 것, 처음부터 그림 파일로 만든다면 뒤의 것을 고른다.
- 4번은 흔들림·연기가 필요한 장면이 없으면 지운다. 연기 대신 김, 먼지, 불티를 적어도 된다.

## 보완 문장 → plan.json

보완 문장을 받으면 [렌더](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/render.md) 형식으로 옮긴다.

| 보완 문장 | plan.json |
|---|---|
| 1 인물 오려 내기 | 배경판은 `image`, 오린 인물은 `cutout` |
| 2 카메라·거리감·숨쉬기·검은 띠 방지 | `move`, `depth`(인물이 더 움직이는 정도, 기본 1.5), `breath`. 검은 띠는 도구가 막는다 |
| 3 표정·자세 바꾸기 | `swaps`의 `image` 또는 `cutout` |
| 4 흔들림·연기 | `shake`, `smoke`(위치 `x`, `y`는 화면 비율) |
| 5 전환 | `transition: "zoom-blur"`(기본) |
| 6 자막 | `captions` |

렌더 뒤 1초·중간·마지막 프레임을 뽑아 검은 띠, 오린 가장자리, 자막이 얼굴을 가리는지 확인하고 결과에 적는다.


---

<!-- 참고 파일: references/render.md -->
## 📎 참고 파일: `references/render.md`

# 렌더

도구: `scripts/shorts_kit.py` (Pillow, numpy, ffmpeg). 결과는 1080x1920, 30fps, H.264(CRF 17) mp4다.

```sh
python3 scripts/shorts_kit.py check                 # ffmpeg·한글 글꼴 점검
python3 scripts/shorts_kit.py demo demo-out         # 예시 그림과 3초 영상
python3 scripts/shorts_kit.py render plan.json output.mp4
```

경로는 이 스킬 폴더 기준이다. 작업 폴더에서 실행할 때는 스킬 폴더의 절대 경로를 붙인다. 렌더 시간은 4코어 노트북에서 영상 1초에 약 5~7초가 걸린다(60초 영상 약 5~7분). 샷마다 mp4를 만든 뒤 다시 인코딩하지 않고 이어 붙이고, 소리는 마지막에 더한다.

## plan.json

경로는 `plan.json`이 있는 폴더 기준이다. 시간(`t`, `d`, `duration`)은 초 단위이고 `captions`·`swaps`의 `t`는 그 샷 안에서의 시간이다.

```json
{
  "size": [1080, 1920],
  "fps": 30,
  "finish": "ink",
  "audio": "narration.m4a",
  "sfx": [{"file": "sfx/whoosh.wav", "t": 2.3, "gain": 0.4}],
  "caption": {"size": 84, "color": "#ffe21a", "outline": "#1a1008", "bottom": 0.14, "font": null},
  "shots": [
    {"image": "scenes/s01_face.png", "duration": 2.3, "move": "push", "breath": 0.01,
     "swaps": [{"t": 1.2, "image": "scenes/s01b_shocked.png"}],
     "captions": [{"t": 0.0, "d": 0.9, "text": "기차가"}, {"t": 0.9, "d": 1.2, "text": "들어온다"}]},
    {"image": "scenes/s02_train.png", "duration": 2.4, "move": "pan-left", "shake": 1.0,
     "smoke": [{"x": 0.62, "y": 0.28, "amount": 1.0}]},
    {"image": "scenes/s03_bg.png", "cutout": "scenes/s03_cut.png", "depth": 1.5, "duration": 2.3, "move": "push",
     "swaps": [{"t": 1.1, "cutout": "scenes/s03b_cut.png"}]},
    {"frames": "frames/s03", "duration": 2.5, "transition": "none"}
  ]
}
```

| 항목 | 값 |
|---|---|
| `finish` | `ink`, `clean`, `pastel`, `chalk`, `none` ([그림체](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/styles.md)) |
| `move` | `push`(밀고 들어가기), `pull`(빠지기), `pan-left`, `pan-right`, `rise`, `orbit` |
| `breath` | 숨 쉬듯 커졌다 작아지는 정도. 0.005~0.02 |
| `shake` | 화면 흔들림. 0.5(약하게)~2(강하게) |
| `swaps` | 표정·자세가 바뀌는 순간. `image`(배경·한 장 그림) 또는 `cutout`(오린 인물)을 바꾼다. 바뀔 때 화면을 살짝 당겼다 놓는다 |
| `cutout` | 배경을 지운 인물 투명 PNG. `image`(인물 자리를 메운 배경판)와 픽셀 크기가 같아야 한다. 숨쉬기는 인물에만 준다 |
| `depth` | 오린 인물이 배경보다 더 움직이는 정도. 1.2~2.0, 기본 1.5 |
| `smoke` | 연기·김 목록. `x`, `y`는 피어오르는 자리(화면 비율 0~1), `amount`는 0.5~1.5 |
| `transition` | `zoom-blur`(기본, 첫 샷 제외) 또는 `none` |
| `frames` | 모드 A: 코드로 그린 PNG 프레임 폴더(이름순). 카메라는 그림 코드에서 처리 |
| `caption.font` | 한글 글꼴 경로. 비우면 맑은 고딕·애플 SD 고딕·Noto CJK·나눔고딕 순으로 찾는다 |
| `workers` | 동시에 그릴 프로세스 수. 기본은 코어 수 − 1(최대 8) |

자막 시간: 내레이션이 있으면 단어 시간을 먼저 잰다(Whisper가 있으면 쓰고, 없으면 대본 글자 수 비율로 오디오 길이를 나눈다). 목소리가 없으면 자막 덩어리당 약 1.1초.

## 모드 A: 코드로 그리기

그림 코드는 이야기마다 새로 쓰되, 아래 구조를 지킨다. `shorts_kit.py`를 import 해서 쓴다.

```python
import sys; sys.path.insert(0, "<스킬 폴더>/scripts")
from shorts_kit import ink_stroke, ticks, finish, draw_caption, load_font
```

1. **선은 전부 `ink_stroke`로**: 점 목록을 굵기가 변하는 채운 다각형으로 그린다(곡선 다듬기, 필압, 가는 끝, 흔들림). 균일한 선 그리기 함수는 쓰지 않는다.
2. **질감은 `ticks`로**: 짧은 틱·점·대시 줄. 긴 해칭은 쓰지 않는다.
3. **랜덤 시드 고정**: 몸 부위마다 고정 시드를 주고 매 프레임 같은 시드로 다시 그린다. 그래야 바꾼 부위만 움직이고 나머지는 일렁이지 않는다.
4. **종이 인형 리그**: 주인공은 몸, 팔, 손, 표정별 머리를 따로 그린 투명 레이어(2배 크기, 여백 포함)로 만들고 관절 회전축을 둔다. 윤곽이 바뀌는 자세(돌아서기 등)는 부위를 따로 그린다. 엑스트라는 한 장 그림에 숨쉬기만 줘도 된다.
5. **무대 깊이 층**: 앞, 중간, 뒤, 하늘 네 층. 카메라가 움직일 때 층마다 이동량을 달리해 시차를 만든다.
6. **프레임 순서**: 자세 잡기 → 카메라 변환으로 층 합치기 → 프레임 PNG 저장. 마감과 자막은 `render`가 합친 프레임 위에 한다(글자가 선명하게).
7. **도구 모음 재사용**: 잉크, 틱, 털, 금, 돌 쌓기, 무늬, 손가락, 이, 눈꺼풀 있는 눈, 턱 떨어지는 변형을 한 파일에 모아 두고, 인물·무대는 이야기마다 새로 만든다.

자주 나오는 문제

| 증상 | 원인과 고치기 |
|---|---|
| 스티커처럼 보인다 | 외곽선이 굵고 일정하다 → 굵기 변화와 가는 끝을 키운다 |
| 흔한 만화 얼굴 같다 | 비율이 보통이다 → 머리를 과장하고 이목구비를 작게 가운데로 |
| 표정이 바뀔 때 전체가 일렁인다 | 어떤 부위가 시드를 다시 심지 않았다 |
| 두 인물이 헷갈린다 | 실루엣이 같다 → 체격·모자·머리를 바꾼다 |
| 손이 발톱 같다 | 손톱이 손끝을 넘었다 |
| 화면 가장자리에 검은 띠 | 카메라가 무대 밖으로 나갔다 → 이동량을 줄이거나 그림을 넓게 |

## 렌더 뒤 점검

- 1초, 중간, 마지막 프레임을 뽑아 본다: `ffmpeg -ss 1 -i output.mp4 -frames:v 1 check.png`
- 자막이 얼굴·손을 가리지 않는지, 화면 속에 의도하지 않은 글자가 없는지 본다.
- 계획보다 약하게 나온 점(선이 거칠다, 몸이 단순하다, 전환이 튄다)을 솔직하게 적어 전달한다.
- 참고 영상을 받았다면 정지 장면을 나란히 놓고, 얼마나 가까운지와 아직 티 나는 점을 반올림하지 않고 적는다.

## 올리기

- 1080x1920 세로 영상은 그대로 유튜브 쇼츠로 올릴 수 있다.
- 제목은 대본 단계의 후보 3개 중 하나, 설명란에 실화·과학 내용의 출처와 "그림·움직임은 AI 도구로 제작" 같은 제작 방식을 적는다.
- 쇼츠 썸네일 직접 고르기, 수익 창출 기준은 자주 바뀐다. 올리기 전에 [유튜브 고객센터](https://support.google.com/youtube/answer/72431)에서 현재 기준을 확인하라고 안내한다.
- 인물과 무대는 다음 영상에서 다시 쓰지 않는다. 같은 인물이 반복되면 찍어 낸 영상처럼 보인다.


---

<!-- 참고 파일: references/story-and-shots.md -->
## 📎 참고 파일: `references/story-and-shots.md`

# 이야기와 샷

## 주제를 이야기로

어떤 주제든 "누가, 무엇을 원했는데, 무슨 일이 벌어졌나"로 바꾼다. 설명할 내용은 인물의 선택과 결과로 보여 준다.

| 주제 유형 | 이야기로 바꾸는 법 | 예 |
|---|---|---|
| 개념·원리 (과학, 수학, 경제) | 그 원리를 모르면 망하는 인물, 알아서 이기는 인물 | 얼음이 녹는 이유를 몰라 장사를 망칠 뻔한 빙수 가게 주인 |
| 역사·실화 | 결과가 갈린 결정적 순간 한가운데에서 시작 | 1899년 첫 기차를 처음 본 할아버지 |
| 전설·동화 | 익숙한 이야기의 가장 이상한 장면부터 | 복숭아가 강을 따라 떠내려오는 순간 |
| '만약에' | 규칙 하나를 바꾼 세계의 하루 | 만약 중력이 하루만 절반이 된다면 |
| 홍보 (학교·앱·가게·행사) | 문제를 겪던 인물이 해결을 찾는 순간 | 숙제 알림을 늘 놓치던 아이가 앱을 만난 날 |
| 해설 (AI·기술·뉴스) | 그 기술 때문에 하루가 바뀐 평범한 사람 | AI 번역기로 처음 외국 손님을 맞은 시장 상인 |
| 생활 습관·감정 (저학년) | 작은 실수와 회복 | 양치를 건너뛴 날 밤 이빨 요정이 찾아왔다 |

주제만 받았으면 위 유형을 섞어 후보 5개를 낸다. 후보마다 한 줄 줄거리, 첫 장면, 마지막 한 줄을 적고 하나를 추천한다.

## 대본 공식

1. **첫 줄**: 가장 나쁘거나 가장 이상한 순간을 현재형으로. "기차가 들어온다. 할아버지의 갓이 날아간다."
2. **누구·무엇을 원했나**: 한두 문장.
3. **전환**: 일이 꼬이거나 새 사실이 드러난다.
4. **반전**: 예상과 다른 결과.
5. **마지막 한 줄**: 핵심(배울 점, 홍보 메시지)을 꽂는다. 설교하지 말고 장면으로 끝낸다.

- 문장은 짧게, 쉬는 틈 없이. 한국어 내레이션은 초당 약 4~5음절, 60초 약 250~300자, 90초 약 380~430자.
- 실화·과학은 사실마다 출처를 확인하고, 확인하지 못한 것을 대본 밑에 따로 적는다.
- 제목 후보 3개: "[누가] [결과]한 이유", "[X] 하나로 [Y]를 바꾼 [사람]", "만약 [조건]이라면" 꼴로 짧게.

## 샷 리스트

대본을 절 단위로 나누고 절마다 샷 하나를 둔다. 연기로 보여 줄 수 없는 절은 대본을 고쳐 쓴다.

| # | 시간 | 대사(절) | 화면: 누가·무엇이 | 표정 | 몸동작 | 카메라 | 소품·배경 움직임 | 효과음 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0–2.3 | 기차가 들어온다 | 할아버지 클로즈업 | 무표정→충격 | 고개가 뒤로 | 밀고 들어가기 | 깃발 펄럭 | 기적 소리 |

리듬 규칙
- 클로즈업, 와이드, 소품 인서트, 반응 샷을 돌아가며 쓴다. 같은 구도를 두 샷 연속 쓰지 않는다.
- 샷의 4분의 1 이상에는 반응하는 두 번째 인물을 화면에 둔다.
- 그림은 약 2~2.5초마다 바뀌고, 새 움직임이 약 1초마다 시작되며, 거의 모든 프레임에서 무언가 움직인다.
- 카메라: 밀고 들어가기, 흘러가기(팬), 무대 주위 돌기, 드러날 때 확 당기기. 장소를 옮길 때는 4~6프레임 줌·흐림 전환.
- 바짝 당긴 클로즈업은 손과 팔을 가린다. 몸으로 연기하는 샷은 넓게 잡는다.
- 카메라가 무대 밖(그림 가장자리)을 보여 주지 않게 한다.

## 연기

| 감정 | 몸 | 얼굴 |
|---|---|---|
| 차분 | 느린 숨, 가끔 깜빡임 | 무표정 |
| 으쓱·기쁨 | 턱을 들고 고개를 갸웃, 소리 없는 웃음 | 입꼬리 크게 |
| 충격 | 고개가 뒤로, 몸이 움찔, 들고 있던 물건이 튕겨 나감 | 눈이 커지고 눈동자는 점처럼 |
| 화남 | 주먹을 들고 고개를 앞으로, 가슴이 들썩 | 눈썹을 내리꽂고 콧구멍을 벌름 |
| 슬픔 | 고개를 숙이고 어깨가 처짐, 느리게 | 눈꺼풀이 내려옴 |

- 자세는 한 프레임에 딱 바뀌고 용수철처럼 살짝 넘쳤다 돌아온다.
- 인물이 화면에 있는 동안 얼굴은 0.3~0.8초마다 바뀐다(깜빡임 포함).
- 배경에서도 늘 무언가 움직인다: 연기, 새, 물, 깃발, 군중, 나뭇잎.

## 소리

- 효과음은 사건마다 하나: 전환에 휙, 충격에 짧은 강조음, 부딪힘에 타격음, 드러남에 차임. 10초에 약 6~8개.
- 효과음의 가장 큰 순간을 부딪히는 프레임에 맞추고, 목소리보다 작게(`gain` 0.3~0.5).
- 음악·효과음은 사용 허락이 분명한 것만 쓴다(유튜브 오디오 보관함, 직접 만든 소리).


---

<!-- 참고 파일: references/styles.md -->
## 📎 참고 파일: `references/styles.md`

# 그림체 프리셋

영상 하나에는 그림체 하나만 쓴다. 이야기·인물·무대·색 조합은 영상마다 새로 정하지만, 고른 그림체의 규칙은 바꾸지 않는다.
`마감`은 `plan.json`의 `"finish"` 값이고, `그림 AI 문장`은 모드 B에서 [그림 AI 프롬프트](https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/references/image-prompts.md)의 `[STYLE]` 줄에 그대로 넣는다.

| 프리셋 | 어울리는 주제·대상 | 마감 |
|---|---|---|
| 손그림 잉크 (기본) | 실화, 역사, 전설, 풍자, 성인 대상 이야기 | `ink` |
| 교과서 삽화 | 수업 개념, 과학 원리, 절차 설명, 초등 고학년~성인 | `clean` |
| 파스텔 동화 | 저학년, 생활 습관, 감정, 그림책 같은 이야기 | `pastel` |
| 칠판 분필 | 수학·과학 원리, 강의 요약, 연수 도입 | `chalk` |
| 애니 셀 | 감성 이야기, 홍보, 청소년 대상 | `clean` |

## 공통 규칙

- **색 조합 고정**: 영상마다 4~5색을 정해 끝까지 쓴다. 주조색 하나, 모든 인물에 쓰는 피부색 하나, 옅은 바탕색 하나, 포인트 색 한두 개. 피부는 그늘에 한 단계 어두운색, 빛 받는 곳에 한 단계 밝은색만 더한다.
- **빛은 두 단계**: 빛 받는 면과 그림자 면을 날카로운 대각선 경계로 나눈다. 인물 안에서 그라데이션을 쓰지 않는다(파스텔 동화 제외).
- **인물은 캐리커처**: 인물마다 멀리서도 알아볼 실루엣 하나(체격)와 특징 하나(모자, 머리 모양, 안경, 큰 코, 수염)를 준다. 한 이야기 안에서 체격을 다양하게 한다(크게, 마르게, 작게).
- **주인공 표정 5개 이상**: 무표정, 깜빡임, 기쁨이나 으쓱함, 화남, 충격. 필요하면 슬픔, 두려움.
- **입과 턱**: 입이 크게 벌어지면 턱이 실제로 내려가고 볼과 수염도 같이 내려간다. 벌린 입에는 입술 테두리, 어두운 입속, 혀, 이를 그린다.
- **손**: 두 손을 따로 그리고 하나는 밝게, 하나는 그늘지게. 손톱은 손끝을 넘지 않는다.

## 손그림 잉크 (기본)

- 선: 가는 펜촉 느낌, 가로 1080 기준 3~5px. 힘준 곳은 굵고 끝은 뾰족하게, 외곽선은 살짝 흔들리게. 잉크색은 따뜻한 세피아 검정(예: `#170b08`). 순수 디지털 검정과 굵고 일정한 스티커 외곽선은 쓰지 않는다.
- 색: 단색 면. 파랑 하나(코발트·페리윙클), 따뜻한 피부색 하나(연어·핫핑크·주황빨강), 크림이나 라일락, 금색·빨강·초록 중 포인트.
- 질감: 짧은 틱과 점만. 긴 해칭은 쓰지 않는다. 털·니트는 짧은 대시를 줄지어, 돌은 끊긴 줄눈과 금, 나무는 결 표시와 판자 이음매, 천은 체크·꽃무늬 같은 실제 무늬.
- 무대·빛: 밤은 빛 받는 면이 분홍·연어, 그림자는 코발트, 하늘에 부드러운 달. 낮은 옅은 파랑 하늘, 따뜻한 양지, 청보라 그늘. 실내는 창이나 문으로 들어오는 빛줄기 하나.
- 마감 `ink`: 잉크 부드럽게 → 언샤프로 선마다 옅은 테두리 → 색 번짐 2px → 은은한 빛 번짐 → 따뜻한 톤, 짙은 갈색 검정 → 비네트 → 밝기 입자.
- 그림 AI 문장: `Hand-inked vintage cartoon cel, warm sepia ink lines with tapered ends and slight wobble, flat color fills with one darker shadow step split by a crisp diagonal edge, short tick and dot textures, caricatured proportions, limited 5-color palette.`

## 교과서 삽화

- 선: 일정한 중간 굵기, 깔끔하게. 잉크색은 짙은 남회색.
- 색: 채도 중간, 흰 바탕 계열. 설명할 대상(실험 기구, 지도, 기관)에 포인트 색 하나를 몰아 준다.
- 구성: 소품 인서트 샷을 늘린다. 원리를 보여 주는 단면도·확대 원은 그림으로 그리고 글자는 최소로.
- 마감 `clean`.
- 그림 AI 문장: `Clean educational textbook illustration, even medium-weight outlines, flat friendly colors on a light background, clear readable shapes, simple cel shading, no clutter.`

## 파스텔 동화

- 선: 색연필처럼 가늘고 부드럽게, 잉크 대신 진한 같은 계열 색.
- 색: 파스텔 4~5색, 그늘도 탁하지 않게. 인물은 둥글고 머리가 크게.
- 움직임: 느리고 부드럽게. 충격 표정도 무섭지 않게 과장한다.
- 마감 `pastel`.
- 그림 AI 문장: `Soft pastel picture-book illustration, gentle colored-pencil outlines, rounded cute proportions, warm paper texture, light pastel palette, calm and friendly mood.`

## 칠판 분필

- 바탕: 짙은 초록이나 짙은 회색 칠판. 선: 흰색·노랑 분필, 끝이 거칠게.
- 색: 분필 4색(흰, 노랑, 분홍, 하늘). 면은 성글게 칠한다.
- 구성: 그림이 그려지는 과정 자체를 움직임으로 쓴다(선이 차례로 나타나기).
- 마감 `chalk`.
- 그림 AI 문장: `Chalk drawing on a dark green classroom blackboard, rough white and yellow chalk lines, loosely filled chalk color areas, hand-drawn diagram feel.`

## 애니 셀

- 선: 굵기가 변하는 깔끔한 잉크 선. 배경은 붓으로 칠한 듯한 그림.
- 색: 자연스럽고 풍부하게. 인물은 사실적인 애니 비율(SD 캐릭터가 아니게).
- 마감 `clean`. 모드 B에 가장 잘 맞는다.
- 그림 AI 문장: `High-quality 2D anime film still, cel shading with clean ink linework of varying weight, painterly hand-painted background, rich natural colors, realistic anime proportions, not chibi, not flat vector.`


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `scripts/shorts_kit.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/cartoon-shorts/scripts/shorts_kit.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: cartoon-shorts

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
