# 스킬 목록

총 63개. 각 스킬의 **번들** 링크 하나만 읽으면 해당 스킬 전체(본문+참고 파일)를 쓸 수 있습니다. 실행 코드와 예시 데이터는 번들 끝에 원본 링크로 들어 있습니다.

> 이 파일은 `python3 scripts/build.py` 로 자동 생성됩니다. 직접 고치지 마세요.

## 개발 워크플로

| 스킬 | 설명 | 번들(한 파일) |
|---|---|---|
| [`dev-agent-docs`](skills/dev-agent-docs/SKILL.md) | 에이전트문서: 사람과 AI 에이전트가 같은 방식으로 실행할 수 있는 작업 문서(AGENTS.md, CLAUDE.md, 작업 지침)와 새 Agent Skill(SKILL.md)을 설계·작성·검증한다. 'AGENTS.md 써줘', '에이전트가 따라 할 지침', '스킬 만들어줘', 'S… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-agent-docs.md) |
| [`dev-build`](skills/dev-build/SKILL.md) | 구현: 승인된 계획·명세대로 테스트를 먼저 쓰고(실패 확인) 최소 구현 후 정리하는 방식으로 코드를 만든다. 범위를 넘지 않고, 필요하면 작업을 하위 에이전트에 병렬로 나누거나 별도 git worktree에서 진행한다. '이대로 구현해줘', '계획대로 실행', '테스트 먼저 작성하… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-build.md) |
| [`dev-debug`](skills/dev-debug/SKILL.md) | 디버깅: 버그·에러·테스트 실패를 추측으로 고치지 않고 재현→증거 수집→원인 좁히기→수정→재발 방지 테스트 순서로 해결한다. '버그 고쳐줘', '에러 나', '왜 안 돼', '가끔 실패해', '500 에러', '빈 화면' 같은 요청이면 호출어가 없어도 이 스킬을 쓴다. 호출어: 디… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-debug.md) |
| [`dev-flow`](skills/dev-flow/SKILL.md) | 개발길잡이: 개발 일을 시작하거나 막혔을 때 지금 어느 단계인지 판단하고 다음 단계 스킬로 안내한다. '뭐부터 해야 해?', '앱 만들고 싶어', '이슈가 쌓였어 뭐부터?', '잠깐 지금 어디까지 했지?', '개발 스킬 설정' 같은 요청이면 호출어가 없어도 먼저 이 스킬을 쓴다. … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-flow.md) |
| [`dev-plan`](skills/dev-plan/SKILL.md) | 구현계획: 코드를 바꾸기 전에 구조·경계·데이터 흐름을 설계하고, 파일별 작업과 검증 방법이 있는 실행 계획과 작은 티켓으로 나눈다. 기존 코드의 구조 문제 진단과 단계적 리팩터링 계획도 한다. '설계해줘', '구현 계획 써줘', '이슈로 쪼개줘', '리팩터링 어디부터', '모듈 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-plan.md) |
| [`dev-research`](skills/dev-research/SKILL.md) | 기술조사: 라이브러리·서비스·아키텍처 선택에 필요한 최신 근거를 공식 문서·릴리스 노트 같은 1차 출처로 조사하고 선택지를 표로 비교해 추천한다. 'A랑 B 중 뭐 쓸까', '최신 자료로 비교 조사', '요즘 추세', '이 라이브러리 아직 쓸 만해?' 요청이면 호출어가 없어도 이 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-research.md) |
| [`dev-review`](skills/dev-review/SKILL.md) | 코드검토: 변경 코드를 명세 충족과 품질 두 축으로 검토하고, 받은 리뷰 의견을 근거로 따져 반영하고, 완료를 말하기 전에 실제 명령 결과로 검증한다. '코드 리뷰해줘', 'PR 검토', '리뷰 의견 반영해줘', '코멘트 처리', '리뷰 받기 전에 변경사항 정리', '리뷰 요청 준… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-review.md) |
| [`dev-shape`](skills/dev-shape/SKILL.md) | 아이디어검토: 만들기 전에 아이디어·기획·계획을 질문 라운드로 파고들어 결정을 하나씩 확정한다. '허점 찾아줘', '날카롭게 따져 물어줘', '질문으로 인터뷰해줘', '만들기 전에 같이 정리하자', '기존 문서 근거로 빈틈 검토', '용어·개념 정리', '프로토타입으로 검증' 요청… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-shape.md) |
| [`dev-ship`](skills/dev-ship/SKILL.md) | 개발마무리: 구현·검토가 끝난 작업을 검증하고 병합 충돌을 해결한 뒤 병합·PR·보관 중 하나로 마무리하고, 다른 사람이나 다음 세션이 이어받을 인수인계 문서를 남긴다. '개발 끝났어', 'PR 올릴까 머지할까', '충돌 났어', 'rebase conflict', '인수인계 문서 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dev-ship.md) |

## 글쓰기·기획·도구

| 스킬 | 설명 | 번들(한 파일) |
|---|---|---|
| [`component-builder`](skills/component-builder/SKILL.md) | 프론트엔드 컴포넌트(버튼·카드·모달·폼·표·탭·사이드바·단계형 마법사)를 만들거나 중복 UI를 공통 컴포넌트로 분리·정리한다. '버튼 통일해줘', '모달 만들어줘', '카드 컴포넌트로 빼줘', '입력 폼 만들어줘', '화면마다 디자인이 달라', '단계별 안내 화면(마법사) 설계' … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/component-builder.md) |
| [`expert-mode`](skills/expert-mode/SKILL.md) | 전문가, /전문가, @전문가, 전문가 모드, 최고 전문가처럼, 원자료 기반 심층 분석, 더 크게 말고 더 깊게, 철저하게 검증해 달라는 요청에 사용한다. 분야를 가리지 않고 조사·분석·기획·제작·검토·의사결정의 전문성과 검증 가능성을 높이고 싶을 때 적용한다. Use when th… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/expert-mode.md) |
| [`prd`](skills/prd/SKILL.md) | 명세(PRD): 앱·웹서비스 아이디어나 막연한 요청을 한 번에 한 질문씩 인터뷰해 문제·사용자·MVP 범위·사용자 이야기·완료 기준이 있는 명세(PRD.md)로 만든다. Cursor·Claude Code·Codex에 넘길 명세, '제품 요구사항 문서', '기획서를 개발 명세로', … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/prd.md) |
| [`skill-catalog`](skills/skill-catalog/SKILL.md) | 스킬: '/스킬', '스킬', '스킬 목록', '무슨 스킬 있어?'라고 하면 내 스킬을 분류별로 부르는 말과 한 줄 요약으로 보여줍니다. '/스킬 개발'처럼 분류나 키워드를 붙이면 해당 스킬만 보여줍니다. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/skill-catalog.md) |

## 생활·의사결정

| 스킬 | 설명 | 번들(한 파일) |
|---|---|---|
| [`calendar-ics-maker`](skills/calendar-ics-maker/SKILL.md) | 학사일정표·가정통신문 일정·학원/가족 일정·연수 일정을 캘린더 파일(.ics)로 바꿔 구글·애플·아웃룩·삼성 캘린더에 한 번에 등록하게 한다. '2026. 3. 2.(월)', '3/16~3/20', '오후 2시~4시'처럼 제각각인 날짜·시간을 코드로 해석하고, 알림(하루 전 등),… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/calendar-ics-maker.md) |
| [`choose`](skills/choose/SKILL.md) | 선택: 여러 대안(제품, 숙소, 여행지, 학교·전형, 일정, 진로, 서비스 등) 중 무엇을 고를지 고민될 때 정보 제공과 질문을 통해 사용자가 스스로 결정할 때까지 돕습니다. 간편 호출어: 선택, /선택. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/choose.md) |
| [`coach-message-reply`](skills/coach-message-reply/SKILL.md) | 문자답장코치: 부담스럽거나 애매한 메시지에 관계·목적·경계를 반영한 답장을 쓸 때 사용합니다. 간편 호출어: 문자답장코치. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/coach-message-reply.md) |
| [`cook-from-fridge`](skills/cook-from-fridge/SKILL.md) | 냉장고털기: 보유 식재료를 먼저 활용해 짧은 식사 계획과 최소 추가 구매 목록을 만들 때 사용합니다. 간편 호출어: 냉장고털기. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/cook-from-fridge.md) |
| [`coordinate-family-schedule`](skills/coordinate-family-schedule/SKILL.md) | 가족일정조정: 여러 가족 구성원의 고정 일정·이동·차량·돌봄 충돌을 해결할 때 사용합니다. 간편 호출어: 가족일정조정. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/coordinate-family-schedule.md) |
| [`decide-purchase`](skills/decide-purchase/SKILL.md) | 구매판단: 살지·미룰지·빌릴지를 사용 빈도와 총비용으로 판단하고, 살 때는 쇼핑몰별 배송비·쿠폰·묶음 용량을 반영해 실제 결제액과 단가를 비교한다. '살까 말까', '사는 게 나아 빌리는 게 나아', '어디가 더 싸', '리터당 뭐가 싸' 요청이면 호출어가 없어도 이 스킬을 쓴다.… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/decide-purchase.md) |
| [`file-organizer`](skills/file-organizer/SKILL.md) | 내 컴퓨터의 폴더를 코드로 안전하게 정리한다. 사진·영상을 촬영일(EXIF) 기준 연/월 폴더로 나누고 날짜 이름으로 바꾸기, 다운로드 폴더를 문서·이미지·영상·압축·설치파일로 분류, 내용이 같은 중복 파일 찾기, 규칙대로 이름 일괄 변경, 정리 되돌리기. 기본은 미리보기이고 삭제… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/file-organizer.md) |
| [`find-spending-leaks`](skills/find-spending-leaks/SKILL.md) | 생활비새는곳찾기: 카드·계좌 지출 내역에서 중복 집계·반복 비용·조정 가능한 생활비를 찾을 때 사용합니다. 간편 호출어: 생활비새는곳찾기. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/find-spending-leaks.md) |
| [`insurance-organizer`](skills/insurance-organizer/SKILL.md) | 보험정리: 가족이 든 보험증권(PDF·사진·표)을 보장 내역 표로 옮기고, 사람별 보장 지도, 겹치는 보장(실손·일상생활배상책임은 중복 보상 안 됨), 점검 항목에서 비어 있는 곳, 월 보험료·갱신형 비중·만기를 코드로 정리한다. 상품 추천·해지 권유는 하지 않는다. '보험 정리해… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/insurance-organizer.md) |
| [`loan-savings-calculator`](skills/loan-savings-calculator/SKILL.md) | 대출 상환표(원리금균등·원금균등·만기일시, 거치), 중도상환 이득과 수수료, 상환 방식 비교, 예금·적금 세후 이자, 목표 금액 월 납입액, DSR 간이 계산을 코드로 정확히 계산한다. '주담대 월 얼마 내?', '대출 갚는 게 나아 예금이 나아?', '중도상환하면 얼마 아껴?',… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/loan-savings-calculator.md) |
| [`plan-trip`](skills/plan-trip/SKILL.md) | 여행: 여행 예산 안에서 숙소·맛집·관광지를 비교해 일정과 동선을 짜고, 예약 오픈 시점·준비물·대안을 정리하고, 개인·공용 짐 목록과 분담까지 만든다. 일정표 파일로 시간·예산을 코드로 점검한다. '부산 2박 3일 일정 짜줘', '동선 효율적으로', '캠핑장 예약 언제 열려', … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/plan-trip.md) |
| [`prepare-secondhand-sale`](skills/prepare-secondhand-sale/SKILL.md) | 중고판매도우미: 중고 물품의 상태·시장 근거를 정리해 판매가격 범위와 게시글 초안을 만들 때 사용합니다. 간편 호출어: 중고판매도우미. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/prepare-secondhand-sale.md) |
| [`trip-expense-settlement`](skills/trip-expense-settlement/SKILL.md) | 여행·모임·동호회·학년 협의회 경비를 코드로 정산한다. 누가 얼마를 냈는지와 항목별로 누가 함께 썼는지(일부만 참여, 어른·아이 가중치, 특정인 제외, 환불), 외화 환율을 반영해 1인 부담액과 송금 횟수가 가장 적은 송금 목록, 단톡방 공유 문구, 정산표 엑셀을 만든다. '여행 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/trip-expense-settlement.md) |

## 송프로 업무 스킬 (교사·교육)

| 스킬 | 설명 | 번들(한 파일) |
|---|---|---|
| [`songpro-boan`](skills/songpro-boan/SKILL.md) | 웹앱·바이브코딩 앱의 보안과 개인정보 위험을 점검한다. API 키 노출(Gemini, OpenAI, Claude 키), 환경변수, 로그인·권한, Firebase 보안 규칙, Supabase RLS, Vercel 배포, Google Apps Script 웹앱 공개 범위, 파일 업로드… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-boan.md) |
| [`songpro-geomto`](skills/songpro-geomto/SKILL.md) | 교육 자료·보고서·상담자료·입시/진로 자료·안내문·연수자료를 사실성, 논리, 누락, 위험 표현 기준으로 검토하고 위치별 수정안을 제시한다. '검토해줘', '틀린 데 없나 봐줘', '할루시네이션 찾아줘', '제출 전 점검', '팩트체크'처럼 호출어가 없어도 완성된 초안의 오류·빈틈 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-geomto.md) |
| [`songpro-gyehoek`](skills/songpro-gyehoek/SKILL.md) | 계획서: 학교 제출·결재용 계획서(행사·교육활동 운영계획, 연수 운영계획, 수업·프로그램 계획, 사업계획서, 공모 신청서의 추진계획)를 목적·방침·세부 일정·역할·예산 산출·기대효과·평가 중심으로 쓴다. '계획서 써줘', '운영계획 만들어줘', '기안용 계획안', '예산 짜줘', … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-gyehoek.md) |
| [`songpro-hakbumo`](skills/songpro-hakbumo/SKILL.md) | 학부모 글: 학부모에게 보낼 문자·알림장·학교앱 공지·e알리미·가정통신문·협조 요청·사과·민원 답변을 정중하고 명확하게 쓰거나 다듬고, 학교 계획서나 확정 메모를 가정통신문·문자·앱 공지·학생 안내로 바꾼다. '학부모님께 보낼 문자', '가정통신문 써줘', '계획서를 안내문으로',… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-hakbumo.md) |
| [`songpro-haksaengbu`](skills/songpro-haksaengbu/SKILL.md) | 학생부: 교사의 관찰·활동 메모를 근거에 충실한 학교생활기록부 문장(세특, 행동특성 및 종합의견, 창체 자율·동아리·진로)으로 쓰고 다듬는다. NEIS 바이트 맞추기, 기재 금지 표현 점검 포함. '세특 써줘', '행발 문장', '관찰 메모를 기록 문장으로', '생기부 다듬어줘' … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-haksaengbu.md) |
| [`songpro-idea`](skills/songpro-idea/SKILL.md) | 앱·웹서비스, 수업, 연수, 행사, 부업·사업 아이디어를 사용자 문제, 기존 대안, 차별성, 실행 가능성, 위험 기준으로 냉정하게 평가하고 MVP와 가장 싼 검증 방법을 제안한다. '이 아이디어 어때', '만들 가치가 있을까', '기능 뭐부터', '사업성 봐줘', '브레인스토밍한 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-idea.md) |
| [`songpro-ipsi`](skills/songpro-ipsi/SKILL.md) | 학생의 성적·학생부·진로 희망을 바탕으로 고입·대입 지원 전략과 상담 자료를 만든다. 전형별 준비도, 강점·약점·위험 요소, 기간별 보완 전략, 대안 경로, 학부모 상담 문장을 정리한다. '어느 전형이 유리해', '이 성적으로 지원 전략', '특목고·자사고·일반고 고민', '학종 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-ipsi.md) |
| [`songpro-jinro`](skills/songpro-jinro/SKILL.md) | 학생의 흥미, 강점, 좋아하는 과목, 활동 경험을 연결해 학교급에 맞는 진로 탐색 방향과 활동을 설계한다. 진로군 추천, 진로 탐색 수업·활동지, 탐구 주제, 독서·체험 연결, 과목 선택(고교학점제) 연계, 진로 발표 문장을 만든다. '꿈이 없는 아이', '진로 활동 뭐 하지', … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-jinro.md) |
| [`songpro-landing`](skills/songpro-landing/SKILL.md) | 랜딩페이지 제작: 직접 만든 앱·도구, 연수·행사·공모전 소개 페이지를 그 프로젝트에 맞춰 만든다. 정해진 테마 없이 대상·분위기·앱 화면을 보고 가장 어울리는 디자인을 에이전트가 직접 고르고, 폰트도 그에 맞게 고른다. 호출어: 랜딩페이지 제작, /랜딩페이지 제작. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-landing.md) |
| [`songpro-maengnak`](skills/songpro-maengnak/SKILL.md) | 긴 대화, 개발 작업, 회의, 문서 작업의 맥락을 다음 작업자(새 채팅의 Claude, Claude Code, Codex, Antigravity, 동료 교사)가 바로 이어받을 수 있는 인수인계 요약·작업 지시 프롬프트로 압축한다. '새 채팅으로 옮길 요약', '지금까지 정리해줘',… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-maengnak.md) |
| [`songpro-munche`](skills/songpro-munche/SKILL.md) | 문체: 문서 종류(공문·계획서·보고서·가정통신문·문자·강의 원고·발표 대본·블로그·보도자료 등)에 맞는 문체로 글을 새로 쓰거나 다듬고, AI가 쓴 티와 번역투를 걷어낸다. '이 글 다듬어줘', '공문 문체로 바꿔줘', '보고서체로', 'AI 티 없애줘', '번역투 고쳐', '사람… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-munche.md) |
| [`songpro-project`](skills/songpro-project/SKILL.md) | 앱 개발, 보고서·공모전, 연수·워크숍, 교재 집필, 행사 준비 같은 프로젝트를 목표, 범위, 산출물, 마일스톤, 결정 사항, 리스크 중심으로 구조화하고 다음 행동을 정한다. '일이 너무 많아 정리해줘', '우선순위 잡아줘', '로드맵', '마감까지 뭐부터 해야 해', '진행 상황… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-project.md) |
| [`songpro-sangdam`](skills/songpro-sangdam/SKILL.md) | 상담: 학생·학부모 상담(대면·전화·상담주간, 진로·성적·생활·교우관계)을 준비하고 말할 순서·질문·합의안·진행 대본·상담일지를 만든다. '상담 준비', '학부모님과 면담하는데 뭐라고 말하지', '전화 상담 대본', '상담일지 정리', '합의할 내용' 요청이면 호출어가 없어도 이 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-sangdam.md) |
| [`songpro-seongjeok`](skills/songpro-seongjeok/SKILL.md) | 성적·평가 결과(단원평가, 성취기준 도달도, 수행평가, 지필고사, 성취도, 등급, 모의고사, 성적 엑셀·CSV)를 해석해 원인을 진단하고 과목별 우선순위, 학습 계획, 시험 대비 루틴, 학부모 안내 문장으로 바꾼다. 학급 전체 결과 분석(부진 학생 파악, 문항별 오답률)도 포함한다… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-seongjeok.md) |
| [`songpro-slide`](skills/songpro-slide/SKILL.md) | 슬라이드제작: 원고·메모, 주제와 연수 조건, 기존 슬라이드 캡처를 반복 없이 간결하고 AI 문체 없는 Claude 슬라이드로 만들 때 사용합니다. Canva 제작 요청은 canva-create를 씁니다. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-slide.md) |
| [`songpro-tuja`](skills/songpro-tuja/SKILL.md) | 주식·ETF·산업을 산업 구조, 해자, 현금흐름, 밸류에이션, 시나리오로 분석해 관심 후보를 추리고 판단 근거를 정리한다. '투자 추천', '이 종목 어때', '살만한 거 찾아줘', 'AI 관련주 후보', '내 포트폴리오 점검', 'A랑 B 중 뭐가 나아'처럼 호출어가 없어도 투자… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/songpro-tuja.md) |

## 투자·재무

| 스킬 | 설명 | 번들(한 파일) |
|---|---|---|
| [`dca-backtest`](skills/dca-backtest/SKILL.md) | 과거 가격 데이터(야후 파이낸스·인베스팅닷컴·증권사 CSV)로 '매달 일정 금액을 적립식으로 샀다면' 결과를 코드로 계산한다. 투자 원금·평가액·연환산 수익률(XIRR)·최대 낙폭·원금 손실 기간·일시 투자 비교·두 자산 비교·시작 시점별 결과 분포(최악·중앙·최고)를 보여 준다.… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dca-backtest.md) |
| [`dividend-calendar`](skills/dividend-calendar/SKILL.md) | 보유 배당주·배당 ETF의 월별 배당 현금흐름(세전·세후), 연 배당, 배당수익률, 배당이 비는 달, 계좌(일반·ISA·연금)·국가(국내·미국)별 세금, 금융소득 2천만원 기준 점검, 목표 월배당까지 필요한 투자금을 코드로 계산하고 월별 캘린더 엑셀을 만든다. '배당금 월별로 얼마… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/dividend-calendar.md) |
| [`financial-statement-analyzer`](skills/financial-statement-analyzer/SKILL.md) | 상장사 재무제표를 OpenDART(전자공시)에서 연도별로 받아오거나 사용자가 준 표를 읽어, 매출 성장률·영업이익률·ROE·부채비율·유동비율·영업현금흐름·CAPEX·FCF·이자보상배율·CAGR과 PER·PBR·FCF 수익률을 코드로 계산하고 '이익의 질'·적자·유동성 경고 신호를 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/financial-statement-analyzer.md) |
| [`overseas-stock-tax`](skills/overseas-stock-tax/SKILL.md) | 해외주식세금 — 해외주식 거래내역과 환율로 양도소득세를 계산한다. 결제일 기준환율로 원화 환산, 선입선출·이동평균 취득가, 주가 차익과 환차손익 분리, 연간 손익 통산, 기본공제 250만원, 세율 22%, 국내시장 복귀계좌(RIA) 감면 시나리오, 연말 전 공제 활용·손실 실현 효… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/overseas-stock-tax.md) |
| [`portfolio-check`](skills/portfolio-check/SKILL.md) | 포트폴리오: 보유 종목표(증권사 엑셀·CSV)로 평가액·손익·비중, 자산군·섹터·국가·통화·계좌별 쏠림, 집중도, 목표 비중 리밸런싱 주문 수량을 코드로 계산하고, ETF 구성종목을 펼쳐 ETF끼리 겹침과 종목별 실질 보유액까지 본다. '내 포트폴리오 점검', '리밸런싱 몇 주',… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/portfolio-check.md) |
| [`year-end-tax`](skills/year-end-tax/SKILL.md) | 연말정산 미리보기: 근로소득자의 2026년 귀속 연말정산 결정세액과 환급·추가납부액을 코드로 계산하고, 연금저축·IRP 추가 납입, 카드 사용 수단, 월세 공제처럼 남은 기간에 할 수 있는 행동의 효과를 원 단위로 보여 준다. '연말정산 얼마 돌려받아?', '13월의 월급 계산',… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/year-end-tax.md) |

## 학교·업무

| 스킬 | 설명 | 번들(한 파일) |
|---|---|---|
| [`automation-advisor`](skills/automation-advisor/SKILL.md) | 반복 업무를 찾아 자동화 방안을 설계한다. 학교 행정·교무 업무, 문서 작성, 설문·신청 집계, 알림 발송, 파일 정리, 데이터 취합을 템플릿·스프레드시트 수식·Google Apps Script·노코드·API·AI 에이전트·앱 중 알맞은 수준으로 제안하고 시간 절감과 개인정보 위험… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/automation-advisor.md) |
| [`build-work-checklist`](skills/build-work-checklist/SKILL.md) | 업무정리: 공문·안내문에서 대상별 할 일·제출물·기한을 뽑고, 확정된 행사·업무·프로젝트를 준비 순서와 완료 기준이 있는 체크리스트(실행표)로 만든다. '이 공문에서 할 일만 뽑아줘', '제출 기한 정리', '운동회 준비할 일 순서대로', '체크리스트 만들어줘' 요청이면 호출어가 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/build-work-checklist.md) |
| [`canva-create`](skills/canva-create/SKILL.md) | 강의원고제작, @강의원고제작, @canva-create를 요청하거나 교사 연수·수업·워크숍의 강의원고와 발표자료를 기획하고 Canva 슬라이드로 제작하려는 경우에 사용합니다. 간편 호출어: 강의원고제작. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/canva-create.md) |
| [`field-trip-manager`](skills/field-trip-manager/SKILL.md) | 체험학습관리: 교외체험학습 신청 현황으로 학생별 사용 수업일수(주말·공휴일·휴업일 제외)와 남은 일수를 계산하고, 연간 한도 초과, 신청 기한 지남, 보고서 미제출·지연, 기간 겹침을 찾아 담임이 확인할 목록을 만든다. 학부모 안내 문자와 보고서 독촉 문구도 쓴다. '체험학습 며칠… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/field-trip-manager.md) |
| [`form-response-organizer`](skills/form-response-organizer/SKILL.md) | 구글폼·네이버폼·학교 설문 응답 파일(CSV·XLSX)을 코드로 정리한다. 중복 제출 정리, 명단 대조로 미제출자·오타·번호 착오 찾기, 문항별 집계(복수 선택 포함), 서술형 응답 요약, 학급별 시트 분리까지 한 번에 한다. '구글폼 결과 정리해줘', '안 낸 사람 누구야', '… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/form-response-organizer.md) |
| [`item-analysis`](skills/item-analysis/SKILL.md) | 학생 응답표(엑셀·CSV·구글폼 퀴즈 결과)로 문항별 정답률·변별도·선택지 분포·매력 오답·정답 키 오류 의심 문항을 코드로 계산하고, 재지도 문항과 보충 지도 계획으로 바꾼다. 단원평가·지필평가·형성평가 채점 후 '문항 분석해줘', '어느 문제를 많이 틀렸어?', '정답률 뽑아줘… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/item-analysis.md) |
| [`lesson-design`](skills/lesson-design/SKILL.md) | 수업설계: 기존 수업의 참여 부족·시간 부족·도구 제약을 고치는 재설계와, 학습자가 실제로 할 수 있게 되는 데까지 이어지는 새 수업·실습·연수 과정 설계를 한다. '아이들이 참여를 안 해', '시간이 늘 모자라', '수업 흐름 고쳐줘', '실습 중심 수업 짜줘', '초보자가 할 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/lesson-design.md) |
| [`new-hwpx-master`](skills/new-hwpx-master/SKILL.md) | 사용자가 첨부한 한글(HWPX) 공문·기안문·계획서·안내문 양식에 주제에 맞는 내용을 채워 서식이 유지된 .hwpx 파일로 돌려준다. 'hwpx 양식 채워줘', '이 한글 파일에 공문 써줘', '기안문 작성해서 한글 파일로', '양식 그대로 내용만 바꿔줘'처럼 .hwpx 파일이 첨… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/new-hwpx-master.md) |
| [`performance-assessment`](skills/performance-assessment/SKILL.md) | 평가: 성취기준으로 수행평가 과제·평가요소·채점기준표를 설계하고, 이미 만든 평가문항(지필·단원평가)의 정답·표현·조건·채점 기준을 검수하고, 채점기준표 오류와 채점 결과의 분포·미제출·채점자 간 일치도를 코드로 점검한다. '수행평가 계획 짜줘', '채점기준표 만들어줘', '시험 … | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/performance-assessment.md) |
| [`questionnaire`](skills/questionnaire/SKILL.md) | 질문지제작: 만족도 조사·수요 조사·사전 설문·사용자 의견 조사 문항을 결정에 필요한 답만 얻도록, 응답 부담이 적고 나중에 집계·분석하기 쉽게 만든다. '설문 문항 만들어줘', '만족도 조사지', '구글폼 질문 짜줘', '사용자 의견 받을 설문' 요청이면 호출어가 없어도 이 스킬… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/questionnaire.md) |
| [`school-budget`](skills/school-budget/SKILL.md) | 학교예산: 세부사업별 예산과 에듀파인 집행 내역으로 집행률·잔액·품의 중 금액을 계산하고, 회계연도 경과율보다 늦은 사업, 초과 사업, 마감까지 매달 써야 할 금액, 남은 구입 계획이 잔액에 맞는지 점검한다. '예산 얼마 남았어?', '집행률 맞춰야 해', '연말 예산 소진', '… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/school-budget.md) |
| [`seat-planner`](skills/seat-planner/SKILL.md) | 자리배치: 학급 명렬표와 조건(떨어뜨릴 학생, 앞자리 필요, 성별 섞기, 지난번 짝·모둠 피하기, 수준 고르게)으로 짝 자리표나 모둠 편성표를 코드로 만들고, 조건을 지켰는지 근거까지 보여 준다. '자리 바꿔야 해', '짝 정해줘', '모둠 짜줘', '싸우는 애들 떨어뜨려서', '… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/seat-planner.md) |
| [`summarize-meeting-decisions`](skills/summarize-meeting-decisions/SKILL.md) | 회의결정정리: 회의 메모·녹취에서 실제 결정과 미결 안건·담당 업무를 구분할 때 사용합니다. 간편 호출어: 회의결정정리. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/summarize-meeting-decisions.md) |
| [`timetable-checker`](skills/timetable-checker/SKILL.md) | 학교 시간표(엑셀·CSV)를 코드로 검사해 교사 중복 배정, 특별실·강당 중복, 학급 칸 충돌, 기준 시수 과부족, 교사 연속·하루 수업 과다, 같은 날 같은 과목 몰림을 찾고 교사별 주간표를 만든다. 시간표 편성·변경, 강사·전담 시간 조정, 특별실 배정 확인 때 '시간표 겹치는… | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/timetable-checker.md) |
| [`transform-learning-material`](skills/transform-learning-material/SKILL.md) | 수업자료변환: 제공된 학습 자료를 활동지·퀴즈·토론 질문·수준별 과제로 변환할 때 사용합니다. 간편 호출어: 수업자료변환. | [bundle](https://raw.githubusercontent.com/codersongpro/skill/main/bundles/transform-learning-material.md) |
