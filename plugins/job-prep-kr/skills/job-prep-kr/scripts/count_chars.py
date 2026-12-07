#!/usr/bin/env python3
"""자기소개서 글자 수 세기.

사용법:
  python count_chars.py 파일.txt            # 파일 전체
  python count_chars.py 파일.md --split     # '## ' 제목마다 문항별로
  echo "텍스트" | python count_chars.py -     # 표준 입력
  python count_chars.py 파일.txt --limit 1000 --basis with_spaces

출력: 공백 포함, 공백 제외, UTF-8 바이트, EUC-KR 기준 바이트(한글 2바이트).
--limit를 주면 제한 대비 비율과 90~100% 범위 여부를 함께 보여준다.
"""
import argparse
import re
import sys


def counts(text: str) -> dict:
    text = text.replace("\r\n", "\n").strip("\n")
    with_spaces = len(text)
    without_spaces = len(re.sub(r"\s", "", text))
    utf8_bytes = len(text.encode("utf-8"))
    euckr_bytes = sum(1 if ord(c) < 128 else 2 for c in text)
    return {
        "with_spaces": with_spaces,
        "without_spaces": without_spaces,
        "utf8_bytes": utf8_bytes,
        "euckr_bytes": euckr_bytes,
    }


def split_sections(text: str):
    """'## 제목' 단위로 나눈다. 인용(>)으로 시작하는 글자 수 표기 줄과 '(제한: …)' 줄은 뺀다."""
    sections, title, buf = [], None, []
    for line in text.splitlines():
        if line.startswith("## "):
            if title is not None:
                sections.append((title, "\n".join(buf)))
            title, buf = line[3:].strip(), []
        elif title is not None:
            if line.startswith(">") or line.strip().startswith("(제한:"):
                continue
            buf.append(line)
    if title is not None:
        sections.append((title, "\n".join(buf)))
    return sections


def report(name: str, text: str, limit: int | None, basis: str) -> str:
    c = counts(text)
    line = (f"{name}: 공백 포함 {c['with_spaces']}자 / 공백 제외 {c['without_spaces']}자 / "
            f"UTF-8 {c['utf8_bytes']}바이트 / 한글2바이트 기준 {c['euckr_bytes']}바이트")
    if limit:
        value = c[basis]
        ratio = value / limit * 100
        status = "적정(90~100%)" if 90 <= ratio <= 100 else ("초과" if ratio > 100 else "부족")
        line += f"\n  제한 {limit} ({basis}) 대비 {ratio:.1f}% → {status}"
    return line


def main():
    p = argparse.ArgumentParser(description="자기소개서 글자 수 세기")
    p.add_argument("path", help="파일 경로, 표준 입력은 -")
    p.add_argument("--split", action="store_true", help="'## ' 제목별로 나눠 세기")
    p.add_argument("--limit", type=int, help="글자 수 제한")
    p.add_argument("--basis", default="with_spaces",
                   choices=["with_spaces", "without_spaces", "utf8_bytes", "euckr_bytes"],
                   help="제한 기준 (기본: 공백 포함)")
    a = p.parse_args()
    text = sys.stdin.read() if a.path == "-" else open(a.path, encoding="utf-8").read()
    if a.split:
        sections = split_sections(text)
        if not sections:
            print("'## ' 제목을 찾지 못해 전체를 셉니다.")
            print(report("전체", text, a.limit, a.basis))
        for title, body in sections:
            print(report(title, body, a.limit, a.basis))
    else:
        print(report("전체", text, a.limit, a.basis))


if __name__ == "__main__":
    main()
