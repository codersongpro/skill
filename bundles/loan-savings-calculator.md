<!-- 스킬 번들: loan-savings-calculator | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/loan-savings-calculator/SKILL.md -->
---
name: loan-savings-calculator
description: "대출 상환표(원리금균등·원금균등·만기일시, 거치), 중도상환 이득과 수수료, 상환 방식 비교, 예금·적금 세후 이자, 목표 금액 월 납입액, DSR 간이 계산을 코드로 정확히 계산한다. '주담대 월 얼마 내?', '대출 갚는 게 나아 예금이 나아?', '중도상환하면 얼마 아껴?', '적금 이자 계산', '3년에 3천만원 모으려면 한 달에 얼마', '원리금균등이랑 원금균등 비교', 'DSR 몇 %야'처럼 호출어가 없어도 대출·예적금 숫자 계산이면 이 스킬을 쓴다. 상품 추천·가입 권유는 하지 않는다. 호출어: 대출계산, 적금계산, /대출계산."
---

# 대출·적금 계산

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=loan-savings-calculator#skills)

## 목적
금리·기간·상환 방식에 따른 **실제 금액**을 코드로 계산해, 사용자가 대출·저축 결정을 숫자로 비교하게 돕는다. 암산이나 어림 계산을 쓰지 않는다.

## 명령
```bash
python scripts/fin_calc.py loan --principal 3억 --rate 4.2 --years 30 --method 원리금균등 --out 상환표.xlsx
python scripts/fin_calc.py loan --principal 2억 --rate 4.5 --years 30 --method 원금균등 --grace 12
python scripts/fin_calc.py loan --principal 3억 --rate 4.2 --years 30 --prepay 5000만 --prepay-month 24 --prepay-fee 1.2 --keep 기간단축
python scripts/fin_calc.py compare --principal 3억 --rate 4.2 --years 30
python scripts/fin_calc.py saving --monthly 50만 --rate 3.5 --months 12 [--compound] [--tax 0]
python scripts/fin_calc.py deposit --amount 1000만 --rate 3.2 --months 12
python scripts/fin_calc.py goal --target 3000만 --rate 3.5 --months 36
python scripts/fin_calc.py dsr --income 6000만 --payment 120만 --payment 30만
```
- 금액은 `300000000`, `3억`, `1억2000만`, `50만` 모두 된다. 금리는 연 %.
- 코드를 실행할 수 없으면 공식만 보여 주고 "코드 실행 환경에서 정확히 계산 필요"라고 밝힌다. 상환표를 손으로 만들지 않는다.

## 먼저 파악할 것 (없으면 가정)
| 항목 | 기본 가정 |
|---|---|
| 상환 방식 | 원리금균등 (주담대·신용대출에 흔함) |
| 금리 | 고정금리로 계산. 변동금리면 "금리 ±1%p" 시나리오를 같이 돌린다 |
| 세금 | 일반과세 15.4%. 비과세·조합 예탁금 등은 `--tax`로 바꾼다 |
| 중도상환수수료 | 사용자가 준 요율, 면제기간 36개월 슬라이딩. 모르면 0%로 계산하고 "약관 확인 필요" |

## 작업 절차
1. 필요한 값(원금·금리·기간)만 묻고 나머지는 위 가정으로 계산한다.
2. 결정 질문이면 비교 계산을 같이 돌린다.
   - "갚을까 vs 굴릴까": `loan --prepay`의 순이익(이자 절감 − 수수료)과 같은 돈의 세후 예금 이자를 비교한다. 비상금(생활비 3~6개월)을 남기는지도 짚는다.
   - "어떤 상환 방식": `compare`로 첫 달 부담과 총이자를 함께 보여 준다.
   - 변동금리: 금리 +1%p, +2%p로 다시 계산해 월 상환액 변화를 보여 준다.
3. 결과는 핵심 숫자 3개(월 납입·총이자·차이)를 먼저 쓰고, 상환표는 파일로 준다.

## 출력 형식
```text
핵심: 월 ○○원 · 총이자 ○○원 · (비교 시) 차이 ○○원
계산 조건: 원금·금리·기간·방식·세금·가정
비교표 (필요 시)
판단 포인트 2~3개 (현금 여유, 금리 변동, 수수료 면제 시점)
파일: 상환표.xlsx
```

## 하지 말 것
- 특정 금융상품 가입·대출 실행을 권하지 않는다. 계산과 비교까지만 한다.
- DSR·LTV 같은 규제 한도를 확정적으로 말하지 않는다. 스트레스 금리 등 실제 규제 계산은 금융기관 확인이 필요하다고 적는다.
- 은행 앱 금액과 몇 원 차이가 나면 일 단위 이자 계산·원 단위 절사 차이일 수 있다고 설명한다.

## 사용 예시와 연결 스킬

> 3억 원 30년 대출에서 금리 4.2%와 4.5%의 월 상환액과 총이자를 비교해줘.

> 보너스 1천만 원이 생겼어. 전세대출을 일부 갚을지 적금에 넣을지 이자 차이로 비교해줘.

- `find-spending-leaks` — 상환액을 현재 월 지출에 넣을 수 있을지 확인할 때
- `decide-purchase` — 금융 비용을 포함해 구입 또는 대여를 비교할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `scripts/fin_calc.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/loan-savings-calculator/scripts/fin_calc.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: loan-savings-calculator

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
