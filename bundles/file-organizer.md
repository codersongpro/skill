<!-- 스킬 번들: file-organizer | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/file-organizer/SKILL.md -->
---
name: file-organizer
description: "내 컴퓨터의 폴더를 코드로 안전하게 정리한다. 사진·영상을 촬영일(EXIF) 기준 연/월 폴더로 나누고 날짜 이름으로 바꾸기, 다운로드 폴더를 문서·이미지·영상·압축·설치파일로 분류, 내용이 같은 중복 파일 찾기, 규칙대로 이름 일괄 변경, 정리 되돌리기. 기본은 미리보기이고 삭제는 하지 않는다. '사진 날짜별로 정리해줘', '다운로드 폴더 정리', '중복 사진 찾아줘', '파일 이름 한꺼번에 바꿔줘', '폰 백업 사진 정리'처럼 호출어가 없어도 로컬 파일 정리 요청이면 이 스킬을 쓴다. 호출어: 파일정리, /파일정리."
---

# 파일정리

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=file-organizer#skills)

## 목적
수백~수천 개 파일을 손으로 옮기지 않고, **미리보기 → 확인 → 실행 → 필요하면 되돌리기** 순서로 안전하게 정리한다.

## 실행 환경 (먼저 확인)
- 사용자의 **자기 컴퓨터 폴더**를 다루므로 Claude Code·로컬 터미널처럼 그 컴퓨터에서 코드를 실행할 수 있어야 한다.
- 채팅(웹)만 쓰는 환경이면 파일을 직접 옮길 수 없다. 사용자가 자기 PC에서 실행할 명령을 정확히 적어 준다. Windows는 `python`, macOS는 `python3`.
- 사진 촬영일 읽기에는 Pillow가 필요하다(`pip install pillow`). 없으면 수정일을 쓴다.

## 명령
```bash
python scripts/organize_files.py photos "D:/사진/폰백업"                       # 미리보기
python scripts/organize_files.py photos "D:/사진/폰백업" --dest "D:/사진/정리" --apply
python scripts/organize_files.py types  "C:/Users/나/Downloads" --apply         # 종류별 폴더
python scripts/organize_files.py dupes  "D:/사진"                                # 중복 찾기만
python scripts/organize_files.py dupes  "D:/사진" --move --apply                 # 중복을 _중복 폴더로
python scripts/organize_files.py rename "D:/수업자료" --pattern "{date}_{name}" --apply
python scripts/organize_files.py undo   "D:/사진/정리/정리기록_20260308_101500.csv" --apply
```
- `photos`: 촬영일(EXIF) → 파일명 속 날짜(`IMG_20260308_101500`) → 수정일 순으로 날짜를 정해 `YYYY/YYYY-MM/YYYYMMDD_HHMMSS.jpg`로 옮긴다. 이름은 그대로 두려면 `--keep-names`.
- `types`: 맨 위 폴더의 파일만 분류한다(하위 폴더는 건드리지 않음). `--by-month`로 월별 하위 폴더 추가.
- `rename` 패턴: `{date}` `{time}` `{name}` `{n}`(001) `{parent}`.

## 안전 규칙 (스크립트가 지키는 것)
- `--apply`가 없으면 아무것도 옮기지 않는다. **항상 미리보기 결과를 사용자에게 보여 주고 확인을 받은 뒤** `--apply`를 붙인다.
- 삭제 기능이 없다. 중복도 `_중복` 폴더로 옮길 뿐이며, 비우는 것은 사용자가 직접 한다.
- 같은 이름이 있으면 `_2`, `_3`을 붙이고 덮어쓰지 않는다.
- 실행할 때마다 `정리기록_날짜시간.csv`를 남기며 `undo`로 되돌린다.
- 홈 폴더 전체, 드라이브 최상위(`C:\`)는 거부한다. 숨김 폴더(`.git` 등)와 시스템 파일은 건너뛴다.

## 작업 절차
1. 정리할 폴더와 원하는 결과(날짜별/종류별/중복 정리/이름 규칙)를 확인한다. 클라우드 동기화 폴더(OneDrive·구글드라이브)는 대량 이동 때 동기화가 오래 걸린다고 알린다.
2. 사진 정리라면 `dupes`를 먼저 돌려 같은 사진이 몇 개인지 보여 준다.
3. 미리보기를 실행하고 요약(대상 수, 날짜 출처: EXIF·파일명·수정일 비율, 예시 경로 5개)을 보여 준다. 수정일 비율이 높으면 "백업·복사 때 날짜가 바뀌었을 수 있다"고 알린다.
4. 사용자가 확인하면 `--apply`로 실행하고, 되돌리기 명령을 함께 준다.

## 하지 말 것
- 사용자 확인 없이 `--apply`를 실행하지 않는다.
- `rm`, `del` 같은 삭제 명령을 대신 제안하지 않는다. 지우는 것은 사용자가 직접 확인하고 한다.
- 파일 내용(문서 본문, 사진)을 열어 보거나 외부로 보내지 않는다. 이름·크기·날짜·해시만 쓴다.

## 사용 예시와 연결 스킬

> 이 사진 폴더를 날짜별로 나눌 계획과 중복 후보만 먼저 보여줘.

> 아이 태어나서부터 찍은 사진 2만 장이야. 연도·월별로 나누고 연속 촬영본은 중복 후보로만 모아줘. 되돌릴 수 있게.

- `automation-advisor` — 새 파일을 넣을 때마다 같은 분류를 반복하고 싶을 때
- `prepare-secondhand-sale` — 정리한 상품 사진으로 판매 자료를 만들 때


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `scripts/organize_files.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/file-organizer/scripts/organize_files.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: file-organizer

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
