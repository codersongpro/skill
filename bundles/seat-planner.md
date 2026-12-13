<!-- 스킬 번들: seat-planner | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/seat-planner/SKILL.md -->
---
name: seat-planner
description: "자리배치: 학급 명렬표와 조건(떨어뜨릴 학생, 앞자리 필요, 성별 섞기, 지난번 짝·모둠 피하기, 수준 고르게)으로 짝 자리표나 모둠 편성표를 코드로 만들고, 조건을 지켰는지 근거까지 보여 준다. '자리 바꿔야 해', '짝 정해줘', '모둠 짜줘', '싸우는 애들 떨어뜨려서', '지난번이랑 안 겹치게'처럼 호출어가 없어도 자리·모둠 편성이면 이 스킬을 쓴다. 호출어: 자리배치, 모둠편성."
---

# 자리배치·모둠 편성

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=seat-planner#skills)

조건이 많을수록 손으로 하면 하나씩 놓친다. 배치는 반드시 스크립트로 만들고, 결과마다 "조건 확인"을 함께 보여 준다.

## 준비물

명렬표(csv·xlsx) 한 장. `examples/sample_roster.csv` 형식을 따른다.

| 열 | 필수 | 내용 |
|---|---|---|
| 번호 | ✅ | 학급 번호 |
| 이름 | | 없어도 됨. 있어도 기본 출력은 번호만 |
| 성별 | | 남/여. 짝·모둠 성별 섞기에 씀 |
| 앞자리 | | 시력·청력·집중 등으로 앞에 앉을 학생은 `예` |
| 키 | | cm. 큰 학생이 바로 앞에 앉아 가리지 않게 |
| 수준 | | 상/중/하 등. 모둠마다 고르게 나눌 때 (`--balance 수준`) |
| 결석·전출 | | `예`면 이번 배치에서 뺌 |

**떨어뜨릴 학생 이유는 파일에 쓰지 않는다.** 번호 쌍만 `--apart 3-7` 로 넣는다.

## 명령

```bash
# 짝 책상 5줄×6칸, 성별 섞기, 두 쌍 떨어뜨리기, 지난번 짝 피하기, 이번 결과 저장
python scripts/seats.py 명렬.csv --rows 5 --cols 6 --pair --mix --apart 3-7 --apart 5-12 \
  --history 지난자리.csv --save-history 이번자리.csv --out 자리표.xlsx

# 모둠 6개, 성별·수준 고르게
python scripts/seats.py 명렬.csv --groups 6 --mix --balance 수준 --apart 3-7 --out 모둠표.xlsx
```

- `--front-rows 2`: 앞자리 학생을 둘 앞쪽 줄 수
- `--by-height`: 키 작은 학생부터 앞에서 채우기
- `--seed 숫자`: 같은 결과 다시 만들기. 결과마다 재현 번호가 찍힌다
- `--show-names`: 교사 화면 확인용. 게시용 출력에는 쓰지 않는다

## 절차

1. **조건 묻기 (한 번에)**: 교실 줄·칸 수, 짝 책상인지 모둠인지, 떨어뜨릴 쌍, 앞자리 학생, 지난 배치 파일 유무.
2. **실행**: 스크립트를 돌린다. "조건 확인"에 지키지 못한 조건이 있으면 자리 수·모둠 수를 바꾸거나 조건을 줄이자고 제안한다.
3. **결과 전달**: 자리표(칠판이 위), 조건 확인, 재현 번호. 엑셀이 필요하면 `--out`.
4. **다음 배치 대비**: `--save-history` 로 저장한 파일을 다음 달에 `--history` 로 넣으라고 알려 준다.

## 판단 포인트

- 떨어뜨리기는 짝·앞뒤·옆자리 모두 피한다. 모둠은 같은 모둠만 피한다.
- 꼭 지킬 조건(떨어뜨리기·앞자리)이 먼저고, 성별 섞기·키·수준 균형은 가능한 범위에서 맞춘다.
- 학생 수가 홀수면 한 자리는 혼자 앉는다. 누구를 혼자 둘지 정해 달라고 하면 그 학생을 짝 없는 자리에 수동으로 옮긴다.
- 학부모 문의가 오면 "조건 확인"과 재현 번호로 무작위·공정하게 정했음을 설명할 수 있다.

## 하지 말 것

- 학생의 갈등·건강·학습 정보 같은 이유를 파일·결과에 적지 않는다.
- 성적 순위로 자리를 정하지 않는다. 수준 열은 모둠 균형용으로만 쓴다.
- 실명이 든 자리표를 게시용으로 만들지 않는다. 게시용은 번호만, 이름은 교사가 직접 적는다.

## 사용 예시와 연결 스킬

> 24명을 4인 모둠으로 나누고, 3번과 7번은 다른 모둠에 배정해줘.

> 결혼식 피로연 하객 40명을 8인 테이블에 앉혀줘. 서로 어색한 두 사람은 떨어뜨리고 친척끼리는 같은 테이블로.

- `lesson-design` — 모둠 편성에 맞춰 역할과 활동 순서를 정할 때
- `performance-assessment` — 모둠 과제의 참여와 기여를 확인할 기준을 만들 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/last_seats.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/seat-planner/examples/last_seats.csv
- `examples/sample_roster.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/seat-planner/examples/sample_roster.csv
- `scripts/seats.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/seat-planner/scripts/seats.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: seat-planner

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
