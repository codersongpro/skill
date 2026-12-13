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

## 모드 B 보완 지시 (클로드 코드에 보낼 문장)

코드로 그리기 지시가 앞에 있었다면 먼저 그 부분을 이번에는 쓰지 않는다고 밝힌다. 그 뒤 아래 내용을 [렌더](render.md) 형식의 `plan.json`으로 옮긴다.

1. 장면 그림은 코드로 다시 그리지 않고 받은 파일을 쓴다. 움직임만 코드로 만든다.
2. 장면마다 카메라가 천천히 계속 움직인다(`move`). 인물은 숨 쉬듯 아주 조금 커졌다 작아진다(`breath`).
3. 카메라가 그림 밖으로 나가 검은 띠가 생기지 않게 한다(도구가 자동으로 묶는다).
4. 표정·자세가 바뀌는 순간에는 바뀐 그림으로 딱 바꾸고 화면을 살짝 당겼다 놓는다(`swaps`).
5. 부딪힘·폭발·기차 같은 장면은 화면을 잘게 흔든다(`shake`).
6. 장면이 바뀔 때는 4~5프레임 흐리게 당기는 전환(`transition: "zoom-blur"`, 기본값).
7. 자막은 대본 시간에 맞춘다(`captions`).
