<!-- 스킬 번들: portfolio-check | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/SKILL.md -->
---
name: portfolio-check
description: "포트폴리오: 보유 종목표(증권사 엑셀·CSV)로 평가액·손익·비중, 자산군·섹터·국가·통화·계좌별 쏠림, 집중도, 목표 비중 리밸런싱 주문 수량을 코드로 계산하고, ETF 구성종목을 펼쳐 ETF끼리 겹침과 종목별 실질 보유액까지 본다. '내 포트폴리오 점검', '리밸런싱 몇 주', '기술주에 쏠렸나', 'QQQ랑 SPY 겹치는 거', '애플에 실제로 얼마' 요청이면 호출어가 없어도 이 스킬을 쓴다. 투자 추천은 하지 않는다. 호출어: 포트폴리오, ETF겹침."
---

# 포트폴리오점검

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=portfolio-check#skills)

## 목적
"느낌상 괜찮은" 포트폴리오를 **숫자로 확인**하고, 목표 비중이 있으면 **몇 주를 사고팔면 되는지**까지 계산한다. 계산은 코드가, 해석과 질문은 AI가 맡는다.

## 입력
```csv
종목명,티커,수량,평균단가,현재가,통화,자산군,섹터,국가,계좌,목표비중
삼성전자,005930,120,71000,58000,KRW,주식,반도체,한국,일반,10
엔비디아,NVDA,40,95,128,USD,주식,반도체,미국,일반,10
TIGER 미국채10년선물,305080,250,12500,11900,KRW,채권,채권,미국,연금,25
```
- 필수: 종목명·수량·현재가. 해외 종목은 통화와 `--fx USD=1385`.
- **현재가는 사용자가 넣는다.** 이 도구는 시세를 가져오지 않는다. 기준일을 `--asof`로 적어 결과에 남긴다. 사용자가 시세 조회를 원하고 검색 도구가 있으면 조회한 가격과 출처·시각을 표로 먼저 보여 준다.
- 자산군·섹터·국가가 비어 있으면 AI가 채울 수 있다. 채운 값은 표로 보여 주고 확인받는다(특히 ETF의 국가·자산군).
- 증권사 엑셀은 열 이름이 달라도 `종목명/수량/평균단가/현재가` 비슷한 이름이면 읽는다. 아니면 위 형식으로 옮긴다.

## 실행
```bash
python scripts/portfolio.py 보유.csv --fx USD=1385 --asof 2026-12-07 --out 점검.xlsx
python scripts/portfolio.py 보유.csv --fx USD=1385 --cash 500만 --no-sell              # 추가 현금으로 매수만
python scripts/portfolio.py 보유.csv --fx USD=1385 --target-by 자산군 --target "주식:60,채권:30,현금성:10"
python scripts/portfolio.py 보유.csv --target 목표비중.csv --limit-one 15 --limit-group 35
```
- 목표 비중은 보유표의 `목표비중` 열, 또는 `--target`(파일·문자열). 자산군·섹터·국가 단위 목표는 `--target-by`.
- 새로 살 종목은 보유표에 수량 0, 현재가와 함께 넣는다.
- 주문 수량은 정수 주 내림이며, 매수 총액이 (매도 대금 + 현금)을 넘지 않게 맞춘다.

## 작업 절차
1. 실행 후 핵심 3가지를 먼저 말한다: 총 평가액·손익, 가장 큰 쏠림 1~2개, 목표와의 거리.
2. 쏠림 경고는 **사실 + 질문**으로 전한다. (예: "반도체가 46%입니다. 의도한 비중인가요?") 의도된 집중일 수 있다.
3. ETF가 있으면 구성 종목이 겹칠 수 있다고 알린다(예: S&P500 ETF + 엔비디아 개별 보유).
4. 리밸런싱은 표로 주고, 실행 전 확인할 것을 붙인다: 매도 차익의 세금(해외주식 양도세 기본공제 등), 연금·ISA 계좌 안에서 먼저 조정할 수 있는지, 수수료·환전 비용. 세율·공제 한도는 현재 기준을 확인하고 기준일을 적는다.
5. 종목 자체의 좋고 나쁨 판단이 필요하면 songpro-tuja로 넘긴다.

## 출력 형식
```text
요약 3줄: 평가액·손익 / 가장 큰 쏠림 / 목표와의 차이
쏠림 표 (자산군·섹터·국가·통화)
리밸런싱 주문표 (있을 때)
실행 전 확인: 세금·계좌·수수료
파일: 점검.xlsx (종목별·리밸런싱 시트)
```

## 하지 말 것
- "사세요/파세요"라고 말하지 않는다. 계산 결과와 확인할 질문을 준다.
- 시세를 추측해 넣지 않는다. 기준일 없는 가격으로 결론을 단정하지 않는다.
- 계좌번호·잔고 캡처의 개인정보는 결과에 옮기지 않는다.

예시: `examples/sample_holdings.csv`

## 함께 들어온 기능

- **ETF·종목 겹침 분석 (etf-overlap):** `scripts/overlap.py`로 ETF 구성종목을 펼쳐 실질 보유 상위 종목, ETF 쌍별 겹침률, 직접 보유와 ETF 속 중복을 계산한다.
  ```bash
  python3 scripts/overlap.py examples/sample_etf_holdings.csv --constituents examples/sample_constituents.csv
  ```
  자세히: `references/etf-overlap/guide.md`

## 사용 예시와 연결 스킬

> 내 보유 내역을 보고 종목별 집중도를 계산해줘. QQQ와 SPY는 최신 구성종목 자료로 얼마나 겹치는지도 알려줘.

> 부모님 퇴직연금에 든 ETF 다섯 개야. 사실상 같은 종목을 여러 번 사고 있는 건 아닌지 겹침을 보여줘.

- `dividend-calendar` — 확인된 보유량으로 월별 배당 흐름을 볼 때
- `overseas-stock-tax` — 실제로 매도한 거래와 취득가·환율을 확인할 때


---

<!-- 참고 파일: references/etf-overlap/guide.md -->
## 📎 참고 파일: `references/etf-overlap/guide.md`

---
name: etf-overlap
description: "ETF·종목 겹침 분석: 보유한 ETF의 구성종목 파일을 펼쳐(look-through) 실제로 어떤 종목에 얼마가 들어가 있는지, ETF끼리 몇 % 겹치는지, 직접 산 종목과 ETF 속 종목이 중복되는지, 상위 종목·섹터 집중도를 코드로 계산한다. 'S&P500이랑 나스닥100 같이 들어도 돼?', '내 ETF들 겹치는 거 확인', '애플이 실제로 몇 %야?', 'ETF 너무 많이 산 것 같아', '분산 잘 됐는지 봐줘'처럼 호출어가 없어도 ETF 중복·실질 보유 비중 질문이면 이 스킬을 쓴다. 자산군·계좌별 비중과 리밸런싱은 portfolio-check를 쓴다. 호출어: 종목겹침, ETF겹침, /종목겹침."
---

# ETF·종목 겹침 분석

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=etf-overlap#skills)

## 목적
"ETF를 여러 개 샀는데 사실은 같은 종목을 여러 번 산 게 아닐까?"에 숫자로 답한다. 구성종목을 펼쳐 **실질 보유 비중**과 **ETF 간 겹침**을 계산한다. 매수·매도를 권하지 않는다.

## 명령
```bash
python scripts/overlap.py 보유.csv --constituents 구성종목폴더/
python scripts/overlap.py 보유.csv --constituents 구성종목.csv --top 20 --out 겹침분석.xlsx
python scripts/overlap.py 보유.csv --constituents 구성종목폴더/ --aliases 별칭.csv --limit-one 8
```
- 보유 파일: `종목명, 평가금액`(또는 `수량, 현재가`). ETF 이름과 개별 종목을 같이 적는다.
- 구성종목: ① 폴더에 ETF마다 파일 하나(파일 이름 = 보유 파일의 ETF 이름), 또는 ② `ETF, 종목명, 비중` 긴 표 하나. 섹터·국가 열이 있으면 함께 집계한다.
- 같은 회사가 영문·한글로 다르게 적혀 있으면(예: `애플` ↔ `Apple Inc.`) 별칭 파일 `이름,대표이름`으로 묶는다. 영문 표기 차이(`APPLE INC`, `Apple Inc.`)와 Class A/C는 자동으로 합친다.
- 예시: `examples/sample_holdings.csv`, `examples/sample_constituents.csv` (비중은 가상)

## 구성종목 파일 받는 곳
| ETF | 받는 곳 |
|---|---|
| 국내 상장 ETF | 각 운용사 상품 페이지의 '구성종목(PDF)' 엑셀 다운로드, 또는 KRX 정보데이터시스템 ETF 구성종목 |
| 미국 상장 ETF | 운용사 상품 페이지의 Holdings 다운로드(CSV·XLSX) |

- 위아래에 안내 문구가 있는 원본 파일을 그대로 넣어도 된다(머리글 줄을 찾아 읽는다). `.xls`는 `.xlsx`로 다시 저장한다.
- 상위 10종목만 공개된 파일이면 나머지는 '공개 안 된 나머지'로 따로 두고, 겹침은 최소값이라고 표시된다.
- 파일을 못 받으면 사용자에게 운용사 페이지 링크를 알려 주고 받아 달라고 한다. 구성종목 비중을 기억으로 지어내지 않는다.

## 작업 절차
1. 보유 목록과 구성종목 파일을 받는다. 구성종목 날짜를 확인한다(오래되면 다시 받기를 권함).
2. 스크립트를 돌린다. '알 수 없는 이름'이 많으면 별칭 파일을 만들어 다시 돌린다.
3. 결과를 읽는 법:
   - **실질 비중**: 한 종목이 10%를 넘으면(기준은 `--limit-one`) 그 종목 하나의 움직임이 계좌 전체를 크게 흔든다.
   - **겹침**: 50% 이상이면 두 ETF가 거의 같은 바구니다. 수수료, 환헤지 여부, 계좌(ISA·연금) 차이 같은 이유가 없으면 하나로 줄여도 분산은 거의 변하지 않는다.
   - **실질 분산 종목 수(1/HHI)**: 펼친 비중으로 따진 '사실상 몇 종목에 나눠 투자했나'. ETF가 많아도 이 숫자가 작으면 분산이 덜 된 것이다.
4. 정리할 때는 "무엇이 겹치는지"와 "겹침을 줄이려면 어떤 선택지가 있는지(유지, 비중 조절, 하나로 합치기)"를 장단점과 함께 보여 주고 결정은 사용자에게 맡긴다.

## 출력 형식
```text
핵심: 상위 10종목 실질 ○% · 가장 큰 종목 ○○ ○% · 가장 많이 겹치는 ETF 쌍 ○% · 실질 분산 ○개
실질 보유 상위 표
ETF 겹침 표
확인할 것 (기준 넘은 종목, 중복 보유, 일부만 공개된 구성종목)
파일: 겹침분석.xlsx
```

## 하지 말 것
- 특정 ETF 매수·매도를 권하지 않는다. 구조를 보여 주고 선택지를 설명하는 데서 멈춘다.
- 구성종목 비중을 추정해서 채우지 않는다. 파일이 없으면 없다고 말한다.
- 계좌번호, 증권사 로그인 정보는 받지 않는다.


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_constituents.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/examples/sample_constituents.csv
- `examples/sample_etf_holdings.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/examples/sample_etf_holdings.csv
- `examples/sample_holdings.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/examples/sample_holdings.csv
- `references/etf-overlap/examples/sample_constituents.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/examples/sample_constituents.csv
- `references/etf-overlap/examples/sample_holdings.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/examples/sample_holdings.csv
- `references/etf-overlap/scripts/overlap.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/scripts/overlap.py
- `scripts/overlap.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/scripts/overlap.py
- `scripts/portfolio.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/scripts/portfolio.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: portfolio-check

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
