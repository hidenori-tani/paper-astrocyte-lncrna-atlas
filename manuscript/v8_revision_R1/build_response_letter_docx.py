"""Build the point-by-point response letter as a DOCX for Editorial Manager.

Editorial Manager does not accept Markdown, so the letter that is uploaded has to
be a Word file. The reviewer's own words are set in italic and indented; the
response is set plain. No bold anywhere, matching the manuscript's flat styling.

Output: ./Response_to_Reviewers.docx  (never writes outside this directory)
"""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = Path(__file__).parent
SRC = HERE / "00_response_letter.md"
OUT = HERE / "Response_to_Reviewers.docx"
assert OUT.resolve().parent == HERE.resolve(), "builder must not write outside its own directory"

# a paragraph that quotes a reviewer or the editor, e.g. **Reviewer #2 Point 7:** "..."
QUOTE_RE = re.compile(r"^\*\*((?:Reviewer #\d+|Editor) Point \d+:)\*\*\s*(.*)$", re.S)
RESPONSE_RE = re.compile(r"^\*\*(Response:)\*\*\s*(.*)$", re.S)
INLINE_ITALIC = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
INLINE_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def set_defaults(doc):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing = 1.15
    pf.space_after = Pt(10)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")


def add_runs(para, text, italic=False):
    """Render inline markdown. Bold markers are dropped; *italic* is honoured."""
    text = INLINE_LINK.sub(r"\1", text.replace("**", "")).replace("\n", " ")
    pos = 0
    while pos < len(text):
        m = INLINE_ITALIC.search(text, pos)
        if not m:
            chunk = text[pos:]
            if chunk:
                para.add_run(chunk).italic = italic
            break
        if m.start() > pos:
            para.add_run(text[pos:m.start()]).italic = italic
        para.add_run(m.group(1)).italic = True
        pos = m.end()
    for run in para.runs:
        run.bold = False


def heading(doc, text, size, space_before=18):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(8)
    add_runs(p, text)
    for run in p.runs:
        run.font.size = Pt(size)
        run.bold = False
    return p


def build():
    doc = Document()
    set_defaults(doc)
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Inches(1.0)

    blocks = [b.strip() for b in SRC.read_text().split("\n\n") if b.strip()]
    n_quotes = n_responses = 0

    for block in blocks:
        if block.startswith("---"):
            continue
        if block.startswith("# "):
            heading(doc, block[2:].strip(), 16, space_before=0)
            continue
        if block.startswith("## "):
            heading(doc, block[3:].strip(), 14)
            continue

        m = QUOTE_RE.match(block)
        if m:
            n_quotes += 1
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35)
            p.paragraph_format.space_after = Pt(6)
            add_runs(p, m.group(1) + " ")
            add_runs(p, m.group(2), italic=True)
            continue

        m = RESPONSE_RE.match(block)
        if m:
            n_responses += 1
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_runs(p, m.group(1) + " " + m.group(2))
            continue

        # the header block of the letter is several single lines
        for line in block.split("\n"):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            add_runs(p, line)

    doc.save(str(OUT))
    print(f"Wrote {OUT}  ({OUT.stat().st_size / 1024:.1f} KB)")
    print(f"  reviewer/editor points rendered: {n_quotes}; responses rendered: {n_responses}")
    return n_quotes, n_responses


if __name__ == "__main__":
    build()
