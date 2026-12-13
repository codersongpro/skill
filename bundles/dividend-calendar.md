<!-- 스킬 번들: dividend-calendar | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dividend-calendar/SKILL.md -->
---
name: dividend-calendar
description: "보유 배당주·배당 ETF의 월별 배당 현금흐름(세전·세후), 연 배당, 배당수익률, 배당이 비는 달, 계좌(일반·ISA·연금)·국가(국내·미국)별 세금, 금융소득 2천만원 기준 점검, 목표 월배당까지 필요한 투자금을 코드로 계산하고 월별 캘린더 엑셀을 만든다. '배당금 월별로 얼마 들어와?', '배당 캘린더 만들어줘', '월배당 100만원 받으려면 얼마 필요해?', '배당 비는 달 채우고 싶어', '금융소득종합과세 걸려?'처럼 호출어가 없어도 배당 현금흐름 계산이면 이 스킬을 쓴다. 종목 추천은 하지 않는다. 호출어: 배당캘린더, /배당."
---

# 배당캘린더

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dividend-calendar#skills)

## 목적
"배당으로 한 달에 얼마 들어오나"를 **월별·세후 기준으로 정확히** 보여 주고, 비는 달과 세금 기준을 함께 점검한다.

## 입력
```csv
종목명,수량,주당배당금,지급주기,지급월,통화,국가,계좌,현재가,평균단가
KB금융,100,795,분기,"2,5,8,11",KRW,KR,일반,85000,62000
SCHD,150,0.26,분기,"3,6,9,12",USD,US,일반,28.5,26
TIGER 미국배당다우존스,1000,55,월,,KRW,KR,연금,12500,11200
```
- `주당배당금`은 **1회 지급액**. 연간 금액이면 열 이름을 `연배당금`으로 쓴다.
- 지급월을 모르면 주기 기본값(분기 3·6·9·12월, 반기 6·12월, 연 4월)을 쓰고 결과에 "가정"으로 표시한다. 검색 도구가 있으면 최근 지급월과 금액을 확인해 출처·기준일과 함께 채운다.
- 해외 원화 환산은 `--fx USD=1385`. 국내 상장 해외 ETF는 원화·국가 KR로 둔다.

## 실행
```bash
python scripts/dividend.py 배당.csv --fx USD=1385
python scripts/dividend.py 배당.csv --fx USD=1385 --goal 100만 --other-income 300만 --out 배당캘린더.xlsx
python scripts/dividend.py 배당.csv --tax "KR=15.4,US=15"          # 세율 직접 지정
```

## 세금 가정 (결과에 항상 표시, 바뀔 수 있으므로 기준일 확인)
| 계좌·국가 | 이 도구의 기본 처리 |
|---|---|
| 일반계좌 국내 배당 | 15.4% 원천징수 |
| 일반계좌 미국 주식 배당 | 15% 현지 원천징수 |
| ISA·연금(IRP·연금저축) | 세전 = 세후로 계산 (ISA 비과세 한도, 연금 수령 시 과세는 별도) |
| 금융소득종합과세 | 일반계좌 배당 + `--other-income` 이자 등이 연 2천만원 초과인지 점검 |

## 작업 절차
1. 연 세후 합계와 월평균을 먼저 말한다. 월평균과 실제 월별 편차가 크면 그 점을 짚는다.
2. 비는 달·적은 달이 있으면 "지급월이 다른 자산으로 메우는 방법이 있다"는 구조만 설명한다(특정 종목 추천 아님).
3. 목표 월배당이 있으면 필요한 추가 투자금을 보여 주고, 고배당만 좇을 때의 위험(배당 삭감, 원금 하락)을 함께 적는다.
4. 2천만원 기준에 가까우면 계좌 활용(ISA·연금)과 세무 확인을 권한다. 확정적인 절세 조언은 하지 않는다.

## 출력 형식
```text
요약: 연 세후 ○원 · 월평균 ○원 · 수익률 ○%
월별 표 (세전·세후)
종목별 표
금융소득 기준 점검
(선택) 목표까지 필요한 금액
가정: 세율·지급월·환율 기준일
```

## 하지 말 것
- 미래 배당을 확정된 것처럼 말하지 않는다. 최근 배당 유지 가정이라고 쓴다.
- 특정 종목 매수를 권하지 않는다.

## 사용 예시와 연결 스킬

> 이 보유 내역을 바탕으로 예상 배당금과 지급일을 월별로 정리해줘. 출처를 확인하지 못한 금액은 표시해줘.

> 배당금으로 매달 통신비를 내고 싶어. 지금 보유 종목으로는 배당이 비는 달이 언제인지 보여줘.

- `portfolio-check` — 배당 집중이 보유 종목의 쏠림과 이어지는지 살필 때
- `calendar-ics-maker` — 확인한 지급 예정일을 캘린더로 가져올 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_dividends.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dividend-calendar/examples/sample_dividends.csv
- `scripts/dividend.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dividend-calendar/scripts/dividend.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: dividend-calendar

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
