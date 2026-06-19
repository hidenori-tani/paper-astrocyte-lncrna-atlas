"""
Build docx files for Cell Systems pre-submission inquiry package.

Generates:
1. Tani_CellSystems_Inquiry_v3.1.docx          - The inquiry letter body
2. Tani_CellSystems_Inquiry_TitleAbstract.docx - Title + 149-word abstract
3. Tani_CellSystems_Inquiry_FigureLegends.docx - 4 figure legends (200-250 words each)
"""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT_DIR = Path(__file__).parent
DOCX_DIR = OUT_DIR / "docx"
DOCX_DIR.mkdir(exist_ok=True)


def set_default_style(doc, font="Times New Roman", size=11):
    style = doc.styles["Normal"]
    style.font.name = font
    style.font.size = Pt(size)


def add_heading(doc, text, level=1):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    if level == 1:
        run.font.size = Pt(14)
    elif level == 2:
        run.font.size = Pt(12)
    return p


def add_para(doc, text, italic=False, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.italic = italic
    run.bold = bold
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.line_spacing = 1.15
    return p


# =========================================================
# 1. Inquiry letter docx (v3.1 reconciled)
# =========================================================
def build_inquiry_letter():
    doc = Document()
    set_default_style(doc)

    # Subject line
    p = doc.add_paragraph()
    r = p.add_run("Subject: Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders")
    r.bold = True
    p.paragraph_format.space_after = Pt(12)

    # Body
    add_para(doc, "Dear Cell Systems Editors,")

    add_para(doc,
        'We submit a pre-submission inquiry for our manuscript "Cross-disorder lncRNA atlas of '
        'human astrocytes identifies turnover-coupled markers of reactive transitions," which '
        'addresses a systems-level question: which biological modalities—sequence, structure, '
        'or metabolic turnover—best predict lncRNA roles in disease states?'
    )

    add_para(doc,
        "By integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes across "
        "Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive "
        "disorder, we identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across "
        'all four disorders. These resolve into two functional regimes: a "Reactive-Transition" '
        'class (e.g., RMST) and a "Global-Stress" class (e.g., LIFR-AS1). Notably, 14 of 15 '
        "pan-disease down-regulated lncRNAs originate from antisense or divergent loci of genes "
        "governing astrocyte–neuron contact and motility, suggesting a unified loss-of-regulation "
        "mechanism for the process retraction documented in reactive glia."
    )

    add_para(doc,
        "To interpret these signatures, we developed a multimodal AI framework benchmarking "
        "pretrained sequence embeddings (RNA-FM) against sequence-derived turnover proxies. "
        "Systematic ablation reveals a modality-dependent functional logic: sequence embeddings "
        "best capture lncRNA identity, whereas turnover features alone discriminate state "
        "transitions (5-fold CV AUC 0.64 ± 0.08 vs 0.44 ± 0.07; the latter at chance "
        "level, indicating a decoupling of primary sequence from state-transition prediction). "
        "Furthermore, at n = 500 lncRNAs, simple feature concatenation outperforms cross-modal "
        "attention fine-tuning, defining an architectural boundary for multimodal lncRNA "
        "prediction in low-N biological contexts."
    )

    add_para(doc,
        "This study fits the Cell Systems Article category by operationalizing lncRNA biology "
        "through a quantitative, modality-conditional framework, moving beyond descriptive "
        "atlases. It directly addresses a central systems-biology question: when do mechanistic "
        "features outperform learned representations of sequence?"
    )

    add_para(doc,
        "The manuscript is approximately 5,000 words with four main figures, within the journal's "
        "Article format. All analysis code and the unified cross-disorder data object are prepared "
        "for public release with anonymous reviewer access during peer review."
    )

    add_para(doc,
        "We welcome your feedback on whether this work fits the scope of Cell Systems."
    )

    add_para(doc, "Sincerely,")

    add_para(doc, "Hidenori Tani, Ph.D.")
    add_para(doc, "Associate Professor")
    add_para(doc, "Yokohama University of Pharmacy")
    add_para(doc, "601 Matano-cho, Totsuka-ku, Yokohama 245-0066, Japan")
    add_para(doc, "Tel: +81-45-859-1300")
    add_para(doc, "Email: hidenori.tani@yok.hamayaku.ac.jp")

    path = DOCX_DIR / "Tani_CellSystems_Inquiry_v3.1.docx"
    doc.save(path)
    print(f"  ✓ {path.name}")


# =========================================================
# 2. Title + Abstract docx
# =========================================================
def build_title_abstract():
    doc = Document()
    set_default_style(doc)

    add_heading(doc, "Title", level=2)
    add_para(doc,
        "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled "
        "markers of reactive transitions"
    )

    add_heading(doc, "Authors", level=2)
    add_para(doc, "Hidenori Tani")

    add_heading(doc, "Affiliations", level=2)
    add_para(doc, "Yokohama University of Pharmacy, 601 Matano-cho, Totsuka-ku, Yokohama 245-0066, Japan")

    add_heading(doc, "Correspondence", level=2)
    add_para(doc, "hidenori.tani@yok.hamayaku.ac.jp")

    add_heading(doc, "Abstract", level=2)
    abstract_text = (
        "Reactive astrocyte transitions drive pathology across diverse neuroinflammatory "
        "disorders, yet the non-coding RNA regulators of these transitions remain poorly "
        "characterized at cross-disease scale. Here we integrate single-nucleus RNA sequencing "
        "of 97,692 human cortical astrocytes from Alzheimer's disease, amyotrophic lateral "
        "sclerosis, multiple sclerosis, and major depressive disorder, and identify 30 long "
        "non-coding RNAs (lncRNAs) concordantly dysregulated across disorders. Two functional "
        "regimes emerge: a disease-associated astrocyte (DAA)–specific class (RMST, LINC01515, "
        "MEF2C-AS1) that marks reactive state transitions, and a globally-suppressed class "
        "(LIFR-AS1, ARHGAP5-AS1) that reflects pan-disease stress. Gene-set analysis indicates "
        "that pan-neuroinflammation lncRNAs preferentially target astrocyte–neuron contact and "
        "motility regulators. Within a multimodal AI framework, sequence-derived turnover proxies "
        "outperform pretrained RNA language model embeddings for predicting DAA-specific markers "
        "(AUC 0.64 vs 0.44), revealing task-specific modality effectiveness as a property of "
        "lncRNA functional prediction."
    )
    add_para(doc, abstract_text)

    word_count = len(abstract_text.split())
    p = doc.add_paragraph()
    r = p.add_run(f"[Abstract word count: {word_count} / Cell Systems limit: 150]")
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x80, 0x80, 0x80)

    path = DOCX_DIR / "Tani_CellSystems_Inquiry_TitleAbstract.docx"
    doc.save(path)
    print(f"  ✓ {path.name}  (abstract: {word_count} words)")


# =========================================================
# 3. Figure legends docx
# =========================================================
def build_figure_legends():
    doc = Document()
    set_default_style(doc)

    add_heading(doc, "Figure Legends", level=1)
    add_para(doc,
        "Pre-submission Inquiry: Cross-disorder lncRNA atlas of human astrocytes "
        "identifies turnover-coupled markers of reactive transitions",
        italic=True
    )

    # --- Figure 1 ---
    add_heading(doc, "Figure 1. Cross-disorder atlas of human cortical astrocyte long non-coding RNAs.", level=2)
    add_para(doc,
        "(a) Schematic of the four-disorder single-nucleus RNA-sequencing integration. Four publicly "
        "available human cortical datasets—SEA-AD MTG for Alzheimer's disease (AD; 88 donors, 70,009 "
        "astrocytes), C9-ALS frontal cortex for amyotrophic lateral sclerosis (ALS; 13 donors, 11,618 "
        "astrocytes), GSE277430 cortex/white matter for multiple sclerosis (MS; 23 samples, 14,400 "
        "astrocytes), and GSE262854 amygdala for major depressive disorder (MDD; 12 patients pooled, "
        "2,065 astrocytes)—were uniformly reprocessed and integrated. Following batch correction and "
        "quality filtering, the unified cross-disorder atlas contains 97,692 cortical astrocytes from "
        "136 donors. (b) Number of "
        "long non-coding RNAs (lncRNAs) significantly differentially expressed (cell-level Wilcoxon, "
        "FDR<0.05) per disorder, separated by direction (orange: UP in disease; blue: DOWN). "
        "Down-regulation predominates across all four disorders. (c) Per-disorder ratio of DOWN to "
        "UP differentially expressed lncRNAs, ordered AD<ALS<MS<MDD. (d) Heatmap of the top 25 "
        "pan-neuroinflammation core lncRNAs (rows, ordered by cross-disorder concordance) across "
        "four disorders (columns). Color encodes log2 fold change (disease vs control); blue = down, "
        "red = up. The DAA-specific class (e.g., RMST, MEF2C-AS1, LINC01515) and globally-suppressed "
        "class (e.g., LIFR-AS1, ARHGAP5-AS1) are visible as distinct clusters."
    )

    # --- Figure 2 ---
    add_heading(doc, "Figure 2. Pan-neuroinflammation lncRNAs target astrocyte–neuron contact and motility regulators.", level=2)
    add_para(doc,
        "(a) g:Profiler functional enrichment of the sense-gene partners of the pan-neuroinflammation "
        "core lncRNA panel. x-axis: −log10(adjusted P). Dot size: number of enriched genes. Dot "
        "color: source category (blue = GO Biological Process; green = GO Cellular Component; yellow "
        "= miRNA target; gray = transcription factor motif). Cell motility, locomotion, cell–cell "
        "junction, and the Sox-10 transcription factor motif dominate the top-ranked terms, providing "
        "a coherent biological interpretation for the loss of antisense and divergent regulators in "
        "reactive astrocytes. Red dashed line: FDR=0.05 threshold. (b) Network visualization of "
        "pan-neuroinflammation core antisense and divergent lncRNAs (gray nodes) and their sense-gene "
        "partners (colored by functional category: blue, cell motility; orange, intercellular junction; "
        "green, transcription factor). Edges represent sense–antisense or divergent locus "
        "relationships. Fourteen of fifteen strongly down-regulated pan-neuroinflammation lncRNAs "
        "originate from antisense or divergent loci of genes governing homeostatic astrocyte function—"
        "suggesting a unified loss-of-regulation mechanism for the process retraction documented in "
        "reactive astrocytes."
    )

    # --- Figure 3 ---
    add_heading(doc, "Figure 3. Two molecular regimes: DAA-specific reactive markers versus globally-suppressed pan-neuroinflammation lncRNAs.", level=2)
    add_para(doc,
        "(a) Volcano plot of lncRNA differential expression in Astro_6-SEAAD (DAA-equivalent) versus "
        "other supertypes. Significantly down-regulated lncRNAs in DAA are highlighted in blue, "
        "up-regulated in orange. The DAA-specific class members (RMST, LINC01515, MEF2C-AS1, "
        "LINC02328) are explicitly labeled. (b) MIR4300HG paradox: although MIR4300HG is up-regulated "
        "disease-wide at the bulk-disorder level, its mean expression is lowest in Astro_6-SEAAD "
        "(orange bar)—illustrating why DAA-supertype-resolved analysis is essential to distinguish "
        "reactive-state-specific signals from confounded bulk-level patterns. This partition motivates "
        "the two-regime model (DAA-specific vs globally-suppressed) that organizes the pan-disease "
        "lncRNA core panel."
    )

    # --- Figure 4 ---
    add_heading(doc, "Figure 4. F5 multimodal AI framework reveals task-specific modality effectiveness.", level=2)
    add_para(doc,
        "(a) F5 architecture overview. Three input modalities—(1) Sequence: pretrained RNA-FM "
        "640-dimensional mean-pooled embeddings; (2) Structure: ViennaRNA RNAfold-derived features "
        "(MFE and paired ratio, 4 dimensions); (3) Turnover proxy: GC content and log-length (2 "
        "dimensions, BRIC-seq-motivated)—are fused either by simple feature concatenation (M5: "
        "GradientBoostingClassifier; AUC 0.598) or by cross-modal attention fine-tuning of RNA-FM "
        "(M6; AUC 0.479). Two prediction tasks are evaluated: Pan-NI vs Negative, and DAA-specific "
        "vs Global. (b) Task 1 (Pan-NI vs Negative; n=500) ablation results. Mean ± SD AUC over "
        "5-fold CV; GradientBoosting classifier. RNA-FM sequence embeddings rank highest among single "
        "modalities (AUC 0.593); F5 Full and F5+k-mer match this performance. Turnover proxy alone "
        "provides no signal for this task (AUC 0.481). (c) Task 3 (DAA-specific vs Globally-suppressed; "
        "n=250) ablation results. Turnover proxy alone is the strongest single modality "
        "(AUC 0.6375 ± 0.080), significantly above chance; RNA-FM, by contrast, performs at chance "
        "level (AUC 0.4443 ± 0.071; 95% CI includes 0.5), indicating a decoupling of primary "
        "sequence from state-transition discrimination. (d) Cross-modal attention fine-tuning (M6) "
        "underperforms the simple feature concatenation baseline (M5) at n=500 (Δ = −0.119; M6 "
        "individual fold AUCs shown as dots). This boundary-defining negative result delineates the "
        "practical scale at which complex multimodal architectures fail to outperform simple "
        "alternatives in lncRNA functional prediction."
    )

    path = DOCX_DIR / "Tani_CellSystems_Inquiry_FigureLegends.docx"
    doc.save(path)
    print(f"  ✓ {path.name}")


def main():
    print("Building Cell Systems Inquiry docx package...")
    print(f"Output dir: {DOCX_DIR}\n")
    build_inquiry_letter()
    build_title_abstract()
    build_figure_legends()
    print("\nDone.")


if __name__ == "__main__":
    main()
