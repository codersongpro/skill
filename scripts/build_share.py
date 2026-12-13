"""스킬별 공유 페이지(site/s/<id>.html)와 썸네일(site/og/<id>.jpg)을 만든다.

카카오톡·슬랙 같은 링크 미리보기는 자바스크립트를 실행하지 않으므로,
스킬마다 og 메타 태그가 든 작은 정적 페이지를 두고 본 페이지(?skill=<id>#skills)로 넘긴다.
글꼴: scripts/fonts/ 의 Pretendard (SIL OFL 1.1, OFL-Pretendard.txt).
"""
import hashlib
import html
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://skill.songpro.app"
FONTS = ROOT / "scripts/fonts"
W, H = 1200, 630
BG, PANEL, YELLOW, OLIVE = "#1c3a2e", "#264a3b", "#f2d553", "#6f733c"
WHITE, SOFT, MUTED = "#f4f1e8", "#c9d6cf", "#8fa89b"
PAD = 88


def font(weight, size):
    return ImageFont.truetype(str(FONTS / f"Pretendard-{weight}.otf"), size)


def wrap(draw, text, fnt, width, max_lines):
    """띄어쓰기 단위로 줄을 나누고, 넘치면 마지막 줄을 말줄임한다."""
    words, lines, line = text.split(), [], ""
    for word in words:
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        last = lines[-1]
        while last and draw.textlength(last + "…", font=fnt) > width:
            last = last[:-1]
        lines[-1] = last.rstrip() + "…"
    return lines


def thumbnail(row, path):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # 머리: 로고와 분류
    d.rounded_rectangle((PAD, 70, PAD + 52, 122), radius=12, fill=PANEL)
    d.text((PAD + 26, 96), "S", font=font("ExtraBold", 34), fill=YELLOW, anchor="mm")
    d.text((PAD + 70, 96), "송프로 스킬", font=font("SemiBold", 28), fill=WHITE, anchor="lm")
    gf = font("SemiBold", 24)
    gw = d.textlength(row["group"], font=gf)
    d.rounded_rectangle((W - PAD - gw - 40, 74, W - PAD, 118), radius=22, outline=OLIVE, width=2)
    d.text((W - PAD - gw / 2 - 20, 96), row["group"], font=gf, fill=SOFT, anchor="mm")
    # 부르는 말: 너비에 맞춰 글자 크기를 줄인다
    size = 104
    while size > 60 and d.textlength(row["call"], font=font("ExtraBold", size)) > W - 2 * PAD:
        size -= 4
    cf = font("ExtraBold", size)
    call_lines = wrap(d, row["call"], cf, W - 2 * PAD, 2) if d.textlength(row["call"], font=cf) > W - 2 * PAD else [row["call"]]
    wf = font("SemiBold", 36)
    what_lines = wrap(d, row["what"], wf, W - 2 * PAD, 2)
    block = len(call_lines) * int(size * 1.18) + 22 + len(what_lines) * 52
    y = 140 + (530 - 140 - block) // 2  # 머리와 바닥 사이 가운데
    for i, line in enumerate(call_lines):
        if i == len(call_lines) - 1:  # 마지막 줄 밑에 형광펜 밑줄
            lw = d.textlength(line, font=cf)
            d.rectangle((PAD, y + size * 0.78, PAD + lw, y + size * 1.0), fill=OLIVE)
        d.text((PAD, y), line, font=cf, fill=WHITE)
        y += int(size * 1.18)
    # 하는 일
    y += 22
    for line in what_lines:
        d.text((PAD, y), line, font=wf, fill=SOFT)
        y += 52
    # 바닥
    d.text((PAD, H - 66), "Claude · ChatGPT · Gemini에서 바로 쓰는 AI 스킬", font=font("SemiBold", 24), fill=MUTED, anchor="ls")
    d.text((W - PAD, H - 66), "skill.songpro.app", font=font("ExtraBold", 28), fill=YELLOW, anchor="rs")
    img.save(path, "JPEG", quality=88, optimize=True)


def cover(rows, path):
    """사이트 대표 썸네일(site/og.jpg). 분류와 스킬 수는 빌드할 때 카탈로그에서 센다."""
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((PAD, 70, PAD + 52, 122), radius=12, fill=PANEL)
    d.text((PAD + 26, 96), "S", font=font("ExtraBold", 34), fill=YELLOW, anchor="mm")
    d.text((PAD + 70, 96), "송프로 스킬", font=font("SemiBold", 28), fill=WHITE, anchor="lm")
    count = f"스킬 {len(rows)}개"
    nf = font("ExtraBold", 26)
    nw = d.textlength(count, font=nf)
    d.rounded_rectangle((W - PAD - nw - 44, 72, W - PAD, 120), radius=24, fill=YELLOW)
    d.text((W - PAD - nw / 2 - 22, 96), count, font=nf, fill=BG, anchor="mm")
    # 제목: 사이트 첫 화면과 같은 문구
    hf = font("ExtraBold", 84)
    hl = "학교와 일상"
    hw = d.textlength(hl, font=hf)
    d.rectangle((PAD, 168 + 84 * 0.78, PAD + hw, 168 + 84 * 1.0), fill=OLIVE)
    d.text((PAD, 168), hl + "에서", font=hf, fill=WHITE)
    d.text((PAD, 268), "쓰는 AI 스킬", font=hf, fill=WHITE)
    d.text((PAD, 392), "학생부 문장부터 여행 계획까지, 평소 쓰는 AI에 붙여넣어 바로 씁니다", font=font("SemiBold", 30), fill=SOFT)
    # 분류 칩
    cf = font("SemiBold", 20)
    counts = {}
    for r in rows:
        counts[r["group"]] = counts.get(r["group"], 0) + 1
    x, y = PAD, 452
    for group, n in counts.items():
        label = f"{group} {n}"
        w = d.textlength(label, font=cf) + 26
        if x + w > W - PAD:  # 넘치면 다음 줄
            x, y = PAD, y + 48
        d.rounded_rectangle((x, y, x + w, y + 38), radius=19, outline=OLIVE, width=2)
        d.text((x + w / 2, y + 19), label, font=cf, fill=SOFT, anchor="mm")
        x += w + 8
    d.text((PAD, H - 50), "Claude · ChatGPT · Gemini에서 바로 쓰는 AI 스킬", font=font("SemiBold", 24), fill=MUTED, anchor="ls")
    d.text((W - PAD, H - 50), "skill.songpro.app", font=font("ExtraBold", 28), fill=YELLOW, anchor="rs")
    img.save(path, "JPEG", quality=88, optimize=True)
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]


def page(row):
    e = lambda s: html.escape(s, quote=True)
    target = f"/?skill={row['id']}#skills"
    title = f"{row['call']} · 송프로 스킬"
    desc = f"{row['what']}. Claude·ChatGPT·Gemini에 붙여넣어 바로 쓰는 AI 스킬입니다."
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{SITE}{e(target)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="송프로 스킬">
<meta property="og:url" content="{SITE}/s/{e(row['id'])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og/{e(row['id'])}.jpg">
<meta property="og:image:width" content="{W}">
<meta property="og:image:height" content="{H}">
<meta property="og:image:alt" content="{e(row['call'])} — {e(row['what'])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/og/{e(row['id'])}.jpg">
<meta http-equiv="refresh" content="0; url={e(target)}">
</head>
<body>
<p><a href="{e(target)}">{e(row['call'])} 스킬 보기</a></p>
</body>
</html>
"""


def build(rows):
    for sub in ("s", "og"):
        out = ROOT / "site" / sub
        if out.exists():
            shutil.rmtree(out)
        out.mkdir()
    for row in rows:
        thumbnail(row, ROOT / f"site/og/{row['id']}.jpg")
        (ROOT / f"site/s/{row['id']}.html").write_text(page(row), encoding="utf-8")
    # 대표 썸네일: 내용이 바뀌면 주소(?v=)도 바뀌어 카카오톡 등이 새 이미지를 받는다
    version = cover(rows, ROOT / "site/og.jpg")
    for page_file in (ROOT / "site").glob("*.html"):
        text = page_file.read_text(encoding="utf-8")
        page_file.write_text(text.replace(f"{SITE}/og.jpg\"", f"{SITE}/og.jpg?v={version}\""), encoding="utf-8")
    print(f"site/s·site/og: 스킬 공유 페이지·썸네일 {len(rows)}개, 대표 썸네일 v={version}")
