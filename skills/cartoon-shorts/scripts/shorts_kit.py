#!/usr/bin/env python3
"""만화 쇼츠 렌더 도구 (Pillow + numpy + ffmpeg).

명령
  python3 shorts_kit.py check                      # 준비물 점검 (ffmpeg, 한글 글꼴)
  python3 shorts_kit.py demo  OUT_DIR              # 잉크 선·마감·자막 예시 그림과 3초 영상
  python3 shorts_kit.py render PLAN.json OUT.mp4   # 장면 계획대로 영상 만들기

코드 그리기(모드 A)에서는 import 해서 씁니다.
  from shorts_kit import ink_stroke, ticks, finish, draw_caption, load_font
"""
import argparse, json, math, multiprocessing as mp, os, shutil, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

# ---------- 글꼴 ----------
FONT_CANDIDATES = [
    "C:/Windows/Fonts/malgunbd.ttf", "C:/Windows/Fonts/malgun.ttf",           # 윈도우
    "/System/Library/Fonts/AppleSDGothicNeo.ttc",                              # 맥
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc",                   # 리눅스
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "/usr/share/fonts/truetype/nanum/NanumGothicExtraBold.ttf",
    "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
]


def load_font(size, path=None):
    """한글이 나오는 굵은 글꼴. path가 없으면 운영체제별 기본 위치를 찾는다."""
    for p in ([path] if path else []) + FONT_CANDIDATES:
        if p and Path(p).exists():
            return ImageFont.truetype(p, size)
    raise SystemExit("한글 글꼴을 찾지 못했습니다. plan.json의 caption.font에 .ttf/.ttc 경로를 적어 주세요.")


# ---------- 잉크 선 ----------
def _catmull_rom(pts, steps=12):
    pts = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = (np.array(p, float) for p in pts[i - 1:i + 3])
        for s in range(steps):
            t = s / steps
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-2], float))
    return np.array(out)


def ink_polygon(pts, width=4.0, taper=0.3, wobble=0.5, seed=0):
    """점 목록 → 굵기가 변하는 채운 다각형 꼭짓점 (가는 끝, 필압, 살짝 흔들림)."""
    rng = np.random.default_rng(seed)
    c = _catmull_rom(pts)
    if len(c) < 2:
        return []
    seg = np.diff(c, axis=0)
    length = np.r_[0, np.cumsum(np.hypot(*seg.T))]
    u = length / max(length[-1], 1e-6)
    tang = np.gradient(c, axis=0)
    tang /= np.maximum(np.hypot(*tang.T), 1e-6)[:, None]
    normal = np.stack([-tang[:, 1], tang[:, 0]], 1)
    ends = np.clip(np.minimum(u, 1 - u) / max(taper, 1e-3), 0, 1) ** 0.6   # 끝은 뾰족하게
    press = 0.75 + 0.25 * np.sin(u * math.pi * (1.5 + rng.random()))       # 필압 변화
    w = width * 0.5 * ends * press
    jitter = rng.normal(0, wobble, len(c)).cumsum() * 0.15                 # 손떨림
    left = c + normal * (w + jitter)[:, None]
    right = c - normal * (w - jitter)[:, None]
    return [tuple(p) for p in np.vstack([left, right[::-1]])]


def ink_stroke(draw, pts, width=4.0, color="#170b08", seed=0, **kw):
    """ImageDraw 위에 잉크 선 하나. SVG stroke 대신 항상 이 함수로 선을 긋는다."""
    poly = ink_polygon(pts, width, seed=seed, **kw)
    if poly:
        draw.polygon(poly, fill=color)


def ticks(draw, box, count=30, length=6, width=2.0, color="#170b08", seed=0, angle=None):
    """질감용 짧은 틱(털·피부·돌). 긴 해칭 대신 쓴다."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    for i in range(count):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        a = angle if angle is not None else rng.uniform(0, math.pi)
        dx, dy = math.cos(a) * length / 2, math.sin(a) * length / 2
        ink_stroke(draw, [(x - dx, y - dy), (x + dx, y + dy)], width, color, seed=seed * 1000 + i, taper=0.5, wobble=0.2)


# ---------- 마감 처리 ----------
_CACHE = {}


def _vignette(h, w, strength):
    key = ("v", h, w, strength)
    if key not in _CACHE:
        yy, xx = np.mgrid[0:h, 0:w]
        r = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / math.sqrt(2)
        _CACHE[key] = (1 - strength * r ** 2)[..., None].astype(np.float32)
    return _CACHE[key]


def _grain(h, w, idx, amount):
    key = ("g", h, w, idx % 6)
    if key not in _CACHE:
        _CACHE[key] = np.random.default_rng(idx % 6).normal(0, amount, (h, w, 1)).astype(np.float32)
    return _CACHE[key]


FINISH = {
    # 옛 손그림 만화: 잉크 테두리, 색 번짐, 따뜻한 톤, 갈색 검정, 비네트, 밝기 입자
    "ink":    dict(soften=0.8, unsharp=60, chroma=2, warm=(1.03, 1.0, 0.94), lift=(22, 13, 8), glow=0.08, vignette=0.22, grain=4.0),
    # 동화책·파스텔: 부드럽게, 종이 입자
    "pastel": dict(soften=0.6, unsharp=30, chroma=1, warm=(1.02, 1.0, 0.97), lift=(18, 14, 12), glow=0.12, vignette=0.12, grain=3.0),
    # 칠판 분필: 차갑게, 입자 많이
    "chalk":  dict(soften=0.4, unsharp=40, chroma=0, warm=(0.97, 1.0, 1.0), lift=(10, 16, 14), glow=0.05, vignette=0.28, grain=6.0),
    # 교과서 삽화·애니 셀: 깔끔하게
    "clean":  dict(soften=0.0, unsharp=20, chroma=0, warm=(1.0, 1.0, 1.0), lift=(6, 6, 6), glow=0.04, vignette=0.08, grain=1.5),
    "none":   None,
}


def finish(img, preset="ink", idx=0):
    """합친 프레임 전체에 마감 처리. 자막은 이 뒤에 얹는다."""
    p = FINISH.get(preset)
    if not p:
        return img.convert("RGB")
    img = img.convert("RGB")
    if p["soften"]:
        img = img.filter(ImageFilter.GaussianBlur(p["soften"]))
    if p["unsharp"]:
        img = img.filter(ImageFilter.UnsharpMask(radius=5, percent=p["unsharp"], threshold=0))
    if p["chroma"]:                                    # 색 채널만 흐리게, 2px 어긋나게
        y, cb, cr = img.convert("YCbCr").split()
        blur = ImageFilter.GaussianBlur(p["chroma"])
        k = int(p["chroma"])
        cb = np.asarray(cb.filter(blur))
        cb = Image.fromarray(np.concatenate([np.repeat(cb[:, :1], k, 1), cb[:, :-k]], 1))   # 가장자리는 늘려 채움
        cr = cr.filter(blur)
        img = Image.merge("YCbCr", (y, cb, cr)).convert("RGB")
    a = np.asarray(img, np.float32)
    h, w = a.shape[:2]
    if p["glow"]:                                      # 작게 줄여 흐린 뒤 키워서 빠르게
        small = img.resize((w // 4, h // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
        bright = np.asarray(small.resize((w, h), Image.BILINEAR), np.float32)
        a += p["glow"] * np.clip(bright - 150, 0, None)
    lift = np.array(p["lift"], np.float32)
    key = ("m", h, w, preset)
    if key not in _CACHE:                              # 따뜻한 톤 × 검정 올림 × 비네트를 한 번에
        vig = _vignette(h, w, p["vignette"])
        _CACHE[key] = (vig * np.array(p["warm"], np.float32) * (1 - lift / 255), vig * lift)
    mul, add = _CACHE[key]
    a = a * mul + add                                  # 검정은 짙은 갈색으로
    a += _grain(h, w, idx, p["grain"])                 # 밝기에만 같은 값의 입자
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------- 자막 ----------
def draw_caption(img, text, font, color="#ffe21a", outline="#1a1008", bottom=0.14, alpha=1.0):
    """화면 아래 가운데, 굵은 글자에 어두운 외곽선. alpha로 들어오는 3프레임을 처리."""
    if not text or alpha <= 0:
        return img
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    stroke = max(4, font.size // 9)
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    x = (img.width - (r - l)) / 2 - l
    y = img.height * (1 - bottom) - (b - t)
    d.text((x, y), text, font=font, fill=color, stroke_width=stroke, stroke_fill=outline)
    if alpha < 1:
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    out = img.convert("RGBA")
    out.alpha_composite(layer)
    return out.convert("RGB")


# ---------- 카메라 (그림 장면) ----------
def _cover(img, w, h, extra, mode="RGB"):
    """화면을 꽉 채우고 extra 배만큼 여유를 둔 크기로 맞춘다 (검은 띠 방지). 오린 인물은 mode="RGBA"."""
    s = max(w / img.width, h / img.height) * extra
    return img.convert(mode).resize((math.ceil(img.width * s), math.ceil(img.height * s)), Image.LANCZOS)


def _ease(t):
    return t * t * (3 - 2 * t)


MOVES = {  # (시작 확대, 끝 확대, x 이동, y 이동) — 이동은 여유 폭에 대한 비율
    "push": (1.0, 1.12, 0, 0), "pull": (1.12, 1.0, 0, 0),
    "pan-left": (1.08, 1.1, 0.8, 0), "pan-right": (1.08, 1.1, -0.8, 0),
    "rise": (1.08, 1.1, 0, 0.8), "orbit": (1.04, 1.1, 0.6, -0.4),
}


def camera_frame(src, w, h, t, move="push", breath=0.01, shake=0.0, punch=0.0, idx=0, depth=1.0):
    """depth > 1 이면 같은 카메라 움직임을 더 크게 받는다 (오린 인물이 배경보다 가까워 보이게)."""
    z0, z1, mx, my = MOVES.get(move, MOVES["push"])
    z0, z1, mx, my = 1 + (z0 - 1) * depth, 1 + (z1 - 1) * depth, mx * depth, my * depth
    e = _ease(t)
    z = max(1.0, (z0 + (z1 - z0) * e) * (1 + breath * math.sin(t * math.pi * 2)) * (1 + punch))
    bw = min(src.width, src.height * w / h)             # 화면 비율 그대로 가장 큰 상자
    cw, ch = bw / z, bw * h / w / z
    free_x, free_y = (src.width - cw) / 2, (src.height - ch) / 2
    cx = src.width / 2 + free_x * mx * (e - 0.5)
    cy = src.height / 2 + free_y * my * (e - 0.5)
    if shake:
        r = np.random.default_rng(idx)
        cx += r.normal(0, shake * w * 0.004)
        cy += r.normal(0, shake * h * 0.004)
    cx = min(max(cx, cw / 2), src.width - cw / 2)      # 그림 밖으로 나가지 않게 묶는다
    cy = min(max(cy, ch / 2), src.height - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return src.resize((w, h), Image.BICUBIC, box=box)


# ---------- 렌더 ----------
def _ffmpeg():
    exe = shutil.which("ffmpeg")
    if not exe:
        raise SystemExit("ffmpeg가 없습니다. 맥: brew install ffmpeg / 윈도우: winget install Gyan.FFmpeg")
    return exe


def _encode(frames, path, w, h, fps):
    proc = subprocess.Popen([_ffmpeg(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", f"{w}x{h}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "17",
                             "-preset", "medium", "-pix_fmt", "yuv420p", str(path)], stdin=subprocess.PIPE)
    n = 0
    for f in frames:
        proc.stdin.write(f.tobytes())
        n += 1
    proc.stdin.close()
    if proc.wait():
        raise SystemExit(f"ffmpeg 인코딩 실패: {path}")
    return n


_JOB = {}   # 작업 프로세스마다 한 번 받는 샷 정보와 그림 캐시


def _init_job(job):
    _JOB.clear(); _JOB.update(job); _JOB["cache"] = {}
    _JOB["font"] = load_font(job["cap"].get("size", 84), job["cap"].get("font"))


def _source(path, mode="RGB"):
    c = _JOB["cache"]
    if (path, mode) not in c:
        w, h = _JOB["size"]
        c[path, mode] = _cover(Image.open(_JOB["base"] / path), w, h, 1.15, mode)
    return c[path, mode]


def smoke(frame, t, x=0.5, y=0.3, amount=1.0, seed=0):
    """굴뚝 연기·김: 한 점에서 계속 피어올라 커지며 옅어지는 덩어리. x, y는 화면 비율 위치."""
    w, h = frame.size
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r = np.random.default_rng(seed)
    life, n = 2.4, max(1, int(10 * amount))
    for k in range(n):
        drift, size, born = r.uniform(-0.06, 0.06), r.uniform(0.05, 0.09), k * life / n
        a = ((t - born) % life) / life                  # 0에서 태어나 1에서 사라진다
        px = (x + drift * a + 0.015 * math.sin(a * 6 + k)) * w
        py = (y - 0.22 * a) * h
        rad = w * size * (0.4 + a)
        alpha = int(170 * amount * (1 - a) * min(1, a * 6))
        d.ellipse((px - rad, py - rad, px + rad, py + rad), fill=(236, 230, 220, max(0, min(255, alpha))))
    layer = layer.filter(ImageFilter.GaussianBlur(w * 0.012))
    out = frame.convert("RGBA"); out.alpha_composite(layer)
    return out.convert("RGB")


def _frame(i):
    """샷의 i번째 프레임 하나 (프로세스 여러 개가 나눠 그린다)."""
    shot, fps, (w, h), n = _JOB["shot"], _JOB["fps"], _JOB["size"], _JOB["n"]
    t = i / fps
    if "frames" in shot:                                # 모드 A: 코드로 그린 프레임 폴더
        files = _JOB["files"]
        frame = Image.open(files[min(i, len(files) - 1)]).convert("RGB").resize((w, h))
    else:                                               # 모드 B: 그림 파일 + 카메라
        image, cut, punch = shot["image"], shot.get("cutout"), 0.0
        for s in sorted(shot.get("swaps", []), key=lambda s: s["t"]):
            if t >= s["t"]:
                image, cut = s.get("image", image), s.get("cutout", cut)
                k = (t - s["t"]) * fps
                punch = 0.04 * math.exp(-k / 3) if k < 12 else 0.0   # 바뀌는 순간 살짝 당겼다 놓기
        args = (w, h, i / max(n - 1, 1), shot.get("move", "push"))
        breath, shake = shot.get("breath", 0.01), shot.get("shake", 0.0)
        if cut:   # 오린 인물: 배경(빈자리를 메운 그림) 위에 더 크게 움직이고 혼자 숨 쉰다
            frame = camera_frame(_source(image), *args, 0.0, shake, punch, i).convert("RGBA")
            frame.alpha_composite(camera_frame(_source(cut, "RGBA"), *args, breath, shake, punch, i,
                                               shot.get("depth", 1.5)))
            frame = frame.convert("RGB")
        else:
            frame = camera_frame(_source(image), *args, breath, shake, punch, i)
    for k, s in enumerate(shot.get("smoke", [])):
        frame = smoke(frame, t, s.get("x", 0.5), s.get("y", 0.3), s.get("amount", 1.0), k)
    if not _JOB["first"] and i < 5 and shot.get("transition", "zoom-blur") == "zoom-blur":
        k = 1 - i / 5                                   # 4~5프레임 흐리게 확 당기는 전환
        frame = camera_frame(frame.filter(ImageFilter.GaussianBlur(14 * k)), w, h, 0, "push", 0, 0, 0.12 * k)
    frame = finish(frame, _JOB["preset"], i)
    cap = _JOB["cap"]
    for c in shot.get("captions", []):
        if c["t"] <= t < c["t"] + c.get("d", 1.1):
            fade = min(1.0, (t - c["t"]) * fps / 3 + 1 / 3)                # 3프레임 동안 들어오기
            frame = draw_caption(frame, c["text"], _JOB["font"], cap.get("color", "#ffe21a"),
                                 cap.get("outline", "#1a1008"), cap.get("bottom", 0.14), fade)
    return frame


def _shot_frames(shot, base, size, fps, preset, cap, first, workers):
    n = max(1, round(shot["duration"] * fps))
    job = dict(shot=shot, base=base, size=size, fps=fps, preset=preset, cap=cap, first=first, n=n)
    if "frames" in shot:
        job["files"] = sorted((base / shot["frames"]).glob("*.png"))
        if not job["files"]:
            raise SystemExit(f"프레임이 없습니다: {shot['frames']}")
    if workers <= 1:
        _init_job(job)
        yield from (_frame(i) for i in range(n))
        return
    with mp.get_context("spawn").Pool(workers, _init_job, (job,)) as pool:
        yield from pool.imap(_frame, range(n), chunksize=4)


def render(plan_path, out_path):
    plan_path = Path(plan_path).resolve()
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    base = plan_path.parent
    size, fps = tuple(plan.get("size", [1080, 1920])), plan.get("fps", 30)
    cap = plan.get("caption", {})
    load_font(cap.get("size", 84), cap.get("font"))   # 글꼴이 없으면 렌더 전에 멈춘다
    workers = plan.get("workers", max(1, min(8, (os.cpu_count() or 2) - 1)))
    preset = plan.get("finish", "ink")
    tmp = Path(tempfile.mkdtemp(prefix="shorts_"))
    try:
        parts, total = [], 0
        for k, shot in enumerate(plan["shots"]):
            part = tmp / f"shot_{k:03d}.mp4"
            total += _encode(_shot_frames(shot, base, size, fps, preset, cap, k == 0, workers), part, *size, fps)
            parts.append(part)
            print(f"샷 {k + 1}/{len(plan['shots'])} 완료")
        lst = tmp / "list.txt"
        lst.write_text("".join(f"file '{p.as_posix()}'\n" for p in parts), encoding="utf-8")
        silent = tmp / "silent.mp4"
        subprocess.run([_ffmpeg(), "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-c", "copy", str(silent)], check=True)
        audio_inputs, filters = [], []
        if plan.get("audio"):
            audio_inputs += ["-i", str(base / plan["audio"])]
            filters.append("[1:a]volume=1.0[a0]")
        for j, s in enumerate(plan.get("sfx", [])):                     # 효과음은 목소리보다 작게
            audio_inputs += ["-i", str(base / s["file"])]
            ms = int(s["t"] * 1000)
            filters.append(f"[{len(filters) + 1}:a]adelay={ms}|{ms},volume={s.get('gain', 0.5)}[a{len(filters)}]")
        out_path = Path(out_path).resolve()
        if filters:
            mix = "".join(f"[a{i}]" for i in range(len(filters)))
            graph = ";".join(filters) + f";{mix}amix=inputs={len(filters)}:normalize=0[aout]"
            subprocess.run([_ffmpeg(), "-y", "-loglevel", "error", "-i", str(silent), *audio_inputs,
                            "-filter_complex", graph, "-map", "0:v", "-map", "[aout]", "-c:v", "copy",
                            "-c:a", "aac", "-b:a", "192k", "-shortest", str(out_path)], check=True)
        else:
            shutil.copy(silent, out_path)
        print(f"완료: {out_path} ({size[0]}x{size[1]}, {fps}fps, {total / fps:.1f}초)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ---------- 점검·예시 ----------
def check():
    ok = True
    print("ffmpeg:", shutil.which("ffmpeg") or "없음 → 설치 필요"); ok &= bool(shutil.which("ffmpeg"))
    try:
        f = load_font(40); print("한글 글꼴:", f.path)
    except SystemExit as e:
        print(e); ok = False
    print("Pillow·numpy: 있음")
    print("점검 통과" if ok else "점검 실패: 위 항목을 먼저 해결하세요")
    return 0 if ok else 1


def demo(out_dir):
    """잉크 선으로 그린 인물 머리 + 마감 + 자막 예시와 3초 테스트 영상."""
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    W, H = 1080, 1920
    img = Image.new("RGB", (W, H), "#e9dcc9")
    d = ImageDraw.Draw(img)
    d.polygon([(0, 1100), (W, 900), (W, H), (0, H)], fill="#3d5aa8")            # 두 단계 빛: 그림자 면
    outline = [(320, 760), (300, 600), (420, 520), (600, 515), (760, 600), (785, 780),
               (770, 950), (650, 1060), (480, 1070), (340, 960), (320, 760)]
    head = [tuple(p) for p in _catmull_rom(outline)]
    d.polygon(head, fill="#f07a5a")                                             # 단색 피부
    shade = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shade).polygon(head, fill=255)
    ImageDraw.Draw(shade).polygon([(0, 0), (590, 0), (520, H), (0, H)], fill=0)  # 대각선 경계 오른쪽만
    img.paste(Image.new("RGB", (W, H), "#c95a42"), mask=shade)                  # 한 단계 어두운 그림자
    d = ImageDraw.Draw(img)
    for k, pts in enumerate([
        outline[:6], outline[5:],                                                  # 머리 윤곽
        [(470, 760), (500, 745), (530, 760)], [(610, 760), (640, 745), (670, 760)],  # 눈꺼풀
        [(560, 790), (600, 880), (550, 900)],                                      # 코
        [(470, 960), (560, 990), (650, 955)],                                      # 입
    ]):
        ink_stroke(d, pts, width=7, seed=k)
    ticks(d, (380, 980, 700, 1050), count=40, length=10, width=3, seed=9)          # 까칠한 수염
    frame = draw_caption(finish(img, "ink"), "어떤 주제든 만화로", load_font(84))
    frame.save(out / "demo_frame.png")
    plan = {"size": [W, H], "fps": 30, "finish": "ink",
            "shots": [{"image": "demo_raw.png", "duration": 1.5, "move": "push",
                       "captions": [{"t": 0.0, "d": 1.4, "text": "가장 이상한 순간부터"}]},
                      {"image": "demo_raw.png", "duration": 1.5, "move": "orbit", "shake": 1.0,
                       "captions": [{"t": 0.1, "d": 1.3, "text": "짧게, 계속 움직이게"}]}]}
    img.save(out / "demo_raw.png")
    (out / "demo_plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    render(out / "demo_plan.json", out / "demo.mp4")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    p = sub.add_parser("demo"); p.add_argument("out_dir")
    p = sub.add_parser("render"); p.add_argument("plan"); p.add_argument("out")
    a = ap.parse_args()
    if a.cmd == "check":
        sys.exit(check())
    if a.cmd == "demo":
        demo(a.out_dir)
    else:
        render(a.plan, a.out)


if __name__ == "__main__":
    main()
