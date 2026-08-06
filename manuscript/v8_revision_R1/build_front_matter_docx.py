"""Build the separate Editorial Manager items as DOCX, from the manuscript's own sources.

Editorial Manager keeps the items uploaded with the previous version unless they are
replaced. The original submission carried a title page, an abstract, highlights and a
graphical abstract that all describe the claims this revision withdraws, so every one of
them has to be replaced. Building them from the same Markdown that produces the
manuscript is what keeps them from drifting apart again.

Outputs (this directory): Cover_Letter.docx, Title_Page.docx, Abstract.docx, Highlights.docx
"""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = Path(__file__).parent
for name in ("Cover_Letter.docx", "Title_Page.docx", "Abstract.docx", "Highlights.docx"):
    assert (HERE / name).resolve().parent == HERE.resolve(), "must not write outside this directory"

INLINE_ITALIC = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
INLINE_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def set_defaults(doc, spacing=1.15):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing = spacing
    pf.space_after = Pt(8)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")


def add_runs(para, text):
    """Inline markdown. Bold markers are dropped; *italic* is honoured. No bold anywhere."""
    text = INLINE_LINK.sub(r"\1", text.replace("**", ""))
    pos = 0
    while pos < len(text):
        m = INLINE_ITALIC.search(text, pos)
        if not m:
            if text[pos:]:
                para.add_run(text[pos:])
            break
        if m.start() > pos:
            para.add_run(text[pos:m.start()])
        para.add_run(m.group(1)).italic = True
        pos = m.end()
    for run in para.runs:
        run.bold = False


def render(src_name, out_name, spacing=1.15, drop_heading=False, bullets=False):
    doc = Document()
    set_defaults(doc, spacing)
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Inches(1.0)

    text = (HERE / src_name).read_text()
    if drop_heading:
        text = re.sub(r"^#.*\n", "", text, count=1)

    n_para = 0
    for block in [b for b in text.split("\n\n") if b.strip()]:
        block = block.strip()
        if block.startswith("---"):
            continue
        if block.startswith("#"):
            p = doc.add_paragraph()
            add_runs(p, block.lstrip("#").strip())
            for run in p.runs:
                run.font.size = Pt(14)
            n_para += 1
            continue
        for line in block.split("\n"):
            line = line.strip()
            if not line:
                continue
            if bullets and line.startswith("- "):
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.space_after = Pt(4)
                add_runs(p, line[2:].strip())
            else:
                p = doc.add_paragraph()
                if len(block.split("\n")) > 1:
                    p.paragraph_format.space_after = Pt(2)
                add_runs(p, line)
            n_para += 1

    out = HERE / out_name
    doc.save(str(out))
    print(f"  {out_name:<22}{out.stat().st_size/1024:>8.1f} KB  {n_para} paragraphs")
    return n_para


def render_section(src_name, heading, out_name):
    """Pull one section out of the statements file, so the separate Editorial Manager
    item and the manuscript can never say different things."""
    text = (HERE / src_name).read_text()
    m = re.search(rf"^##\s*{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    if not m:
        raise SystemExit(f"section {heading!r} not found in {src_name}")
    tmp = HERE / f".__{out_name}.md"
    tmp.write_text(f"# {heading}\n\n{m.group(1).strip()}\n")
    try:
        n = render(tmp.name, out_name)
    finally:
        tmp.unlink()
    return n


if __name__ == "__main__":
    render("00_cover_letter.md", "Cover_Letter.docx")
    render("01_title_page.md", "Title_Page.docx")
    render("02_abstract.md", "Abstract.docx", drop_heading=True)
    render("08_highlights.md", "Highlights.docx", drop_heading=True, bullets=True)
    render_section("10_statements.md", "Data Availability", "Data_Availability.docx")
    render_section("10_statements.md",
                   "Declaration of generative AI and AI-assisted technologies "
                   "in the manuscript preparation process",
                   "Declaration_of_Generative_AI.docx")
