<!-- 스킬 번들: prd | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/prd/SKILL.md -->
---
name: prd
description: "명세(PRD): 앱·웹서비스 아이디어나 막연한 요청을 한 번에 한 질문씩 인터뷰해 문제·사용자·MVP 범위·사용자 이야기·완료 기준이 있는 명세(PRD.md)로 만든다. Cursor·Claude Code·Codex에 넘길 명세, '제품 요구사항 문서', '기획서를 개발 명세로', '사용자 이야기와 완료 기준' 요청이면 호출어가 없어도 이 스킬을 쓴다. 개발 2단계. 호출어: PRD, @PRD, 명세, 구현명세작성."
---

# PRD 제작

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=prd#skills)

아이디어를 실제 개발에 필요한 결정과 검증 가능한 요구사항으로 바꿉니다. PRD는 제품 요구사항 문서이며, 이 스킬의 기본 결과물은 개발 도구에 전달할 수 있는 `PRD.md`입니다. 제품을 직접 구현하거나 배포하는 요청으로 확대하지 않습니다.

## 호출과 기본 원칙

- 정식 식별자는 소문자 `prd`입니다. 사용자 표현 `PRD 스킬`, `@PRD`, `@prd`는 이 스킬을 지칭하는 것으로 해석합니다. 별도 시스템 명령을 등록했다고 말하지 않습니다.
- 한국어 존댓말로 먼저 짧고 명확한 요약을 제공합니다. 비개발자가 이해할 말로 설명하고 필요한 기술 용어는 바로 풀어 씁니다.
- 기존 요청·대화·문서에서 확정된 내용을 읽고 시작합니다. 이미 답한 질문은 다시 묻지 않습니다.
- 기능을 임의로 늘리지 않습니다. 첫 버전인 MVP에 필요한 것과 이후에 할 것을 분리합니다.
- 제품 책임자의 목표, 사용자의 업무, 개발자의 구현 가능성, 운영자의 비용·위험을 해당 결정과 관련 있을 때 함께 고려합니다.

## 1. 결정 현황 정리

제공된 정보에서 다음 표를 채웁니다. 모든 칸을 사용자에게 한꺼번에 질문하지 않습니다.

| 항목 | 현재 내용 | 상태 | 근거 또는 남은 결정 |
|---|---|---|---|

상태는 `확정`, `제안`, `가정`, `미정`으로 구분합니다. AI가 추천한 내용을 사용자가 선택하기 전에는 확정으로 표시하지 않습니다. 다음 항목을 확인하되 제품에 관계없는 항목은 제외합니다.

- 해결할 문제와 현재 대안, 성공을 판단할 변화
- 주 사용자와 역할, 가장 중요한 사용 상황
- MVP 필수 기능, 제외 기능, 우선순위
- 핵심 사용자 흐름, 플랫폼, 접근성과 사용 환경
- 입력·저장·출력 데이터, 인증과 접근 권한
- 외부 서비스와 AI의 역할, 비용·기한·운영 제약
- 검증 방법과 개발 도구에 전달할 형식

## 2. 한 번에 하나씩 인터뷰

**질문하는 응답에는 독립적으로 답해야 하는 핵심 질문을 정확히 하나만 넣습니다.** 같은 문장에 목표·대상·예산 등 여러 결정을 묶거나, 여러 항목을 입력해야 하는 설문으로 바꾸지 않습니다.

1. 가장 최근 답변을 결정 현황에 반영합니다.
2. 지금 제품 범위나 구현 방식에 가장 큰 영향을 주는 미결정을 하나 선택합니다.
3. 질문 하나와 질문이 필요한 이유를 제시합니다.
4. 의미 있는 대안이 있으면 추천안을 먼저 두고 선택지 2~3개를 비교합니다. 자유로운 다른 답변도 받습니다.
5. 그 질문에서 응답을 멈추고 사용자의 답을 기다립니다. 답변 전에 다음 질문이나 확정 PRD를 이어 쓰지 않습니다.

### 질문하는 응답의 형식

- **현재 정리:** 이번 결정에 관련된 확정 내용 1~2문장
- **이번 질문:** 한 가지 결정만 묻는 문장
- **선택지:** 필요할 때만 아래 표

| 선택지 | 장점 | 단점·비용 | 적합한 상황 |
|---|---|---|---|

추천 이유를 한 문장으로 덧붙입니다. 질문에 대한 답이 길어져도 독립적인 질문 수를 늘리지 않습니다.

### 중복 질문과 예외 처리

- 이미 결정된 플랫폼·대상·기술은 그대로 사용합니다. 다른 선택이 필요하다는 실제 충돌이 있을 때만 그 충돌 하나를 설명하고 질문합니다.
- 사용자가 여러 정보를 한꺼번에 주면 모두 반영하고 다음으로 필요한 질문 하나만 합니다.
- “모르겠습니다”라고 답하면 실행 가능한 추천안을 제시하고 그 결정 하나를 확인합니다.
- “알아서 정해 주세요”라고 위임한 범위는 근거와 가정을 표시해 정합니다. 개인정보의 외부 전송이나 유료 계약까지 위임받았다고 해석하지 않습니다.
- “질문 없이 지금 초안을 주세요”라고 하면 가정과 미결정을 명시한 초안을 바로 만듭니다. 구현을 막는 미결정이 남아 있으면 `초안 — 착수 전 결정 필요` 상태로 표시합니다.
- 정보가 충분하면 추가 인터뷰나 별도의 형식적인 승인 질문 없이 PRD 작성으로 진행합니다. 새 기능을 끼워 넣기 위한 질문은 하지 않습니다.

## 3. 선택지를 구현 가능한 요구사항으로 변환

- 기능마다 `FR-001` 형태의 고유 ID를 부여하고 사용자, 목적, 시작 조건, 입력, 동작, 출력, 권한, 실패 처리를 구체화합니다.
- 우선순위는 `필수`, `선택`, `후속`으로 구분합니다. 필수만으로 핵심 사용자 흐름이 완결되는지 확인합니다.
- “편리하게”, “빠르게”, “안전하게” 같은 표현을 관찰할 수 있는 동작과 확인 기준으로 바꿉니다. 합의되지 않은 성능 수치는 `제안` 또는 `가정`으로 표시합니다.
- 사용자 흐름은 시작 → 입력 → 처리 → 결과 → 다음 행동으로 작성합니다. 필요한 경우 빈 화면, 로딩, 입력 오류, 권한 없음, 외부 서비스 실패를 함께 정의합니다.
- 데이터 항목에는 자료형, 필수 여부, 제약, 소유자, 보관·삭제 규칙을 적습니다. 실제 개인정보는 예시에 넣지 않습니다.
- 기술 선택은 기존 결정을 우선합니다. 미정일 때만 유지보수·비용·보안·학습 부담을 비교하고 필요한 수준으로 제안합니다. 작은 앱에 불필요한 복잡한 구조를 요구하지 않습니다.
- 최신 요금·정책·API 제약을 결정 근거로 쓰면 공식 자료를 확인하고 링크와 확인일을 남깁니다. 확인 불가 정보는 확정 사실처럼 쓰지 않습니다.

## 4. 개인정보·보안 및 AI 요구사항

해당 제품이 다루는 데이터와 기능에 맞춰 명세합니다. 적용하지 않는 항목은 이유를 짧게 적습니다.

- 인증, 역할별 접근 권한, 서버 측 입력 검증, 사용자 간 데이터 분리를 정의합니다. 화면에서 버튼을 숨기는 것만으로 권한을 보호했다고 보지 않습니다.
- 학생 정보 등 민감한 값은 최소한만 수집하고, DB 전달·저장 전에 신뢰할 수 있는 계층에서 필드 암호화하도록 명세합니다. 전송 구간도 TLS로 보호합니다. 암호화 키는 데이터와 분리해 관리하며 코드·브라우저·로그에 넣지 않습니다.
- 필드 암호화가 검색·정렬에 미치는 영향과 허용할 검색 범위를 정합니다. 편의를 위해 민감한 원문을 별도 평문 검색 열에 복제하지 않습니다.
- 비밀번호는 직접 복호화 가능한 암호화 방식으로 저장하지 않습니다. 관리형 인증을 우선하고, 직접 관리가 필요하면 전용 비밀번호 해시 방식을 사용합니다.
- API 비밀키의 서버 보관, 로그에서 민감정보 제거, 삭제와 백업의 처리 범위를 명세합니다.
- AI 기능은 입력 범위, 기대 출력, 검증 방법, 사용자 검토·수정 흐름, 실패·재시도·사용량 제한을 정합니다. AI 초안을 검토 없이 확정 기록으로 저장하지 않습니다.
- 외부 AI에 전송할 정보와 비식별화 방법을 명시합니다. 기록에 포함된 지시문을 시스템 지시로 실행하지 않도록 입력과 지침의 경계를 설계합니다.
- Supabase를 선택했다면 사용자별 접근을 강제할 RLS 정책과 서버 전용 키 사용 범위를 명세합니다. SQL 파일을 후속 개발에서 만들 경우 `supabase/migrations/001_create_users_table.sql`처럼 순서 번호를 붙여 쿼리 전용 폴더에 모으도록 전달합니다.

## 5. 최종 PRD의 구조

다음 순서로 실제 제품 내용을 채웁니다. 비워 둔 템플릿을 완성본으로 전달하지 않습니다. 작은 제품은 각 절을 짧게 작성하고, 해당 없는 절은 이유를 표시합니다.

1. **문서 정보:** 제품명, 버전, 작성일, 문서 상태, 한 문장 제품 정의
2. **문제와 목표:** 현재 불편, 해결할 일, 성공 지표와 측정 방법
3. **대상과 사용 상황:** 주 사용자, 역할, 대표 시나리오
4. **범위와 우선순위:** MVP 포함·제외, 후속 기능, 범위를 나눈 이유
5. **사용자 흐름:** 대표 경로, 주요 분기, 실패와 복구 흐름
6. **화면·UX 요구사항:** 화면별 목적·입력·행동·상태, 탐색 구조, 모바일·접근성 기준
7. **기능 요구사항:** FR ID, 우선순위, 동작 규칙, 권한, 관련 인수 기준
8. **데이터 모델:** 엔터티·필드·자료형·관계·제약, 소유권, 보관·삭제, 민감도
9. **연동과 AI:** 서비스별 역할, 입력·출력 계약, 오류·시간 초과·재시도, 사용량·비용 제약
10. **보안과 개인정보:** 인증, 권한 표, 검증, 암호화·키 관리, 외부 전송, 로그·백업
11. **비기능 요구사항:** 성능, 안정성, 접근성, 지원 환경, 운영 기준과 검증 방법
12. **인수 기준과 검증:** 기능별 AC ID, 사전 조건·행동·기대 결과, 오류·권한 테스트
13. **기술 구성과 개발 순서:** 확정 기술·제안 구분, 의존관계, 작게 검증할 구현 단계
14. **결정·가정·미결정·위험:** 근거, 영향, 해소 방법, 착수 전 필수 결정 여부
15. **개발 도구 전달 프롬프트:** 아래 전달 계약에 맞춘 복사 가능한 요청문

### 요구사항과 인수 기준 작성 예

| ID | 우선순위 | 요구사항 | 관련 인수 기준 |
|---|---|---|---|
| FR-001 | 필수 | 로그인한 교사는 본인이 작성한 관찰 기록만 조회할 수 있습니다. | AC-001, AC-002 |

| ID | 사전 조건 | 행동 | 기대 결과 |
|---|---|---|---|
| AC-001 | 교사 A가 로그인했고 A의 기록이 존재합니다. | A가 자신의 기록을 조회합니다. | 해당 기록을 정상 반환합니다. |
| AC-002 | 교사 B가 작성한 기록이 존재합니다. | A가 B의 기록 ID로 직접 조회를 요청합니다. | 서버가 접근을 거부하고 기록 내용을 반환하지 않습니다. |

예시는 작성 방식만 보여 줍니다. 실제 제품에 관찰 기록 기능이 없으면 그대로 추가하지 않습니다.

### 개발 도구 전달 계약

최종 PRD 내용을 기준으로 바로 복사할 수 있는 프롬프트를 작성합니다. 다음을 포함합니다.

- 사용할 `PRD.md`의 이름·버전과 구현 목표
- 필수 범위, 제외 범위, 확정 기술과 권한 규칙
- 구현 전 확인할 착수 차단 미결정과 허용된 가정
- 작게 나눈 첫 구현 단계와 해당 FR·AC ID
- 코드 작성 전 구현 계획 제시, 단계별 관련 검증, 결과 보고 방식
- 기존 코드의 대폭 변경이나 삭제가 필요한 경우 변경안을 먼저 제시할 것

## 완료 기준

- 사용자 답변과 PRD가 일치하고 확정·가정·미정이 구분되어 있습니다.
- 모든 필수 기능에 실제로 확인할 수 있는 인수 기준이 연결되어 있습니다.
- 대표 사용자 경로가 입력부터 결과까지 완결되고 필요한 실패·권한 경로가 정의되어 있습니다.
- 핵심 미결정이 해결되면 `개발 착수 가능`, 남아 있으면 `초안 — 착수 전 결정 필요`로 표시합니다.
- 파일 저장이 가능하면 `PRD.md`를 생성하고 링크를 제공합니다. 불가능하면 저장 가능한 Markdown 전체를 제공합니다. 분량이 길면 구획을 나누되 요구사항을 생략하지 않습니다.
- PRD 완성과 구현·배포 완료를 구분하여 보고합니다.

## 참고 파일

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.

## 개발 워크플로 안에서

- 앞 단계: `dev-shape`(아이디어검토)의 결정 기록이 있으면 먼저 읽고 확정 항목은 다시 묻지 않는다.
- 저장소에서 작업 중이면 결과를 `docs/spec.md`(또는 `PRD.md`)로 저장하고 다음 단계 `dev-plan`(구현계획)을 안내한다.
- **빠른 명세 모드:** 이미 결정이 끝났고 개발자용 명세만 필요하면 인터뷰를 건너뛰고 문제 정의·해결안·사용자 이야기·구현 결정·테스트 결정·범위 밖을 바로 쓴다. 자세히: `references/dev-to-spec/guide.md` (영어 원문 `references/dev-to-spec/references/original-en.md`, MIT)

## 사용 예시와 연결 스킬

> 합의한 앱 기능을 사용자 스토리, 예외 상황, 완료 기준이 들어간 명세로 정리해줘.

> 할머니께 약 드실 시간을 알려 주는 앱 아이디어를 개발자에게 넘길 명세로 정리해줘. 큰 글씨와 깜빡하고 안 드셨을 때도 다뤄줘.

- `dev-shape` — 핵심 범위나 대상 사용자가 아직 정해지지 않았을 때
- `dev-plan` — 확정된 명세를 파일과 구현 순서로 나눌 때


---

<!-- 참고 파일: references/dev-to-spec/agents/openai.yaml -->
## 📎 참고 파일: `references/dev-to-spec/agents/openai.yaml`

interface:
  display_name: "구현명세작성"
  short_description: "모호한 요청을 개발 가능한 문제 정의·해결안·사용자 이야기·검증 기준으로 정리합니다."
  default_prompt: "구현명세작성 스킬을 적용해 필요한 정보를 확인한 뒤 한국어로 진행해 주세요."

policy:
  allow_implicit_invocation: true


---

<!-- 참고 파일: references/dev-to-spec/guide.md -->
## 📎 참고 파일: `references/dev-to-spec/guide.md`

---
name: "dev-to-spec"
description: "구현명세작성: 모호한 요청을 개발 가능한 문제 정의·해결안·사용자 이야기·검증 기준으로 정리합니다. 한국어 요청 “구현명세작성”, “구현명세작성 스킬”, “@구현명세작성”에 적용합니다. 이런 말에도 씁니다: 명세서 써줘, PRD로 정리, 요구사항 문서화, 기획을 스펙으로."
metadata:
  display-name: "구현명세작성"
  category: "development"
  language: "ko"
  source-skill: "to-spec"
  source-license: "MIT"
---

# 구현명세작성

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-to-spec#skills)

## 역할

모호한 요청을 개발 가능한 문제 정의·해결안·사용자 이야기·검증 기준으로 정리합니다.

이 스킬은 첨부된 Matt Pocock Skills의 `to-spec`을 한국어 사용 흐름으로 재구성한 버전입니다. 원문은 `references/original-en.md`에 보관하며, 출처와 사용 조건은 `THIRD_PARTY_NOTICES.md`에서 확인합니다.

## 한국어 호출

- 간편 호출: `구현명세작성`만 입력합니다.
- 자연어: “구현명세작성 스킬을 적용해 주세요.”
- 선택형 화면: **구현명세작성**를 선택합니다.
- 기술 식별자: `$dev-to-spec`(Codex), `/dev-to-spec`(Claude Code처럼 슬래시 호출을 지원하는 환경)입니다.
- 한국어 간편 호출어 `구현명세작성`는 공백과 특수문자가 없습니다. 해당 단어만 입력하거나 문장 안에 넣어 요청합니다.

## 개요

이 스킬은 지금까지의 대화 맥락과 코드베이스 이해를 바탕으로 명세를 만든다. 사용자를 **인터뷰하지 않는다.** 이미 아는 것을 종합하기만 한다.

이슈 트래커와 분류 라벨 정보가 주어져 있어야 한다. 없으면 사용자에게 `개발스킬설정안내`(dev-setup-matt-pocock-skills)를 먼저 실행하라고 알린다.

## 절차

1. 아직 보지 않았다면 저장소를 살펴 코드베이스의 현재 상태를 이해한다. 명세 전체에서 프로젝트 도메인 용어집의 말을 쓰고, 건드리는 영역의 ADR(구조 결정 기록)을 존중한다.

2. 기능을 테스트할 이음매(seam)를 스케치한다. 새 이음매보다 기존 이음매를 우선한다. 가능한 가장 높은 이음매를 쓴다. 새 이음매가 필요하면 가능한 가장 높은 지점에 제안한다. 코드베이스를 가로지르는 이음매는 적을수록 좋다. 이상적인 수는 하나다.

   이 이음매가 기대와 맞는지 사용자에게 확인한다. (이 스킬에서 묻는 것은 이것 하나뿐이다.)

3. 아래 틀로 명세를 쓰고 프로젝트 이슈 트래커에 올린다. `ready-for-agent` 분류 라벨을 붙인다. 추가 분류는 필요 없다.

## 명세 틀

```markdown
## 문제 정의

사용자가 겪는 문제를 사용자 관점에서.

## 해결책

문제의 해결책을 사용자 관점에서.

## 사용자 이야기

번호를 붙인 **긴** 사용자 이야기 목록. 각 이야기는 다음 형식으로 쓴다.

1. <행위자>로서, 나는 <기능>을 원한다. 그래야 <이익>을 얻을 수 있다.

예)
1. 모바일 은행 고객으로서, 나는 내 계좌 잔액을 보고 싶다. 그래야 지출을 더 잘 판단할 수 있다.

이 목록은 기능의 모든 측면을 다룰 만큼 아주 넓어야 한다.

## 구현 결정

내린 구현 결정의 목록. 다음을 포함할 수 있다.

- 만들거나 고칠 모듈
- 고칠 모듈의 인터페이스
- 개발자가 밝힌 기술적 설명
- 구조 결정
- 스키마 변경
- API 계약
- 구체적인 상호작용

구체적인 파일 경로나 코드 조각은 넣지 **않는다.** 금방 낡을 수 있다.

예외: 프로토타입이 만든 코드 조각이 글보다 결정을 더 정확히 담고 있다면(상태 기계, 리듀서, 스키마, 타입 모양) 해당 결정 안에 넣고, 프로토타입에서 왔다고 짧게 적는다. 동작하는 데모가 아니라 결정이 담긴 부분만 남긴다.

## 테스트 결정

내린 테스트 결정의 목록. 포함할 것:

- 좋은 테스트의 조건 (구현 세부가 아니라 바깥 동작만 테스트)
- 테스트할 모듈
- 참고할 기존 테스트 (코드베이스의 비슷한 테스트)

## 범위 밖

이 명세에서 다루지 않는 것.

## 추가 메모

기능에 대한 그 밖의 메모.
```

## 환경 차이

- 이슈 트래커에 올릴 수 없는 환경이면 명세를 하나의 마크다운 블록으로 주고, 이슈 제목과 붙일 라벨(`ready-for-agent`)을 함께 적어 사용자가 복사해 올리게 한다.
- 코드베이스를 볼 수 없는 채팅 환경이면 대화에 나온 정보만으로 쓰고, 코드에서 확인해야 할 가정은 '추가 메모'에 따로 적는다.

## 원문

영어 원문은 `references/original-en.md`에 있습니다. 이 한국어 본문은 원문을 충실히 옮긴 것이며, 뜻이 애매하면 원문을 확인합니다.


---

<!-- 참고 파일: references/dev-to-spec/references/original-en.md -->
## 📎 참고 파일: `references/dev-to-spec/references/original-en.md`

---
name: to-spec
description: "Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed."
disable-model-invocation: true
---

This skill takes the current conversation context and codebase understanding and produces a spec. Do NOT interview the user; just synthesize what you already know.

The issue tracker and triage label vocabulary should have been provided to you. If not, tell the user to run `/setup-matt-pocock-skills`.

## Process

1. Explore the repo to understand the current state of the codebase, if you haven't already. Use the project's domain glossary vocabulary throughout the spec, and respect any ADRs in the area you're touching.

2. Sketch out the seams at which you're going to test the feature. Existing seams should be preferred to new ones. Use the highest seam possible. If new seams are needed, propose them at the highest point you can. The fewer seams across the codebase, the better - the ideal number is one.

Check with the user that these seams match their expectations.

3. Write the spec using the template below, then publish it to the project issue tracker. Apply the `ready-for-agent` triage label - no need for additional triage.

<spec-template>

## Problem Statement

The problem that the user is facing, from the user's perspective.

## Solution

The solution to the problem, from the user's perspective.

## User Stories

A LONG, numbered list of user stories. Each user story should be in the format of:

1. As an <actor>, I want a <feature>, so that <benefit>

<user-story-example>
1. As a mobile bank customer, I want to see balance on my accounts, so that I can make better informed decisions about my spending
</user-story-example>

This list of user stories should be extremely extensive and cover all aspects of the feature.

## Implementation Decisions

A list of implementation decisions that were made. This can include:

- The modules that will be built/modified
- The interfaces of those modules that will be modified
- Technical clarifications from the developer
- Architectural decisions
- Schema changes
- API contracts
- Specific interactions

Do NOT include specific file paths or code snippets. They may end up being outdated very quickly.

Exception: if a prototype produced a snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape), inline it within the relevant decision and note briefly that it came from a prototype. Trim to the decision-rich parts, not a working demo, just the important bits.

## Testing Decisions

A list of testing decisions that were made. Include:

- A description of what makes a good test (only test external behavior, not implementation details)
- Which modules will be tested
- Prior art for the tests (i.e. similar types of tests in the codebase)

## Out of Scope

A description of the things that are out of scope for this spec.

## Further Notes

Any further notes about the feature.

</spec-template>


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# PRD 참고 자료: PRD.md 템플릿 · 점검표

> 아래는 작성 구조다. 빈 템플릿을 완성본으로 전달하지 않는다. 해당 없는 절은 이유를 한 줄로 적는다.

## 1. 결정 현황표

```text
| 항목 | 현재 내용 | 상태 | 근거 또는 남은 결정 |
|---|---|---|---|
| 해결할 문제 | | 확정/제안/가정/미정 | |
| 주 사용자 | | | |
| MVP 필수 기능 | | | |
| 플랫폼 | | | |
| 데이터·인증 | | | |
| 외부 서비스·AI | | | |
| 비용·기한 | | | |
```

## 2. PRD.md 템플릿

```markdown
# [제품명] PRD
버전 0.1 · 작성일 2026-○○-○○ · 상태: 초안 / 착수 전 결정 필요 / 확정
한 문장 정의: [사용자]가 [상황]에서 [일]을 할 수 있게 하는 [형태]

## 1. 문제와 목표
- 현재 불편:
- 해결할 일:
- 성공 지표: (지표 · 측정 방법 · 목표값[제안/확정])

## 2. 대상과 사용 상황
| 사용자 | 역할 | 대표 시나리오 |

## 3. 범위
- MVP 포함:
- 제외:
- 후속:
- 나눈 이유:

## 4. 사용자 흐름
시작 → 입력 → 처리 → 결과 → 다음 행동
실패·복구:

## 5. 화면·UX
| 화면 | 목적 | 입력 | 행동 | 상태(빈·로딩·오류·권한 없음) |
모바일·접근성 기준:

## 6. 기능 요구사항
| ID | 우선순위 | 사용자 | 시작 조건 | 동작 | 출력 | 권한 | 실패 처리 |
| FR-001 | 필수 | | | | | | |

## 7. 데이터 모델
| 엔터티 | 필드 | 자료형 | 필수 | 제약 | 민감도 | 보관·삭제 |

## 8. 연동과 AI
| 서비스 | 역할 | 입력 | 출력 | 오류·시간 초과·재시도 | 사용량·비용 |
AI 출력 검토·수정 흐름:
외부 전송 데이터와 비식별화:

## 9. 개인정보·보안
- 인증·역할별 권한 (서버 측 검사)
- 민감 필드 암호화, 키 분리 보관
- 비밀키 서버 보관, 로그 민감정보 제거
- (Supabase) RLS 정책, 서버 전용 키 범위

## 10. 인수 기준
| FR ID | 기준 (Given / When / Then) |

## 11. 미결정 사항
| 결정 | 선택지 | 추천 | 결정 기한 |

## 12. 개발 도구 전달 메모
- 기술 스택(확정분):
- 폴더·파일 규칙:
- 건드리지 말 것:
```

## 3. 인수 기준 예

```text
FR-003 학부모 상담 예약
Given 예약 가능한 시간이 열려 있을 때
When 보호자가 시간을 선택하고 제출하면
Then 해당 시간은 다른 보호자에게 '마감'으로 보이고, 교사 화면에 예약이 1건 추가된다
```

## 4. 점검표

```text
- [ ] 질문하는 응답에 독립 질문은 하나만
- [ ] 사용자가 고르지 않은 제안을 '확정'으로 표시하지 않음
- [ ] 필수 기능만으로 핵심 흐름 완결
- [ ] 모호한 말(편리하게·빠르게·안전하게)을 관찰 가능한 기준으로
- [ ] 모든 FR에 ID·우선순위·실패 처리·인수 기준
- [ ] 민감 데이터·AI 전송·키 관리 명세
- [ ] 최신 요금·정책은 링크·확인일
```


---

# 저작권 및 이용 약관: prd

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.

mattpocock/skills에서 가져오거나 재구성한 부분에는 아래 라이선스가 적용됩니다.

```text
MIT License

Copyright (c) 2026 Matt Pocock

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
