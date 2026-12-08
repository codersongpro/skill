<!-- 스킬 번들: skill-catalog | 원본: https://github.com/codersongpro/skill/tree/main/skills/skill-catalog -->
---
name: "skill-catalog"
description: "스킬: '/스킬', '스킬', '스킬 목록', '무슨 스킬 있어?'라고 하면 내 스킬을 분류별로 부르는 말과 한 줄 요약으로 보여줍니다. '/스킬 개발'처럼 분류나 키워드를 붙이면 해당 스킬만 보여줍니다."
---

# 스킬 목록 조회

사용자가 직접 만든 스킬을 분류별 표로 보여 준다. 아래 카탈로그를 기준으로 하되, 출력 전에 현재 세션의 사용 가능 스킬 목록과 대조해 실제로 쓸 수 있는 것만 보여 준다.

## 호출 방식

| 입력 | 동작 |
|---|---|
| `/스킬`, `스킬 목록` | 전체 카탈로그를 분류별로 출력 |
| `/스킬 개발`, `/스킬 생활` | 해당 분류만 출력 (분류 이름 일부만 맞아도 됨) |
| `/스킬 학부모`, `/스킬 버그` | 부르는 말·하는 일에 키워드가 들어간 스킬만 출력 |
| `/스킬 전체` | 전체 카탈로그 + 맨 끝에 Anthropic 기본 스킬·플러그인 스킬 이름 나열 |

## 출력 규칙

1. 첫 줄에 개수만 적는다. 예: `내 스킬 80개 (분류 6개)`
2. 분류마다 `### 분류명 (개수)` 제목 아래 2열 표를 쓴다. `| 부르는 말 | 하는 일 |`
3. 부르는 말은 사용자가 그대로 입력할 수 있는 형태로 쓴다. 호출어가 없는 스킬은 대표 요청 문장을 따옴표로 적는다.
4. 표 밖 설명은 붙이지 않는다. 마지막에 `예: /스킬 개발 · /스킬 학부모` 한 줄만 둔다.
5. Anthropic 기본 스킬(docx, pdf, pptx, xlsx, skill-creator 등)과 플러그인 스킬(figma:*, cowork-plugin-management:*)은 `/스킬 전체`일 때만 이름을 한 줄로 나열한다.

## 목록 최신화

- 카탈로그에 있지만 세션 스킬 목록에 없는 스킬은 뺀다.
- 세션 목록에 있는데 카탈로그에 없는 사용자 스킬은 그 스킬의 description에서 호출어와 하는 일을 뽑아 가장 가까운 분류에 넣고, 하는 일 끝에 `(새로 추가)`를 붙인다.
- 표에 적을 하는 일은 25자 안팎으로 줄인다.

## 카탈로그

### 학교 기록·상담
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 학생부 | 관찰 메모를 세특·행발·창체 문장으로, 바이트 맞춤 | songpro-haksaengbu |
| 생활기록부문장 | 관찰 메모에 근거한 학생 기록 초안 | write-student-observations |
| 상담 | 학생·학부모 상담 대본, 질문지, 상담일지 | songpro-sangdam |
| 학부모상담코치 | 상담 질문·전달 순서·합의안 준비 | prepare-parent-meeting |
| 학부모 | 학부모 문자·알림장·민원 답변 작성 | songpro-hakbumo |
| 가정통신문변환 | 계획서·메모를 통신문·문자·앱 공지로 | convert-school-notice |
| 성적 | 성적 결과 해석과 학습 처방 | songpro-seongjeok |
| 진로 | 흥미·강점을 진로 탐색 활동으로 연결 | songpro-jinro |
| 입시 | 고입·대입 지원 전략과 상담 자료 | songpro-ipsi |

### 수업·평가
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 수업자료변환 | 자료를 활동지·퀴즈·토론 질문·수준별 과제로 | transform-learning-material |
| 수업재설계 | 참여·시간·도구 문제가 있는 수업 개선 | redesign-lesson |
| 평가문항검수 | 문항의 정답·표현·채점 기준 점검 | review-assessment-items |
| 수업학습설계 | 수업·실습·피드백 흐름 설계 | dev-teach |
| 문항분석 | 응답표로 정답률·변별도·매력 오답·정답 키 오류 계산(코드) | item-analysis |
| 수행평가 | 수행평가 계획·루브릭 설계와 점검, 채점표 분포·채점자 일치도·피드백 표(코드) | performance-assessment |

### 학교 업무
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 계획서 | 결재용 계획서(일정·역할·예산·기대효과) | songpro-gyehoek |
| 학교계획서 | 행사·교육활동 운영계획서와 예산 초안 | draft-school-plan |
| 공문업무추출 | 공문에서 대상별 의무·제출물·기한 추출 | extract-official-tasks |
| 업무체크리스트 | 확정된 업무를 순서·완료 기준 실행표로 | build-work-checklist |
| 회의결정정리 | 회의 메모에서 결정·미결·담당 구분 | summarize-meeting-decisions |
| 질문지제작 | 분석하기 쉬운 설문·질문지 작성 | dev-to-questionnaire |
| "이거 자동으로 못 해?" | 반복 업무 자동화 방법 설계 | automation-advisor |
| "hwpx 양식 채워줘" | 한글(HWPX) 양식에 내용 채워 서식 유지 | new-hwpx-master |
| 설문정리 | 구글폼 응답 중복 정리·미제출자·문항별 집계(코드) | form-response-organizer |
| 시간표검사 | 교사·특별실 중복, 기준 시수 과부족 검사(코드) | timetable-checker |
| 자리배치 | 조건 지키는 짝 자리표·모둠 편성, 지난번과 안 겹치게(코드) | seat-planner |
| 체험학습관리 | 교외체험학습 사용 일수·남은 일수, 보고서 미제출·기한 점검(코드) | field-trip-manager |
| 학교예산 | 사업별 집행률·잔액, 늦은·초과 사업, 마감까지 월 집행액(코드) | school-budget |

### 문서·발표·기획
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 전문가 | 원자료·전문 방법·독립 검증으로 심층 분석 | expert-mode |
| 비판 | 글·아이디어·앱을 논증·전제·사실·개념의 네 갈래로 반박 | critique |
| 문체 | 보고서·공문체, 개조식, AI 문체 제거 | songpro-munche |
| 검토 | 자료의 사실·논리·누락 점검 | songpro-geomto |
| 슬라이드제작 | 원고를 간결한 Claude 슬라이드로 | songpro-slide |
| 강의원고제작 | 연수 강의원고와 Canva 슬라이드 | canva-create |
| 프로젝트 | 목표·범위·마일스톤·다음 행동 정리 | songpro-project |
| 아이디어 | 아이디어 냉정 평가와 MVP 제안 | songpro-idea |
| 랜딩페이지 제작 | 앱·연수·행사 소개 랜딩페이지 제작 | songpro-landing |
| PRD | 앱 아이디어를 인터뷰해 PRD 작성 | prd |
| 맥락 | 긴 대화를 인수인계·지시 프롬프트로 압축 | songpro-maengnak |

### 개발
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 개발작업길잡이 | 요청을 지금 단계에 맞는 개발 흐름으로 안내 | dev-ask-matt |
| 개발흐름시작 | 설계·계획·테스트·검증 흐름 시작 | sp-using-superpowers |
| 아이디어구체화 | 코딩 전 목표·사용자·제약 질문 정리 | sp-brainstorming |
| 아이디어검토 | 계획을 가정·위험 중심으로 검토 | dev-grill-me |
| 문서기반기획검토 | 기존 문서 근거로 명세 빈틈 검토 | dev-grill-with-docs |
| 결정인터뷰 | 지금 답할 수 있는 질문을 라운드로 묶어 결정을 확정 | dev-grilling |
| 구현명세작성 | 모호한 요청을 개발 명세로 | dev-to-spec |
| 도메인모델링 | 핵심 개념·관계·규칙 정의 | dev-domain-modeling |
| 코드베이스설계 | 모듈 경계와 데이터 흐름 설계 | dev-codebase-design |
| 프로토타입설계 | 빠른 검증용 프로토타입 범위 설계 | dev-prototype |
| 기술조사 | 최신 근거로 기술 선택지 비교 | dev-research |
| 구현계획지도 | 현재 구조·목표·검증을 한 장 계획으로 | dev-wayfinder |
| 구현계획작성 | 설계를 파일·작업 단위 계획으로 | sp-writing-plans |
| 개발티켓분할 | 요구사항을 작은 티켓으로 쪼갬 | dev-to-tickets |
| 이슈우선순위분류 | 이슈·요청을 영향도·긴급도로 분류 | dev-triage |
| 검증구현 | 승인된 명세대로 최소 구현하고 검증 | dev-implement |
| 계획실행 | 계획을 작은 단위로 실행·확인 | sp-executing-plans |
| 테스트주도개발 | 테스트 먼저 쓰고 단계적으로 구현 | dev-tdd |
| 검증우선개발 | 실패 테스트 → 최소 구현 → 정리 반복 | sp-test-driven-development |
| 에이전트협업개발 | 큰 작업을 에이전트 분담과 2단계 검토로 | sp-subagent-driven-development |
| 병렬작업배정 | 독립 작업을 나눠 동시에 진행 | sp-dispatching-parallel-agents |
| 작업공간분리 | 별도 Git 작업공간에서 개발 | sp-using-git-worktrees |
| 컴포넌트제작 | 재사용 UI 컴포넌트 제작·통일 | component-builder |
| 디자인 | 앱·랜딩 UX/UI와 슬라이드·문서 테마 추천·적용 | ui-ux-design |
| 코딩원칙 | 과한 설계 막고 필요한 곳만 수정 | karpathy-guidelines |
| 버그원인진단 | 증거로 버그 원인 좁히기 | dev-diagnosing-bugs |
| 체계적디버깅 | 재현→원인→수정→재발 방지 | sp-systematic-debugging |
| 코드검토 | 명세·품질 두 축으로 코드 리뷰 | dev-code-review |
| 코드리뷰요청 | 리뷰받기 좋게 변경 내용 정리 | sp-requesting-code-review |
| 리뷰반영 | 리뷰 의견 검토 후 타당한 것만 반영 | sp-receiving-code-review |
| 코드구조개선 | 구조 문제 찾고 단계적 개선안 비교 | dev-improve-codebase-architecture |
| 병합충돌해결 | 양쪽 의도 비교해 충돌 해결 | dev-resolving-merge-conflicts |
| 보안 | API 키·권한·개인정보 위험 점검 | songpro-boan |
| 완료전검증 | 완료 선언 전 실제 결과 확인 | sp-verification-before-completion |
| 개발마무리 | 테스트 확인 후 병합·PR 결정 | sp-finishing-a-development-branch |
| 작업인수인계 | 다음 사람이 이어받을 인수인계 문서 | dev-handoff |
| 에이전트문서작성 | 사람과 AI가 같이 따를 작업 문서 | dev-writing-for-agents |
| 절차안내 | 복잡한 절차를 단계별 질문형 안내로 | dev-wizard |
| 맥락점검 | 어긋난 작업의 목표·결정 상태 재정렬 | dev-wait-what |
| 스킬작성 | 새 스킬 설계·작성·검증 | sp-writing-skills |
| 개발스킬설정안내 | 프로젝트에 개발 스킬 설치·연결 | dev-setup-matt-pocock-skills |

### 생활
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 선택 | 여러 대안 중 고르도록 질문으로 도움 | choose |
| 여행계획 | 예산 안에서 숙소·맛집·동선 설계, 일정 시간·예산 검산(코드) | plan-trip |
| 예약전략 | 예약 오픈 시점·준비·대안 정리 | plan-booking |
| 짐싸기자동화 | 개인별·공용 준비물 목록 | build-packing-list |
| 냉장고털기 | 있는 재료로 식사 계획 | cook-from-fridge |
| 가족일정조정 | 가족 일정·이동·돌봄 충돌 해결 | coordinate-family-schedule |
| 구매결정 | 살지·미룰지·빌릴지 판단 | decide-purchase |
| 최저가판단 | 배송비·할인 반영한 실결제액 비교 | compare-total-prices |
| 생활비새는곳찾기 | 지출 내역에서 줄일 비용 찾기 | find-spending-leaks |
| 중고판매도우미 | 중고 판매가 범위와 게시글 초안 | prepare-secondhand-sale |
| 문자답장코치 | 애매한 메시지에 답장 쓰기 | coach-message-reply |
| 대출계산 | 대출 상환표·중도상환·예적금 세후 이자(코드) | loan-savings-calculator |
| 파일정리 | 사진 날짜별·종류별 정리, 중복 찾기, 되돌리기(코드) | file-organizer |
| 경비정산 | 여행·모임 경비 1인 부담과 추천 송금 목록(코드) | trip-expense-settlement |
| 캘린더변환 | 일정표를 구글·애플 캘린더 .ics 파일로(코드) | calendar-ics-maker |
| 보험정리 | 가족 보험 보장 지도, 겹치는 보장·빈 곳·보험료 정리(코드) | insurance-organizer |

출력할 때는 카탈로그의 `스킬` 열을 빼고 `부르는 말 | 하는 일` 2열만 보여 준다. 사용자가 스킬 ID를 물으면 그때 함께 보여 준다.
### 투자·재무
| 부르는 말 | 하는 일 | 스킬 |
|---|---|---|
| 포트폴리오점검 | 보유 비중·쏠림·리밸런싱 수량 계산(코드) | portfolio-check |
| 재무분석 | OpenDART 재무제표로 성장·마진·ROE·FCF·경고 신호(코드) | financial-statement-analyzer |
| 적립식 | 과거 가격으로 적립식 결과·시작 시점별 분포(코드) | dca-backtest |
| 배당캘린더 | 월별 세후 배당·금융소득 기준 점검(코드) | dividend-calendar |
| 종목겹침 | 여러 ETF·주식의 실제 종목 겹침·쏠림·섹터 노출(코드) | etf-overlap |
| 해외주식세금 | 거래내역·환율로 양도세, 환차익 분리, 연말 공제 활용(코드) | overseas-stock-tax |
| 연말정산 | 원천징수영수증 숫자로 환급·추가납부 예상과 공제 시나리오(코드) | year-end-tax |

## 참고 파일

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# 스킬 목록 조회 참고 자료: 출력 템플릿 · 갱신 절차

## 1. 출력 템플릿

```text
내 스킬 ○○개 (분류 ○개)

### 학교 기록·상담 (○)
| 부르는 말 | 하는 일 |
|---|---|
| 학생부 | 관찰 메모를 세특·행발·창체 문장으로 |

### …

예: /스킬 개발 · /스킬 학부모
```

필터 결과가 없을 때:
```text
"○○"에 맞는 스킬이 없습니다. 분류: 학교 기록·상담 / 수업·평가 / 학교 업무 / 문서·발표·기획 / 개발 / 생활
```

## 2. 하는 일 25자 줄이기 예

| 원래 description | 줄인 하는 일 |
|---|---|
| 공문·안내문에서 적용 대상별 의무, 제출물, 기한을 추출할 때 사용합니다. | 공문에서 대상별 의무·제출물·기한 추출 |
| 보유 식재료를 먼저 활용해 짧은 식사 계획과 최소 추가 구매 목록을 만들 때 | 남은 재료로 식사 계획·장보기 목록 |

## 3. 새 스킬을 카탈로그에 넣는 절차

1. 새 스킬 description에서 한국어 호출어(예: "○○○: …")를 찾는다. 없으면 대표 요청 문장을 따옴표로.
2. 하는 일을 25자 안팎으로 줄인다.
3. 가장 가까운 분류에 넣고, 세션 목록과 대조해 출력할 때는 `(새로 추가)`를 붙인다.
4. 카탈로그 파일(SKILL.md의 카탈로그 절)에 반영하는 것은 사용자가 요청할 때만.

## 4. 다른 AI에서 쓸 때

Claude 이외 환경에는 "세션 스킬 목록"이 없다. 이 경우 저장소의 `SKILLS.md`(또는 `skills.json`)를 기준 목록으로 쓰고, 각 스킬의 번들 링크를 함께 보여 준다.
```text
https://raw.githubusercontent.com/codersongpro/skill/main/SKILLS.md
```


---

# 저작권 및 이용 약관: skill-catalog

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
