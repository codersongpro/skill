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
| `finish` | `ink`, `clean`, `pastel`, `chalk`, `none` ([그림체](styles.md)) |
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
