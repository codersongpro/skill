<!-- 스킬 번들: financial-statement-analyzer | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/financial-statement-analyzer/SKILL.md -->
---
name: financial-statement-analyzer
description: "상장사 재무제표를 OpenDART(전자공시)에서 연도별로 받아오거나 사용자가 준 표를 읽어, 매출 성장률·영업이익률·ROE·부채비율·유동비율·영업현금흐름·CAPEX·FCF·이자보상배율·CAGR과 PER·PBR·FCF 수익률을 코드로 계산하고 '이익의 질'·적자·유동성 경고 신호를 찾는다. '이 회사 재무제표 분석해줘', '최근 5년 실적 추이', 'FCF 계산', 'ROE 얼마야', '재무 건전성 괜찮아?', '돈 잘 버는 회사 맞아?'처럼 호출어가 없어도 기업 재무 숫자 분석이면 이 스킬을 쓴다. 산업 구조·해자·시나리오 판단은 songpro-tuja와 함께 쓴다. 매수·매도를 권하지 않는다. 호출어: 재무분석, 재무제표, /재무분석."
---

# 재무분석

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=financial-statement-analyzer#skills)

## 목적
재무 수치를 기억이나 기사에서 옮겨 쓰지 않고 **공시 원자료로 계산**한다. 숫자는 코드가, 해석(왜 그런지, 무엇을 더 확인할지)은 AI가 맡는다.

## 데이터 받기 (둘 중 하나)
**A. OpenDART 자동 수집** — 사용자 PC나 Claude Code처럼 인터넷이 되는 코드 실행 환경에서.
1. https://opendart.fss.or.kr 에서 무료 인증키를 받는다(회원가입 → 인증키 신청, 보통 바로 발급).
2. 키를 환경변수로 넣는다. **채팅창에 키를 붙여 넣지 말라고 안내한다.**
   - Windows: `set DART_API_KEY=발급받은키` · macOS/Linux: `export DART_API_KEY=발급받은키`
   - Claude Code 클라우드 세션이면 환경 설정의 비밀값(네트워크 시크릿) 기능을 쓴다.
3. 실행:
```bash
python scripts/fs_tool.py fetch --corp 삼성전자 --years 2021-2025 --out 삼성전자.csv      # 연결(CFS)
python scripts/fs_tool.py fetch --corp 005930 --years 2021-2025 --fs OFS --out 별도.csv    # 별도
```
- 회사명이 여러 개 검색되면 목록이 나온다. 정확한 이름이나 종목코드 6자리로 다시 실행한다.
- 사업보고서(연간) 기준이다. 당해 연도는 보통 3월 말 공시 뒤에 받을 수 있다.

**B. 직접 만든 표** — 인터넷이 안 되거나 키가 없을 때. 첫 열 `항목`, 나머지 열 연도.
```csv
항목,2023,2024,2025
매출액,1100,1250,1400
영업이익,95,60,-10
...
```
금액 단위가 억이면 `--unit 억`.

## 분석
```bash
python scripts/fs_tool.py analyze 삼성전자.csv
python scripts/fs_tool.py analyze 삼성전자.csv --price 58000 --shares 5969782550 --out 분석.xlsx
python scripts/fs_tool.py analyze 직접표.csv --unit 억
```
- 순이익은 지배주주 순이익이 있으면 그것을, 없으면 당기순이익을 쓴다.
- CAPEX = 유형자산 취득 + 무형자산 취득, FCF = 영업현금흐름 − CAPEX.
- 주가·발행주식수는 사용자가 주거나, 검색 도구로 확인한 값을 출처·기준일과 함께 넣는다.

## 해석 절차
1. **추세 한 줄**: 매출·이익·FCF가 같이 가는지, 엇갈리는지.
2. **이익의 질**: 영업CF/순이익이 계속 1 미만이면 매출채권·재고 증가를 의심하고 확인할 공시 항목(주석)을 적는다.
3. **확인할 신호**를 하나씩 "가능한 원인 → 확인 방법"으로 바꾼다. (예: FCF 적자 3년 → 증설 투자기인지 사업보고서 '투자 계획'과 차입금 변화 확인)
4. 업종 맥락을 붙인다. 은행·보험·증권은 이 지표 체계(부채비율·유동비율)가 맞지 않는다고 먼저 밝힌다.
5. 밸류에이션은 단독으로 싸다/비싸다 말하지 않고, 과거 자기 범위나 경쟁사와 비교할 때만 의미 있다고 적는다.

## 출력 형식
```text
요약 3줄: 성장 / 수익성 / 현금흐름·안정성
지표 표 (스크립트 결과)
확인할 신호 → 가능한 원인 → 확인할 공시 항목
(선택) 밸류에이션과 비교 기준
데이터 출처: OpenDART 사업보고서 ○○○○~○○○○, 연결/별도, 조회일
```

## 하지 말 것
- 기억 속 실적 수치를 쓰지 않는다. 데이터가 없으면 받는 방법을 안내한다.
- API 키를 출력·저장·커밋하지 않는다. 스크립트는 환경변수에서만 읽는다.
- 매수·매도 의견을 내지 않는다.

## 사용 예시와 연결 스킬

> 첨부한 3년치 재무제표로 매출 성장률, 영업이익률, 잉여현금흐름을 계산해줘.

> 이직 제안을 받은 회사가 상장사야. 최근 3년 재무제표로 회사가 안정적인지 매출·이익·현금흐름을 봐줘.

- `songpro-tuja` — 재무 수치가 변한 이유를 사업 구조와 함께 해석할 때
- `expert-mode` — 계산 단위와 연결·별도 기준을 공시와 다시 대조할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `scripts/fs_tool.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/financial-statement-analyzer/scripts/fs_tool.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: financial-statement-analyzer

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
