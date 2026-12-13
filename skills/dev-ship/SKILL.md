---
name: "dev-ship"
description: "개발마무리: 구현·검토가 끝난 작업을 검증하고 병합 충돌을 해결한 뒤 병합·PR·보관 중 하나로 마무리하고, 다른 사람이나 다음 세션이 이어받을 인수인계 문서를 남긴다. '개발 끝났어', 'PR 올릴까 머지할까', '충돌 났어', 'rebase conflict', '인수인계 문서 써줘', '다음 세션이 이어서 하게' 요청이면 호출어가 없어도 이 스킬을 쓴다. 리뷰 받기 전 정리·코드 검토는 dev-review. 호출어: 개발마무리, 병합충돌해결, 작업인수인계."
metadata:
  display-name: "개발마무리"
  category: "development"
  language: "ko"
  source-skills: "sp-finishing-a-development-branch, dev-resolving-merge-conflicts, dev-handoff"
  source-license: "MIT (THIRD_PARTY_NOTICES.md)"
---

# 개발마무리 (개발 6단계)

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=dev-ship#skills)

## 절차

1. **검증:** 테스트 전체를 실제로 돌린다. 실패가 있으면 마무리하지 않고 `dev-debug`로 돌아간다.
2. **최신화와 충돌:** 기준 브랜치를 가져와 병합한다. 충돌이 나면 아래 "충돌 해결"을 따른다.
3. **선택지 제시:** 아래 셋 중 고르게 한다. 원격에 올리거나 기준 브랜치에 합치는 일은 사용자가 고른 뒤에만 한다.
   - 기준 브랜치에 병합 / PR 만들기 (제목·설명 초안 포함) / 그대로 보관(이유 기록)
4. **정리:** 쓰지 않는 worktree·임시 파일을 정리한다. 브랜치 삭제는 확인 후.
5. **인수인계:** 이어받을 사람이 있으면 `HANDOFF.md`(또는 PR 본문)를 쓴다.

자세히: `references/sp-finishing-a-development-branch/guide.md`

## 충돌 해결

1. 충돌 파일마다 양쪽 변경의 **의도**를 커밋 메시지·PR에서 확인한다.
2. 두 의도를 모두 살리는 결과를 만든다. 한쪽을 버려야 하면 이유를 적고 사용자에게 확인한다.
3. 충돌 표식이 남지 않았는지 검색하고, 빌드·테스트로 확인한다.
4. 히스토리를 다시 쓰는 명령(강제 푸시, 남의 브랜치 rebase)은 하지 않는다.

자세히: `references/dev-resolving-merge-conflicts/guide.md`

## 인수인계 문서

```
# 인수인계 — <작업> (<날짜>)
목표와 현재 상태: …
끝난 것 / 남은 것 (우선순위 순): …
결정과 이유: …
실행·확인 방법: <명령>
주의: 알려진 버그, 건드리면 안 되는 곳, 비밀값 위치(값은 쓰지 않음)
첫 행동: <다음 사람이 가장 먼저 할 한 가지>
```

자세히: `references/dev-handoff/guide.md`. 개발이 아닌 대화·문서 작업의 인계는 `songpro-maengnak`.

## 사용 예시와 연결 스킬

> 검토를 마친 변경의 테스트 상태와 배포 시 주의점을 정리해 PR 설명 초안을 써줘.

> 친구랑 둘이 고친 코드가 충돌했어. 두 사람 의도를 다 살려 합치고 무엇을 바꿨는지 정리해줘.

- `dev-review` — 완료 전에 변경과 테스트 결과를 다시 대조할 때
- `songpro-maengnak` — 다음 세션에 결정 배경과 남은 작업을 넘길 때
