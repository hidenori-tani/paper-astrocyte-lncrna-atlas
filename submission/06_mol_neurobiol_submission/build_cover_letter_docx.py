"""Convert cover_letter.md / suggested_reviewers.md to DOCX for SNAPP portal upload."""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches

SRC = Path(__file__).parent


def add_inline(para, text):
    """Light markdown inline: **bold** and *italic*."""
    pos = 0
    while pos < len(text):
        # Find earliest of **bold** / *italic*
        bm = re.search(r"\*\*(.+?)\*\*", text[pos:])
        im = re.search(r"(?<!\*)\*([^*]+)\*(?!\*)", text[pos:])
        cands = [m for m in (bm, im) if m]
        if not cands:
            para.add_run(text[pos:])
            return
        m = min(cands, key=lambda x: x.start())
        if m.start() > 0:
            para.add_run(text[pos:pos + m.start()])
        run = para.add_run(m.group(1))
        if m is bm:
            run.bold = True
        else:
            run.italic = True
        pos = pos + m.end()


def md_to_docx(md_path, docx_path, base_font=11, line_spacing=1.15):
    md = md_path.read_text()
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(base_font)
    pf = style.paragraph_format
    pf.line_spacing = line_spacing
    pf.space_after = Pt(6)

    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

    in_table = False
    for raw in md.splitlines():
        ln = raw.rstrip()
        if not ln:
            in_table = False
            continue
        if ln.startswith("# "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            run = p.add_run(ln[2:].strip())
            run.bold = True
            run.font.size = Pt(14)
            continue
        if ln.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            run = p.add_run(ln[3:].strip())
            run.bold = True
            run.font.size = Pt(12)
            continue
        if ln.startswith("### "):
            p = doc.add_paragraph()
            run = p.add_run(ln[4:].strip())
            run.bold = True
            run.font.size = Pt(11)
            continue
        if ln.startswith("---"):
            # horizontal rule -> blank line
            doc.add_paragraph()
            continue
        if ln.startswith("- ") or ln.startswith("* "):
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, ln[2:].strip())
            continue
        if re.match(r"^\d+\.\s", ln):
            p = doc.add_paragraph(style="List Number")
            add_inline(p, re.sub(r"^\d+\.\s+", "", ln))
            continue
        # Skip markdown table rows
        if ln.startswith("|"):
            continue
        # Default paragraph
        p = doc.add_paragraph()
        add_inline(p, ln)

    doc.save(str(docx_path))
    print(f"Wrote {docx_path} ({docx_path.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    md_to_docx(SRC / "cover_letter.md", SRC / "cover_letter.docx")
    md_to_docx(SRC / "suggested_reviewers.md", SRC / "suggested_reviewers.docx")
