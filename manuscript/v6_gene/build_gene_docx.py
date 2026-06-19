"""Build a *Gene* (Elsevier)-styled DOCX from the frozen v5_molneuro markdown sources.

Scientific content is reused verbatim from ../v5_molneuro (single source of truth).
Gene-specific transformations only:
  - Numbered sections: 1 Introduction, 2 Materials and Methods, 3 Results,
    4 Discussion, 5 Conclusions (Abstract unnumbered; back matter unnumbered).
  - The "Use of large language models" subsection is removed from Methods and
    re-expressed as Gene's required "Declaration of generative AI..." in v6_gene
    declarations (04_statements_declarations_gene.md).
  - The Discussion's trailing "## Conclusion" subsection is promoted to a
    standalone numbered "5. Conclusions" section.
  - Single-column, double-spaced, continuous line numbers (review-friendly).
Output: ./manuscript_gene.docx
"""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = Path(__file__).parent
V5 = HERE.parent / "v5_molneuro"
OUT = HERE / "manuscript_gene.docx"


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


def read(name, base=V5):
    return (base / name).read_text()


def correct(text, pairs, label):
    """Apply (old,new) string corrections; abort if a target string is missing."""
    for old, new in pairs:
        if old not in text:
            raise SystemExit(f"CORRECTION MISS [{label}]: {old[:60]!r} not found in source")
        text = text.replace(old, new)
    return text


# 30->25 core corrections for sections still read from v5 (intro, discussion)
INTRO_FIX = [(
    "This analysis identifies 30 pan-neuroinflammation lncRNAs concordantly dysregulated across at least three of the four disorders—of which two (ARHGAP5-AS1 and LIFR-AS1) reach significance in all four—",
    "This analysis identifies 25 pan-neuroinflammation lncRNAs concordantly down-regulated across at least three of the four disorders—of which one (LINC00174) reaches significance in all four, while ARHGAP5-AS1 and LIFR-AS1 are significant in three and concordantly reduced in the underpowered MDD cohort—",
), (
    "comprising 97,692 astrocytes from 136 donors",
    "comprising 103,781 astrocytes from 136 donors",
)]
# ALS donor-count harmonization (cohort = 13 donors; "15 effective donors" was inconsistent)
METHODS_FIX = [(
    "For ALS (15 effective donors) and MDD (2 pooled samples)",
    "For ALS (13 donors) and MDD (2 pooled samples)",
)]
DISC_FIX = [(
    "(i) a 30-lncRNA pan-neuroinflammation core—of which two (ARHGAP5-AS1 and LIFR-AS1) reach significance in all four disorders—",
    "(i) a 25-lncRNA pan-neuroinflammation core—of which one (LINC00174) reaches significance in all four disorders—",
)]


# ---- build ----
doc = Document()
set_doc_defaults(doc)
section = doc.sections[0]
section.page_height = Cm(29.7); section.page_width = Cm(21.0)
for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
    setattr(section, m, Inches(1))
add_page_number(section)
add_line_numbers(section)

# Title page (lean, Gene-styled — funding/contributions/acknowledgments moved to back matter)
render_plain(doc, read("01_title_page_gene.md", base=HERE))
doc.add_page_break()

# Abstract (unnumbered)
add_heading(doc, "Abstract", 1)
abs_md = re.sub(r"^#.*\n", "", read("02_abstract_gene.md", base=HERE), count=1)
add_paragraph(doc, abs_md.strip())

# 1. Introduction
add_heading(doc, "1. Introduction", 1)
intro = re.sub(r"^#.*\n", "", read("03_introduction_molneuro.md"), count=1)
intro = correct(intro, INTRO_FIX, "introduction")
for para in re.split(r"\n\s*\n", intro.strip()):
    add_paragraph(doc, para.strip(), indent_first=True)

# 2. Materials and Methods (strip the LLM subsection -> moved to declarations)
methods = read("04_methods_molneuro.md")
methods = re.sub(r"^# Methods\s*\n", "", methods, count=1)
methods = re.split(r"^## Use of large language models\s*$", methods, flags=re.M)[0]
methods = correct(methods, METHODS_FIX, "methods")
add_heading(doc, "2. Materials and Methods", 1)
render_numbered(doc, methods, 2)

# 3. Results
results = re.sub(r"^#.*\n", "", read("05_results_gene.md", base=HERE), count=1)
add_heading(doc, "3. Results", 1)
render_numbered(doc, results, 3)

# 4. Discussion (split off trailing "## Conclusion" -> section 5)
disc = re.sub(r"^#.*\n", "", read("06_discussion_molneuro.md"), count=1)
disc = correct(disc, DISC_FIX, "discussion")
disc_body, _, concl = disc.partition("## Conclusion")
add_heading(doc, "4. Discussion", 1)
render_numbered(doc, disc_body, 4)

# 5. Conclusions
add_heading(doc, "5. Conclusions", 1)
for para in re.split(r"\n\s*\n", concl.strip()):
    if para.strip():
        add_paragraph(doc, para.strip(), indent_first=True)

# Declarations (Gene-styled, from v6_gene) — placed before the reference list per Elsevier/Gene policy
render_plain(doc, read("04_statements_declarations_gene.md", base=HERE))

# References (unnumbered)
add_heading(doc, "References", 1)
refs = re.sub(r"^#.*\n", "", read("09_references_molneuro_doi.md"), count=1)
for line in refs.strip().split("\n"):
    if not line.strip():
        continue
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5; p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.7); p.paragraph_format.first_line_indent = Cm(-0.7)
    add_inline(p, line.strip())

# Figure Captions
add_heading(doc, "Figure Captions", 1)
fig = re.sub(r"^# .*\n", "", read("07_figure_legends_gene.md", base=HERE), count=1)
render_plain(doc, "# _\n" + fig)  # dummy H1 so render_plain skips nothing real

doc.save(str(OUT))
print(f"Wrote {OUT}  ({OUT.stat().st_size/1024:.1f} KB)")
