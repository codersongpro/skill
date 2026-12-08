# 스킬 안내문 (사용자용)

이 문서는 "어떤 상황에 어떤 스킬을 부르면 되는지"를 정리한 안내서입니다.
전체 목록은 [SKILLS.md](SKILLS.md), 설치 방법은 [README.md](README.md)에 있습니다.
동료 교사에게 배포할 A4 안내문은 [docs/guide-a4.html](docs/guide-a4.html)입니다. 화면에서 고친 뒤 Word 파일로 내려받을 수 있습니다.

---

## 1. 30초 사용법

| 환경 | 이렇게 부르세요 |
|---|---|
| Claude (스킬 설치됨) | 부르는 말만 쓰면 됩니다. 예: `학생부 이 메모를 행발 문장으로` |
| Claude·ChatGPT·Gemini (설치 안 함) | 아래 문장 + 요청 |

```text
https://raw.githubusercontent.com/codersongpro/skill/main/AGENTS.md 규칙대로,
https://raw.githubusercontent.com/codersongpro/skill/main/bundles/[스킬이름].md 스킬을 적용해서 [요청] 해줘.
```

`[스킬이름]`은 아래 표의 영문 이름입니다. 스킬 이름을 모르면 `SKILLS.md에서 알맞은 스킬을 골라서`라고 쓰면 AI가 고릅니다.
링크를 못 읽는 앱이면 `bundles/[스킬이름].md` 파일 내용을 복사해 붙여넣습니다.

### 설치해 두고 쓰기 (요약)

스킬을 하나씩 받지 않아도 됩니다. [홈페이지 설치 섹션](https://skill.songpro.app/#install)에서 분야 묶음을 고르고 버튼 한 번으로 받으세요.
묶음은 교사 업무, 문서·발표, 생활, 투자·재무, 개발, 전체 6가지입니다.

| 어디서 | 받을 것 | 어떻게 |
|---|---|---|
| Claude 웹·앱 | 묶음 zip 1개 | 설정 → 기능 → **코드 실행 및 파일 생성** 켜기 → 스킬 → 스킬 업로드 |
| Claude Code | 없음 | `/plugin marketplace add codersongpro/skill` → `/plugin install songpro-school@songpro` |
| ChatGPT | 묶음 파일(.md) 1개 | GPT 만들기 → 지식, 또는 프로젝트 파일에 올리기 |
| Gemini | 묶음 파일(.md) 1개 | Gem 만들기 → 지식에 올리기 |

한 스킬만 필요하면 `dist/<스킬>.zip`이나 `bundles/<스킬>.md`를 받습니다.


코드가 들어 있는 스킬은 Claude에서 쓰는 것이 가장 정확합니다.
성적처리, 문항분석, 가계부, 대출계산 같은 스킬입니다.
자세한 명령과 준비물은 [README.md 2번](README.md#2-서비스별-설치-한-번-해두면-계속-사용)에 있습니다.

---

## 2. 상황별로 찾기

### 학생 기록·상담

| 이럴 때 | 부르는 말 | 스킬 | 요청 예시 |
|---|---|---|---|
| 관찰 메모를 세특·행발 문장으로 | 학생부 | `songpro-haksaengbu` | 학생부 이 과학 탐구 메모를 교과 세특으로, 500자 이내 |
| 메모 근거가 분명한 기록 초안 | 생활기록부문장 | `write-student-observations` | 생활기록부문장 A학생 관찰 메모 3개로 행발 초안 |
| 학부모 상담 대본·상담일지 | 상담 | `songpro-sangdam` | 상담 자리 이탈이 잦은 3학년 학생 대면 상담 대본 |
| 상담 질문·예상 반응 준비 | 학부모상담코치 | `prepare-parent-meeting` | 학부모상담코치 숙제 미제출 학생 상담 준비 |
| 학부모 문자·민원 답변 | 학부모 | `songpro-hakbumo` | 학부모 준비물 미제출 반복 학생 학부모 문자 |
| 성적 해석·학습 처방 | 성적 | `songpro-seongjeok` | 성적 우리 반 4단원 평가 CSV 분석 |
| 진로 탐색 활동 | 진로 | `songpro-jinro` | 진로 6학년 진로 수업 4차시 |
| 고입·대입 전략 | 입시 | `songpro-ipsi` | 입시 중3 과학고·일반고 선택 상담자료 |

### 수업·평가

| 이럴 때 | 부르는 말 | 스킬 | 요청 예시 |
|---|---|---|---|
| 자료를 활동지·퀴즈로 | 수업자료변환 | `transform-learning-material` | 수업자료변환 이 지문으로 5학년 활동지와 퀴즈 5문항 |
| 참여가 저조한 수업 고치기 | 수업재설계 | `redesign-lesson` | 수업재설계 모둠 활동에서 무임승차가 많아요 |
| 만든 문항 오류 점검 | 평가문항검수 | `review-assessment-items` | 평가문항검수 단원평가 10문항 정답·복수정답 확인 |
| 연수·수업 흐름 설계 | 수업학습설계 | `dev-teach` | 수업학습설계 교사 대상 AI 실습 90분 |

### 학교 업무

| 이럴 때 | 부르는 말 | 스킬 | 요청 예시 |
|---|---|---|---|
| 결재용 계획서 | 계획 | `songpro-gyehoek` | 계획 독서골든벨 계획안, 예산 50만원 |
| 행사 운영계획 + 예산 초안 | 학교계획서 | `draft-school-plan` | 학교계획서 5학년 과학의 날 행사 |
| 공문에서 할 일 뽑기 | 공문업무추출 | `extract-official-tasks` | 공문업무추출 (공문 붙여넣기) |
| 할 일을 날짜별 실행표로 | 업무체크리스트 | `build-work-checklist` | 업무체크리스트 11/20 공개수업 준비 |
| 회의 메모 정리 | 회의결정정리 | `summarize-meeting-decisions` | 회의결정정리 (회의 메모) |
| 계획을 가정통신문·문자로 | 가정통신문변환 | `convert-school-notice` | 가정통신문변환 이 계획을 네 가지 채널로 |
| 한글(HWPX) 양식 채우기 | "hwpx 양식 채워줘" | `new-hwpx-master` | (양식 첨부) 이 공문 양식에 연수 안내 내용 채워줘 |
| 반복 업무 자동화 | "이거 자동으로 못 해?" | `automation-advisor` | 구글폼 신청 결과를 매주 집계하는 걸 자동으로 |
| 설문지 만들기 | 질문지제작 | `dev-to-questionnaire` | 질문지제작 학부모 만족도 조사 10문항 |

### 문서·발표·기획

| 이럴 때 | 부르는 말 | 스킬 | 요청 예시 |
|---|---|---|---|
| 공문체·개조식·AI 티 빼기 | 문체 | `songpro-munche` | 문체 이 메모를 보고서 개조식으로 |
| AI 문체만 걷어내기 | (휴머나이즈) | `humanize-korean` | 이 칼럼 AI 티 안 나게 가볍게 다듬어줘 |
| 제출 전 사실·논리 점검 | 검토 | `songpro-geomto` | 검토 배포할 진로 설명회 안내문 최종 점검 |
| 연수 슬라이드 | 슬라이드제작 | `songpro-slide` | 슬라이드제작 이 원고로 12장 |
| 연수 원고 + Canva | 강의원고제작 | `canva-create` | 강의원고제작 초등교사 30명 AI 연수 120분 |
| 여러 일 일정·우선순위 | 프로젝트 | `songpro-project` | 프로젝트 공모전·교재·연수가 겹쳤어 |
| 아이디어 냉정 평가 | 아이디어 | `songpro-idea` | 아이디어 학부모 상담 예약 앱 |
| 앱 기획서(PRD) | PRD | `prd` | PRD 학급 알림장 앱 |
| 앱·연수·행사 소개 페이지 | 랜딩페이지 제작 | `songpro-landing` | 랜딩페이지 제작 GEG 충북 AI 연수 신청 페이지, 구글폼 링크 연결 |
| 긴 대화 인수인계 | 맥락 | `songpro-maengnak` | 맥락 이 대화 새 채팅으로 옮기게 정리 |
| 투자 분석 | 투자 | `songpro-tuja` | 투자 TSMC 분석해줘, 자세히 |

### 생활

| 이럴 때 | 부르는 말 | 스킬 |
|---|---|---|
| 여러 대안 중 고르기 | 선택 | `choose` |
| 여행 숙소·맛집·동선 | 여행계획 | `plan-trip` |
| 예약 오픈 준비 | 예약전략 | `plan-booking` |
| 짐 목록 | 짐싸기자동화 | `build-packing-list` |
| 냉장고 재료로 식사 | 냉장고털기 | `cook-from-fridge` |
| 가족 일정 충돌 | 가족일정조정 | `coordinate-family-schedule` |
| 살지 말지 | 구매결정 | `decide-purchase` |
| 어디서 사는 게 쌀지 | 최저가판단 | `compare-total-prices` |
| 지출 줄이기 | 생활비새는곳찾기 | `find-spending-leaks` |
| 중고 판매글 | 중고판매도우미 | `prepare-secondhand-sale` |
| 답장하기 애매한 문자 | 문자답장코치 | `coach-message-reply` |

### 개발 (바이브코딩)

자주 쓰는 것만 적었습니다. 전체는 [SKILLS.md](SKILLS.md)의 개발 워크플로 절을 보세요.

| 이럴 때 | 부르는 말 | 스킬 |
|---|---|---|
| 어디서부터 해야 할지 모를 때 | 개발작업길잡이 | `dev-ask-matt` |
| 코딩 전 아이디어 구체화 | 아이디어구체화 | `sp-brainstorming` |
| 명세 쓰기 | 구현명세작성 | `dev-to-spec` |
| 계획을 작업 단위로 | 구현계획작성 | `sp-writing-plans` |
| 버그 원인 찾기 | 체계적디버깅 | `sp-systematic-debugging` |
| UI 컴포넌트 | 컴포넌트제작 | `component-builder` |
| 과한 수정 막기 | 코딩원칙 | `karpathy-guidelines` |
| 배포 전 보안 점검 | 보안 | `songpro-boan` |
| 끝났다고 하기 전 확인 | 완료전검증 | `sp-verification-before-completion` |

---

## 3. 이어서 쓰면 좋은 조합

| 작업 | 순서 |
|---|---|
| 학교 행사 준비 | 학교계획서 → 검토 → 가정통신문변환 → 업무체크리스트 |
| 공문 처리 | 공문업무추출 → 업무체크리스트 → (양식이 HWPX면) hwpx 채우기 |
| 학생부 시즌 | 생활기록부문장(근거 정리) → 학생부(문장·바이트) → 검토 |
| 학부모 상담 주간 | 성적 또는 진로(자료) → 학부모상담코치(준비) → 상담(대본·상담일지) |
| 교사 연수 준비 | 프로젝트(일정) → 랜딩페이지 제작(신청 페이지) → 강의원고제작 또는 슬라이드제작 → 검토 |
| 앱 만들기 | 아이디어 → PRD → 아이디어구체화 → 구현계획작성 → (개발) → 보안 → 완료전검증 → 랜딩페이지 제작 |
| 긴 작업 이어가기 | 맥락(인수인계) → 새 채팅에 붙여넣기 |

---

## 4. 결과를 더 좋게 받는 요령

- **자료를 먼저 붙이세요.** 메모·공문·성적표가 있으면 AI가 지어내지 않습니다.
- **대상·분량·기한을 한 줄로.** 예: `학부모용, 문자 180자 이내, 11/20까지 회신`.
- **빠른 모드/전체 모드.** 짧게 받고 싶으면 그냥 요청하고, 분석이 필요하면 `자세히` 또는 `전체 모드로`를 붙입니다.
- **확인 필요 표시를 확인하세요.** 날짜·규정·가격처럼 바뀌는 정보는 `확인 필요`로 표시됩니다.
- **개인정보는 가명으로.** 학생 이름 대신 `A학생`, 번호 대신 `○○`.

---

## 5. 스킬 고치기·추가하기

1. `skills/<이름>/SKILL.md` 또는 `references/` 파일을 고칩니다. (GitHub 웹에서 연필 아이콘으로 바로 수정 가능)
2. 목록·번들·zip은 `python3 scripts/build.py`를 실행해 다시 만듭니다.
   Claude Code에게 "스킬 저장소 빌드하고 main에 올려줘"라고 해도 됩니다.
3. Claude에 설치한 스킬은 새 zip(`dist/<이름>.zip`)을 다시 업로드해야 반영됩니다.

---

```text
송동석 (Songpro / Dustin)
AI Product Builder · Educator · Data Analyst
즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro). CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요
```

공유하거나 고쳐 쓸 때는 원제작자 `송동석 (Songpro)`을 꼭 적습니다.
자세한 방법은 [LICENSE.md 5항](LICENSE.md#5-원제작자-표기-필수)에 있습니다.

전문: [LICENSE.md](LICENSE.md) · 외부 저작물: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
