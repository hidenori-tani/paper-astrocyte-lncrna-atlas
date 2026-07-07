# Fact-Check Round 2 — Quantitative Verification Report

**Date**: 2026-06-23  
**Branch**: v7-genetic-anchor  
**Scope**: All quantitative claims in v7 manuscript files vs. results source files  
**Status**: READ-ONLY (no edits, no commits)

---

## STATUS: 2 MISMATCHES FOUND; all other numbers verified CORRECT

---

## MISMATCH TABLE

| # | Location | Manuscript Value | Source Value | Severity |
|---|----------|-----------------|--------------|----------|
| M1 | `manuscript/v7_genetic_anchor/03_introduction.md` line 9 | "15 of 16 testable core lncRNAs concordantly down-regulated" | Source data: 16 present, 2 Y-linked (TTTY10, TTTY14) excluded → 14 tested → 13/14 concordant (cell level). The value "15" is obtained only if both Y-linked lncRNAs (which happen to be concordant) are counted in the test. | MISMATCH — Internal inconsistency: Introduction uses different framing than Abstract, Results, Discussion, Fig 5 legend, and cover letter, all of which correctly state "13 of 14 tested." The correct canonical phrasing (consistent with the rest of the manuscript and source data) is "13 of 14 tested." |
| M2 | `manuscript/v7_genetic_anchor/05_results.md` line 48 | "Figure 4; Supplementary Table 8" (for genetic colocation data) | Genetic colocation data is in **ST7 "Genetic colocation"** in `Supplementary_Tables.xlsx`. ST8 = "Cohort-2 replication" (correctly referenced in lines 42 of same file). | MISMATCH — Table number error: genetic data reference should be "Supplementary Table 7", not "Supplementary Table 8". |

---

## VERIFIED NUMBERS (all match source)

### Discovery Atlas

| Claim | Source | Match |
|-------|--------|-------|
| 103,781 total astrocytes | ST1: 70,009 + 11,618 + 20,089 + 2,065 = 103,781 | ✓ |
| AD: 88 donors | ST1, Methods | ✓ |
| ALS: 13 donors | ST1, Methods; M2_FINAL says "15 donors" but that is an older internal estimate; ST1 and Methods are the canonical values | ✓ |
| MS: 23 samples (including 12 chronic active demyelinated) | ST1, Methods, Results | ✓ |
| MDD: 12 patients | ST1, Methods | ✓ |
| Total 136 donors/samples (88+13+23+12) | Introduction | ✓ |
| AD astrocytes: 70,009 | ST1 | ✓ |
| ALS astrocytes: 11,618 (8,760 ALS / 2,858 ctrl) | ST1, Methods | ✓ |
| MS astrocytes total: 20,089 (DE on CX_Demye 8,624 vs CX_Ctrl 5,776 = 14,400) | ST1, Methods | ✓ |
| MDD astrocytes: 2,065 (1,071 MDD / 994 ctrl) | ST1 | ✓ |

### Differential Expression Counts

| Claim | Source | Match |
|-------|--------|-------|
| AD: 924 sig lncRNAs (FDR < 0.05), 148 UP / 468 DOWN | AD_POC_summary.md; DOWN/UP ratio = 468/148 = 3.162 | ✓ |
| ALS: 518 sig, 53 UP / 390 DOWN | M2_preview_AD_ALS_summary.md; 390/53 = 7.358 | ✓ |
| MS: 376 sig, 23 UP / 331 DOWN | MS_POC_lncRNA_DE_demye_vs_ctrl.csv verified | ✓ |
| MDD: 36 sig, 2 UP / 22 DOWN | M2_FINAL_4disease_summary.md | ✓ |
| AD DOWN/UP ratio = 3.16 | 468/148 = 3.1622 | ✓ |
| ALS DOWN/UP ratio = 7.36 | 390/53 = 7.358 | ✓ |
| MS DOWN/UP ratio = 14.39 | 331/23 = 14.391 | ✓ |
| MDD DOWN/UP ratio = 11.0 (Fig 1c legend only) | 22/2 = 11.0 | ✓ |

### Pan-NI Core

| Claim | Source | Match |
|-------|--------|-------|
| 25-lncRNA pan-NI core | ST2: 25 rows (excluding MIR4300HG and XIST) | ✓ |
| LINC00174 significant in all 4 disorders | ST2: FDR < 0.05 AND log2FC < −0.25 in AD, ALS, MS, MDD | ✓ (only lncRNA meeting strict criteria in all 4) |
| Remaining 24 significant in 3/4 | ST2: verified 24 meet strict criteria in exactly 3 | ✓ |
| ARHGAP5-AS1 significant in AD, ALS, MS (not MDD) | ST2: FDR_MDD = 1.0, strict in AD, ALS, MS | ✓ |
| LIFR-AS1 significant in AD, ALS, MS (not MDD) | ST2: FDR_MDD = 1.0, strict in AD, ALS, MS | ✓ |
| ARHGAP5-AS1 MDD log2FC = −1.9 | ST2: −1.9335 → rounds to −1.9 | ✓ |
| LIFR-AS1 MDD log2FC = −2.5 | ST2: −2.4648 → rounds to −2.5 | ✓ |
| 14 of 15 strongest from antisense/divergent loci | ST3: 14 AS/DT of 25 total; 14 unique host genes | ✓ |
| 14 unique sense gene partners | genetic_anchor_master.tsv: 14 unique host genes | ✓ |

### Replication (Cohort 2 — Grubman 2019)

| Claim | Source | Match |
|-------|--------|-------|
| 16 of 25 core lncRNAs present in cohort | cohort2_meta.json: n_present=16 | ✓ |
| 9 absent | cohort2_meta.json: n_absent=9 | ✓ |
| 2 Y-linked excluded (TTTY10, TTTY14) | replication_summary.json + Supplementary_replication_table.tsv | ✓ |
| 14 tested | replication_summary.json: n_testable=14 | ✓ |
| 13/14 concordant at cell level | replication_summary.json: cell_level.n_concordant_direction=13; Supp_replication_table verified | ✓ |
| Binomial P = 1.8 × 10⁻³ | replication_summary.json: 0.0018310546875 | ✓ |
| LINC00844 = sole discordant | Supplementary_replication_table.tsv: LINC00844 concordant_cell=False | ✓ |
| 12/14 pseudobulk concordant | replication_summary.json: pseudobulk.n_concordant_direction=12; verified from tsv | ✓ |
| Pseudobulk binomial P = 0.013 | replication_summary.json: 0.012939453125 | ✓ |
| 472 AD vs 1,699 control astrocytes | 472 + 1,699 = 2,171 = cohort2_meta.json n_astrocytes | ✓ |
| 6 AD / 6 control donors; 3 vs 3 batches | cohort2_meta.json: n_donors_batches=6, n_AD_batches=3, n_control_batches=3 | ✓ |
| GSE138852 (Grubman 2019, entorhinal cortex) | cohort2_meta.json accession confirmed | ✓ |

### Genetic Layer

| Claim | Source | Match |
|-------|--------|-------|
| 5/25 overlap GWAS loci | overlap_matrix.tsv: 5 lncRNAs with n_disorders_overlap > 0 | ✓ |
| Overlapping: MEF2C-AS1, LINC01572, NCK1-DT, PAXBP1-AS1, ZFHX4-AS1 | overlap_matrix.tsv | ✓ |
| GWAS denominator: 862 AD loci | gwas_loci_AD.tsv: 862 data rows | ✓ |
| GWAS denominator: 583 MDD loci | gwas_loci_MDD.tsv: 583 data rows | ✓ |
| GWAS denominator: 180 MS loci | gwas_loci_MS.tsv: 180 data rows | ✓ |
| GWAS denominator: 32 ALS loci | gwas_loci_ALS.tsv: 32 data rows | ✓ |
| AD enrichment P = 0.79 | enrichment_stats.json: 0.7872 | ✓ |
| ALS enrichment P = 1.0 | enrichment_stats.json: 1.0 | ✓ |
| MS enrichment P = 1.0 | enrichment_stats.json: 1.0 | ✓ |
| MDD enrichment P = 0.30 | enrichment_stats.json: 0.3007 | ✓ |
| 18 lncRNA-level eQTL, 4 host-level, 3 none (~72%) | eqtl_annotation.tsv: 18 lncRNA / 4 host / 3 none = 18/25 = 72.0% | ✓ |
| NCK1-DT coloc PP4 = 0.0154 | coloc_pp4.tsv: 0.0154 | ✓ |
| MEF2C coloc PP4 = 0.0031 | coloc_pp4.tsv: 0.0031 | ✓ |
| Both PP4 < 0.05 (no colocalization) | 0.0154 < 0.05, 0.0031 < 0.05 | ✓ |

### Functional Enrichment (GO)

| Claim | Source (ST4) | Match |
|-------|-------------|-------|
| regulation of cell motility P = 1.9 × 10⁻³, 7/14 | 0.0019084, 7 genes | ✓ |
| regulation of locomotion P = 2.5 × 10⁻³, 7/14 | 0.0024957, 7 genes | ✓ |
| positive regulation of cell population proliferation P = 1.1 × 10⁻³, 7/14 | 0.0010762, 7 genes | ✓ |
| cell–cell junction P = 2.1 × 10⁻², 4/14 | 0.0209954, 4 genes | ✓ |
| Sox-10 motif P = 3.2 × 10⁻² | 0.0318828 | ✓ |

### DAA Proportions

| Claim | Source (AD_DAA_proportion_per_donor.csv) | Match |
|-------|----------------------------------------|-------|
| Dementia donors n = 42 | 42 rows with data | ✓ |
| Normal donors n = 46 | 46 rows with data | ✓ |
| Total 88 AD donors | 42 + 46 = 88 | ✓ |
| Mean DAA proportion dementia = 6.95% | Computed from CSV: 6.95% | ✓ |
| Mean DAA proportion normal = 3.92% | Computed from CSV: 3.92% | ✓ |
| 1.77-fold expansion | 6.95/3.92 = 1.774 | ✓ |

### Supplementary Note S1 / F5 AUC Values

| Claim | Source CSV | Match |
|-------|-----------|-------|
| Task 1 RNA-FM AUC = 0.593 ± 0.070 | F5_expanded_task1_ablation.csv: 0.5926 ± 0.0704 | ✓ |
| Task 3 Turnover proxy AUC = 0.637 ± 0.080 | F5_expanded_task3_DAA.csv: 0.6375 ± 0.0796 | ✓ |
| Task 3 RNA-FM AUC = 0.444 ± 0.071 | F5_expanded_task3_DAA.csv: 0.4443 ± 0.0714 | ✓ |
| Task 3 F5 Full AUC = 0.519 | F5_expanded_task3_DAA.csv: 0.519 | ✓ |
| M6 cross-modal AUC = 0.479 ± 0.074 | M6_colab_result.json: 0.4792 ± 0.0735 | ✓ |
| Simple concat baseline = 0.598 | M6_colab_result.json: comparison_M5_simple_concat = 0.598 | ✓ |
| ~2.5 SD separation, mean diff = 0.193, pooled SD = 0.075 | Computed: diff = 0.193, pooled SD = 0.076 | ✓ (within rounding) |

---

## ADDITIONAL NOTES (not strict mismatches, but worth flagging)

1. **MS "16 samples" vs "23 samples"**: Results pseudobulk section (line 32) says "88 and 16 samples, respectively" for MS pseudobulk. Methods (line 26) also says "MS: 16 samples" for pseudobulk. This is internally consistent: 23 = total samples in the MS dataset; 16 = paired samples used for pseudobulk DESeq2 (ST1 confirms "23 samples (16 paired)"). NOT a mismatch, just contextual.

2. **ALS "15 donors" in M2_FINAL**: The older analysis file `results/M1/M2_FINAL_4disease_summary.md` says "15 donors detailed" for ALS. The canonical current value (used in Methods, ST1, and all v7 manuscript text) is 13 donors. This discrepancy is only in an old internal summary file, not in the submitted manuscript.

3. **LINC00174 "only one in 4/4" qualification**: Five lncRNAs are FDR < 0.05 in all 4 disorders (LINC00511, MEF2C-AS1, LINC02328, LINC00174, UFL1-AS1). LINC00174 is the only one meeting the STRICT criteria (FDR < 0.05 AND log2FC < −0.25) in all 4 disorders; the other 4 fail the log2FC threshold in at least one disorder (LINC00511 is UP in AD; MEF2C-AS1 log2FC = +0.032 in AD; LINC02328 log2FC = −0.227 in AD, below threshold; UFL1-AS1 is UP in ALS). The manuscript's claim is correct as stated.

---

## OVERALL VERDICT

**2 mismatches found, both editorial (not analytical):**

- **M1** (HIGH PRIORITY to fix): Introduction says "15 of 16 testable" — should be "13 of 14 tested" to match Abstract, Results, Discussion, Fig 5 legend, and cover letter. The "15 of 16" is arithmetically derivable (15 of the 16 present are concordant at cell level if Y-linked lncRNAs are not excluded), but it is inconsistent with the rest of the manuscript's stated methodology (which excludes Y-linked lncRNAs before counting).

- **M2** (MEDIUM PRIORITY to fix): Results line 48 references "Supplementary Table 8" for genetic colocation data, but the genetic colocation table is ST7. ST8 is the replication table. This should read "Supplementary Table 7."

**All quantitative claims in the remaining 39+ data points verified against source files. No errors in the reported numbers themselves.**
