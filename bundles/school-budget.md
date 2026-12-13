<!-- 스킬 번들: school-budget | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/school-budget/SKILL.md -->
---
name: school-budget
description: "학교예산: 세부사업별 예산과 에듀파인 집행 내역으로 집행률·잔액·품의 중 금액을 계산하고, 회계연도 경과율보다 늦은 사업, 초과 사업, 마감까지 매달 써야 할 금액, 남은 구입 계획이 잔액에 맞는지 점검한다. '예산 얼마 남았어?', '집행률 맞춰야 해', '연말 예산 소진', '이 돈으로 뭐 살 수 있어?', '불용액 줄이기'처럼 호출어가 없어도 학교 예산 집행 점검이면 이 스킬을 쓴다. 호출어: 학교예산, 예산점검."
---

# 학교예산 집행 점검

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=school-budget#skills)

부서·학년 예산을 맡은 교사가 "얼마 남았고, 언제까지 무엇을 사야 하는지"를 바로 알게 한다.
숫자는 스크립트로 계산하고, 공식 수치는 에듀파인·행정실 장부로 확인하라고 안내한다.

## 준비물

| 파일 | 필요한 열 | 비고 |
|---|---|---|
| 예산 | 사업명(세부사업), 예산액 | 선택: 담당 |
| 집행 내역 | 일자, 사업명, 금액 | 선택: 적요, 상태(집행/품의/예정). 에듀파인 내려받기 파일의 열 이름만 맞춘다 |
| 구입 계획 (선택) | 사업명, 품목, 예상금액 | 남은 돈으로 살 것 |

예시: `examples/sample_budget.csv`, `sample_spend.csv`, `sample_plan.csv`

## 명령

```bash
python scripts/budget.py 예산.csv 집행.csv
python scripts/budget.py 예산.xlsx 집행.xlsx --today 2026-11-20 --deadline 2027-01-31 --plan 구입계획.csv --out 예산점검.xlsx
```

- 학교회계연도는 3월 1일 ~ 다음 해 2월 말일로 계산한다.
- `--deadline`: 학교가 정한 집행 마감일. 기본은 회계연도 말일 1개월 전(1월 31일).
- `--slow 20`: 집행률이 경과율보다 20%p 넘게 낮으면 "늦음".
- 금액은 `1,200,000`, `120만`, `1.2천만` 모두 읽는다.

## 절차

1. 파일을 받고 열 이름을 확인한다. 거래처·개인 계좌 같은 열은 쓰지 않는다.
2. 마감일을 묻는다. 모르면 기본값으로 계산하고 "학교 마감일로 바꾸면 더 정확하다"고 적는다.
3. 실행하고 결과를 이 순서로 정리한다.
   - 전체 집행률·잔액, 매달 써야 할 평균
   - 🔴 초과 → 🟠 늦음 → 구입 계획 과부족
   - 예산 파일에 없는 사업명 (이름 불일치)
4. 필요하면 남은 금액으로 살 수 있는 품목 후보를 제안한다. 단가는 "확인 필요"로 표시한다.
5. 품의서 적요 문안이 필요하면 짧게 써 준다 (예: `2학기 학습준비물(미술 재료) 구입`).

## 판단 포인트

- 품의 중 금액은 이미 쓴 돈으로 보고 잔액에서 뺀다.
- 초과 사업은 품의 조정이 먼저다. 예산 전용·추경은 학교 규정과 학교운영위원회 심의가 필요할 수 있으니 행정실과 확인하라고 안내한다.
- 연말 몰아 쓰기를 권하지 않는다. 교육 목적에 맞는 품목만 제안한다.

## 하지 말 것

- 특정 업체·쇼핑몰을 추천하지 않는다.
- 예산 규정·계약 방법(수의계약 한도 등)을 단정하지 않는다. 금액 기준은 "확인 필요"로 둔다.

## 사용 예시와 연결 스킬

> 이 예산·집행표를 비교해 사업별 잔액과 마감 전 월별 집행액을 보여줘.

> 동호회 1년 회비 장부야. 행사별로 얼마 남았는지, 연말까지 매달 얼마씩 쓸 수 있는지 보여줘.

- `songpro-gyehoek` — 예산을 확인한 뒤 집행 계획서를 만들 때
- `songpro-slide` — 사업별 집행률과 잔액을 보고용 장표로 만들 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_budget.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/school-budget/examples/sample_budget.csv
- `examples/sample_plan.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/school-budget/examples/sample_plan.csv
- `examples/sample_spend.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/school-budget/examples/sample_spend.csv
- `scripts/budget.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/school-budget/scripts/budget.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: school-budget

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
