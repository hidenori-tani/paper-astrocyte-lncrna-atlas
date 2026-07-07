# Adversarial Review — Cycle 1 of 2

**Target**: Brain Research submission, branch `v7-genetic-anchor`
**Reviewer role**: Maximally adversarial reviewer + code auditor (Codex stand-in)
**Mode**: READ-ONLY. No edits, no commits.
**Date**: 2026-06-23

## Scope covered
- All `manuscript/v7_genetic_anchor/*.md` + `SUPP_noteS1_F5.md`
- `code/09_genetic_anchor/*.py` (genetic anchor) and `code/10_replication_AD/*.py` (replication)
- `results/M7_genetic_anchor/*`, `results/M7_replication/*`, `results/M1/*` source files
- Prior records in `_review/` skimmed to avoid repeating (M1 "15 of 16" and M2 "ST8→ST7" are **already fixed** in the current text — not re-flagged)

## Test/run status
- `python3 -m pytest code/09_genetic_anchor/tests code/10_replication_AD/tests -q` → **77 passed**. Code runs as deposited.
- All ~40 quantitative claims spot-checked against source files reproduce (binomial p-values, eQTL 18/4/3=72%, enrichment p-values, DE counts, DAA proportions). The numbers themselves are sound.

---

## MUST-FIX

### MF-1. Two Y-linked sex-chromosome lncRNAs (TTTY10, TTTY14) are silently inside the headline "25-lncRNA core," contradicting the manuscript's own sex-chromosome-artifact logic
**Location**: `results/M1/4disease_DOWN_in_3plus.csv` (TTTY10, TTTY14 are 2 of the 25 rows); `results/M7_genetic_anchor/core_loci.tsv` (both present, chr Y); Abstract; Results §1 (line 9); Results §replication (line 42).

**Defect**: The discovery 25-lncRNA pan-NI core **includes TTTY10 and TTTY14**, both chromosome-Y lncRNAs, scored as concordantly down across AD/ALS/MS. The manuscript's stated artifact policy in Results §1 is to treat only **XIST (chrX) as a sex-chromosome artifact** and exclude it. By that exact logic, two Y-linked transcripts are equally susceptible to sex-composition confounding in mixed-sex disease-vs-control comparisons — yet they are retained in the headline "25-lncRNA core," counted toward the "14 of 15 strongest from antisense/divergent loci" framing, and never disclosed as Y-linked anywhere in the discovery sections (Abstract / Introduction / Results §1). The Y-linked nature surfaces only in the **replication** section, where they are belatedly excluded "for consistency with the discovery's exclusion of XIST" — an exclusion that, by the paper's own argument, should have been applied in **discovery** too. A reviewer who notices TTTY10/TTTY14 in Supplementary Table 2/3 will read this as the authors excluding sex-chromosome artifacts only when convenient (replication) but keeping them in the marquee count (discovery). Verified: `grep -i "TTTY" 4disease_DOWN_in_3plus.csv` returns both; neither appears in any discovery-section sentence (`grep -in "TTTY\|Y-linked" 02_abstract.md 03_introduction.md` returns nothing in the discovery passages).

**Concrete fix** (pick one, apply consistently): EITHER (a) exclude TTTY10/TTTY14 from the discovery core for the same reason XIST is excluded, making the core "23 autosomal lncRNAs" and propagating the new count (25→23) through Abstract/Results/Discussion/figures/Supp Tables; OR (b) keep them but add one explicit sentence in Results §1 disclosing that 2 of the 25 are Y-linked, justify retaining them (e.g., sex-balanced cohorts, per-cohort sex covariate), and acknowledge the confound — so the discovery and replication treatments are logically consistent. Option (a) is cleaner and removes the optics problem entirely.

### MF-2. The "~70 kb" NCK1-DT eVariant-to-MDD-locus distance is asserted in two places but is computed by no deposited code and stored in no results file
**Location**: `06_discussion.md` line 15 ("its lead eVariant proximal (~70 kb, LD-proxy) to the MDD GWAS locus"); `07_figure_legends.md` Fig 4 legend ("lead eVariant lies ~70 kb (LD-proxy) from the MDD GWAS locus").

**Defect**: The concordance machinery (`eqtl_annotation.py::snp_concordant`, `assemble_table.py`) only ever returns a **boolean** "within ±100 kb." The actual eVariant position and the actual distance are never stored. `coloc_pp4.tsv`, `eqtl_annotation.tsv`, and `genetic_anchor_master.tsv` contain no distance field. A repo-wide grep (`grep -rn "70 kb\|~70\|70000" code/ results/M7_genetic_anchor/`) finds the number **only** in the two manuscript files and in `factcheck_round3_consistency.md` (which marked it "✓ consistent" by checking text-vs-text agreement, not by checking that 70 kb is actually derived). The number is therefore unverifiable and not reproducible from the deposited code. (For reference, the NCK1-DT gene body starts at chr3:136,807,637 and the MDD locus is chr3:136,681,578–136,765,048, a gene-start-to-locus-end gap of ~42.6 kb — so even the magnitude of "~70 kb" is not obviously correct; without the stored eVariant coordinate it cannot be confirmed.)

**Concrete fix**: Either (a) emit the eVariant position and compute the true bp distance in `eqtl_annotation.py` (add `evariant_pos`, `dist_to_gwas_locus_bp` columns), regenerate, and quote the computed value; or (b) drop the specific "~70 kb" and replace with the claim the code actually supports — "within the ±100 kb LD-proxy window of the MDD GWAS locus." A specific quantitative distance with no computation behind it is exactly the kind of unsupported number that draws reviewer fire (and is a deposit-reproducibility failure).

---

## SHOULD-FIX

### SF-1. Methods cite four specific GWAS studies [50–53] for the risk-locus sets, but the code aggregates the entire GWAS Catalog by MONDO disease term (all studies)
**Location**: `04_methods.md` ("Disorder risk loci were obtained from the NHGRI-EBI GWAS Catalog curated associations … for Alzheimer's disease [50], amyotrophic lateral sclerosis [51], multiple sclerosis [52], and major depressive disorder [53]"); code `fetch_gwas_loci.py` (`MONDO_MAP`, `fetch_trait_loci_curated`).

**Defect**: The deposited code downloads `gwas-catalog-associations_ontology-annotated-full` and filters rows by **MONDO ID** (`MONDO_0004975` etc.), i.e., it merges lead SNPs from **every study mapped to each disorder**, not from the four cited primary papers. This yields 862 AD / 32 ALS / 180 MS / 583 MDD loci (verified by row counts). The cited refs report far fewer loci (Bellenguez 2022 AD ≈ 75; van Rheenen 2021 ALS = 15; IMSGC 2019 MS ≈ 200; Howard 2019 MDD = 102). The Methods sentence reads as if loci came from [50–53]; they did not. (Results §genetic does say "complete curated GWAS Catalog risk loci," so the aggregation is partially disclosed — but the Methods + Fig-4 citations [50–53] still misattribute the source.)

**Concrete fix**: Reword Methods to state the loci were the full GWAS-Catalog set mapped to each disorder's MONDO term (give the MONDO IDs and the catalog release date), and cite [50–53] as the *representative landmark studies for each disorder* rather than as the source of the locus table. Removes a clean "your methods don't match your code" finding.

### SF-2. Replication cell-level DE uses a non-standard lncRNA-subset library-size normalization that differs from the discovery pipeline, and this is not disclosed
**Location**: `code/10_replication_AD/astro_lncrna_de.py` lines 189–192 (`lib_sizes = lnc_counts.sum(axis=1); lognorm = log1p(lnc_counts.div(lib_sizes) * 1e4)`); compare `code/02_qc/AD_POC_DE_analysis.py` (discovery uses the SEA-AD preprocessed/scVI matrix as-is via `rank_genes_groups`, `use_raw=False`).

**Defect**: The replication normalizes each cell to 10,000 counts using the sum over **only the lncRNA-subset matrix**, not the full transcriptome. This makes each lncRNA's CP10K relative to total *lncRNA* content per cell — which itself can shift systematically between AD and control astrocytes — rather than relative to total library size (the standard CP10K convention and what the discovery effectively inherits from the consortium preprocessing). The Methods only say "Wilcoxon rank-sum test on log-normalised counts," not how. Practical impact on the headline is limited because the replication conclusion is a *directional* binomial test (only the sign of log2FC matters), and signs are usually robust — but the fold-change magnitudes are not comparable to discovery, and a systematic shift in total lncRNA content could in principle flip borderline signs. This is an undisclosed methods inconsistency between the two arms.

**Concrete fix**: Either (a) normalize the replication counts by the full per-cell library size (compute `lib_sizes` on `counts_astro` before subsetting to lncRNAs) and regenerate — the cleanest and most defensible; or (b) explicitly state in Methods that replication CP10K was computed over the lncRNA-subset and argue it does not affect the directional test. (a) is preferable.

### SF-3. Coloc PP4 is computed with `se ≈ 1/√N` decoupled from the p-value-derived Z, making the "PP4 < 0.05" numbers numerically fragile
**Location**: `code/09_genetic_anchor/coloc_stretch.py` — `coloc_abf` uses `se_gwas = 1/√n_gwas` (≈0.0024 at N=170,756) while `z` is derived independently from each SNP's p-value (`_z_from_p_beta`). The Wakefield term `0.5·W·z²/(se²+W)` is then dominated by the single largest-|z| SNP, and the per-SNP SE no longer corresponds to the implied effect `β = z·se`.

**Defect**: This is not a faithful Wakefield ABF (which needs each SNP's own β and SE). With se fixed at 1/√N and z from p-values, the BF ranking is essentially "which SNP has the smallest p," and PP3/PP4 are driven by whether the top-p GWAS SNP and top-p eQTL SNP are the same rsID among the restricted (significant-only) eQTL set. The manuscript already discloses (Methods, Results, TIER_DECISION) that this is an approximate signal-check, not rigorous coloc, **and it claims the conservative direction (no colocalization)** — so this is not a must-fix. But a sharp reviewer will note that quoting precise "PP4 = 0.0154 / 0.0031" lends false precision to a computation the authors themselves flag as unreliable.

**Concrete fix**: Demote the precise PP4 values — report them as "approximate PP4 < 0.05 (signal check only; full cis summary statistics not used)" without the 4-decimal figures, or drop the numeric PP4 from the manuscript entirely and keep only the qualitative "no colocalization could be established." The conclusion does not depend on the exact value.

### SF-4. MEF2C-AS1 / MDD GWAS claim is cited with two different references across sections
**Location**: `05_results.md` line 28 cites MEF2C/MDD GWAS as **[53]** (Howard 2019); `06_discussion.md` line 9 and line 27 cite the same MEF2C-AS1/MDD-GWAS claim as **[37]** (Levey 2021). Both are MDD GWAS, so neither is "wrong," but the same factual claim is anchored to different references in different sections.

**Concrete fix**: Pick one MDD GWAS reference for the MEF2C-AS1 statement and use it consistently in Results and Discussion (note the coloc itself used Levey GCST009979 = [37], so [37] is the internally consistent choice).

---

## NICE-TO-HAVE

### NTH-1. Fig 1c includes an MDD ratio (11.0) that the Results text omits and that breaks the stated "increasing-severity spectrum" narrative
**Location**: `07_figure_legends.md` Fig 1c ("AD 3.16, ALS 7.36, MS demyelinated 14.39, **MDD 11.0**"); `05_results.md` line 7 lists only "3.16 (AD), 7.36 (ALS), and 14.39 (MS)" and frames it as a monotonic spectrum culminating in MS.
**Defect**: The MDD down/up ratio of 11.0 derives from 22 down / 2 up — a denominator of 2, so the ratio is near-meaningless and sits non-monotonically between ALS and MS, contradicting the "increasing severity across the spectrum" reading. The text quietly drops MDD; the figure keeps it.
**Fix**: Either annotate MDD's ratio in the figure as unstable (n_up = 2) or omit MDD from the ratio panel, and make text and legend list the same disorders.

### NTH-2. Two-sided binomial for an a-priori directional hypothesis
**Location**: `replication_test.py::replication_rate` (`alternative="two-sided"`); reported as "binomial two-sided P = 1.8 × 10⁻³."
**Comment**: All core genes are predicted down a priori, so a one-sided test is arguably the matched alternative; two-sided is the **conservative** choice and is fine. No change required — flagging only so the choice is intentional and defensible if a reviewer asks (it doubles the p-value relative to one-sided, which is the safe direction).

### NTH-3. `coloc_abf` accepts a `maf` argument it never uses
**Location**: `coloc_stretch.py::coloc_abf` docstring and signature (`maf` "currently unused … kept for API completeness"). Honestly documented, but a reviewer reading the code may flag dead parameters. Harmless; consider removing or wiring the MAF-based SE the docstring describes.

---

## What is genuinely fine (not manufactured into problems)
- The 77-test suite passes and the pipeline runs as deposited; paths resolve via `__file__`.
- Every headline number reproduces from source (binomial p, eQTL 18/4/3, enrichment p, DE counts, DAA fold/proportion, all F5 AUCs).
- The disclosed limitations (100% in silico; AD-only single-region pseudoreplicated replication; Tier-2 genetic anchor with no enrichment/no coloc; F5 near-chance, demoted to Supp Note) are stated honestly and repeatedly; the binomial "co-regulated, not 14 independent tests" caveat is correctly made.
- The Grubman-vs-Mathys provenance fix is correctly propagated through code, metadata, and references.
- The permutation null (random-interval, length-matched) is documented as more permissive than a gene-matched null; since all enrichment results are non-significant, the conservative-direction argument holds.
- LINC00844 discordance, XIST/MIR4300HG handling, and the host-vs-lncRNA eQTL distinction (MEF2C-AS1) are handled carefully and honestly.

---

## VERDICT

**2 must-fix items remain before this is submittable.**

- **MF-1 (Y-linked TTTY10/TTTY14 in the discovery core)** is the most consequential: it is an internal-logic inconsistency a genetics reviewer is likely to catch, and it is cheap to fix (drop to a 23-autosomal core, or add one disclosing sentence). This should be resolved before submission.
- **MF-2 (unsupported "~70 kb")** is a concrete reproducibility/verifiability defect — a precise number with no computation behind it — and must be either computed-and-quoted or softened to the ±100 kb the code supports.

The four should-fix items (Methods/code GWAS-source mismatch, replication normalization disclosure, coloc PP4 false precision, MEF2C citation inconsistency) are real and would strengthen the paper, but none individually blocks submission. The analysis is, on the whole, honest, reproducible, and appropriately hedged; the defects are about disclosure consistency and one unsupported number, not about fabricated or miscomputed results.
