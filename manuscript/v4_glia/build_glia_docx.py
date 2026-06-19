#!/usr/bin/env python3
"""Build Glia (Wiley) Original Research Article submission DOCX from v4_glia markdown.

All citations in v4_glia/*.md are already in Glia name-year format
(e.g., "(Liddelow et al., 2017)"). This builder simply assembles the
markdown files into a single DOCX with Times New Roman 12pt and 1-inch margins.
"""

from __future__ import annotations
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


def add_line_numbers(doc: Document):
    """Enable continuous line numbering on the left side of every page.

    Reviewers reference manuscripts by line, so a single-pass numbering
    that restarts only at section breaks is conventional.
    """
    for section in doc.sections:
        sectPr = section._sectPr
        lnNumType = OxmlElement("w:lnNumType")
        lnNumType.set(qn("w:countBy"), "1")  # number every line
        lnNumType.set(qn("w:start"), "1")
        lnNumType.set(qn("w:restart"), "continuous")  # continuous across pages
        lnNumType.set(qn("w:distance"), "360")  # 0.25 inch from text (twips)
        sectPr.append(lnNumType)

ROOT = Path("/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain")
V4 = ROOT / "manuscript/v4_glia"
SUB = ROOT / "submission/04_glia_submission"

# ----- Markdown parsing -----------------------------------------------------

SKIP_HEADING_PATTERNS: list[str] = []


def should_skip_heading(text: str) -> bool:
    for pat in SKIP_HEADING_PATTERNS:
        if re.match(pat, text, re.IGNORECASE):
            return True
    return False


SKIP_PARAGRAPH_PATTERNS = [
    r"^\*\*Status\*\*:",
    r"^Status:",
    r"^\*\*Word count\*\*:",
    r"^Word count:",
]


def should_skip_paragraph(text: str) -> bool:
    s = text.strip()
    for pat in SKIP_PARAGRAPH_PATTERNS:
        if re.match(pat, s):
            return True
    return False


def add_paragraph_with_runs(doc, text):
    """Add a paragraph parsing simple **bold**, *italic*, and `code` markdown inline."""
    p = doc.add_paragraph()
    pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)")
    parts = pattern.split(text)
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            r = p.add_run(part[2:-2])
            r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            r = p.add_run(part[1:-1])
            r.italic = True
        elif part.startswith("`") and part.endswith("`"):
            r = p.add_run(part[1:-1])
            r.font.name = "Courier New"
        else:
            p.add_run(part)
    return p


def process_markdown(md_text: str, doc: Document, label: str = ""):
    """Convert markdown to docx."""
    lines = md_text.split("\n")
    in_code = False
    skip_table = False

    buf: list[str] = []

    def flush():
        if buf:
            joined = " ".join(s.strip() for s in buf if s.strip())
            if joined and not should_skip_paragraph(joined):
                add_paragraph_with_runs(doc, joined)
            buf.clear()

    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            flush()
            in_code = not in_code
            i += 1
            continue
        if in_code:
            i += 1
            continue

        if line.strip() == "---":
            flush()
            i += 1
            continue

        if line.startswith("|"):
            flush()
            skip_table = True
            i += 1
            continue
        elif skip_table and line.strip() == "":
            skip_table = False
            i += 1
            continue
        elif skip_table:
            i += 1
            continue

        if line.startswith("# "):
            flush()
            heading = line[2:].strip()
            if not should_skip_heading(heading):
                doc.add_heading(heading, level=1)
            i += 1
            continue
        if line.startswith("## "):
            flush()
            heading = line[3:].strip()
            if not should_skip_heading(heading):
                doc.add_heading(heading, level=2)
            i += 1
            continue
        if line.startswith("### "):
            flush()
            heading = line[4:].strip()
            if not should_skip_heading(heading):
                doc.add_heading(heading, level=3)
            i += 1
            continue
        if line.startswith("#### "):
            flush()
            heading = line[5:].strip()
            if not should_skip_heading(heading):
                doc.add_heading(heading, level=4)
            i += 1
            continue

        if line.startswith("- ") or line.startswith("* "):
            flush()
            content = line[2:].strip()
            p = doc.add_paragraph(style="List Bullet")
            pattern = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*)")
            parts = pattern.split(content)
            for part in parts:
                if not part:
                    continue
                if part.startswith("**") and part.endswith("**"):
                    r = p.add_run(part[2:-2])
                    r.bold = True
                elif part.startswith("*") and part.endswith("*") and len(part) > 2:
                    r = p.add_run(part[1:-1])
                    r.italic = True
                else:
                    p.add_run(part)
            i += 1
            continue
        if re.match(r"^\d+\.\s", line):
            flush()
            content = line.strip()
            add_paragraph_with_runs(doc, content)
            i += 1
            continue

        if line.strip() == "":
            flush()
            i += 1
            continue

        buf.append(line)
        i += 1

    flush()


def main():
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    for section in doc.sections:
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)

    files_in_order = [
        (V4 / "01_title_page.md", "title page"),
        (V4 / "02_abstract_250w.md", "abstract"),
        (V4 / "03_introduction.md", "introduction"),
        (V4 / "04_methods.md", "methods"),
        (V4 / "05_results.md", "results"),
        (V4 / "06_discussion.md", "discussion"),
        (V4 / "08_front_matter.md", "front matter"),
        (V4 / "09_references_glia.md", "references"),
        (V4 / "07_figure_legends.md", "figure legends"),
    ]

    for path, label in files_in_order:
        if not path.exists():
            print(f"WARNING: missing {path}")
            continue
        md = path.read_text()
        process_markdown(md, doc, label)
        doc.add_page_break()

    # Continuous line numbering on the left margin (reviewer-friendly)
    add_line_numbers(doc)

    out = V4 / "manuscript.docx"
    doc.save(str(out))
    print(f"✅ Manuscript: {out}")

    # Cover letter as separate DOCX
    cl_md_path = SUB / "04_cover_letter_glia.md"
    if cl_md_path.exists():
        cl_md = cl_md_path.read_text()
        m = re.search(r"```(.*?)```", cl_md, re.DOTALL)
        cl_doc = Document()
        cl_style = cl_doc.styles["Normal"]
        cl_style.font.name = "Times New Roman"
        cl_style.font.size = Pt(12)
        for section in cl_doc.sections:
            section.left_margin = Inches(1)
            section.right_margin = Inches(1)
            section.top_margin = Inches(1)
            section.bottom_margin = Inches(1)
        if m:
            body = m.group(1).strip()
            for line in body.split("\n"):
                cl_doc.add_paragraph(line)
        cl_out = SUB / "cover_letter.docx"
        cl_doc.save(str(cl_out))
        print(f"✅ Cover letter: {cl_out}")

    # Copy manuscript.docx to submission folder as well
    import shutil
    sub_manuscript = SUB / "manuscript.docx"
    shutil.copy(str(out), str(sub_manuscript))
    print(f"✅ Manuscript copied to submission folder: {sub_manuscript}")


if __name__ == "__main__":
    main()
