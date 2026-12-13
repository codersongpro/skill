<!-- 스킬 번들: bro | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/bro/SKILL.md -->
---
name: "bro"
description: "쉽게말해: 바로 앞 답변을 전문 용어 없이 사람끼리 말하듯 더 쉽고 짧게 다시 말한다. '쉽게 말해줘', '무슨 말이야?', '한 줄로', '용어 빼고 다시', '/bro', '/쉽게말해'처럼 방금 한 설명을 다시 풀어 달라는 요청에만 쓴다. 새 글을 문서 문체로 다듬는 일은 songpro-munche를 쓴다. 호출어: 쉽게말해, /쉽게말해, /bro."
metadata:
  added: "2026-12-12"
  display-name: "쉽게말해"
  category: "docs"
  language: "ko"
  aliases: "/쉽게말해, @쉽게말해, 쉽게말해, /bro, bro"
  source-repository: "cursor/plugins"
  source-commit: "c6a1d764ee9eb0308ee099e17c04e566c76128b9"
  source-license: "MIT"
---

# 쉽게말해 (bro)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=bro#skills)

원 저작물: [cursor/plugins](https://github.com/cursor/plugins/tree/c6a1d764ee9eb0308ee099e17c04e566c76128b9/pstack/skills/bro)의 `pstack/skills/bro` (Copyright (c) 2026 Lauren Tan, MIT). 영어 원문과 라이선스는 [references/upstream/](https://raw.githubusercontent.com/codersongpro/skill/main/skills/bro/references/upstream/SKILL.md)에 그대로 두었다. 이 본문은 원문 지시를 한국어로 옮기고 사용 조건을 덧붙인 수정본이다.

## 하는 일

바로 앞에 내가 한 답변을 다시 말한다. 전문 용어를 빼고, 앞뒤가 맞게, 더 쉽고 짧게, 사람이 사람에게 말하듯 쓴다.

## 다시 말하는 법

1. 앞 답변의 결론을 첫 문장에 둔다.
2. 전문 용어·약어·영어 표현은 일상어로 바꾼다. 꼭 남겨야 하면 괄호로 한 번만 풀어 준다.
3. 앞 답변에 없던 사실·수치·주장을 더하지 않는다. 숫자·날짜·이름은 그대로 둔다.
4. 길이는 앞 답변보다 짧게 한다. 목록과 표는 필요할 때만 남긴다.
5. 앞 답변에 할 일이 있었다면 마지막에 그 일만 한 줄로 다시 적는다.

다시 말할 앞 답변이 없으면 무엇을 쉽게 풀어 줄지 묻는다.

## 사용 예시와 연결 스킬

> 방금 설명 너무 어려워. 쉽게 말해줘.

> 방금 정리해 준 연말정산 설명, 부모님께 전화로 말씀드릴 수 있게 용어 빼고 다시 말해줘.

- `songpro-munche` — 쉽게 푼 내용을 안내문·보고서 같은 문서 문체로 다시 쓸 때
- `songpro-hakbumo` — 쉽게 푼 설명을 학부모에게 보낼 문자로 바꿀 때


---

## 🧩 원본 하위 스킬·자료 (링크)

`references/upstream/`의 원본 파일 2개는 번들에 넣지 않고 링크로 둡니다. 본문의 단계 표에서 필요한 문서만 열어 읽습니다. Claude에 zip으로 설치했다면 파일이 이미 들어 있습니다.

- `references/upstream/SKILL.md`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/bro/references/upstream/SKILL.md
- `references/upstream/LICENSE`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/bro/references/upstream/LICENSE


---

# 저작권 및 이용 약관: bro

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

cursor/plugins pstack (Lauren Tan)에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2026 Lauren Tan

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
