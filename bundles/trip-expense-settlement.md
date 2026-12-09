<!-- 스킬 번들: trip-expense-settlement | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/trip-expense-settlement/SKILL.md -->
---
name: trip-expense-settlement
description: "여행·모임·동호회·학년 협의회 경비를 코드로 정산한다. 누가 얼마를 냈는지와 항목별로 누가 함께 썼는지(일부만 참여, 어른·아이 가중치, 특정인 제외, 환불), 외화 환율을 반영해 1인 부담액과 잔액을 정리하는 추천 송금 목록, 단톡방 공유 문구, 정산표 엑셀을 만든다. '여행 경비 정산해줘', 'N빵 계산', '누가 누구한테 얼마 보내야 해?', '회비 정산', '엔화로 쓴 것도 같이 나눠줘'처럼 호출어가 없어도 여러 사람 비용 나누기면 이 스킬을 쓴다. 호출어: 경비정산, 정산, /정산."
---

# 경비정산

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=trip-expense-settlement#skills)

## 목적
영수증 메모만 있으면 **누가 누구에게 얼마를 보내면 끝나는지**를 정확히 계산해 바로 단톡방에 붙여 넣을 수 있게 한다.

## 입력
사용자가 표를 주면 그대로 쓰고, 말이나 메모로 주면 AI가 아래 CSV로 옮긴 뒤 **사용자에게 한 번 보여 주고** 실행한다.
```csv
항목,결제자,금액,통화,참여자,메모
숙소 2박,민수,480000,KRW,전체,
이자카야,민수,15400,JPY,"민수,지영,현우",서연 먼저 들어감
입장권,서연,34800,JPY,"민수:1,지영:1,현우:1,서연:0.5",아이 반값
렌터카,현우,15만,KRW,제외:서연,
보증금 환불,민수,-50000,KRW,전체,
```
- 참여자: 빈칸·`전체` = 모두, `이름,이름` = 그 사람만, `이름:2` = 가중치, `제외:이름` = 그 사람 빼고.
- 금액 음수 = 환불·공동 수입. `15만`처럼 써도 된다.
- 외화는 `--rates "JPY=9.21,USD=1385"`. 카드 실제 청구액(원화)을 알면 원화로 적는 것이 가장 정확하다고 알린다.

## 실행
```bash
python scripts/settle.py 경비.csv --rates "JPY=9.21" --round 100 --out 정산.xlsx
python scripts/settle.py 경비.xlsx --people "민수,지영,현우,서연"    # 지출이 없는 참가자도 포함
```
코드를 실행할 수 없으면 사람별 낸 돈·부담할 돈 표까지 계산하고 "수기 계산, 검산 필요"를 붙인다.

## 작업 절차
1. 참가자 명단을 확정한다. 표에 한 번도 안 나온 사람(돈을 안 낸 참가자)이 있으면 `--people`에 넣는다.
2. 실행 결과의 **사람별 차액 합이 0**인지 확인한다(스크립트가 맞춰 줌). 이름 오타는 스크립트가 멈추고 알려 준다.
3. 받을 돈과 낼 돈이 큰 사람부터 연결해 만든 추천 송금 목록과 단톡방 문구를 준다. 최소 횟수 보장이 필요한 경우 가능한 조합을 별도로 검증한다. 반올림 단위(기본 10원)는 모임 성격에 맞게 묻지 않고 100원으로 써도 된다.
4. "왜 내가 이만큼이야?" 질문에 답할 수 있게 그 사람이 참여한 항목만 골라 설명한다.

## 출력 형식
```text
요약: 총액 · 인원 · 송금 ○번
추천 송금 목록 (굵게)
단톡방 공유용 코드블록
사람별 표 (낸 돈 · 부담할 돈 · 차액)
파일: 정산.xlsx (내역·사람별·송금 시트)
```

## 하지 말 것
- 환율을 추측해 넣지 않는다. 모르면 사용자에게 묻거나, 카드 청구 원화 금액을 쓰자고 제안한다.
- 계좌번호를 결과에 넣지 않는다.

## 사용 예시와 연결 스킬

> 넷이 여행을 갔어. 숙소는 넷이 함께 썼고 택시는 두 명만 탔어. 누가 누구에게 얼마를 보내야 하는지 표로 정리해줘.

- `plan-trip` — 예상 예산과 실제 지출을 비교할 때
- `find-spending-leaks` — 정산 뒤 개인 지출에서 반복 결제를 확인할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_trip.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/trip-expense-settlement/examples/sample_trip.csv
- `scripts/settle.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/trip-expense-settlement/scripts/settle.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: trip-expense-settlement

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
