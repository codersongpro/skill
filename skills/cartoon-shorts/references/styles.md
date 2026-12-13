# 그림체 프리셋

영상 하나에는 그림체 하나만 쓴다. 이야기·인물·무대·색 조합은 영상마다 새로 정하지만, 고른 그림체의 규칙은 바꾸지 않는다.
`마감`은 `plan.json`의 `"finish"` 값이고, `그림 AI 문장`은 모드 B에서 [그림 AI 프롬프트](image-prompts.md)의 `[STYLE]` 줄에 그대로 넣는다.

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
