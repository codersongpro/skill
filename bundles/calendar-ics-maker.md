<!-- 스킬 번들: calendar-ics-maker | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/calendar-ics-maker/SKILL.md -->
---
name: calendar-ics-maker
description: "학사일정표·가정통신문 일정·학원/가족 일정·연수 일정을 캘린더 파일(.ics)로 바꿔 구글·애플·아웃룩·삼성 캘린더에 한 번에 등록하게 한다. '2026. 3. 2.(월)', '3/16~3/20', '오후 2시~4시'처럼 제각각인 날짜·시간을 코드로 해석하고, 알림(하루 전 등), 기간 일정, 대상별(엄마·아빠·첫째, 학년별) 파일 나누기를 지원한다. '이 일정 캘린더에 넣어줘', '학사일정 구글캘린더로', '가정통신문 일정 등록', '한꺼번에 캘린더 등록', 'ics 만들어줘'처럼 호출어가 없어도 일정을 캘린더로 옮기는 요청이면 이 스킬을 쓴다. 일정 충돌 조정은 coordinate-family-schedule을 쓴다. 호출어: 캘린더변환, /캘린더변환."
---

# 캘린더변환

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=calendar-ics-maker#skills)

## 목적
일정을 하나씩 캘린더 앱에 입력하는 대신, **파일 하나를 가져오기로 한 번에 등록**한다.

## 입력
표(CSV·XLSX)면 그대로 쓴다. 가정통신문·학사일정 문서·사진·메시지면 AI가 아래 표로 옮기고, **사용자에게 표를 보여 주고 확인받은 뒤** 변환한다.
```csv
날짜,제목,시작,종료,장소,메모,대상
2026. 3. 2.(월),입학식,10:00,11:30,강당,"실내화 지참",첫째
3/16~3/20,상담 주간,,,,,엄마
3월 24일,현장체험학습,8:30,15:00,과학관,도시락,첫째
```
- 시간이 없으면 종일 일정, 종료가 없으면 시작 + 60분(`--duration`).
- 연도가 없는 날짜는 `--year`(기본: 올해). 학년도가 해를 넘기면(2월) 연도를 적어 둔다.
- `오후 2시~4시`, `14:00-15:30`처럼 시작 칸에 범위를 써도 된다. 오전·오후가 없는 `2시~4시`의 종료는 오후로 맞춘다.

## 실행
```bash
python scripts/make_ics.py 일정.csv --year 2026 --check                    # 해석 결과만 확인
python scripts/make_ics.py 학사일정.xlsx --year 2026 --alarm 1440 --out 학사일정.ics
python scripts/make_ics.py 가족일정.csv --split 대상 --alarm 60 --outdir 캘린더   # 사람별 파일
```
코드를 실행할 수 없으면 .ics를 손으로 만들지 않는다(형식 오류 위험). 일정 표만 정리해 주고, 캘린더 앱에 직접 입력하거나 코드 실행 환경에서 다시 요청하도록 안내한다.

## 작업 절차
1. 먼저 `--check`로 해석 결과 표를 사용자에게 보여 준다. 요일이 함께 표시되므로 원문 요일과 다르면 연도 오류다.
2. `확인 필요`(읽지 못한 날짜, 없는 날짜, 종료가 시작보다 빠름)를 고친 뒤 파일을 만든다.
3. 가져오기 방법을 짧게 안내한다.
   - 구글 캘린더(PC 웹): 설정 → 가져오기/내보내기 → 파일 선택 → 추가할 캘린더 선택. **새 캘린더를 하나 만들어 거기에 넣으면** 나중에 통째로 지울 수 있다.
   - 아이폰·맥: 파일을 열면 캘린더 앱이 추가 여부를 묻는다.
   - 아웃룩: 파일 → 열기 및 내보내기 → 가져오기/내보내기 → iCalendar.
   - 갤럭시: 삼성 캘린더는 .ics 직접 가져오기가 제한적이므로 구글 캘린더에 넣고 동기화한다.
4. 같은 파일을 두 번 가져오면 앱에 따라 중복될 수 있다고 알린다(일정마다 고정 UID를 넣어 두었지만 앱마다 처리가 다르다).

## 출력 형식
```text
해석 결과 표 (날짜·요일 · 시간 · 제목 · 장소)
확인 필요 항목
파일: ○○.ics (또는 대상별 파일 목록)
가져오기 방법 2~3줄
```

## 하지 말 것
- 원문에 없는 시간·장소를 채우지 않는다. 모르면 종일 일정으로 둔다.
- 학생 이름·연락처를 일정 제목에 넣지 않는다(공유 캘린더에 노출될 수 있음).

예시: `examples/sample_schedule.csv`

## 사용 예시와 연결 스킬

> 첨부한 학원 시간표를 아이폰 캘린더에 넣을 수 있는 파일로 만들어줘. 매주 같은 수업은 반복 일정으로 등록되게 해줘.

- `coordinate-family-schedule` — 파일을 만들기 전에 가족 일정 충돌을 해결할 때
- `plan-trip` — 여행에서 확정해둔 일정만 캘린더로 정리할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_schedule.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/calendar-ics-maker/examples/sample_schedule.csv
- `scripts/make_ics.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/calendar-ics-maker/scripts/make_ics.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: calendar-ics-maker

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
