#!/usr/bin/env python3
"""NEIS 바이트 계산기 (학생부 문장 분량 확인용).

일반적으로 알려진 기준: 한글 3바이트, 영문·숫자·공백·문장부호(ASCII) 1바이트, 줄바꿈 2바이트.
학교·교육청 안내가 다르면 아래 상수만 고친다.

사용:
  python3 count_neis_bytes.py "물의 상태 변화 실험에서 ..."     # 문장 하나
  python3 count_neis_bytes.py -f 문장.txt --limit 1500          # 파일, 한 줄 = 한 학생
  echo "문장" | python3 count_neis_bytes.py                     # 표준입력
"""
import argparse, sys

ASCII_BYTES = 1     # 영문·숫자·공백·ASCII 문장부호
NEWLINE_BYTES = 2   # 줄바꿈(Enter)
OTHER_BYTES = 3     # 한글·한자·전각 기호 등 그 밖의 문자


def neis_bytes(text: str) -> int:
    text = text.replace("\r\n", "\n")
    return sum(NEWLINE_BYTES if c == "\n" else ASCII_BYTES if ord(c) < 128 else OTHER_BYTES for c in text)


def main():
    p = argparse.ArgumentParser(description="NEIS 바이트 계산")
    p.add_argument("text", nargs="?", help="계산할 문장 (없으면 -f 또는 표준입력)")
    p.add_argument("-f", "--file", help="한 줄에 한 문장씩 적힌 텍스트 파일")
    p.add_argument("--limit", type=int, help="바이트 한도 (넘으면 표시)")
    a = p.parse_args()

    if a.file:
        lines = open(a.file, encoding="utf-8").read().splitlines()
    elif a.text:
        lines = [a.text]
    else:
        lines = sys.stdin.read().splitlines()

    print("번호\t바이트\t글자수\t판정\t앞부분")
    for i, line in enumerate((l for l in lines if l.strip()), 1):
        b = neis_bytes(line)
        mark = "" if not a.limit else ("초과 %d" % (b - a.limit) if b > a.limit else "OK")
        print(f"{i}\t{b}\t{len(line)}\t{mark}\t{line[:20]}")


if __name__ == "__main__":
    main()
