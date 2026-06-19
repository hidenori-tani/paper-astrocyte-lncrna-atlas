"""Build Supplementary_Information.docx: legends for SF1-5 and ST1-6."""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.shared import Pt

OUT = Path(__file__).resolve().parent / "Supplementary_Information.docx"


SF_LEGENDS = [
    (
        "Supplementary Figure 1. Cohort and lncRNA testing summary across the four-disorder atlas.",
        "(a) Number of cortical astrocyte nuclei retained per disorder after cell-type filtering and quality control (Alzheimer's disease, AD: 70,009 from 88 SEA-AD MTG donors; amyotrophic lateral sclerosis, ALS: 11,618 from 13 donors; multiple sclerosis, MS: 20,089 from 23 samples; major depressive disorder, MDD: 2,065 from 12 pooled patients); y-axis on log scale. (b) Number of GENCODE-annotated long non-coding RNAs interrogated per disorder following biotype filtering (AD 15,492; ALS 14,873; MS 2,978; MDD 3,840). The lower coverage in MS and MDD reflects loss of low-expression lncRNAs after additional quality control (minimum 200 genes per cell; mitochondrial content < 20%). (c) Number of differentially expressed lncRNAs at false discovery rate (FDR) < 0.05 by cell-level Wilcoxon rank-sum testing (AD 924; ALS 518; MS 376; MDD 36).",
    ),
    (
        "Supplementary Figure 2. Pan-neuroinflammation core lncRNA log2 fold-change across the four disorders.",
        "Heatmap of log2 fold-change values (disease versus control) for every member of the pan-neuroinflammation core panel, including the 25 lncRNAs concordantly down-regulated in three or more disorders and the single concordantly up-regulated lncRNA MIR4300HG. Rows are sorted by mean log2 fold-change (most strongly down-regulated at the top). Em-dashes denote cells in which the lncRNA was not testable in that disorder (typically MDD, owing to the limited sample size of the public release). Compared with the curated heatmap shown in main Figure 1d, this expanded view shows the full quantitative effect-size structure of the panel and confirms the predominance of cross-disorder down-regulation. Colour scale: red, up-regulated; blue, down-regulated.",
    ),
    (
        "Supplementary Figure 3. Donor-level Astro_6-SEAAD (disease-associated astrocyte; DAA) proportions in the SEA-AD MTG cohort.",
        "Box-and-whisker plot of the per-donor fraction of Astro_6-SEAAD cells (as a percentage of all cortical astrocytes) stratified by cognitive status (cognitively normal, n = 46 donors; dementia, n = 42 donors). Individual donors are overlaid as jittered points. The disease-associated astrocyte fraction is increased 1.78-fold in dementia donors (mean 6.95% versus 3.92%; one-sided Mann–Whitney U test). This supplementary view complements main Figure 3a by displaying the full donor-level distribution and emphasising the substantial inter-donor variability characteristic of the DAA phenotype.",
    ),
    (
        "Supplementary Figure 4. Donor-level pseudobulk DESeq2 volcano plots confirming the cross-disorder atlas robustness.",
        "(a) Donor-level pseudobulk DESeq2 analysis of the SEA-AD MTG dataset (88 donors; dementia versus cognitively normal) identified 1,629 differentially expressed lncRNAs at FDR < 0.05. Red, significantly up-regulated (FDR < 0.05 and log2 fold-change > 0.25); blue, significantly down-regulated (FDR < 0.05 and log2 fold-change < −0.25); grey, not significant. Top-ranked symbols are labelled. (b) Donor-level pseudobulk DESeq2 analysis of the MS dataset (16 samples; chronic active demyelinated cortex versus control cortex) identified 44 lncRNAs at FDR < 0.05; critically, LIFR-AS1, the strongest pan-neuroinflammation core down-regulated candidate, was independently confirmed at the donor level (log2 fold-change = −1.37; FDR = 5.9 × 10⁻³). For ALS (15 effective donors) and MDD (2 pooled samples), pseudobulk analysis was underpowered and is therefore not shown; the corresponding cell-level Wilcoxon results are presented in main Figure 1.",
    ),
    (
        "Supplementary Figure 5. F5 feature importance for the pan-neuroinflammation versus negative classifier (Task 1).",
        "(a) Top 25 features ranked by Gradient Boosting feature importance from the Task 1 classifier (pan-neuroinflammation versus negative controls, n = 500 lncRNAs). Bars are colour-coded by feature modality: RNA-FM sequence embeddings (640 dimensions; blue), secondary structure features (orange), turnover proxy features comprising GC content and log-transformed length (green) and k-mer or other features (grey). (b) Aggregate feature importance summed within each modality; numbers next to each bar indicate the summed importance (Σ) and the number of features (n) within that modality. Although RNA-FM dominates the cumulative importance owing to its 640 features, several individual structure and turnover-proxy features rank within the top 25 single-feature contributions, consistent with the task-specific modality effectiveness reported in the main text.",
    ),
]

ST_LEGENDS = [
    (
        "Supplementary Table 1. Single-nucleus RNA sequencing cohort summary across the four-disorder atlas.",
        "Disease, primary cohort and original publication, tissue, number of donors or samples, retained astrocyte nuclei, disease-versus-control split, public accession identifiers, and the primary statistical inference framework applied to each dataset (cell-level Wilcoxon and, where donor metadata permitted, donor-level pseudobulk DESeq2).",
    ),
    (
        "Supplementary Table 2. Pan-neuroinflammation core lncRNA panel.",
        "Complete list of pan-neuroinflammation core long non-coding RNAs concordantly altered across at least three of the four disorders. Each row reports the gene symbol, direction of change, Ensembl gene identifier, per-disorder log2 fold-change and Benjamini–Hochberg adjusted P-value (FDR), and concordance summary statistics (number of disorders down-regulated / up-regulated / significant; mean log2 fold-change).",
    ),
    (
        "Supplementary Table 3. Antisense or divergent locus structure of the pan-neuroinflammation core panel.",
        "Locus structure classification for each pan-neuroinflammation core lncRNA, inferred from gene-symbol suffix conventions (-AS1/-AS2/-AS3/-AS4 for antisense; -DT for divergent transcripts; HG for microRNA host genes). The inferred sense or partner gene is reported alongside the class. The bottom block tabulates the count of lncRNAs in each locus class, supporting the finding that the great majority of pan-neuroinflammation core lncRNAs originate from antisense or divergent loci of nearby protein-coding genes.",
    ),
    (
        "Supplementary Table 4. Functional enrichment of pan-neuroinflammation core sense-gene partners (g:Profiler).",
        "Output of g:Profiler functional enrichment analysis of the 14 unique sense-gene partners of the pan-neuroinflammation core antisense and divergent lncRNAs (g:SCS multiple-testing correction; databases queried: GO Biological Process, GO Molecular Function, GO Cellular Component, KEGG, Reactome, WikiPathways, miRTarBase, TRANSFAC, HPA, CORUM). Rows are sorted by adjusted P-value.",
    ),
    (
        "Supplementary Table 5. F5 multimodal ablation results.",
        "Summary of all F5 multimodal ablation experiments. Rows report per-task, per-modality five-fold stratified cross-validation results: mean and standard deviation of ROC AUC (Tasks 1 and 3) and accuracy (Task 2). Tasks: (1) pan-neuroinflammation versus negative (n = 500); (2) four-class classification (DAA-specific / globally-suppressed / pan-UP / negative; n = 500); (3) DAA-specific versus other pan-neuroinflammation (n = 250). The final row contains the M6 cross-modal attention experiment (RNA-FM fine-tuned with auxiliary structure and turnover features; executed on Google Colab T4 GPU).",
    ),
    (
        "Supplementary Table 6. Top 50 features ranked by F5 Task 1 Gradient Boosting importance.",
        "The 50 single features with the largest Gradient Boosting importance for the Task 1 classifier (pan-neuroinflammation versus negative). Columns: rank, feature name, modality (RNA-FM, k-mer, structure, turnover proxy or other), and Gradient Boosting importance value. This table complements Supplementary Figure 5.",
    ),
]


def add_legend(doc: Document, title: str, body: str) -> None:
    p = doc.add_paragraph()
    run = p.add_run(title)
    run.bold = True
    run.font.size = Pt(11)
    doc.add_paragraph(body)


def main() -> None:
    doc = Document()
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    h = doc.add_paragraph()
    run = h.add_run("Supplementary Information")
    run.bold = True
    run.font.size = Pt(14)

    sub = doc.add_paragraph()
    run = sub.add_run("Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder")
    run.italic = True
    sub.add_run("\nHidenori Tani — Yokohama University of Pharmacy")

    doc.add_paragraph()
    h2 = doc.add_paragraph()
    run = h2.add_run("Supplementary Figure Legends")
    run.bold = True
    run.font.size = Pt(12)

    for title, body in SF_LEGENDS:
        add_legend(doc, title, body)

    doc.add_paragraph()
    h3 = doc.add_paragraph()
    run = h3.add_run("Supplementary Table Legends")
    run.bold = True
    run.font.size = Pt(12)

    for title, body in ST_LEGENDS:
        add_legend(doc, title, body)

    doc.save(OUT)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
