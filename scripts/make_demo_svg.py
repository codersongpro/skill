#!/usr/bin/env python3
"""README용 움직이는 장면(docs/demo.svg): Claude·ChatGPT·Gemini 화면이 번갈아 나오며 학교·생활 스킬을 적용한다.
GitHub README 는 자바스크립트를 막지만 SVG 안의 CSS 애니메이션은 보여 준다. build.py 가 호출한다.
장면은 site/template.html 의 SCENES 와 같은 내용으로 맞춘다 (학교·생활 번갈아).
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCENES = [  # (AI, 요청, 스킬 라벨, 답 줄들)
    ("claude", "학부모 현장체험학습 준비물 안내 문자 써줘", "학부모",
     ["안녕하세요, 4학년 2반 담임입니다.", "• 도시락, 물, 돗자리", "• 걷기 편한 운동화", "90자 · 문자 1통 분량"]),
    ("chatgpt", "여행계획 제주 3박 4일, 4인 가족 150만 원", "여행계획",
     ["예산 안에 들어옵니다. 남는 돈 1만 6천 원", "• 3일차 이동 3시간 35분 → 한 곳 다음 날로", "• 예약할 곳 7곳: 렌터카·숙소·우도 배", "캘린더(.ics) 파일 함께 저장"]),
    ("gemini", "자리배치 24명, 3번·7번 떨어뜨려서 짝 정해줘", "자리배치",
     ["짝 자리표를 만들었습니다.", "• 3번·7번: 짝·앞뒤·옆자리 모두 떨어짐", "• 지난달과 같은 짝: 없음", "번호만 표시 · 재현 번호 7"]),
    ("claude", "보험정리 가족 보험 6개, 겹치는 거 찾아줘", "보험정리",
     ["월 보험료 16만 9천 원 · 갱신형 26%", "• 일상생활배상책임 2개 → 중복 보상 안 됨", "• 배우자: 암·뇌혈관 진단비 표에 없음", "상품 추천 없이 보장만 비교"]),
    ("chatgpt", "학교예산 집행 내역으로 남은 돈 정리해줘", "학교예산",
     ["집행률 66% · 잔액 611만 원", "• 현장체험학습 운영: 34만 원 초과", "• 과학실 기자재: 집행률 12%", "1월 31일 집행 마감 기준"]),
    ("gemini", "냉장고털기 두부, 애호박, 계란으로 사흘 저녁", "냉장고털기",
     ["있는 재료로 사흘 저녁이 됩니다.", "• 월: 애호박 두부 된장찌개", "• 화: 두부 부침 + 애호박전", "더 살 것: 대파 1단"]),
]
AI = {  # 이름, 강조색, 말풍선 배경, 창 배경
    "claude": ("Claude", "#c96442", "#ede8dc", "#faf9f5"),
    "chatgpt": ("ChatGPT", "#0d0d0d", "#f0f0f0", "#ffffff"),
    "gemini": ("Gemini", "#4b6bfb", "#e9eef6", "#ffffff"),
}
SLOT = 4.5  # 장면 하나 길이(초)
W, H = 760, 440


def text_w(s, size):
    return sum(size * (0.96 if ord(c) > 0x2E80 else 0.6) for c in s)


def main():
    n = len(SCENES)
    total = SLOT * n
    end = 100 / n  # 한 장면이 차지하는 비율(%)
    css = [f"""
text{{font-family:Pretendard,'Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR',sans-serif}}
.sc,.ln,.tab{{opacity:0;animation-duration:{total}s;animation-iteration-count:infinite;animation-fill-mode:backwards;animation-timing-function:linear}}
.sc{{animation-name:scene}}
@keyframes scene{{0%{{opacity:0}}{end * 0.05:.2f}%{{opacity:1}}{end * 0.95:.2f}%{{opacity:1}}{end:.2f}%{{opacity:0}}100%{{opacity:0}}}}
.tab{{animation-name:scene}}
@media (prefers-reduced-motion:reduce){{.sc,.ln,.tab{{animation:none}}.s0,.s0 .ln,.t0{{opacity:1}}}}"""]
    # 줄마다 나타나는 시점을 늦춘다 (장면 안에서만)
    for j in range(6):
        start = end * (0.12 + j * 0.09)
        css.append(f".l{j}{{animation-name:line{j}}}@keyframes line{j}{{0%{{opacity:0}}{start:.2f}%{{opacity:0}}{start + end * 0.04:.2f}%{{opacity:1}}"
                   f"{end * 0.95:.2f}%{{opacity:1}}{end:.2f}%{{opacity:0}}100%{{opacity:0}}}}")
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
             f'aria-labelledby="t d"><title id="t">송프로 스킬 사용 장면</title>'
             f'<desc id="d">Claude, ChatGPT, Gemini에서 학부모 문자, 여행계획, 자리배치, 보험정리, 학교예산, 냉장고털기 스킬을 적용하는 예시</desc>'
             f'<style>{"".join(css)}</style>',
             f'<rect width="{W}" height="{H}" rx="20" fill="#14161a"/>']
    # 위쪽 AI 탭
    x = 24
    tabs = {}
    for key in ("claude", "chatgpt", "gemini"):
        name = AI[key][0]
        w = text_w(name, 15) + 32
        tabs[key] = (x, w)
        parts.append(f'<rect x="{x}" y="18" width="{w:.0f}" height="34" rx="17" fill="#1d2026" stroke="#2e323a"/>'
                     f'<text x="{x + w / 2:.0f}" y="40" font-size="15" font-weight="700" fill="#bcc1b9" text-anchor="middle">{name}</text>')
        x += w + 8
    for i, (key, *_r) in enumerate(SCENES):
        tx, tw = tabs[key]
        name = AI[key][0]
        parts.append(f'<g class="tab t{i}" style="animation-delay:{i * SLOT}s"><rect x="{tx}" y="18" width="{tw:.0f}" height="34" rx="17" fill="#f1f2ee"/>'
                     f'<text x="{tx + tw / 2:.0f}" y="40" font-size="15" font-weight="700" fill="#15171b" text-anchor="middle">{name}</text>'
                     f'<rect x="{tx + 14}" y="46" width="{tw - 28:.0f}" height="3" rx="1.5" fill="#d4f24a"/></g>')
    parts.append(f'<text x="{W - 24}" y="40" font-size="14" fill="#bcc1b9" text-anchor="end">송프로 스킬 · 어느 AI에서나 같은 결과</text>')
    # 장면
    for i, (key, ask, label, lines) in enumerate(SCENES):
        name, accent, bubble, bg = AI[key]
        d = f"animation-delay:{i * SLOT}s"
        g = [f'<g class="sc s{i}" style="{d}">',
             f'<rect x="24" y="66" width="{W - 48}" height="{H - 90}" rx="16" fill="{bg}"/>',
             f'<text x="46" y="98" font-size="17" font-weight="800" fill="{accent}">{name}</text>',
             f'<text x="{58 + text_w(name, 17):.0f}" y="98" font-size="14" fill="#666">새 대화</text>',
             f'<line x1="24" x2="{W - 24}" y1="114" y2="114" stroke="#e5e5e5"/>']
        bw = text_w(ask, 16) + 32
        g.append(f'<g class="ln l0" style="{d}"><rect x="{W - 46 - bw:.0f}" y="128" width="{bw:.0f}" height="38" rx="19" fill="{bubble}"/>'
                 f'<text x="{W - 62}" y="152" font-size="16" fill="#1a1a1a" text-anchor="end">{escape(ask)}</text></g>')
        cw = text_w(f"✓ {label} 스킬 적용", 14) + 28
        g.append(f'<g class="ln l1" style="{d}"><rect x="46" y="180" width="{cw:.0f}" height="30" rx="10" fill="#eef7c9" stroke="#c9dd7a"/>'
                 f'<text x="60" y="200" font-size="14" font-weight="700" fill="#2f4a00">✓ {escape(label)} 스킬 적용</text></g>')
        y = 238
        for j, line in enumerate(lines):
            last = j == len(lines) - 1
            g.append(f'<text class="ln l{j + 2}" style="{d}" x="{58 if line.startswith("•") else 46}" y="{y}" font-size="{14 if last else 16}" '
                     f'fill="{"#666" if last else "#1a1a1a"}">{escape(line)}</text>')
            y += 30
        g.append(f'<rect x="46" y="{H - 66}" width="{W - 92}" height="36" rx="18" fill="none" stroke="#d9d9d9"/>'
                 f'<circle cx="{W - 66}" cy="{H - 48}" r="12" fill="{accent}"/>'
                 f'<text x="{W - 66}" y="{H - 43}" font-size="13" fill="#fff" text-anchor="middle">↑</text>')
        g.append("</g>")
        parts.append("".join(g))
    parts.append("</svg>")
    out = ROOT / "docs" / "demo.svg"
    out.write_text("\n".join(parts), encoding="utf-8")
    print(f"docs/demo.svg: 장면 {n}개 · {total:g}초 반복")


if __name__ == "__main__":
    main()
