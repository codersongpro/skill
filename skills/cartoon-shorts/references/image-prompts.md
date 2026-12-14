# 그림 AI 프롬프트 (모드 B)

그림 AI(제미나이, 힉스필드, ChatGPT 이미지 등)로 장면을 한 장씩 그린다. 장면 그림은 같은 인물이 같은 얼굴로 나와야 하므로 순서가 중요하다.

## 그리는 순서

1. **기준 그림 1장**: 주인공 얼굴이 크게 나오는 클로즈업을 먼저 뽑는다. 마음에 들 때까지 이것만 다시 뽑는다.
2. **나머지 장면**: 기준 그림을 참고 그림으로 올리고 그린다. 인물 설명 문장은 매번 글자 하나 바꾸지 않고 똑같이 넣는다.
3. **표정·자세만 바뀐 그림**: 바꿀 장면 그림을 참고 그림으로 올리고 아래 `[EDITS]` 틀을 쓴다.
4. 파일 이름은 샷 번호로 맞춘다: `s01_station.png`, `s01b_shocked.png`.

그림 AI는 영어를 더 잘 따른다. 빈칸 내용을 한국어로 정한 뒤 영어로 바꿔 넣는다. `[STYLE]` 줄은 [그림체 프리셋](styles.md)의 "그림 AI 문장"을 그대로 쓰고 장면마다 바꾸지 않는다.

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

보완 문장을 받으면 [렌더](render.md) 형식으로 옮긴다.

| 보완 문장 | plan.json |
|---|---|
| 1 인물 오려 내기 | 배경판은 `image`, 오린 인물은 `cutout` |
| 2 카메라·거리감·숨쉬기·검은 띠 방지 | `move`, `depth`(인물이 더 움직이는 정도, 기본 1.5), `breath`. 검은 띠는 도구가 막는다 |
| 3 표정·자세 바꾸기 | `swaps`의 `image` 또는 `cutout` |
| 4 흔들림·연기 | `shake`, `smoke`(위치 `x`, `y`는 화면 비율) |
| 5 전환 | `transition: "zoom-blur"`(기본) |
| 6 자막 | `captions` |

렌더 뒤 1초·중간·마지막 프레임을 뽑아 검은 띠, 오린 가장자리, 자막이 얼굴을 가리는지 확인하고 결과에 적는다.
