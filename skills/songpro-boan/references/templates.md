# 보안 스킬 참고 자료: 템플릿 · 점검표 · 예시

## 1. 보안 점검 보고서 템플릿

```text
# 보안 점검 결과: [앱 이름] (점검일 2026. ○. ○.)

## 1. 보안 요약
판정: 배포 가능 / 수정 후 배포 / 배포 중지 권고
한 줄 요약: [가장 큰 위험 1개와 조치]
데이터 흐름: [입력] → [저장: ○○] → [처리: ○○ API] → [표시: ○○]

## 2. 위험도 표
| 위험도 | 항목 | 근거 위치 | 영향 | 수정 방법 |
|---|---|---|---|---|
| 🔴 | | 파일명:줄 / 설정 화면 | | |
| 🟡 | | | | |
| ⚪ | | | | |
미점검: [보지 못한 파일·설정]

## 3. 🔴 항목 수정 코드·설정
(항목별 수정 전 → 수정 후)

## 4. 개인정보 점검
| 수집 항목 | 저장 위치 | 화면 표시 | 보관 기간 | 개선 |
|---|---|---|---|---|

## 5. 배포 전 체크리스트
- [ ] ...
```

## 2. 배포 전 체크리스트 (복사용)

```text
[키·비밀값]
- [ ] VITE_ / NEXT_PUBLIC_ 변수에 비밀키 없음 (빌드 결과 JS에서 키 문자열 검색해 확인)
- [ ] .env 가 .gitignore 에 있음, 커밋 이력에 키 없음
- [ ] LLM API 키는 서버리스 함수에서만 사용
[데이터 저장소]
- [ ] Firestore/Storage 규칙에 `if true` 없음, 로그인 사용자 본인 데이터만 접근
- [ ] Supabase 모든 테이블 RLS 활성화, service_role 키 프론트 미사용
- [ ] Apps Script 웹앱 액세스 범위 확인 (모든 사용자 → 필요 시 도메인 제한)
[권한·입력]
- [ ] 관리자 기능은 서버·규칙에서 권한 검사 (버튼 숨김만으로 막지 않음)
- [ ] 입력 길이·형식 제한, 파일 업로드 형식·크기 제한
- [ ] LLM 호출에 사용자별·일별 호출 한도
[개인정보]
- [ ] 화면 목록에 실명 대신 번호·가명
- [ ] localStorage 에 학생 이름·성적 저장 안 함
- [ ] 외부 AI API로 보내기 전 실명·식별정보 제거
- [ ] 보관 기간과 삭제 방법 정함
[운영]
- [ ] 오류 메시지에 스택·쿼리·개인정보 미노출
- [ ] API 사용량 알림(예산 알림) 설정
```

## 3. 자주 쓰는 수정 패턴

### 3-1. 프론트에 있던 Gemini 키를 서버리스 함수로 옮기기 (Vercel 예시)

```js
// api/gemini.js  — 서버에서만 실행, 키는 Vercel 환경변수 GEMINI_API_KEY (VITE_ 접두어 금지)
export default async function handler(req, res) {
  if (req.method !== "POST") return res.status(405).end();
  const { prompt } = req.body ?? {};
  if (typeof prompt !== "string" || prompt.length > 2000) return res.status(400).json({ error: "입력 확인" });
  const r = await fetch(
    "https://generativelanguage.googleapis.com/v1beta/models/MODEL_NAME:generateContent",
    { method: "POST",
      headers: { "Content-Type": "application/json", "x-goog-api-key": process.env.GEMINI_API_KEY },
      body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }] }) });
  if (!r.ok) return res.status(502).json({ error: "AI 응답 실패" }); // 내부 오류 내용은 숨김
  res.json(await r.json());
}
```
프론트는 `fetch("/api/gemini", { method: "POST", ... })` 만 호출한다. `MODEL_NAME`은 사용 중인 모델명으로 바꾼다.

### 3-2. Firestore 규칙: 테스트 모드 → 본인 데이터만

```text
// 수정 전 (누구나 전체 읽기·쓰기)
match /{document=**} { allow read, write: if true; }

// 수정 후 (교사 본인 문서만)
match /teachers/{uid}/{document=**} {
  allow read, write: if request.auth != null && request.auth.uid == uid;
}
```

### 3-3. 키가 이미 노출됐을 때 순서

```text
즉시 할 일
1. 해당 서비스 콘솔에서 키 폐기 → 새 키 발급
2. 지난 사용량·청구 내역 확인 (이상 호출 여부)
3. 새 키는 서버 환경변수에만 저장, 코드 수정 후 재배포
4. 이력에서 지우는 작업은 그다음 (지워도 이미 복제됐을 수 있으므로 폐기가 먼저)
```

## 4. 예시

**입력**: "Vite + React로 만든 학급 알림장 앱이에요. Gemini로 알림장 문장 다듬고, Firebase에 학생 이름이랑 메모 저장해요. Vercel 배포 예정."

**출력 요약**

```text
판정: 수정 후 배포 (🔴 2건, 🟡 2건)
데이터 흐름: 교사 입력 → Firestore(students) → Gemini API(브라우저 직접 호출) → 화면

| 위험도 | 항목 | 근거 위치 | 영향 | 수정 방법 |
| 🔴 | Gemini 키 브라우저 노출 | src/ai.js:3 VITE_GEMINI_KEY | 키 도용·과금 | api/gemini.js 서버리스로 이동 (3-1) |
| 🔴 | Firestore 테스트 모드 | firestore.rules:5 if true | 학생 메모 전체 공개 | 본인 데이터 규칙 (3-2) |
| 🟡 | 학생 실명을 Gemini로 전송 | src/ai.js:12 | 외부 전송 | 전송 전 이름 → "학생" 치환 |
| 🟡 | 호출 한도 없음 | api 없음 | 과금 폭탄 | 교사별 일 50회 제한 |
미점검: Vercel 환경변수 화면, Firebase Auth 설정
```
