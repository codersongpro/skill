<!-- 스킬 번들: item-analysis | 원본: https://github.com/codersongpro/skill/tree/main/skills/item-analysis -->
---
name: item-analysis
description: "학생 응답표(엑셀·CSV·구글폼 퀴즈 결과)로 문항별 정답률·변별도·선택지 분포·매력 오답·정답 키 오류 의심 문항을 코드로 계산하고, 재지도 문항과 보충 지도 계획으로 바꾼다. 단원평가·지필평가·형성평가 채점 후 '문항 분석해줘', '어느 문제를 많이 틀렸어?', '정답률 뽑아줘', '변별도 계산', '오답 분석', '정답 잘못 넣은 문제 있나 봐줘'처럼 호출어가 없어도 문항 단위 분석이면 이 스킬을 쓴다. 학생별 성적 해석·학습 계획은 songpro-seongjeok, 문항 자체의 출제 품질 검토는 review-assessment-items를 쓴다. 호출어: 문항분석, /문항분석."
---

# 문항분석

## 목적
채점이 끝난 응답표에서 **다시 가르칠 문항, 오해의 정체(매력 오답), 정답 키·문항 오류**를 찾아 다음 차시 지도로 연결한다. 수치는 반드시 코드로 계산한다.

## 입력
| 항목 | 형식 | 없을 때 |
|---|---|---|
| 응답표 | 한 행 = 한 학생, `번호`(·`이름`) + 문항 열(`1`, `문1`, `Q1`). 칸에는 고른 번호(`3`, `③`) | 요청 |
| 정답 키 | 표 안 `정답` 행, 또는 `--key "3,1,4,…"`, 또는 `--key-file` | 요청. 이미 O/X로 채점된 표면 `--scored` |
| 배점 | `--points "5:2,10:3"` | 모두 1점 |

- 복수 정답은 키에 `2/4`처럼 쓴다. `.xls`는 `.xlsx`로 다시 저장해 달라고 안내한다.
- 구글폼 퀴즈는 응답 시트를 CSV로 내려받은 뒤, 문항 열 이름을 `1, 2, 3…`으로 바꾸거나 `--items`로 지정한다.

## 실행
```bash
python scripts/item_analysis.py 응답.xlsx --key "3,1,4,2,5,2,3,1,4,2" --out 문항분석.xlsx
python scripts/item_analysis.py 응답.csv --points "5:2"          # 표 안에 '정답' 행이 있을 때
python scripts/item_analysis.py 채점표.csv --scored               # O/X, 1/0 채점표
```
코드를 실행할 수 없는 환경이면 정답률만 수기로 계산하고 "변별도는 코드 실행 환경에서 다시 계산 필요"라고 밝힌다.

## 지표 읽는 법
| 지표 | 기준 | 해석 |
|---|---|---|
| 정답률 p | 0.3 미만 어려움 · 0.9 초과 쉬움 | 낮을수록 재지도 우선 |
| 변별도 D (상위 27% − 하위 27%) | 0.4 이상 좋음 · 0.2 미만 낮음 · **0 미만 점검** | 음수면 정답 키 입력 오류·문항 오류·복수 정답 의심 |
| 점이연 r | 0.2 이상 양호 | 그 문항을 맞힌 학생이 전체 점수도 높은가 |
| 매력 오답 | 가장 많이 고른 오답 | 학생들의 구체적 오개념 단서 |
| KR-20 | 0.7 이상 양호 | 시험 전체 일관성. 문항 10개 안팎이면 낮게 나오는 것이 보통 |

학급 인원이 30명 이하이면 변별도는 흔들리기 쉽다. 수치 하나로 문항을 버리라고 단정하지 않고 "확인 후보"로 쓴다.

## 작업 절차
1. 스크립트를 실행해 결과 표를 얻는다. 오류 메시지가 나오면 메시지대로 입력을 고친다.
2. **정답 키 점검 필요** 문항이 있으면 가장 먼저 알린다. 성적 처리 전에 고쳐야 하기 때문이다.
3. 정답률 하위 문항마다 매력 오답을 보고 오개념을 **가설**로 적는다. (예: "③을 고른 학생이 많음 → 넓이 단위를 cm로 착각했을 가능성") 문항 원문이 있으면 원문을 근거로, 없으면 `문항 원문 확인 필요`로 둔다.
4. 재지도 계획: 문항(또는 성취기준) 묶음별로 다음 차시 5~10분 활동 1개씩.
5. 60% 미만 학생은 번호만 쓰고, 틀린 문항 묶음으로 소집단을 나눈다.

## 출력 형식
```text
1. 핵심 3줄: 평균·어려운 문항·점검 필요 문항
2. 정답 키·문항 점검 필요 (있을 때만)
3. 재지도 문항표: 문항 | 정답률 | 매력 오답 | 오개념 가설 | 다음 차시 활동
4. 소집단 보충 지도: 묶음 | 학생 번호 | 활동
5. 파일: 문항분석.xlsx (문항분석·학생별정오 시트)
```

## 하지 말 것
- 학생 실명을 결과에 쓰지 않는다. 번호만 쓴다.
- 변별도·KR-20 수치만으로 "나쁜 시험"이라고 평가하지 않는다.
- 문항 원문 없이 오개념을 확정하지 않는다.

예시 입력: `examples/sample_responses.csv` (25명, 10문항, 8번은 일부러 정답 키를 어긋나게 만든 문항).


---

<!-- 참고 파일: examples/sample_responses.csv -->
## 📎 참고 파일: `examples/sample_responses.csv`

﻿번호,이름,문1,문2,문3,문4,문5,문6,문7,문8,문9,문10
,정답,3,1,4,2,5,2,3,1,4,2
1,학생01,3,2,1,2,5,1,3,1,4,1
2,학생02,3,1,4,2,1,1,3,1,4,2
3,학생03,3,1,4,2,5,2,3,3,4,2
4,학생04,3,4,4,2,1,2,3,5,4,1
5,학생05,3,1,5,2,3,2,3,1,1,4
6,학생06,3,1,5,2,1,4,3,1,4,3
7,학생07,3,5,4,2,4,4,3,5,2,2
8,학생08,1,3,1,2,3,1,3,1,5,5
9,학생09,1,1,5,,1,2,3,1,1,2
10,학생10,3,4,5,2,4,4,3,1,3,3
11,학생11,3,4,4,2,5,2,1,4,4,4
12,학생12,3,1,4,2,2,2,3,3,4,2
13,학생13,4,1,4,2,5,4,3,1,4,2
14,학생14,3,2,3,1,1,3,3,1,3,2
15,학생15,3,1,4,2,5,1,3,3,4,2
16,학생16,2,1,4,2,2,2,3,3,4,2
17,학생17,3,1,2,2,4,3,3,1,4,2
18,학생18,3,3,4,1,1,5,1,2,4,2
19,학생19,3,1,1,2,1,2,3,5,4,2
20,학생20,3,3,2,2,1,5,3,2,2,4
21,학생21,5,1,5,3,2,5,3,1,3,2
22,학생22,3,1,4,2,1,3,3,1,4,2
23,학생23,3,1,4,2,1,2,3,4,4,2
24,학생24,3,1,1,2,5,1,3,1,4,5
25,학생25,3,1,4,2,5,2,3,1,4,2


---

<!-- 참고 파일: scripts/item_analysis.py -->
## 📎 참고 파일: `scripts/item_analysis.py`

#!/usr/bin/env python3
"""문항 분석기: 학생 응답표로 문항별 정답률·변별도·선택지 분포·정답 키 오류 의심을 계산한다.

사용 예:
  python item_analysis.py 응답.xlsx --key "3,1,4,2,5,2,3,1,4,2"
  python item_analysis.py 응답.csv                      # '정답' 행이 표 안에 있을 때
  python item_analysis.py 응답.csv --key-file 정답.csv --points "1:2,5:3" --out 분석.xlsx
  python item_analysis.py 채점.csv --scored               # 이미 O/X·1/0으로 채점된 표

입력: 한 행 = 한 학생. 번호·이름 열 + 문항 열(1, 2, 문1, Q1 …). 칸에는 고른 선택지 번호(①도 가능).
  - 이름 칸이 '정답'인 행이 있으면 그 행을 정답 키로 쓴다.
  - 복수 정답 문항은 키를 '2/4' 처럼 쓴다.
지표:
  - 정답률 p (난이도): 0.3 미만 어려움, 0.9 초과 쉬움
  - 변별도 D: 상위 27% 정답률 - 하위 27% 정답률. 0.2 미만 낮음, 0 미만이면 정답 키·문항 오류 의심
  - 점이연 상관 r: 문항 정답 여부와 (해당 문항 제외) 총점의 상관
필요: Python 3.8+, xlsx 입출력에는 openpyxl.
"""
import argparse, csv, io, math, re, statistics, sys
from pathlib import Path

NAME_ALIASES = ("이름", "성명", "학생명", "학생", "name", "Name")
ID_ALIASES = ("번호", "출석번호", "학번", "no", "No", "NO")
CIRCLED = {"①": "1", "②": "2", "③": "3", "④": "4", "⑤": "5", "⑥": "6"}


def read_table(path, sheet=None):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit("오류: .xls(구버전 엑셀)은 읽을 수 없습니다. .xlsx 또는 CSV UTF-8로 다시 저장해 주세요.")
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
    return header, [dict(zip(header, r + [""] * (width - len(r)))) for r in rows[hi + 1:]]


def norm(v):
    s = str(v).strip()
    for k, d in CIRCLED.items():
        s = s.replace(k, d)
    if re.fullmatch(r"\d+\.0", s):
        s = s[:-2]
    return s


def find_col(header, aliases):
    return next((h for h in header if h.strip() in aliases), None)


def is_item_col(h):
    return bool(re.fullmatch(r"(문항?|Q|q|문제)?\s*\d+(번)?", h.strip()))


def item_label(h):
    m = re.search(r"\d+", h)
    return m.group() if m else h


def pearson(x, y):
    if len(x) < 3:
        return None
    mx, my = statistics.mean(x), statistics.mean(y)
    sx = math.sqrt(sum((a - mx) ** 2 for a in x))
    sy = math.sqrt(sum((b - my) ** 2 for b in y))
    if sx == 0 or sy == 0:
        return None
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


def f2(x):
    return "-" if x is None else f"{x:.2f}"


def main():
    ap = argparse.ArgumentParser(description="문항 분석기")
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--key", help="정답 키 '3,1,4,2,...' (문항 순서대로)")
    ap.add_argument("--key-file", help="정답 키 파일: 문항,정답 두 열")
    ap.add_argument("--items", help="문항 열 지정(쉼표). 생략하면 '1','문1','Q1' 같은 열 자동 선택")
    ap.add_argument("--points", help="문항별 배점 '1:2,5:3' (생략한 문항은 1점)")
    ap.add_argument("--scored", action="store_true", help="이미 채점된 표(O/X, 1/0)")
    ap.add_argument("--group", type=float, default=27, help="상·하위 집단 비율(%%)")
    ap.add_argument("--out", help="결과 저장(.xlsx 또는 .csv)")
    a = ap.parse_args()

    header, rows = read_table(a.file, a.sheet)
    name_col = find_col(header, NAME_ALIASES)
    id_col = find_col(header, ID_ALIASES)
    items = [c.strip() for c in a.items.split(",")] if a.items else [h for h in header if is_item_col(h) and h not in (id_col,)]
    if not items:
        sys.exit(f"오류: 문항 열을 찾지 못했습니다. --items 로 지정해 주세요. 열: {header}")

    key = {}
    key_row = None
    for r in rows:
        tag = (r.get(name_col, "") if name_col else "") + (r.get(id_col, "") if id_col else "")
        if "정답" in tag:
            key_row = r
    if key_row:
        rows = [r for r in rows if r is not key_row]
        key = {it: norm(key_row[it]) for it in items}
    if a.key:
        parts = [norm(x) for x in a.key.split(",")]
        if len(parts) != len(items):
            sys.exit(f"오류: 정답 {len(parts)}개, 문항 {len(items)}개로 개수가 다릅니다.")
        key = dict(zip(items, parts))
    if a.key_file:
        kh, kr = read_table(a.key_file)
        lab = {item_label(it): it for it in items}
        for r in kr:
            vals = list(r.values())
            it = lab.get(item_label(vals[0]))
            if it:
                key[it] = norm(vals[1])
    if not a.scored and not key:
        sys.exit("오류: 정답 키가 없습니다. --key, --key-file 을 주거나 표에 '정답' 행을 넣어 주세요. 채점된 표면 --scored.")
    if not a.scored:
        nokey = [it for it in items if not key.get(it)]
        if nokey:
            sys.exit(f"오류: 정답이 비어 있는 문항: {nokey}")

    points = {it: 1.0 for it in items}
    if a.points:
        lab = {item_label(it): it for it in items}
        for part in a.points.split(","):
            k, v = part.split(":")
            if item_label(k) not in lab:
                sys.exit(f"오류: 배점의 문항 '{k}' 가 없습니다.")
            points[lab[item_label(k)]] = float(v)

    def correct(it, resp):
        resp = norm(resp)
        if a.scored:
            return 1 if resp.upper() in ("O", "1", "○", "TRUE", "정답") else 0
        return 1 if resp and resp in key[it].split("/") else 0

    studs = []
    for i, r in enumerate(rows, 1):
        resp = {it: norm(r[it]) for it in items}
        if not any(resp.values()):
            continue
        cor = {it: correct(it, resp[it]) for it in items}
        studs.append({"번호": r[id_col] if id_col else str(i), "응답": resp, "정오": cor,
                      "점수": sum(points[it] for it in items if cor[it]), "무응답": [it for it in items if not resp[it]]})
    n = len(studs)
    if n < 5:
        sys.exit("오류: 학생이 5명 미만이라 문항 분석이 의미가 없습니다.")

    ordered = sorted(studs, key=lambda s: -s["점수"])
    g = max(1, round(n * a.group / 100))
    upper, lower = ordered[:g], ordered[-g:]
    total = sum(points.values())
    scores = [s["점수"] for s in studs]

    res = []
    for it in items:
        cs = [s["정오"][it] for s in studs]
        p = sum(cs) / n
        d = sum(s["정오"][it] for s in upper) / g - sum(s["정오"][it] for s in lower) / g
        r = pearson(cs, [s["점수"] - points[it] * s["정오"][it] for s in studs])
        dist = {}
        for s in studs:
            dist[s["응답"][it] or "무응답"] = dist.get(s["응답"][it] or "무응답", 0) + 1
        wrong = {k: v for k, v in dist.items() if not a.scored and k not in key[it].split("/") and k != "무응답"}
        top_wrong = max(wrong, key=wrong.get) if wrong else None
        flags = []
        if p < 0.3:
            flags.append("어려움")
        if p > 0.9:
            flags.append("쉬움")
        if d < 0:
            flags.append("변별도 음수: 정답 키·문항 오류 확인")
        elif d < 0.2:
            flags.append("변별도 낮음")
        if top_wrong and wrong[top_wrong] > sum(cs):
            flags.append(f"오답 {top_wrong}번이 정답보다 많음")
        if top_wrong and not a.scored:
            upper_wrong = sum(1 for s in upper if s["응답"][it] == top_wrong)
            if upper_wrong >= max(2, g * 0.3):
                flags.append(f"상위권도 {top_wrong}번 선택({upper_wrong}명)")
        res.append({"문항": item_label(it), "정답": "" if a.scored else key[it], "배점": points[it], "정답률": p, "변별도": d,
                    "점이연": r, "분포": dict(sorted(dist.items())), "매력오답": top_wrong, "확인": ", ".join(flags)})

    # 신뢰도 KR-20(배점 무관, 정오 기준)
    k = len(items)
    var = statistics.pvariance([sum(s["정오"].values()) for s in studs])
    kr20 = None
    if k > 1 and var > 0:
        kr20 = k / (k - 1) * (1 - sum(r["정답률"] * (1 - r["정답률"]) for r in res) / var)

    print(f"# 문항 분석 결과\n\n- 응시 {n}명 · 문항 {k}개 · 총점 {total:g}점 · 상·하위 집단 각 {g}명({a.group:g}%)")
    print(f"- 평균 {statistics.mean(scores):.1f}점 · 표준편차 {statistics.pstdev(scores):.1f} · 최고 {max(scores):g} · 최저 {min(scores):g}")
    print(f"- 신뢰도 KR-20: {f2(kr20)} (0.7 이상이면 양호, 문항 수가 적으면 낮게 나옴)\n")
    print("## 문항별 지표\n\n| 문항 | 정답 | 정답률 | 변별도 | 점이연 | 선택 분포 | 매력 오답 | 확인 |\n|---|---|---|---|---|---|---|---|")
    for r in res:
        dist = " ".join(f"{k}:{v}" for k, v in r["분포"].items())
        print(f"| {r['문항']} | {r['정답']} | {r['정답률']:.2f} | {r['변별도']:.2f} | {f2(r['점이연'])} | {dist} | {r['매력오답'] or '-'} | {r['확인'] or ''} |")

    print("\n## 우선 재지도 문항 (정답률 낮은 순)\n")
    for r in sorted(res, key=lambda r: r["정답률"])[:5]:
        print(f"- {r['문항']}번: 정답률 {r['정답률']:.0%}" + (f", 가장 많이 고른 오답 {r['매력오답']}번" if r["매력오답"] else ""))
    bad = [r for r in res if r["변별도"] < 0]
    if bad:
        print("\n## 정답 키·문항 점검 필요\n")
        for r in bad:
            print(f"- {r['문항']}번: 하위 집단이 상위 집단보다 더 많이 맞힘 (D={r['변별도']:.2f}). 정답 키 입력, 문항 오류, 복수 정답 여부 확인")

    low = [s for s in studs if s["점수"] < total * 0.6]
    print(f"\n## 60% 미만 학생 ({len(low)}명)\n")
    for s in sorted(low, key=lambda s: s["점수"]):
        miss = [item_label(it) for it in items if not s["정오"][it]]
        print(f"- {s['번호']}번: {s['점수']:g}점 · 틀린 문항 {', '.join(miss)}" + (f" · 무응답 {len(s['무응답'])}개" if s["무응답"] else ""))

    if a.out:
        opts = sorted({o for r in res for o in r["분포"]})
        t1 = [["문항", "정답", "배점", "정답률", "변별도", "점이연", *[f"선택 {o}" for o in opts], "매력 오답", "확인"]]
        for r in res:
            t1.append([r["문항"], r["정답"], r["배점"], round(r["정답률"], 3), round(r["변별도"], 3),
                       None if r["점이연"] is None else round(r["점이연"], 3), *[r["분포"].get(o, 0) for o in opts], r["매력오답"], r["확인"]])
        t2 = [["번호", "점수", *[item_label(it) for it in items]]]
        for s in studs:
            t2.append([s["번호"], s["점수"], *["O" if s["정오"][it] else "X" for it in items]])
        write_out(a.out, {"문항분석": t1, "학생별정오": t2})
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
        wb.save(p)
    else:
        with open(p, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(next(iter(sheets.values())))


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: item-analysis

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
