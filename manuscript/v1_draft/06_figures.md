# Manuscript v1 — Figure & Table Outline

**Status**: Draft v1.0 (2026-05-01)
**Note**: All figures to be generated in BioRender + matplotlib/seaborn at M6 polish stage

---

## Main Figures (4 figures, Nature Communications target = up to 10 display items)

### Figure 1. Cross-disorder atlas of human cortical astrocyte lncRNAs

**Panels:**
- (a) Schematic: 4-disorder snRNA-seq integration. Disorder boxes (AD/ALS/MS/MDD) with cohort sizes (88/13/23/12 donors), cell counts (70K/12K/14K/2K astrocytes), and combined astrocyte total (97,692). BioRender.
- (b) Bar plots: number of significant DE lncRNAs per disorder (cell-level Wilcoxon, FDR<0.05). Stacked UP/DOWN.
- (c) Bar plot: DOWN/UP ratio per disorder (3.16 / 7.36 / 14.39 / 11.0). Annotation: "Increasing acuity of inflammation".
- (d) Heatmap: pan-NI core panel (rows=lncRNAs ranked by concordance, cols=disorders). Color scale: log₂FC. Top 30 lncRNAs from `4disease_DOWN_in_3plus.csv`.
- (e) Forest plot or volcano: MIR4300HG and other pan-UP candidates. Effect sizes ± 95% CI per disorder.

**Data sources**: `M2_FINAL_4disease_summary.md`, `4disease_DOWN_in_3plus.csv`, `4disease_UP_in_all.csv`

---

### Figure 2. Pan-NI lncRNAs target astrocyte-neuron contact and motility regulators

**Panels:**
- (a) g:Profiler enrichment dot plot. X-axis: −log₁₀(P). Y-axis: enriched terms (Cell motility, Locomotion, Cell-cell junction, Sox-10 motif, miRNA targets). Dot size: gene count. Color: source (GO:BP, GO:CC, TF, MIRNA).
- (b) Network/circular plot: pan-NI antisense lncRNAs ↔ sense gene partners. Highlight 14 sense genes (ARHGAP5, LIFR, MEF2C, FZD4, PTPRG, etc.). BioRender.
- (c) Functional schematic: reactive astrocyte transition with antisense lncRNA loss → sense gene dysregulation → loss of homeostatic neuronal contact. BioRender illustration.

**Data sources**: `pan_NI_sense_genes_enrichment.csv`, `pan_NI_sense_genes.txt`

---

### Figure 3. Two molecular regimes: DAA-specific vs globally-suppressed pan-NI lncRNAs

**Panels:**
- (a) DAA proportion expansion: violin/box plot, dementia (n=42 donors) vs normal (n=46 donors). Annotation: 1.78x expansion. Statistical test: Mann-Whitney one-sided.
- (b) Heatmap: pan-NI core lncRNAs × astrocyte supertypes (Astro_1 through Astro_6-SEAAD). Z-score expression. DAA-specific class clusters together; Globally-suppressed class shows uniform low expression.
- (c) Volcano plot: lncRNA DE in Astro_6-SEAAD vs other supertypes. Highlight DAA-specific (RMST, LINC01515, MEF2C-AS1) in red; globally-suppressed (LIFR-AS1, ARHGAP5-AS1) in blue.
- (d) MIR4300HG paradox: bar plot of mean expression across 6 supertypes. Highlight Astro_6-SEAAD has lowest expression despite disease-wide UP.

**Data sources**: `AD_DAA_proportion_per_donor.csv`, `AD_DAA_vs_other_lncRNA_DE.csv`, `AD_panNI_expression_by_supertype.csv`

---

### Figure 4. F5 multimodal AI framework reveals task-specific modality effectiveness

**Panels:**
- (a) F5 architecture schematic: 3 input modalities (Sequence → RNA-FM 640d, Structure → ViennaRNA 4d, Turnover proxy → 2 features) → fusion → classification head. BioRender.
- (b) Training data composition: pie chart or bar of 500 lncRNAs (DAA-specific 100 / Global 100 / UP 50 / Negative 250).
- (c) Ablation results per task (5-fold CV AUC, mean ± SD):
  - Task 1 (Pan-NI vs Negative, n=500): grouped bar across modalities, GBC + LR.
  - Task 3 (DAA vs Global, n=250): same format. Annotation: "Turnover proxy alone outperforms RNA-FM in Task 3".
- (d) Conceptual diagram: "Identity vs State Transition" — lncRNA identity captured by sequence, state transition by turnover dynamics. BioRender.

**Data sources**: `F5_expanded_task1_ablation.csv`, `F5_expanded_task3_DAA.csv`, `M5_expanded_F5_summary.md`

---

## Supplementary Figures (≥5 expected)

### Supplementary Figure 1. Per-disorder QC and astrocyte identification

- UMAP embeddings per dataset showing astrocyte clusters
- QC metrics distributions (n_genes, MT%, doublet scores)
- Marker gene expression confirming astrocyte identity

### Supplementary Figure 2. Per-disorder DE volcano plots

- 4 separate volcano plots (one per disorder)
- Highlight pan-NI core lncRNAs

### Supplementary Figure 3. Cross-disorder concordance scatterplots

- Pairwise log₂FC scatterplots (AD vs ALS, AD vs MS, AD vs MDD, ALS vs MS, ALS vs MDD, MS vs MDD)
- Annotate pan-NI DOWN-concordant genes

### Supplementary Figure 4. Donor-level pseudobulk DESeq2 robustness

- AD pseudobulk volcano (88 donors)
- MS pseudobulk volcano (16 samples)
- Concordance scatter: cell-level Wilcoxon log₂FC vs pseudobulk DESeq2 log₂FC

### Supplementary Figure 5. F5 model details

- Confusion matrices for Task 1, 2, 3
- Per-class precision/recall
- Feature importance plots (top 20 features)

---

## Tables

### Table 1 (Main). Pan-NI core panel

| lncRNA | Class | log₂FC AD | log₂FC ALS | log₂FC MS | log₂FC MDD | Sense gene |
|---|---|---|---|---|---|---|
| ARHGAP5-AS1 | Global | -0.55 | -1.38 | -2.08 | -1.93 | ARHGAP5 |
| LIFR-AS1 | Global | -0.33 | -0.70 | -2.14 | -2.46 | LIFR |
| RMST | DAA-specific | -0.37 | -0.25 | -1.30 | -1.43 | (intergenic) |
| LINC01515 | DAA-specific | -0.48 | -1.62 | -1.61 | +0.43 | (intergenic) |
| MEF2C-AS1 | DAA-specific | +0.03 | -0.67 | -0.35 | -3.81 | MEF2C |
| ... | ... | ... | ... | ... | ... | ... |

(Full 30+ entries in Supplementary Table 2)

### Supplementary Tables (planned)

- **Suppl. Table 1**: Cohort metadata (n_donors, source, technology, region) per dataset
- **Suppl. Table 2**: Full pan-NI core panel (30+ lncRNAs with class assignment, log₂FC, FDR per disorder)
- **Suppl. Table 3**: Antisense/divergent lncRNAs and sense gene partners
- **Suppl. Table 4**: g:Profiler enrichment results
- **Suppl. Table 5**: F5 ablation results (all tasks × all modalities)
- **Suppl. Table 6**: Per-disorder DE results (sig FDR<0.05) — large file as data supplement

---

## Notes

- All figures should follow Nature Communications style: clear, no chartjunk, colorblind-safe palettes
- BioRender illustrations: schematics + cellular illustrations
- matplotlib/seaborn: data plots
- TIFF LZW compression for final submission per [feedback_high_impact_paper_workflow.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md)
- 300 dpi minimum for print
- Figure legends: 200-300 words each, written separately

---

## Generation timeline (M6)

1. **M6 W1-2**: Generate matplotlib panels for Figures 1b-c, 1d-e, 2a, 3a, 4c
2. **M6 W3**: BioRender illustrations for Figures 1a, 2b-c, 3 schematic, 4a, 4d
3. **M6 W4**: Combine + alignment + figure legends
4. **M6 W5-6**: 3-stage polish (Claude → Gemini → ChatGPT) per TiBS workflow [REF feedback_high_impact_paper_workflow.md]

---

## Dependencies

Figure generation requires:
- matplotlib, seaborn (pip)
- BioRender Pro account (先生のサブスク状況確認)
- Adobe Illustrator or Inkscape for final assembly
- LZW TIFF export for submission
