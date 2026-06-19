"""Generate EM-ready DOCX for the Gene submission wrapper files:
  Highlights.docx, cover_letter.docx, suggested_reviewers.docx
from the corrected markdown sources in this folder.
"""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = Path(__file__).parent


def base_doc():
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(11)
    rpr = st.element.get_or_add_rPr(); rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), "Times New Roman"); rf.set(qn("w:hAnsi"), "Times New Roman")
    rpr.append(rf)
    return doc


def add_md_para(doc, text):
    """Render one paragraph with **bold** inline."""
    p = doc.add_paragraph()
    for i, seg in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not seg:
            continue
        r = p.add_run(seg); r.bold = (i % 2 == 1)
    return p


# ---- Highlights.docx ----
hl = base_doc()
h = hl.add_paragraph(); r = h.add_run("Highlights"); r.bold = True; r.font.size = Pt(13)
bullets = [ln[2:].strip() for ln in (HERE / "01_highlights.md").read_text().splitlines()
           if ln.startswith("- ")]
assert all(len(b) <= 85 for b in bullets), "a highlight exceeds 85 chars"
for b in bullets:
    hl.add_paragraph(b, style="List Bullet")
hl.save(HERE / "Highlights.docx")
print(f"Highlights.docx: {len(bullets)} bullets, max len {max(len(b) for b in bullets)}")

# ---- cover_letter.docx ----
cl = base_doc()
for ln in (HERE / "02_cover_letter_gene.md").read_text().splitlines():
    ln = ln.rstrip()
    if ln.startswith("# "):
        continue
    if not ln:
        cl.add_paragraph("")
        continue
    m = re.match(r"^(\d+)\.\s+(.*)", ln)
    if m:
        p = cl.add_paragraph(style="List Number")
        for i, seg in enumerate(re.split(r"\*\*(.+?)\*\*", m.group(2))):
            if seg:
                rr = p.add_run(seg); rr.bold = (i % 2 == 1)
    else:
        add_md_para(cl, ln)
cl.save(HERE / "cover_letter.docx")
print("cover_letter.docx written")

# ---- suggested_reviewers.docx ----
rv = base_doc()
h = rv.add_paragraph(); r = h.add_run("Suggested Reviewers — Gene"); r.bold = True; r.font.size = Pt(13)
reviewers = [
    ("Igor Ulitsky", "Weizmann Institute of Science, Israel", "lncRNA function, genomics, sequence-to-function modeling"),
    ("Maite Huarte", "CIMA, University of Navarra, Spain", "lncRNA biology in disease; expression-based lncRNA discovery"),
    ("Naomi Habib", "Hebrew University of Jerusalem, Israel", "single-nucleus RNA-seq of human brain; astrocyte (DAA) states"),
    ("Michael V. Sofroniew", "UCLA, USA", "reactive astrocyte biology; astrocyte-neuron interaction"),
    ("Gustavo Turecki", "McGill University, Canada", "molecular genomics of major depressive disorder"),
]
tbl = rv.add_table(rows=1, cols=4); tbl.style = "Table Grid"
for j, t in enumerate(["Reviewer", "Institution", "Expertise", "Email (verify)"]):
    c = tbl.rows[0].cells[j].paragraphs[0].add_run(t); c.bold = True
for name, inst, exp in reviewers:
    cells = tbl.add_row().cells
    cells[0].text = name; cells[1].text = inst; cells[2].text = exp; cells[3].text = ""
rv.add_paragraph("")
rv.add_paragraph("Note: institutional emails to be filled by the author before EM entry (not fabricated). No opposed reviewers.")
rv.save(HERE / "suggested_reviewers.docx")
print(f"suggested_reviewers.docx: {len(reviewers)} reviewers")


def render_md_doc(src, out, title_run=None):
    """Render a simple markdown file: '## X' -> bold heading, lines -> paragraphs."""
    doc = base_doc()
    if title_run:
        t = doc.add_paragraph().add_run(title_run); t.bold = True; t.font.size = Pt(14)
    for ln in (HERE / src).read_text().splitlines():
        ln = ln.rstrip()
        if ln.startswith("# "):      # top-level title -> skip (use title_run)
            continue
        if ln.startswith("## "):
            r = doc.add_paragraph().add_run(ln[3:].strip()); r.bold = True; r.font.size = Pt(12)
            continue
        if not ln:
            continue
        add_md_para(doc, ln)
    doc.save(HERE / out)
    return out


# ---- Title_page.docx (with author details) ----
render_md_doc("01_title_page_gene.md", "Title_page.docx", title_run="Title Page")
print("Title_page.docx written")

# ---- Abstract.docx ----
ab = base_doc()
h = ab.add_paragraph().add_run("Abstract"); h.bold = True; h.font.size = Pt(13)
abs_txt = re.sub(r"^#.*\n", "", (HERE / "02_abstract_gene.md").read_text(), count=1).strip()
ab.add_paragraph(abs_txt)
ab.save(HERE / "Abstract.docx")
print(f"Abstract.docx written ({len(abs_txt.split())} words)")
