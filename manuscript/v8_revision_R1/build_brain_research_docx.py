"""Build a Brain Research (Elsevier)-styled DOCX from the v7_genetic_anchor markdown sources.

Brain Research submission notes:
  - Article type: Research Report / Research Article
  - Subscription route (APC $0, not gold OA at $3080)
  - Numbered sections: 1 Introduction, 2 Materials and Methods, 3 Results,
    4 Discussion, 5 Conclusions (Abstract unnumbered; back matter unnumbered)
  - Single-column, double-spaced, continuous line numbers (review style)
  - Times New Roman 12pt
  - v7 adds: independent-cohort replication (Grubman 2019), genetic anchor
    (GWAS overlap + brain eQTLs), Fig4 genetic context, Fig5 replication

Output: ./manuscript_revised_R1.docx  (never writes outside this directory)
"""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = Path(__file__).parent
V7 = HERE  # v7 source is this directory
OUT = HERE / "manuscript_revised_R1.docx"
assert OUT.resolve().parent == HERE.resolve(), "builder must not write outside its own directory"


def set_doc_defaults(doc):
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(12)
    pf = style.paragraph_format
    pf.line_spacing = 2.0
    pf.space_after = Pt(0)
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")


def add_page_number(section):
    para = section.footer.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = "PAGE"
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    run._r.append(f1); run._r.append(it); run._r.append(f2)


def add_line_numbers(section, start=1):
    sectPr = section._sectPr
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:start"), str(start))
    ln.set(qn("w:restart"), "continuous")
    sectPr.append(ln)


INLINE_BOLD = re.compile(r"\*\*(.+?)\*\*")
INLINE_ITALIC = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
INLINE_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def add_inline(para, text):
    pos = 0
    pieces = []
    while pos < len(text):
        m = INLINE_BOLD.search(text, pos)
        if not m:
            pieces.append((text[pos:], False, False)); break
        if m.start() > pos:
            pieces.append((text[pos:m.start()], False, False))
        pieces.append((m.group(1), True, False)); pos = m.end()
    expanded = []
    for ptext, b, i in pieces:
        if b:
            expanded.append((ptext, b, i)); continue
        sp = 0
        while sp < len(ptext):
            m = INLINE_ITALIC.search(ptext, sp)
            if not m:
                expanded.append((ptext[sp:], False, False)); break
            if m.start() > sp:
                expanded.append((ptext[sp:m.start()], False, False))
            expanded.append((m.group(1), False, True)); sp = m.end()
    # strip markdown links to their visible text
    for ptext, b, i in expanded:
        ptext = INLINE_LINK.sub(r"\1", ptext)
        if not ptext:
            continue
        run = para.add_run(ptext); run.bold = b; run.italic = i


def add_heading(doc, text, level):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run(text); run.font.name = "Times New Roman"
    if level == 1:
        run.font.size = Pt(13); run.bold = True
    elif level == 2:
        run.font.size = Pt(12); run.bold = True
    else:
        run.font.size = Pt(12); run.bold = True; run.italic = True
    return p


def add_paragraph(doc, text, indent_first=False):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_after = Pt(0)
    if indent_first:
        p.paragraph_format.first_line_indent = Cm(0.5)
    add_inline(p, text)
    return p


def render_plain(doc, md_text):
    """Render markdown with H2/H3 as un-numbered bold headings (title page, declarations, figures)."""
    skipped_h1 = False
    for ln in md_text.splitlines():
        ln = ln.rstrip()
        if not ln:
            continue
        h = re.match(r"^(#+)\s+(.+)$", ln)
        if h:
            lvl = len(h.group(1)); txt = h.group(2).strip()
            if lvl == 1 and not skipped_h1:
                skipped_h1 = True; continue
            add_heading(doc, txt, lvl); continue
        if re.match(r"^---+\s*$", ln):
            continue
        if ln.startswith("- ") or ln.startswith("* "):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.line_spacing = 2.0; p.paragraph_format.space_after = Pt(0)
            add_inline(p, ln[2:].strip()); continue
        add_paragraph(doc, ln)


def render_numbered(doc, md_text, section_no):
    """Render a body section with numbered subsections: section_no.h2(.h3)."""
    h2 = 0; h3 = 0
    for ln in md_text.splitlines():
        ln = ln.rstrip()
        if not ln:
            continue
        h = re.match(r"^(#+)\s+(.+)$", ln)
        if h:
            lvl = len(h.group(1)); txt = h.group(2).strip()
            if lvl == 1:
                continue  # top-level title handled by caller
            if lvl == 2:
                h2 += 1; h3 = 0
                add_heading(doc, f"{section_no}.{h2}. {txt}", 2)
            else:
                h3 += 1
                add_heading(doc, f"{section_no}.{h2}.{h3}. {txt}", 3)
            continue
        if re.match(r"^---+\s*$", ln):
            continue
        if ln.startswith("- ") or ln.startswith("* "):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.line_spacing = 2.0; p.paragraph_format.space_after = Pt(0)
            add_inline(p, ln[2:].strip()); continue
        add_paragraph(doc, ln, indent_first=True)


def read(name, base=V7):
    return (base / name).read_text()


# ---- build ----
doc = Document()
set_doc_defaults(doc)
section = doc.sections[0]
section.page_height = Cm(29.7); section.page_width = Cm(21.0)
for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
    setattr(section, m, Inches(1))
add_page_number(section)
add_line_numbers(section)

# Title page
render_plain(doc, read("01_title_page.md"))
doc.add_page_break()

# Abstract (unnumbered)
add_heading(doc, "Abstract", 1)
abs_md = re.sub(r"^#.*\n", "", read("02_abstract.md"), count=1)
add_paragraph(doc, abs_md.strip())

# Keywords (from title page)
kw_match = re.search(r"## Keywords\s*\n\n(.+)", read("01_title_page.md"))
if kw_match:
    add_heading(doc, "Keywords", 2)
    add_paragraph(doc, kw_match.group(1).strip())

doc.add_page_break()

# 1. Introduction
add_heading(doc, "1. Introduction", 1)
intro = re.sub(r"^#.*\n", "", read("03_introduction.md"), count=1)
for para in re.split(r"\n\s*\n", intro.strip()):
    if para.strip():
        add_paragraph(doc, para.strip(), indent_first=True)

# 2. Materials and Methods (strip the LLM subsection -> placed in GenAI declaration)
methods = read("04_methods.md")
methods = re.sub(r"^# Methods\s*\n", "", methods, count=1)
methods_body = re.split(r"^## Use of large language models\s*$", methods, flags=re.M)[0]
add_heading(doc, "2. Materials and Methods", 1)
render_numbered(doc, methods_body, 2)

# 3. Results
results = re.sub(r"^#.*\n", "", read("05_results.md"), count=1)
add_heading(doc, "3. Results", 1)
render_numbered(doc, results, 3)

# 4. Discussion (split off trailing "## Conclusion" -> section 5)
disc = re.sub(r"^#.*\n", "", read("06_discussion.md"), count=1)
disc_body, _, concl = disc.partition("## Conclusion")
add_heading(doc, "4. Discussion", 1)
render_numbered(doc, disc_body, 4)

# 5. Conclusions
add_heading(doc, "5. Conclusions", 1)
for para in re.split(r"\n\s*\n", concl.strip()):
    if para.strip():
        add_paragraph(doc, para.strip(), indent_first=True)

# Statements and Declarations (before references, Elsevier style)
render_plain(doc, read("10_statements.md"))

# References (Vancouver numbered)
add_heading(doc, "References", 1)
refs = re.sub(r"^#.*\n", "", read("09_references.md"), count=1)
for line in refs.strip().split("\n"):
    if not line.strip():
        continue
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5; p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.7); p.paragraph_format.first_line_indent = Cm(-0.7)
    add_inline(p, line.strip())

# Figure Legends
add_heading(doc, "Figure Legends", 1)
fig = re.sub(r"^# .*\n", "", read("07_figure_legends.md"), count=1)
render_plain(doc, "# _\n" + fig)  # dummy H1 so render_plain skips nothing real

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.save(str(OUT))
print(f"Wrote {OUT}  ({OUT.stat().st_size/1024:.1f} KB)")
