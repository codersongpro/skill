# 외부 저작물 고지 (Third-Party Notices)

아래 자료는 외부 오픈소스에서 가져왔거나 한국어로 번역·재구성했습니다.
해당 부분에는 표에 적힌 **원 저작물의 라이선스**가 적용됩니다. 각 배포본에는 원 저작자의 표시와 라이선스 원문을 함께 넣었습니다.

라이선스 원문은 [licenses/](licenses) 폴더에 있습니다.

| 스킬 | 원 저작물 | 저작권자 | 라이선스 원문 |
|---|---|---|---|
| 이전 `sp-*` 스킬과 이를 통합한 개발 스킬의 해당 부분 | [obra/superpowers](https://github.com/obra/superpowers) | Copyright (c) 2025 Jesse Vincent | [MIT-superpowers.txt](licenses/MIT-superpowers.txt) |
| Matt Pocock Skills에서 가져온 이전 `dev-*` 스킬과 현재 스킬의 해당 부분 | [mattpocock/skills](https://github.com/mattpocock/skills) | Copyright (c) 2026 Matt Pocock | [MIT-mattpocock-skills.txt](licenses/MIT-mattpocock-skills.txt) |
| `humanize-korean`, `songpro-munche`의 `references/humanize-rules.md` | [epoko77-ai/im-not-ai](https://github.com/epoko77-ai/im-not-ai) v2.3.2 | Copyright (c) 2026 epoko77-ai | [MIT-im-not-ai.txt](licenses/MIT-im-not-ai.txt) |
| `songpro-landing`의 `references/humanize-korean.md` | [epoko77-ai/im-not-ai](https://github.com/epoko77-ai/im-not-ai) v2.3.2 | Copyright (c) 2026 epoko77-ai | [MIT-im-not-ai.txt](licenses/MIT-im-not-ai.txt) |
| `songpro-landing`의 `references/frontend-design.md`, `theme-factory.md`, `themes/` | Anthropic 예제 스킬 (frontend-design, theme-factory) | Anthropic, PBC | [Apache-2.0-anthropic-skills.txt](licenses/Apache-2.0-anthropic-skills.txt) |
| 이전 `karpathy-guidelines`와 이를 통합한 `dev-build`의 해당 부분 | [forrestchang/andrej-karpathy-skills](https://github.com/forrestchang/andrej-karpathy-skills) | forrestchang (원 저장소 README에 MIT 표기) | [MIT-andrej-karpathy-skills.txt](licenses/MIT-andrej-karpathy-skills.txt) |
| `game-anything`의 `references/upstream/` (원본 하위 스킬 36개, 하네스 README, 번들 자산) | [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) 커밋 `3113b38` | Copyright (c) 2026 Game-Anything contributors. 번들 자산(Tone.js, inkjs, KayKit 모델 등)은 각 저작권자 | [MIT-game-anything.txt](licenses/MIT-game-anything.txt), 자산별 고지는 `skills/game-anything/references/upstream/THIRD_PARTY_NOTICES.md` |
| `bro`의 `references/upstream/` (영어 원문 SKILL.md, LICENSE)와 한국어 본문의 지시 | [cursor/plugins](https://github.com/cursor/plugins) `pstack/skills/bro`, 커밋 `c6a1d76` | Copyright (c) 2026 Lauren Tan | [MIT-pstack.txt](licenses/MIT-pstack.txt) |
| `pixelcore`의 `references/upstream/` (영어 원문 본문, 참고 문서, WebGL2 엔진, 스크립트, 갤러리, LICENSE)와 한국어 본문의 요약 | [xikhar/pixelcore](https://github.com/xikhar/pixelcore) ([codersongpro/pixelcore](https://github.com/codersongpro/pixelcore) 포크), 커밋 `d6ed15e` | Copyright (c) 2026 Shikhar | [MIT-pixelcore.txt](licenses/MIT-pixelcore.txt) |
| `impeccable`의 `references/upstream/` (영어 원문 본문, 참고 문서 49개, 런처 스크립트, 에이전트 정의, LICENSE, NOTICE.md)와 한국어 본문·요약 참고 문서 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) v4.13.22, 커밋 `98b3a9d` | Copyright 2025 Paul Bakaus (`ios.md`·`android.md` 원 저작물: ehmo `platform-design-skills`, MIT) | [Apache-2.0-impeccable.txt](licenses/Apache-2.0-impeccable.txt), 제3자 고지는 `skills/impeccable/references/upstream/NOTICE.md` |

홈페이지는 [Pretendard Variable](https://github.com/orioncactus/pretendard/tree/v1.3.9) 글꼴을 웹에서 불러옵니다. 글꼴 저작권은 길형진(Copyright (c) 2021, Kil Hyung-jin)에게 있으며 [SIL Open Font License 1.1](https://github.com/orioncactus/pretendard/blob/v1.3.9/LICENSE)이 적용됩니다.
스킬별 공유 썸네일(`site/og/`)은 저장소에 담은 Pretendard 글꼴(`scripts/fonts/`, 같은 OFL 1.1, 원문 [OFL-Pretendard.txt](scripts/fonts/OFL-Pretendard.txt))로 그립니다.

- 보존한 영어 원문은 통합 스킬의 `references/<옛 ID>/references/original-en.md`에서 볼 수 있습니다. 이전 ID로 받을 수 있는 배포본에도 관련 파일과 라이선스가 들어 있습니다.
- 복원한 보조 문서·예제는 각 스킬의 영어 원문과 일치하는 상위 저장소 커밋에서 가져왔습니다. 해당 스킬에 커밋별 원본과 MIT 라이선스 링크를 기록했습니다.
- 일부 문서의 내부 링크를 현재 폴더에 맞췄습니다.
- 작업 추출 스크립트는 한국어 계획서의 제목도 읽습니다.
- 각 스킬의 단일 파일 번들(`bundles/`)과 zip(`dist/`)에도 해당 고지가 자동으로 포함됩니다.
- 외부 자료를 다시 배포할 때는 해당 라이선스에 따라 저작권 표시, 라이선스 원문, 해당하는 경우 변경 표시와 고지를 유지하세요.
- `songpro-landing`은 [codersongpro/landingpage](https://github.com/codersongpro/landingpage) 저장소에서 가져왔습니다.
  스킬 폴더 안 `references/licenses/`에도 고지가 들어 있습니다.
- `game-anything`은 [HKUDS/Game-Anything](https://github.com/HKUDS/Game-Anything) 커밋 `3113b38`의 `harness/skills/` 전체와 `harness/README.md`, `LICENSE`, `THIRD_PARTY_NOTICES.md`를 원래 폴더 구조대로 담았습니다.
  복사본 밖을 가리키는 상대 링크만 같은 커밋의 GitHub 주소로 바꿨고, 그 밖의 내용은 고치지 않았습니다. 한국어 진입 본문(`SKILL.md`)은 송프로가 새로 썼습니다.
- `bro`는 [cursor/plugins](https://github.com/cursor/plugins) 커밋 `c6a1d76`의 `pstack/skills/bro/SKILL.md`와 `pstack/LICENSE`를 `references/upstream/`에 그대로 담았습니다.
  한국어 본문(`SKILL.md`)은 원문 지시를 옮기고 사용 조건을 덧붙인 수정본입니다. 원문의 `disable-model-invocation`(직접 호출 전용) 설정은 빼고, 설명의 호출 조건으로 대신했습니다.
- `pixelcore`는 [codersongpro/pixelcore](https://github.com/codersongpro/pixelcore) 커밋 `d6ed15e`의 `skills/pixelcore/` 전체와 `LICENSE`를 `references/upstream/`에 고치지 않고 그대로 담았습니다. 원 저장소는 [xikhar/pixelcore](https://github.com/xikhar/pixelcore)입니다.
- `impeccable`은 [pbakaus/impeccable](https://github.com/pbakaus/impeccable) 커밋 `98b3a9d`(v4.13.22)의 `.agents/skills/impeccable/` 전체와 `LICENSE`, `NOTICE.md`를 `references/upstream/`에 고치지 않고 그대로 담았습니다. 한국어 진입 본문(`SKILL.md`)과 요약 참고 문서(`references/platforms.md`, `craft-floor-ko.md`, `commands-ko.md`)는 Claude·Gemini·ChatGPT 모든 환경에서 쓸 수 있도록 송프로가 번역·재구성한 수정본입니다.
