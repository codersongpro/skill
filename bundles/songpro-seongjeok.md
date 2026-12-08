<!-- 스킬 번들: songpro-seongjeok | 원본: https://github.com/codersongpro/skill/tree/main/skills/songpro-seongjeok -->
---
name: songpro-seongjeok
description: "성적·평가 결과(단원평가, 성취기준 도달도, 수행평가, 지필고사, 성취도, 등급, 모의고사, 성적 엑셀·CSV)를 해석해 원인을 진단하고 과목별 우선순위, 학습 계획, 시험 대비 루틴, 학부모 안내 문장으로 바꾼다. 학급 전체 결과 분석(부진 학생 파악, 문항별 오답률)도 포함한다. '성적 떨어졌어', '공부 계획 짜줘', '단원평가 결과 분석', '반 평균 분석'처럼 호출어가 없어도 성적 해석·학습 처방 요청이면 이 스킬을 쓴다. 호출어: 성적, /성적."
---

# 성적 스킬

## 목적
점수를 평가로 끝내지 않고 **다음 2주 동안 할 구체 학습 행동**으로 번역한다.

## 먼저 파악할 것 (없으면 가정)
| 항목 | 없을 때 기본 가정 |
|---|---|
| 학교급·학년 | 자료 형태로 추정 (서술형 성취·단원평가면 초등, 성취도 A~E면 중학교, 등급이면 고교) |
| 분석 대상 | 개별 학생 / 학급 전체 |
| 남은 기간·목표 | 없으면 2주 계획으로 작성 |

## 학교급별 해석 주의
- **초등**: 점수 순위보다 성취기준 도달 여부와 단원별 오류 유형을 본다.
- **중학교**: 성취도(A~E)와 원점수·수행평가 비중을 함께 본다.
- **고등학교**: 등급·성취도·원점수·과목 이수 체계는 입학 연도에 따라 다르므로 적용 체계를 확인하고, 입시 전략이 필요하면 `songpro-ipsi`로 이어 간다.

## 데이터가 파일로 올 때 (코드로 계산)
엑셀·CSV면 눈으로 어림하지 않고 `scripts/grade_tool.py`로 계산한 수치만 쓴다. 코드를 실행할 수 없는 환경이면 직접 계산하되 "수기 계산, 검산 필요"라고 밝힌다.

```bash
python scripts/grade_tool.py 성적.xlsx                                  # 기본: 평균·순위·성취도·과목 통계
python scripts/grade_tool.py 성적.xlsx --max "중간:100,기말:100,수행:40" --weights "중간:30,기말:40,수행:30" --out 결과.xlsx
python scripts/grade_tool.py 성적.csv --cutoffs "A:90,B:80,C:70,D:60" --flag 60 --bottom 20
```
- 한 행 = 한 학생, `번호`·`이름` 열 + 점수 열. 제목 줄·빈 줄은 자동으로 건너뛴다. `.xls`는 `.xlsx`로 다시 저장해 달라고 안내한다.
- 빈 칸은 0점이 아니라 미응시로 처리하고, 환산 점수 대신 `확인 필요`로 표시한다. 만점을 넘는 점수는 입력 오류 후보로 표시된다.
- 이름은 기본으로 가려진다(`홍○동`). 결과를 사용자에게 줄 때도 가린 이름이나 번호만 쓴다.
- 반영 비율·성취도 기준은 학교 학업성적관리규정을 따른다. 사용자가 주지 않으면 기본값(A 90 이상 … E 60 미만)임을 밝힌다.
- 문항별 정답률·변별도·오답 선택지 분석은 `item-analysis`(문항분석) 스킬의 `item_analysis.py`를 쓴다.

스크립트 결과를 받은 뒤 이 스킬의 일은 **해석과 처방**이다. 아래 작업 절차로 `지도·확인 필요` 학생과 낮은 과목을 다음 2주 행동으로 바꾼다. 예시 입력은 `examples/sample_scores.csv`에 있다.

## 작업 절차
1. 과목(또는 단원)을 **상승 / 정체 / 하락**으로 나눈다.
2. 원인을 `개념 이해 / 문제 해결 / 서술·표현 / 시간 관리 / 학습 태도·습관`으로 분류한다. 원인은 오답·관찰 근거가 있을 때만 확정하고, 없으면 `가능성`으로 표시한다.
3. **회복 효과 ÷ 필요한 노력**이 큰 과목·단원부터 우선순위 3개를 정한다.
4. 2주 루틴과 시험 7일 전 루틴을 따로 만든다. 하루 계획은 학년에 맞게 짧게 (초등 30~60분, 중고등은 사용자 정보 기준).
5. 수행평가와 지필평가 처방을 분리한다.
6. 학부모 안내 문장은 "부족함"이 아니라 "다음 관리 포인트"로 쓴다.

## 학급 전체 분석 요청일 때
`문항(단원) | 정답률 | 주요 오답 유형 | 재지도 방법` 표 + 추가 지도가 필요한 학생 번호 + 다음 차시 보충 활동 1개.

## 출력 형식
```text
1. 성적 변화 요약 (3문장)
2. 과목·단원별 원인 진단표: 과목 | 추세 | 원인(확정/가능성) | 근거
3. 우선순위 TOP 3와 이유
4. 2주 학습 계획 (요일별, 복습일·오답 재검토일 포함)
5. 시험 전 7일 계획
6. 학부모 안내 문장
```

## 하지 말 것
- 점수만으로 능력이나 태도를 단정하지 않는다.
- 모든 과목에 같은 공부법을 넣지 않는다.
- "열심히", "꾸준히" 같은 추상어로 계획을 채우지 않는다.

## 예시 호출문
```text
성적 스킬로 중2 수학·영어 성적 하락 원인과 2주 계획 짜줘.
/성적 우리 반 4단원 단원평가 결과 CSV 분석해줘.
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

<!-- 참고 파일: examples/sample_scores.csv -->
## 📎 참고 파일: `examples/sample_scores.csv`

2026학년도 1학기 5학년 3반 단원평가,,,,,
번호,이름,국어,수학,사회,과학
1,김민준,92,88,85,90
2,이서연,78,65,80,72
3,박도윤,55,48,62,58
4,최하은,95,97,93,99
5,정시우,81,,77,84
6,강지아,67,72,58,61
7,조예준,88,91,90,87
8,윤서아,73,59,70,66
9,장하준,100,94,96,98
10,임수아,62,55,64,57


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# 성적 스킬 참고 자료: 템플릿 · 점검표 · 예시

## 1. 개별 학생 분석 템플릿

```text
1. 성적 변화 요약 (3문장)

2. 원인 진단표
| 과목·단원 | 추세 | 원인 | 확정/가능성 | 근거 |
|---|---|---|---|---|
| | 상승/정체/하락 | 개념·문제해결·서술·시간·습관 | | 오답 ○번, 관찰 |

3. 우선순위 TOP 3 (회복 효과 ÷ 필요한 노력)
1)
2)
3)

4. 2주 학습 계획
| 요일 | 1주차 | 2주차 |
|---|---|---|
| 월 | | |
| … | | |
| 토 | 오답 재검토 | 오답 재검토 |
| 일 | 쉼 / 복습 | 쉼 / 복습 |

5. 시험 전 7일 계획
| D- | 할 일 |
|---|---|
| 7~5 | 단원별 개념 정리, 오답 재풀이 |
| 4~2 | 기출·교과서 문제, 시간 재고 풀기 |
| 1 | 오답 노트만 훑기, 일찍 자기 |

6. 학부모 안내 문장 (다음 관리 포인트 중심)
```

## 2. 학급 전체 분석 템플릿

```text
| 문항(단원) | 정답률 | 주요 오답 유형 | 재지도 방법 |
|---|---|---|---|
추가 지도 필요 학생 번호: 
다음 차시 보충 활동 1개: 
```

## 3. CSV 분석 코드 (학생 이름은 번호로 바꿔 출력)

```python
import pandas as pd
df = pd.read_csv("성적.csv")              # 열 예: 번호, 이름, 문항1, 문항2, ... (정답=1, 오답=0)
items = [c for c in df.columns if c.startswith("문항")]
df["합계"] = df[items].sum(axis=1)
rate = (df[items].mean() * 100).round(1).sort_values()
print("문항별 정답률(낮은 순)\n", rate)
cut = df["합계"].quantile(0.2)
print("하위 20% 번호:", df.loc[df["합계"] <= cut, "번호"].tolist())
```

## 4. 원인별 처방 예시

| 원인 | 처방 (2주) |
|---|---|
| 개념 이해 | 교과서 개념 문장을 자기 말로 바꿔 쓰기, 예제 1개씩 다시 풀기 |
| 문제 해결 | 같은 유형 3문제 연속 풀기 → 풀이 과정을 말로 설명 |
| 서술·표현 | 모범 답안의 핵심 낱말 표시 → 같은 낱말로 다시 쓰기 |
| 시간 관리 | 시간 재고 풀기, 막히면 표시하고 넘어가기 연습 |
| 학습 습관 | 매일 같은 시간 20~30분, 체크표로 기록 |

## 5. 점검표

```text
- [ ] 수치는 직접 계산 (어림 없음)
- [ ] 원인은 근거가 있을 때만 "확정", 없으면 "가능성"
- [ ] 과목마다 다른 처방
- [ ] 계획에 "열심히·꾸준히" 같은 추상어 없음, 분량·시간이 숫자로
- [ ] 초등 하루 30~60분 이내
- [ ] 수행평가와 지필평가 처방 분리
- [ ] 학생 이름 → 번호
```

## 6. 학부모 안내 문장 예시

```text
이번 단원평가에서 ○○는 분수의 덧셈은 안정적으로 해결했고, 분모가 다른 분수의 뺄셈에서 통분 과정을 빠뜨리는 실수가 반복되었습니다.
앞으로 두 주 동안은 하루 15분씩 통분 문제 3개를 풀고 과정을 말로 설명해 보는 연습을 하려고 합니다. 가정에서는 풀이를 들어 주시는 것만으로도 충분히 도움이 됩니다.
```


---

<!-- 참고 파일: scripts/grade_tool.py -->
## 📎 참고 파일: `scripts/grade_tool.py`

#!/usr/bin/env python3
"""성적 처리기: 점수표(CSV·XLSX)를 읽어 합계·환산·순위·성취도·과목 통계·지도 필요 학생을 계산한다.

사용 예:
  python grade_tool.py 성적.xlsx
  python grade_tool.py 성적.csv --max "중간:100,기말:100,수행:40" --weights "중간:30,기말:40,수행:30"
  python grade_tool.py 성적.xlsx --cutoffs "A:90,B:80,C:70,D:60" --flag 60 --out 결과.xlsx

입력: 한 행 = 한 학생. 번호·이름 열 + 점수 열(과목 또는 평가 영역).
  - 위쪽 제목 줄·빈 줄은 자동으로 건너뛴다.
  - 빈 칸은 0점이 아니라 '미응시'로 처리하고, 환산 점수는 계산하지 않고 확인 필요로 표시한다.
개인정보: 이름은 기본으로 가린다(홍○동). --show-names 를 줄 때만 그대로 쓴다.
필요: Python 3.8+, xlsx 입출력에는 openpyxl.
"""
import argparse, csv, io, math, statistics, sys
from pathlib import Path

ID_ALIASES = ("번호", "출석번호", "학번", "no", "No", "NO", "번")
NAME_ALIASES = ("이름", "성명", "학생명", "학생", "name", "Name")
CLASS_ALIASES = ("반", "학급", "class")


# ---------- 표 읽기 (CSV utf-8/cp949, XLSX) ----------
def read_table(path, sheet=None):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit("오류: .xls(구버전 엑셀)은 읽을 수 없습니다. 엑셀에서 '다른 이름으로 저장 → .xlsx 또는 CSV UTF-8'로 저장해 주세요.")
    if ext in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        wb = load_workbook(p, read_only=True, data_only=True)
        ws = wb[sheet] if sheet else wb.worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        raw = p.read_bytes()
        for enc in ("utf-8-sig", "cp949"):
            try:
                text = raw.decode(enc)
                break
            except UnicodeDecodeError:
                continue
        else:
            sys.exit("오류: 파일 인코딩을 알 수 없습니다. CSV UTF-8로 저장해 주세요.")
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(text))]
    rows = [r for r in rows if any(c for c in r)]
    if not rows:
        sys.exit("오류: 표가 비어 있습니다.")
    width = max(len(r) for r in rows)
    need = max(2, math.ceil(width / 2))
    hi = next((i for i, r in enumerate(rows) if sum(1 for c in r if c) >= need), 0)
    header = [h or f"열{j + 1}" for j, h in enumerate(rows[hi] + [""] * (width - len(rows[hi])))]
    body = [dict(zip(header, r + [""] * (width - len(r)))) for r in rows[hi + 1:]]
    return header, body


def num(v):
    """'85', '85.5', '1,234', '85점' → float. 빈칸·문자는 None."""
    if v is None:
        return None
    s = str(v).replace(",", "").replace("점", "").strip()
    if s in ("", "-", "결시", "미응시", "결석"):
        return None
    try:
        return float(s)
    except ValueError:
        return None


def parse_map(text, cast=float):
    out = {}
    if not text:
        return out
    for part in text.split(","):
        if ":" not in part:
            sys.exit(f"오류: '{part}' 형식이 잘못되었습니다. 예: 국어:30,수학:40")
        k, v = part.rsplit(":", 1)
        out[k.strip()] = cast(v.strip())
    return out


def mask(name):
    name = name.strip()
    if len(name) <= 1:
        return name
    if len(name) == 2:
        return name[0] + "○"
    return name[0] + "○" * (len(name) - 2) + name[-1]


def find_col(header, aliases):
    for h in header:
        if h.strip() in aliases:
            return h
    return None


def fmt(x, d=1):
    return "-" if x is None else (f"{x:.{d}f}".rstrip("0").rstrip(".") if d else f"{x:.0f}")


# ---------- 계산 ----------
def grade_of(score, cutoffs):
    for g, c in sorted(cutoffs.items(), key=lambda kv: -kv[1]):
        if score >= c:
            return g
    return "E"


def rank(values):
    """공동 순위(1,2,2,4). None 은 순위 없음."""
    order = sorted((v for v in values if v is not None), reverse=True)
    return [None if v is None else order.index(v) + 1 for v in values]


def main():
    ap = argparse.ArgumentParser(description="성적 처리기")
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--cols", help="점수 열 지정(쉼표). 생략하면 숫자 열을 자동 선택")
    ap.add_argument("--max", help="열별 만점 '수행:40,중간:100'. 주면 100점 기준으로 환산")
    ap.add_argument("--weights", help="열별 반영 비율 '중간:30,기말:40,수행:30' (합 100 권장)")
    ap.add_argument("--cutoffs", default="A:90,B:80,C:70,D:60", help="성취도 기준(환산 점수 기준)")
    ap.add_argument("--flag", type=float, default=60, help="이 점수 미만 과목이 있으면 지도 필요로 표시")
    ap.add_argument("--bottom", type=float, default=20, help="하위 몇 %%를 지도 필요로 표시할지")
    ap.add_argument("--show-names", action="store_true", help="이름을 가리지 않음")
    ap.add_argument("--out", help="결과 저장 파일(.xlsx 또는 .csv)")
    a = ap.parse_args()

    header, rows = read_table(a.file, a.sheet)
    id_col = find_col(header, ID_ALIASES)
    name_col = find_col(header, NAME_ALIASES)
    class_col = find_col(header, CLASS_ALIASES)
    meta_cols = {c for c in (id_col, name_col, class_col) if c}

    if a.cols:
        score_cols = [c.strip() for c in a.cols.split(",")]
        miss = [c for c in score_cols if c not in header]
        if miss:
            sys.exit(f"오류: 없는 열 {miss}. 있는 열: {header}")
    else:
        score_cols = []
        for h in header:
            if h in meta_cols:
                continue
            vals = [r[h] for r in rows if r[h]]
            if vals and sum(num(v) is not None for v in vals) / len(vals) >= 0.8:
                score_cols.append(h)
    if not score_cols:
        sys.exit("오류: 점수 열을 찾지 못했습니다. --cols 로 지정해 주세요.")

    # 합계·평균 같은 기존 집계 열·'정답' 행은 제외
    score_cols = [c for c in score_cols if c not in ("합계", "총점", "평균", "석차", "순위")]
    rows = [r for r in rows if not (name_col and r[name_col] in ("평균", "합계", "정답"))]

    maxes = parse_map(a.max)
    weights = parse_map(a.weights)
    cutoffs = parse_map(a.cutoffs)
    for d, label in ((maxes, "--max"), (weights, "--weights")):
        bad = [k for k in d if k not in score_cols]
        if bad:
            sys.exit(f"오류: {label} 의 {bad} 가 점수 열에 없습니다. 점수 열: {score_cols}")
    if weights and abs(sum(weights.values()) - 100) > 0.01:
        print(f"주의: 반영 비율 합이 {sum(weights.values())} 입니다. 100 기준으로 비례 환산합니다.", file=sys.stderr)

    students = []
    for i, r in enumerate(rows, 1):
        sc = {c: num(r[c]) for c in score_cols}
        missing = [c for c, v in sc.items() if v is None]
        over = [c for c, v in sc.items() if v is not None and c in maxes and v > maxes[c]]
        present = [v for v in sc.values() if v is not None]
        total = sum(present) if present else None
        if weights:
            if any(sc[c] is None for c in weights):
                conv = None
            else:
                wsum = sum(weights.values())
                conv = sum(sc[c] / maxes.get(c, 100) * 100 * weights[c] for c in weights) / wsum
        elif maxes:
            conv = None if missing else sum(sc[c] / maxes.get(c, 100) * 100 for c in score_cols) / len(score_cols)
        else:
            conv = None if missing else total / len(score_cols)
        sid = r[id_col] if id_col else str(i)
        name = r[name_col] if name_col else ""
        students.append({
            "번호": sid, "반": r[class_col] if class_col else "",
            "이름": name if a.show_names else mask(name),
            "점수": sc, "합계": total, "환산": conv, "결측": missing, "초과": over,
        })

    ranks = rank([s["환산"] for s in students])
    valid = sorted(s["환산"] for s in students if s["환산"] is not None)
    cut_bottom = valid[max(0, math.ceil(len(valid) * a.bottom / 100) - 1)] if valid else None
    for s, rk in zip(students, ranks):
        s["순위"] = rk
        s["성취도"] = grade_of(s["환산"], cutoffs) if s["환산"] is not None else "-"
        reasons = []
        low = [c for c, v in s["점수"].items() if v is not None and v / maxes.get(c, 100) * 100 < a.flag]
        if low:
            reasons.append(f"{a.flag:g}점 미만: " + ", ".join(low))
        if s["환산"] is not None and cut_bottom is not None and s["환산"] <= cut_bottom:
            reasons.append(f"하위 {a.bottom:g}%")
        if s["결측"]:
            reasons.append("미응시·빈칸: " + ", ".join(s["결측"]))
        if s["초과"]:
            reasons.append("만점 초과(입력 오류?): " + ", ".join(s["초과"]))
        s["확인"] = " / ".join(reasons)

    # 과목 통계
    stats = []
    for c in score_cols:
        vals = [s["점수"][c] for s in students if s["점수"][c] is not None]
        m = maxes.get(c, 100)
        stats.append({
            "과목": c, "응시": len(vals), "미응시": len(students) - len(vals),
            "평균": statistics.mean(vals) if vals else None,
            "표준편차": statistics.pstdev(vals) if len(vals) > 1 else None,
            "중앙값": statistics.median(vals) if vals else None,
            "최고": max(vals) if vals else None, "최저": min(vals) if vals else None,
            f"{a.flag:g}점미만": sum(1 for v in vals if v / m * 100 < a.flag),
            "만점": m,
        })

    # 출력 (마크다운)
    n = len(students)
    print(f"# 성적 처리 결과\n\n- 학생 수: {n}명 · 점수 열: {', '.join(score_cols)}")
    if weights:
        print("- 환산 방식: " + ", ".join(f"{k} {v:g}%(만점 {maxes.get(k, 100):g})" for k, v in weights.items()))
    elif maxes:
        print("- 환산 방식: 각 열을 100점으로 환산한 뒤 평균")
    else:
        print("- 환산 방식: 점수 평균(만점 100 가정)")
    print(f"- 성취도 기준: {a.cutoffs} · 이름 표시: {'실명' if a.show_names else '가림'}\n")

    print("## 과목별 통계\n\n| 과목 | 응시 | 미응시 | 평균 | 표준편차 | 중앙값 | 최고 | 최저 | " + f"{a.flag:g}점 미만 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for t in stats:
        print(f"| {t['과목']} | {t['응시']} | {t['미응시']} | {fmt(t['평균'])} | {fmt(t['표준편차'])} | {fmt(t['중앙값'])} | "
              f"{fmt(t['최고'])} | {fmt(t['최저'])} | {t[f'{a.flag:g}점미만']} |")

    dist = {g: 0 for g in sorted(cutoffs, key=lambda g: -cutoffs[g])}
    dist.setdefault("E", 0)
    for s in students:
        if s["성취도"] != "-":
            dist[s["성취도"]] = dist.get(s["성취도"], 0) + 1
    print("\n## 성취도 분포\n\n" + " · ".join(f"{g} {c}명" for g, c in dist.items()))

    bins = [0] * 10
    for v in valid:
        bins[min(int(v // 10), 9)] += 1
    print("\n## 환산 점수 분포\n\n```")
    for i in range(9, -1, -1):
        lo = i * 10
        print(f"{lo:>3}~{'100' if i == 9 else lo + 9:>3} | {'■' * bins[i]} {bins[i] or ''}")
    print("```")

    flagged = [s for s in students if s["확인"]]
    print(f"\n## 지도·확인 필요 ({len(flagged)}명)\n")
    if flagged:
        print("| 번호 | 이름 | 환산 | 사유 |\n|---|---|---|---|")
        for s in flagged:
            print(f"| {s['번호']} | {s['이름']} | {fmt(s['환산'])} | {s['확인']} |")
    else:
        print("없음")

    print("\n## 학생별 결과\n\n| 번호 | 이름 | " + " | ".join(score_cols) + " | 합계 | 환산 | 순위 | 성취도 |")
    print("|" + "---|" * (len(score_cols) + 6))
    for s in students:
        print(f"| {s['번호']} | {s['이름']} | " + " | ".join(fmt(s['점수'][c]) for c in score_cols)
              + f" | {fmt(s['합계'])} | {fmt(s['환산'])} | {s['순위'] or '-'} | {s['성취도']} |")

    if a.out:
        out_rows = [["번호", "반", "이름", *score_cols, "합계", "환산", "순위", "성취도", "확인 필요"]]
        for s in students:
            out_rows.append([s["번호"], s["반"], s["이름"], *[s["점수"][c] for c in score_cols],
                             s["합계"], None if s["환산"] is None else round(s["환산"], 2), s["순위"], s["성취도"], s["확인"]])
        stat_rows = [list(stats[0].keys())] + [[round(v, 2) if isinstance(v, float) else v for v in t.values()] for t in stats]
        write_out(a.out, {"학생별": out_rows, "과목통계": stat_rows})
        print(f"\n저장: {a.out}")


def write_out(path, sheets):
    p = Path(path)
    if p.suffix.lower() == ".xlsx":
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill
        wb = Workbook()
        wb.remove(wb.active)
        for name, rows in sheets.items():
            ws = wb.create_sheet(name)
            for r in rows:
                ws.append(r)
            for c in ws[1]:
                c.font = Font(bold=True)
                c.fill = PatternFill("solid", fgColor="DDEBF7")
            ws.freeze_panes = "A2"
            for col in ws.columns:
                w = max(len(str(c.value or "")) for c in col)
                ws.column_dimensions[col[0].column_letter].width = min(40, max(8, w * 1.6))
        wb.save(p)
    else:
        first = next(iter(sheets.values()))
        with open(p, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(first)


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: songpro-seongjeok

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
