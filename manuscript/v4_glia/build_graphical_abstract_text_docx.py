#!/usr/bin/env python3
"""Build the Graphical Abstract text as a stand-alone DOCX for Glia submission.

Output: submission/04_glia_submission/graphical_abstract_text.docx
Font: Times New Roman 12pt, 1-inch margins (matches manuscript.docx).
"""

from __future__ import annotations
from pathlib import Path

from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

ROOT = Path("/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain")
SUB = ROOT / "submission/04_glia_submission"

MANUSCRIPT_TITLE = (
    "Astrocyte long non-coding RNA atlas across Alzheimer's disease, "
    "amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"
)
AUTHOR = "Hidenori Tani, Ph.D."

GA_TEXT = (
    "Integrating 97,692 cortical astrocytes from 136 donors across Alzheimer's disease, "
    "ALS, multiple sclerosis, and major depression, this cross-disorder atlas identifies "
    "30 pan-neuroinflammation long non-coding RNAs partitioning into a DAA-specific class "
    "marking reactive state transitions and a globally-suppressed class reflecting "
    "pan-disease astrocyte stress. Turnover proxies outperform sequence embeddings for "
    "DAA-state prediction."
)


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

    # Heading
    h = doc.add_heading("Graphical Abstract", level=1)
    h.alignment = WD_ALIGN_PARAGRAPH.LEFT

    # Manuscript title (small italic context line)
    p_title = doc.add_paragraph()
    p_title.add_run("Manuscript: ").bold = True
    run_title = p_title.add_run(MANUSCRIPT_TITLE)
    run_title.italic = True

    # Author line
    p_author = doc.add_paragraph()
    p_author.add_run("Author: ").bold = True
    p_author.add_run(f"{AUTHOR} (sole author)")

    # Blank spacer
    doc.add_paragraph("")

    # The Graphical Abstract text itself
    p_label = doc.add_paragraph()
    p_label.add_run("Graphical Abstract text").bold = True

    p_ga = doc.add_paragraph(GA_TEXT)
    p_ga.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Blank spacer
    doc.add_paragraph("")

    # Compliance footer
    word_count = len(GA_TEXT.split())
    char_count = len(GA_TEXT)
    p_foot = doc.add_paragraph()
    foot_run = p_foot.add_run(
        f"[Word count: {word_count} words · Character count: {char_count} characters · "
        f"Wiley standard: 50–60 words / ≤450 characters]"
    )
    foot_run.italic = True
    foot_run.font.size = Pt(10)

    out = SUB / "graphical_abstract_text.docx"
    doc.save(str(out))
    print(f"✅ Graphical Abstract text DOCX: {out}")
    print(f"   word count: {word_count}, char count: {char_count}")
    print(f"   size: {out.stat().st_size/1024:.1f} KB")


if __name__ == "__main__":
    main()
