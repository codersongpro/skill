<!-- 스킬 번들: karpathy-guidelines | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/dev-build/references/karpathy-guidelines/guide.md -->
---
name: karpathy-guidelines
description: Behavioral guidelines to reduce common LLM coding mistakes. Use when writing, reviewing, or refactoring code to avoid overcomplication, make surgical changes, surface assumptions, and define verifiable success criteria.
license: MIT
---

# Karpathy Guidelines

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=karpathy-guidelines#skills)

Behavioral guidelines to reduce common LLM coding mistakes, derived from [Andrej Karpathy's observations](https://x.com/karpathy/status/2015883857489522876) on LLM coding pitfalls.

**Tradeoff:** These guidelines bias toward caution over speed. For trivial tasks, use judgment.

## 1. Think Before Coding

**Don't assume. Don't hide confusion. Surface tradeoffs.**

Before implementing:
- State your assumptions explicitly. If uncertain, ask.
- If multiple interpretations exist, present them - don't pick silently.
- If a simpler approach exists, say so. Push back when warranted.
- If something is unclear, stop. Name what's confusing. Ask.

## 2. Simplicity First

**Minimum code that solves the problem. Nothing speculative.**

- No features beyond what was asked.
- No abstractions for single-use code.
- No "flexibility" or "configurability" that wasn't requested.
- No error handling for impossible scenarios.
- If you write 200 lines and it could be 50, rewrite it.

Ask yourself: "Would a senior engineer say this is overcomplicated?" If yes, simplify.

## 3. Surgical Changes

**Touch only what you must. Clean up only your own mess.**

When editing existing code:
- Don't "improve" adjacent code, comments, or formatting.
- Don't refactor things that aren't broken.
- Match existing style, even if you'd do it differently.
- If you notice unrelated dead code, mention it - don't delete it.

When your changes create orphans:
- Remove imports/variables/functions that YOUR changes made unused.
- Don't remove pre-existing dead code unless asked.

The test: Every changed line should trace directly to the user's request.

## 4. Goal-Driven Execution

**Define success criteria. Loop until verified.**

Transform tasks into verifiable goals:
- "Add validation" → "Write tests for invalid inputs, then make them pass"
- "Fix the bug" → "Write a test that reproduces it, then make it pass"
- "Refactor X" → "Ensure tests pass before and after"

For multi-step tasks, state a brief plan:
```
1. [Step] → verify: [check]
2. [Step] → verify: [check]
3. [Step] → verify: [check]
```

Strong success criteria let you loop independently. Weak criteria ("make it work") require constant clarification.

## 5. Adapting to This User (사용자 맞춤 조정)

The user is a non-developer teacher who builds apps with AI and prefers fast progress.

- **Ask vs. assume**: Ask only when the ambiguity would materially change the result (data loss, deleting files, changing architecture, choosing between incompatible approaches). Otherwise state the assumption in one line and proceed — this balances rule 1 with the user's preference for momentum.
- **Explain changes plainly**: After editing, list changed files and what each change does in plain Korean. Avoid unexplained jargon.
- **Verification the user can do**: When automated tests don't exist, give 2–3 concrete manual checks ("버튼을 눌렀을 때 ○○가 보이면 성공").
- **Never silently break working features**: If a requested change risks an existing feature, say so before doing it.

## 참고 파일

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# Karpathy Guidelines 참고 자료: 작업 템플릿 · 점검표 · 예시

## 1. 작업 전 계획 템플릿

```text
이해한 목표: [한 문장]
가정: [모호한 부분에 대한 가정 — 틀리면 알려 주세요]
계획
1. [단계] → 확인: [어떻게 확인]
2. [단계] → 확인:
3. [단계] → 확인:
건드리지 않을 것: [파일·기능]
```

## 2. 작업 후 보고 템플릿 (비개발자용)

```text
바뀐 파일
- src/components/NoticeForm.jsx — 날짜 입력이 비어 있으면 저장 버튼이 눌리지 않게 함
- src/utils/date.js — 요일 계산 함수 추가

직접 확인하는 방법
1. 날짜를 비우고 저장을 누르면 "날짜를 입력해 주세요"가 보이면 성공
2. 2026-10-13을 넣으면 "(화)"가 붙으면 성공

영향 가능성: 기존 알림장 목록 화면은 건드리지 않음
```

## 3. 원칙별 점검표

```text
[1. 먼저 생각하기]
- [ ] 가정을 적었다 / 해석이 여러 개면 물었다
- [ ] 더 단순한 방법이 있으면 말했다
[2. 단순하게]
- [ ] 요청하지 않은 기능·설정·추상화 없음
- [ ] 한 번만 쓰는 코드에 추상화 없음
[3. 수술하듯 바꾸기]
- [ ] 바뀐 줄이 모두 요청과 직접 연결됨
- [ ] 주변 코드 "개선"·포맷 변경 없음
- [ ] 내 변경으로 안 쓰게 된 것만 정리
[4. 목표로 검증]
- [ ] 성공 기준을 확인 가능한 형태로 정함
- [ ] 테스트 또는 수동 확인 2~3개 제시
[5. 이 사용자]
- [ ] 큰 위험(데이터 삭제·구조 변경)만 묻고 나머지는 가정 후 진행
- [ ] 바뀐 파일과 효과를 쉬운 한국어로
```

## 4. 예시: 과한 변경 vs 수술적 변경

요청: "저장 버튼 색을 파란색으로 바꿔줘"

```diff
- <button className="btn">저장</button>
+ <button className="btn btn-primary">저장</button>
```
하지 말 것: 버튼 컴포넌트 새로 만들기, 다른 버튼 색 통일, CSS 파일 정리, 변수명 변경.


---

# 저작권 및 이용 약관: karpathy-guidelines

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

forrestchang/andrej-karpathy-skills에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) forrestchang (andrej-karpathy-skills contributors)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
