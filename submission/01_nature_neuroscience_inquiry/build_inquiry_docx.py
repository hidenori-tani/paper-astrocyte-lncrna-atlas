"""Generate Presubmission Inquiry DOCX for Nature Neuroscience."""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUTPUT = "Tani_NatureNeuroscience_Presubmission_Inquiry.docx"

doc = Document()

# Page margins (1 inch all around — standard letter format)
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Default font: Times New Roman 11pt
style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(11)
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.line_spacing = 1.15

def add_para(text, bold=False, italic=False, alignment=None, space_after=8):
    p = doc.add_paragraph()
    if alignment is not None:
        p.alignment = alignment
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)
    run.bold = bold
    run.italic = italic
    return p

def add_para_mixed(parts, alignment=None, space_after=8):
    """parts: list of (text, bold, italic)"""
    p = doc.add_paragraph()
    if alignment is not None:
        p.alignment = alignment
    p.paragraph_format.space_after = Pt(space_after)
    for text, bold, italic in parts:
        run = p.add_run(text)
        run.font.name = "Times New Roman"
        run.font.size = Pt(11)
        run.bold = bold
        run.italic = italic
    return p

# Date (top-right standard letter format)
add_para("May 2, 2026", alignment=WD_ALIGN_PARAGRAPH.RIGHT, space_after=18)

# Salutation
add_para("Dear Editor,", space_after=12)

# Body paragraph 1: opening + title
add_para_mixed([
    ("I am writing to inquire whether ", False, False),
    ("Nature Neuroscience", False, True),
    (" would consider our manuscript, ", False, False),
    ("“Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions,”", True, False),
    (" for publication.", False, False),
], space_after=12)

# Body paragraph 2: problem + what we did
add_para(
    "While reactive astrocytes drive pathology across neurodegenerative and psychiatric disorders, "
    "the non-coding RNA networks governing these state transitions remain undefined at cross-disease scale. "
    "We integrate single-nucleus RNA sequencing of 97,692 human cortical astrocytes from "
    "Alzheimer’s disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder, "
    "and identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four conditions.",
    space_after=12
)

# Body paragraph 3: two regimes + antisense insight
add_para_mixed([
    ("Two functional regimes emerge: a disease-associated astrocyte (DAA)–specific class (", False, False),
    ("RMST", False, True),
    (", ", False, False),
    ("LINC01515", False, True),
    (", ", False, False),
    ("MEF2C-AS1", False, True),
    (") marking reactive state transitions, and a globally-suppressed class (", False, False),
    ("LIFR-AS1", False, True),
    (", ", False, False),
    ("ARHGAP5-AS1", False, True),
    (") reflecting pan-disease astrocyte stress. Strikingly, 14 of 15 down-regulated pan-neuroinflammation "
     "lncRNAs originate from antisense or divergent loci of genes encoding astrocyte–neuron contact "
     "and motility regulators—suggesting their loss contributes mechanistically to the homeostatic "
     "process retraction documented in reactive astrocytes.", False, False),
], space_after=12)

# Body paragraph 4: AI framework
add_para(
    "Using a multimodal AI framework, we find that different lncRNA classes are predicted by "
    "fundamentally different feature modalities: pretrained sequence embeddings discriminate "
    "pan-neuroinflammation lncRNAs from controls, whereas sequence-derived turnover dynamics "
    "outperform sequence embeddings for distinguishing DAA-specific from globally-suppressed lncRNAs. "
    "This task-specific modality effectiveness suggests RNA turnover, not sequence alone, "
    "carries state-transition information.",
    space_after=12
)

# Body paragraph 5: precedent + manuscript info
add_para_mixed([
    ("This is a discovery-stage resource that computationally prioritizes candidates for downstream "
     "mechanistic study, in the spirit of recent reactive astrocyte atlases (Habib et al. 2020 ", False, False),
    ("Nat Neurosci", False, True),
    ("; Mathys et al. 2019 ", False, False),
    ("Nature", False, True),
    ("). The full manuscript is approximately 4,931 words with four main figures.", False, False),
], space_after=18)

# Closing
add_para("Sincerely,", space_after=36)

# Signature block
add_para("Hidenori Tani, Ph.D.", bold=True, space_after=2)
add_para("Associate Professor", space_after=2)
add_para("Yokohama University of Pharmacy", space_after=2)
add_para("hidenori.tani@yok.hamayaku.ac.jp", space_after=0)

doc.save(OUTPUT)
print(f"Saved: {OUTPUT}")
