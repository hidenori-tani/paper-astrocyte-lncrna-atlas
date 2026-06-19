"""Build Mol Neurobiol Springer-style DOCX from v5_molneuro markdown sources.

Structure (per Mol Neurobiol guidelines):
1. Title page (title, author, affiliation, ORCID, corresponding, Acknowledgments, Funding, Author Contributions, Keywords)
2. Abstract
3. Introduction
4. Methods (with LLM disclosure)
5. Results
6. Discussion
7. References (numbered, Springer Basic format)
8. Statements and Declarations
9. Figure Captions
"""
import re
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = Path(__file__).parent
OUT = SRC / "manuscript.docx"

FILES_ORDER = [
    ("title_page", "01_title_page_molneuro.md"),
    ("abstract", "02_abstract_250w_molneuro.md"),
    ("introduction", "03_introduction_molneuro.md"),
    ("methods", "04_methods_molneuro.md"),
    ("results", "05_results_molneuro.md"),
    ("discussion", "06_discussion_molneuro.md"),
    ("references", "09_references_molneuro_doi.md"),
    ("declarations", "10_statements_declarations.md"),
    ("figures", "07_figure_legends_molneuro_styled.md"),
]


def set_doc_defaults(doc):
    """Set Times New Roman 10pt and double spacing per Springer."""
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Times New Roman"
    font.size = Pt(10)
    # Double line spacing
    pf = style.paragraph_format
    pf.line_spacing = 2.0
    pf.space_after = Pt(0)
    # Set rFonts for east-asian compat
    rFonts = style.element.rPr.rFonts if style.element.rPr is not None else None
    if rFonts is None:
        rPr = style.element.rPr
        if rPr is None:
            rPr = OxmlElement("w:rPr")
            style.element.append(rPr)
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")


def add_page_number(section):
    """Add page numbers via field code in footer."""
    footer = section.footer
    para = footer.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = para.add_run()
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)


# Light Markdown parser sufficient for our subset
INLINE_BOLD = re.compile(r"\*\*(.+?)\*\*")
INLINE_ITALIC = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")
INLINE_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def add_inline(para, text):
    """Add text with bold/italic/link inline formatting."""
    # Simple sequential parse: split by **bold** then *italic* then [text](url)
    # Process bold spans first
    pos = 0
    pieces = []  # list of (text, bold, italic, link)
    while pos < len(text):
        m = INLINE_BOLD.search(text, pos)
        if not m:
            pieces.append((text[pos:], False, False, None))
            break
        if m.start() > pos:
            pieces.append((text[pos:m.start()], False, False, None))
        pieces.append((m.group(1), True, False, None))
        pos = m.end()

    # Process italics within non-bold pieces
    expanded = []
    for ptext, b, i, l in pieces:
        if b:
            expanded.append((ptext, b, i, l))
            continue
        sub_pos = 0
        while sub_pos < len(ptext):
            m = INLINE_ITALIC.search(ptext, sub_pos)
            if not m:
                expanded.append((ptext[sub_pos:], False, False, None))
                break
            if m.start() > sub_pos:
                expanded.append((ptext[sub_pos:m.start()], False, False, None))
            expanded.append((m.group(1), False, True, None))
            sub_pos = m.end()

    # Process links (skip for simplicity if not present)
    final = []
    for ptext, b, i, l in expanded:
        if "[" not in ptext or "](" not in ptext:
            final.append((ptext, b, i, l))
            continue
        sub_pos = 0
        while sub_pos < len(ptext):
            m = INLINE_LINK.search(ptext, sub_pos)
            if not m:
                final.append((ptext[sub_pos:], b, i, None))
                break
            if m.start() > sub_pos:
                final.append((ptext[sub_pos:m.start()], b, i, None))
            final.append((m.group(1), b, i, m.group(2)))
            sub_pos = m.end()

    for ptext, b, i, l in final:
        if not ptext:
            continue
        run = para.add_run(ptext)
        run.bold = b
        run.italic = i


def add_heading(doc, text, level):
    """Add a heading paragraph styled per Springer (no Word heading numbering)."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 2.0
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    if level == 1:
        run.font.size = Pt(12)
        run.bold = True
    elif level == 2:
        run.font.size = Pt(11)
        run.bold = True
    else:
        run.font.size = Pt(10)
        run.bold = True
        run.italic = True
    return p


def add_paragraph(doc, text, indent_first=False):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 2.0
    p.paragraph_format.space_after = Pt(0)
    if indent_first:
        p.paragraph_format.first_line_indent = Cm(0.5)
    add_inline(p, text)
    return p


def parse_md_block(doc, md_text, section_key):
    """Parse a markdown block and add to doc. Skip top-level '#' (becomes section title set externally)."""
    lines = md_text.splitlines()
    i = 0
    skipped_top_h1 = False
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln:
            i += 1
            continue
        # heading levels
        h_match = re.match(r"^(#+)\s+(.+)$", ln)
        if h_match:
            level = len(h_match.group(1))
            head_text = h_match.group(2).strip()
            if level == 1 and not skipped_top_h1:
                # Skip the top-level heading; it's the section title we set
                skipped_top_h1 = True
                i += 1
                continue
            # Map heading levels: H1->1, H2->2, H3->3
            add_heading(doc, head_text, level)
            i += 1
            continue
        # horizontal rule (skip)
        if re.match(r"^---+\s*$", ln):
            i += 1
            continue
        # bullet list
        if ln.startswith("- ") or ln.startswith("* "):
            text = ln[2:].strip()
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.line_spacing = 2.0
            p.paragraph_format.space_after = Pt(0)
            add_inline(p, text)
            i += 1
            continue
        # numbered list (1. ...) — used in references; treat as paragraph
        # paragraph
        add_paragraph(doc, ln)
        i += 1


# --- main build ---
doc = Document()
set_doc_defaults(doc)

# Page setup: A4, 1-inch margins
section = doc.sections[0]
section.page_height = Cm(29.7)
section.page_width = Cm(21.0)
section.top_margin = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin = Inches(1)
section.right_margin = Inches(1)
add_page_number(section)

# Title page block
title_page_path = SRC / "01_title_page_molneuro.md"
parse_md_block(doc, title_page_path.read_text(), "title_page")
doc.add_page_break()

# Abstract block (no top heading in md; add our own)
abstract_md = (SRC / "02_abstract_250w_molneuro.md").read_text()
add_heading(doc, "Abstract", 1)
# Drop the "# Abstract" line from md
abstract_md = re.sub(r"^#.*\n", "", abstract_md)
add_paragraph(doc, abstract_md.strip())

# Introduction
add_heading(doc, "Introduction", 1)
intro_md = (SRC / "03_introduction_molneuro.md").read_text()
intro_md = re.sub(r"^#.*\n", "", intro_md, count=1)
for para in re.split(r"\n\s*\n", intro_md.strip()):
    add_paragraph(doc, para.strip(), indent_first=True)

# Methods
add_heading(doc, "Materials and Methods", 1)
methods_md = (SRC / "04_methods_molneuro.md").read_text()
methods_md = re.sub(r"^# Methods\s*\n", "", methods_md)
parse_md_block(doc, methods_md, "methods")

# Results
add_heading(doc, "Results", 1)
results_md = (SRC / "05_results_molneuro.md").read_text()
results_md = re.sub(r"^#.*\n", "", results_md, count=1)
parse_md_block(doc, results_md, "results")

# Discussion
add_heading(doc, "Discussion", 1)
disc_md = (SRC / "06_discussion_molneuro.md").read_text()
disc_md = re.sub(r"^#.*\n", "", disc_md, count=1)
parse_md_block(doc, disc_md, "discussion")

# References
add_heading(doc, "References", 1)
refs_md = (SRC / "09_references_molneuro_doi.md").read_text()
refs_md = re.sub(r"^#.*\n", "", refs_md, count=1)
for line in refs_md.strip().split("\n"):
    if not line.strip():
        continue
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.left_indent = Cm(0.7)
    p.paragraph_format.first_line_indent = Cm(-0.7)
    add_inline(p, line.strip())

# Statements and Declarations
decl_md = (SRC / "10_statements_declarations.md").read_text()
decl_md = re.sub(r"^# .*\n", "", decl_md, count=1)
add_heading(doc, "Statements and Declarations", 1)
parse_md_block(doc, decl_md, "declarations")

# Figure Captions
fig_md = (SRC / "07_figure_legends_molneuro_styled.md").read_text()
fig_md = re.sub(r"^# .*\n", "", fig_md, count=1)
add_heading(doc, "Figure Captions", 1)
parse_md_block(doc, fig_md, "figures")

doc.save(str(OUT))
print(f"Wrote {OUT}")
print(f"Size: {OUT.stat().st_size / 1024:.1f} KB")
