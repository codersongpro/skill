"""실제 Claude Code에서 스킬 라우팅을 재는 평가기.
각 문장을 새 세션(헤드리스)에 한 번씩 넣고, 모델이 처음 부른 스킬을 기록한다.

실행 예:
  python3 evals/routing/run_routing.py --model haiku -j 6
  python3 evals/routing/run_routing.py --model sonnet --only-failed evals/routing/results/haiku.jsonl
결과: evals/routing/results/<model>.jsonl, 요약은 report.py 로 만든다.

주의: 이 저장소 폴더 밖(빈 임시 폴더)에서 실행해 AGENTS.md 가 판단에 끼지 않게 한다.
claude.ai 계정에 같은 스킬이 동기화돼 있으면 'anthropic-skills:X' 로 불릴 수 있어 이름만 비교한다.
"""
import argparse, csv, json, pathlib, subprocess, tempfile, concurrent.futures as cf

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def route(prompt, model, cwd):
    cmd = ["claude", "-p", prompt, "--plugin-dir", str(ROOT), "--max-turns", "1", "--model", model,
           "--output-format", "stream-json", "--verbose", "--tools", "Skill"]
    try:
        out = subprocess.run(cmd, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=180).stdout
    except subprocess.TimeoutExpired:
        return {"chosen": "error:timeout", "raw": "", "cost": 0}
    chosen, raw, cost, text = "none", "", 0.0, ""
    for line in out.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        if d.get("type") == "assistant" and chosen == "none":
            for c in d["message"]["content"]:
                if c.get("type") == "tool_use":
                    if c.get("name") == "Skill":
                        raw = c["input"].get("skill", "")
                        chosen = raw.split(":")[-1]
                    else:  # 스킬 대신 다른 도구부터 쓰려 한 경우
                        raw = "tool:" + c.get("name", "")
                    break
                if c.get("type") == "text":
                    text += c["text"]
        if d.get("type") == "result":
            cost = d.get("total_cost_usd") or 0.0
    return {"chosen": chosen, "raw": raw, "cost": cost, "text": text[:160]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="haiku")
    ap.add_argument("-j", type=int, default=6)
    ap.add_argument("--cases", default=str(HERE / "cases.csv"))
    ap.add_argument("--only-failed", help="이전 결과 jsonl에서 틀린 케이스만 다시 실행")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--tag", default="", help="결과 파일 이름 뒤에 붙일 말 (예: after)")
    a = ap.parse_args()
    cases = list(csv.DictReader(open(a.cases, encoding="utf-8")))
    if a.only_failed:
        bad = {r["id"] for r in map(json.loads, open(a.only_failed, encoding="utf-8")) if not r["ok"]}
        cases = [c for c in cases if c["id"] in bad]
    cases = cases[: a.limit] if a.limit else cases
    outdir = HERE / "results"; outdir.mkdir(exist_ok=True)
    suffix = ("-" + a.tag if a.tag else "") + ("-recheck" if a.only_failed else "")
    outpath = outdir / f"{a.model}{suffix}.jsonl"
    if outpath.exists():  # 이전 결과를 덮어쓰지 않는다
        raise SystemExit(f"{outpath} 가 이미 있습니다. --tag 로 다른 이름을 주세요.")
    cwd = tempfile.mkdtemp(prefix="route-")
    done, total = 0, 0.0
    with open(outpath, "w", encoding="utf-8") as f, cf.ThreadPoolExecutor(a.j) as ex:
        futs = {ex.submit(route, c["prompt"], a.model, cwd): c for c in cases}
        for fu in cf.as_completed(futs):
            c, r = futs[fu], fu.result()
            ok_set = {c["expected"]} | {x for x in c["accept"].split("|") if x}
            r.update(id=c["id"], expected=c["expected"], accept=c["accept"], type=c["type"], prompt=c["prompt"],
                     ok=r["chosen"] in ok_set, exact=r["chosen"] == c["expected"])
            f.write(json.dumps(r, ensure_ascii=False) + "\n"); f.flush()
            done += 1; total += r["cost"]
            if not r["ok"]:
                print(f"[{done}/{len(cases)}] ✗ {c['id']} 기대 {c['expected']} → {r['chosen']}")
    print(f"완료 {done}건, 비용 ${total:.2f} → {outpath}")

if __name__ == "__main__":
    main()
