<!-- 스킬 번들: component-builder | 원본: https://github.com/codersongpro/skill/tree/main/skills/component-builder -->
---
name: component-builder
description: "Use when creating, refactoring, extracting, or standardizing frontend components such as buttons, cards, modals, forms, tables, tabs, sidebars, headers, or reusable UI blocks. 프론트엔드 컴포넌트를 만들거나 중복 UI를 공통 컴포넌트로 분리·정리할 때 사용한다. '버튼 통일해줘', '모달 만들어줘', '카드 컴포넌트로 빼줘', '입력 폼 만들어줘', '화면마다 디자인이 달라'처럼 호출어가 없어도 재사용 UI 작업이면 이 스킬을 쓴다. 페이지 전체의 디자인 방향과 랜딩페이지는 songpro-landing(랜딩페이지 제작), 코드 수정 범위 원칙은 karpathy-guidelines를 함께 참고한다."
---

# 컴포넌트 빌더 스킬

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


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# 컴포넌트 빌더 참고 자료: 템플릿 · 점검표 · 예시

## 1. 접근성 있는 모달 (React + TypeScript 예)

```tsx
import { useEffect, useRef } from "react";

type ModalProps = {
  open: boolean;
  title: string;
  onClose: () => void;
  children?: React.ReactNode;
};

export function Modal({ open, title, onClose, children }: ModalProps) {
  const dialogRef = useRef<HTMLDivElement>(null);
  const lastFocused = useRef<HTMLElement | null>(null);

  useEffect(() => {
    if (!open) return;
    lastFocused.current = document.activeElement as HTMLElement;   // 닫힌 뒤 돌아갈 위치
    dialogRef.current?.focus();
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && onClose();
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("keydown", onKey);
      lastFocused.current?.focus();
    };
  }, [open, onClose]);

  if (!open) return null;
  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div
        ref={dialogRef}
        role="dialog"
        aria-modal="true"
        aria-labelledby="modal-title"
        tabIndex={-1}
        className="modal"
        onClick={(e) => e.stopPropagation()}
      >
        <h2 id="modal-title">{title}</h2>
        {children}
        <button type="button" onClick={onClose}>닫기</button>
      </div>
    </div>
  );
}
```
(포커스 가두기가 꼭 필요하면 프로젝트에 이미 있는 라이브러리를 우선 사용)

## 2. 라벨·오류가 연결된 입력

```tsx
type FieldProps = { id: string; label: string; error?: string } & React.InputHTMLAttributes<HTMLInputElement>;

export function TextField({ id, label, error, ...rest }: FieldProps) {
  const errId = `${id}-error`;
  return (
    <div className="field">
      <label htmlFor={id}>{label}</label>
      <input id={id} aria-invalid={!!error} aria-describedby={error ? errId : undefined} {...rest} />
      {error ? <p id={errId} role="alert">{error}</p> : null}
    </div>
  );
}
```

## 3. 공통 CSS 기본값

```css
:focus-visible { outline: 2px solid #2563eb; outline-offset: 2px; }   /* 포커스 표시 유지 */
button, a.button { min-height: 44px; padding: 0 16px; }                /* 터치 대상 */
body { word-break: keep-all; overflow-wrap: anywhere; }                 /* 한국어 줄바꿈 */
.modal { max-width: min(560px, calc(100vw - 32px)); }                   /* 360px 폭 대응 */
```

## 4. 완료 전 점검표

```text
- [ ] 기존 같은 역할 컴포넌트 검색 후 확장 여부 판단
- [ ] 프로젝트 스타일 방식·TS 여부 따름
- [ ] 클릭 요소는 button/a
- [ ] 입력마다 label, 오류는 aria-describedby
- [ ] Tab 이동·포커스 표시, 모달은 Esc·포커스 복귀
- [ ] loading·empty·error·disabled 상태 (필요 시)
- [ ] 360px 폭에서 넘침 없음
- [ ] 비밀키·실데이터 하드코딩 없음
- [ ] 리팩터링은 1~2곳 먼저 교체 후 확인
```

## 5. 확인 방법 (사용자 안내용)

1. 마우스 없이 Tab·Enter·Esc만으로 열기·입력·닫기
2. 브라우저 폭을 360px로 줄여 넘침 확인
3. 빈 값 제출로 오류 문구가 입력칸 아래 표시되는지 확인


---

# 저작권 및 이용 약관: component-builder

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
