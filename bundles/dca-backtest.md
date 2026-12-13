<!-- 스킬 번들: dca-backtest | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dca-backtest/SKILL.md -->
---
name: dca-backtest
description: "과거 가격 데이터(야후 파이낸스·인베스팅닷컴·증권사 CSV)로 '매달 일정 금액을 적립식으로 샀다면' 결과를 코드로 계산한다. 투자 원금·평가액·연환산 수익률(XIRR)·최대 낙폭·원금 손실 기간·일시 투자 비교·두 자산 비교·시작 시점별 결과 분포(최악·중앙·최고)를 보여 준다. '매달 50만원씩 S&P500 샀으면 지금 얼마?', '적립식 수익률 계산', '코스피 적립 10년 결과', '거치식이랑 적립식 비교', '언제 시작했느냐에 따라 얼마나 달라?'처럼 호출어가 없어도 적립식·과거 수익 시뮬레이션 요청이면 이 스킬을 쓴다. 미래 수익을 예측하거나 상품을 추천하지 않는다. 호출어: 적립식시뮬레이션, 백테스트, /적립식."
---

# 적립식시뮬레이션

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dca-backtest#skills)

## 목적
"꾸준히 사면 결국 오른다" 같은 말을 **실제 과거 가격으로 확인**한다. 좋았던 시작점 하나가 아니라 **시작 시점별 분포와 버텨야 했던 손실 기간**까지 보여 준다.

## 가격 데이터 준비
이 도구는 시세를 내려받지 않는다. 사용자가 CSV를 준비하거나, 검색·다운로드 도구가 있으면 AI가 받아 출처와 함께 쓴다.
- **야후 파이낸스**: 종목 페이지 → Historical Data → 기간 Max, Frequency Daily → Download. `Adj Close`(배당 재투자 반영)를 자동으로 쓴다.
- **인베스팅닷컴(한국어)**: 과거 데이터 → 기간 설정 → 다운로드. `날짜, 종가` 형식.
- **증권사 HTS/MTS**: 일별 시세를 CSV·엑셀로 내보낸다. `날짜/일자` + `종가` 열이면 된다.
- 해외 자산은 현지 통화 가격이라 환율 효과가 빠진다. 원화 기준이 궁금하면 원화 상장 ETF 가격을 쓰라고 안내한다.
- 지수 가격(배당 제외)과 총수익(배당 포함)은 결과가 크게 다르다. 어떤 가격을 썼는지 결과에 적는다.

## 실행
```bash
python scripts/dca.py 가격.csv --monthly 50만
python scripts/dca.py SPY.csv --monthly 50만 --start 2015-01 --end 2024-12 --fractional --window 5
python scripts/dca.py A.csv --monthly 50만 --compare B.csv              # 같은 기간 두 자산
python scripts/dca.py 가격.csv --monthly 30만 --initial 1000만 --day 25 --fee 0.015 --out 월별.xlsx
```
- 기본은 매달 1일 이후 첫 거래일, 정수 주 매수(남는 돈 이월). 해외 ETF 소수점 매수는 `--fractional`.
- `--window N`: N년 적립을 매달 시작점마다 돌려 최악·중앙·최고 XIRR과 원금 손실로 끝난 비율을 낸다. 사용자에게 가장 정직한 결과이므로 자료가 충분하면 기본으로 함께 돌린다.

## 해석 절차
1. 핵심 3개: 원금 → 평가액, XIRR, 가장 길었던 원금 손실 기간.
2. 시작 시점별 분포로 "운이 좋았던 시작"인지 알려 준다.
3. 일시 투자 비교는 "오르는 시장에서는 일시 투자가 대체로 유리하고, 적립식은 시점 위험과 심리 부담을 줄이는 방법"이라는 맥락과 함께 쓴다. 결과가 반대면 그 기간의 특징(초반 하락 등)을 짚는다.
4. 빠진 것을 적는다: 세금, 환율, 계좌 종류(연금·ISA), 배당(Adj Close가 아니면).

## 출력 형식
```text
핵심: 원금 ○ → 평가액 ○ (XIRR ○%), 최대 낙폭 ○%, 원금 손실 최장 ○개월
시작 시점별 분포 (있을 때)
비교표 (일시 투자 / 다른 자산)
연말 기준 표
가정과 빠진 것: 가격 종류·수수료·세금·환율
```

## 하지 말 것
- 과거 수익률을 미래 기대수익처럼 말하지 않는다.
- 특정 상품 매수를 권하지 않는다.
- 가격 데이터 없이 기억으로 수익률을 말하지 않는다.

예시(무작위로 만든 **가상 가격**, 실제 지수 아님): `examples/sample_index_global.csv`(야후 형식), `examples/sample_index_kr.csv`(인베스팅닷컴 한국어 형식)

## 사용 예시와 연결 스킬

> 이 월간 가격 CSV로 월 30만 원씩 투자했을 때 시작 시점별 수익률을 비교해줘.

> 아이가 태어난 달부터 매달 10만 원씩 지수 ETF를 샀다면 지금 얼마일지, 시작한 달에 따라 얼마나 달랐을지 보여줘.

- `portfolio-check` — 백테스트 이후 실제 포트폴리오의 구성을 점검할 때
- `expert-mode` — 기간·비용·재투자 가정에 따라 결론이 바뀌는지 확인할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_index_global.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dca-backtest/examples/sample_index_global.csv
- `examples/sample_index_kr.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dca-backtest/examples/sample_index_kr.csv
- `scripts/dca.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dca-backtest/scripts/dca.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: dca-backtest

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
