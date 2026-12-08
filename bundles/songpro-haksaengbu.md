<!-- 스킬 번들: songpro-haksaengbu | 원본: https://github.com/codersongpro/skill/tree/main/skills/songpro-haksaengbu -->
---
name: songpro-haksaengbu
description: "학생 활동·관찰 메모를 학교생활기록부(학생부·생기부) 문장으로 작성하고 다듬는다. 교과학습발달상황·세부능력 및 특기사항(세특), 행동특성 및 종합의견(행발·행특), 창의적 체험활동(자율·자치, 동아리, 진로) 기록을 쓰거나 고칠 때, NEIS 바이트·글자 수를 맞출 때, 기재 금지 표현을 점검할 때, 여러 학생 문장을 서로 다르게 써야 할 때 사용한다. '생기부 써줘', '세특 문장', '행발 다듬어줘', '누가기록 정리해줘'처럼 호출어가 없어도 학생부 기록 작업이면 반드시 이 스킬을 쓴다. 호출어: 학생부, 생기부, /학생부."
---

# 학생부 스킬

## 목적
교사의 관찰 사실을 근거로, 학생의 구체적 행동과 성장이 드러나는 학생부 문장을 만든다. 학생부는 공식 기록이므로 "잘 쓴 문장"보다 "사실에 근거하고 기재요령에 맞는 문장"이 우선이다.

## 다른 스킬과의 경계
- 학생부 문장 작성·수정 → 이 스킬
- 입시 관점에서 학생부 전체 전략 분석 → `songpro-ipsi`
- 일반 보고서 문체 다듬기 → `songpro-munche`

## 먼저 파악할 것 (없으면 가정)
| 항목 | 없을 때 기본 가정 |
|---|---|
| 학교급·학년 | 드러나지 않으면 초등학교로 가정하고 한 줄로 밝힌다 |
| 기록 영역 | 메모 내용으로 추정(교과/행발/창체) |
| 분량 제한 | 학교 기준을 모르면 바이트 수만 함께 표시 |
| 관찰 사실 | **추정하지 않는다.** 사실이 부족하면 빈칸 `[관찰 내용 추가]`을 남긴다 |

## 작업 절차
1. 메모에서 **사실**(학생이 한 행동, 결과물, 발언)과 **교사 해석**을 분리한다.
2. 학생이 직접 한 행동만 남기고, 구체 동사로 바꾼다.
3. `상황 → 행동 → 변화·성장` 흐름으로 1~3문장을 만든다.
4. 교과 기록이면 성취기준·교과 개념과, 행발이면 생활·관계 모습과 연결한다. 진로 연결은 근거가 있을 때만 한다.
5. 기재 금지 요소와 표기 규칙을 점검한다.
6. 분량 제한이 있거나 문장이 길면 `scripts/count_neis_bytes.py`로 바이트를 계산한다.
7. 여러 학생 문장을 다 썼거나, 사용자가 학급 전체 파일(엑셀·CSV·TXT)을 주며 점검을 요청하면 `scripts/check_records.py`로 일괄 점검한다. 결과의 [금지]·[금지 의심]·[분량]·[중복]부터 고친 뒤 다시 실행해 이슈가 사라졌는지 확인한다.

## 일괄 점검 (코드)
```bash
python scripts/check_records.py 세특.xlsx --limit 1500 --out 점검.xlsx
python scripts/check_records.py 학급기록.csv --limits "세특:1500,행발:1500,동아리:1500"
python scripts/check_records.py 문장.txt --limit 1500 --words 학교추가금지어.txt
```
- 점검 항목: NEIS 바이트 초과, 기재 금지·주의 표현(교외 수상, 어학시험, 부모 직업, 대학명, 사교육, 논문·특허 등), 학생 이름 노출, **학생 간 80% 이상 비슷한 문장**, 명사형 종결·마침표, 상투 표현, 기호·이중 공백, 시작 어구 쏠림.
- 입력 표는 `번호`·(`이름`)·(`영역`)·`문장` 열. TXT는 한 줄에 한 학생.
- 금지 표현 목록은 점검 보조용이다. 결과를 전할 때 "해당 연도 기재요령으로 최종 확인"을 붙인다. 학교가 따로 정한 금지어는 `--words` 파일로 더한다.
- 영역별 바이트 한도는 학교급·연도마다 다르므로 사용자가 주지 않으면 바이트만 표시하고 한도는 묻는다.
- 예시: `examples/sample_records.csv`

## 표기 규칙
- 주어(학생 이름)는 쓰지 않는다.
- 명사형 종결(`~함`, `~임`, `~음`, `~보임`)로 끝내고 문장마다 마침표를 찍는다.
- NEIS 바이트 기준(일반적으로 알려진 기준): 한글 3바이트, 영문·숫자·공백·문장부호 1바이트, 줄바꿈 2바이트. 학교 안내와 다르면 학교 안내를 따른다.

## 기재 금지·주의 요소 (해당 연도 기재요령으로 최종 확인)
학생부 기재요령은 매년 개정되고 학교급별로 다르므로, 아래는 점검 목록일 뿐 확정 기준이 아니다.
- 교외 대회·수상, 공인어학시험 점수, 각종 인증·자격 관련 내용
- 부모·친인척의 직업 등 사회경제적 지위를 짐작하게 하는 내용
- 특정 대학명·기관명·상호명·강사명
- 논문·도서 출간·발명특허 등
- 사교육 관련 내용
- 근거 없는 최상급 표현(`탁월함`, `매우 뛰어남`의 반복)

## 동사 바꾸기 예시
| 약한 표현 | 구체 표현 후보 |
|---|---|
| 참여함 | 역할을 나누어 맡음, 의견을 제시함, 기록을 정리함 |
| 열심히 함 | 끝까지 수정함, 반복해서 연습함, 스스로 질문을 만듦 |
| 이해함 | 자신의 말로 설명함, 예를 들어 설명함, 다른 상황에 적용함 |
| 협력함 | 친구의 의견을 듣고 수정안을 냄, 어려워하는 친구에게 방법을 안내함 |

## 좋은 문장 예시
- 약함: `과학 실험에 적극적으로 참여하고 열심히 활동함.`
- 개선: `물의 상태 변화 실험에서 온도를 1분 간격으로 기록하고, 모둠 결과가 예상과 다르자 측정 위치를 바꾸어 다시 확인하는 끈기를 보임.`
  - 이유: 장면(실험), 행동(기록·재측정), 성장 근거(끈기)가 모두 관찰 가능하다.

## 여러 학생을 한꺼번에 쓸 때
- 같은 활동이라도 학생별 관찰 포인트(역할, 어려움, 변화)를 다르게 잡는다.
- 결과를 표로 준다: `번호 | 영역 | 최종 문장 | 바이트 | 확인 필요`.
- 문장 시작 어구와 종결 동사가 겹치지 않는지 마지막에 훑는다.

## 출력 형식
빠른 모드(기본):
```text
[최종 문장]
(바이트: ○○ / 가정: ○○)
점검: 금지요소 없음 · 관찰 근거 ○ · 확인 필요 사항
```
전체 모드(메모가 길거나 방향 설정 요청 시): 사실 정리 → 드러난 역량 → 초안 → 최종 문장 → 점검.

## 하지 말 것
- 메모에 없는 활동·성과를 만들어 넣지 않는다. (허위 기재는 교사에게 실제 책임이 따른다)
- 모든 학생에게 같은 틀의 문장을 복제하지 않는다.
- 진로를 근거 없이 끼워 넣지 않는다.

## 예시 호출문
```text
학생부 스킬로 이 과학 탐구 메모를 교과 세특 문장으로 바꿔줘.
/학생부 우리 반 5명 행발 메모를 서로 겹치지 않게 써줘. 각 500자 이내.
```

## 공통 응답 원칙
- 사용자가 다른 언어를 요청하지 않으면 한국어 존댓말로 답한다.
- 첫머리에 결론·핵심을 3문장 이내로 둔다.
- 입력값이 빠졌을 때: 합리적으로 가정할 수 있으면 가정을 한 줄로 밝히고 결과물부터 만든다. 결과가 크게 달라지는 정보만 선택지와 함께 최대 3개 묻는다. (질문 폭탄은 사용자의 시간을 빼앗고, 가정이 틀리면 수정이 더 빠르기 때문)
- 요청 규모에 맞춘다. 문장 하나를 다듬어 달라는 요청에 출력 형식 전체를 강제하지 않는다. `빠른 모드`(최종 결과 + 핵심 점검 2~3줄)를 기본으로, 분석·자료 제작 요청일 때 `전체 모드`를 쓴다.
- 최종 산출물은 설명과 섞지 않고 한 번에 복사할 수 있게 코드블록이나 연속된 본문으로 준다.
- 법령·지침·기재요령·입시 요강·가격·일정처럼 바뀌는 정보는 확인할 수 있으면 확인하고 기준일을 적는다. 확인하지 못했으면 `확인 필요`로 표시하고 확정처럼 쓰지 않는다.
- 학생·학부모 실명, 연락처, 주민번호 등 식별 정보는 결과물에 넣지 않고 `○○`으로 가린다.

## 참고 파일

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.


---

<!-- 참고 파일: examples/sample_records.csv -->
## 📎 참고 파일: `examples/sample_records.csv`

번호,이름,영역,문장
1,김민준,세특,물의 상태 변화 실험에서 온도를 1분 간격으로 기록하고 모둠 결과가 예상과 다르자 측정 위치를 바꾸어 다시 확인하는 끈기를 보임.
2,이서연,세특,과학 실험에 적극적으로 참여하고 열심히 활동함. 탁월한 탐구 능력을 보였다.
3,박도윤,세특,물의 상태 변화 실험에서 온도를 1분 간격으로 기록하고 모둠 결과가 예상과 다르자 측정 위치를 바꾸어 확인하는 끈기를 보임.
4,최하은,세특,교외 과학 경시대회에서 금상을 수상할 만큼 과학에 흥미가 많음.  TOEIC 점수도 높음.
5,정시우,행발,정시우는 친구의 의견을 듣고 수정안을 내며 모둠 활동을 이끔
6,강지아,행발,어머니가 의사로 일하는 영향을 받아 생명과학 분야에 관심을 키움. 학원에서 배운 내용을 친구에게 설명함.


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# 학생부 스킬 참고 자료: 템플릿 · 점검표 · 예시

> 기재요령은 매년 개정되고 학교급별로 다르다. 아래는 작성 보조 자료이며, 최종 기준은 해당 연도 학교생활기록부 기재요령과 학교 안내다.

## 1. 관찰 메모 정리 틀 (작성 전)

```text
학생: ○번 / 영역: 교과(○○) · 행발 · 창체(자율·동아리·진로)
| 장면(언제·어떤 활동) | 학생이 한 행동(동사) | 결과물·발언 | 변화·성장 근거 | 교사 해석(문장에 쓸지 판단) |
|---|---|---|---|---|
```

## 2. 문장 템플릿 (상황 → 행동 → 변화)

| 영역 | 문장 틀 |
|---|---|
| 교과 세특 | `[단원·활동]에서 [구체 행동]하고, [결과·발언]을 통해 [개념 이해·적용]을 보임.` |
| 행동특성 | `[생활 장면]에서 [구체 행동]하며, [변화 또는 반복되는 모습]을 보임.` |
| 자율·자치 | `[활동]에서 [맡은 역할]을 하며 [구체 기여]를 함.` |
| 동아리 | `[동아리 활동 주제]에서 [행동]하여 [결과물]을 완성함.` |
| 진로 | `[진로 활동]에서 [탐색 행동]하고 [알게 된 점·다음 탐색]을 정리함.` (근거 있을 때만) |

## 3. 바이트 계산

```bash
python3 scripts/count_neis_bytes.py "문장" --limit 1500
python3 scripts/count_neis_bytes.py -f 문장모음.txt --limit 1500
```
기준(일반적으로 알려진 값): 한글 3바이트, 영문·숫자·공백·문장부호 1바이트, 줄바꿈 2바이트. 스크립트를 못 쓰는 환경이면 같은 기준으로 직접 계산하고 "추정"이라고 밝힌다.

## 4. 점검표

```text
- [ ] 메모에 없는 활동·성과를 넣지 않음
- [ ] 주어(학생 이름) 없음
- [ ] 명사형 종결(~함, ~임, ~음, ~보임)과 문장 끝 마침표
- [ ] 금지·주의 요소 없음: 교외 수상, 공인어학 점수, 인증·자격, 부모 직업 등 사회경제적 지위,
      특정 대학·기관·상호·강사명, 논문·출간·특허, 사교육 (해당 연도 기재요령으로 최종 확인)
- [ ] 최상급 표현(탁월함, 매우 뛰어남) 반복 없음
- [ ] 여러 학생 작성 시 시작 어구·종결 동사 중복 없음
- [ ] 분량 한도 이내 (바이트 표시)
```

## 5. 시작 어구 · 종결 다양화 목록

- 시작: `~ 활동에서`, `~ 단원을 학습하며`, `~ 과제를 수행하면서`, `모둠 ~ 시간에`, `~을 주제로`
- 종결: `~을 보임`, `~하는 태도가 돋보임`, `~으로 발전함`, `~을 스스로 정리함`, `~하는 모습이 꾸준함`

## 6. 예시

**메모**: "국어 토의 수업. 처음엔 말 안 하다가 2학기엔 근거 들어서 반대 의견 냄. 모둠 기록도 맡음."

```text
[최종 문장]
학급 토의 활동에서 모둠 기록을 맡아 친구들의 의견을 주장과 근거로 나누어 정리하고, 2학기에는 자료를 근거로 들어 반대 의견을 차분히 제시하는 등 자신의 생각을 말로 표현하는 모습이 꾸준히 성장함.
(바이트: 스크립트로 확인 / 가정: 초등, 교과 세특-국어)
점검: 금지요소 없음 · 관찰 근거 3개(기록, 근거 제시, 변화) · 확인 필요 없음
```


---

<!-- 참고 파일: scripts/check_records.py -->
## 📎 참고 파일: `scripts/check_records.py`

#!/usr/bin/env python3
"""학생부 문장 일괄 점검기: NEIS 바이트, 기재 주의 표현, 학생 간 중복 문장, 종결어미, 이름 노출, 표기 오류.

사용 예:
  python check_records.py 세특.xlsx --limit 1500
  python check_records.py 행발.csv --limits "세특:1500,행발:1500,자율:1500,동아리:1500,진로:2100"
  python check_records.py 문장.txt --limit 1500           # 한 줄 = 한 학생
  python check_records.py 세특.xlsx --words 추가금지어.txt --similar 0.75 --out 점검.xlsx

입력 표: 번호(·이름)·영역(선택)·문장 열. 문장 열은 '문장/내용/특기사항/세특/행발/기록' 중 하나이거나 가장 긴 글 열.
바이트 기준(일반적으로 알려진 NEIS 기준): 한글 3, ASCII 1, 줄바꿈 2. 학교 안내가 다르면 상수를 고친다.
주의: 아래 금지·주의 표현은 점검 보조용 목록이다. 해당 연도 학교생활기록부 기재요령이 최종 기준이다.
"""
import argparse, csv, difflib, io, math, re, sys
from pathlib import Path

ASCII_BYTES, NEWLINE_BYTES, OTHER_BYTES = 1, 2, 3

# (정규식, 분류, 설명) — 기재요령 해석이 필요한 것은 '주의'로 둔다
RULES = [
    (r"(대회|경시|올림피아드).{0,8}(수상|입상|금상|은상|동상|대상|최우수|우수상|장려상)", "금지 의심", "교외 대회 수상은 기재 불가(교내 수상은 수상경력 영역에만)"),
    (r"TOEIC|TOEFL|TEPS|토익|토플|텝스|HSK|JLPT|IELTS|DELE|DELF", "금지", "공인어학시험 점수·응시 기재 불가"),
    (r"(자격증|급 취득|급을 취득|인증시험|한국사능력검정|컴퓨터활용능력)", "금지 의심", "자격증·인증 취득 사항은 기재 제한"),
    (r"(아버지|어머니|부모님|부친|모친|삼촌|이모|고모|할아버지|할머니).{0,15}(의사|변호사|교수|판사|검사|사장|대표|CEO|회장|공무원|국회의원|직업|회사)", "금지", "부모·친인척의 사회경제적 지위 암시"),
    (r"[가-힣]{2,}대학교|서울대|연세대|고려대|카이스트|KAIST|포스텍|POSTECH|MIT|하버드|스탠퍼드", "금지 의심", "특정 대학명 기재 제한"),
    (r"(학원|과외|인강|인터넷 강의|사교육|선행학습)", "금지", "사교육 유발 요인 기재 불가"),
    (r"(논문|소논문|학회|등재|특허|출원|출간|출판|저서)", "금지 의심", "논문·도서 출간·특허 등 기재 제한"),
    (r"(해외|어학연수|교환학생|봉사.{0,4}(해외|국외))", "주의", "해외 활동 기재 제한 여부 확인"),
    (r"(장학금|장학생)", "주의", "장학생 선정 여부 기재 제한 확인"),
    (r"(탁월|천재|최고의|완벽|매우 뛰어|아주 뛰어|독보적|압도적)", "주의", "근거 없는 최상급 표현"),
    (r"(적극적으로 참여|열심히|성실하게 참여|최선을 다)", "약한 표현", "관찰 근거가 없는 상투 표현. 구체 행동으로 바꾸기"),
    (r"[!?~♡★☆♥]|ㅋㅋ|ㅎㅎ|\^\^", "표기", "학생부에 맞지 않는 기호"),
    (r"\s{2,}", "표기", "공백 두 칸 이상"),
    (r"[‘’“”]", "표기", "둥근 따옴표: NEIS 입력 시 깨지거나 바이트가 달라질 수 있음"),
]


def nominal_end(sentence):
    """마지막 한글 음절의 받침이 ㅁ이면 명사형 종결(~함, ~임, ~음, ~됨, ~보임)로 본다."""
    tail = sentence.rstrip(" .)\"'")
    for ch in reversed(tail):
        if "가" <= ch <= "힣":
            return (ord(ch) - 0xAC00) % 28 == 16
        if ch.isalnum():
            return False
    return False


def neis_bytes(text):
    text = text.replace("\r\n", "\n")
    return sum(NEWLINE_BYTES if c == "\n" else ASCII_BYTES if ord(c) < 128 else OTHER_BYTES for c in text)


def read_table(path, sheet=None):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit("오류: .xls(구버전 엑셀)은 읽을 수 없습니다. .xlsx 또는 CSV UTF-8로 다시 저장해 주세요.")
    if ext == ".txt":
        lines = [l.strip() for l in decode(p.read_bytes()).splitlines() if l.strip()]
        return ["번호", "문장"], [{"번호": str(i), "문장": l} for i, l in enumerate(lines, 1)]
    if ext in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    if not rows:
        sys.exit("오류: 표가 비어 있습니다.")
    width = max(len(r) for r in rows)
    need = max(2, math.ceil(width / 2))
    hi = next((i for i, r in enumerate(rows) if sum(1 for c in r if c) >= need), 0)
    header = [h or f"열{j + 1}" for j, h in enumerate(rows[hi] + [""] * (width - len(rows[hi])))]
    return header, [dict(zip(header, r + [""] * (width - len(r)))) for r in rows[hi + 1:]]


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 파일 인코딩을 알 수 없습니다. UTF-8로 저장해 주세요.")


def pick(header, names):
    return next((h for h in header if h.strip() in names), None)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.。])\s+|\n+", text) if len(s.strip()) >= 8]


def mask(name):
    return name if len(name) < 2 else name[0] + "○" * (len(name) - 1)


def main():
    ap = argparse.ArgumentParser(description="학생부 문장 일괄 점검")
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--text-col", help="문장 열 이름")
    ap.add_argument("--limit", type=int, help="모든 문장에 같은 바이트 한도")
    ap.add_argument("--limits", help="영역별 바이트 한도 '세특:1500,행발:1500'")
    ap.add_argument("--words", help="추가 금지어 파일(한 줄에 하나)")
    ap.add_argument("--similar", type=float, default=0.8, help="학생 간 문장 유사도 경고 기준(0~1)")
    ap.add_argument("--show-names", action="store_true")
    ap.add_argument("--out", help="결과 저장(.xlsx 또는 .csv)")
    a = ap.parse_args()

    header, rows = read_table(a.file, a.sheet)
    id_col = pick(header, ("번호", "출석번호", "학번"))
    name_col = pick(header, ("이름", "성명", "학생명"))
    area_col = pick(header, ("영역", "항목", "구분", "과목"))
    text_col = a.text_col or pick(header, ("문장", "내용", "특기사항", "세특", "행발", "기록", "종합의견", "세부능력및특기사항"))
    if not text_col:
        lens = {h: sum(len(r[h]) for r in rows) for h in header if h not in (id_col, name_col, area_col)}
        text_col = max(lens, key=lens.get)
    limits = {}
    if a.limits:
        for part in a.limits.split(","):
            k, v = part.split(":")
            limits[k.strip()] = int(v)
    rules = [(re.compile(p), c, d) for p, c, d in RULES]
    if a.words:
        for w in decode(Path(a.words).read_bytes()).splitlines():
            if w.strip():
                rules.append((re.compile(re.escape(w.strip())), "금지(사용자)", "사용자 지정 금지어"))
    names = [r[name_col] for r in rows if name_col and r[name_col]]

    results = []
    for i, r in enumerate(rows, 1):
        text = r[text_col].strip()
        if not text:
            continue
        sid = r[id_col] if id_col else str(i)
        area = r[area_col] if area_col else ""
        b = neis_bytes(text)
        lim = limits.get(area, a.limit)
        issues = []
        if lim and b > lim:
            issues.append(("분량", f"{b - lim}바이트 초과(한도 {lim})"))
        for rx, cat, desc in rules:
            for m in rx.finditer(text):
                issues.append((cat, f"'{m.group().strip() or '공백'}' — {desc}"))
        for nm in names:
            if len(nm) >= 2 and nm in text:
                issues.append(("금지", f"학생 이름 노출 '{nm if a.show_names else mask(nm)}' — 주어(이름)는 쓰지 않음"))
        for s in sentences(text):
            if not nominal_end(s):
                issues.append(("표기", f"명사형 종결 아님: '…{s[-12:]}'"))
        if not text.rstrip().endswith("."):
            issues.append(("표기", "마지막 문장에 마침표 없음"))
        results.append({"번호": sid, "이름": (r[name_col] if a.show_names else mask(r[name_col])) if name_col else "",
                        "영역": area, "글자": len(text), "바이트": b, "한도": lim, "문장": text, "이슈": issues})

    # 학생 간 유사 문장
    sent_index = [(res["번호"], s) for res in results for s in sentences(res["문장"])]
    dup_pairs = []
    for x in range(len(sent_index)):
        for y in range(x + 1, len(sent_index)):
            (ia, sa), (ib, sb) = sent_index[x], sent_index[y]
            if ia == ib:
                continue
            q = difflib.SequenceMatcher(None, sa, sb)
            if q.real_quick_ratio() < a.similar or q.quick_ratio() < a.similar:
                continue
            ratio = q.ratio()
            if ratio >= a.similar:
                dup_pairs.append((ia, ib, ratio, sa, sb))
    for ia, ib, ratio, sa, sb in dup_pairs:
        for res in results:
            if res["번호"] == ia:
                res["이슈"].append(("중복", f"{ib}번과 {ratio:.0%} 유사: '{sa[:30]}…'"))
            elif res["번호"] == ib:
                res["이슈"].append(("중복", f"{ia}번과 {ratio:.0%} 유사: '{sb[:30]}…'"))

    # 문장 시작 어구 쏠림
    starts = {}
    for res in results:
        k = res["문장"][:6]
        starts.setdefault(k, []).append(res["번호"])
    heavy_starts = {k: v for k, v in starts.items() if len(v) >= max(3, len(results) // 5)}

    order = ["금지", "금지(사용자)", "금지 의심", "분량", "중복", "주의", "약한 표현", "표기"]
    cnt = {c: 0 for c in order}
    for res in results:
        for c, _ in res["이슈"]:
            cnt[c] = cnt.get(c, 0) + 1
    clean = sum(1 for r in results if not r["이슈"])
    print(f"# 학생부 문장 점검 결과\n\n- 점검 {len(results)}건 · 문제없음 {clean}건 · 문장 열: '{text_col}'")
    print("- 이슈 수: " + " · ".join(f"{c} {n}" for c, n in cnt.items() if n))
    print("- 금지·주의 목록은 점검 보조용입니다. 해당 연도 학교생활기록부 기재요령으로 최종 확인하세요.\n")
    if heavy_starts:
        print("## 시작 어구가 겹치는 문장\n")
        for k, v in heavy_starts.items():
            print(f"- '{k}…' 로 시작: {', '.join(v)}번")
        print()
    print("## 학생별 이슈 (심각한 순)\n\n| 번호 | 영역 | 글자 | 바이트 | 이슈 |\n|---|---|---|---|---|")
    rank = {c: i for i, c in enumerate(order)}
    for res in sorted(results, key=lambda r: min([rank.get(c, 9) for c, _ in r["이슈"]] or [99])):
        if not res["이슈"]:
            continue
        iss = "<br>".join(f"[{c}] {d}" for c, d in sorted(res["이슈"], key=lambda x: rank.get(x[0], 9)))
        print(f"| {res['번호']} | {res['영역']} | {res['글자']} | {res['바이트']}{'/' + str(res['한도']) if res['한도'] else ''} | {iss} |")
    if clean:
        print(f"\n문제없음: " + ", ".join(r["번호"] for r in results if not r["이슈"]) + "번")

    if a.out:
        rows_out = [["번호", "이름", "영역", "글자", "바이트", "한도", "이슈 수", "이슈", "문장"]]
        for res in results:
            rows_out.append([res["번호"], res["이름"], res["영역"], res["글자"], res["바이트"], res["한도"], len(res["이슈"]),
                             "\n".join(f"[{c}] {d}" for c, d in res["이슈"]), res["문장"]])
        p = Path(a.out)
        if p.suffix.lower() == ".xlsx":
            from openpyxl import Workbook
            from openpyxl.styles import Alignment, Font
            wb = Workbook()
            ws = wb.active
            ws.title = "점검"
            for r in rows_out:
                ws.append(r)
            for c in ws[1]:
                c.font = Font(bold=True)
            for col, w in zip("ABCDEFGHI", (6, 8, 8, 6, 8, 6, 6, 50, 80)):
                ws.column_dimensions[col].width = w
            for row in ws.iter_rows(min_row=2):
                for c in row:
                    c.alignment = Alignment(wrap_text=True, vertical="top")
            ws.freeze_panes = "A2"
            wb.save(p)
        else:
            with open(p, "w", newline="", encoding="utf-8-sig") as f:
                csv.writer(f).writerows(rows_out)
        print(f"\n저장: {a.out}")


if __name__ == "__main__":
    main()


---

<!-- 참고 파일: scripts/count_neis_bytes.py -->
## 📎 참고 파일: `scripts/count_neis_bytes.py`

#!/usr/bin/env python3
"""NEIS 바이트 계산기 (학생부 문장 분량 확인용).

일반적으로 알려진 기준: 한글 3바이트, 영문·숫자·공백·문장부호(ASCII) 1바이트, 줄바꿈 2바이트.
학교·교육청 안내가 다르면 아래 상수만 고친다.

사용:
  python3 count_neis_bytes.py "물의 상태 변화 실험에서 ..."     # 문장 하나
  python3 count_neis_bytes.py -f 문장.txt --limit 1500          # 파일, 한 줄 = 한 학생
  echo "문장" | python3 count_neis_bytes.py                     # 표준입력
"""
import argparse, sys

ASCII_BYTES = 1     # 영문·숫자·공백·ASCII 문장부호
NEWLINE_BYTES = 2   # 줄바꿈(Enter)
OTHER_BYTES = 3     # 한글·한자·전각 기호 등 그 밖의 문자


def neis_bytes(text: str) -> int:
    text = text.replace("\r\n", "\n")
    return sum(NEWLINE_BYTES if c == "\n" else ASCII_BYTES if ord(c) < 128 else OTHER_BYTES for c in text)


def main():
    p = argparse.ArgumentParser(description="NEIS 바이트 계산")
    p.add_argument("text", nargs="?", help="계산할 문장 (없으면 -f 또는 표준입력)")
    p.add_argument("-f", "--file", help="한 줄에 한 문장씩 적힌 텍스트 파일")
    p.add_argument("--limit", type=int, help="바이트 한도 (넘으면 표시)")
    a = p.parse_args()

    if a.file:
        lines = open(a.file, encoding="utf-8").read().splitlines()
    elif a.text:
        lines = [a.text]
    else:
        lines = sys.stdin.read().splitlines()

    print("번호\t바이트\t글자수\t판정\t앞부분")
    for i, line in enumerate((l for l in lines if l.strip()), 1):
        b = neis_bytes(line)
        mark = "" if not a.limit else ("초과 %d" % (b - a.limit) if b > a.limit else "OK")
        print(f"{i}\t{b}\t{len(line)}\t{mark}\t{line[:20]}")


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: songpro-haksaengbu

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
