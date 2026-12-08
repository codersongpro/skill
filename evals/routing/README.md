# 스킬 호출(라우팅) 평가

스킬이 **필요한 순간에 실제로 불리는지**를 사람이 아닌 실제 Claude Code로 잰다.
설명(description)을 고치거나 스킬을 합치고 나면 같은 문장으로 다시 돌려 전후를 비교한다.

## 파일

| 파일 | 내용 |
|---|---|
| `cases.csv` | 평가 문장 218개. 스킬마다 호출어 없는 자연어 2개(206개), 스킬이 필요 없는 문장 12개. `accept`는 함께 정답으로 인정하는 스킬 |
| `static_check.py` | 모델 호출 없이 설명 길이·호출어 충돌·설명 유사도를 점검 → `static_report.md` |
| `run_routing.py` | 문장마다 새 헤드리스 세션을 열어 모델이 처음 부른 스킬을 기록 → `results/<모델>[-태그].jsonl` |
| `report.py` | 결과를 채점해 표로 만든다. 병합된 옛 이름은 `scripts/merge_map.py`로 지금 이름에 맞춰 채점 |
| `REPORT.md` | 최근 평가 결과와 해석 |
| `workflow-cases.csv` | 스킬 이름을 쓰지 않는 통합 워크플로와 경계 사례 |

## 실행

```bash
python3 evals/routing/static_check.py > evals/routing/static_report.md
```

```bash
python3 evals/routing/run_routing.py --model sonnet -j 6 --tag 202612
```

```bash
python3 evals/routing/report.py evals/routing/results/sonnet-202612.jsonl
```

- 비용: Sonnet 1회 약 $0.06~0.08, 218문장 약 $14. Haiku는 1회 약 $0.004지만 스킬을 거의 부르지 않아 측정 도구로 부적합했다.
- 결과 파일은 덮어쓰지 않는다. 같은 이름이 있으면 `--tag`로 다른 이름을 준다.
- 통합 경계를 확인하려면 `--cases evals/routing/workflow-cases.csv`를 지정한다. 전후 비용과 토큰은 같은 모델·케이스·플러그인 환경의 별도 실행으로 비교한다.
- 인증 실패나 도구 시작 실패는 분류 결과와 별도로 센다. 모델이 제공한 입력·캐시·출력 토큰을 각각 저장한다. 호출 평가는 최종 산출물의 정확도까지 판정하지 않는다.

## 한계 (결과를 읽을 때)

- 평가 문장은 스킬을 만든 쪽이 썼다. 실제 사용자 문장(대화 기록)을 모아 `cases.csv`에 더하는 것이 다음 단계다.
- 실행 환경에 claude.ai 계정의 동기화 스킬(`anthropic-skills:*`)이 함께 실린다. 같은 이름이면 같은 스킬로 채점하고, 표의 "플러그인 스킬로 적중"은 이 저장소 플러그인(`skill:*`)으로 불린 경우만 센다.
- 문장에 "이 보고서", "첨부한" 같은 말이 있으면 모델이 파일부터 찾으려 해서 스킬을 부르지 않는 경우가 있다("다른 도구 먼저").
- 한 번 실행 결과다. 같은 문장도 실행마다 달라질 수 있다.
