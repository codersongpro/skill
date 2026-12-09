<!-- 스킬 번들: etf-overlap | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/guide.md -->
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

- `examples/sample_constituents.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/examples/sample_constituents.csv
- `examples/sample_holdings.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/examples/sample_holdings.csv
- `scripts/overlap.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/portfolio-check/references/etf-overlap/scripts/overlap.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: etf-overlap

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
