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
