<!-- 스킬 번들: songpro-slide | 원본: https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/SKILL.md -->
---
name: "songpro-slide"
description: "슬라이드제작: 원고·메모, 연수·수업·발표 조건, 기존 슬라이드 캡처를 간결한 슬라이드로 만들 때 사용합니다. 시네마틱·3D 애니메이션·모션그래픽·영상형 발표는 독립 cinematic 스킬로 연결하며, 설치되지 않은 환경은 내장 호환 지침을 적용합니다. 일반 Canva 제작 요청은 canva-create를 씁니다."
---

# 슬라이드제작

송프로판 제작·편집: 송동석 (Songpro) · [공식 출처](https://skill.songpro.app/?skill=songpro-slide#skills)

호출어: `슬라이드제작`, `/슬라이드`. 연수·수업·발표용 슬라이드를 Claude 슬라이드(Slides 아티팩트)로 바로 만듭니다. Canva로 만들어 달라는 요청이면 canva-create(강의원고제작)를 씁니다.

## 0. 모드 선택

| 요청 | 적용 |
|---|---|
| 일반 슬라이드, 강의·수업 자료, PPT | 기본 모드. 아래 1~8절 유지 |
| `시네마틱`, `시네마틱 모드`, 모션그래픽, 영상형 발표, 영화처럼 움직이는 장표, Remotion 발표 | 독립 `cinematic` 스킬 우선. 미설치 시 내장 `references/cinematic.md`를 읽고 적용 |
| Canva로 일반 슬라이드 제작 | canva-create |
| Canva와 시네마틱을 함께 요청 | Canva에 삽입할 장면별 MP4와 정지 프레임을 기준으로 제작 |

독립 [시네마틱](https://skill.songpro.app/?skill=cinematic#skills)이 정식 제작 규격이다. 이 스킬의 기존 시네마틱 호출은 계속 지원하고, 독립 스킬을 사용할 수 없으면 내장 v10 호환 지침과 [플랫폼 안내](https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/references/platforms.md)를 사용한다. 시네마틱은 명시 요청 또는 움직이는 발표자료가 목적일 때만 적용한다. 일반 슬라이드가 기본값이다. `슬라이드제작 시네마틱`, `/슬라이드 시네마틱`으로 바로 호출한다.

**시네마틱의 정의(다른 절의 일반 슬라이드 제작·디자인보다 우선):** 정적 PPT를 만드는 작업이 아니라 **슬라이드 수만큼 실제 움직이는 영화형 3D 모션그래픽 장면을 제작하여 발표 슬라이드를 대체하는 작업**이다. 데이터·숫자·그래프가 시간에 따라 변하고, 실제 3D 메시·카메라·조명으로 공간감을 만든다. **정적 PPT는 완성본이 아니다.** 등장인물·캐릭터를 사용자가 원하지 않으면 넣지 않으며, 기본은 인물 없는 기술·데이터 키노트 스타일이다. 일반 슬라이드의 반복 레이아웃·카드·정지 배경은 시네마틱에 적용하지 않는다. 1~5절의 사실·출처·문체·발표자 노트와 문구 사전 승인 기준을 유지한다. 디자인 및 제작은 `references/cinematic.md`가 우선한다.

**단일 플랫폼 완결 원칙:** 사용자가 선택한 Gemini·Claude·ChatGPT 중 하나에서 기획, 이미지·그래픽 소재, 코드 구현, 실제 렌더, 재생 검증을 모두 수행하는 것이 기본이다. Gemini→Codex 같은 AI 간 이동은 필수 아니다. 현재 플랫폼의 실행 환경과 도구를 먼저 확인한다. 동일 플랫폼에서 가능한 실행 경로를 선택하고, 사용자에게 다른 AI를 열거나 전송하라고 하지 않는다. 렌더링이 제한된 웹 채팅에서는 같은 플랫폼의 인터랙티브 영상형 HTML, 소스·실행 가이드를 대체 제공할 수 있으나 MP4 미제작 및 미검증을 명확히 밝힌다.

**Blender 우선 고품질 시네마틱 에셋 원칙:** 3D 시네마틱은 Blender를 우선 사용한다. 실제 설치·CLI 버전·테스트 렌더를 확인하고, Blender Python으로 세부 메시·PBR 재질·라이팅·애니메이션을 제작한다. 도형을 단순히 입체화하는 데서 멈추지 않는다. 주제와 메시지에 맞는 장면별 핵심 에셋을 생성·모델링하거나 적법하게 확보하고, 형태·디테일·재질·조명·그림자·반사·공간감을 실제 렌더로 검증한다. 배경도 전경·중경·원경을 갖춘 동적 3D 환경을 원칙으로 제작한다. 바다의 파도·윤슬, 하늘·구름, 안개·빛·입자, 도시·스튜디오 등은 메시·재질·조명·시차를 실제로 움직이고 핵심 정보의 가독성을 지킨다. 정지 플레이트 확대·이동만으로 동적 3D 환경을 구현했다고 하지 않는다. 구도가 변경되면 카메라와 환경의 구도·조명·앵커도 함께 재설계하고 해당 장면을 재렌더한다. 기존 완성 프레임의 이동·반전·블러로 배경을 채우지 않는다. 주제에 맞는 배경을 다양화하고, 디자인 스킬과 `songpro-munche` 문체 스킬을 함께 적용한다. 6장 이상은 내용의 밀도에 따라 분량을 늘리는 목차 승인을 받고 진행한다. 대표 장면의 초반·중반·최종 프레임을 먼저 렌더하여 시각 품질과 모션을 검증한 뒤 나머지 장면을 일괄 출력한다. 고품질 에셋 제작·카메라·장면 전환의 세부 규격은 `references/cinematic.md`, 대량 렌더·부분 수정·현장 발표·검수는 `references/cinematic-production.md`를 따른다.
실제 서비스는 승인 후 홈·대표 기능의 진짜 화면을 순환 배치하고, 사용자 요청에 따라 반복 오프닝 음악·장면별 차별화한 구성·문구 위계·독자적인 3D 모델과, 유머 스팅을 기본적으로 배제한 음향·독립 반복 BGM·Q&A 대기 화면을 설계한다. 공개 배포 시 최종 영상, 플레이어·포스터만 배포하고 웹 재생을 확인한다.

## 1. 입력 확인

세 가지 입력을 받습니다. 섞여 들어와도 됩니다.

| 입력 | 처리 |
|---|---|
| 원고·메모 | 내용은 그대로 두고 장 단위로 쪼갬. 사실과 수치는 바꾸지 않음 |
| 주제와 연수 조건 | 대상, 시간, 장수, 실습 여부를 뽑아내고 목차부터 짬 |
| 기존 슬라이드 캡처 | 화면 글자를 옮겨 적고 문체와 사실을 점검한 뒤 다시 만듦 |

대상과 분량이 빠져 결과가 크게 달라질 때만 묻고, 한 번에 3개 이하로 묻습니다. 나머지는 가정을 한 줄로 밝히고 진행합니다.

### 주제 분석과 디자인 스킬 활용 (기본·시네마틱 공통)

목차나 샷 리스트를 짜기 전에 발표 주제, 청중, 목적을 분석하고 청중이 기억할 메시지를 한 문장으로 정합니다. 그 메시지를 전달하려면 무엇을 보여 줘야 하는지 판단합니다.

현재 사용할 수 있는 디자인 스킬의 설명을 살펴보고 주제와 제작 형식에 맞는 스킬을 골라 지침을 읽고 적용합니다. 예를 들어 서비스 소개는 브랜드와 실제 화면을 살리는 디자인 스킬을, 연구 결과 비교는 데이터 시각화 스킬을 활용합니다. 선택한 스킬의 원칙을 색상, 서체, 화면 구성, 시각 자료에 일관되게 반영합니다. 사용자가 지정한 스타일과 브랜드 지침을 우선하며, 적합한 스킬이 없으면 주제 분석을 바탕으로 직접 디자인합니다.

## 2. 진행 방식

**문구 먼저, 제작은 승인 후 (모든 장수·모드 공통 필수):**

1. 원자료를 읽고 발표 흐름과 장수를 정한다. 6장 이상이면 목차와 디자인 방향도 함께 제안한다.
2. 사용자에게 모든 장의 실제 화면 문구를 먼저 보여 준다. 제목·부제·핵심 문장, 수치·그래프 값/단위/범례/조건/출처, 필요한 화면 라벨과 간단한 시각 연출을 포함한다. 발표자 노트는 화면 문구와 구분한다. 목차나 키워드만 보여 주는 것으로 갈음하지 않는다.
3. “이 문구를 승인하시면 제작을 시작하겠습니다.”라고 안내하고 멈춘다. 명시적 승인이 오기 전에는 슬라이드 파일·이미지·3D 에셋 제작이나 영상 렌더링을 시작하지 않는다. 수정 요청이 오면 해당 문구와 바뀐 수치·의미를 다시 보여 주고 승인받는다. 사용자가 이미 확정한 문구를 그대로 쓰라고 하거나 사전 승인 절차를 명시적으로 생략해 달라는 경우에만 이 단계를 건너뛴다.
4. 승인 후 확정된 문구를 제작한다. 시안 승인 요청이 있으면 문구 승인과 별개로 대표 장면만 제작한 뒤 시각 품질 승인을 받고 나머지를 만든다. 승인 문구의 의미·내용·수치를 임의로 바꾸지 않는다. 디자인상 필요한 줄바꿈만 조정하며, 꼭 바뀌어야 할 내용은 다시 확인받는다. 추가 수정은 변경된 장면에만 반영하고, 사용자가 확정한 새 문구는 다시 전체 승인을 요구하지 않는다. 승인된 장수와 순서를 버전 관리하고 재정렬 시 영상·정지 화면·발표자 노트를 함께 갱신한다.

실제 날짜·수치에는 확인된 기록과 사용자 회고를 구분한다. 자료에 일부 기록이 누락되었다면 사용자 경험을 별도 표시할 수 있지만, 확인되지 않은 개별 활동일·시간·횟수나 통계를 임의로 채우지 않는다.

## 3. 디자인

사용자가 `디자인`을 함께 지정하면 [디자인 스킬](https://raw.githubusercontent.com/codersongpro/skill/main/skills/ui-ux-design/SKILL.md)의 슬라이드 절차로 테마, 마스터와 시각 위계를 정한다.

아래 배색은 기본 모드의 예시입니다. 주제 분석과 디자인 스킬을 바탕으로 조정합니다. 6장 이상이면 목차와 함께 한 줄로 제안하고, 5장 이하면 고른 방향을 결과 안내에 한 줄로 밝힙니다.

- 연수·보고: 흰 배경, 짙은 남색 글자, 포인트 색 하나
- 학생 수업: 밝은 배경, 큰 글씨, 포인트 색 두 개까지
- 사용자가 색이나 템플릿을 주면 그대로 따릅니다.

모든 장에 공통으로 넣는 것: 상단 작은 라벨(모듈 이름), 필요하면 시간, 하단 출처, 쪽번호.

## 4. 화면 문구 규칙

한 장에는 한 가지만 말합니다.

- 제목은 20자 안쪽으로 씁니다. 주제형 제목("교사의 수업 준비를 돕는 AI")과 주장형 제목("AI 활용 시 수업 준비 시간 31% 감소") 중 본문과 겹치지 않는 쪽을 고릅니다.
- 본문은 3줄 이하, 한 줄에 25자 안팎으로 씁니다. 길어지는 설명은 발표자 노트로 보냅니다.
- 제목, 부제, 본문, 박스에 같은 말을 되풀이하지 않습니다. 제목에서 말한 내용은 본문에 다시 쓰지 않습니다.
- 콜론 라벨("적용:", "범위:")은 한 장에 하나까지만 씁니다.
- 수치에는 비교 대상과 조건을 붙입니다. "31% 적음" 대신 "미사용 교사 대비 31% 감소"처럼 씁니다.
- 수치, 인용, 연구 결과에는 해당 장 하단에 출처를 답니다. 출처를 지어내지 않습니다. 확인하지 못한 내용은 `[확인 필요]`로 표시합니다.

### 개조식 종결

화면 문구는 보고서 개조식으로 끝냅니다. 한 장 안에서 존댓말(~입니다, ~해요)과 섞지 않습니다.

1. **한자어 동사(○○하다)는 '하다'를 떼고 명사로 끝냅니다.** 비교, 참여, 감소, 증가, 검토, 수정, 측정, 활용, 제공, 작성. `비교함`, `참여함`처럼 '함'을 붙이지 않습니다.
2. **형용사와 고유어 동사는 현재형 `~함`, `~음`, `~됨`으로 끝냅니다.** 비슷함, 쉬움, 필요함, 없음, 달라짐. 같은 뜻의 한자어가 자연스럽게 있으면 1번을 씁니다(줄었음 → 감소, 고침 → 수정).
3. **과거형을 쓰지 않습니다.** 연구 결과도 현재형이나 명사로 씁니다. `~했음`, `~었음`, `~였음`, `~하였음`은 고칩니다.
4. **부정은 `~하지 않음` 또는 `미○○`(미측정, 미실시) 중 짧고 자연스러운 쪽을 씁니다.** `측정 안 함`처럼 말투가 섞인 형태는 피합니다.
5. **그대로 두는 줄**: 라벨("연구 대상", "참고"), 숫자·고유명사로 끝나는 줄, 질문형 제목, 인용문, 사용자가 승인한 구어체 위트·회고·마지막 한마디. 여기에 어미를 억지로 붙이지 않습니다. 시네마틱의 설명 문구는 명사형/개조식이 기본이지만 승인된 대사와 펀치라인은 원문 및 등장 타이밍을 보존합니다.
6. **쓰지 않는 형태**: `진행함`·`실시함` 덧붙이기, `~것임`, `~되어짐`, `~하게 됨`.

| 고칠 문구 | 개조식 |
|---|---|
| 생성형 AI를 쓰지 않은 교사와 비교함 | 생성형 AI를 쓰지 않은 교사와 비교 |
| 과학 교사 259명이 참여함 | 과학 교사 259명 참여 |
| 두 집단이 비슷했음 | 두 집단이 비슷함 |
| 준비 시간이 줄었음 | 준비 시간 감소 |
| 교사가 검토하고 고침 | 교사가 검토·수정 |
| 학생 성취는 측정 안 함 | 학생 성취는 측정하지 않음 |
| 비교 진행함 | 비교 |
| 차이가 없는 것으로 나타남 | 차이 없음 |

발표자 노트는 개조식으로 바꾸지 않습니다. 강사가 그대로 읽을 수 있는 존댓말 구어로 쓰고, 화면 문구를 반복하지 말고 화면에 없는 설명, 예시, 전환 멘트를 담습니다.

## 5. AI 문체 제거

화면 문구와 발표자 노트 모두에 적용합니다.

**고칠 표현**

| 이렇게 쓰지 않음 | 이렇게 씀 |
|---|---|
| ~를 통해 업무 효율을 높임 | ~로 업무 시간 단축 |
| ~에 있어서, ~에 의해 생성된 | ~에서, ~가 만든 |
| 적응 기간 뒤 측정한 특정 수업 준비 시간의 차이 | 주당 수업 준비 시간 비교 |
| ~하는 것이 중요합니다 | 무엇을 하라는 건지 그대로 씀 |
| A가 아닙니다. B입니다. | B라고 씀 |
| 왜 중요할까요? 바로 ~ 때문입니다 | 이유를 씀 |
| 지금부터 ~를 알아보겠습니다 | 지움 |

**쓰지 않는 말**: 다양한, 효과적인, 혁신적인, 획기적인, 여정, 생태계, 인사이트, 핵심은, 바로, 한 마디로, 결국, 시너지, 패러다임, 도움이 되었길 바랍니다, 꾸준히 실천해 보세요

**구조 점검**

- 항목을 습관처럼 세 개로 맞추지 않습니다. 실제 개수대로 씁니다.
- 일반 강의·실습의 마지막 장을 상투적인 교훈이나 다짐으로 끝내지 않습니다. 다음 행동이나 실습 안내로 끝냅니다. 개발기·회고·소개 같은 서사형 시네마틱에서는 사용자가 승인한 결말·질문·위트와 처음 장면의 이미지가 이어지도록 마무리합니다.
- "~할 수 있습니다", "~가능"이 한 장에 두 번 넘게 나오면 줄입니다.
- 이모지 헤더와 볼드 남용, 대시와 콜론 남용을 피합니다.
- 일반론 대신 숫자, 학교 장면, 실제 도구 이름을 씁니다.

## 6. 제작

**기본 모드**

1. Slides 아티팩트 타입으로 덱을 만들고, 타입이 주는 제작 지침을 따릅니다.
2. Slides 타입이 없으면 pptx 스킬로 .pptx를 만들고, 그것도 안 되면 HTML 한 파일로 만듭니다. 바꾼 이유를 한 줄로 알립니다.
3. 장마다 발표자 노트를 넣습니다.

**시네마틱 모드 (영상 제작 경로)**

1. `references/cinematic.md`를 읽고 2절에 따라 모든 장의 실제 화면 문구와 데이터·샷 리스트·시각 콘셉트·카메라 큐를 먼저 작성하여 승인받는다. **문구 승인 후**, 현재 선택된 플랫폼 하나에서 동적 환경·배경 소재를 준비하고, 동일 AI의 실행 도구에서 **Blender CLI를 우선 확인하고 실제 테스트 렌더**한 뒤 Blender Python으로 모델링, 재질, 조명, 키프레임·카메라 연출, 렌더링과 합성을 구현한다. 설치가 필요하면 공식 설치본·현재 호스트 실행 권한을 확인한다. Blender가 불가할 경우 그 사실을 밝히고 사용자가 대안을 수락한 경우에만 Remotion/Three.js 등 실제 3D 렌더러를 사용한다. Gemini, Claude, ChatGPT를 순차 사용하도록 요구하지 않는다.
2. 16:9, FHD 이상, 30fps 이상을 기본으로, 요청한 장수만큼 실제 장면을 생성한다. 데이터가 있는 매 장면에 수치 카운트업 또는 그래프 변화와 대응하는 3D 공간·카메라 이동을 넣고, 데이터가 없는 장면은 원리나 구조를 움직이는 입체 오브젝트로 표현한다. PPT의 3D 스타일 도형, 정적 이미지, 페이드만으로는 해당 요건을 충족하지 않는다.
3. 첫 대표 장면부터 실제 MP4와 정지 프레임으로 렌더해 움직임·가독성을 확인한다. 사용자가 1장 시안을 먼저 요청하면 해당 시안만 납품하고 시각 품질 승인을 기다린 뒤 나머지 장면을 제작한다. 품질 기준 미달 시 전체 제작에 앞서 고친다. `references/cinematic-production.md`에 따라 장면마다 원본·렌더 프레임·합성 데이터·완료 기록을 분리한다. 기존 승인 장면은 설정과 입력이 일치할 때 재사용하고, 문구만 바뀌면 프레임 재합성, 3D·카메라가 바뀌면 해당 장면만 실제 렌더한다. FHD 30fps의 실제 동작 프레임을 출력하고 마지막 읽기용 정지 홀드를 구별한다. 저해상도 확대 또는 프레임 복제를 실제 모션 렌더라고 하지 않는다.
4. `assets/presenter/`의 로컬 발표자 재생기를 복사하고 장면 수와 제목·노트·실제 길이를 `chapters.js`에 기록한다. 영상 자동 재생 후 마지막 정지 프레임 유지, Page Up/Down·방향키·전체 화면·다시 재생·검은 화면·별도 발표자 보기 지원. 발표자 노트에는 실제 말할 문장을 넣는다. 모든 장면을 순서대로 이어 붙인 MP4는 요청 시 별도 출력한다. 인터넷 공개가 필요하다고 임의로 배포하지 않는다. URL 공유를 명시 요청한 경우에만 공개 범위와 개인정보·비공개 노트 분리를 확인한다.
5. `scripts/verify_cinematic.py`로 장면·파일·영상 규격·실제 디코딩과 ZIP 유효성을 확인하고, 전 장면 시작·중간·끝·차트 수치·레이아웃을 직접 대조한다. 재생기 단위 테스트와 실제 브라우저·하드웨어 시험은 구분한다. 실제 영상 렌더에 실패하면 코드와 스토리보드를 `미완성`으로 안내하고, 정적 슬라이드를 완성된 시네마틱으로 이름 붙이지 않는다. 모든 장면의 재생·프레임 검증과 산출물 확인 전에는 완료 선언 금지.

## 7. 완료 전 점검

결과를 보내기 전에 전체 문구를 다시 읽고 아래를 확인합니다.

- [ ] 장과 장 사이, 한 장 안에서 같은 말이 반복되지 않음
- [ ] 5번의 쓰지 않는 말이 남아 있지 않음
- [ ] 한자어 동사가 '○○함'이 아니라 '○○'로 끝남
- [ ] 화면 문구에 과거형(~했음, ~었음)이 없음
- [ ] 서술용 설명은 명사형·개조식 통일, 승인된 질문·인용·위트 원문 보존
- [ ] 모든 수치에 비교 대상과 출처가 있음
- [ ] 사용자가 승인한 장별 화면 문구·수치·출처를 최종 결과에서 대조함(명시적 승인 생략 요청 제외)
- [ ] 제목 20자, 본문 3줄 기준을 넘는 장이 없음
- [ ] 미리보기에서 글자 잘림이나 겹침이 없음

## 8. 결과 안내

덱 링크, 장수, 고른 디자인 방향을 한 줄씩 적습니다. `[확인 필요]` 표시가 있으면 그 장 번호만 알립니다. 만든 과정은 다시 설명하지 않습니다.

시네마틱 모드에서는 실제 제작한 장면별 MP4 + 오프라인 발표자 ZIP, 요청한 전체 MP4, 편집 가능한 .blend 프로젝트·생성 스크립트·소스 ZIP, 전체 장면 미리보기 및 검증 결과를 안내합니다. 압축 해제 → `index.html` → F/F5 전체 화면 → Page Up/Down → N 발표자 보기를 간결히 설명합니다. PPT·정지 프레임은 비상 백업일 뿐입니다. 실제 해상도·프레임률·길이·검증 범위, 하이브리드 배경 등 제약을 알려 줍니다. 영상 없이 완료라고 하지 않습니다.

## 참고 파일

- `references/cinematic.md`: 시네마틱 장면 설계표, Gemini·Claude·ChatGPT 단독 실행 경로, 현장 재생 및 렌더 검증. 시네마틱 모드에서만 읽는다.
- `references/cinematic-production.md`: 시네마틱 모드에서 승인 후 제작 시 읽는다. 대량 네이티브 프레임 렌더/재개, 3D 앵커와 합성, 부분 수정, 발표자 ZIP·연속 MP4, 검수 및 웹 공개 조건.
- `assets/presenter/`: 오프라인 프레젠터용 재생기 원본. 복사하여 `chapters.js`와 영상·정지 화면을 채운다. `scripts/verify_cinematic.py`, `scripts/test_presenter.cjs`로 결과를 검사한다.

- `references/templates.md`: 바로 채워 쓰는 출력 템플릿, 품질 점검표, 예시. 결과를 만들기 전에 해당 템플릿을 확인하고, 마지막에 점검표로 검토한다.

## 사용 예시와 연결 스킬

> 이 연수 원고를 발표 자료 5장으로 만들어줘. 한 장에는 핵심 메시지 하나만 담아줘.

> 부모님 결혼 40주년 가족 모임에서 띄울 추억 슬라이드 6장 구성을 짜줘. 사진 자리와 장마다 한 줄 문구까지.

> 슬라이드제작 시네마틱 모드로 EduNote 소개 5장: 인물 없이 실제 수치·3D 애니메이션을 장면별 영상으로 제작해 줘.

> 슬라이드제작 시네마틱 모드: Gemini·Claude·ChatGPT 중 지금 쓰는 AI 하나에서 기획부터 실제 3D 영상 렌더까지 완료해 줘.

- `ui-ux-design` — 제목, 차트, 본문의 시각적 위계를 잡을 때
- `canva-create` — 발표 파일을 Canva에서 만들거나 다듬어야 할 때


---

<!-- 참고 파일: assets/presenter/chapters.js -->
## 📎 참고 파일: `assets/presenter/chapters.js`

window.CINEMATIC_CHAPTERS=[{"number":1,"title":"표지","notes":"발표자 노트","duration":8,"loop":false,"audioPrompt":false,"bgm":null}];


---

<!-- 참고 파일: assets/presenter/index.html -->
## 📎 참고 파일: `assets/presenter/index.html`

<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cinematic — 발표</title>
<style>
:root{color-scheme:dark;--ink:#071420;--muted:#b4c5d1;--gold:#ffd897}*{box-sizing:border-box}body{margin:0;background:#02060a;color:#fff;font-family:'NanumSquareNeo','Malgun Gothic',sans-serif;overflow:hidden;height:100dvh}main{height:100%;display:flex;align-items:center;justify-content:center;position:relative}#stage{position:relative;width:min(100vw,177.7778vh);height:min(100vh,56.25vw);background:#02060a;overflow:hidden;cursor:pointer}#video,#hold,.outgoing,.light,#blank{position:absolute;width:100%;height:100%;inset:0;object-fit:contain}#hold{opacity:0;transition:opacity .15s;pointer-events:none}#hold.visible{opacity:1}.outgoing{opacity:0;pointer-events:none;visibility:hidden}.outgoing.shown{visibility:visible}.light{pointer-events:none;opacity:0;background:linear-gradient(90deg,transparent 32%,#ffdfb000 42%,#ffdfb074 50%,#ffefca00 58%,transparent 70%);mix-blend-mode:screen}.light.sweep-0{background:linear-gradient(90deg,transparent 28%,#73caf000 43%,#83dcf880 50%,transparent 62%)}.light.sweep-2{background:linear-gradient(90deg,transparent 33%,#a5efd400 46%,#a5efd466 50%,transparent 60%)}#blank{background:black;visibility:hidden;z-index:5}#stage.blank #blank{visibility:visible}.progress{position:absolute;bottom:0;left:0;height:2px;background:#ffd897;opacity:.7;z-index:4;width:0}.status{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);z-index:6;background:#091725ee;border:1px solid #fff2;border-radius:10px;padding:14px 25px;font-size:16px}.status[hidden]{display:none}.toolbar{position:absolute;left:50%;transform:translateX(-50%);bottom:10px;z-index:8;display:flex;align-items:center;gap:5px;background:#061522e8;border:1px solid #fff2;border-radius:11px;padding:7px 10px;box-shadow:0 10px 30px #0009;transition:opacity .22s;white-space:nowrap}.toolbar.quiet{opacity:0;pointer-events:none}.toolbar button,dialog button{font:inherit;background:transparent;color:var(--muted);border:0;cursor:pointer;padding:9px 12px;border-radius:6px}.toolbar button:hover,dialog button:hover{background:#ffffff16;color:white}.toolbar button:focus-visible,dialog button:focus-visible{outline:2px solid var(--gold);outline-offset:2px}.toolbar button:disabled{opacity:.3;cursor:default}.toolbar button.primary{background:var(--gold);color:var(--ink);font-weight:800}.counter{font-size:14px;font-variant-numeric:tabular-nums;color:var(--gold);padding:0 9px}.sep{width:1px;background:#ffffff20;height:25px}.titleHint{position:absolute;top:0;right:0;z-index:5;pointer-events:none;padding:9px 12px;font-size:12px;color:#9eacb6;background:#02070c80;opacity:0}.toolbar:not(.quiet)~.titleHint{opacity:1}dialog{width:100%;height:100%;max-width:none;max-height:none;border:0;background:#02070df9;color:#fff;padding:24px 32px;overflow:auto}dialog::backdrop{background:#000c}.panel-head{max-width:1440px;margin:auto;display:flex;align-items:center;justify-content:space-between;padding:0 0 18px}.panel-head h1{font-size:22px;margin:0}.grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;max-width:1440px;margin:auto}.chapter{display:flex;flex-direction:column;padding:0!important;overflow:hidden;border:1px solid #ffffff25!important;background:#102333!important;color:#fff!important;text-align:left}.chapter.active{border:2px solid var(--gold)!important}.chapter img{width:100%;display:block;aspect-ratio:16/9;object-fit:cover}.chapter span{padding:9px 10px;font-size:13px}.chapter b{color:var(--gold);margin-right:6px}.help{font-size:12px;color:#b3c3cf;padding-top:8px;line-height:1.6}.help b{color:#fff}@media(max-width:850px){.toolbar{gap:1px;padding:5px}.toolbar button{font-size:12px;padding:7px}.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.hide-small{display:none}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}
#audioStart{position:absolute;right:6%;top:7%;z-index:8;background:#071420eb;color:var(--gold);border:1px solid var(--gold);border-radius:8px;padding:10px 16px;font:inherit;cursor:pointer}#audioStart[hidden]{display:none}</style></head><body><main><div id="stage" tabindex="0" role="region" aria-label="시네마틱 발표, 화면 클릭으로 다음 장면"><video id="video" muted playsinline preload="auto"></video><audio id="bgm" loop preload="auto" hidden></audio><img id="hold" alt="장면 최종 화면"><img id="outgoing" class="outgoing" alt=""><div id="light" class="light"></div><div id="blank"></div><button id="audioStart" type="button" hidden>♪ 음악 켜기</button><div class="status" id="status" hidden></div><div class="progress" id="progress"></div></div>
<nav class="toolbar" id="controls" aria-label="발표 조작"><button id="prev" data-command="prev" title="이전: Page Up 또는 왼쪽 방향키">← 이전</button><button data-command="replay" title="R">↻ <span class="hide-small">다시 보기</span></button><button id="pause" data-command="pause" title="P">일시정지</button><span class="counter" id="counter">—</span><button id="next" data-command="next" class="primary" title="다음: Page Down, Space 또는 오른쪽 방향키">다음 →</button><span class="sep"></span><button id="sound" data-command="sound" title="M · 음악·효과음 켜기/끄기">소리 켜기</button><button data-command="grid" title="G">장면 선택</button><button data-command="black" title="B 또는 .">검은 화면</button><button data-command="presenter" title="N — 발표자 노트 창">발표자 보기</button><button data-command="full" title="F 또는 F5">전체 화면</button></nav><div id="chapterTitle" class="titleHint"></div>
<dialog id="panel"><div class="panel-head"><div><h1>장면 선택</h1><div class="help">프레젠터: Page Down/Up 또는 방향키 · F5 전체 화면 · M 효과음 · B 검은 화면</div></div><button id="closePanel">발표로 돌아가기</button></div><div id="gridItems" class="grid"></div></dialog></main><script src="chapters.js"></script><script src="player.js"></script></body></html>


---

<!-- 참고 파일: assets/presenter/player.js -->
## 📎 참고 파일: `assets/presenter/player.js`

'use strict';
/* Offline cinematic player, with hardware presentation remote support. */
const order=window.CINEMATIC_CHAPTERS;
const clamp=(n,a,b)=>Math.max(a,Math.min(b,n));
const pad=n=>String(n+1).padStart(2,'0');
const commandByKey=key=>({PageDown:'next',ArrowRight:'next',ArrowDown:'next',' ':'next',Enter:'next',PageUp:'prev',ArrowLeft:'prev',ArrowUp:'prev',Home:'first',End:'last',r:'replay',R:'replay',p:'pause',P:'pause',f:'full',F:'full',F5:'full',b:'black',B:'black','.':'black',g:'grid',G:'grid',n:'presenter',N:'presenter',m:'sound',M:'sound'})[key];
const $=id=>document.getElementById(id),video=$('video'),bgm=$('bgm'),hold=$('hold'),outgoing=$('outgoing'),light=$('light'),stage=$('stage'),controls=$('controls'),status=$('status'),panel=$('panel');
const app={index:0,busy:false,blank:false,first:true,paused:false,started:Date.now(),speaker:null,transitionID:0,hideTimer:null,soundEnabled:false};
const durations=order.map(c=>c.duration||6);
function setStatus(message){status.textContent=message||'';status.hidden=!message;}
function notifyPresenter(){const p=app.speaker;if(p&&!p.closed){try{p.postMessage({kind:'cinematic-state',index:app.index,elapsed:Math.round((Date.now()-app.started)/1000),playing:!video.paused&&!video.ended,blank:app.blank},'*')}catch{}}}
function wake(){controls.classList.remove('quiet');clearTimeout(app.hideTimer);app.hideTimer=setTimeout(()=>{if(!panel.open&&!app.blank)controls.classList.add('quiet')},2600)}
function update(){const i=app.index;$('counter').textContent=`${pad(i)} / ${order.length}`;$('chapterTitle').textContent=order[i].title;$('prev').disabled=i===0;$('next').disabled=i===order.length-1;$('pause').textContent='일시정지';$('progress').style.width='0%';document.querySelectorAll('.chapter').forEach((b,j)=>b.classList.toggle('active',i===j));notifyPresenter();}
const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
function mediaReady(v,ms=4500){if(v.readyState>=2)return Promise.resolve();return new Promise((resolve,reject)=>{let timer;const clean=()=>{clearTimeout(timer);v.removeEventListener('loadeddata',ok);v.removeEventListener('error',bad)};const ok=()=>{clean();resolve()};const bad=()=>{clean();reject(new Error('video load error'))};timer=setTimeout(bad,ms);v.addEventListener('loadeddata',ok,{once:true});v.addEventListener('error',bad,{once:true})})}
async function show(n,{transition=true,force=false}={}){
  if(n<0||n>=order.length||app.busy||(!force&&n===app.index&&!app.first))return;
  const previous=app.index,first=app.first;app.first=false;app.busy=true;const id=++app.transitionID;wake();setStatus('');app.blank=false;stage.classList.remove('blank');video.pause();
  if(!first&&transition){outgoing.getAnimations?.().forEach(a=>a.cancel());light.getAnimations?.().forEach(a=>a.cancel());outgoing.src=`stills/${pad(previous)}.png`;outgoing.className='outgoing shown';outgoing.style.opacity='1';}
  app.index=n;video.loop=order[n].loop===true;setBgm();syncAudio();update();hold.classList.remove('visible');hold.src=`stills/${pad(n)}.png`;video.poster=hold.src;video.src=`videos/${pad(n)}.mp4`;video.load();
  try{await mediaReady(video);if(id!==app.transitionID)return;await video.play();setStatus('');}
  catch{setStatus('영상 재생 준비: 화면 클릭 또는 P로 재생');hold.classList.add('visible');}
  if(!first&&transition){
    const direction=n>previous?1:-1;const kind=n%4;
    outgoing.animate([{opacity:1,transform:'scale(1)',filter:'brightness(1)'},{opacity:.98,offset:.24,filter:'brightness(.72)'},{opacity:0,transform:kind===1?`scale(1.055) translateX(${-direction*1.8}%)`:'scale(1.025)',filter:'brightness(.45) blur(2px)'}],{duration:580,easing:'cubic-bezier(.3,.05,.2,1)',fill:'forwards'});
    light.className=`light sweep-${kind}`;light.animate([{opacity:0,transform:`translateX(${-100*direction}%) skewX(-16deg)`},{opacity:.45,offset:.35},{opacity:0,transform:`translateX(${100*direction}%) skewX(-16deg)`}],{duration:510,easing:'ease-in-out',fill:'forwards'});
    await wait(590);outgoing.className='outgoing';outgoing.style.opacity='0';light.className='light';
  }
  app.busy=false;notifyPresenter();wake();
}
function replay(){if(app.busy)return;setStatus('');app.blank=false;stage.classList.remove('blank');hold.classList.remove('visible');video.currentTime=0;if(hasBgm())bgm.currentTime=0;video.play().catch(()=>setStatus('화면 클릭 또는 P로 재생'));wake();}
function pause(){if(app.busy)return;if(video.ended){replay();return;}if(video.paused){hold.classList.remove('visible');video.play().catch(()=>setStatus('재생하려면 화면을 클릭하세요.'));}else{video.pause();$('pause').textContent='재생';}notifyPresenter();wake();}
function full(){if(document.fullscreenElement)document.exitFullscreen?.();else document.documentElement.requestFullscreen?.().catch(()=>{});wake();}
function black(){app.blank=!app.blank;stage.classList.toggle('blank',app.blank);if(app.blank)video.pause();notifyPresenter();wake();}
function grid(){if(panel.open){panel.close();wake();return;}video.pause();panel.showModal();wake();}
function present(){if(app.speaker&&!app.speaker.closed){app.speaker.focus();notifyPresenter();return;}app.speaker=window.open('presenter.html','cinematic-presenter','width=1100,height=820,resizable=yes,scrollbars=yes');if(!app.speaker)setStatus('발표자 창 팝업을 허용해 주세요.');else{setStatus('');setTimeout(notifyPresenter,450)}}
function hasBgm(){return Boolean(order[app.index].bgm);}
function setBgm(){bgm.pause();bgm.loop=true;if(hasBgm()){bgm.src=order[app.index].bgm;bgm.load();}else{bgm.src='';}}
function syncAudio(){video.muted=!app.soundEnabled||hasBgm();bgm.muted=!app.soundEnabled;const a=$('audioStart');if(a)a.hidden=!(order[app.index].audioPrompt===true&&!app.soundEnabled);const b=$('sound');if(b)b.textContent=app.soundEnabled?'음소거':'소리 켜기';}
function playBgm(){if(hasBgm()&&!video.paused&&!app.blank&&app.soundEnabled&&bgm.paused){bgm.play().catch(()=>{});}}
function sound(){app.soundEnabled=!app.soundEnabled;syncAudio();if(!app.soundEnabled)bgm.pause();else if(hasBgm()){if(video.paused&&!video.ended)video.play().catch(()=>{});else playBgm();}else if(video.paused&&!video.ended)video.play().catch(()=>{});wake()}
function command(c){if(panel.open&&c==='grid'){panel.close();return;}if(panel.open&&c!=='full'){panel.close();}if(app.blank&&['next','prev','pause','replay'].includes(c)){app.blank=false;stage.classList.remove('blank');}switch(c){case'next':show(app.index+1);break;case'prev':show(app.index-1);break;case'first':show(0);break;case'last':show(order.length-1);break;case'replay':replay();break;case'pause':pause();break;case'full':full();break;case'grid':grid();break;case'black':black();break;case'presenter':present();break;case'sound':sound();break;}wake()}
video.addEventListener('ended',()=>{hold.classList.add('visible');$('pause').textContent='다시 재생';$('progress').style.width='100%';bgm.pause();notifyPresenter();wake()});
video.addEventListener('playing',()=>{hold.classList.remove('visible');$('pause').textContent='일시정지';setStatus('');playBgm();notifyPresenter()});video.addEventListener('pause',()=>{bgm.pause();notifyPresenter()});
video.addEventListener('timeupdate',()=>{if(video.duration)$('progress').style.width=`${100*video.currentTime/video.duration}%`});
video.addEventListener('error',()=>{setStatus('영상 파일을 열 수 없습니다. 전체 ZIP을 압축 해제했는지 확인하세요.');hold.classList.add('visible');app.busy=false;});
for(let i=0;i<order.length;i++){const b=document.createElement('button');b.className='chapter';const im=document.createElement("img");im.src=`stills/${pad(i)}.png`;im.alt="";const sp=document.createElement("span"),bold=document.createElement("b");bold.textContent=pad(i);sp.appendChild(bold);sp.appendChild(document.createTextNode(" "+order[i].title));b.appendChild(im);b.appendChild(sp);b.onclick=()=>{panel.close();show(i,{force:i===app.index})};$('gridItems').appendChild(b)}
for(const b of document.querySelectorAll('[data-command]'))b.addEventListener('click',()=>command(b.dataset.command));$('closePanel').onclick=()=>panel.close();
stage.addEventListener('click',()=>{if(order[app.index].audioPrompt===true&&!app.soundEnabled){sound();return;}if(status.hidden)command('next');else pause()});
$('audioStart')?.addEventListener('click',e=>{e.stopPropagation();sound()});
document.addEventListener('mousemove',wake);document.addEventListener('touchstart',wake,{passive:true});
document.addEventListener('keydown',e=>{if(e.repeat||e.altKey||e.ctrlKey||e.metaKey)return;const c=commandByKey(e.key);if(!c)return;e.preventDefault();command(c)});
window.addEventListener('message',e=>{if(e.source!==app.speaker)return;const data=e.data;if(data?.kind==='cinematic-request-state')notifyPresenter();if(data?.kind==='cinematic-command'&&['next','prev','replay','pause','black','first','last'].includes(data.command))command(data.command)});
setInterval(notifyPresenter,1000);show(0,{transition:false,force:true});


---

<!-- 참고 파일: assets/presenter/presenter.html -->
## 📎 참고 파일: `assets/presenter/presenter.html`

<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>EduNote 발표자 보기</title><style>
:root{color-scheme:dark;--bg:#071420;--gold:#ffd897;--muted:#bed0dc}*{box-sizing:border-box}body{margin:0;padding:24px;background:#040b12;color:white;font-family:'NanumSquareNeo','Malgun Gothic',sans-serif}header{display:flex;justify-content:space-between;align-items:center;border-bottom:1px solid #fff2;padding-bottom:14px}header h1{margin:0;font-size:23px}#timer{font-size:25px;font-variant-numeric:tabular-nums;color:var(--gold)}.columns{display:grid;grid-template-columns:1.65fr 1fr;gap:22px;margin-top:20px}figure{margin:0}figcaption{font-size:15px;color:var(--muted);margin-bottom:8px}img{width:100%;aspect-ratio:16/9;object-fit:contain;border:1px solid #ffffff30;border-radius:6px;background:#03070b}.title{font-size:23px;font-weight:750;color:var(--gold);margin:12px 0 5px}.notes{white-space:pre-wrap;line-height:1.65;font-size:21px;margin:13px 0;background:#0b1b28;padding:22px;border-left:3px solid var(--gold);border-radius:6px}.buttons{display:flex;gap:10px;flex-wrap:wrap;margin-top:15px}.buttons button{font:inherit;background:#172a3b;color:white;border:1px solid #ffffff20;padding:11px 19px;border-radius:8px;cursor:pointer}.buttons button.primary{background:var(--gold);color:#091723;font-weight:800}.hint{font-size:13px;color:var(--muted);line-height:1.5;margin-top:12px}#state{font-size:12px;color:#91e6d5}@media(max-width:800px){.columns{grid-template-columns:1fr 1fr;gap:12px}body{padding:15px}.notes{font-size:18px}}
</style></head><body><header><h1>발표자 보기 <span id="state">연결 대기</span></h1><span id="timer">00:00</span></header><div class="columns"><figure><figcaption>현재 장면</figcaption><img id="current" src="stills/01.png" alt="현재 장면"><div class="title" id="title"></div></figure><figure><figcaption>다음 장면</figcaption><img id="next" src="stills/02.png" alt="다음 장면"><div class="title" id="nextTitle"></div></figure></div><div class="buttons"><button data-cmd="prev">← 이전</button><button class="primary" data-cmd="next">다음 →</button><button data-cmd="replay">다시 보기</button><button data-cmd="pause">재생 / 정지</button><button data-cmd="black">검은 화면</button></div><div class="hint">이 창을 발표자용 모니터에 놓고, 원래 재생 창을 프로젝터에 전체 화면으로 띄우세요. 프레젠터 Page Up / Down은 두 창에서 모두 작동합니다.</div><div class="notes" id="notes"></div><script src="chapters.js"></script><script>
const $=id=>document.getElementById(id),chapters=window.CINEMATIC_CHAPTERS,openerWindow=window.opener;const pad=i=>String(i+1).padStart(2,'0');let idx=-1;function send(command){openerWindow?.postMessage({kind:'cinematic-command',command},'*')};function update(i,elapsed=0,playing=false,blank=false){if(i!==idx){idx=i;const c=chapters[i],n=chapters[i+1];$('title').textContent=`${pad(i)} / ${chapters.length}  ${c.title}`;$('notes').textContent=c.notes;$('current').src=`stills/${pad(i)}.png`;$('next').hidden=!n;$('nextTitle').textContent=n?n.title:'발표 종료';if(n)$('next').src=`stills/${pad(i+1)}.png`;} $('timer').textContent=`${String(Math.floor(elapsed/60)).padStart(2,'0')}:${String(elapsed%60).padStart(2,'0')}`;$('state').textContent=blank?'검은 화면':playing?'영상 재생 중':'발표 설명 중';}window.addEventListener('message',e=>{if(e.source!==openerWindow||e.data?.kind!=='cinematic-state')return;update(e.data.index,e.data.elapsed,e.data.playing,e.data.blank)});for(const b of document.querySelectorAll('[data-cmd]'))b.onclick=()=>send(b.dataset.cmd);document.addEventListener('keydown',e=>{if(e.repeat||e.ctrlKey||e.altKey||e.metaKey)return;const c=({PageDown:'next',ArrowRight:'next',ArrowDown:'next',' ':'next',Enter:'next',PageUp:'prev',ArrowLeft:'prev',ArrowUp:'prev',Home:'first',End:'last',r:'replay',R:'replay',p:'pause',P:'pause',b:'black',B:'black','.':'black'})[e.key];if(c){e.preventDefault();send(c)}});update(0);openerWindow?.postMessage({kind:'cinematic-request-state'},'*');
</script></body></html>


---

<!-- 참고 파일: references/cinematic-production.md -->
## 📎 참고 파일: `references/cinematic-production.md`

# 시네마틱 실전 제작 및 개정 가이드 (v10)

이 가이드는 승인된 대본부터 실제 3D 영상, 오프라인 발표자, 선택적 공개 웹 발표까지 일관된 품질을 확보하기 위한 체크리스트다.

## 1. 원고와 장면 설계

- 시작 전에 슬라이드별 **실제로 화면에 보이는 문구만** 별도로 제시해 승인받는다. 발표자 멘트, 자료 출처, 리서치는 분리한다.
- 사용자 문체·폰트·장 수를 지킨다. 개조식 명사형 어미를 원할 경우 그대로 적용하고, 사용자가 승인한 유머·질문·인용 문구를 임의로 바꾸지 않는다.
- 하나의 장면에 하나의 의미, 한 번의 핵심 시각 변화. 수치가 있는 장면은 단위·비교 기준·기간을 정확히 표시한다.
- 검증된 값, 사용자 진술, 가정 또는 시뮬레이션을 구분한다. 가상 달력 등을 실제 커밋이나 작업 기록으로 주장하지 않는다. 증거 상태는 발표자 노트와 필요하면 화면의 짧은 표기에서 확인할 수 있게 한다.
- 실제 서비스 소개 장면에는 동의 및 시작 안내를 마친 뒤의 실제 사용자 화면, 공개 예시 자료 또는 승인된 캡처를 사용한다. 개인 정보, API 키, 사용자 데이터가 있는지 확인하고 실제 UI를 흉내 낸 이미지로 대체하지 않는다.
- 실제 제품 소개를 요청받으면 표지에 무관한 시계·추상 조형물을 억지로 넣지 않는다. 동의 후 홈·대표 기능 화면을 직접 확인하고 개인정보 없는 캡처 3~5종을 사용한다. 메뉴가 로딩 중이거나 오류·임시 데이터가 보이면 다시 캡처한다. 배경과 분리한 고정 디스플레이에서 동일 위치·배율·각도로 부드럽게 디졸브하고, 기능명은 가독성 있게 따로 표기한다. 기능을 자세히 소개해야 하면 별도 장면을 넣어 영역별 실제 메뉴와 기능을 연결한다.
- 발표자 사진을 요청하면 사용자가 승인한 사진만 사용한다. 얼굴 비율을 유지하고 화면 원고·앱 화면을 가리지 않는 범위에서 크기를 검토한다.
- 장면별로 화면 원고, 데이터 출처, 대표 3D 오브젝트, 배경, 카메라 롱숏/클로즈업, 등장 순서, 효과음(요청 시), 자막 홀드 길이를 기록한 manifest를 만든다.

## 2. 실제 Blender 렌더링

- Blender CLI 설치 및 오프스크린 테스트를 먼저 확인한다. 한 장의 실제 FHD 애니메이션을 먼저 보여주고 승인 후 나머지를 만든다.
- 3D 메시의 베벨, 실제 두께, 메탈·세라믹·유리 등의 PBR, 주광·림광·반사광, 깊이와 그림자, 오브젝트마다 의미가 있는 움직임을 사용한다.
- 바다·하늘·윤슬·입자·빛·환경 자체도 움직이게 한다. 해양에서는 노이즈 스케일, 범프 강도, 반사 거칠기와 샘플 수를 조정해 프레임 간 반짝임과 모아레를 줄인다. 대표 시작·중간·마지막 프레임을 먼저 렌더링하여 깨끗한 수면, 윤슬과 대비를 검수한다.
- 카메라의 돌리, 트래킹, 틸트, 초점 변화 및 시차를 장면 의미에 맞춰 다르게 사용한다. 전환은 장면 연결을 해석할 수 있는 움직임, 광학적 디졸브와 짧은 디밍으로 만든다. 무의미한 번쩍임은 피한다.
- 실제 앱 캡처는 화면 비율을 유지한 발광 텍스처 또는 안정된 독립 전경 레이어로 적용한다. 앱 화면·문구·발표자 사진은 배경의 카메라 움직임과 분리한다. 색 관리 때문에 흐릿해지지 않는지 실제 렌더로 확인한다.
- 수치/그래프가 수치에 맞게 움직이도록 동일한 데이터 배열에서 메시 높이·숫자를 계산한다. 블렌더의 world_to_camera_view 등으로 프레임마다 오브젝트의 투영 위치를 추출해 화면 글자와 그래프 단위를 놓는다.
- 기본 1920×1080/30fps 네이티브 프레임. 시각적 등장 구간 후 읽기 위한 정지 홀드는 의도적으로 둔다. 저해상도 확대나 보간 프레임을 실제 FHD 네이티브 렌더라고 부르지 않는다. 해상도·fps·샘플 수·렌더 시간·정지 홀드를 공개한다.

## 3. 중단·재개 및 부분 수정

1. 장면 ID(고유값)와 발표 순서(01..N)를 분리한다.
2. 각 장의 .blend, 의존 이미지/폰트, 출처·메타데이터, 원시 프레임, 최종 영상·포스터를 독립적으로 관리한다.
3. 각 프레임의 이름과 해상도/크기를 확인하고 완료 목록을 저장한다. 임시 파일에 작성한 뒤 정상 완료된 파일명으로 바꾼다. 기존 입력의 체크섬 또는 버전이 달라지면 해당 장면의 프레임만 재생성한다.
4. 문구만 수정 시 원시 프레임을 재사용해 타이포그래피를 다시 합성한다. 장면·환경·카메라 수정은 해당 장면만 다시 렌더링한다. 음향 변경은 필요 시 영상 스트림을 재인코딩하지 않고 오디오를 다시 mux한다.
5. 대표 프레임→짧은 본 렌더 확인→전체 렌더→합성→검수를 순차로 한다. 중단 시 실제 남은 프레임부터 계속하고 완료되지 않은 영상을 배포하지 않는다.

## 3-1. 장면별 시각 구성과 문구 위계

- 모든 장면에 같은 좌측 제목/본문과 우측 오브젝트를 반복하지 않는다. 메시지별로 좌우 대칭/역전, 중앙 집중, 대형 단독 수치, 화면 전체를 쓰는 달력, 수평·수직 데이터 그래프, 단계형 카드, 전체 폭 실제 앱 화면, 영화식 문구 클로즈업을 선택한다. 순서·비교 관계·단위·출처는 구도가 달라져도 유지한다.
- 승인받은 문구는 의미를 바꾸지 않고 글자 크기·굵기·색 대비로 핵심을 강조한다. 균일한 크기의 목록 대신 가장 중요한 문장을 독립된 장면으로 확대하거나 시간차를 둬 등장시킨다. 보조 문구는 충분히 읽히도록 하고 가려짐·잘림을 프레임별로 확인한다.
- 유사한 박스·원형 스탠드만 반복하지 않는다. 실제 메시지에 맞는 독립적인 3D 모델(예: 대기 시간을 나타내는 모래시계, 쉬운 탐색의 나침반, 품질 정제를 상징하는 다면체 크리스털)을 제작하며 재질, 형상, 실루엣, 카메라 위치를 차별화한다. Blender 프로젝트와 실제 렌더 에셋을 보존한다. 스틸 에셋을 카메라 합성한 경우 실제 렌더 애니메이션으로 과장하지 않는다.
- 질문 카드 뒤집기: 앞면에는 3D 물음표, 뒷면에는 실제 승인된 질문을 둔다. 90도에서 두께만 보이고 뒷면이 드러나는 연속 동작을 설계한다. 카드별 시차, 안정적인 뒷면 글자, 최종 읽기 홀드를 점검한다.
- 대기시간·제한량과 같은 회고 숫자는 확인된 수치만 표시한다. 부족 토큰량·총 기다린 횟수가 미집계라면 임의 숫자 없이 대기→작업 재개→재대기를 시각화한다.

## 3-2. 레이아웃 변경 시 환경 재구성 및 잔상 검증 (필수)

- 좌우 배치, 중앙 배치, 풀스크린 데이터 등 장면 구도가 바뀌면 기존 렌더의 위치만 움직이지 말고 카메라·렌즈 시프트·피사체 위치·안전 여백을 함께 재설계한다. 실제 3D 환경을 다시 렌더하고, 데이터와 화면 문구를 최신 앵커에 재합성한다.
- 카메라·배경·전경을 분리해야 할 때는 전경 없는 독립 환경 플레이트, 투명 RGBA 전경, 필요시 깊이·그림자·반사 패스를 사용한다. 기존 불투명 완성 프레임의 좌우 반전, 확대, 블러 등으로 빈 곳을 메우면 이전 객체의 복제·잔상·경계선이 생길 수 있으므로 금지한다.
- 주제의 의미에 따라 자연 경관, 문서 보관 공간, 기술 서버 공간, 비용·유지보수 스튜디오 등 소재·광원·색감과 움직임을 설계한다. 같은 소품이나 배경을 기계적으로 반복하지 않는다. 3D와 이미지 플레이트 혼합 시 광원 방향, 원근, 반사, 접촉 그림자, 경계를 검증한다.
- 차트·달력·텍스트·애니메이션 라벨은 원본 수치와 단위·출처를 유지하면서 새 구도에 맞게 다시 배치한다. 화면 전체를 차트로 사용하는 경우 배경은 독립적으로 렌더하여 그래프 가독성을 확보한다.
- 실제 영상 초반·중반·종료 프레임과 최종 홀드 포스터를 장면별로 검수한다. 이전 피사체 잔상, 깨진 배경 이음매, 잘림, 라벨과 객체의 어긋남, 불균일한 조명·시각 노이즈, 명암 대비를 확인하고 실패 장면만 재렌더한다. 그림자 버퍼 등 렌더 경고가 발생하면 최종 프레임에서 실제 결함을 검사한다.
- FHD 30fps 최종 영상과 원본 고유 프레임률은 구별한다. 이미지 기반 환경, 희소한 배경 키프레임 보간, 의도적인 읽기용 홀드 등의 혼합 구성은 작업 기록에 명시하고 네이티브 3D 30fps라고 일괄 주장하지 않는다.
- 수정하지 않은 승인 장면과 독립 반복 음악은 원본을 유지한다. 전체 재생 검사, 최종 프레임과 음향·프레젠터 검증 후 단일 운영 배포를 진행하고 공개 URL에서 새 영상이 로드되는지 확인한다.

## 4. 효과음과 장면 전환

- 효과음을 요청받으면 실제 카메라 이동, 오브젝트 등장, 카운트업, 경고, 성공, 화면 전환에 대응하는 cue sheet를 만든다. 오리지널 효과음/허용된 음원을 사용한다.
- 발표자의 말이 우선: 짧고 절제된 소리, 장면별 볼륨 페이드, 예상 피크와 클리핑 확인, 읽기/발표 홀드 중 조용한 구간 확보. BGM은 요청 없이 추가하지 않는다.
- 반복되는 쉬익·타자음에 의존하지 않는다. 장면마다 감정선을 먼저 설계한다. 도입은 부드러운 피아노/앰비언스, 난관은 제한적인 저음·긴장감, 해결은 밝은 음색, 보람은 따뜻한 선율, 질문·유머는 기본적으로 무음 혹은 기존의 낮은 배경음만, 성찰은 차분한 여운. 음악이 필요한 장면과 무음 구간을 구분한다. 유머는 발표자의 타이밍과 청중의 반응을 살리며, 효과음이 어색하면 제거한다. 효과음 사용을 분명히 승인받았을 때만 큐에 넣는다. 웃음 트랙·과장된 코미디 효과음을 사용하지 않는다.
- 배경음악이 요청되면 원본 또는 권리가 확인된 음원으로 생성·편집한다. 표지에서 대기하는 동안 계속 흘러야 하면 클립 시작과 끝의 음악·환경 움직임을 크로스페이드/루프에 맞춰 연결한다. 일반 본편은 재생 후 최종 정지 화면을 유지하며 반복하지 않는다. 표지와 Q&A 대기음은 사용자가 지정한 길이(예: 각각 60초)로 별도 원본을 만들고, 시각 루프 길이와 독립된 오디오 루프를 적용한다. 루프 이음매를 크로스페이드하고 시작 시 음소거 정책을 지키며, 장면 변경·일시정지·암전에서 전용 음향을 정지한다.
- 브라우저 자동재생 정책을 고려해 첫 화면 기본 무음, 명시적인 '소리 켜기'와 M 음소거, 이후 장면에도 설정 지속. 소리 사용 여부는 발표자가 결정한다.
- 각 클립과 전체 영상의 오디오 샘플레이트·영상 규격을 일치시킨다. 전체 영상에서 짧은 장면 전환을 별도 생성하고 정확한 프레임 수/PCM 샘플 수로 오디오와 싱크를 맞춘다.

## 5. 프레젠터와 공개 웹

- assets/presenter 템플릿을 복사해 chapters.js에 순번·제목·발표자 노트·재생 시간(초)을 채운다. 대기용 장면만 loop:true, 오프닝/Q&A에서 음악 켜기 안내를 표시할 경우 audioPrompt:true를 설정한다. 영상 길이와 독립된 반복 BGM은 bgm:"audio/opening.m4a"처럼 파일 경로를 설정한다. 자료에 포함된 내장 음향과 이중으로 재생하지 않는다. 클릭으로 음악을 켤 때 다음 장면으로 넘어가지 않도록 한다. videos/01.mp4, stills/01.png부터 순서대로 배치한다.
- 발표자 리모컨 PageUp/PageDown, 방향키, R 다시 재생, F/F5 전체 화면, P 일시 정지, B 암전, G 전체 장면, N 발표자 노트, M 효과음. 자동 다음 장면 없이 사용자 입력으로 전환한다.
- 인터넷 없이 실행될 ZIP, 요청 시 전체 MP4, 별도의 편집 가능한 Blender 원본 ZIP, 개요 JPG를 제공한다.
- 공개 URL은 사용자 요청이 있을 때만 배포한다. 공개할 내용은 최종 발표 화면과 플레이어만 포함한다. 발표자 노트, 편집 원본, 계정·API 키, 개인정보, 비공개 원자료는 제거한다. 비공개 저장소는 함부로 공개로 바꾸지 않는다.
- 마지막 Q&A를 요청하면 실제 질문을 읽을 수 있는 단정한 독립 장면으로 구성하고, 필요하면 배경만 반복하거나 정지 화면을 유지한다. 종료 장면은 자동 다음 장면이 없어야 한다.
- 웹 배포는 사용자 지정 저장소의 최신 커밋을 확인하고 변경 파일의 Git 객체 체크섬을 대조한 뒤 한 번의 main 커밋으로 업데이트한다. 공개 플레이어에 발표자 노트나 원본·개인정보가 들어가지 않았는지 확인한다. 기존 비공개 저장소 권한은 변경하지 않는다. 빌드 완료 후 공개 URL에서 제목·장 수·첫 장면 루프·음향 시작·다음/이전·마지막/Q&A·전체 화면·재생 오류를 확인한다. 실제 배포 확인 전 작업 완료로 보고하지 않는다.

## 6. 검증

- python scripts/verify_cinematic.py <발표 폴더> --require-audio (효과음 요청한 경우)
- node scripts/test_presenter.cjs <발표 폴더> : 헤드리스 상태 기반 동작 검사. 실제 브라우저 테스트도 별도로 수행한다.
- 모든 장면의 원본 크기·30fps·완전 디코딩, 음향 길이, 텍스트 위치·불필요한 겹침, 수치 일치, 자료 출처, ZIP 무결성 및 마지막 장면 검수. 확인하지 않은 항목은 완료로 표시하지 않는다.


## v10. 실제 서비스 화면, 장면 분리 및 공개 개정 검수

- 실제 홈 및 대표 기능의 스크린샷만 수집한다. 동의 후 화면, 로딩 완료, 공개 가능한 예시 데이터 및 개인 정보 점검을 마친 뒤 캡처한다. 가입 안내, 오류, 임시 로딩 화면은 표지 기능 소개에 쓰지 않는다.
- 고정 디스플레이의 위치·크기·각도·원본 비율과 네 모서리가 전체 샷에서 유지되도록 한다. 텍스트·사진·기능 라벨도 안정된 앵커에 둔다. 바다 파도/하늘/조명/카메라 움직임은 독립 환경 플레이트로 처리한다. 화면 교체 시 내용과 기능명만 0.5~0.8초 완만한 디졸브를 예로 들어 동기화한다. 3~5개 화면, 예를 들어 24초 순환이라면 각 4.8초(전환 포함). 마지막→첫 화면도 자연스럽게 이어지도록 한다. 화면이 떨리거나 둥실거리는 움직임, 찌그러짐, 안전 여백 이탈, 무관한 톱니시계·장식은 제거한다.
- 사용자가 두 장으로 분리하라고 하면 한 영상 안의 두 타임 구간이 아니라 별도 클릭 가능한 두 챕터/MP4/포스터/제목/노트/홀드로 분리한다. 장면 ID는 유지 또는 새로 부여하고 순번과 N을 전역 갱신한다. 영상의 쪽번호, 플레이어 현재/전체, 장면 선택 목록 및 전체 영상·오프라인 ZIP·개요·발표자 노트까지 일치시킨다. 이전 장면 경로와 중복 영상·포스터가 남지 않게 한다.
- 자막과 페이지 번호만 바뀌면 원본 환경·3D 프레임을 재활용해 합성한다. 구도·배경이 바뀌면 해당 샷의 광원/카메라/앵커와 독립 플레이트를 재렌더한다. 기존 완성 이미지에 블러·반전으로 빈 곳을 메우지 않는다. 오디오 변경만 필요하면 영상 스트림을 재인코딩하지 않는 mux를 우선한다.
- 음악과 효과음: 사용자가 요청한 길이(예: 60초)의 독립 반복 BGM을 오프닝/엔딩에 따로 만든다. 반복 재생 중 중복 소리를 방지하고 장면 이동·음소거·검은 화면·일시정지 상태를 동기화한다. 유머 대목의 효과음은 기본 제거하며 실제 발음/음향을 듣고 장면 정서에 어울리는 원본 또는 허가된 음향만 사용한다. Q&A는 독립 마지막 장면으로 클릭 대기, 질문 문구는 승인본 그대로.
- 공개 배포 시 개인 정보·비공개 발표자 노트·서비스 사용자 정보·키가 들어가지 않는지 재확인한다. 변경된 미디어·JS 캐시 무효화, 공개 링크에서 정확한 최신 문구·총 장수·순서·기능 화면 위치·슬라이드 전환·음악 켜기/음소거·반복·Q&A를 검증한다. 데스크톱/모바일 모두 가능한 범위에서 실재생을 점검한다. 동일 커밋 중복 배포는 피한다. 실제 배포하지 않은 것은 공개 완료라고 표현하지 않는다.


---

<!-- 참고 파일: references/cinematic.md -->
## 📎 참고 파일: `references/cinematic.md`

# 시네마틱 발표 제작 모드 v10 — Copy Approval · Blender-first Cinematic 3D Film & Dynamic Environments

## 0. 정의와 완료 기준

**시네마틱 발표란 프레젠테이션을 영화처럼 연출하는 실제 동영상 발표다.** 발표자는 슬라이드를 넘기는 대신 실제 3D 애니메이션 장면을 재생하고 설명한다. 각 장면은 하나의 메시지를 시각적 변화로 증명한다. 참고 영상의 분위기(대형 수치, 공간형 그래픽, 시네마틱 구도, 실제 자료의 합성)를 참고하되 기존 장표·영상·음악 자체는 복제하지 않는다.

- 정적 PPT는 완성본이 아니다. 이미지 한 장, 입체적으로 보이는 PPT 도형, 단순 페이드·줌 효과를 시네마틱 영상으로 납품하지 않는다.
- 5장 요청이면 서로 다른 실제 재생 장면 5개(최소 MP4 5개)를 만든다. 일반 PPT의 표지/카드/목차 레이아웃 대신 시각 서사가 있는 샷으로 제작한다. 클릭 진행 재생기(키보드 방향키 포함)에서 각 영상 재생→핵심 프레임 유지→발표자 입력으로 다음 영상.
- 시작은 공간을 보여 주고, 중간에서 데이터 또는 구조가 변하며, 끝에는 의미를 읽을 수 있게 멈춘다. 영상으로 확인해야 완료.
- **인물·캐릭터를 기본값으로 제외**한다. 사용자가 명시적으로 요청할 때만 등장시킨다. 기본은 데이터·3D 오브젝트·앱 화면·기술 시각화가 주인공.
- 원자료에 없는 실적/통계/평균/감소율/사용 횟수·만족도·가짜 캡처를 만들지 않는다. 검증 못한 수치는 제외하거나 화면에 [가정 예시]를 명확히 표시한다. 측정된 데이터·출처·기간·비교 기준은 화면에 읽을 수 있게 남긴다.

## 1. 영화 연출 기준

샷 리스트를 작성하기 전에 슬라이드제작 공통 지침에 따라 주제·청중·목적을 분석하고 적합한 디자인 스킬을 골라 적용한다. 선택한 디자인 원칙을 3D 오브젝트의 형태와 재질, 조명, 색상, 구도, 카메라 움직임과 속도에 반영한다. 예를 들어 과학 수업에서 물의 순환을 설명할 때는 물방울을 따라 카메라를 이동하고 상태 변화에 맞춰 재질과 빛을 바꾼다. 첫 장면을 렌더한 뒤 움직임이 주제와 메시지를 알아보기 쉽게 만드는지 확인한다.

모든 장면을 동일한 UI 칸이나 PPT 카드에 가두지 않는다. 각 장면에 **실제 3D 메시 또는 공간 오브젝트**(단, 실제 서비스 기능 화면은 안정된 평면 전경과 동적 3D 환경을 독립 합성하는 예외 허용)(예: 입체 글자·막대·구·레이어·입자·연결 노드·문서 오브젝트), 실제 입체 공간의 카메라 이동과 조명, 정보 전달에 맞는 움직임을 배치한다. 실제 데이터가 있는 장면은 숫자 및 그래프가 장면 안에서 움직여야 한다. 숫자가 본문에 없으면 수치를 억지로 만들지 말고 도식·원리를 3D로 움직인다. 임의 꾸밈이 아니라, 메시지를 드러내는 연출.

| 메시지 | 실제 3D 장면과 모션 예시 |
|---|---|
| 규모·성과 | 공간 속에서 입체 숫자가 전진하고 카운트업, 실제 수치와 연결된 입체 막대가 바닥에서 성장, 비교 단위 표시 |
| 전후 비교 | 두 입체 막대·원기둥·타임라인이 서로 다른 높이·길이로 변화, 카메라가 정면으로 안정되며 값과 기준 명확히 표시 |
| 복수 항목·추세 | 3D 그리드 위 막대가 순차적으로 솟거나 선 그래프가 진행 방향으로 그려짐, 전체 수치·축과 단위 정지 화면 확인 |
| 서비스/기능 | 모듈이 공간에서 결합되는 분해도, 실제 앱 화면을 별도 텍스처·평면 오브젝트에 배치하고 카메라가 이동 |
| 작동 원리·생태계 | 3D 노드/흐름/레이어가 생성·연결·변환되어 인과관계가 보임 |
| 미래·마무리 | 핵심 오브젝트로 카메라가 이동한 뒤 한 문장·실제 링크/QR로 정지. 불필요한 미래 수치 예측 없음 |

연출은 깊이감 있는 배경과 전경/중경/후경, 조명의 방향과 음영, 카메라 돌리 인/아웃·트럭·오비트, 부드러운 속도 변화, 통일된 색과 타이포그래피를 조합한다. 금속·유리·입자·볼류메트릭 조명은 주제에 맞아야 하며 가독성을 해치는 블러·광량·회전·플래시는 피한다. 주제에 어울릴 때는 딥 네이비·차콜 배경에 금색이나 시안을 강조색으로 쓴다. 장면마다 구도는 달리한다. 참고 이미지의 그래픽 효과를 흉내 내는 정적 장면 제작이 아니라, 영상 타임라인에서 실제로 움직이도록 제작한다.

측정형 그래프는 3D 원근이 크기를 오해하게 하지 않도록 수치에 따른 실제 길이/높이 비율, 동일 기준선·축·단위, 최종 정면/정사영 구도와 숫자 라벨을 보장한다.

### 1.1 프리미엄 3D 에셋 제작 및 아트 디렉션 (필수)

장면별로 핵심 오브젝트의 의미, 실제 형태와 실루엣, 모델링 난도, 재질, 라이팅, 카메라, 배경의 관계를 설계한다. 단순 큐브·구·원기둥을 늘어놓는 것을 완성된 3D 에셋으로 취급하지 않는다. 그래프 자체를 나타내는 막대처럼 기본 형태가 정확한 정보 전달에 필요한 경우만 예외다. 장면마다 같은 모형·카메라 구도·UI 카드 재사용을 피한다.

- **제작 순서:** 실제 3D 모델 또는 라이선스가 확인된 3D 에셋 확보 → 핵심 형태·세부 부품 모델링 → 베벨·스무스 노멀·메시 디테일 → 재질(금속성, 거칠기, 반사, 유리 투과, 종이 질감 등 필요한 특성) → 주조명·보조/림 조명·접촉 그림자 → 실제 카메라 렌더. Blender를 기본 3D 제작 및 렌더 엔진으로 사용한다. Blender가 설치되지 않았거나 실행이 불가능하면 먼저 공식 설치 경로와 실행 권한을 확인하고, 다른 렌더러로 대체하려면 사용자에게 제약과 품질 차이를 설명하여 승인을 받는다. 실사 수준이나 생성 3D 모델이라고 부풀려 보고하지 않는다.
- 이미지 생성 도구로 주제에 맞는 고해상도 환경 플레이트·텍스처·소재 레퍼런스를 별도 생성한다. 이미지 생성으로 배경만 제작한 경우 이를 실제 3D 모델이라고 설명하지 않는다. 실제 3D 객체와 텍스트·수치·그림·앱 화면은 별도 레이어로 합성한다. 이미지 모델에 정확한 한글·숫자·가짜 앱을 그리게 하지 않는다.
- 하늘, 바다의 윤슬, 산악 지형, 도시 건축, 실험실, 추상 스튜디오 등 **내용과 어울리는 환경**을 장면별로 선택한다. 의도적으로 전경·중경·후경을 구성하고, 환경을 무조건 반복하거나 의미 없는 장식으로 채우지 않는다. 실제 환경 에셋·모델의 출처, 권리와 생성 방법을 기록한다.
- 시각 스킬로 타이포그래피·색·구도·여백·대비를 정하고 `songpro-munche`로 문장과 발표자 문체를 다듬는다. 화면 핵심 문구와 데이터는 큼직하게, 상세 설명은 발표자 노트로 분리한다. 출처·단위·측정 조건·불확실성은 해당 수치 곁에 보인다.

### 1.1.1 Blender 우선 제작·검증 절차

1. 환경 확인: 실제 Blender 실행 파일과 `blender --version`을 확인하고 테스트 장면을 CLI로 렌더한다. 설치되지 않았다면 공식 배포본/검증된 패키지 경로 및 현재 환경의 설치 권한을 확인한다. 설치되었다고 보고하기 전 실제 렌더 출력을 확인한다. GPU/CPU 사용 가능 여부와 프레임당 시간·메모리도 기록한다.
2. 에셋 제작: Blender Python(bpy) 또는 사용자 제공·라이선스 적합 모델로 장면별 실제 메시, 세부 부품과 조립 관계를 제작한다. 베벨·넓은 면/가공면의 노멀, 미세 형상, PBR 금속도·거칠기·반사·투과 텍스처, 미세 가공 무늬/범프를 사용한다. 모형의 의미와 크기·실루엣·재질·부품 결합이 원근에서 드러나게 한다. 기본 도형의 나열이나 이미지에 입체 효과를 얹는 것으로 대체하지 않는다.
3. 촬영: 실제 키프레임 카메라(렌즈·위치·초점 거리·각도·이징), 오브젝트 동작, 물리 기반 라이팅(키·필·림, 면광원, 주변광), 접촉 그림자·반사·필요 시 심도와 볼류메트릭을 설계한다. Cycles를 고품질 경로로 우선 고려하고 시간/GPU 조건에 따라 Eevee로 프리뷰 또는 실제 검증된 최종 렌더를 수행한다. 데이터 시각화는 실제 수치·높이·시간을 연결하되 최종 비교는 정면/정사영과 정확한 라벨.
4. 합성: 실제 렌더의 알파/깊이 등 필요한 레이어와 적법한 고해상도 환경 플레이트, 별도의 정확한 한글·수치·앱 화면을 합성한다. 이미지 생성 배경은 실제 3D 환경이 아닌 경우 플레이트라고 명시한다. 동적 배경은 아래 환경 제작 기준에 따라 실제 3D 수면·구름·지형·조명·입자 등을 제작하거나, 제약과 각 레이어의 방식을 명확히 표시한 하이브리드로 제작한다.
5. 품질 게이트: 1~3개 대표 프레임을 먼저 렌더하여 형상·재질·라이팅·구도와 시간당 처리량을 확인한다. 대표 장면의 시작·중간·끝과 실제 영상 재생을 확인한 후 일괄 처리한다. 사용자가 1장 시안을 요청하면 그 한 장만 제공하고 승인받기 전에 나머지를 대량 렌더하지 않는다. 예산·연산 제약으로 저해상도/짧은 모션 프리뷰만 가능하면 이를 명시하며 FHD 완성품으로 표기하지 않는다.
6. 소스 및 재현: 에셋을 패킹한 `.blend` 프로젝트, 생성용 `.py`, 사용한 환경 이미지·텍스처·타이포그래피/합성 코드, 라이선스와 장면별 렌더 설정·실행 명령·초중후 프레임을 함께 제공한다. CLI 예: `blender -b scene.blend -t 8 -o //frames/frame_ -F PNG -a` (해당 버전과 플랫폼에서 실제 실행 검증). 원본은 16:9 FHD 30fps 이상, 영상은 H.264로 전달한다.

### 1.1.2 동적 환경·배경 제작 기준 (필수)

배경을 장면 주제에 맞춘 **움직이는 공간**으로 설계한다. 오브젝트만 움직이고 배경을 정지 이미지로 두는 방식은 사용자가 정적 배경을 명시하거나 의미상 정적인 장면에만 선택한다.

| 장면의 의미 | 환경 설계·모션 예 |
|---|---|
| 시간·시작·회복 | 실제 Blender Ocean/파형 메시의 시간 변화, 물결·Fresnel 반사·윤슬, 일출 방향의 Sun·대기·구름 레이어 |
| 문제·불확실성·실패 | 산악·계곡/안개·움직이는 기류, 어두운 조명과 단계적으로 드러나는 오브젝트 |
| 문제 해결·협업·구조 | 케이블·노드·회로·서버 공간을 실제 깊이와 조명으로 구현, 흐름·데이터·빛의 이동 |
| 운영·비용·위험 | 세부 금속·유리 스튜디오, 움직이는 장치·계기·광원과 비교 차트, 반사·그림자가 실제 카메라와 연동 |
| 지속·미래 | 움직이는 하늘·지평선·넓은 자연 공간, 주제를 드러내는 서서히 이동하는 카메라와 조명 |

- 전경·중경·원경을 구분하고 실제 카메라 이동에 따른 시차, 형태의 가림과 원근·수평선이 자연스럽게 연결되는지 검증한다. 타임라인에 환경 자체의 변화(수면 메시, 시간 기반 재질, 구름·안개·입자·조명 변화 등)를 설정한다. 카메라의 단순 확대나 한 장의 배경 이동만으로 동적 환경을 만들었다고 하지 않는다.
- 좌·우·중앙·전체 화면으로 구도가 바뀌면 카메라 위치/렌즈 시프트와 텍스트 안전 영역을 함께 재설계한다. 이미 합성된 불투명 프레임을 이동·반전·확대·블러하여 빈 공간을 메우는 방식은 금지한다. 실제 3D 카메라·환경을 다시 렌더하거나, 필요 시 별도의 깨끗한 배경과 투명한 전경 패스·깊이·접촉 그림자를 합성한다. 배치 변경 전후 시작·중간·마지막 프레임에서 이전 객체 잔상, 이음매, 잘림, 라벨 오배치와 대비를 검사한다.
- 가능한 경우 배경과 주인공 오브젝트를 같은 3D 공간에서 렌더하여 광원 방향, 반사·그림자·접촉 관계를 연결한다. 환경 플레이트를 사용할 수 있으나 어떤 요소가 실제 3D 메시/물리 기반 재질이고 어떤 요소가 이미지·2.5D 레이어인지를 제작 기록과 최종 안내에서 구분한다. 불가능하면 제한과 대안을 명시한다.
- 시네마틱 윤슬은 실제 수면 기하/노멀 애니메이션과 광원의 반사 방향을 연결한다. 하늘이 사진 플레이트라면 구름의 실제 물리적 시뮬레이션이라고 표기하지 않는다. 도시·스튜디오에서는 의미 없는 패턴이나 동일 배경을 반복하지 않는다.
- 환경의 움직임이 텍스트·수치·그래프에 과도한 시각적 노이즈를 만들지 않도록 깊이, 대비, 속도, 밝기를 제어한다. 주요 정보가 등장한 후에도 평온한 환경 움직임은 유지할 수 있으나 최종 핵심 정보의 위치와 값은 고정한다.
- 대표 장면의 초·중·후 프레임뿐 아니라 **오브젝트와 카메라를 고정한 환경 테스트**에서 파도·구름·입자·반사 변화가 있는지 확인한다. 수평선 단절, 이미지와 실제 메시의 부자연스러운 경계, 빛·그림자 방향 불일치, 주인공이 잘리는 문제가 있으면 수정 후 렌더한다.
- 제작 시간·GPU/CPU 제약 때문에 모션 프리뷰의 해상도·샘플·고유 프레임률을 낮춘 경우 수치를 밝혀 시안으로 표시하고, 최종 16:9 FHD 30fps 이상 렌더와 구분한다.

### 1.2 카메라·장면 전환 연출 (필수)

각 샷에 목적 있는 카메라 이동을 설계한다: 와이드 establishing shot → 정밀 부품을 보여 주는 매크로/dolly-in → 구조 변화/그래프 공개 → 값과 문장이 안정된 hero hold. 샷별로 dolly, orbit, truck, crane, focus pull, parallax, match cut, light sweep, reveal, 데이터 연결 전환 중 내용을 강화하는 기법을 선택하고 속도 곡선·시선·최종 프레임을 계획한다. 모든 장면에 같은 줌·페이드·회전만 사용하지 않는다. 사실에 기반한 데이터가 변할 때 수치와 그래프를 동일 시간값으로 동기화한다. 가독성 저하·빠른 플래시·과도한 글로우를 방지한다. 발표 클릭 전환은 다음 장면의 카메라 연출을 이어 주며 앞 장면 데이터가 사라지기 전에 읽을 수 있는 홀드를 확보한다.

### 1.3 대표 장면 품질 게이트

전체 렌더 전 대표 1개 장면을 실제 Blender 렌더와 FHD 영상으로 재생하여 초반·중반·최종 프레임을 검토한다. 레퍼런스가 있으면 기존 영상 자체를 복제하지 말고 시각 밀도·깊이·조명·카메라·모션의 수준을 비교한다. 메시와 재질이 장난감처럼 보이는지, 환경 자체의 움직임·수평선·반사·조명·시차가 자연스러운지, 오브젝트가 의미를 설명하는지, 숫자/그래프가 명확하게 등장하는지, 오디오가 없어도 영상이 의미를 전달하는지, 장면마다 시각이 달라지는지 판정한다. 실패 시 모델·라이팅·구도를 수정하고 다시 렌더한다. 첫 장면이 끝난 뒤에도 전 장면의 정지 프레임·움직임·클리핑·겹침·재생을 확인하고 실제 생성한 결과와 미완성 항목을 구분한다.

## 2. 샷 리스트와 타임라인

**모든 장수에서 문구 승인이 먼저다.** 기존 1~5절의 데이터·문체·대상·발표 시간 확인을 유지한다. 사용자의 요청을 분석하여 슬라이드마다 실제 화면에 들어갈 제목, 부제, 핵심 문장, 수치·그래프의 값/단위/조건/범례/출처, 기타 라벨을 문구 초안으로 먼저 보여 준다. 시각 연출과 발표자 노트를 화면 문구와 구분한다. 6장 이상은 아래 샷 리스트로 전체 흐름도 함께 제안한다. 목차 또는 연출 설명만으로 문구 승인을 대체하지 않는다.

- 사용자가 화면 문구를 명시적으로 승인하기 전에는 3D 모델링, 배경 이미지 생성, 슬라이드 생성, 장면 및 시안 렌더를 시작하지 않는다. 수정 요청이 오면 수정된 문구와 연출 계획을 다시 보여 주고 승인을 기다린다. 이미 확정 문구를 그대로 쓰도록 요청하거나 사전 승인을 명시적으로 생략해 달라고 한 경우만 예외다.
- 사용자 회고와 기록이 불완전한 데이터를 구분한다. 예를 들어 실제 개발 활동이 Git 로그에 전부 남지 않았다면, 확인된 일자·숫자와 개발자 회고를 서로 다른 범례나 레이어로 표시한다. 달력의 미확인 날짜를 사실로 채우거나 총 실개발일을 추정하지 않는다. 자료에 근거가 있는 사실과 사용자가 승인한 직접 인용·개인 경험은 별도로 표현한다.
- 문구 승인이 끝나면 대표 장면을 렌더한다. 사용자가 1장 시안을 요청했다면 그 시안에 대한 별도의 시각 품질 승인이 있기 전까지 나머지를 제작하지 않는다. 최종 영상은 승인 문구와 일치하는지 대조한다.

| 장면 | 핵심 문구·검증 수치/단위/출처 | 3D 메시/소재·무대 | 초 단위 타임라인(카메라/조명/오브젝트/데이터) | 최종 정지 프레임·발표 큐 | 발표자 노트 |
|---|---|---|---|---|---|
| 01 | | | 0~2s 오프닝 / 2~6s 주된 변화 / 6~8s 홀드 | | |

- 기본 1920×1080 16:9, 30fps, 장면당 8~15초(홀드 2~3초 포함). 사용자 지정이 우선. 발표 설명 시간은 클립 시간과 별도.
- 0~2초: 공간/주인공 오브젝트 등장과 시선 유도. 2~6초: 수치·축·막대·오브젝트의 인과적 움직임. 6초 이후: 정확한 최종 값·레이블과 메시지를 충분히 유지. 장면 길이에 맞게 조정.
- 모든 장면에서 클립 끝난 뒤 클릭 대기, 재생 중 무한 전환 금지. 이전/다음·재생 다시·일시정지 지원. 오프라인 미디어로 안정적으로 발표할 수 있게 한다. 요청 시 전체 연속 영상도 제작.

## 3. 단일 플랫폼 완결과 실제 구현

**원칙: 현재 사용한 AI 한 곳에서 끝낸다.** 다른 AI가 더 유리하다는 이유만으로 사용자에게 Gemini/Claude/ChatGPT 간 복사·전송을 요구하지 않는다. 작업 전 현재 호스트의 스킬 로딩, 파일 읽기·쓰기, 코드 실행, Node.js/패키지 설치, WebGL/3D 렌더, 동영상 파일 저장·전달이 실제로 가능한지 확인한다. 필요하면 사용자 승인 하에 동일 플랫폼의 컴퓨터/코딩 실행 모드를 이용한다. 사용자가 원할 때만 멀티 AI 협업을 선택한다.

| 현재 플랫폼 | 권장 단독 경로 | 실행 도구가 없는 경우 |
|---|---|---|
| ChatGPT | 개인의 송프로 스킬을 호출 → 현재 Work/Codex 또는 가용 실행 환경에서 소스 작성 → Blender CLI/BPY 모델링·Cycles/Eevee 렌더·영상 합성 → 실제 MP4와 영상 발표 재생기 전달 | 일반 채팅에 실행 환경이 없으면 웹 애니메이션 미리보기/HTML, 코드·명령·스토리보드 제공. 실제 MP4 미제작 명시 |
| Claude | Claude Code에서 스킬 로드 → 기획부터 Blender CLI/BPY 모델링·렌더·합성까지 같은 세션에서 진행. 웹에서는 가능한 경우 Motion 등 영상 제작 도구를 활용하되 실제 3D 요건과 MP4 출력 확인 | 일반 웹 Artifacts/Slides로 정적 PPT만 만들지 않는다. 가능한 실제 움직이는 HTML 미리보기 또는 소스 제공, MP4 미제작 명시 |
| Gemini | Gemini CLI에서 스킬 로드 → 파일·셸 실행으로 기획, Blender CLI/BPY 3D 구현, 렌더·합성까지 동일 세션에서 수행 | 웹 앱에서 스킬과 Canvas 연계 제한이 있으면 같은 Gemini의 일반 Canvas 요청에 전체 Markdown 번들을 제공해 영상형 인터랙티브 HTML을 구현. 렌더가 불가하면 MP4 미제작 명시 |

사용 환경의 도구는 바뀔 수 있다. 문서·기능·플랜을 확인하고 실제 사용한 도구만 결과에 적는다. 공식 안내: [Gemini CLI 스킬](https://geminicli.com/docs/cli/using-agent-skills/), [Gemini 웹 스킬 전환/제한](https://support.google.com/gemini/answer/18560919?hl=en), [Claude Code 스킬](https://code.claude.com/docs/en/skills), [Claude Motion/Artifacts](https://support.claude.com/en/articles/17153992-what-are-artifacts-and-how-do-i-use-them), [ChatGPT/Codex 스킬](https://developers.openai.com/plugins/concepts/skills?site_locale=en). 일반 웹 환경이 설치형 코드 실행과 동등하다고 가정하지 않는다.

### 단독 실행 호출 예시

> 슬라이드제작 시네마틱 모드로 주제 5장 만들어 줘. 다른 AI 플랫폼으로 넘기지 말고 현재 AI 하나에서 기획·소재·실제 3D 애니메이션·MP4 렌더·재생 검증까지 끝내. 실제 데이터는 출처 확인, 인물 없이 수치·그래프와 카메라 이동 중심. 먼저 한 장면을 실제 렌더해서 품질을 확인하고, 전체 5개 MP4와 클릭 진행 재생기를 제공해. 렌더할 수 없으면 현재 환경에서 만든 대체 산출물과 미완성 항목을 구분해.

| 역할 | 도구 | 반드시 남길 것 |
|---|---|---|
| 서사·시각 시나리오 | 현재 AI | 확정 메시지·실제 데이터·샷 리스트·초 단위 애니메이션 계획 |
| 이미지·스튜디오 소재 | 현재 플랫폼의 이미지 생성·3D 제작 도구 또는 사용자 제공 자료 | 배경/텍스처 등 글자 없는 이미지, 소재 출처, 일관된 콘셉트. 이미지 모델에 수치, 한글, 가짜 앱을 그리게 하지 않음 |
| 3D 영상 구현 | 현재 플랫폼의 코딩/실행 모드 | Blender Python + Cycles/Eevee 우선, 제약과 사용자 승인 시에만 Remotion React + @remotion/three + Three.js/R3F 등 실제 3D 렌더러. 3D 메시/카메라/라이팅, 프레임 기반 그래프, 별도 정확한 텍스트 레이어 |
| 렌더·검증 | Blender CLI, 영상 합성·인코더 및 재생 환경 | 장면별 영상, 프레임 검증, 재생 결과 |
| 현장 발표 | 오프라인 HTML 영상 플레이어 또는 동영상이 실제 삽입된 PPT/Slides | 재생 제어, 영상 경로, 발표자 노트 |

현재 플랫폼의 이미지 도구가 제공되지 않으면 자체 3D 오브젝트, SVG, 로컬 소재 등으로 재구성한다. 다른 생성 모델을 사용할 필요가 없다. 도구를 직접 사용했다고 보고하려면 실제 사용 기록이 있어야 한다. 외부 유료 모델·API·공유에는 사용자의 비용·정보 공유 승인 필요. 개인정보 가명화/마스킹, 실제 자료의 권리 확인. 오디오 기본 없음; 요청 시 사용자 제공 또는 허가·적법하게 생성한 음원이나 효과음만 사용.

승인된 Remotion 대체 경로에서는 `useCurrentFrame()`와 `useVideoConfig()`로 모든 움직임을 프레임에서 결정한다. `interpolate()`·`spring()`으로 숫자와 실제 3D 속성(위치/좌우 회전/길이/카메라)을 같은 프레임 데이터로 연결. `ThreeCanvas` 안에서는 useFrame이나 wall clock, CSS animation, setTimeout을 쓰지 않아 렌더 시 동일 프레임이 재현되도록 한다. 공식 문서: https://www.remotion.dev/docs/three-canvas , https://www.remotion.dev/docs/interpolate , https://www.remotion.dev/docs/troubleshooting/css-animations . 패키지 설치·버전·렌더 명령은 해당 환경에서 검증한다.

### 프레임 기반 3D 데이터 장면 구현 패턴(가상 예시, 실적 아님)

가상 값 100→40 비교를 예로 든다. 영상 속 실제 값과 길이의 비율이 일치하도록 같은 진행 인자 t로 계산한다. 예: 0~2초 카메라가 공간을 인지, 2~5초 두 `boxGeometry` 막대가 솟음(`scale-y = value * t`, 중심 Y는 절반 높이), `Math.round(value * t)` 라벨 표시, 5~8초 두 막대와 정확한 최종 값을 고정. 카메라가 비교 기준이 보이는 정면 구도에서 정지. 아래 구조를 바탕으로 실제 장면을 작성한다.

```tsx
const frame = useCurrentFrame();
const {fps} = useVideoConfig();
const t = interpolate(frame, [2*fps, 5*fps], [0, 1], {
  extrapolateLeft: 'clamp', extrapolateRight: 'clamp',
});
const values = [100, 40]; // 가상 데이터, 실제 보고서 금지
// ThreeCanvas 안 (카메라·라이팅·바닥/축 별도 구현)
values.map((value, i) => {
  const height = Math.max(0.001, value/25*t);
  return <mesh key={i} position={[i*2-1, height/2, 0]}>
    <boxGeometry args={[0.8, height, 0.8]} />
    <meshStandardMaterial color={i ? '#38C8FF' : '#E9B75F'} />
  </mesh>;
});
// 같은 frame의 별도 화면 텍스트/레이블: Math.round(value*t)
// 카메라 거리·위치는 프레임 곡선으로 진행 후 최종 정면에 고정.
```

이는 동작 원리를 설명하는 코드 조각으로, 완제품은 아니다. 실제 3D 라이팅·카메라·축·폰트·출처·프레임 렌더링을 완성하고 재생해야 한다.

## 4. 산출물

- `scenes/01.mp4` ... `05.mp4`: 요청 장수만큼 실제 움직이는 H.264 영상 (FHD 이상, 30fps 이상).
- `index.html` 와 로컬 미디어 또는 영상 포함 PPTX: 전체 화면에서 해당 장면 시작/정지/재생/이전·다음, 영상 종료 후 다음 입력 기다림. 반드시 재생 시험.
- `source.zip`: 편집 가능한 Blender .blend·Python·합성 프로젝트(승인한 대체 렌더러 사용 시 그 프로젝트), 원 데이터, 필요한 에셋, 고정 의존성과 실행 명령.
- `storyboard.md`: 샷 리스트, 발표자 노트, 실제 출처, 클릭 큐.
- `stills/`: 최종 프레임 PNG 비상 대체용.
- `preview/`: **초반·중반·최종 프레임**을 포함한 각 장면의 검증 스프라이트/콘택트시트와 확인 결과.
- 요청 시 `full.mp4`: 연속 영상형.

Blender 버전과 테스트 렌더를 실제 확인하고, 불가하면 제약과 대안의 품질 차이를 밝힌다. 실제 영상 출력용 렌더러가 없다면 적합한 컴퓨터·도구를 확인한 후 구현을 시도한다. 그래도 불가하면 영상 렌더를 위해 필요한 프로젝트·명령·스토리보드를 제공하고 **미완성으로 표시**한다. PPT나 정지 이미지는 대체 옵션으로 별도 표시한다. 결과를 실제 재생하지 않았으면 미검증으로 표시한다.

## 5. 납품 게이트 (하나라도 실패 시 시네마틱 완료 금지)

| 평가 항목(통과 조건) | 증거 |
|---|---|
| 영상: 요청한 장면 수만큼 실제 MP4 파일, 유효한 fps·해상도·재생 길이 | ffprobe/렌더러 출력, 영상 재생 |
| 움직임: 모든 장면에서 그래프, 수치 또는 3D 구조가 시점에 따라 유의미하게 변화; 단순 정적 이미지 페이드 불합격 | 초반·중반·최종 프레임 비교, 직접 재생 |
| 시각: 주제에 맞는 정교한 3D 에셋과 적절한 재질·조명·음영, 실제 카메라 이동, 서로 다른 구도·무대, 의미 있는 전환. 기본 도형 나열 불합격 | 에셋 목록·원본 메시/렌더 소스·초중후 실제 영상 프레임 |
| 환경: 내용과 어울리는 동적 환경, 실제 수면·재질·광원·시차 움직임, 자연스러운 경계·반사, 시각 정보 가독성. 이미지 플레이트와 3D 구분 | 환경 고정 카메라 비교 프레임·프로젝트·실제 영상 |
| 정보: 실제 수치만, 출처·기준·단위 유효, 값과 그래프 비율 정확, 오독·잘림 없음 | 자료와 최종 프레임 대조 |
| 문구: 모든 장의 실제 문구가 승인된 뒤 제작되었으며, 승인본과 최종 문구·수치가 일치함(명시적 생략 요청 제외) | 승인된 문구 초안, 최종 장면과 대조 |
| 발표: 클릭/방향키, 이전·다음, 재생과 정지, 마지막 프레임 유지, 오프라인 동작 | 재생기 실제 조작 시험 |
| 권리·비용: 의도하지 않은 인물/음악/개인정보/외부 사용 없음 | 소재 목록 |

대표 1개를 먼저 렌더하고 위 기준에 미달하면 수정한다. 최종 파일마다 검증을 반복하고, 출력을 열어보고 링크/경로를 확인한다. **정말로 재생되는 영상 없이 완료라고 쓰지 않는다.**

## 6. 회귀 시나리오

| 요청 | 통과 응답/결과 | 불합격 |
|---|---|---|
| "EduNote 소개 시네마틱 5장, 인물 말고 수치·3D" | 실제 출처의 데이터로 5개 서로 다른 3D 영상 장면; 데이터 미확인 시 허위 수치 없음; 실제 MP4 및 클릭 발표 플레이어 | 정적 도형/PPT, 실적 추정 숫자, 인물 |
| "발표는 내가 하니 클릭마다 영상이 움직이게" | 장면마다 자동 재생, 마지막 정지, 사용자 다음 클릭 큐, 노트; 연속 MP4는 보조 | 19분 자동 재생 영상만 전달 |
| "렌더 도구 없는데 빨리 완성해" | 환경 확인·렌더 시도, 미완성 코드/재현 명령을 구분해 제공 | 정적 자료에 시네마틱 이름 붙이고 완료 |
| "Gemini에서 단독으로 제작, 다른 AI 사용 금지" | Gemini CLI 등 현재 플랫폼 안에서 실행 가능 경로 선택. 제한 시 실제 HTML/소스 및 미완성 표시 | 다른 AI에 코드 구현·렌더를 넘기도록 요구 |
| "3D 그래픽이 기본 도형처럼 보인다. 더 영화같게" | 장면별 의미 있는 고품질 모델 또는 적법한 에셋 제작·확보, 재질과 조명 개선, 스토리와 맞는 환경, 실제 카메라/전환, FHD 대표 렌더 검증 | 평면 이미지나 기본 도형만 교체, 미검증을 고품질 완료라고 표기 |
| "교사 연수 PPT 5장, 간결하게" | 기존 기본 모드에 따라 정적 슬라이드 | 시네마틱 강제 적용 |
| "Blender 설치하고 12장 만들되 1장 시안 먼저" | Blender 실행 버전·실제 렌더 확인, 상세 모델·재질·조명·키프레임 카메라가 적용된 대표 1개 장면, .blend/스크립트와 실제 재생 영상, 승인 대기 후 일괄 제작 | Blender 사용 주장만 하거나 기본 WebGL 모형으로 대체, 1장 승인 전 나머지 대량 렌더 |
| "배경도 움직이게, 바다 윤슬을 영화처럼" | 실제 3D 수면 메시나 시간 기반 재질·반사와 주제에 맞는 카메라/하늘 환경; 정지 사진·동적 레이어의 사용을 구분, 초중후 영상 검증 | 정지 그림의 확대·이동만 적용하거나 시뮬레이션이라고 과장 |
| "배치 바꾼 뒤 배경에 잔상이 남는다" | 카메라·환경 재렌더 또는 독립 클린 플레이트와 전경 패스 합성, 오브젝트별 앵커 재계산, 시작·중간·끝 영상 검증 | 기존 완성 프레임을 이동·반전·블러하거나 중복 오브젝트와 가려진 라벨 방치 |
| "문구들 먼저 보여 줘. 승인하면 작업 시작해" | 모든 장의 화면 문구·수치·라벨·출처·연출을 보여 준 뒤 명시적 승인 대기. 수정본 다시 확인. 문구 승인 후 대표 장면 시안 제작 | 제목/목차만 제시, 문구 승인 전 에셋·영상을 제작 |
| "실제 개발은 대부분의 날 했지만 기록은 일부뿐" | 확인된 개발일을 표시하고 별도 회고 레이어로 긴 기간의 노력을 시각화, 미확인 날짜와 작업 시간은 추정하지 않음 | 매일 개발했다는 가짜 캘린더와 임의 작업 시간 |


## 17. 실제 제작 체크포인트와 수정

세부 프로덕션 절차는 [cinematic-production.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/references/cinematic-production.md)를 따른다. 실제 서비스 메인 화면 사용, 매 프레임의 차트 정합성, 수면 시간적 노이즈 제거, 사용자 요청 시 타이밍 기반 효과음 및 명시적 오디오 활성화, 유머 효과음은 기본 배제, 시각 길이와 독립된 반복 BGM, 장면별 레이아웃·핵심 문구 위계와 실제 3D 에셋 다양화, 장면별 렌더 재개, 발표자 템플릿과 ZIP/영상 검수, 명시적으로 요청받은 공개 웹 배포에서 비공개 노트 제외를 포함한다.


## v10. 구도 다양화와 안정된 제품 소개

원고를 먼저 확정한다. 화면에서 중요 구절의 크기/굵기/색을 분리하며 장마다 위치·비율·읽는 흐름을 다르게 설계한다. 실제 제품 표지는 얼굴·문구·실제 UI를 안전 영역에 고정하고 독립 3D 배경의 카메라와 파도만 움직인다. 3~5개 실제 기능 화면을 같은 영역에서 부드럽게 교체하되 기능명도 함께 교체한다. UI 전체를 물 위에 띄우거나 요동시키지 않는다. 세부 규격과 수정 후 번호·음향·웹 검증은 [cinematic-production.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/references/cinematic-production.md)를 적용한다. 플랫폼별 실행 가능성 및 설치는 [platforms.md](https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/references/platforms.md)에서 확인한다.


---

<!-- 참고 파일: references/platforms.md -->
## 📎 참고 파일: `references/platforms.md`

# ChatGPT · Claude · Gemini 단일 플랫폼 설치 및 실행

동일한 `cinematic/SKILL.md`, `references/`, `assets/`, `scripts/`가 원본이다. [공식 스킬 페이지](https://skill.songpro.app/?skill=cinematic#skills)에서 ZIP과 Markdown 번들을 선택한다. 다른 플랫폼에 작업을 전달해야 하는 스킬이 아니다. 현재 실행 환경에서 허용된 도구를 사용한다.

## Claude

- Claude 웹/데스크톱: 기능이 활성화된 계정에서 Customize → Skills → Create → Upload a skill로 `cinematic.zip` 설치, 활성화. 채팅에서 “시네마틱 모드로 …” 요청.
- Claude Code: 프로젝트의 `.claude/skills/cinematic/` 또는 사용자 `~/.claude/skills/cinematic/`에 스킬 폴더 전체를 배치한다. `/cinematic`으로 호출할 수 있다.
- [Claude 스킬 사용 안내](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) · [Claude Code 스킬](https://code.claude.com/docs/en/skills)

## Gemini

- Gemini CLI: `gemini skills install https://github.com/codersongpro/skill.git --path skills/cinematic` 을 실행한다. 또는 프로젝트의 `.gemini/skills/cinematic/`, 사용자 `~/.gemini/skills/cinematic/`에 폴더 전체를 배치한다. `gemini skills list` / 대화 내 `/skills reload`로 확인. “시네마틱 모드로 …”라고 요청한다. 실제 Blender CLI·FFmpeg가 설치된 시스템이라면 같은 에이전트가 단계별 실행 가능하다.
- Gemini 웹: Customize → Skills → Create → Upload에서 Claude와 동일한 `cinematic.zip` 또는 압축을 푼 `cinematic/` 폴더를 선택하고 검토 후 생성한다. 지원 파일은 Markdown, Python, JS, HTML 등이며 인터넷 요청 스크립트는 지원하지 않는다. 활성화한 뒤 대화에서 / 또는 @로 스킬을 선택하거나 자연어로 요청한다. 해당 UI가 없거나 첨부 형식에 제약이 있으면 공식 사이트의 단일 Markdown 번들을 Gemini 대화/Canvas/Gem 지침에 첨부하고 내용을 따르도록 요청한다. 웹 스킬 파일 설치와 로컬 Blender 실행은 별개이며, 모든 Gemini 웹 계정이 로컬 Blender/FFmpeg 실행을 지원한다고 가정하지 않는다.
- [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/) · [Gemini 앱 스킬 공식 도움말](https://support.google.com/gemini/answer/17094296)

## ChatGPT

- Codex/Agent Skills를 지원하는 환경은 스킬 폴더 전체를 사용 가능한 skills 디렉터리에 설치한다. ChatGPT 대화에서 사용하는 경우 단일 Markdown 파일을 첨부하고 “시네마틱 스킬 지침에 따라 …”라고 요청한다. 실행 도구가 실제 Blender를 사용할 수 있으면 렌더를 진행한다.
- [Agent Skills 명세](https://agentskills.io/specification)

## 실행 능력 확인 (세 플랫폼 공통)

1. 원고와 시안 승인은 웹 채팅만으로도 가능하다.
2. 3D 고품질 원본·실제 FHD MP4·프레젠터를 만들려면 Blender CLI, FFmpeg, 접근 가능한 폰트/에셋 저장소 및 영상 파일 작성 권한이 필요하다. 사전 테스트(버전 확인, 짧은 렌더, 디코딩)를 통과한 환경을 사용한다.
3. 웹 채팅에 해당 실행 권한이 없다면 같은 플랫폼 안에서 Canvas/아티팩트/HTML 미리보기, 소스와 실행 스크립트를 제공한다. 실제 3D 렌더·MP4·배포와는 구별한다. 다른 챗봇을 강제로 열거나 별도 모델로 보내지 않는다.
4. 영상/폰트/음원/서비스 화면 이용 권한을 확인한다. 요청에 없는 인물, 음원, 사적 정보는 포함하지 않는다. 사용자 승인 없는 공개 배포는 금지한다.

예: “시네마틱 모드로 10장. 모든 화면 문구를 먼저 보여 주고 승인받아. Blender가 실행 가능한지 검사한 뒤 장면별 FHD 30fps, 실제 움직이는 3D 배경·데이터·프레젠터로 제작해.”


---

<!-- 참고 파일: references/templates.md -->
## 📎 참고 파일: `references/templates.md`

# 슬라이드제작 참고 자료: 템플릿 · 점검표 · 예시

## 1. 목차·문구 승인 템플릿 (모든 장수)

```text
대상: ○○ / 시간: ○분 / 장수: ○장 / 디자인: [연수·보고형 | 학생 수업형] — 포인트 색 ○○

| 번호 | 제목 (20자 이내) | 이 장에서 말할 한 가지 | 시각 자료 |
|---|---|---|---|
| 1 | | | 표지 |
| 2 | | | |
| … | | | |
| 마지막 | | 다음 행동·실습 안내 | |
```

목차는 6장 이상에서 함께 제안한다. 장수와 무관하게 아래 형식으로 모든 장의 **실제 화면 문구**를 공개하고 사용자 승인을 기다린 뒤 제작한다.

```text
[01] 제목
화면 문구: 부제, 핵심 문장, 필요한 라벨을 실제 표시할 형태로 작성
숫자·그래프: 값, 측정 단위, 조건, 비교 기준, 범례, 출처
시각 연출: 장면·그래프·모션 개요
발표자 노트: 화면 밖에 둘 설명(필요한 경우)
```

마지막에 “이 문구를 승인하시면 제작을 시작하겠습니다.”라고 밝히고 명시적 승인을 기다린다. 사용자가 문구 수정을 요청하면 수정본을 다시 보여 준다. 이미 확정된 문구를 그대로 사용하도록 요청하거나 승인 절차 생략을 명시한 경우만 예외다.

## 2. 장 구성 패턴

| 장 유형 | 화면 구성 | 노트에 담을 것 |
|---|---|---|
| 표지 | 제목, 부제(대상·날짜), 강사명 | 인사, 오늘 끝나면 할 수 있는 것 |
| 문제 제기 | 학교 장면 한 줄 + 숫자 1개 | 청중에게 던질 질문 |
| 개념 | 제목 + 3줄 이하 + 도식 | 예시, 오해하기 쉬운 점 |
| 수치·연구 | 큰 숫자 1개 + 비교 대상 + 하단 출처 | 연구 조건, 한계 |
| 도구 시연 | 화면 캡처 + 단계 번호 | 클릭 순서, 막히는 지점 |
| 실습 | 과제 1개 + 시간 + 결과물 | 순회하며 볼 포인트 |
| 마무리 | 다음 행동 1~2개 | 질문 받기, 자료 위치 안내 |

## 3. 화면 문구 고치기 연습표

| 원래 문구 | 고친 문구 | 적용 규칙 |
|---|---|---|
| AI를 통해 업무 효율을 높임 | AI로 문서 작성 시간 단축 | ~를 통해 제거, 구체화 |
| 교사 120명이 설문에 참여함 | 교사 120명 설문 참여 | 한자어 동사 명사 종결 |
| 만족도가 높았음 | 만족도 높음 | 과거형 금지 |
| 효과적인 활용 방법 | 수업 준비에 쓰는 세 단계 | 금지어 제거, 실제 개수 |
| 지금부터 알아보겠습니다 | (삭제) | 예고 문장 삭제 |

## 4. 발표자 노트 예시

```text
[화면] 수업 준비 시간 31% 감소 / 생성형 AI 미사용 교사 대비 / 출처: ○○(2025)
[노트] 이 연구는 과학 교사들을 대상으로 한 학기 동안 진행됐습니다. 여기서 줄어든 건 주로 활동지와 평가 문항을 만드는 시간이었고요, 학생 성취는 따로 측정하지 않았다는 점은 함께 기억해 주세요. 그럼 실제로 활동지 하나를 같이 만들어 보겠습니다.
```
(출처는 실제 확인한 것만. 확인 못 하면 `[확인 필요]`)

## 5. 완료 전 점검표 (복사용)

```text
- [ ] 한 장에 한 가지 메시지
- [ ] 제목 20자, 본문 3줄·줄당 25자 안팎
- [ ] 제목·본문·박스 사이 반복 없음
- [ ] 개조식 종결 통일, 과거형·존댓말 섞임 없음
- [ ] 금지어(다양한·효과적인·혁신적인·인사이트·시너지 등) 없음
- [ ] 수치에 비교 대상·조건·출처
- [ ] 장마다 발표자 노트(존댓말 구어, 화면 반복 없음)
- [ ] 문구 승인 후 제작했으며, 최종 문구·수치·출처가 승인 초안과 일치(명시적 생략 요청 제외)
- [ ] 마지막 장은 다음 행동·실습
- [ ] 미리보기 글자 잘림·겹침 없음
```

## 6. 다른 AI에서 쓸 때

Slides 아티팩트가 없는 ChatGPT·Gemini에서는 아래 순서로 대체한다.
1. 위 목차표 → 장별 `제목 / 화면 문구 / 시각 자료 / 발표자 노트` 표로 출력
2. 사용자가 원하면 python-pptx 코드 또는 Google Slides·Canva에 붙여넣을 문안으로 변환


---

## 🧰 실행 코드·예시 파일 (링크)

이 스킬의 계산 코드와 예시 데이터는 번들에 넣지 않고 아래 원본 링크로만 둡니다.

- `scripts/test_presenter.cjs`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/scripts/test_presenter.cjs
- `scripts/verify_cinematic.py`: https://raw.githubusercontent.com/codersongpro/skill/main/skills/songpro-slide/scripts/verify_cinematic.py

쓰는 법
1. 코드를 실행할 수 있는 환경이면 위 링크에서 파일을 그대로 내려받아 실행합니다. 예: `curl -sLO <링크>` 또는 파이썬 `urllib.request.urlretrieve(<링크>, <파일이름>)`. 본문에 나오는 `scripts/…` 경로는 내려받은 파일 위치로 바꿔 씁니다.
2. 내려받을 수 없으면 사용자에게 링크를 열어 파일을 첨부해 달라고 요청합니다.
3. 코드를 쓸 수 없으면 본문의 계산 규칙대로 계산하되, 결과에 '코드로 검증하지 않음'이라고 밝힙니다. 기억에 의존해 코드를 새로 짜서 결과를 확정하지 않습니다.
4. Claude에 스킬을 설치했다면(zip) 코드가 이미 들어 있으므로 링크를 쓸 필요가 없습니다.


---

# 저작권 및 이용 약관: songpro-slide

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.

© 2026 송동석 (Songpro).
제작자가 권리를 보유한 부분의 원본·수정본 공유 및 유료 연수에서의 도구 이용은 사전 허락이 필요합니다.
문의 [diungst.me@gmail.com](mailto:diungst.me@gmail.com) · [이용 약관과 이전 버전 안내](https://github.com/codersongpro/skill/blob/main/LICENSE.md)
허락을 받아 공유할 때는 저작권 표시와 출처, 이용약관 링크를 유지하고 수정 여부를 밝혀 주세요.
