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
