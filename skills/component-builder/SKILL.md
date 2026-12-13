---
name: component-builder
description: "프론트엔드 컴포넌트(버튼·카드·모달·폼·표·탭·사이드바·단계형 마법사)를 만들거나 중복 UI를 공통 컴포넌트로 분리·정리한다. '버튼 통일해줘', '모달 만들어줘', '카드 컴포넌트로 빼줘', '입력 폼 만들어줘', '화면마다 디자인이 달라', '단계별 안내 화면(마법사) 설계' 요청이면 호출어가 없어도 이 스킬을 쓴다. 페이지 전체 디자인과 랜딩페이지는 songpro-landing. Use when creating or standardizing reusable frontend components. 호출어: 컴포넌트, 절차안내."
---

# 컴포넌트 빌더 스킬

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=component-builder#skills)

## 목적
기존 프로젝트의 규칙에 맞는, 접근성 있고 재사용 가능한 컴포넌트를 **최소 변경으로** 만든다.

## 코딩 전 확인
1. **프레임워크·스타일 방식**: `package.json`, 기존 파일 확장자로 판단한다 (React/Vite, Next.js, Vue, 순수 HTML / Tailwind, CSS Modules, shadcn/ui 등). TypeScript 여부도 기존 코드를 따른다.
2. **기존 컴포넌트 검색**: 같은 역할의 Button·Card·Modal·Input이 있으면 새로 만들지 않고 확장한다.
   ```bash
   grep -rIl --include=*.{tsx,jsx,vue} -E "function (Button|Modal|Card)|const (Button|Modal|Card)" src
   ```
3. **경계 정하기**: 데이터 불러오기·비즈니스 로직은 바깥에 두고, 컴포넌트는 props로 받은 것을 그린다.

## 품질 기준
| 항목 | 기준 |
|---|---|
| Props | 이름이 역할을 설명, 필수/선택 구분, 안전한 기본값 |
| 상태 | 필요한 경우 loading · empty · error · disabled 상태 제공 |
| 시맨틱 | 클릭 요소는 `<button>`/`<a>`, `div onClick` 금지 |
| 폼 | 모든 입력에 `<label>` 연결, 오류 메시지는 `aria-describedby`로 연결 |
| 키보드 | Tab 이동 가능, 포커스 표시 유지(`outline: none` 단독 금지) |
| 모달 | 열릴 때 포커스 이동, Esc 닫기, 닫힌 뒤 원래 위치로 포커스 복귀, `role="dialog"` + `aria-modal` |
| 동적 알림 | 저장 완료·오류는 `aria-live="polite"` |
| 대비·크기 | 본문 텍스트 대비 4.5:1 이상, 터치 대상 약 44px 이상 |
| 한국어 UI | 긴 한글 문장이 단어 중간에서 끊기지 않게 `word-break: keep-all` 고려 |
| 반응형 | 모바일 폭(약 360px)에서 넘치지 않음 |
| 데이터 | 비밀키·실제 사용자 데이터 하드코딩 금지 |

## 기본 구조 예 (React + TypeScript 프로젝트일 때)
```tsx
type SectionCardProps = {
  title: string;
  description?: string;
  children?: React.ReactNode;
};

export function SectionCard({ title, description, children }: SectionCardProps) {
  return (
    <section aria-labelledby={`${title}-heading`}>
      <h2 id={`${title}-heading`}>{title}</h2>
      {description ? <p>{description}</p> : null}
      {children}
    </section>
  );
}
```
JavaScript 프로젝트면 타입을 빼고 같은 구조로 쓴다.

## 리팩터링 규칙
- 중복 UI를 공통화할 때 **먼저 1~2곳만 교체**해 동작을 확인한 뒤 나머지를 바꾼다.
- 파일 대이동, 폴더 구조 변경은 사용자가 요청할 때만 한다.
- 기존 import 경로를 가능한 유지한다. 바꿨다면 바뀐 파일 목록을 적는다.

## 출력 형식
```text
1. 무엇을 만들었나 (1~2문장) + 파일 경로
2. 전체 코드 (파일별 코드블록)
3. 사용 예시
4. 바뀐 기존 파일 목록 (리팩터링 시)
5. 확인 방법: 화면에서 눌러 볼 것 3가지 (키보드·모바일 폭 포함)
```

## 공통 응답 원칙
- 사용자가 다른 언어를 요청하지 않으면 설명은 한국어로, 코드 식별자는 영어로 쓴다.
- 비개발자도 이해할 수 있게 전문 용어는 처음 나올 때 짧게 풀어 쓴다.

## 참고 파일

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.

## 단계형 안내(마법사) 설계

회원가입·신청·설정처럼 단계가 많은 절차는 한 화면에 다 넣지 않고 질문형 단계로 나눈다: 단계마다 한 가지 결정, 진행 표시, 이전으로 돌아가기, 입력 보존, 마지막에 요약 확인. 자세히: `references/dev-wizard/guide.md` (MIT)

## 사용 예시와 연결 스킬

> 폼마다 다른 오류 표시를 공통 컴포넌트로 만들고 키보드 동작도 확인해줘.

> 레시피 사이트 여러 화면에 쓰는 '재료 체크 카드'를 컴포넌트 하나로 만들어줘. 휴대폰에서 엄지로 누르기 쉽게.

- `ui-ux-design` — 공통 컴포넌트의 상태와 디자인 규칙을 먼저 잡을 때
- `dev-review` — 키보드와 화면 상태의 회귀를 확인할 때
