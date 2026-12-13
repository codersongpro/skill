<!-- 스킬 번들: field-trip-manager | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/field-trip-manager/SKILL.md -->
---
name: field-trip-manager
description: "체험학습관리: 교외체험학습 신청 현황으로 학생별 사용 수업일수(주말·공휴일·휴업일 제외)와 남은 일수를 계산하고, 연간 한도 초과, 신청 기한 지남, 보고서 미제출·지연, 기간 겹침을 찾아 담임이 확인할 목록을 만든다. 학부모 안내 문자와 보고서 독촉 문구도 쓴다. '체험학습 며칠 남았어?', '보고서 안 낸 학생', '가족여행 신청서 점검', '교외체험학습 일수 계산'처럼 호출어가 없어도 교외체험학습 관리면 이 스킬을 쓴다. 호출어: 체험학습관리."
---

# 교외체험학습 관리

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=field-trip-manager#skills)

담임이 학기 말·학년 말에 손으로 세던 체험학습 일수와 보고서 제출을 한 번에 점검한다.
일수 계산은 반드시 스크립트로 한다. 주말과 공휴일을 빼먹기 쉽기 때문이다.

## 준비물

| 파일 | 필요한 열 | 비고 |
|---|---|---|
| 신청 현황 | 번호, 시작일, 종료일 | 선택: 이름, 유형, 신청일, 보고서제출일(또는 보고서 예/아니오) |
| 휴업일 (선택) | 날짜 | 재량휴업일·방학처럼 수업이 없는 날. 2026년 공휴일은 내장 |

예시: `examples/sample_trips.csv`, `examples/sample_holidays.csv`
날짜는 `2026-11-03`, `2026.11.3`, `11/3`(연도는 기준일 연도) 모두 읽는다.

## 명령

```bash
python scripts/fieldtrip.py 신청현황.csv --today 2026-11-20
python scripts/fieldtrip.py 신청현황.xlsx --limit 20 --apply-before 3 --report-within 7 --max-once 10 \
  --holidays 휴업일.csv --out 체험학습점검.xlsx
```

| 옵션 | 뜻 | 기본 |
|---|---|---|
| `--limit` | 연간 허용 수업일수 | 20 (**학교 규정 확인 필요**) |
| `--max-once` | 1회 최대 수업일수 | 없음 |
| `--apply-before` | 시작 며칠(수업일) 전까지 신청 | 3 |
| `--report-within` | 끝난 뒤 며칠(수업일) 안에 보고서 | 7 |
| `--rules-confirmed` | 한도·기한·학사일정을 실제 학교 규정과 대조했을 때 지정 | 잠정 집계 |

## 절차

1. **학교 규정 확인**: 연간 한도, 1회 한도, 신청·보고서 기한을 묻는다. 규정·학사일정이 확인되면 그 값을 옵션에 넣고 `--rules-confirmed`를 지정한다. 미확인 상태의 결과는 잠정으로 안내한다.
2. **실행**: 이름은 기본으로 가려진다(김○○). 교사 확인용일 때만 `--show-names`.
3. **결과 정리**: 확인할 학생 → 학생별 일수 표 순서.
4. **후속 문안** (요청 시):
   - 보고서 독촉 문자: 기한, 제출 방법, 미제출 시 출결 처리가 바뀔 수 있다는 점을 짧게.
   - 남은 일수 안내: "올해 남은 교외체험학습 가능 일수는 ○일입니다."
   - 학생 이름 대신 `○○ 학부모님`을 쓴다.

## 판단 포인트

- 수업일만 센다. 주말·공휴일·휴업일에 걸친 날은 일수에 넣지 않는다.
- 기준일까지 지난 수업일은 ‘사용’, 이후는 ‘예정’으로 집계한다. 진행 중인 신청도 기준일로 나눈다. 한도는 고유 수업일의 합계로 판단하되, 기간이 겹치는 신청은 교사에게 따로 표시한다.
- 보고서 미제출이면 해당 기간 출결(인정 결석) 처리가 맞는지 NEIS에서 확인하라고 안내한다.
- 기간이 겹치면 중복 신청일 가능성이 높다. 일수가 두 번 세어졌을 수 있다.
- 공휴일 목록은 정부 발표·학교 학사일정과 다를 수 있다 (확인 필요).

## 하지 말 것

- 실명이 든 결과를 학급 단체방·게시판용으로 만들지 않는다.
- 신청 승인·불승인을 대신 결정하지 않는다. 규정 위반 가능성만 알린다.
- 가정 사정(여행지·사유)을 결과에 옮겨 적지 않는다.

## 사용 예시와 연결 스킬

> 이 신청표에서 학생별 남은 체험학습 일수와 기한이 지난 보고서를 찾아줘.

> 올해 가족여행으로 쓴 체험학습 날짜를 넣을게. 우리 아이 남은 일수와 겨울방학 전에 며칠 더 쓸 수 있는지 알려줘.

- `songpro-hakbumo` — 보고서 기한이나 남은 일수를 보호자에게 안내할 때
- `build-work-checklist` — 누락 서류와 후속 출결 확인을 목록으로 정리할 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `examples/sample_holidays.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/field-trip-manager/examples/sample_holidays.csv
- `examples/sample_trips.csv`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/field-trip-manager/examples/sample_trips.csv
- `scripts/fieldtrip.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/field-trip-manager/scripts/fieldtrip.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: field-trip-manager

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
