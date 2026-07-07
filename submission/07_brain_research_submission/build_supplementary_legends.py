"""Build Supplementary_Information.docx for v7 Brain Research submission.

Legends for:
  Supplementary Figures S1–S5
  Supplementary Tables S1–S8 (S7 = genetic annotation, S8 = cohort-2 replication)

Output: same directory as this script.
"""
from __future__ import annotations

from pathlib import Path

import re

from docx import Document
from docx.shared import Pt

OUT = Path(__file__).resolve().parent / "Supplementary_Information.docx"
V7_DIR = Path(__file__).resolve().parent.parent.parent / "manuscript" / "v7_genetic_anchor"

SF_LEGENDS = [
    (
        "Supplementary Figure S1. Cohort and lncRNA testing summary across the four-disorder atlas.",
        "(a) Number of cortical astrocyte nuclei retained per disorder after cell-type filtering and quality control "
        "(Alzheimer's disease, AD: 70,009 from 88 SEA-AD MTG donors; amyotrophic lateral sclerosis, ALS: 11,618 from 13 donors; "
        "multiple sclerosis, MS: 20,089 from 23 samples; major depressive disorder, MDD: 2,065 from 12 pooled patients); "
        "y-axis on log scale. (b) Number of GENCODE-annotated long non-coding RNAs interrogated per disorder following biotype "
        "filtering (AD 15,492; ALS 14,873; MS 2,978; MDD 3,840). The lower coverage in MS and MDD reflects loss of low-expression "
        "lncRNAs after additional quality control (minimum 200 genes per cell; mitochondrial content < 20%). "
        "(c) Number of differentially expressed lncRNAs at false discovery rate (FDR) < 0.05 by cell-level Wilcoxon rank-sum "
        "testing (AD 924; ALS 518; MS 376; MDD 36).",
    ),
    (
        "Supplementary Figure S2. Pan-neuroinflammation core lncRNA log2 fold-change across the four disorders.",
        "Heatmap of log2 fold-change values (disease versus control) for every member of the pan-neuroinflammation core panel, "
        "including the 25 lncRNAs consistently down-regulated (same direction) in three or more disorders and the single consistently up-regulated "
        "lncRNA MIR4300HG. Rows are sorted by mean log2 fold-change (most strongly down-regulated at the top). Em-dashes denote "
        "cells in which the lncRNA was not testable in that disorder (typically MDD, owing to the limited sample size of the public "
        "release). Compared with the curated heatmap shown in main Figure 1d, this expanded view shows the full quantitative "
        "effect-size structure of the panel and confirms the predominance of cross-disorder down-regulation. "
        "Colour scale: red, up-regulated; blue, down-regulated.",
    ),
    (
        "Supplementary Figure S3. Donor-level Astro_6-SEAAD (disease-associated astrocyte; DAA) proportions in the SEA-AD MTG cohort.",
        "Box-and-whisker plot of the per-donor fraction of Astro_6-SEAAD cells (as a percentage of all cortical astrocytes) "
        "stratified by cognitive status (cognitively normal, n = 46 donors; dementia, n = 42 donors). Individual donors are "
        "overlaid as jittered points. The disease-associated astrocyte fraction is increased 1.78-fold in dementia donors "
        "(mean 6.95% versus 3.92%; one-sided Mann–Whitney U test). This supplementary view complements main Figure 3a by "
        "displaying the full donor-level distribution and emphasising the substantial inter-donor variability characteristic "
        "of the DAA phenotype.",
    ),
    (
        "Supplementary Figure S4. Donor-level pseudobulk DESeq2 volcano plots confirming the cross-disorder atlas robustness.",
        "(a) Donor-level pseudobulk DESeq2 analysis of the SEA-AD MTG dataset (88 donors; dementia versus cognitively normal) "
        "identified 1,629 differentially expressed lncRNAs at FDR < 0.05. Red, significantly up-regulated (FDR < 0.05 and "
        "log2 fold-change > 0.25); blue, significantly down-regulated (FDR < 0.05 and log2 fold-change < −0.25); grey, not "
        "significant. Top-ranked symbols are labelled. (b) Donor-level pseudobulk DESeq2 analysis of the MS dataset (16 samples; "
        "chronic active demyelinated cortex versus control cortex) identified 44 lncRNAs at FDR < 0.05; critically, LIFR-AS1, "
        "the strongest pan-neuroinflammation core down-regulated candidate, was independently confirmed at the donor level "
        "(log2 fold-change = −1.37; FDR = 5.9 × 10⁻³). For ALS (13 donors) and MDD (2 pooled samples), pseudobulk "
        "analysis was underpowered and is therefore not shown; the corresponding cell-level Wilcoxon results are presented in "
        "main Figure 1.",
    ),
    (
        "Supplementary Figure S5. Exploratory F5 multimodal analytical framework probing the predictive value of "
        "feature modalities for lncRNA classification.",
        "Schematic overview of the exploratory F5 multimodal analytical framework used to probe feature-modality "
        "effectiveness for pan-neuroinflammation core lncRNA classification. The framework integrates three feature "
        "modalities per lncRNA: (1) RNA-FM sequence embeddings (640-dimensional mean-pooled token representations); "
        "(2) RNA secondary structure features from ViennaRNA RNAfold (minimum free energy, normalised energy, "
        "paired-base ratio, length); and (3) sequence-derived turnover proxy features (GC content, log-transformed "
        "transcript length). Outputs feed a Gradient Boosting classifier under stratified five-fold cross-validation. "
        "Feature-modality ablation results are summarised in Supplementary Table S5, and the top 50 features ranked by "
        "Gradient Boosting importance are listed in Supplementary Table S6. All cross-validated AUCs fall in the "
        "0.44–0.64 range; this analysis is exploratory and is not central to the conclusions of the main text.",
    ),
]

ST_LEGENDS = [
    (
        "Supplementary Table S1. Single-nucleus RNA sequencing cohort summary across the four-disorder atlas.",
        "Disease, primary cohort and original publication, tissue, number of donors or samples, retained astrocyte nuclei, "
        "disease-versus-control split, public accession identifiers, and the primary statistical inference framework applied "
        "to each dataset (cell-level Wilcoxon and, where donor metadata permitted, donor-level pseudobulk DESeq2).",
    ),
    (
        "Supplementary Table S2. Pan-neuroinflammation core lncRNA panel.",
        "Complete list of pan-neuroinflammation core long non-coding RNAs consistently altered (same direction) across at least three of the "
        "four disorders. Each row reports the gene symbol, direction of change, Ensembl gene identifier, per-disorder log2 "
        "fold-change and Benjamini–Hochberg adjusted P-value (FDR), and direction-consistency summary statistics (number of disorders "
        "down-regulated / up-regulated / significant; mean log2 fold-change).",
    ),
    (
        "Supplementary Table S3. Antisense or divergent locus structure of the pan-neuroinflammation core panel.",
        "Locus structure classification for each pan-neuroinflammation core lncRNA, inferred from gene-symbol suffix "
        "conventions (-AS1/-AS2/-AS3/-AS4 for antisense; -DT for divergent transcripts; HG for microRNA host genes). "
        "The inferred sense or partner gene is reported alongside the class. The bottom block tabulates the count of "
        "lncRNAs in each locus class, supporting the finding that the great majority of pan-neuroinflammation core lncRNAs "
        "originate from antisense or divergent loci of nearby protein-coding genes.",
    ),
    (
        "Supplementary Table S4. Functional enrichment of pan-neuroinflammation core sense-gene partners (g:Profiler).",
        "Output of g:Profiler functional enrichment analysis of the 14 unique sense-gene partners of the pan-neuroinflammation "
        "core antisense and divergent lncRNAs (g:SCS multiple-testing correction; databases queried: GO Biological Process, "
        "GO Molecular Function, GO Cellular Component, KEGG, Reactome, WikiPathways, miRTarBase, TRANSFAC, HPA, CORUM). "
        "Rows are sorted by adjusted P-value.",
    ),
    (
        "Supplementary Table S5. F5 multimodal ablation results.",
        "Summary of all F5 multimodal ablation experiments. Rows report per-task, per-modality five-fold stratified "
        "cross-validation results: mean and standard deviation of ROC AUC (Tasks 1 and 3) and accuracy (Task 2). "
        "Tasks: (1) pan-neuroinflammation versus negative (n = 500); (2) four-class classification "
        "(DAA-specific / globally-suppressed / pan-UP / negative; n = 500); (3) DAA-specific versus other "
        "pan-neuroinflammation (n = 250). The final row contains the M6 cross-modal attention experiment "
        "(RNA-FM fine-tuned with auxiliary structure and turnover features; executed on Google Colab T4 GPU).",
    ),
    (
        "Supplementary Table S6. Top 50 features ranked by F5 Task 1 Gradient Boosting importance.",
        "The 50 single features with the largest Gradient Boosting importance for the Task 1 classifier "
        "(pan-neuroinflammation versus negative). Columns: rank, feature name, modality (RNA-FM, k-mer, structure, "
        "turnover proxy or other), and Gradient Boosting importance value. This table complements Supplementary Figure S5.",
    ),
    (
        "Supplementary Table S7. Genetic annotation for pan-neuroinflammation core lncRNAs.",
        "Per-lncRNA annotation from the M7 genetic analysis (honest downgrade: positional overlap and descriptive eQTL only). "
        "Columns: lncRNA, locus chromosome, positional GWAS locus overlap (±100 kb, Boolean), "
        "overlapping disorders (if any), brain eQTL presence, and brain eQTL level (lncRNA-level or host-gene-level). "
        "The unsound eVariant–GWAS matching and approximate posterior-probability columns were removed. "
        "NOTE: GWAS-locus enrichment was tested by permutation against "
        "length-matched random genomic intervals and was non-significant for every disorder (all permutation P > 0.05; "
        "AD P = 0.79, ALS P = 1.0, MS P = 1.0, MDD P = 0.30). Formal colocalization was not performed (the public GTEx "
        "interface returns only significant variant–gene pairs, not the full cis-window summary statistics required); no "
        "eVariant–GWAS matching is claimed. The genetic layer provides genetic context for individual members, not "
        "germline-risk evidence across the panel.",
    ),
    (
        "Supplementary Table S8. Independent-cohort replication in Grubman 2019 AD snRNA-seq data.",
        "Replication results for pan-neuroinflammation core lncRNAs in an independent Alzheimer's disease single-nucleus "
        "RNA-seq cohort (Grubman et al., 2019; NCBI GEO GSE138852; entorhinal cortex). Columns: lncRNA gene symbol, "
        "discovery direction (from the four-disorder atlas), cell-level log2 fold-change, nominal P-value and "
        "Benjamini-Hochberg FDR in cohort 2, batch pseudobulk log2 fold-change, nominal P-value and FDR in cohort 2, "
        "and same-direction agreement with discovery (cell-level). "
        "16 of 25 pan-NI core lncRNAs were present in the Grubman cohort; 2 Y-linked sex-chromosome lncRNAs (TTTY10, TTTY14; "
        "derived as chromosome == Y in the core-locus table) "
        "were excluded for consistency with the discovery atlas's exclusion of XIST, leaving 14 tested; "
        "13 of 14 moved in the same direction as discovery "
        "(binomial P = 1.8 × 10⁻³, two-sided, H0: probability of same direction = 0.5); of the 14 tested, 9 survive "
        "FDR < 0.05 at the cell level and 1 (GNA14-AS1) at the batch pseudobulk level (both recomputable from the deposited FDR columns). "
        "Pseudobulk is a donor-pair batch analysis (3 AD vs 3 control batches; the public release is batch-pooled). "
        "Rows with excluded_sex_chromosome=True are retained for transparency.",
    ),
]


_BOLD = re.compile(r"\*\*(.+?)\*\*")
_ITAL = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")


def add_inline(para, text: str) -> None:
    """Render a markdown line with **bold** and *italic* into a paragraph."""
    pieces = []
    pos = 0
    while pos < len(text):
        m = _BOLD.search(text, pos)
        if not m:
            pieces.append((text[pos:], False, False)); break
        if m.start() > pos:
            pieces.append((text[pos:m.start()], False, False))
        pieces.append((m.group(1), True, False)); pos = m.end()
    out = []
    for ptext, b, i in pieces:
        if b:
            out.append((ptext, b, i)); continue
        sp = 0
        while sp < len(ptext):
            m = _ITAL.search(ptext, sp)
            if not m:
                out.append((ptext[sp:], False, False)); break
            if m.start() > sp:
                out.append((ptext[sp:m.start()], False, False))
            out.append((m.group(1), False, True)); sp = m.end()
    for ptext, b, i in out:
        if not ptext:
            continue
        run = para.add_run(ptext); run.bold = b; run.italic = i


def add_note_s1(doc: Document) -> None:
    """Append Supplementary Note S1 (demoted F5 analysis) and its cited references.

    The note's embedded Supplementary Figure 5 legend is dropped because that legend
    is already emitted in SF_LEGENDS. The note's [N] citations share the main
    manuscript reference numbering; the cited entries are reproduced here (at their
    main-list numbers) so the Supplementary Information is self-contained.
    """
    note = (V7_DIR / "SUPP_noteS1_F5.md").read_text()
    note = note.split("## Supplementary Figure 5 legend")[0].rstrip()
    doc.add_paragraph()
    for ln in note.splitlines():
        ln = ln.rstrip()
        if not ln:
            continue
        h = re.match(r"^(#+)\s+(.+)$", ln)
        if h:
            lvl = len(h.group(1)); txt = h.group(2).strip()
            p = doc.add_paragraph(); run = p.add_run(txt)
            run.bold = True; run.font.size = Pt(13 if lvl == 1 else 12)
            continue
        p = doc.add_paragraph(); add_inline(p, ln)
    refmap = {}
    for m in re.finditer(r"(?m)^(\d+)\.\s+(.*)$", (V7_DIR / "09_references.md").read_text()):
        refmap[int(m.group(1))] = m.group(2).strip()
    doc.add_paragraph()
    h = doc.add_paragraph(); run = h.add_run("References cited in Supplementary Note S1")
    run.bold = True; run.font.size = Pt(12)
    for n in (17, 18, 39, 40, 41, 47, 48):
        if n in refmap:
            p = doc.add_paragraph(); add_inline(p, f"{n}. {refmap[n]}")


def add_legend(doc: Document, title: str, body: str) -> None:
    p   = doc.add_paragraph()
    run = p.add_run(title)
    run.bold      = True
    run.font.size = Pt(11)
    doc.add_paragraph(body)


def main() -> None:
    doc   = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    h   = doc.add_paragraph()
    run = h.add_run("Supplementary Information")
    run.bold      = True
    run.font.size = Pt(14)

    sub = doc.add_paragraph()
    run = sub.add_run(
        "Astrocyte long non-coding RNA atlas across Alzheimer's disease, "
        "amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"
    )
    run.italic = True
    sub.add_run("\nHidenori Tani — Yokohama University of Pharmacy")

    doc.add_paragraph()
    h2  = doc.add_paragraph()
    run = h2.add_run("Supplementary Figure Legends")
    run.bold      = True
    run.font.size = Pt(12)

    for title, body in SF_LEGENDS:
        add_legend(doc, title, body)

    doc.add_paragraph()
    h3  = doc.add_paragraph()
    run = h3.add_run("Supplementary Table Legends")
    run.bold      = True
    run.font.size = Pt(12)

    for title, body in ST_LEGENDS:
        add_legend(doc, title, body)

    add_note_s1(doc)

    doc.save(OUT)
    print(f"Wrote {OUT}")

    # ── Quick text verification ──────────────────────────────────────────────
    from docx import Document as _Doc
    check = _Doc(str(OUT))
    full_text = "\n".join(p.text for p in check.paragraphs)
    for tag in ["S1", "S2", "S3", "S4", "S5",
                "S6", "S7", "S8",
                "Table S1", "Table S2", "Table S3", "Table S4",
                "Table S5", "Table S6", "Table S7", "Table S8",
                "Figure S1", "Figure S2", "Figure S3", "Figure S4", "Figure S5",
                "Supplementary Note S1", "39.", "47.", "48."]:
        found = tag in full_text
        print(f"  {'OK' if found else 'MISSING':6s}  '{tag}'")


if __name__ == "__main__":
    main()
