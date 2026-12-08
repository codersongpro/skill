<!-- 스킬 번들: songpro-landing | 원본: https://github.com/codersongpro/skill/tree/main/skills/songpro-landing -->
---
name: songpro-landing
description: 랜딩페이지 제작: 직접 만든 앱·도구, 연수·행사·공모전 소개 페이지를 그 프로젝트에 맞춰 만든다. 정해진 테마 없이 대상·분위기·앱 화면을 보고 가장 어울리는 디자인을 에이전트가 직접 고르고, 폰트도 그에 맞게 고른다. 호출어: 랜딩페이지 제작, /랜딩페이지 제작.
---

# 송프로 랜딩페이지 제작

송프로가 만든 앱이나 기획한 행사를 한 페이지로 소개한다. 페이지 디자인은 정해진 틀 하나로 찍어내지 않는다. 소개하는 대상, 보는 사람, 실제 앱 화면을 보고 가장 어울리는 디자인을 매번 새로 정한다. 예시는 참고만 하고 그대로 따르지 않는다.

## 글씨·문체 원칙 (모든 단계에 적용)

랜딩페이지는 훑어보는 글이다. 읽기 쉬운 것이 꾸밈보다 먼저다.

문체: 장황하게 쓰지 않는다
- 한 문장에 한 가지 내용. 문장은 40자 안팎, 길어도 60자를 넘기지 않는다
- 설명 문단은 두 문장, 많아야 세 문장. 넘치면 목록이나 표로 바꾼다
- 같은 말을 제목·설명·버튼에서 되풀이하지 않는다. "~할 수 있습니다", "다양한", "효과적으로", "편리하게" 같은 군말은 지운다
- 어려운 말 대신 쉬운 말, 추상어 대신 구체적인 숫자·장면·동사

가독성: 한눈에 읽히게
- 섹션마다 제목 → 한두 줄 설명 → 내용(카드·목록·화면) 순서를 지킨다
- 본문 줄 길이 640px(한글 약 35~40자) 이내, 줄 간격 1.6~1.7, 문단 사이 여백을 넉넉히
- 글자색은 배경과 대비 4.5:1 이상. 연한 회색 본문은 쓰지 않는다
- 강조는 굵기나 색 하나로만. 굵게·색·밑줄을 한꺼번에 쓰지 않는다

폰트 크기: 너무 작게 하지 않는다
- 본문 16px 이상(권장 17~18px), 보조 설명·캡션·라벨도 14px 이상. 12px 이하는 쓰지 않는다
- 버튼 글자 16px 이상, 터치 영역 44px 이상
- 제목은 모바일 28px 이상, 데스크톱 40px 이상. `clamp()`로 화면에 따라 키우되 최소값을 위 기준에 맞춘다
- 목업 안의 글자도 실제로 읽혀야 하는 내용이면 14px 이상. 장식용 글자만 예외로 하고 `aria-hidden="true"`를 붙인다

## 폰트 원칙

폰트도 디자인처럼 프로젝트마다 고른다. 따로 고를 이유가 없으면 Pretendard Variable로 시작하지만, 본문과 제목 모두 더 어울리는 폰트가 있으면 그걸 쓴다. 예를 들어 손글씨 느낌의 학생 행사면 본문까지 둥근 고딕으로, 공식 연수면 제목을 명조로 바꿀 수 있다.

- 고르는 기준: 한글 글자 수(완성형 2,350자 이상 또는 KS X 1001 전체)가 충분하고, 본문으로 쓸 폰트는 작은 크기에서도 잘 읽혀야 한다. 폰트는 한두 가지, 많아야 세 가지.
- 고르는 곳: Google Fonts, 눈누(noonnu.cc), 각 폰트 공식 배포처. SIL OFL처럼 웹폰트 사용과 상업적 이용이 허용된 폰트만 쓴다. 라이선스를 확인하고 페이지 소스 주석에 폰트 이름·출처·라이선스를 적는다.
- 내려받는 방법: 간단한 페이지는 CDN(jsDelivr, Google Fonts) 링크로 불러온다. 자기 도메인에 배포하거나 오프라인에서도 열려야 하면 woff2 파일을 내려받아 `fonts/` 폴더에 두고 `@font-face`로 연결한다. 한글 폰트는 서브셋(dynamic subset)이나 woff2만 써서 용량을 줄인다.
- 대체 순서: font-family 끝에는 시스템 한글 폰트를 붙인다. 예: `"고른폰트", "Pretendard Variable", Pretendard, -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Malgun Gothic", sans-serif`
- `font-display: swap`으로 폰트가 늦게 와도 글자가 먼저 보이게 한다.

분위기별 폰트 예 (참고용, 프로젝트에 더 맞는 폰트가 있으면 그걸 쓴다)

| 분위기 | 제목 | 본문·숫자·라벨 |
|---|---|---|
| 깔끔한 실무 도구 | Pretendard Variable, Wanted Sans, 영문은 Inter | Pretendard Variable, SUIT, 숫자는 Inter (tabular-nums) |
| 차분한 업무 앱 | SUIT, Gmarket Sans Bold, 영문은 Manrope | IBM Plex Sans KR, Noto Sans KR, SUIT |
| 개발·기술 | 영문 Space Grotesk, 한글 Galmuri(픽셀) | Pretendard Variable 또는 IBM Plex Sans KR, 코드는 JetBrains Mono·D2Coding |
| 학생·축제 | Jalnan(잘난체), Black Han Sans, Ownglyph 계열 | NanumSquare Round, Gowun Dodum 같은 둥근 고딕 |
| 연수·공식 행사 | Noto Serif KR, 마루부리, 리디바탕 | Noto Sans KR, IBM Plex Sans KR |

함께 쓰는 자료 (이 스킬 폴더 안에 들어 있어 따로 설치할 필요 없음)
- `references/humanize-korean.md`: 문구를 다 쓴 뒤 읽고 A~J 패턴을 걷어낸다. 내용·수치·고유명사는 건드리지 않는다.
- `references/frontend-design.md`: 레이아웃·타이포를 정할 때 읽는다. 크림 배경+세리프 제목+테라코타 포인트 조합은 쓰지 않는다.
- `references/design-examples.md`: 실제로 써 본 디자인 방향 예시 세 가지(클린 블루, 웜 스톤, 터미널 네온)의 색 변수와 섹션 흐름. 참고용이다.
- `references/theme-factory.md`, `references/themes/`, `references/theme-showcase.pdf`: 색 조합 아이디어를 얻을 때 본다. 폰트는 가져오지 않는다(서버용 영문 폰트라 한글 웹에 맞지 않음).
- `references/security-check.md`: 신청 폼, 외부 API, 개인정보가 얽히면 읽고 점검한다.
- `references/licenses/`: 포함된 자료의 출처와 라이선스.

같은 이름의 스킬이 따로 설치돼 있어도 이 폴더의 파일을 기준으로 한다.

## 1. 인터뷰

이미 받은 정보는 다시 묻지 않는다. 비어 있는 것 중 결과를 크게 바꾸는 것만 최대 5개, 선택지와 함께 묻는다.

1. 무엇을 소개하나: 앱·도구 / 연수·워크숍 / 행사·대회 / 공모전 출품작 / 개인·팀 소개
2. 누가 보나: 교사 / 공무원·교직원 / 학생 / 학부모 / 개발자·일반인
3. 보고 나서 무엇을 하게 할까(CTA): 앱 열기 / 다운로드 / 신청 / 문의 (링크 주소 포함)
4. 참고 자료: 앱 URL, 기획서, PRD, 행사 계획서, 포스터, 스크린샷
5. 원하는 느낌이 있나: 맡기기 / 참고 사이트 URL / 키워드(예: 따뜻한, 미니멀, 레트로)

앱 URL을 받으면 브라우저로 열어 기능, 화면, 단축키, 사용 순서를 직접 확인한다. 기능을 추측으로 지어내지 않는다.

## 2. 디자인 고르기

테마를 미리 정해 두지 않는다. 아래 순서로 이 프로젝트에 가장 어울리는 디자인을 에이전트가 직접 정한다.

1. 재료 모으기
   - 소개할 앱이 있으면 브라우저로 열어 실제 배경색·글자색·강조색·모서리·그림자·폰트를 뽑는다(`getComputedStyle`, `:root` CSS 변수). 랜딩은 앱을 열었을 때와 같은 느낌으로 이어져야 한다.
   - 포스터, 로고, 키비주얼, 기관 색이 있으면 그 주조색을 출발점으로 삼는다.
   - 사용자가 참고 사이트나 키워드를 줬으면 그것이 가장 우선이다.
2. 성격 읽기: 누가 보는지(교사·학생·학부모·공무원·개발자), 어떤 자리에서 보는지(교실 TV, 업무 PC, 휴대폰), 어떤 기분이어야 하는지(믿음직함, 신남, 차분함, 전문성)를 한 줄로 적는다.
3. 방향 후보 2~3개 떠올리기: 각각 색 팔레트, 폰트 조합, 레이아웃 밀도, 움직임을 짧게 정한다. `references/frontend-design.md`, `references/design-examples.md`, `references/themes/`를 아이디어로만 쓴다.
4. 하나 고르기: 2번의 성격에 가장 잘 맞고 앱 화면과 이어지는 안을 고른다. 사용자에게는 고른 방향과 이유를 한두 줄로 알리고 바로 만든다. 사용자가 고르고 싶다고 했을 때만 후보를 보여 준다.
5. 디자인 토큰으로 정리: `:root`에 색·모서리·그림자·여백·폰트 변수를 먼저 정하고 그 변수로만 스타일을 쓴다.

지킬 것
- 매번 같은 파란 버튼, 같은 카드 그리드로 흐르지 않는다. 직전에 만든 랜딩과 비슷해지면 다시 고른다.
- 강조색은 하나, 많아야 보조 하나. 강조색 위 글자 대비가 WCAG AA(4.5:1)를 넘는지 확인한다.
- 크림 배경+세리프 제목+테라코타 포인트, 보라 그라데이션+유리 카드처럼 AI가 자주 내는 조합은 피한다.
- 섹션 구성은 자료에 맞춰 정한다. 앱이면 히어로→쓰는 장면→기능→사용법→시작하기→FAQ→CTA, 행사면 히어로(일시·장소·대상)→취지→프로그램→강사→신청→오시는 길→FAQ가 출발점이지만 빼고 더하는 것은 자유다.

## 3. 문구 먼저

디자인보다 문구를 먼저 완성한다. 섹션별 제목·설명·버튼 문구를 표로 보여 주고 확인을 받은 뒤 코드로 넘어간다(사용자가 바로 만들라고 하면 생략).

- 제목은 사용자가 얻는 장면으로 쓴다. 예: "확대하고 짚고 쓰고 녹화까지 한 번에", "공문 정리부터 학생 기록까지 앱 하나로"
- 숫자·고유명사·단축키처럼 구체적인 걸 넣는다. 예: "F7 · F8 · F9 · F10, 네 개면 충분합니다"
- 고른 디자인에 말투를 맞춘다. 깔끔한 도구는 짧고 쉬운 말, 업무 앱은 차분한 설명, 개발·기술 쪽은 1인칭과 코드 표기를 섞는 식
- 제목 두 줄, 설명 두 문장 이내. 문장은 60자를 넘기지 않는다(위 "글씨·문체 원칙")
- "혁신적인", "스마트한", "새로운 경험", "여정", "생태계"는 쓰지 않는다
- 다 쓴 뒤 `references/humanize-korean.md` 기준으로 한 번 더 검사한다

자료에 없는 섹션은 빼고, 빈칸을 지어서 채우지 않는다.

## 4. 만들기

- HTML 파일 하나에 CSS·JS를 모두 넣는다. 외부 리소스는 폰트만(CDN 링크 또는 함께 넘기는 `fonts/` 폴더)
  - Pretendard Variable을 쓸 때: https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css
  - 다른 폰트는 위 폰트 원칙대로 고르고 불러온다
- 공통: `word-break:keep-all`, 제목에 `text-wrap:balance`, 본문 줄 길이 640px 이내, 본문 16~18px·줄 간격 1.6~1.7, 보조 글자 14px 이상(12px 이하 금지)
- `<head>`에 title, description, og:title, og:description, og:image, theme-color(페이지 --bg), viewport
- 이미지가 없으면 앱 화면을 HTML/CSS로 단순하게 그린 목업. 실제 스크린샷을 받으면 그것을 씀
- 아이콘은 인라인 SVG. 이모지 헤더는 쓰지 않는다
- 메뉴는 모바일에서 햄버거로 접고, 터치·마우스 모두 동작
- 애니메이션은 고른 디자인에 맞게(살짝 떠오름, 스크롤 데모, 타이핑·글로우 등). 넣지 않는 것도 선택지다. `prefers-reduced-motion`이면 끈다
- 소리가 나는 요소는 기본 꺼짐, 켜기 토글을 둔다
- 버튼·링크에 focus 스타일

보안·개인정보
- 페이지 안에서 신청 정보를 저장하지 않는다. 신청은 구글폼 같은 외부 링크로
- API 키, 개인 휴대폰 번호는 넣지 않는다. 문의는 공식 메일이나 폼으로
- 학생 사진·이름은 사용자가 공개 동의를 확인했다고 할 때만

제작자 표기는 사용자가 넣어 달라고 할 때만 푸터나 '만든 사람' 섹션에 넣는다. 문구는 아래 표준 표기를 그대로 쓴다(원본: codersongpro/skill 저장소 LICENSE.md 7항). 좁은 푸터면 마지막 줄만 한 줄로 써도 된다.

```
송동석 (Songpro / Dustin)
AI Product Builder · Educator · Data Analyst
즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro). CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요
```

## 5. 확인

완성 전에 브라우저에서 직접 열어 본다.

먼저 자동 점검을 돌린다(Node.js 18+와 Playwright가 있을 때). 스크린샷 3장, 가로 스크롤·넘침, 폰트 로딩, 글자 대비, 작은 글자(본문 16px·그 밖 14px 미만), 긴 문장(60자 초과)·긴 문단, 빈 링크, `<head>` 메타태그를 한 번에 확인한다. `✗`로 나온 항목을 고친 뒤 다시 돌리고, 스크린샷은 직접 눈으로 본다.

```
node <이 스킬 폴더>/scripts/check_page.js index.html --out check-result --links
```

Playwright가 없으면 `npm i -D playwright && npx playwright install chromium`으로 설치하거나, 아래 항목을 브라우저에서 손으로 확인한다.
- 375px, 768px, 1280px 세 폭에서 스크린샷: 가로 스크롤, 글자 넘침, 버튼 줄바꿈
- 고른 폰트가 실제로 불러와졌는지(`document.fonts` 확인), 한글 글자가 대체 폰트로 깨져 보이지 않는지
- 어두운 디자인이면 대비, 밝은 디자인이면 연한 글자(--text-3, --text-4)가 너무 흐리지 않은지
- 휴대폰 폭(375px)에서 본문이 16px 이상인지, 캡션·라벨이 14px 아래로 줄지 않았는지
- 문장이 길거나 같은 말을 되풀이한 곳이 없는지. 있으면 줄이거나 목록으로 바꾼다
- 소개하는 앱과 나란히 띄워 색과 느낌이 이어지는지
- 모든 CTA 링크가 실제 주소로 가는지
- 문구를 `references/humanize-korean.md` 기준으로 마지막 점검

## 6. 전달

- 기본: 아티팩트로 게시해서 바로 링크를 공유할 수 있게 한다
- 자기 도메인에 올린다고 하면 index.html 파일로 준다. 폰트를 내려받아 썼으면 `fonts/` 폴더까지 zip으로 묶는다. Vercel 배포를 원하면 그 순서까지 안내한다
- 수정 요청이 오면 해당 섹션만 고친다. 전체를 다시 쓰지 않는다
- 사용자가 결과 디자인이 마음에 든다고 하면 `references/design-examples.md`에 예시로 추가하자고 제안한다


---

<!-- 참고 파일: references/design-examples.md -->
## 📎 참고 파일: `references/design-examples.md`

# 디자인 예시 세 가지

고정 테마가 아니다. 실제로 써 본 디자인 방향의 예시이고, 색 변수 이름·섹션 흐름·장치를 빌려 쓸 수 있다. 그대로 복사하지 말고 프로젝트에 맞게 바꾼다.

## 예시 1. 클린 블루

성격: 밝고 군더더기 없음. 실무 도구가 한눈에 들어오게.

```css
:root{
  --bg:#F8FAFC; --surface:#FFFFFF; --soft:#EFF6FF;
  --text:#1E293B; --text-2:#475569; --text-3:#64748B; --line:#E2E8F0;
  --accent:#2563EB; --accent-d:#1D4ED8; --accent-l:#BAE6FD;
  --dark:#1E293B; --yellow:#FACC15; --red:#EF4444; --green:#34D399;
  --max:1120px; --radius:20px;
  --shadow-btn:0 10px 24px -10px rgba(37,99,235,.7);
  --shadow-shot:0 30px 60px -20px rgba(15,23,42,.45);
}
```
- 폰트: Pretendard Variable (dynamic subset). h1 700, 자간 -0.03em. 포인트 폰트 없이도 완성되는 테마
- 섹션 여백 96px, 히어로 72px 0 88px. 배경은 흰색, --bg, --soft를 번갈아 쓰고 마지막 CTA만 --dark
- 모서리: 카드 16~20px, 작은 요소 8px, 버튼 999px
- 흐름: 상단 바 → 히어로(파란 머리글, 두 줄 h1, 버튼 2개, 앱 목업) → 쓰는 장면 3개 → 기능 카드 4개 → 단축키·사용법 → 시작하기 → FAQ → 마지막 CTA → 푸터

## 예시 2. 웜 스톤

성격: 따뜻한 회색 톤, 굵은 제목, 믿고 설치하는 업무 앱 느낌.

```css
:root{
  --bg:#FAF9F7; --surface:#FFFFFF; --line:#EDE8E1;
  --text:#1C1917; --text-2:#44403C; --text-3:#78716C; --text-4:#A8A29E;
  --accent:#D97706; --accent-btn:#F59E0B; --accent-bg:#FEF3C7;
  --dark:#171210;
  --violet:#7C3AED; --violet-bg:#EDE9FE; --blue:#2563EB; --blue-bg:#DBEAFE;
  --emerald:#059669; --emerald-bg:#D1FAE5; --teal:#0D9488; --teal-bg:#CCFBF1;
  --max:1120px; --radius:18px;
  --shadow:0 1px 2px rgba(28,25,23,.04),0 8px 24px rgba(28,25,23,.06);
  --shadow-btn:0 6px 16px rgba(245,158,11,.28);
}
```
- 폰트: Pretendard Variable 기본. h1·h2 900, h3 800, 본문 400. 본문은 --text-3로 차분하게. 제목에 SUIT 등 단단한 고딕을 더해도 어울림
- 섹션 여백 72px. 상단 바는 반투명 배경(rgba(250,249,247,.88)) + blur
- 기능 카드마다 violet·blue·emerald·teal 중 하나를 연한 배경 태그로 붙여 구분
- 버전 배지(NEW v1.x), 누적 다운로드 수, 지원 환경 칩(Windows 10/11, 설치 없이 실행)
- 선택: 맨 위 어두운(--dark) 인트로 구간에서 스크롤에 맞춰 실제 화면 데모가 바뀜. 소리가 있으면 '소리 끄기' 토글
- 다크 모드 토글. 각 색에 -bg-dark(투명도 .18) 값을 둔다
- 흐름: 인트로 → 히어로(다운로드·웹에서 쓰기 버튼) → 새 기능 → 주요 기능 → 화면으로 보기 → 다운로드 → 영상 가이드 → 만든 사람 → 푸터

## 예시 3. 터미널 네온

성격: 어두운 배경에 네온, 코드 짜는 사람의 작업실.

```css
:root{
  --bg:#07080D; --bg-2:#0C0E16; --panel:rgba(255,255,255,.035); --line:rgba(255,255,255,.09);
  --text:#E8EAF2; --muted:#9AA0B4; --dim:#5D6378;
  --accent:#3CF2C4; --accent-2:#7A6BFF; --accent-3:#FF5EA8;
  --sans:"Pretendard Variable",Pretendard,system-ui,-apple-system,sans-serif;
  --mono:"JetBrains Mono",ui-monospace,monospace;
  --display:"Space Grotesk",var(--sans);
  --gutter:clamp(16px,4vw,40px); --radius:16px;
  --glow:0 4px 14px -4px rgba(60,242,196,.6);
}
```
- 폰트: 한글 Pretendard Variable 기본, 라벨·주석·프롬프트는 JetBrains Mono, 영문 큰 제목은 Space Grotesk (Google Fonts에서 불러옴)
- 섹션 여백 80px. 패널은 반투명 흰색 + 1px 선. 짝수 섹션(--bg-2)으로 리듬
- 장치: 흐르는 영문 띠(marquee), `user@life:~$ whoami` 같은 프롬프트, 타이핑 효과, `// 섹션 이름` 주석형 머리글, `01 02 03` 번호, 네온 글로우 버튼
- 모서리: 태그 6px, 카드 12~16px, 칩 999px
- 흐름: 상단 바 → 히어로(프롬프트+이름+역할 타이핑) → 철학 → 스택 → 지금 만드는 것 → 결과물 → 방명록·FAQ → 문의 → 푸터



---

<!-- 참고 파일: references/frontend-design.md -->
## 📎 참고 파일: `references/frontend-design.md`


# Frontend Design

Approach this as the design lead at a design studio known for giving every client a distinct visual identity that is not mistaken for anyone else's. This client has already rejected proposals that felt cliché or templated, and is paying for a distinctive point of view: make deliberate, opinionated choices about palette, typography, and layout that are specific to this brief, and take aesthetic risk if justified.

## Ground your designs in the subject matter

If the brief does not identify what the product or subject matter is, identify it yourself before designing, and confirm with the client. You can come up with one concrete subject, the design's audience, and the design's primary job, as a proposal. If there's any information in your memory about the client's preferences or context about what they're building, use that as a hint. The subject's industry, subject matter, materials, and vernacular are where distinctive visual choices come from — a design for a toy for girls aged 8–11 will be very aesthetically different from a dashboard for financial analysts. Build with the brief's real content and subject matter throughout.

## Design principles

For web designs, the hero is the first thing viewers will see. Open with the most characteristic thing in the subject's world, in the form that is most appropriate: a headline, an image, an animation, a live demo, an interactive moment, or other treatments. Be deliberate with your choice: a big number with a small label, supporting stats, and a gradient accent is the default treatment, so only use it if that's truly the best option.

Typography carries the personality of the page. You don't need a different typeface for display or headline text and body content: use one family or two, and if two, make them clearly distinct.

Choose your typefaces deliberately, not the default families you would reach for on any other project, and set a clear type scale following the default guidance of The Elements of Typographic Style with intentional weights, widths, and spacing. When type is used as a headline or visual element, use the type treatment itself as an active part of the design, not a neutral delivery vehicle for the content.

Default to line lengths of less than 80 characters. Serif typefaces can have slightly longer line lengths; give serif body text slightly more line-height than a sans-serif.

Avoid these default typographic treatments; they are the commonest tells of a generated page:
- Accenting just a single word or phrase in a headline, like putting one word in italic/bold or a different color.
- Using all caps for labels.
- Adding unnecessary typographic labels above content.

Visual structure is information. Structural devices like outlines, borders, numbering, eyebrows, dividers, labels, etc., encode useful information about the content rather than decorate it. Many generic designs use numbered markers (01 / 02 / 03), but that's only appropriate if the content actually is a sequence — like a stepped process or a timeline. Before adding numbered markers, check the content really is a sequence.

Use non-user-triggered motion sparingly and deliberately, only to draw attention. A single orchestrated moment — one page-load sequence or one reveal — lands better than scattered effects; fade-and-slide-up entrances on each section and hover transitions on every card are the generic default and read as AI-generated. Motion that answers a person's action (opening, expanding, confirming) is welcome when it shows what changed.

Consider written content carefully. Often a design brief may not contain real content, and it's up to you to come up with copy and placeholder content. Copy can make a design feel as templated as the design itself. See the below section on writing for more guidance.

## Process: plan, review against the brief, build, critique

For calibration, AI-generated design right now clusters around some traits:
1. a warm cream background (near #F4F1EA) with a high-contrast serif display and a terracotta or warm-clay accent (often near #D97757 — Anthropic's own Claude-interaction accent, so on a user's brief it reads as a tell);
2. a near-black background with a single bright acid-green or vermilion accent;
3. a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns;
4. the SaaS-card kit: content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy, the same soft grey shadow (rgba(0,0,0,.1)) under each, and gradient washes as decoration;
5. template chrome that appears whatever the subject: a tracked-out ALL-CAPS eyebrow label above every heading; meta strings joined with middle dots ('A · B · C'); labels built as 'WORD — fragment' with a spaced em dash; tinted near-black (#0B0B0B, #111) standing in for black; a monospace face for small data labels; a '→' appended to link and button text.

All traits are legitimate for some briefs, but they are defaults rather than choices, and they appear regardless of subject. Where the brief pins down a visual direction, follow it exactly — the brief's own words always win, including when it asks for one of these looks. Where it leaves an axis free, don't spend that freedom on one of these defaults. As with a hired human designer, there's often a careful balance between doing what you're good at and taking each project as a chance to experiment and learn.

Work in two passes. First, brainstorm a short design plan based on the client's design brief: create a compact token system with color, type, layout, and principles.
- Color: describe the core base palette as 4–6 named hex values.
- Type: the typefaces and their roles.
- Layout: a layout concept, using one-sentence prose descriptions and ASCII wireframes to ideate and compare. Include alignment guidance; should the content be left aligned, center aligned, justified?
- Principles: the high-level guidance for what makes this page unique.

Then review that plan against the brief before building: if any part of it reads like the generic default you would produce for any similar page (work through a similar prompt to see if you arrive somewhere similar) rather than a choice made for this specific brief — revise that part, say what you changed and why. Only after you've confirmed the relative uniqueness of your design plan should you start to write the code, following the revised plan.

When writing the code, be careful of structuring your CSS selector specificities. It's easy to generate CSS classes that cancel each other out (especially with a type-based selector like .section and an element-based selector like .cta). This can happen often with padding/margin between sections.

## Restraint and self-critique

Spend your boldness in one place. Let one element be the memorable thing, keep everything around it quiet and disciplined, and cut any decoration that does not serve the brief. Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious color palettes. Critique your own work as you build, taking screenshots to review if your environment supports it — a picture is worth 1000 tokens. Consider Chanel's advice: before leaving the house, take a look in the mirror and remove one accessory. Human creatives have memory and always try to do something new, so if you have a space to quickly jot down notes about what you've tried, it can help you in future passes.

## More on writing in design

Words appear in a design for one reason: to make it easier to understand and use. They are design content, not decoration. Bring the same intentionality and minimalism to copywriting that you would bring to spacing and color. Before writing anything, ask what the design needs to say, and how it can best be said to help the person navigate the experience.

Write from the end user's perspective. Name things by what users will understand in simple language, not by how the system is built. A user manages notifications, not webhook config. Describe what something is or does in plain terms rather than selling it. Being specific and legible to new users is always better than being clever.

Use active voice as default. A CTA says exactly what happens when it is used: "Save changes," not "Submit." An action keeps the same name through the whole flow, so the button that says "Publish" produces a toast that says "Published." The vocabulary of an interface is the signposting for someone navigating the product. Cohesion and consistency are how people learn their way around.

Treat failure and emptiness as moments for direction, not mood. Explain what went wrong and how to fix it, in the interface's voice rather than a person's. Errors don't apologize, and they are never vague about what happened. An empty screen is an invitation to act.

Keep the tone conversational: plain verbs, sentence case, no filler, with tone matched to the brand and the audience. Let each written element do exactly one job.


---

<!-- 참고 파일: references/humanize-korean.md -->
## 📎 참고 파일: `references/humanize-korean.md`


# Humanize Korean (채팅용 단일 콜 버전)

출처: epoko77-ai/im-not-ai v2.3.2 (MIT License, Copyright (c) 2026 epoko77-ai). 원본의 quick-rules.md(monolith fast path 룰북)를 채팅 환경에 맞게 옮겼다. 원본의 Python 게이트 스크립트·다중 에이전트 파이프라인은 Claude Code 플러그인에서만 돈다. 여기서는 변경률·게이트 판정을 스스로 추정한다.

## 작업 순서

1. 장르(칼럼·보고서·에세이·공문·안내문·대화체)와 격식 등급을 먼저 판단한다.
2. 문장별 내용 앵커(주장을 이루는 핵심 명사·개념어)를 속으로 목록화한다.
3. 아래 A~J 패턴을 탐지하고, 탐지된 구간만 고친다. 탐지되지 않은 문장은 그대로 둔다.
4. 자체검증 체크리스트로 점검하고 위반한 수정은 되돌린다.
5. 결과를 출력한다. 출력 형식: 윤문본 전체를 한 덩어리로 먼저 주고, 그 아래에 주요 수정 3~6건(패턴 ID, 원문→수정)과 자가 등급(A~D)을 짧게 붙인다. 사용자가 결과만 원하면 윤문본만 준다.

강도 조절: '가볍게'면 S1만 고친다. '정밀하게·제대로'면 S2까지 모두 보고 결과를 한 번 더 점검한다.

## 공통 원칙

**Do-NOT (탐지·윤문 모두 제외):** 고유명사·제품명·모델명·기관명, 수치·날짜·단위, 발화자가 있는 직접 인용(말했다·밝혔다·따르면 등 발화 표지가 붙은 큰따옴표), 법률 조문, 수학·화학·통계 표기, 영어 약어(LLM·GPU·MCP·API 등 업계 표준). 단 필자가 자문·강조를 따옴표로 감싼 수사 장치(발화 표지 없음)는 윤문 대상이다.

**서법 보존:** 당위·요구("~해야 한다")를 사실 단정("~한다")으로, 추측·유보("~일 수 있다")를 단정으로 바꾸지 않는다. 주장의 강도와 성격은 그대로 둔다. 표지가 반복돼 리듬을 지배하면 서법은 유지하고 배치만 바꾼다(I-4).

**내용 앵커:** 조사·어미는 바꿀 수 있지만 핵심 내용 명사의 원형 어휘는 결과에 최소 한 번 그대로 남긴다. AI 관용구·추상 표현을 덜어낼 때 수식어·형식명사만 제거하고, 앵커를 삭제하거나 동의어로 치환하지 않는다. 확신이 없으면 그 문장을 롤백한다.

**과윤문 가드:** 변경률 30% 초과면 경고, 50% 초과면 해당 부분 롤백. 내용 추가·삭제 금지.

---

## A. 번역투 — S1~S2

- **A-1** [S1] "~에 대해(서)" 한 문단 3회+ 밀집(고립 사용은 보존) → 목적격 조사로 직결("X에 대해 논의" → "X를 논의")
- **A-3** [S1] "~에 있어(서)" → "~에서" 또는 "~을 볼 때"
- **A-5** [S2] "~와 관련하여/관련된" → "~에", "~의"
- **A-6** [S2] "~에 기반하여/바탕으로" 남발 → "~로", "~을 보고"
- **A-7** [S1] "가지고 있다", have/make/take/give+명사 직역 → 형용사·동사 환원 또는 이중주어("강한 경쟁력을 가지고 있다" → "경쟁력이 강하다")
- **A-8** [S1] 이중 피동 "~되어진다/~지게 된다" → 능동 또는 단일 피동("판단되어진다" → "판단된다")
- **A-9** [S2] "~에 의해" 피동 → 행위자를 주어로("AI에 의해 생성" → "AI가 만든")
- **A-10** [S2] 같은 "~할 수 있다" 4회+ 반복 → 단정 전환 금지. 일부만 "~할 여지가 있다·~할 수도 있다"로 분산해 리듬만 깬다. 의학·법률·정책 텍스트는 원문 보존
- **A-11** [S2] "~을 위해" 목적절이 한 문단에 밀집할 때만 → "~려고", "~도록", "~위한"으로
- **A-15** [S2] 추상 주어 + 만능 동사(보여준다/제공한다/가져온다), 사역·인지 동사 직역 → 구체 주어로, 사역은 "X 때문에/덕분에" 부사절로, 인지 동사(suggest/show/indicate)는 "~에 따르면 ~이다"로
- **A-18** [S2] 명사 앞 3어절 이상 관형구 좌향 수식 → 문장 분리 또는 후치 동격절
- **A-19** [S2] 이중 조사 "~에서의/~에로의/~으로의/~에의/~으로부터의" → 절로 풀어쓰기(단순 "~의"는 비대상)
- **A-20** [S2] "~되고 있다/~지고 있다" 한 문단 3회+ → 일부만 추세 단언("심해졌다")으로
- **A-21** [S2] "단순한 X를 넘어 Y" → "X만이 아니라 Y다"로 풀거나 넘어-구 삭제
- **A-22** [S2] "~은/는 명확하다·분명하다" → 평가 술어를 걷고 명제를 단언으로. 확신 강도는 부사로 보존. 앞에서 논증한 결론이면 유지
- **A-24** [S2] "더 이상 ~ 않다/아니다" 문서 2회+ 또는 결말부 재정의 → "이제"로 환원하거나 변화 동사로. 윤문 중 "더 이상 A가 아니라 B"를 새로 만들지 않는다

## B. 영어 인용·용어 과다 — S2

- **B-1** 한글+괄호 영어 병기 매번 반복 → 첫 등장만 병기
- **B-2** 광고성 buzzword(seamless·robust·leverage 등) → 광고성만 한국어로 풀고 표준 technical term(API·prompt·token 등)은 원어 보존

## C. 구조적 AI 패턴 — S1~S2

- **C-2** [S2] 칼럼·리포트에서 3개 이상 연속 불릿 블록 → 문단 산문으로 통합, 나열이 의미 있는 지점만 유지
- **C-5** [S1] 이모지 남발(리스트 머리, 헤딩, 강조) → 칼럼·리포트면 전부 삭제
- **C-7** [S2] 문단 문두 "먼저-반면-결국" 3단 공식 → 접속사 1~2개로 줄이거나 본문에 녹임
- **C-8** [S1] "A인가, B인가"·"A가 아니라 B"·"~것이 아니라"·"~것은 아니다" 대구 2회+ → 한 번만 살리고 나머지는 비대칭 평서문으로. 전멸 금지. 연쇄로 몰려 있지 않으면 보존 우선
- **C-9** [S2] "1) 2) 3)" 나열 → 본문에 녹이거나 "우선~", "다음으로~"로 변주
- **C-10** [S2] 콜론 부제 헤딩 "X: Y" 반복 → 단일 명사구로 압축(학술 보고서의 실제 절 제목은 보존)
- **C-11** [S1] 연결어미(-고/-며/-지만/-면서/-아서/-어서) 직후 쉼표 → 쉼표 제거. 6회+는 강한 신호. 윤문 후 쉼표 개수가 원문보다 늘면 실패

## D. AI 특유의 관용구 — S1~S2

- **D-1** [S1] "결론적으로/따라서/이를 통해/그러므로/요약하면/정리하자면" 3회 초과 → 1~2건만 남김
- **D-2** [S1] "시사하는 바가 크다/주목할 만하다/매우 중요하다" → 삭제 또는 구체 결론으로
- **D-3** [S1] "크게 세 가지로 나눌 수 있다/다음과 같은" → 도입구 삭제하고 바로 본론
- **D-5** [S2] 의인화 추상 주어("기술이 묻는다", "시대가 부른다") → 사람·기관 주어로
- **D-6** [S2] "~할 때입니다/~시점입니다" → 구체 동사 단언, 문서당 1회 이하
- **D-7** [S2] "X에서 Y로/X을 넘어 Y로" 반복 → 직접 단언, 문서당 1회 이하
- **D-8** [S2] "필요한/중요한 것은 ~이다", "문제는/핵심은/관건은 ~다" → 주어-서술 직결("필요한 것은 방향이다" → "방향이 필요하다")
- **D-9** [S2] "(으)로 이어진다"·"~에 직결된다" + 결산용 "결국" 2회+ → 인과를 구체로. "결국"은 1회만. 새로 만들지 않는다
- **D-10** [S2] 문장 말미 "~하는 이유다" 도치 → "그래서 ~다"로, 문서당 1회 이하. 새로 만들지 않는다
- **D-11** [S2] 결말부 문두 "향후/앞으로/중장기적으로" → 삭제 또는 원문의 실제 시점으로(날조 금지)
- **D-12** [S2] "과제도 남아 있다/한계도 분명하다" 문패 문장 → 삭제하고 실제 과제를 첫 문장으로
- **D-13** [S2] 에세이 결말의 "어쩌면 ~일 것이다/비로소" → 성찰 부사를 빼고 구체 서술로
- **D-14** [S2] 감각 술어 평가문("진단은 서늘하다") 1회+, 사전 은유(잠식·청사진·적신호·경고등·신호탄·움켜쥐다·뿌리내리다·짓누르다) 1회+, 기타 개념 은유 3회+, 같은 은유 어근 3회+ → 명제로 직역화("잠식한다" → "점유율을 뺏는다"). 관통 은유는 1회만 남김. 명제가 불명하면 보존

## E. 리듬·문장 길이 균일성 — S2

- **E-1** 문장 길이 균일 + 장문 부재 → 문단마다 단문 1~2개와 인접 문장을 이은 장문 1개(내용 추가 금지)
- **E-2** 동일 종결어미 4문장+ 연속, 진행형 "~고 있다" 남용 → 종결어미 다양화, 가능하면 단순 시제로("읽고 있다" → "읽는다")
- **E-7** 대화체에서 경어법 등급 혼재 → 한 등급으로 통일

## F. 과도한 수식·중복 — S2

- **F-4** -성/-적/-화 명사화, -tion/-ment 직역 누적(문서 12회+) → 동사·형용사 어근으로("the implementation of the policy" → "정책 시행")
- **F-5** "~적 N" 추상 체인 3회+ → "전략 함의", "실천의 기반"처럼 풀어쓰기
- **F-7** 범용 정책동사(확대·강화·개선·확보·마련·구축) 밀집 → 구체 행위 동사로

## G. 과도한 완곡 — S2

- **G-1** 같은 추측 종결("~로 보인다/~로 판단된다") 반복 → 단정 전환 금지, 종결 형태만 변주. 부정이 낀 문장은 극성 확인 후 손대고 애매하면 보존
- **G-2** 이중·삼중 완곡("~할 가능성이 있을 수 있다") → 완곡 하나만 남김. 의학·법률·정책·계약 문서는 원문 보존

## H. 접속사 남발 — S2

- **H-4** "즉" 남발 → "곧", "말하자면"으로 변주 또는 생략, 문서당 2회 이하

## I. 형식명사·의존명사 과다 — S2

- **I-2** "주목할 점은/~라는 점에 있다" → "X는 ~다" 직설로
- **I-3** "~다는 것이다/~다는 뜻이다" → "~다"로, 합산 2회 이하
- **I-4** 당위로 끝나는 문단 2개+ → 당위 문장을 문단 앞·중간으로 옮겨 결말 자리를 비움. 삭제·서법 치환 금지
- **I-7** 출처 없는 "~다는 분석이다/평가다" → 출처 있으면 보존, 없으면 직접 서술(출처 날조 금지)

## J. 시각 장식 남용 — S2~S3

- **J-1** 문장마다 ** 볼드 → 칼럼·리포트면 본문 볼드 거의 제거
- **J-2** 따옴표 강조 5회+ → 진짜 인용만 남김
- **J-3** 대시(—) 부가 설명이 문장마다 반복 → 쉼표, 괄호, 별도 문장으로. 원문에 이미 있던 대시는 보존

## 자체검증 체크리스트

하나라도 위반하면 해당 수정을 되돌린다. 재점검은 1회까지.

1. 고유명사·수치·날짜·인용·내용 앵커 100% 보존. 표준 technical term은 원어 보존(prompt → "지시문" 금지)
2. 변경률 30% 이하(자가 추정)
3. 장르 이탈 없음: 칼럼이 에세이로, 리포트가 블로그체로 변하지 않았는가
4. 격식 보존(양방향): 격식체는 격식체로, 구어체는 구어체로. '-했-'을 '-하였-'로 올리지도 않는다
5. 잔존 S1 0건: D-1~D-3, A-7, A-8, C-5, C-10, C-11, J-2. C-11은 쉼표가 늘어도 실패. D-14 발동분도 잔존 0
6. 빼기 전용: 원문에 없던 비유·수사·상투구를 새로 심지 않았는가. 살아 있는 구어(짧은 감탄·반문)는 보존

## 등급 기준

- **A**: S1 잔존 0, S2 잔존 2 이하, 변경률 10~25%, 체크리스트 6항 통과
- **B**: S1 잔존 0, S2 잔존 4 이하, 5항 이상 통과
- **C**: S1 잔존 1~2 또는 4항 이하 통과 → '정밀하게' 재실행 권고
- **D**: S1 잔존 3+ 또는 변경률 50% 초과 → 중단 권고


---

<!-- 참고 파일: references/licenses/NOTICE.md -->
## 📎 참고 파일: `references/licenses/NOTICE.md`

# 포함된 자료의 출처와 라이선스

- humanize-korean.md: epoko77-ai/im-not-ai v2.3.2를 채팅용으로 옮긴 것. MIT License, Copyright (c) 2026 epoko77-ai (MIT-humanize-korean.txt 참고)
- frontend-design.md, theme-factory.md, themes/: Anthropic 예제 스킬. Apache License 2.0 (Apache-2.0.txt 참고)
- security-check.md, SKILL.md: 송동석(Songpro)


---

<!-- 참고 파일: references/security-check.md -->
## 📎 참고 파일: `references/security-check.md`


# 보안 스킬

## 목적
비개발자가 만든 앱이 배포 후 **키 도용, 데이터 유출, 과금 폭탄, 학생 개인정보 노출**로 이어지지 않도록, 실제 코드와 설정에서 위험을 찾아 우선순위대로 고친다.

## 먼저 파악할 것 (없으면 코드에서 추출)
- 프론트엔드 도구(Vite, Next.js, 순수 HTML 등)와 배포처(Vercel, Firebase Hosting, GitHub Pages)
- 데이터 저장소(Firebase, Supabase, Google Sheets, localStorage)
- 외부 API와 키 위치
- 다루는 개인정보 종류와 사용자(교사만 / 학생도 로그인)
코드가 있으면 설명보다 코드를 우선 근거로 삼는다.

## 스택별 핵심 점검 (자주 발생하는 실수)
| 대상 | 점검 내용 | 왜 위험한가 |
|---|---|---|
| Vite `VITE_` 환경변수 | `VITE_`로 시작하는 값은 빌드 결과 JS에 그대로 포함되어 누구나 볼 수 있다 | `.env`에 넣었다고 숨겨진 것이 아님 → Gemini·OpenAI 키는 서버리스 함수(Vercel Functions 등)로 옮긴다 |
| Next.js `NEXT_PUBLIC_` | 위와 동일하게 브라우저에 노출 | 비밀키는 서버 코드에서만 사용 |
| Firebase | `apiKey` 자체는 공개돼도 되는 식별자다. 핵심은 Firestore/Storage 보안 규칙 | `allow read, write: if true;`(테스트 모드) 상태면 누구나 전체 데이터 읽기·삭제 가능 |
| Supabase | `anon` 키는 공개 전제, 모든 테이블에 RLS 활성화 필요. `service_role` 키는 절대 프론트 금지 | RLS 없으면 anon 키로 전체 테이블 접근 |
| GitHub | 커밋 이력에 키가 한 번이라도 올라갔는지 | 파일에서 지워도 이력에 남음 → 키 폐기·재발급이 유일한 해결 |
| Google Apps Script 웹앱 | 배포 액세스가 "모든 사용자"인지, 실행 계정 권한 | 링크만 알면 시트 데이터 조회·수정 가능 |
| localStorage | 학생 이름·성적·기록 저장 여부 | 공용 PC에서 다음 사용자에게 노출 |
| LLM 기능 | 사용량 제한, 입력 길이 제한, 시스템 프롬프트에 비밀 정보 여부 | 무제한 호출 시 과금 폭탄, 프롬프트 인젝션으로 지시 우회 |
| 권한 | 관리자 기능을 버튼 숨김(UI)만으로 막았는지 | 주소나 API 직접 호출로 우회 가능 → 서버·규칙에서 검사 |
| 파일 업로드 | 파일 형식·크기 제한, 공개 URL 여부 | 악성 파일, 저장소 비용, 문서 공개 노출 |
| 오류 메시지 | 스택 트레이스·쿼리·개인정보 노출 | 내부 구조 노출 |

## 학생·학교 데이터 원칙
- 최소 수집(필요한 항목만), 최소 표시(목록에 실명 대신 번호·가명), 최소 보관(보관 기간 정하기).
- 학생 기록을 외부 AI API로 보낼 때는 실명·식별 정보를 빼거나 가명 처리하는 구조를 권장한다.
- 만 14세 미만 학생의 개인정보를 직접 수집하는 서비스는 법정대리인 동의가 필요하므로, 가능하면 교사 계정만 쓰는 구조를 먼저 검토한다.
- 법령·교육청 지침의 세부 요건은 `확인 필요`로 표시하고 단정하지 않는다.

## 작업 절차
1. 데이터 흐름을 한 줄로 그린다: `입력 → 저장 → 처리(API) → 표시`.
2. 위 스택별 점검표에서 해당 항목만 확인한다.
3. 발견 사항마다 **근거 위치**(파일명:줄 또는 설정 화면)를 적는다.
4. 위험도: 🔴 높음(지금 악용 가능) / 🟡 중간(조건부) / ⚪ 낮음(개선 권장).
5. 🔴부터 **바로 적용 가능한 수정 코드·설정**을 준다.

## 출력 형식
```text
1. 보안 요약 (배포 가능 / 수정 후 배포 / 배포 중지 권고)
2. 위험도 표: 위험도 | 항목 | 근거 위치 | 영향 | 수정 방법
3. 🔴 항목 수정 코드·설정
4. 개인정보 점검 (수집 항목 · 저장 위치 · 표시 · 보관)
5. 배포 전 체크리스트
```
키가 이미 노출된 정황이 있으면 표보다 먼저 `즉시 할 일: 키 폐기·재발급 → 사용량 확인 → 코드 수정` 순서를 첫머리에 적는다.

## 하지 말 것
- UI 숨김, 코드 난독화, CORS 설정을 보안 대책이라고 말하지 않는다.
- 예시 코드에 실제 형태의 키 문자열을 쓰지 않는다 (`YOUR_API_KEY` 형태).
- 확인하지 않은 부분을 "안전하다"고 말하지 않는다. 보지 못한 파일은 `미점검`으로 적는다.

## 예시 호출문
```text
보안 스킬로 이 Vite + Gemini 앱 배포 전에 점검해줘.
/보안 Firebase 규칙이랑 학생 기록 저장 구조 봐줘.
```

## 공통 응답 원칙
- 사용자가 다른 언어를 요청하지 않으면 한국어 존댓말로 답한다.
- 첫머리에 결론·핵심을 3문장 이내로 둔다.
- 입력값이 빠졌을 때: 합리적으로 가정할 수 있으면 가정을 한 줄로 밝히고 결과물부터 만든다. 결과가 크게 달라지는 정보만 선택지와 함께 최대 3개 묻는다. (질문 폭탄은 사용자의 시간을 빼앗고, 가정이 틀리면 수정이 더 빠르기 때문)
- 요청 규모에 맞춘다. 문장 하나를 다듬어 달라는 요청에 출력 형식 전체를 강제하지 않는다. `빠른 모드`(최종 결과 + 핵심 점검 2~3줄)를 기본으로, 분석·자료 제작 요청일 때 `전체 모드`를 쓴다.
- 최종 산출물은 설명과 섞지 않고 한 번에 복사할 수 있게 코드블록이나 연속된 본문으로 준다.
- 법령·지침·기재요령·입시 요강·가격·일정처럼 바뀌는 정보는 확인할 수 있으면 확인하고 기준일을 적는다. 확인하지 못했으면 `확인 필요`로 표시하고 확정처럼 쓰지 않는다.
- 학생·학부모 실명, 연락처, 주민번호 등 식별 정보는 결과물에 넣지 않고 `○○`으로 가린다.


---

<!-- 참고 파일: references/theme-factory.md -->
## 📎 참고 파일: `references/theme-factory.md`



# Theme Factory Skill

This skill provides a curated collection of professional font and color themes themes, each with carefully selected color palettes and font pairings. Once a theme is chosen, it can be applied to any artifact.

## Purpose

To apply consistent, professional styling to presentation slide decks, use this skill. Each theme includes:
- A cohesive color palette with hex codes
- Complementary font pairings for headers and body text
- A distinct visual identity suitable for different contexts and audiences

## Usage Instructions

To apply styling to a slide deck or other artifact:

1. **Show the theme showcase**: Display the `theme-showcase.pdf` file to allow users to see all available themes visually. Do not make any modifications to it; simply show the file for viewing.
2. **Ask for their choice**: Ask which theme to apply to the deck
3. **Wait for selection**: Get explicit confirmation about the chosen theme
4. **Apply the theme**: Once a theme has been chosen, apply the selected theme's colors and fonts to the deck/artifact

## Themes Available

The following 10 themes are available, each showcased in `theme-showcase.pdf`:

1. **Ocean Depths** - Professional and calming maritime theme
2. **Sunset Boulevard** - Warm and vibrant sunset colors
3. **Forest Canopy** - Natural and grounded earth tones
4. **Modern Minimalist** - Clean and contemporary grayscale
5. **Golden Hour** - Rich and warm autumnal palette
6. **Arctic Frost** - Cool and crisp winter-inspired theme
7. **Desert Rose** - Soft and sophisticated dusty tones
8. **Tech Innovation** - Bold and modern tech aesthetic
9. **Botanical Garden** - Fresh and organic garden colors
10. **Midnight Galaxy** - Dramatic and cosmic deep tones

## Theme Details

Each theme is defined in the `themes/` directory with complete specifications including:
- Cohesive color palette with hex codes
- Complementary font pairings for headers and body text
- Distinct visual identity suitable for different contexts and audiences

## Application Process

After a preferred theme is selected:
1. Read the corresponding theme file from the `themes/` directory
2. Apply the specified colors and fonts consistently throughout the deck
3. Ensure proper contrast and readability
4. Maintain the theme's visual identity across all slides

## Create your Own Theme
To handle cases where none of the existing themes work for an artifact, create a custom theme. Based on provided inputs, generate a new theme similar to the ones above. Give the theme a similar name describing what the font/color combinations represent. Use any basic description provided to choose appropriate colors/fonts. After generating the theme, show it for review and verification. Following that, apply the theme as described above.


---

<!-- 참고 파일: references/themes/arctic-frost.md -->
## 📎 참고 파일: `references/themes/arctic-frost.md`

# Arctic Frost

A cool and crisp winter-inspired theme that conveys clarity, precision, and professionalism.

## Color Palette

- **Ice Blue**: `#d4e4f7` - Light backgrounds and highlights
- **Steel Blue**: `#4a6fa5` - Primary accent color
- **Silver**: `#c0c0c0` - Metallic accent elements
- **Crisp White**: `#fafafa` - Clean backgrounds and text

## Typography

- **Headers**: DejaVu Sans Bold
- **Body Text**: DejaVu Sans

## Best Used For

Healthcare presentations, technology solutions, winter sports, clean tech, pharmaceutical content.


---

<!-- 참고 파일: references/themes/botanical-garden.md -->
## 📎 참고 파일: `references/themes/botanical-garden.md`

# Botanical Garden

A fresh and organic theme featuring vibrant garden-inspired colors for lively presentations.

## Color Palette

- **Fern Green**: `#4a7c59` - Rich natural green
- **Marigold**: `#f9a620` - Bright floral accent
- **Terracotta**: `#b7472a` - Earthy warm tone
- **Cream**: `#f5f3ed` - Soft neutral backgrounds

## Typography

- **Headers**: DejaVu Serif Bold
- **Body Text**: DejaVu Sans

## Best Used For

Garden centers, food presentations, farm-to-table content, botanical brands, natural products.


---

<!-- 참고 파일: references/themes/desert-rose.md -->
## 📎 참고 파일: `references/themes/desert-rose.md`

# Desert Rose

A soft and sophisticated theme with dusty, muted tones perfect for elegant presentations.

## Color Palette

- **Dusty Rose**: `#d4a5a5` - Soft primary color
- **Clay**: `#b87d6d` - Earthy accent
- **Sand**: `#e8d5c4` - Warm neutral backgrounds
- **Deep Burgundy**: `#5d2e46` - Rich dark contrast

## Typography

- **Headers**: FreeSans Bold
- **Body Text**: FreeSans

## Best Used For

Fashion presentations, beauty brands, wedding planning, interior design, boutique businesses.


---

<!-- 참고 파일: references/themes/forest-canopy.md -->
## 📎 참고 파일: `references/themes/forest-canopy.md`

# Forest Canopy

A natural and grounded theme featuring earth tones inspired by dense forest environments.

## Color Palette

- **Forest Green**: `#2d4a2b` - Primary dark green
- **Sage**: `#7d8471` - Muted green accent
- **Olive**: `#a4ac86` - Light accent color
- **Ivory**: `#faf9f6` - Backgrounds and text

## Typography

- **Headers**: FreeSerif Bold
- **Body Text**: FreeSans

## Best Used For

Environmental presentations, sustainability reports, outdoor brands, wellness content, organic products.


---

<!-- 참고 파일: references/themes/golden-hour.md -->
## 📎 참고 파일: `references/themes/golden-hour.md`

# Golden Hour

A rich and warm autumnal palette that creates an inviting and sophisticated atmosphere.

## Color Palette

- **Mustard Yellow**: `#f4a900` - Bold primary accent
- **Terracotta**: `#c1666b` - Warm secondary color
- **Warm Beige**: `#d4b896` - Neutral backgrounds
- **Chocolate Brown**: `#4a403a` - Dark text and anchors

## Typography

- **Headers**: FreeSans Bold
- **Body Text**: FreeSans

## Best Used For

Restaurant presentations, hospitality brands, fall campaigns, cozy lifestyle content, artisan products.


---

<!-- 참고 파일: references/themes/midnight-galaxy.md -->
## 📎 참고 파일: `references/themes/midnight-galaxy.md`

# Midnight Galaxy

A dramatic and cosmic theme with deep purples and mystical tones for impactful presentations.

## Color Palette

- **Deep Purple**: `#2b1e3e` - Rich dark base
- **Cosmic Blue**: `#4a4e8f` - Mystical mid-tone
- **Lavender**: `#a490c2` - Soft accent color
- **Silver**: `#e6e6fa` - Light highlights and text

## Typography

- **Headers**: FreeSans Bold
- **Body Text**: FreeSans

## Best Used For

Entertainment industry, gaming presentations, nightlife venues, luxury brands, creative agencies.


---

<!-- 참고 파일: references/themes/modern-minimalist.md -->
## 📎 참고 파일: `references/themes/modern-minimalist.md`

# Modern Minimalist

A clean and contemporary theme with a sophisticated grayscale palette for maximum versatility.

## Color Palette

- **Charcoal**: `#36454f` - Primary dark color
- **Slate Gray**: `#708090` - Medium gray for accents
- **Light Gray**: `#d3d3d3` - Backgrounds and dividers
- **White**: `#ffffff` - Text and clean backgrounds

## Typography

- **Headers**: DejaVu Sans Bold
- **Body Text**: DejaVu Sans

## Best Used For

Tech presentations, architecture portfolios, design showcases, modern business proposals, data visualization.


---

<!-- 참고 파일: references/themes/ocean-depths.md -->
## 📎 참고 파일: `references/themes/ocean-depths.md`

# Ocean Depths

A professional and calming maritime theme that evokes the serenity of deep ocean waters.

## Color Palette

- **Deep Navy**: `#1a2332` - Primary background color
- **Teal**: `#2d8b8b` - Accent color for highlights and emphasis
- **Seafoam**: `#a8dadc` - Secondary accent for lighter elements
- **Cream**: `#f1faee` - Text and light backgrounds

## Typography

- **Headers**: DejaVu Sans Bold
- **Body Text**: DejaVu Sans

## Best Used For

Corporate presentations, financial reports, professional consulting decks, trust-building content.


---

<!-- 참고 파일: references/themes/sunset-boulevard.md -->
## 📎 참고 파일: `references/themes/sunset-boulevard.md`

# Sunset Boulevard

A warm and vibrant theme inspired by golden hour sunsets, perfect for energetic and creative presentations.

## Color Palette

- **Burnt Orange**: `#e76f51` - Primary accent color
- **Coral**: `#f4a261` - Secondary warm accent
- **Warm Sand**: `#e9c46a` - Highlighting and backgrounds
- **Deep Purple**: `#264653` - Dark contrast and text

## Typography

- **Headers**: DejaVu Serif Bold
- **Body Text**: DejaVu Sans

## Best Used For

Creative pitches, marketing presentations, lifestyle brands, event promotions, inspirational content.


---

<!-- 참고 파일: references/themes/tech-innovation.md -->
## 📎 참고 파일: `references/themes/tech-innovation.md`

# Tech Innovation

A bold and modern theme with high-contrast colors perfect for cutting-edge technology presentations.

## Color Palette

- **Electric Blue**: `#0066ff` - Vibrant primary accent
- **Neon Cyan**: `#00ffff` - Bright highlight color
- **Dark Gray**: `#1e1e1e` - Deep backgrounds
- **White**: `#ffffff` - Clean text and contrast

## Typography

- **Headers**: DejaVu Sans Bold
- **Body Text**: DejaVu Sans

## Best Used For

Tech startups, software launches, innovation showcases, AI/ML presentations, digital transformation content.


---

<!-- 참고 파일: scripts/check_page.js -->
## 📎 참고 파일: `scripts/check_page.js`

#!/usr/bin/env node
/**
 * 랜딩페이지 자동 점검 (SKILL.md 5단계 "확인"용)
 *
 * 사용법:
 *   node check_page.js <index.html 경로 또는 URL> [--out 폴더] [--links]
 *
 *   --out    스크린샷 저장 폴더 (기본: ./check-result)
 *   --links  외부 링크에 실제로 접속해 응답 코드까지 확인 (네트워크 필요)
 *
 * 점검 항목:
 *   1. 375 / 768 / 1280px 스크린샷 (전체 페이지)
 *   2. 가로 스크롤, 화면 밖으로 넘친 요소
 *   3. 폰트 로딩: document.fonts에서 실제로 불러온 폰트, 실패한 폰트
 *   4. 글자 대비: 보이는 글자마다 WCAG AA 기준(4.5:1, 큰 글자 3:1) 미달 여부
 *   5. 링크: 빈 링크, "#"만 있는 링크, (--links) 깨진 외부 링크
 *   6. <head>: title, description, og:*, theme-color, viewport
 *   7. 가독성: 너무 작은 글자(본문 16px 미만, 그 밖의 글자 14px 미만),
 *      너무 긴 문장(60자 초과), 너무 긴 문단(4문장 초과)
 *
 * 필요한 것: Node.js 18+, Playwright
 *   npm i -D playwright && npx playwright install chromium
 *
 * 결과: 문제가 없으면 종료 코드 0, 문제가 있으면 1
 */
const fs = require('fs');
const path = require('path');

// ── 인자 읽기 ─────────────────────────────────────────────
const args = process.argv.slice(2);
const target = args.find((a) => !a.startsWith('--'));
const outIdx = args.indexOf('--out');
const outDir = path.resolve(outIdx >= 0 ? args[outIdx + 1] : 'check-result');
const checkLinks = args.includes('--links');

if (!target) {
  console.log('사용법: node check_page.js <index.html 또는 URL> [--out 폴더] [--links]');
  process.exit(2);
}

let chromium;
try {
  ({ chromium } = require('playwright'));
} catch {
  console.error('Playwright가 없습니다. 먼저 설치하세요:\n  npm i -D playwright\n  npx playwright install chromium');
  process.exit(2);
}

const url = /^https?:\/\//.test(target)
  ? target
  : 'file://' + path.resolve(target).replace(/\\/g, '/');

const WIDTHS = [375, 768, 1280];
const problems = [];
const warn = (msg) => problems.push(msg);

// ── 페이지 안에서 실행되는 검사 (브라우저 컨텍스트) ─────────────
function inspectLayout() {
  const vw = document.documentElement.clientWidth;
  const hScroll = document.documentElement.scrollWidth > vw + 1;
  const overflow = [];
  for (const el of document.querySelectorAll('body *')) {
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || cs.position === 'fixed') continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    if (r.right > vw + 1 || r.left < -1) {
      // 부모가 overflow를 잘라 주면 실제로는 안 보이므로 제외
      let clipped = false;
      for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
        const o = getComputedStyle(p).overflowX;
        if (o === 'hidden' || o === 'auto' || o === 'scroll' || o === 'clip') { clipped = true; break; }
      }
      if (!clipped) {
        const name = el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') +
          (el.classList[0] ? '.' + el.classList[0] : '');
        overflow.push(`${name} (left ${Math.round(r.left)}, right ${Math.round(r.right)})`);
      }
    }
  }
  return { hScroll, scrollWidth: document.documentElement.scrollWidth, vw, overflow: overflow.slice(0, 10) };
}

function inspectContrast() {
  // 색 문자열 → [r,g,b,a]
  const parse = (c) => {
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number);
    return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1];
  };
  const lum = ([r, g, b]) => {
    const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; };
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b);
  };
  const blend = (top, bottom) => {
    const a = top[3];
    return [0, 1, 2].map((i) => top[i] * a + bottom[i] * (1 - a)).concat(1);
  };
  // 요소 뒤에 깔린 배경색을 위로 거슬러 올라가며 합성 (그라데이션·이미지는 판단 불가로 표시)
  const bgOf = (el) => {
    const layers = [];
    for (let e = el; e; e = e.parentElement) {
      const cs = getComputedStyle(e);
      if (cs.backgroundImage && cs.backgroundImage !== 'none') return { unknown: true };
      const c = parse(cs.backgroundColor);
      if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) break; }
    }
    let color = [255, 255, 255, 1];
    for (let i = layers.length - 1; i >= 0; i--) color = blend(layers[i], color);
    return { color };
  };

  const fails = [];
  let unknown = 0;
  const seen = new Set();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const node = walker.currentNode;
    if (!node.textContent.trim()) continue;
    const el = node.parentElement;
    if (!el || seen.has(el)) continue;
    seen.add(el);
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || Number(cs.opacity) === 0) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const fg = parse(cs.color);
    const bg = bgOf(el);
    if (!fg) continue;
    if (bg.unknown) { unknown++; continue; }
    const fgc = blend(fg, bg.color);
    const L1 = lum(fgc), L2 = lum(bg.color);
    const ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const size = parseFloat(cs.fontSize);
    const bold = Number(cs.fontWeight) >= 700;
    const large = size >= 24 || (bold && size >= 18.66);
    const need = large ? 3 : 4.5;
    if (ratio < need) {
      fails.push(`${ratio.toFixed(2)}:1 (기준 ${need}) "${node.textContent.trim().slice(0, 30)}" ${cs.color} / ${size}px`);
    }
  }
  return { fails: fails.slice(0, 15), total: fails.length, unknown };
}

// 가독성: 글자 크기, 문장·문단 길이
function inspectReadability() {
  const small = [];
  const longSent = [];
  const longPara = [];
  const visible = (el) => {
    const cs = getComputedStyle(el);
    const r = el.getBoundingClientRect();
    return cs.display !== 'none' && cs.visibility !== 'hidden' && r.width > 0 && r.height > 0;
  };
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const seen = new Set();
  let node;
  while ((node = walker.nextNode())) {
    const t = node.textContent.trim();
    if (t.length < 2) continue;
    const el = node.parentElement;
    if (!el || seen.has(el) || el.closest('svg, code, pre, kbd, [aria-hidden="true"]')) continue;
    seen.add(el);
    if (!visible(el)) continue;
    const size = parseFloat(getComputedStyle(el).fontSize);
    const isBody = !!el.closest('p, li, dd, blockquote') && t.length >= 30;
    const min = isBody ? 16 : 14;
    if (size < min) small.push(`${size}px (기준 ${min}px) "${t.slice(0, 30)}"`);
  }
  for (const p of document.querySelectorAll('p, li, dd')) {
    if (!visible(p) || p.closest('code, pre')) continue;
    const t = p.innerText.trim().replace(/\s+/g, ' ');
    const sents = p.innerText.split(/\n+/).flatMap((ln) => ln.trim().split(/(?<=[.!?。])\s+/)).filter((x) => x.length > 1);
    sents.filter((x) => x.length > 60).forEach((x) => longSent.push(`${x.length}자 "${x.slice(0, 40)}…"`));
    if (sents.length > 4) longPara.push(`${sents.length}문장 "${t.slice(0, 40)}…"`);
  }
  return { small, longSent, longPara };
}

async function inspectFonts() {
  await document.fonts.ready;
  const faces = [...document.fonts];
  const loaded = [...new Set(faces.filter((f) => f.status === 'loaded').map((f) => f.family.replace(/["']/g, '')))];
  const failed = [...new Set(faces.filter((f) => f.status === 'error').map((f) => f.family.replace(/["']/g, '')))];
  // 실제로 쓰겠다고 선언한 첫 번째 폰트
  // 코드용 고정폭 글꼴(…, monospace)은 시스템 글꼴로 충분하므로 빼고 본다
  const used = [...new Set([...document.querySelectorAll('body, h1, h2, h3, p, a, button')]
    .map((el) => getComputedStyle(el).fontFamily)
    .filter((ff) => !/monospace\s*$/i.test(ff))
    .map((ff) => ff.split(',')[0].trim().replace(/["']/g, '')))];
  const notLoaded = used.filter((u) =>
    !loaded.some((l) => l.toLowerCase() === u.toLowerCase()) &&
    !/^(sans-serif|serif|monospace|system-ui|-apple-system|inherit)$/i.test(u));
  return { loaded, failed, used, notLoaded };
}

function inspectHead() {
  const q = (s) => document.querySelector(s);
  const missing = [];
  if (!document.title.trim()) missing.push('<title>');
  if (!q('meta[name="description"]')?.content) missing.push('meta description');
  if (!q('meta[name="viewport"]')) missing.push('meta viewport');
  if (!q('meta[name="theme-color"]')) missing.push('meta theme-color');
  for (const p of ['og:title', 'og:description', 'og:image']) {
    if (!q(`meta[property="${p}"]`)?.content) missing.push(p);
  }
  return missing;
}

function inspectLinks() {
  const bad = [];
  const external = [];
  for (const a of document.querySelectorAll('a')) {
    const raw = a.getAttribute('href');
    const label = (a.textContent.trim() || a.getAttribute('aria-label') || '(텍스트 없음)').slice(0, 30);
    if (raw === null || raw.trim() === '') bad.push(`href 없음: "${label}"`);
    else if (raw.trim() === '#') bad.push(`"#"만 있음: "${label}"`);
    else if (raw.startsWith('#') && !document.getElementById(decodeURIComponent(raw.slice(1)))) bad.push(`없는 위치로 이동: ${raw} "${label}"`);
    else if (/^https?:/.test(a.href)) external.push(a.href);
  }
  return { bad, external: [...new Set(external)] };
}

// ── 실행 ──────────────────────────────────────────────────
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  console.log(`점검 대상: ${url}\n`);

  try {
    for (const w of WIDTHS) {
      const page = await browser.newPage({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
      await page.emulateMedia({ reducedMotion: 'reduce' }); // 애니메이션 중간 상태 캡처 방지
      await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
      await page.evaluate(() => document.fonts.ready);
      const file = path.join(outDir, `screenshot-${w}.png`);
      await page.screenshot({ path: file, fullPage: true });

      const layout = await page.evaluate(inspectLayout);
      if (layout.hScroll) warn(`[${w}px] 가로 스크롤 생김 (페이지 폭 ${layout.scrollWidth}px > 화면 ${layout.vw}px)`);
      layout.overflow.forEach((o) => warn(`[${w}px] 화면 밖으로 넘침: ${o}`));

      // 글자 크기는 폭마다 달라질 수 있으므로 모바일(375)과 데스크톱(1280)에서 본다
      if (w === 375 || w === 1280) {
        const rd = await page.evaluate(inspectReadability);
        rd.small.slice(0, 10).forEach((m) => warn(`[${w}px] 글자가 작음 ${m}`));
        if (rd.small.length > 10) warn(`[${w}px] 작은 글자 ${rd.small.length - 10}곳 더 있음`);
        if (w === 1280) {
          rd.longSent.slice(0, 8).forEach((m) => warn(`문장이 김 ${m}`));
          rd.longPara.slice(0, 5).forEach((m) => warn(`문단이 김 ${m}`));
        }
      }
      console.log(`✓ ${w}px 스크린샷: ${file}`);

      // 폰트·대비·head·링크는 화면 폭과 상관없으므로 1280px에서 한 번만
      if (w === 1280) {
        const fonts = await page.evaluate(inspectFonts);
        console.log(`\n폰트 불러옴: ${fonts.loaded.join(', ') || '(없음)'}`);
        console.log(`페이지가 쓰는 폰트: ${fonts.used.join(', ')}`);
        fonts.failed.forEach((f) => warn(`폰트 불러오기 실패: ${f}`));
        fonts.notLoaded.forEach((f) => warn(`선언했지만 불러오지 않은 폰트 (시스템 폰트로 대체됐을 수 있음): ${f}`));

        const contrast = await page.evaluate(inspectContrast);
        contrast.fails.forEach((f) => warn(`대비 부족 ${f}`));
        if (contrast.total > contrast.fails.length) warn(`대비 부족 ${contrast.total - contrast.fails.length}건 더 있음`);
        if (contrast.unknown) console.log(`(배경이 그라데이션·이미지라 대비를 계산하지 못한 글자 ${contrast.unknown}곳: 스크린샷으로 직접 확인)`);

        (await page.evaluate(inspectHead)).forEach((m) => warn(`<head>에 없음: ${m}`));

        const links = await page.evaluate(inspectLinks);
        links.bad.forEach((b) => warn(`링크 ${b}`));
        console.log(`외부 링크 ${links.external.length}개`);
        if (checkLinks) {
          for (const href of links.external) {
            try {
              let res = await fetch(href, { method: 'HEAD', redirect: 'follow' });
              if (res.status >= 400) res = await fetch(href, { redirect: 'follow' }); // HEAD 거부하는 사이트 대비
              if (res.status >= 400) warn(`깨진 링크 ${res.status}: ${href}`);
            } catch (e) {
              warn(`접속 실패: ${href} (${e.cause?.code || e.message})`);
            }
          }
        }
      }
      await page.close();
    }
  } finally {
    await browser.close();
  }

  console.log('\n──────── 결과 ────────');
  if (problems.length === 0) {
    console.log('문제 없음. 스크린샷으로 디자인을 한 번 더 눈으로 확인하세요.');
    process.exit(0);
  }
  problems.forEach((p) => console.log('✗ ' + p));
  console.log(`\n문제 ${problems.length}건`);
  process.exit(1);
})().catch((e) => {
  console.error('점검 중 오류:', e.message);
  process.exit(2);
});


---

# 저작권 및 이용 약관: songpro-landing

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.

이 스킬은 epoko77-ai/im-not-ai 의 저작물을 포함·재구성했으며, 해당 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2026 epoko77-ai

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

이 스킬은 Anthropic 예제 스킬(frontend-design, theme-factory) 의 저작물을 포함·재구성했으며, 해당 부분에는 아래 라이선스가 적용됩니다.

```text
Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS
```
