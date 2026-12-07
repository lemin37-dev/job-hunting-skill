#!/usr/bin/env python3
"""간단한 Markdown을 .docx로 변환한다 (이력서, 자기소개서용).

사용법: python make_docx.py 입력.md 출력.docx

지원: # ~ ### 제목, 문단, '- ' 목록, '1. ' 번호 목록, '> ' 인용, **굵게**, 표(| a | b |).
python-docx가 없으면 설치를 시도하고, 실패하면 안내 후 종료한다.
"""
import re
import subprocess
import sys


def ensure_docx():
    try:
        import docx  # noqa: F401
    except ImportError:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "python-docx"])
        except Exception:
            sys.exit("python-docx를 설치할 수 없습니다. Markdown 파일을 그대로 제공하세요.")


def add_runs(paragraph, text):
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"):
            paragraph.add_run(part[2:-2]).bold = True
        elif part:
            paragraph.add_run(part)


def convert(src, dst):
    ensure_docx()
    from docx import Document
    from docx.oxml.ns import qn
    from docx.shared import Pt

    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Malgun Gothic"
    style.font.size = Pt(10.5)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), "맑은 고딕")

    lines = open(src, encoding="utf-8").read().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                table = doc.add_table(rows=len(rows), cols=max(len(r) for r in rows))
                table.style = "Table Grid"
                for r, cells in enumerate(rows):
                    for c, val in enumerate(cells):
                        add_runs(table.cell(r, c).paragraphs[0], val)
            continue
        m = re.match(r"^(#{1,3})\s+(.*)", line)
        if m:
            doc.add_heading(m.group(2), level=len(m.group(1)) - 1 if len(m.group(1)) > 1 else 0)
        elif re.match(r"^[-*]\s+", line):
            add_runs(doc.add_paragraph(style="List Bullet"), re.sub(r"^[-*]\s+", "", line))
        elif re.match(r"^\d+\.\s+", line):
            add_runs(doc.add_paragraph(style="List Number"), re.sub(r"^\d+\.\s+", "", line))
        elif line.startswith(">"):
            add_runs(doc.add_paragraph(style="Quote"), line.lstrip("> "))
        else:
            add_runs(doc.add_paragraph(), line)
        i += 1
    doc.save(dst)
    print(f"저장: {dst}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("사용법: python make_docx.py 입력.md 출력.docx")
    convert(sys.argv[1], sys.argv[2])
