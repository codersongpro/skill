#!/usr/bin/env python3
"""수행평가 도구: 채점기준표 점검, 점수 분석(채점자 간 일치도 포함), 학생별 피드백 초안.

사용 예:
  python assess_tool.py rubric 채점기준.csv [--total 20]
  python assess_tool.py scores 점수.csv --rubric 채점기준.csv [--out 분석.xlsx]
  python assess_tool.py feedback 점수.csv --rubric 채점기준.csv --out 피드백.xlsx [--show-names]

채점기준표 열: 평가요소, (성취기준), 수준, 점수, 기준
  - 한 줄이 한 수준이다. 같은 평가요소 안에서 점수가 높은 수준부터 써도, 낮은 수준부터 써도 된다.
  - '기본점수'(미응시·미제출 때 주는 점수)는 수준 이름을 '기본' 또는 '미제출'로 적는다.
점수 파일 열: 번호, 이름, 평가요소1, 평가요소2, …  (열 이름 = 채점기준표의 평가요소 이름)
  - 두 명이 채점했다면 '요소이름_A', '요소이름_B' 열로 넣으면 일치도를 본다.
  - 빈칸은 미채점(또는 미제출)으로 본다.
학생 이름은 기본으로 가린다(김○○). --show-names 를 줄 때만 그대로 쓴다.
"""
import argparse, csv, difflib, io, re, statistics as st, sys
from collections import Counter, OrderedDict
from pathlib import Path

VAGUE = ["잘 ", "잘함", "우수하게", "적절히", "적절하게", "다양하게", "충분히", "훌륭하게", "어느 정도", "대체로", "다소", "미흡하게", "열심히", "성실히", "노력"]
CODE_RE = re.compile(r"\[\d{1,2}[가-힣A-Za-z]+\d{2}-\d{2}\]")


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다.")


def read_rows(path, must):
    """must: 이 이름(들) 중 하나가 있는 줄을 머리글로 본다"""
    musts = (must,) if isinstance(must, str) else tuple(must)
    p = Path(path)
    if p.suffix.lower() in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else str(v).strip() for v in r] for r in ws.iter_rows(values_only=True)]
    elif p.suffix.lower() == ".xls":
        sys.exit("오류: .xls 는 읽지 못합니다. 엑셀에서 .xlsx 로 다시 저장해 주세요.")
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    hi = next((i for i, r in enumerate(rows[:10]) if any(m in r for m in musts)), None)
    if hi is None:
        sys.exit(f"오류: '{musts[0]}' 열을 찾지 못했습니다 ({path}).")
    h = rows[hi]
    return h, [dict(zip(h, r + [""] * (len(h) - len(r)))) for r in rows[hi + 1:]]


def num(s):
    try:
        return float(str(s).replace(",", "").strip())
    except ValueError:
        return None


def load_rubric(path):
    h, rows = read_rows(path, "평가요소")
    for col in ("수준", "점수"):
        if col not in h:
            sys.exit(f"오류: 채점기준표에 '{col}' 열이 필요합니다.")
    rub = OrderedDict()
    for r in rows:
        el = r["평가요소"].strip()
        if not el:
            continue
        rub.setdefault(el, {"성취기준": r.get("성취기준", ""), "levels": []})
        if r.get("성취기준") and not rub[el]["성취기준"]:
            rub[el]["성취기준"] = r["성취기준"]
        rub[el]["levels"].append({"수준": r["수준"], "점수": num(r["점수"]), "기준": r.get("기준", "").strip()})
    for el in rub.values():
        el["levels"].sort(key=lambda x: -(x["점수"] or 0))
    return rub


def is_base(lv):
    return lv["수준"].strip() in ("기본", "기본점수", "미제출", "미응시")


def cmd_rubric(a):
    rub = load_rubric(a.file)
    issues, notes = [], []
    total_max = 0.0
    for el, info in rub.items():
        lvs = info["levels"]
        pts = [l["점수"] for l in lvs]
        if any(p is None for p in pts):
            issues.append(f"[{el}] 점수가 숫자가 아닌 수준이 있음")
            continue
        total_max += max(pts)
        if len(set(pts)) != len(pts):
            issues.append(f"[{el}] 같은 점수를 가진 수준이 있음: {pts}")
        real = [l for l in lvs if not is_base(l)]
        if len(real) < 2:
            issues.append(f"[{el}] 수준이 {len(real)}개뿐. 최소 2개(보통 3~5개) 필요")
        if not any(is_base(l) for l in lvs):
            notes.append(f"[{el}] 기본점수(미응시·미제출) 수준이 없음. 학교 학업성적관리규정의 기본점수를 확인해 넣을 것")
        gaps = [round(pts[i] - pts[i + 1], 2) for i in range(len(pts) - 1)]
        if gaps and max(gaps) > 2 * min(gaps) and len(set(gaps)) > 1:
            notes.append(f"[{el}] 수준 사이 점수 간격이 고르지 않음 {gaps}. 의도한 것인지 확인")
        if info["성취기준"] and not CODE_RE.search(info["성취기준"]):
            notes.append(f"[{el}] 성취기준 코드 형식이 낯섦: '{info['성취기준']}' (예: [4국01-02])")
        if not info["성취기준"]:
            notes.append(f"[{el}] 성취기준이 비어 있음. 어떤 성취기준을 평가하는지 적을 것")
        for l in lvs:
            if is_base(l):
                continue
            t = l["기준"]
            if not t:
                issues.append(f"[{el}·{l['수준']}] 기준 설명이 비어 있음")
                continue
            v = [w.strip() for w in VAGUE if w in t + " "]
            if v:
                notes.append(f"[{el}·{l['수준']}] 모호한 말 {v}: 관찰 가능한 행동·개수·조건으로 바꿀 것 → '{t[:40]}'")
            if len(t) > 120:
                notes.append(f"[{el}·{l['수준']}] 기준이 {len(t)}자로 김. 채점하며 읽기 어렵다")
        for x, y in zip(real, real[1:]):
            if x["기준"] and y["기준"]:
                sim = difflib.SequenceMatcher(None, x["기준"], y["기준"]).ratio()
                if sim >= .85:
                    issues.append(f"[{el}] '{x['수준']}'과 '{y['수준']}' 기준이 {sim:.0%} 같음. 정도 부사만 다르면 채점자마다 다르게 판단한다")
    print(f"# 채점기준표 점검\n\n평가요소 {len(rub)}개 · 만점 합계 {total_max:g}점")
    if a.total is not None and abs(total_max - a.total) > 1e-9:
        issues.insert(0, f"만점 합계 {total_max:g}점이 계획한 반영 점수 {a.total:g}점과 다름")
    print("\n| 평가요소 | 성취기준 | 수준(점수) |\n|---|---|---|")
    for el, info in rub.items():
        print(f"| {el} | {info['성취기준']} | {' / '.join(f'{l['수준']}({l['점수']:g})' for l in info['levels'] if l['점수'] is not None)} |")
    print("\n## 고쳐야 할 것" + ("\n\n" + "\n".join(f"- {i}" for i in issues) if issues else "\n\n없음"))
    print("\n## 확인할 것" + ("\n\n" + "\n".join(f"- {n}" for n in notes) if notes else "\n\n없음"))
    return 1 if issues else 0


def mask(name, show):
    if show or not name:
        return name
    return name[0] + "○" * (len(name) - 1) if len(name) > 1 else "○"


def kappa(pairs, cats):
    n = len(pairs)
    if not n:
        return None
    po = sum(1 for x, y in pairs if x == y) / n
    ca, cb = Counter(x for x, _ in pairs), Counter(y for _, y in pairs)
    pe = sum(ca[c] * cb[c] for c in cats) / (n * n)
    return None if pe == 1 else (po - pe) / (1 - pe)


def load_scores(path, rub):
    els0 = list(rub)
    h, rows = read_rows(path, ["이름", "번호"] + els0 + [f"{e}_A" for e in els0])
    els = list(rub)
    single = [e for e in els if e in h]
    double = [e for e in els if f"{e}_A" in h and f"{e}_B" in h]
    missing = [e for e in els if e not in single and e not in double]
    if missing:
        sys.exit(f"오류: 점수 파일에 평가요소 열이 없음: {missing}. 열 이름을 채점기준표와 똑같이 맞춰 주세요.")
    return h, rows, single, double


def score_of(r, el, double):
    if el in double:
        a, b = num(r[f"{el}_A"]), num(r[f"{el}_B"])
        if a is None or b is None:
            return a if b is None else b
        return (a + b) / 2
    return num(r[el])


def cmd_scores(a):
    rub = load_rubric(a.rubric)
    h, rows, single, double = load_scores(a.file, rub)
    out_rows, problems = [], []
    per_el = {e: [] for e in rub}
    for r in rows:
        name = r.get("이름", "")
        who = f"{r.get('번호', '')} {mask(name, a.show_names)}".strip()
        total, miss = 0.0, []
        for e, info in rub.items():
            allowed = {l["점수"] for l in info["levels"]}
            cols = [f"{e}_A", f"{e}_B"] if e in double else [e]
            for c in cols:
                v = num(r[c])
                if r[c] == "":
                    continue
                if v is None or v not in allowed:
                    problems.append(f"{who}: [{c}] {r[c]!r} 는 채점기준표에 없는 점수 (가능: {sorted(allowed)})")
            s = score_of(r, e, double)
            if s is None:
                miss.append(e)
            else:
                total += s
                per_el[e].append(s)
        if miss:
            problems.append(f"{who}: 미채점·미제출 {miss} → 기본점수 처리 여부 확인")
        out_rows.append((who, total, miss))
    print(f"# 수행평가 점수 분석\n\n학생 {len(rows)}명 · 평가요소 {len(rub)}개")
    totals = [t for _, t, _ in out_rows]
    if totals:
        print(f"총점 평균 {st.mean(totals):.2f} · 중앙값 {st.median(totals):g} · 최고 {max(totals):g} · 최저 {min(totals):g}"
              + (f" · 표준편차 {st.pstdev(totals):.2f}" if len(totals) > 1 else ""))
    print("\n## 평가요소별 분포\n\n| 평가요소 | 평균 | 수준별 인원 | 확인 |\n|---|---:|---|---|")
    for e, info in rub.items():
        vals = per_el[e]
        cnt = Counter(vals)
        dist = " / ".join(f"{l['수준']} {cnt.get(l['점수'], 0)}" for l in info["levels"])
        flag = ""
        if vals:
            top = cnt.most_common(1)[0]
            if top[1] / len(vals) >= .8:
                flag = f"{top[1] / len(vals):.0%}가 같은 점수 → 변별이 안 됨(기준이 너무 쉽거나 어려움)"
            low = min(l["점수"] for l in info["levels"] if not is_base(l))
            lowshare = sum(1 for v in vals if v <= low) / len(vals)
            if lowshare >= .3:
                flag += (" · " if flag else "") + f"최저 수준 이하 {lowshare:.0%} → 수업에서 다시 다룰 내용 확인"
        print(f"| {e} | {st.mean(vals) if vals else 0:.2f} | {dist} | {flag} |")
    if double:
        print("\n## 채점자 간 일치도 (A·B)\n\n| 평가요소 | 일치율 | 카파 | 1수준 넘게 차이 |\n|---|---:|---:|---|")
        for e in double:
            lv = [l["점수"] for l in rub[e]["levels"]]
            pairs, far = [], []
            for r in rows:
                x, y = num(r[f"{e}_A"]), num(r[f"{e}_B"])
                if x is None or y is None:
                    continue
                pairs.append((x, y))
                if x in lv and y in lv and abs(lv.index(x) - lv.index(y)) > 1:
                    far.append(f"{r.get('번호', '')} {mask(r.get('이름', ''), a.show_names)}".strip())
            k = kappa(pairs, set(lv))
            agree = sum(1 for x, y in pairs if x == y) / len(pairs) if pairs else 0
            print(f"| {e} | {agree:.0%} | {'-' if k is None else f'{k:.2f}'} | {', '.join(far) or '없음'} |")
        print("\n카파 0.6 미만이면 기준 해석이 채점자마다 다르다는 뜻이다. 차이가 큰 학생 답안을 함께 보고 기준 문장을 고친 뒤 다시 채점한다.")
    print("\n## 확인할 것" + ("\n\n" + "\n".join(f"- {p}" for p in problems) if problems else "\n\n없음"))
    if a.out:
        from openpyxl import Workbook
        wb = Workbook()
        ws = wb.active
        ws.title = "점수"
        ws.append(["학생"] + list(rub) + ["총점", "미채점"])
        for r, (who, total, miss) in zip(rows, out_rows):
            ws.append([who] + [score_of(r, e, double) for e in rub] + [total, ", ".join(miss)])
        ws2 = wb.create_sheet("확인할 것")
        for p in problems:
            ws2.append([p])
        wb.save(a.out)
        print(f"\n파일: {a.out}")


def cmd_feedback(a):
    rub = load_rubric(a.rubric)
    h, rows, single, double = load_scores(a.file, rub)
    from openpyxl import Workbook
    from openpyxl.styles import Alignment
    wb = Workbook()
    ws = wb.active
    ws.title = "피드백 초안"
    ws.append(["번호", "이름", "총점", "현재 수준", "다음 단계", "교사 확인"])
    shown = 0
    for r in rows:
        name = mask(r.get("이름", ""), a.show_names)
        good, nxt, total = [], [], 0.0
        for e, info in rub.items():
            s = score_of(r, e, double)
            lvs = [l for l in info["levels"] if not is_base(l)]
            if s is None:
                nxt.append(f"[{e}] 미제출: 제출 기회와 방법 안내")
                continue
            total += s
            # 가장 가까운 수준(두 채점자 평균일 때)
            cur = min(info["levels"], key=lambda l: abs(l["점수"] - s))
            if cur is lvs[0]:
                good.append(f"[{e}] {cur['기준']}")
            else:
                idx = info["levels"].index(cur)
                up = info["levels"][idx - 1] if idx > 0 else None
                if cur["기준"] and not is_base(cur):
                    good.append(f"[{e}] {cur['기준']}")
                if up:
                    nxt.append(f"[{e}] {up['기준']}")
        ws.append([r.get("번호", ""), name, total, "\n".join(good) or "-", "\n".join(nxt) or "모든 요소에서 최고 수준", ""])
        shown += 1
        if shown <= 3:
            print(f"- {r.get('번호', '')} {name} ({total:g}점)\n  현재 수준: {' / '.join(good) or '-'}\n  다음 단계: {' / '.join(nxt) or '모든 요소 최고 수준'}")
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    for col, w in zip("ABCDEF", (6, 10, 7, 60, 60, 12)):
        ws.column_dimensions[col].width = w
    out = a.out or "피드백초안.xlsx"
    wb.save(out)
    print(f"\n{shown}명 피드백 초안을 저장했습니다: {out}\n채점기준 문장을 그대로 옮긴 초안입니다. 학생 이름을 넣기 전, 교사가 읽고 학생 말로 다듬으세요.")


def main():
    ap = argparse.ArgumentParser(description="수행평가 도구")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("rubric", help="채점기준표 점검")
    r.add_argument("file")
    r.add_argument("--total", type=float, help="이 수행평가의 반영 점수(만점 합계)")
    s = sub.add_parser("scores", help="점수 분석")
    s.add_argument("file")
    s.add_argument("--rubric", required=True)
    s.add_argument("--out")
    s.add_argument("--show-names", action="store_true")
    f = sub.add_parser("feedback", help="학생별 피드백 초안")
    f.add_argument("file")
    f.add_argument("--rubric", required=True)
    f.add_argument("--out")
    f.add_argument("--show-names", action="store_true")
    a = ap.parse_args()
    sys.exit({"rubric": cmd_rubric, "scores": cmd_scores, "feedback": cmd_feedback}[a.cmd](a) or 0)


if __name__ == "__main__":
    main()
