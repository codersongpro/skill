<!-- 스킬 번들: file-organizer | 원본: https://github.com/codersongpro/skill/tree/main/skills/file-organizer -->
---
name: file-organizer
description: "내 컴퓨터의 폴더를 코드로 안전하게 정리한다. 사진·영상을 촬영일(EXIF) 기준 연/월 폴더로 나누고 날짜 이름으로 바꾸기, 다운로드 폴더를 문서·이미지·영상·압축·설치파일로 분류, 내용이 같은 중복 파일 찾기, 규칙대로 이름 일괄 변경, 정리 되돌리기. 기본은 미리보기이고 삭제는 하지 않는다. '사진 날짜별로 정리해줘', '다운로드 폴더 정리', '중복 사진 찾아줘', '파일 이름 한꺼번에 바꿔줘', '폰 백업 사진 정리'처럼 호출어가 없어도 로컬 파일 정리 요청이면 이 스킬을 쓴다. 호출어: 파일정리, /파일정리."
---

# 파일정리

## 목적
수백~수천 개 파일을 손으로 옮기지 않고, **미리보기 → 확인 → 실행 → 필요하면 되돌리기** 순서로 안전하게 정리한다.

## 실행 환경 (먼저 확인)
- 사용자의 **자기 컴퓨터 폴더**를 다루므로 Claude Code·로컬 터미널처럼 그 컴퓨터에서 코드를 실행할 수 있어야 한다.
- 채팅(웹)만 쓰는 환경이면 파일을 직접 옮길 수 없다. 사용자가 자기 PC에서 실행할 명령을 정확히 적어 준다. Windows는 `python`, macOS는 `python3`.
- 사진 촬영일 읽기에는 Pillow가 필요하다(`pip install pillow`). 없으면 수정일을 쓴다.

## 명령
```bash
python scripts/organize_files.py photos "D:/사진/폰백업"                       # 미리보기
python scripts/organize_files.py photos "D:/사진/폰백업" --dest "D:/사진/정리" --apply
python scripts/organize_files.py types  "C:/Users/나/Downloads" --apply         # 종류별 폴더
python scripts/organize_files.py dupes  "D:/사진"                                # 중복 찾기만
python scripts/organize_files.py dupes  "D:/사진" --move --apply                 # 중복을 _중복 폴더로
python scripts/organize_files.py rename "D:/수업자료" --pattern "{date}_{name}" --apply
python scripts/organize_files.py undo   "D:/사진/정리/정리기록_20260308_101500.csv" --apply
```
- `photos`: 촬영일(EXIF) → 파일명 속 날짜(`IMG_20260308_101500`) → 수정일 순으로 날짜를 정해 `YYYY/YYYY-MM/YYYYMMDD_HHMMSS.jpg`로 옮긴다. 이름은 그대로 두려면 `--keep-names`.
- `types`: 맨 위 폴더의 파일만 분류한다(하위 폴더는 건드리지 않음). `--by-month`로 월별 하위 폴더 추가.
- `rename` 패턴: `{date}` `{time}` `{name}` `{n}`(001) `{parent}`.

## 안전 규칙 (스크립트가 지키는 것)
- `--apply`가 없으면 아무것도 옮기지 않는다. **항상 미리보기 결과를 사용자에게 보여 주고 확인을 받은 뒤** `--apply`를 붙인다.
- 삭제 기능이 없다. 중복도 `_중복` 폴더로 옮길 뿐이며, 비우는 것은 사용자가 직접 한다.
- 같은 이름이 있으면 `_2`, `_3`을 붙이고 덮어쓰지 않는다.
- 실행할 때마다 `정리기록_날짜시간.csv`를 남기며 `undo`로 되돌린다.
- 홈 폴더 전체, 드라이브 최상위(`C:\`)는 거부한다. 숨김 폴더(`.git` 등)와 시스템 파일은 건너뛴다.

## 작업 절차
1. 정리할 폴더와 원하는 결과(날짜별/종류별/중복 정리/이름 규칙)를 확인한다. 클라우드 동기화 폴더(OneDrive·구글드라이브)는 대량 이동 때 동기화가 오래 걸린다고 알린다.
2. 사진 정리라면 `dupes`를 먼저 돌려 같은 사진이 몇 개인지 보여 준다.
3. 미리보기를 실행하고 요약(대상 수, 날짜 출처: EXIF·파일명·수정일 비율, 예시 경로 5개)을 보여 준다. 수정일 비율이 높으면 "백업·복사 때 날짜가 바뀌었을 수 있다"고 알린다.
4. 사용자가 확인하면 `--apply`로 실행하고, 되돌리기 명령을 함께 준다.

## 하지 말 것
- 사용자 확인 없이 `--apply`를 실행하지 않는다.
- `rm`, `del` 같은 삭제 명령을 대신 제안하지 않는다. 지우는 것은 사용자가 직접 확인하고 한다.
- 파일 내용(문서 본문, 사진)을 열어 보거나 외부로 보내지 않는다. 이름·크기·날짜·해시만 쓴다.


---

<!-- 참고 파일: scripts/organize_files.py -->
## 📎 참고 파일: `scripts/organize_files.py`

#!/usr/bin/env python3
"""파일 정리기: 사진 날짜별 정리·이름 바꾸기, 종류별 폴더 정리, 중복 파일 찾기, 되돌리기.

안전 원칙
  - 기본은 '미리보기'다. 실제로 옮기려면 --apply 를 붙인다.
  - 절대 삭제하지 않는다. 중복 파일도 '_중복' 폴더로 옮길 뿐이다.
  - --apply 때마다 되돌리기 기록(정리기록_YYYYMMDD_HHMMSS.csv)을 대상 폴더에 남긴다.
  - 같은 이름이 있으면 덮어쓰지 않고 _2, _3 을 붙인다.

사용 예
  python organize_files.py photos  "D:/사진/폰백업"                  # 미리보기
  python organize_files.py photos  "D:/사진/폰백업" --dest "D:/사진/정리" --apply
  python organize_files.py types   ~/Downloads --apply                 # 문서/이미지/영상/음악/압축/설치파일/기타
  python organize_files.py dupes   "D:/사진" [--move]                   # 중복 찾기(--move: _중복 폴더로)
  python organize_files.py rename  "D:/수업자료" --pattern "{date}_{name}" --apply
  python organize_files.py undo    "D:/사진/정리/정리기록_20260308_101500.csv"

photos: 촬영일(EXIF, 없으면 파일 수정일) 기준 YYYY/YYYY-MM 폴더, 이름은 YYYYMMDD_HHMMSS.확장자.
rename 패턴: {date}(YYYYMMDD) {time}(HHMMSS) {name}(원래 이름) {n}(순번 001) {parent}(상위 폴더 이름)
필요: Python 3.9+. EXIF 읽기에 Pillow(없으면 수정일 사용). HEIC 는 수정일 사용.
"""
import argparse, csv, hashlib, os, re, shutil, sys
from datetime import datetime
from pathlib import Path

TYPES = {
    "문서": {".hwp", ".hwpx", ".doc", ".docx", ".pdf", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".txt", ".md", ".odt", ".rtf", ".key", ".pages", ".numbers"},
    "이미지": {".jpg", ".jpeg", ".png", ".gif", ".heic", ".webp", ".bmp", ".tif", ".tiff", ".svg", ".raw", ".cr2", ".nef", ".arw", ".dng"},
    "영상": {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".m4v", ".3gp", ".webm"},
    "음악": {".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg", ".wma"},
    "압축": {".zip", ".7z", ".rar", ".alz", ".egg", ".tar", ".gz"},
    "설치파일": {".exe", ".msi", ".dmg", ".pkg", ".apk"},
}
PHOTO_EXT = TYPES["이미지"] | TYPES["영상"]
SKIP_NAMES = {"desktop.ini", "thumbs.db", ".ds_store"}


def files_in(root, recursive=True, exts=None):
    root = Path(root)
    it = root.rglob("*") if recursive else root.glob("*")
    for p in it:
        if not p.is_file() or p.name.lower() in SKIP_NAMES or p.name.startswith("정리기록_"):
            continue
        if any(part.startswith(".") for part in p.relative_to(root).parts):
            continue
        if exts and p.suffix.lower() not in exts:
            continue
        yield p


def taken_time(p):
    """EXIF 촬영일 → 없으면 수정일. (datetime, 출처)"""
    if p.suffix.lower() in {".jpg", ".jpeg", ".tif", ".tiff", ".dng", ".heic", ".png", ".webp"}:
        try:
            from PIL import Image
            with Image.open(p) as im:
                ex = im.getexif()
                raw = ex.get_ifd(0x8769).get(36867) or ex.get(306)  # DateTimeOriginal, DateTime
                if raw:
                    return datetime.strptime(str(raw).strip()[:19], "%Y:%m:%d %H:%M:%S"), "EXIF"
        except Exception:
            pass
    m = re.search(r"(20\d{2})(\d{2})(\d{2})[_-]?(\d{2})(\d{2})(\d{2})", p.stem)  # IMG_20260308_101500
    if m:
        try:
            return datetime(*map(int, m.groups())), "파일명"
        except ValueError:
            pass
    return datetime.fromtimestamp(p.stat().st_mtime), "수정일"


def unique_target(t, taken):
    base, ext, k = t.with_suffix(""), t.suffix, 2
    while t.exists() or str(t).lower() in taken:
        t = Path(f"{base}_{k}{ext}")
        k += 1
    taken.add(str(t).lower())
    return t


def sha(p, block=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        while chunk := f.read(block):
            h.update(chunk)
    return h.hexdigest()


def run_plan(plan, root, apply, title):
    moves = [(s, d) for s, d in plan if Path(s) != Path(d)]
    print(f"# {title}\n\n- 대상 {len(plan)}개 · 이동/이름변경 {len(moves)}개 · {'실행' if apply else '미리보기(실제로 옮기려면 --apply)'}\n")
    for s, d in moves[:40]:
        print(f"- {Path(s).relative_to(root) if Path(s).is_relative_to(root) else s}  →  {d}")
    if len(moves) > 40:
        print(f"- … 외 {len(moves) - 40}개")
    if not apply or not moves:
        return
    log = Path(root) / f"정리기록_{datetime.now():%Y%m%d_%H%M%S}.csv"
    done = 0
    with open(log, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["원래 위치", "새 위치"])
        for s, d in moves:
            Path(d).parent.mkdir(parents=True, exist_ok=True)
            if Path(d).exists():
                print(f"건너뜀(이미 있음): {d}")
                continue
            shutil.move(s, d)
            w.writerow([s, d])
            done += 1
    print(f"\n완료: {done}개 이동 · 되돌리기 기록: {log}\n되돌리기: python organize_files.py undo \"{log}\"")


def cmd_photos(a):
    root = Path(a.folder).resolve()
    dest = Path(a.dest).resolve() if a.dest else root
    taken, plan, src_count = set(), [], {"EXIF": 0, "파일명": 0, "수정일": 0}
    for p in sorted(files_in(root, not a.no_recursive, PHOTO_EXT)):
        t, src = taken_time(p)
        src_count[src] += 1
        sub = dest / f"{t:%Y}" / f"{t:%Y-%m}"
        name = f"{t:%Y%m%d_%H%M%S}{p.suffix.lower()}" if not a.keep_names else p.name
        target = sub / name
        if p.resolve() == target.resolve():
            plan.append((str(p), str(p)))
            continue
        plan.append((str(p), str(unique_target(target, taken))))
    print(f"촬영일 출처: EXIF {src_count['EXIF']} · 파일명 {src_count['파일명']} · 수정일 {src_count['수정일']}"
          + (" (수정일은 복사·백업 때 바뀌었을 수 있음)" if src_count["수정일"] else ""))
    run_plan(plan, root, a.apply, "사진·영상 날짜별 정리")


def cmd_types(a):
    root = Path(a.folder).resolve()
    taken, plan = set(), []
    for p in sorted(files_in(root, recursive=False)):
        kind = next((k for k, exts in TYPES.items() if p.suffix.lower() in exts), "기타")
        if a.by_month:
            kind = f"{kind}/{datetime.fromtimestamp(p.stat().st_mtime):%Y-%m}"
        plan.append((str(p), str(unique_target(root / kind / p.name, taken))))
    run_plan(plan, root, a.apply, "종류별 폴더 정리 (맨 위 폴더의 파일만)")


def cmd_rename(a):
    root = Path(a.folder).resolve()
    taken, plan = set(), []
    for i, p in enumerate(sorted(files_in(root, recursive=False)), 1):
        t = datetime.fromtimestamp(p.stat().st_mtime)
        new = a.pattern.format(date=f"{t:%Y%m%d}", time=f"{t:%H%M%S}", name=p.stem, n=f"{i:03d}", parent=root.name)
        new = re.sub(r'[\\/:*?"<>|]', "_", new) + p.suffix
        plan.append((str(p), str(p) if new == p.name else str(unique_target(p.with_name(new), taken))))
    run_plan(plan, root, a.apply, f"이름 바꾸기 ({a.pattern})")


def cmd_dupes(a):
    root = Path(a.folder).resolve()
    by_size = {}
    for p in files_in(root):
        if "_중복" in p.parts:
            continue
        by_size.setdefault(p.stat().st_size, []).append(p)
    groups = {}
    for size, lst in by_size.items():
        if len(lst) < 2 or size == 0:
            continue
        for p in lst:
            groups.setdefault(sha(p), []).append(p)
    groups = {h: sorted(l, key=lambda p: (len(str(p)), str(p))) for h, l in groups.items() if len(l) > 1}
    waste = sum(l[0].stat().st_size * (len(l) - 1) for l in groups.values())
    print(f"# 중복 파일 (내용이 완전히 같은 파일)\n\n- 중복 묶음 {len(groups)}개 · 정리하면 확보되는 용량 {waste / 1024 / 1024:,.1f}MB\n")
    plan, taken = [], set()
    for h, l in sorted(groups.items(), key=lambda x: -x[1][0].stat().st_size * len(x[1])):
        print(f"- 남김: {l[0].relative_to(root)}  ({l[0].stat().st_size / 1024:,.0f}KB)")
        for p in l[1:]:
            print(f"    중복: {p.relative_to(root)}")
            plan.append((str(p), str(unique_target(root / "_중복" / p.relative_to(root), taken))))
    if a.move:
        run_plan(plan, root, a.apply, "중복 파일을 _중복 폴더로 이동 (삭제 아님)")
    elif groups:
        print("\n옮기려면 --move --apply. 확인 후 _중복 폴더를 직접 비우세요.")


def cmd_undo(a):
    log = Path(a.log)
    rows = list(csv.reader(open(log, encoding="utf-8-sig")))[1:]
    print(f"# 되돌리기\n\n- 기록 {len(rows)}건 · {'실행' if a.apply else '미리보기(실행하려면 --apply)'}")
    ok = 0
    for s, d in reversed(rows):
        if not Path(d).exists():
            print(f"- 없음(이미 옮겨짐?): {d}")
            continue
        if Path(s).exists():
            print(f"- 원래 자리에 다른 파일이 있음, 건너뜀: {s}")
            continue
        if a.apply:
            Path(s).parent.mkdir(parents=True, exist_ok=True)
            shutil.move(d, s)
        ok += 1
    print(f"- {'되돌림' if a.apply else '되돌릴 수 있음'}: {ok}건")
    if a.apply:
        for d in sorted({Path(d).parent for _, d in rows}, key=lambda p: -len(p.parts)):
            try:
                d.rmdir()  # 비어 있는 폴더만 지워짐
            except OSError:
                pass


def main():
    ap = argparse.ArgumentParser(description="파일 정리기 (기본 미리보기, 삭제 없음)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("photos")
    p.add_argument("folder")
    p.add_argument("--dest")
    p.add_argument("--keep-names", action="store_true", help="이름은 그대로, 폴더만 나눔")
    p.add_argument("--no-recursive", action="store_true")
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("types")
    p.add_argument("folder")
    p.add_argument("--by-month", action="store_true")
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("rename")
    p.add_argument("folder")
    p.add_argument("--pattern", required=True)
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("dupes")
    p.add_argument("folder")
    p.add_argument("--move", action="store_true")
    p.add_argument("--apply", action="store_true")
    p = sub.add_parser("undo")
    p.add_argument("log")
    p.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    target = Path(getattr(a, "folder", None) or Path(a.log).parent)
    if not target.exists():
        sys.exit(f"오류: 폴더가 없습니다: {target}")
    home = Path.home().resolve()
    if hasattr(a, "folder") and Path(a.folder).resolve() in (home, Path(home.anchor)):
        sys.exit("오류: 홈 폴더나 드라이브 최상위 전체는 정리하지 않습니다. 하위 폴더를 지정해 주세요.")
    {"photos": cmd_photos, "types": cmd_types, "rename": cmd_rename, "dupes": cmd_dupes, "undo": cmd_undo}[a.cmd](a)


if __name__ == "__main__":
    main()


---

# 저작권 및 이용 약관: file-organizer

송동석 (Songpro / Dustin) · AI Product Builder · Educator · Data Analyst · 즐거움은 더하고, 불편함은 덜고.
© 2026 송동석 (Songpro) · CC BY-NC 4.0 · 비영리 사용·수정·공유 가능(출처 표시) · 상업적 이용은 사전 동의 필요 · 전문: https://github.com/codersongpro/skill/blob/main/LICENSE.md
다른 곳에 공유하거나 변형해서 쓸 때는 원제작자 이름 '송동석 (Songpro)'을 반드시 표기하고, 고쳤다면 고친 사람과 내용을 함께 적습니다. 이 문구는 지우지 마세요.
