"""스킬 설명 정적 점검: 모델 호출 없이 라우팅 위험을 찾는다.
- 설명 길이(1024자 제한), 호출어 누락, 호출어 충돌, 설명이 비슷한 쌍(혼동 위험)
실행: python3 evals/routing/static_check.py > evals/routing/static_report.md
"""
import json, re, itertools, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parents[2]
skills = json.load(open(ROOT / "skills.json", encoding="utf-8"))["skills"]

def callwords(desc):
    """설명 안의 호출어: '간편 호출어:' 뒤, 따옴표 속 짧은 말, 맨 앞 'X:' 이름."""
    words = set()
    m = re.search(r"간편 호출어:\s*([^.\n]+)", desc)
    if m:
        words |= {w.strip(" /@") for w in m.group(1).split(",") if w.strip()}
    head = re.match(r"^([^\s:—]{2,12})\s*[:—]", desc)
    if head:
        words.add(head.group(1))
    for q in re.findall(r"[“'‘\"]([^”'’\"]{2,20})[”'’\"]", desc):
        words.add(q.strip(" /@"))
    return {w for w in words if re.search(r"[가-힣A-Za-z]", w)}

def grams(text):
    t = re.sub(r"\s+", "", re.sub(r"간편 호출어.*|한국어 요청.*?적용합니다\.", "", text))
    return {t[i:i+2] for i in range(len(t) - 1)}

out = []
out.append(f"# 스킬 설명 정적 점검 ({len(skills)}개)\n")

long = [(s["name"], len(s["description"])) for s in skills if len(s["description"]) > 1024]
out.append("## 1. 설명 길이 1024자 초과\n")
out.append("\n".join(f"- {n}: {l}자" for n, l in long) or "- 없음")

short = [(s["name"], len(s["description"])) for s in skills if len(s["description"]) < 90]
out.append("\n## 2. 설명이 짧은 스킬 (90자 미만: 자연어 요청을 놓칠 위험)\n")
out.append("\n".join(f"- {n}: {l}자" for n, l in sorted(short, key=lambda x: x[1])) or "- 없음")

cw = {s["name"]: callwords(s["description"]) for s in skills}
owner = collections.defaultdict(set)
for n, ws in cw.items():
    for w in ws:
        owner[w].add(n)
coll = {w: ns for w, ns in owner.items() if len(ns) > 1}
out.append("\n## 3. 여러 스킬이 같은 호출어를 가짐\n")
out.append("\n".join(f"- '{w}': {', '.join(sorted(ns))}" for w, ns in sorted(coll.items())) or "- 없음")

nocall = [n for n, ws in cw.items() if not ws]
out.append("\n## 4. 호출어를 찾지 못한 스킬\n")
out.append("\n".join(f"- {n}" for n in nocall) or "- 없음")

g = {s["name"]: grams(s["description"]) for s in skills}
pairs = []
for a, b in itertools.combinations(g, 2):
    if g[a] and g[b]:
        j = len(g[a] & g[b]) / len(g[a] | g[b])
        pairs.append((j, a, b))
pairs.sort(reverse=True)
out.append("\n## 5. 설명이 가장 비슷한 쌍 상위 25 (글자 2-gram Jaccard)\n")
out.append("| 유사도 | 스킬 A | 스킬 B |\n|---:|---|---|")
out += [f"| {j:.2f} | {a} | {b} |" for j, a, b in pairs[:25]]
print("\n".join(out))
