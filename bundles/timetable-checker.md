<!-- 스킬 번들: timetable-checker | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/timetable-checker/SKILL.md -->
---
name: timetable-checker
description: "학교 시간표(엑셀·CSV)를 코드로 검사해 교사 중복 배정, 특별실·강당 중복, 학급 칸 충돌, 기준 시수 과부족, 교사 연속·하루 수업 과다, 같은 날 같은 과목 몰림을 찾고 교사별 주간표를 만든다. 시간표 편성·변경, 강사·전담 시간 조정, 특별실 배정 확인 때 '시간표 겹치는 거 있나 봐줘', '시수 맞는지 확인', '전담 시간표 충돌', '강당 사용 겹쳐?', '시간표 바꿨는데 문제없어?'처럼 호출어가 없어도 시간표 점검이면 이 스킬을 쓴다. 호출어: 시간표검사, /시간표검사."
---

# 시간표검사

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=timetable-checker#skills)

## 목적
시간표 편성·변경 뒤 사람이 눈으로 찾기 어려운 **겹침과 시수 오류**를 코드로 전수 검사하고, 고칠 수 있는 대안을 제안한다.

## 입력 (둘 중 하나, 자동 판별)
1. **학급별 시트(넓은 표)**: 시트 이름 = 학급(`5-3`), 첫 열 = 교시, 나머지 열 = 월~금. 칸은 `수학(김철수)`, `과학(이영희,과학실)`, `수학/김철수`, `과학 이영희`.
   - 교사·장소가 없는 칸(담임 수업)은 교사 중복 검사에서 빠진다. 전담·강사·특별실 수업에만 괄호로 적으면 된다.
2. **긴 표**: `요일, 교시, 학급, 과목, 교사, 장소` 열, 한 행 = 한 수업.

기준 시수(선택): `학급, 과목, 시수` 표. 학급을 `전체`로 쓰면 모든 학급에 적용.
`.xls`, 한글 파일, 이미지 시간표는 엑셀로 옮겨 달라고 하거나, 이미지라면 AI가 긴 표 CSV로 옮긴 뒤 **사용자 확인을 받고** 검사한다.

## 실행
```bash
python scripts/timetable_check.py 시간표.xlsx
python scripts/timetable_check.py 시간표.xlsx --hours 기준시수.csv --max-consec 4 --max-day 5 --out 검사.xlsx
python scripts/timetable_check.py 시간표.csv --ignore-teacher "담임,협력강사"
```

## 결과 읽는 법
| 심각도 | 뜻 |
|---|---|
| 충돌 | 반드시 고쳐야 함: 한 교사가 같은 시간 두 학급, 한 장소에 두 학급, 한 학급 칸에 두 과목, 기준 시수 부족 |
| 확인 | 의도일 수 있음: 같은 교사·같은 과목·같은 장소(합반), 기준 시수 초과 |
| 주의 | 운영상 부담: 연속·하루 수업 과다, 같은 날 같은 과목 3시간 이상 |

`--out` 파일에는 검사 결과와 **교사별 주간표**(겹친 칸 빨간색)가 들어 있어 전담·강사에게 그대로 보낼 수 있다.

## 작업 절차
1. 실행 후 "수업 ○건 · 학급 ○개 · 교사 ○명"이 실제와 맞는지 먼저 확인한다. 적게 읽혔으면 칸 형식을 확인한다.
2. **충돌**마다 바꿀 수 있는 대안 1~2개를 제시한다. 대안은 같은 학급의 다른 칸 중 그 교사·장소가 비어 있는 칸과 맞바꾸는 방식으로 찾고, 바꾼 뒤 다시 실행해 새 충돌이 없는지 확인한다.
3. 합반·블록 수업처럼 의도된 `확인` 항목은 사용자에게 의도 여부만 묻는다.
4. 변경안이 확정되면 변경 전후 표와 관련 교사 안내 문구(짧게)를 준다.

## 출력 형식
```text
1. 요약: 충돌 ○건 · 확인 ○건 · 주의 ○건
2. 충돌 표: 내용 | 대안(맞바꿀 칸) | 대안 적용 후 재검사 결과
3. 확인 필요(의도 여부)
4. 교사 부담 표
5. 파일: 검사.xlsx
```

## 하지 말 것
- 재검사 없이 "대안을 적용하면 해결됩니다"라고 말하지 않는다.
- 기준 시수를 추측해 채우지 않는다. 학교 교육과정 편제표 값을 받는다.

예시: `examples/sample_timetable.xlsx`(학급별 시트 2개), `examples/sample_hours.csv`

## 사용 예시와 연결 스킬

> 첨부한 시간표에서 교사나 특별실이 같은 시간에 중복 배정된 곳과 시수가 부족한 과목을 찾아줘.

> 세 아이 학원 시간표를 넣을게. 데려다줄 차가 한 대뿐인데 같은 시간에 겹치는 곳을 찾아줘.

- `build-work-checklist` — 발견한 시간표 오류를 담당자별 수정 목록으로 넘길 때
- `calendar-ics-maker` — 확정한 일정만 캘린더 파일로 저장할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_hours.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/timetable-checker/examples/sample_hours.csv
- `examples/sample_timetable.xlsx`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/timetable-checker/examples/sample_timetable.xlsx
- `scripts/timetable_check.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/timetable-checker/scripts/timetable_check.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: timetable-checker

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
