# UI/UX 디자인 테마 모음

테마는 사용자의 과업을 돕는 범위에서 고른다. 레이아웃, 표면, 서체, 색, 움직임의 역할을 먼저 나누면 단독 테마와 조합을 같은 기준으로 비교할 수 있다.
링크 확인일은 2026-12-08이다. 공식 지침·소장품, 제품 화면, 구현 데모는 각각 해당 자료가 보여 주는 요소를 참고한다. 사례 화면의 인기도나 접근성 통과 여부는 이 표에서 판단하지 않는다.

웹의 실제 대비와 움직임은 [WCAG 2.2](https://www.w3.org/TR/WCAG22/)의 관련 기준으로 점검한다.


## 1. 모던과 입체감

| 테마 | 특징 | 쓰기 좋은 곳과 점검 항목 | 출처와 참고할 부분 |
|---|---|---|---|
| 글래스모피즘 (Glassmorphism) | 반투명 표면, 배경 블러, 얇고 밝은 테두리, 층의 깊이 | 랜딩 상단 오버레이나 앱 도구막대. 배경 이미지가 바뀌어도 글자 대비를 유지하고 블러 미지원 시 불투명 표면을 쓴다. | [Apple HIG Materials](https://developer.apple.com/design/human-interface-guidelines/materials)에서 재질의 계층을, [MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/backdrop-filter)에서 블러 구현을 참고한다. |
| 리퀴드 글래스 (Liquid Glass) | 굴절, 부드러운 광택, 유기적으로 변하는 반투명 표면 | 제한된 내비게이션·미디어 조작부. 상태에 따라 경계가 사라지는지 확인하고 정적인 대체 화면을 둔다. | [Apple 공개 발표](https://www.apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/)의 내비게이션·조작부 시연. Apple 플랫폼 재질의 원자료다. |
| 클레이모피즘 (Claymorphism) | 점토처럼 둥근 3D 형태, 안팎 그림자, 파스텔 | 교육 앱 온보딩, 친근한 랜딩의 삽화. 반복 조작부는 눌림과 선택 상태를 명료하게 표현한다. | [로그인 폼 CSS 데모](https://github.com/F3lip32010/CSS-Claymorphism-Login-Form-Design-using-Html-CSS)의 둥근 모서리와 안팎 그림자. 접근성 기준은 아래 WCAG로 따로 검사한다. |
| 뉴모피즘 (Neumorphism) | 배경과 비슷한 색의 양각·음각, 부드러운 명암 | 단순한 조작부나 장식. 필수 버튼·입력은 윤곽이나 라벨을 더해 표면 명암만으로 구별하지 않는다. | [Neumorphism.io](https://neumorphism.io/)의 두 방향 그림자와 양각·음각 조절 예시. |
| 벤토 그리드 (Bento Grid) | 크기가 다른 모듈형 칸으로 콘텐츠를 분할 | 앱 요약 화면, 랜딩 기능 소개, 슬라이드 한 장 요약. 작은 화면에서 중요한 항목부터 자연스럽게 읽히게 쌓는다. | [Bento Grids](https://bentogrids.com/)의 모듈 크기와 콘텐츠 배치 사례 모음. |
| 오로라 UI (Aurora UI) | 퍼지는 색의 그라데이션 메시 | SaaS 랜딩 상단, 기술 발표 표지. 본문과 조작부는 대비가 안정적인 표면에 배치한다. | [Mesh Gradient](https://meshgradient.com/)의 여러 색점이 섞이는 배경 예시. |

## 2. 볼드와 개성

| 테마 | 특징 | 쓰기 좋은 곳과 점검 항목 | 출처와 참고할 부분 |
|---|---|---|---|
| 네오 브루탈리즘 (Neo-Brutalism) | 굵은 검정 테두리, 원색·형광 강조, 딱딱한 그림자 | 캠페인·실험적 도구. 모든 버튼에 원색을 쓰면 주 행동이 묻히므로 강한 강조를 제한한다. | [Gumroad](https://gumroad.com/)의 굵은 선과 큰 색면을 활용하는 브랜드 화면. |
| 사이버펑크 / 네온 (Cyberpunk / Neon) | 깊은 다크 배경, 핑크·시안 발광, HUD 타이포 | 기술 행사 랜딩이나 게임 관련 소개. 표·본문은 발광을 줄여 장시간에도 읽히게 한다. | [Cyberpunk 2077 공식 사이트](https://www.cyberpunk.net/us/en/)의 브랜드 색, 각진 그래픽과 활자 사용 예시. |
| Y2K / 레트로 퓨처리즘 (Y2K / Retro-Futurism) | 메탈릭·크롬 질감, 픽셀 아이콘, 초기 디지털 감성 | 창작자 랜딩, 전시 소개. 핵심 내비게이션은 관습적인 동작과 읽기 쉬운 이름을 유지한다. | [Consumer Aesthetics Research Institute의 Y2K 자료](https://cari.institute/aesthetics/y2k-aesthetic)에 수록된 메탈릭·디지털 시각 사례. |
| 픽셀 아트 / 8비트 (Pixel Art / 8-Bit) | 도트 그래픽, 각진 테두리, 아케이드 색감 | 게임풍 제품 소개, 활동 자료. 긴 본문에는 가독성이 검증된 일반 서체를 쓴다. | [PICO-8 공식 소개](https://www.lexaloffle.com/pico-8.php)의 도트 그래픽과 제한된 팔레트. |
| 바우하우스 (Bauhaus) | 기하학 도형, 삼원색, 기능적인 배치 | 워크숍 슬라이드, 포스터형 랜딩. 도형과 색에 정보 전달 역할을 부여한다. | [MoMA 바우하우스 소장품·해설](https://www.moma.org/collection/terms/bauhaus)의 기하학과 구성 사례. |
| 멤피스 스타일 (Memphis Design) | 지그재그·물결·도트, 팝 컬러 | 행사·교육 자료의 표지와 섹션 구분. 투사와 인쇄 시 패턴이 제목·본문과 겹치지 않게 한다. | [Memphis Milano 공식 컬렉션](https://memphis.it/it/)의 색·패턴과 비대칭 형태. 제품 디자인을 화면의 시각 참고로 사용한다. |

## 3. 미니멀과 에디토리얼

| 테마 | 특징 | 쓰기 좋은 곳과 점검 항목 | 출처와 참고할 부분 |
|---|---|---|---|
| 스위스 스타일 (Swiss / International Style) | 그리드, 넓은 여백, 굵은 산세리프 | 대시보드, 발표, 보고서. 화면이나 장표가 바뀌어도 제목과 숫자의 정렬 기준을 유지한다. | [MoMA의 Josef Müller-Brockmann, Der Film](https://www.moma.org/collection/works/4882). 활자 크기·정렬·여백을 비교할 수 있는 소장 작품. |
| 에디토리얼 / 매거진 (Editorial / Magazine) | 명조·고딕 대비, 비대칭 레이아웃, 화보형 여백 | 포트폴리오, 스토리형 발표, 장문 보고서. 좁은 화면과 작은 인쇄에서도 읽는 순서를 확인한다. | [Pentagram의 The Atlantic 리디자인](https://www.pentagram.com/work/the-atlantic/story)에 기록된 세리프·고딕 조합과 지면 사례. |
| 모노크롬 미니멀 (Monochrome Minimal) | 무채색과 제한된 포인트 컬러 | 도구 앱, 기능 문서, 데이터 발표. 선택·오류·차트를 색 외에 라벨이나 기호로도 구분한다. | [Linear 제품 사이트](https://linear.app/)의 절제된 색과 화면 요약 사례. |
| 다크 럭셔리 (Dark Mode Luxury) | 딥 블랙·차콜, 금속색 강조, 얇은 선과 은은한 광원 | 프리미엄 제품·전시 랜딩. 낮은 밝기나 밝은 조명에서도 설명과 조작부가 분명해야 한다. | [Rolex Cosmograph Daytona 모델 페이지](https://www.rolex.com/watches/cosmograph-daytona/m126518ln-0012)의 블랙 다이얼과 옐로 골드 대비를 참고한다. |
| 플랫 디자인 2.0 (Flat Design 2.0) | 평면 요소에 제한된 그림자로 위계를 표현 | 정보량이 많은 업무 앱. 그림자가 사라지는 환경에서도 배치와 라벨로 상태를 전달한다. | [Nielsen Norman Group의 Flat Design 분석](https://www.nngroup.com/articles/flat-design/)에서 평면 스타일의 조작 단서와 Flat 2.0 사례를 확인한다. |
| 머티리얼 디자인 3 (Material You / M3) | 둥근 형태, 색 역할과 동적 컬러, 컴포넌트 상태 | Android 등 머티리얼에 맞는 앱. 플랫폼 컴포넌트와 역할 토큰을 우선하고 상태·접근성을 확인한다. | [Google Material Design 3](https://m3.material.io/)의 색 역할, 컴포넌트와 상호작용 지침. |

## 4. 감성과 텍스처

| 테마 | 특징 | 쓰기 좋은 곳과 점검 항목 | 출처와 참고할 부분 |
|---|---|---|---|
| 페이퍼 / 크래프트 (Paper / Craft / Hanji) | 종이·한지, 잉크 질감, 아날로그 인쇄 느낌 | 워크북, 안내문, 문화 프로그램 표지. 질감은 본문 아래에서 약하게 쓰고 인쇄용 단색 표면을 준비한다. | [Transparent Textures](https://www.transparenttextures.com/)에서 Rice Paper 등 종이 질감 샘플을 비교한다. 소재 적용 시 사용 조건을 확인한다. |
| 스큐어모피즘 (Skeuomorphism) | 가죽·나무·금속과 물리적 조작감을 재현 | 악기·기록 등 실제 사물에 빗댈 수 있는 앱. 장식 방향과 실제 조작 방식이 어긋나지 않게 한다. | [Apple GarageBand](https://www.apple.com/ios/garageband/)의 악기 화면에서 실제 조작 방법을 시각 요소에 연결한 사례. |
| 오가닉 / 바이오필릭 (Organic / Biophilic) | 자연 곡선, 베이지·올리브·테라코타 등의 어스 톤 | 환경 교육, 여행·웰빙 소개. 안정적인 본문 그리드에 일러스트나 색으로 자연 요소를 적용한다. | [Terrapin의 14 Patterns of Biophilic Design](https://www.terrapinbrightgreen.com/reports/14-patterns/)에서 생물 형태와 자연 재료를 차용하는 원리를 살핀다. 건축 분야의 자료를 시각 참고로 적용한다. |
| 파스텔 소프트 UI (Pastel Soft UI) | 낮은 채도, 부드러운 모서리, 넉넉한 간격 | 교육·가족용 서비스, 활동 자료. 부드러운 배경과 충분히 진한 글자를 함께 쓴다. | [Headspace](https://www.headspace.com/)의 부드러운 색면과 일러스트를 서비스 화면의 시각적 사례로 참고한다. |
| 로파이 / 코지 (Lo-Fi / Cozy) | 따뜻한 조명과 색, 손그림, 아늑한 분위기 | 일기·독서 앱, 스토리 발표. 삽화의 역할과 본문·조작부의 역할을 나눈다. | [Lofi Girl 공식 사이트](https://www.lofigirl.com/)의 일러스트와 따뜻한 분위기. 본문 배치와 별개로 색과 이미지 사용을 참고한다. |
| 키네틱 타이포그래피 (Kinetic Typography) | 큰 활자와 움직임으로 메시지를 표현 | 캠페인 랜딩의 도입, 발표 전환. 스크린리더·동작 줄이기·정적 PDF에서도 동일한 문장을 전달한다. | [Pentagram의 The Public Theater 작업](https://www.pentagram.com/work/the-public-theater/story)에서 활자 위계를 살피고, [MDN CSS 애니메이션](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations/Using)의 움직임 구현 예시와 함께 본다. |

## 조합 예시

| 상황 | 디자인 방향 | 적용 범위 |
|---|---|---|
| 업무 앱 대시보드 | 스위스 스타일 + 벤토 그리드 | 스위스 스타일로 숫자와 제목을 정렬하고 벤토는 요약 카드에 적용한다. 상세 데이터는 표에서 탐색한다. |
| AI 도구 랜딩 | 모노크롬 미니멀 + 오로라 UI | 본문과 시작 버튼은 무채색 기반으로 유지하고 오로라는 제품 데모 뒤의 배경에만 쓴다. |
| 학생 대상 앱 | 플랫 2.0 + 클레이모피즘 | 탐색과 입력에는 단순한 컴포넌트를 쓰고 온보딩 삽화에서만 입체감을 준다. |
| 연수 발표 | 스위스 스타일 + 바우하우스 | 발표 본문과 차트는 같은 그리드에 두고 기하학 형태는 장표 전환에만 쓴다. |
| 인쇄용 워크북 | 에디토리얼 + 페이퍼 | 명조 제목과 고딕 본문을 쓰고 종이 질감은 표지에 한정한다. 본문 인쇄 대비와 필기 여백을 확보한다. |
