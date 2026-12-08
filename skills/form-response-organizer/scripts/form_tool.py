#!/usr/bin/env python3
"""구글폼·설문 응답 정리기: 중복 제출 정리, 명단 대조(미제출자·오타 의심), 문항별 집계, 학급별 분리.

사용 예:
  python form_tool.py 응답.csv
  python form_tool.py 응답.csv --roster 명단.xlsx --out 정리.xlsx
  python form_tool.py 응답.xlsx --roster 명단.csv --keep first --split 반 --out 정리.xlsx

응답 파일: 구글폼 '응답 → 스프레드시트/CSV 다운로드' 그대로. 첫 열이 타임스탬프면 자동 인식.
명단 파일: 반·번호·이름(또는 학번·이름) 열. 응답과 같은 식별 열을 쓴다.
식별 방법(자동 선택): 학번 → 반+번호 → 반+이름 → 이름.
개인정보: 화면 출력에는 이름을 가린다(홍○동). --show-names 를 주면 그대로 쓴다. 저장 파일은 교사용이므로 실명 유지.
"""
import argparse, csv, difflib, io, math, re, sys
from datetime import datetime
from pathlib import Path

TS_ALIASES = ("타임스탬프", "Timestamp", "timestamp", "제출 시간", "응답 시간", "제출일시")
ALIASES = {
    "학번": ("학번", "학생번호", "학번(5자리)"),
    "반": ("반", "학급", "학반"),
    "번호": ("번호", "출석번호", "번"),
    "이름": ("이름", "성명", "학생 이름", "학생이름", "학생명", "자녀 이름", "자녀이름", "학생 성명"),
}
SKIP_SUMMARY = {"이메일 주소", "Email Address", "이메일", "점수", "Score"}


def decode(raw):
    for enc in ("utf-8-sig", "cp949"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            pass
    sys.exit("오류: 인코딩을 알 수 없습니다. CSV UTF-8로 저장해 주세요.")


def read_table(path):
    p = Path(path)
    ext = p.suffix.lower()
    if ext == ".xls":
        sys.exit("오류: .xls 는 읽을 수 없습니다. .xlsx 또는 CSV로 저장해 주세요.")
    if ext in (".xlsx", ".xlsm"):
        from openpyxl import load_workbook
        ws = load_workbook(p, read_only=True, data_only=True).worksheets[0]
        rows = [["" if v is None else (v.strftime("%Y-%m-%d %H:%M:%S") if isinstance(v, datetime) else str(v).strip())
                 for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        rows = [[c.strip() for c in r] for r in csv.reader(io.StringIO(decode(p.read_bytes())))]
    rows = [r for r in rows if any(c for c in r)]
    if not rows:
        sys.exit(f"오류: {path} 가 비어 있습니다.")
    width = max(len(r) for r in rows)
    need = max(2, math.ceil(width / 2))
    hi = next((i for i, r in enumerate(rows) if sum(1 for c in r if c) >= need), 0)
    header = [h or f"열{j + 1}" for j, h in enumerate(rows[hi] + [""] * (width - len(rows[hi])))]
    return header, [dict(zip(header, r + [""] * (width - len(r)))) for r in rows[hi + 1:]]


def find(header, key):
    names = ALIASES[key]
    for h in header:
        if h.strip() in names:
            return h
    for h in header:  # '학생 이름을 적어 주세요' 같은 긴 질문
        if any(n in h for n in names) and len(h) <= 30:
            return h
    return None


def clean_name(s):
    return re.sub(r"[\s()\[\]0-9]", "", s)


def clean_num(s):
    m = re.search(r"\d+", s or "")
    return str(int(m.group())) if m else ""


def mask(name):
    if len(name) <= 1:
        return name
    if len(name) == 2:
        return name[0] + "○"
    return name[0] + "○" * (len(name) - 2) + name[-1]


def parse_ts(s):
    s = s.strip()
    s2 = s.replace("오전", "AM").replace("오후", "PM")
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y/%m/%d %H:%M:%S", "%Y. %m. %d %p %I:%M:%S", "%Y. %m. %d. %p %I:%M:%S",
                "%m/%d/%Y %H:%M:%S", "%Y-%m-%d %H:%M", "%Y. %m. %d %H:%M:%S"):
        try:
            return datetime.strptime(s2, fmt)
        except ValueError:
            continue
    return None


def make_key(row, cols):
    """식별 키: 학번 / 반+번호 / 반+이름 / 이름"""
    if cols.get("학번") and clean_num(row[cols["학번"]]):
        return ("학번", clean_num(row[cols["학번"]]))
    if cols.get("반") and cols.get("번호") and clean_num(row[cols["번호"]]):
        return ("반번호", clean_num(row[cols["반"]]), clean_num(row[cols["번호"]]))
    if cols.get("반") and cols.get("이름"):
        return ("반이름", clean_num(row[cols["반"]]), clean_name(row[cols["이름"]]))
    if cols.get("이름"):
        return ("이름", clean_name(row[cols["이름"]]))
    return None


def main():
    ap = argparse.ArgumentParser(description="구글폼 응답 정리")
    ap.add_argument("responses")
    ap.add_argument("--roster", help="명단 파일(CSV·XLSX)")
    ap.add_argument("--keep", choices=("last", "first"), default="last", help="중복 제출 시 남길 응답")
    ap.add_argument("--split", help="이 열 기준으로 시트를 나눔(예: 반)")
    ap.add_argument("--multi-sep", default=", ", help="체크박스 문항 구분자(구글폼 기본 ', ')")
    ap.add_argument("--show-names", action="store_true")
    ap.add_argument("--out", help="결과 저장(.xlsx 권장)")
    a = ap.parse_args()

    header, rows = read_table(a.responses)
    ts_col = next((h for h in header if h.strip() in TS_ALIASES), None)
    cols = {k: find(header, k) for k in ALIASES}
    show = (lambda n: n) if a.show_names else mask

    # 1) 중복 제출 정리
    keyed, nokey = {}, []
    order = sorted(range(len(rows)), key=lambda i: (parse_ts(rows[i][ts_col]) or datetime.min) if ts_col else i)
    dups = {}
    for i in order:
        k = make_key(rows[i], cols)
        if not k or not k[-1]:
            nokey.append(rows[i])
            continue
        if k in keyed:
            dups.setdefault(k, [keyed[k]]).append(rows[i])
            if a.keep == "last":
                keyed[k] = rows[i]
        else:
            keyed[k] = rows[i]
    final = list(keyed.values()) + nokey
    id_desc = {"학번": "학번", "반번호": "반+번호", "반이름": "반+이름", "이름": "이름"}
    kinds = {k[0] for k in keyed}

    print(f"# 설문 응답 정리\n\n- 원 응답 {len(rows)}건 → 정리 후 {len(final)}건 (중복 제출 {sum(len(v) - 1 for v in dups.values())}건 정리, '{a.keep}' 유지)")
    print(f"- 식별 기준: {', '.join(id_desc[k] for k in kinds) or '없음'} · 인식한 열: " +
          ", ".join(f"{k}='{v}'" for k, v in cols.items() if v))
    if nokey:
        print(f"- 식별 정보가 없는 응답 {len(nokey)}건: 그대로 집계에 포함")

    if dups:
        print("\n## 중복 제출\n")
        for k, lst in dups.items():
            who = show(lst[0][cols["이름"]]) if cols.get("이름") else "/".join(k[1:])
            times = [r[ts_col] for r in lst] if ts_col else []
            changed = [h for h in header if h != ts_col and len({r[h] for r in lst}) > 1]
            print(f"- {who}: {len(lst)}회" + (f" ({', '.join(times)})" if times else "") +
                  (f" · 답이 바뀐 문항: {', '.join(changed[:5])}" if changed else " · 같은 답"))

    # 2) 명단 대조
    not_sub, unmatched = [], []
    if a.roster:
        rh, rrows = read_table(a.roster)
        rcols = {k: find(rh, k) for k in ALIASES}
        rkeys = {}
        for r in rrows:
            k = make_key(r, rcols)
            if k and k[-1]:
                rkeys[k] = r
        if not kinds & {k[0] for k in rkeys}:
            # 응답과 명단의 식별 방식이 다르면 공통으로 가능한 방식으로 다시 맞춤
            common = [c for c in ("학번", "번호", "이름") if cols.get(c) and rcols.get(c)]
            sys.exit(f"오류: 응답과 명단의 식별 열이 맞지 않습니다. 응답 열 {cols}, 명단 열 {rcols}. 공통 열: {common}")
        submitted = set(keyed)
        not_sub = [r for k, r in rkeys.items() if k not in submitted]
        unmatched = [(k, keyed[k]) for k in keyed if k not in rkeys]
        name_mismatch = []
        if cols.get("이름") and rcols.get("이름"):
            for k in keyed:
                if k in rkeys and k[0] in ("학번", "반번호"):
                    a_nm, r_nm = clean_name(keyed[k][cols["이름"]]), clean_name(rkeys[k][rcols["이름"]])
                    if a_nm and r_nm and a_nm != r_nm:
                        name_mismatch.append((k, a_nm, r_nm))
        rate = (len(rkeys) - len(not_sub)) / len(rkeys) if rkeys else 0
        print(f"\n## 명단 대조\n\n- 명단 {len(rkeys)}명 · 제출 {len(rkeys) - len(not_sub)}명 ({rate:.0%}) · 미제출 {len(not_sub)}명 · 명단에 없는 응답 {len(unmatched)}건")
        if not_sub:
            by = {}
            for r in not_sub:
                g = r[rcols["반"]] if rcols.get("반") else "전체"
                by.setdefault(g, []).append(r)
            print("\n### 미제출자\n")
            for g, lst in sorted(by.items(), key=lambda x: clean_num(x[0]).zfill(3)):
                items = [(f"{r[rcols['번호']]}번 " if rcols.get("번호") else "") + (show(r[rcols["이름"]]) if rcols.get("이름") else "") for r in lst]
                print(f"- {g}{'반' if g.isdigit() else ''}: " + ", ".join(i.strip() for i in items))
        if name_mismatch:
            print("\n### 번호는 맞는데 이름이 다른 응답 (오타 또는 번호 착오 확인)\n")
            for k, an, rn in name_mismatch:
                print(f"- {'/'.join(k[1:])}: 응답 '{show(an)}' ↔ 명단 '{show(rn)}'")
        if unmatched:
            print("\n### 명단에 없는 응답 (오타·전학·번호 착오 의심)\n")
            names_in_roster = [clean_name(r[rcols["이름"]]) for r in rrows] if rcols.get("이름") else []
            for k, r in unmatched:
                nm = clean_name(r[cols["이름"]]) if cols.get("이름") else ""
                guess = difflib.get_close_matches(nm, names_in_roster, n=1, cutoff=0.5) if nm else []
                where = (f"{r[cols['반']]}반 " if cols.get("반") else "") + (f"{r[cols['번호']]}번 " if cols.get("번호") else "")
                print(f"- {where}{show(nm) if nm else '/'.join(k[1:])}"
                      + (f" → 명단의 '{show(guess[0])}'일 가능성" if guess else ""))

    # 3) 문항별 집계
    q_cols = [h for h in header if h not in (ts_col, *[c for c in cols.values() if c]) and h not in SKIP_SUMMARY]
    print("\n## 문항별 집계\n")
    free = {}
    summary_rows = [["문항", "선택지/값", "응답 수", "비율"]]
    for q in q_cols:
        vals = [r[q] for r in final if r[q]]
        if not vals:
            continue
        uniq = set(vals)
        nums = [float(v) for v in vals if re.fullmatch(r"-?\d+(\.\d+)?", v)]
        if len(nums) == len(vals) and len(uniq) > 6:
            avg = sum(nums) / len(nums)
            print(f"### {q}\n- 숫자 응답 {len(nums)}건 · 평균 {avg:.2f} · 최소 {min(nums):g} · 최대 {max(nums):g}\n")
            summary_rows.append([q, "평균", len(nums), round(avg, 2)])
            continue
        multi = any(a.multi_sep in v for v in vals)
        counts = {}
        for v in vals:
            for part in (v.split(a.multi_sep) if multi else [v]):
                counts[part.strip()] = counts.get(part.strip(), 0) + 1
        avg_len = sum(len(v) for v in vals) / len(vals)
        if avg_len > 15 or (len(counts) > 8 and len(counts) > len(vals) * 0.5):
            free[q] = vals
            print(f"### {q}\n- 서술형 {len(vals)}건 → '서술형' 시트에 원문 정리 (AI 요약 대상)\n")
            continue
        print(f"### {q}" + (" (복수 선택)" if multi and "복수" not in q else "") + f"\n\n| 응답 | 수 | 비율 |\n|---|---|---|")
        for k, c in sorted(counts.items(), key=lambda x: -x[1]):
            print(f"| {k} | {c} | {c / len(vals):.0%} |")
            summary_rows.append([q, k, c, round(c / len(vals), 3)])
        print()

    if a.out:
        sheets = {"정리된 응답": [header] + [[r[h] for h in header] for r in final], "집계": summary_rows}
        if a.roster:
            sheets["미제출자"] = [rh] + [[r[h] for h in rh] for r in not_sub]
            sheets["명단에 없는 응답"] = [header] + [[r[h] for h in header] for _, r in unmatched]
        if dups:
            dl = [["식별", "제출 순서"] + header]
            for k, lst in dups.items():
                for j, r in enumerate(lst, 1):
                    dl.append(["/".join(k[1:]), j] + [r[h] for h in header])
            sheets["중복 제출"] = dl
        if free:
            fl = [["문항", "응답"]]
            for q, vals in free.items():
                fl += [[q, v] for v in vals]
            sheets["서술형"] = fl
        if a.split:
            if a.split not in header:
                sys.exit(f"오류: --split 열 '{a.split}' 이 없습니다.")
            groups = {}
            for r in final:
                groups.setdefault(r[a.split] or "미기재", []).append(r)
            for g, lst in sorted(groups.items()):
                sheets[f"{a.split}_{g}"[:31]] = [header] + [[r[h] for h in header] for r in lst]
        save(a.out, sheets)
        print(f"저장: {a.out} (시트: {', '.join(sheets)})")


def save(path, sheets):
    p = Path(path)
    if p.suffix.lower() != ".xlsx":
        with open(p, "w", newline="", encoding="utf-8-sig") as f:
            csv.writer(f).writerows(next(iter(sheets.values())))
        return
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill
    wb = Workbook()
    wb.remove(wb.active)
    for name, rows in sheets.items():
        ws = wb.create_sheet(re.sub(r"[\[\]:*?/\\]", "_", name)[:31])
        for r in rows:
            ws.append(r)
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="E2EFDA")
        ws.freeze_panes = "A2"
    wb.save(p)


if __name__ == "__main__":
    main()
