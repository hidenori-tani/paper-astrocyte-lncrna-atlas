# Phase 2 Round 1 — Claude Numerical/Statistical Fact-Check

**Scope:** Abstract ↔ Results ↔ Methods ↔ Figure captions numerical/statistical consistency
**Date:** 2026-05-25
**Reviewer:** Claude (Opus 4.7) — self fact-check

---

## ✅ Verified (consistent across sections)

| Claim | Abstract | Results | Methods | Figure |
|---|---|---|---|---|
| AD cohort donor count | 88 | 88 | 88 | 88 (Fig 1 cap) |
| ALS donor count | 13 | 13 | 13 (Gittings, n=13 donors) | 13 (Fig 1 cap) |
| MS sample count | 23 (12 demye) | 23 (12 demye) | — | 23 (12 demye) |
| MDD patient count | 12 | 12 | 12 (pooled) | 12 (Fig 1 cap) |
| Astro_6-SEAAD as % of total | — | 4.7% | — | — |
| DAA expansion in dementia | — | 6.95% vs 3.92% (1.78×) | — | (Fig 3 cap) 6.95% vs 3.92%, 1.78× |
| Sense gene partners total | — | 14 (listed) | — | 14 (Fig 2 cap) |
| 14/15 antisense/divergent | 14/15 | 14/15 | — | (consistent) |
| RMST stats | — | log₂FC = −0.86, FDR = 3.1×10⁻⁴⁶ | — | (Fig 3 cap) same |
| LINC01515 stats | — | log₂FC = −1.09, FDR = 1.6×10⁻²³ | — | (Fig 3 cap) same |
| LIFR-AS1 MS pseudobulk | — | log₂FC = −1.37, FDR = 5.9×10⁻³ | — | — |
| Task 1 RNA-FM AUC | — | 0.593 ± 0.070 | — | (Fig 4 cap) 0.593 ± 0.070 |
| Task 3 turnover AUC | 0.64 | 0.637 ± 0.080 | — | (Fig 4 cap) 0.637 ± 0.080 |
| Task 3 RNA-FM AUC | 0.44 | 0.444 ± 0.071 | — | (Fig 4 cap) 0.444 |
| Task 1 deep-fusion AUC | — | 0.479 ± 0.074 | — | (Fig 4 cap) 0.479 |
| Task 1 simple-baseline AUC | — | 0.598 | — | (Fig 4 cap) 0.598 |
| Training set size | — | 500 (100+100+50+250) | — | (Fig 4 cap) 500 (100+100+50+250) |

---

## ⚠️ ISSUE 1 — CRITICAL: Abstract overstates "all four disorders" concordance

**Abstract (line 1):**
> "Differential expression analysis identified 30 pan-neuroinflammation long non-coding RNAs (lncRNAs) **concordantly dysregulated across all four disorders**."

**Results (line 9):**
> "Two lncRNAs—**ARHGAP5-AS1** and **LIFR-AS1**—were significantly down-regulated **across all four disorders** (FDR < 0.05 and |log₂FC| > 0.25 in each), **and 28 additional lncRNAs were concordantly down-regulated in three of four disorders**, including RMST, LINC01515, LINC02328, LINC00174, MEF2C-AS1, FZD4-DT, ZFHX4-AS1, and PTPRG-AS1"

**Figure 1d caption:**
> "30 lncRNAs concordantly dysregulated across at least three of the four disorders"

**Discrepancy:**
- Abstract claims "all four"
- Results say only 2 across all four; 28 across three of four
- Figure caption agrees with Results ("at least three of four")

**Action:** Revise Abstract to match the correct definition.

**Proposed revision (Abstract sentence 3):**
> "Differential expression analysis identified 30 pan-neuroinflammation long non-coding RNAs (lncRNAs) concordantly dysregulated **across at least three of the four disorders**, including two that reached significance in all four (ARHGAP5-AS1 and LIFR-AS1)."

---

## ⚠️ ISSUE 2 — MINOR: lncRNA filter counts only in Results

**Results (line 7):**
> "Restricting to GENCODE-annotated lncRNAs (15,492 in AD; 14,873 in ALS; 2,978 in MS; 3,840 in MDD; Methods)"

**Methods (line 17):**
> "1. For datasets with explicit `feature_type` annotation (e.g., SEA-AD using GENCODE biotypes), genes with `feature_type == 'lncRNA'` were retained (15,492 in SEA-AD; 14,873 in ALS).
> 2. For datasets without explicit lncRNA biotype annotation, filtering used the HGNC 'RNA, long non-coding' locus group (n = 6,806 entries, retrieved 2026-05-01 from genenames.org REST API)."

**Issue:** Methods only gives lncRNA-feature counts for AD and ALS; MS (2,978) and MDD (3,840) are only in Results. The Results points to "Methods" for these values but they are not actually in Methods.

**Action:** Add MS and MDD lncRNA counts to Methods filtering section.

**Proposed Methods addition (after current sentence 18):**
> "Applying this HGNC filter to MS and MDD yielded 2,978 and 3,840 expressed lncRNA features, respectively."

---

## ⚠️ ISSUE 3 — MINOR: 97,692 total astrocyte count audit

**Abstract / Results / Figure 1 caption all state 97,692 total cortical astrocyte nuclei.**

**Component counts from Methods:**
- AD (SEA-AD): 70,009 cortical astrocyte nuclei
- ALS (Gittings): 11,618 (8,760 ALS + 2,858 control)
- MS (Fagiani): 20,089 total astrocytes (of which 14,400 = 8,624 Demye + 5,776 Ctrl used for DE)
- MDD (GSE262854): 2,065 post-QC (1,071 MDD + 994 control)

**Arithmetic checks:**
- If MS = 20,089: total = 70,009 + 11,618 + 20,089 + 2,065 = **103,781** (over by 6,089)
- If MS = 14,400 (only Demye + Ctrl used for DE): total = **98,092** (over by 400)

**Discrepancy:** The 97,692 figure does not exactly match either component-sum from Methods. The 400-cell residual against the "MS = Demye + Ctrl" scenario is small enough to be ordinary QC step loss but is not explained in Methods.

**Action:** Either (a) reconcile against actual code output and update the Methods to state the exact filtering steps; or (b) state in Methods that "97,692 nuclei remained after additional per-cell QC filtering described below" with the filter description, so the arithmetic closes.

**Recommendation:** This is the kind of inconsistency a careful reviewer will flag. 先生 should re-derive the 97,692 from the actual analysis output (research/paper-lncRNA-Brain/results/M1/) and either confirm or correct.

---

## ⚠️ ISSUE 4 — MINOR: AD donor breakdown for DAA analysis

**Results (line 23):**
> "the proportion of Astro_6-SEAAD cells was higher in dementia donors than in cognitively normal donors (mean 6.95% vs 3.92%, 1.78-fold expansion; Figure 3a; one-sided Mann–Whitney on donor-level proportions)"

**Figure 3a caption:**
> "Proportion of Astro_6-SEAAD ... cells per donor in dementia (n = 42 donors) versus cognitively normal donors (n = 46 donors)"

**Check:** 42 + 46 = 88 ✓ (matches AD donor total)
**Status:** ✅ Consistent — no action needed

---

## ⚠️ ISSUE 5 — MINOR: Two AUC values for "Task 1 baseline"

**Results (line 46):**
> "Task 1 ... RNA-FM sequence embeddings provided the strongest signal (AUC = 0.593 ± 0.070, GradientBoosting), exceeding both structure features (AUC = 0.530) and turnover proxies (AUC = 0.481)."

**Results (line 52):**
> "this model achieved AUC = 0.479 ± 0.074 in five-fold cross-validation on Task 1—substantially below the simple feature-concatenation baseline (AUC = 0.598)."

**Issue:** Two values are presented for Task 1: 0.593 (RNA-FM alone, sequence-only) and 0.598 (simple-concatenation baseline, all 3 modalities). They are different models. The text is clear about this (RNA-FM-only vs full-concat baseline), so no factual error — but a reader might briefly confuse the two.

**Action (optional):** Add an explanatory clause: "(the simple-concatenation baseline using all three modalities; cf. RNA-FM-alone AUC = 0.593 in Result 5.1)".

**Status:** ✅ Internally consistent, just potentially confusing for the reader. Not a blocker.

---

## ⚠️ ISSUE 6 — MINOR: GENCODE filter discrepancy for MS

**Results (line 7):** Lists MS lncRNAs as "2,978" — but the prefix says "Restricting to GENCODE-annotated lncRNAs". MS Methods says HGNC filter was applied, not GENCODE.

**Issue:** Light language inconsistency. Results sentence groups all four ("GENCODE-annotated lncRNAs") but only AD and ALS used GENCODE biotype; MS and MDD used HGNC.

**Action:** Soften the Results sentence:
> "Restricting to high-confidence lncRNAs (GENCODE biotype for AD/ALS; HGNC 'long non-coding RNA' locus group for MS/MDD): 15,492 (AD), 14,873 (ALS), 2,978 (MS), and 3,840 (MDD) features."

---

## Summary of R1 Findings

| # | Severity | Issue | Action |
|---|---|---|---|
| 1 | **CRITICAL** | Abstract "all four disorders" overclaim | Rewrite abstract sentence |
| 2 | MINOR | MS/MDD lncRNA counts not in Methods | Add to Methods |
| 3 | MINOR | 97,692 total count does not close from Methods component arithmetic (400 over) | Reconcile with code output |
| 4 | (none) | DAA donor counts consistent | — |
| 5 | MINOR | Two "Task 1 baseline" values may confuse reader | Optional clarifier |
| 6 | MINOR | "GENCODE" applied to all four when only AD/ALS used GENCODE | Reword Results sentence |

**Verdict:** 1 critical (Abstract claim) + 4 minor. Will apply fixes before Phase 2 R2 (citation-claim mapping).
