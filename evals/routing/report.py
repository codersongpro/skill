"""라우팅 결과 jsonl 을 채점해 마크다운 보고서를 만든다.
병합된 옛 스킬 이름은 scripts/merge_map.py 로 지금 이름에 맞춰 채점한다 (전후 비교가 같은 기준이 되도록).
실행: python3 evals/routing/report.py 결과1.jsonl [결과2.jsonl ...] > 보고서.md
"""
import json, sys, collections, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "scripts"))
from merge_map import MERGED

def m(x):
    return MERGED.get(x, x)

def is_hit(row):
    accepted = {m(row["expected"])} | {m(alias) for alias in row["accept"].split("|") if alias}
    return row.get("status") != "error" and m(row["chosen"]) in accepted

def score(path):
    with open(path, encoding="utf-8") as source:
        rs = [json.loads(line) for line in source]
    out = {"n_pos": 0, "hit": 0, "strict": 0, "none": 0, "tool": 0, "wrong": [], "neg": 0, "neg_ok": 0,
           "miss": collections.Counter(), "cost": sum(r.get("cost", 0) for r in rs),
           "errors": 0, "usage": collections.Counter(), "usage_rows": 0}
    for r in rs:
        if r.get("status") == "error" or r["chosen"].startswith("error:"):
            out["errors"] += 1
            continue
        if r.get("usage"):
            out["usage"].update(r["usage"])
            out["usage_rows"] += 1
        ch = m(r["chosen"])
        hit = is_hit(r)
        if r["type"] == "negative":
            out["neg"] += 1; out["neg_ok"] += hit
            continue
        out["n_pos"] += 1; out["hit"] += hit
        out["strict"] += hit and r["raw"].startswith("skill:")
        if r["chosen"] == "none":
            out["none"] += 1; out["tool"] += r["raw"].startswith("tool:")
            out["miss"][m(r["expected"])] += 1
        elif not hit:
            out["wrong"].append((r["id"], m(r["expected"]), ch, r["prompt"]))
    return out

def main():
    files = sys.argv[1:]
    res = {pathlib.Path(f).stem: score(f) for f in files}
    pct = lambda a, b: f"{a}/{b} ({a / b:.0%})" if b else "-"
    print("| 결과 | 양성 적중 | 플러그인 스킬로 적중 | 스킬 안 부름 | (그중 다른 도구 먼저) | 다른 스킬 | 음성 정확 | 실행 오류 | 비용 |")
    print("|---|---|---|---|---|---|---|---|---|")
    for k, o in res.items():
        print(f"| {k} | {pct(o['hit'], o['n_pos'])} | {pct(o['strict'], o['n_pos'])} | {o['none']} | {o['tool']} | "
              f"{len(o['wrong'])} | {pct(o['neg_ok'], o['neg'])} | {o['errors']} | ${o['cost']:.2f} |")
    for k, o in res.items():
        if o["usage_rows"]:
            usage = ", ".join(f"{field}={value:,}" for field, value in o["usage"].items())
            print(f"\n{k} {o['usage_rows']}건의 토큰 합계 · {usage}\n")
        print(f"\n### {k}: 다른 스킬로 간 경우\n")
        for i, e, c, p in o["wrong"]:
            print(f"- {i} 기대 `{e}` → `{c}` — {p}")
        print(f"\n### {k}: 스킬을 안 부른 경우 (스킬별 횟수)\n")
        print(", ".join(f"`{s}` {n}" for s, n in sorted(o["miss"].items(), key=lambda x: (-x[1], x[0]))) or "없음")

if __name__ == "__main__":
    main()
