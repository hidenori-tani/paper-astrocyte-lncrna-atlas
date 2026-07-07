# Adversarial Review — Cycle 2 of 2

**Target**: Brain Research submission, branch `v7-genetic-anchor` (HEAD = 71f60d9, the Cycle-1 fix commit)
**Reviewer role**: Maximally adversarial reviewer + code auditor (fresh pass)
**Mode**: READ-ONLY. No edits, no commits.
**Date**: 2026-06-23

## Scope covered
- All `manuscript/v7_genetic_anchor/*.md` + `SUPP_noteS1_F5.md`
- `code/09_genetic_anchor/*.py` and `code/10_replication_AD/*.py` (second pass)
- `results/M7_genetic_anchor/*`, `results/M7_replication/*`
- Built artifacts: `manuscript_brain_research.docx`, `highlights.docx`, `cover_letter.docx`,
  `Supplementary_Information.docx`, `Supplementary_Tables.xlsx` (ST1–8), `Fig4.pdf`, `Fig5.pdf`
- Prior records `_review/adversarial_cycle1.md`, `factcheck_round1-3` (to verify Cycle-1 fixes held and to avoid re-flagging)

## Test/run status
- `pytest code/09_genetic_anchor/tests code/10_replication_AD/tests -q` → **79 passed** (Cycle-1 had 77; +2 = the new `test_normalization.py` for the SF-2 full-library fix). Code runs as deposited.
- Headline numbers re-derived from source files and all reproduce: replication 13/14 concordant, 10 nominal, 9 FDR, binomial two-sided P = 1.8311e-3; pseudobulk 12/14, P = 0.0129; only LINC00844 discordant; enrichment P = 0.79/1.0/1.0/0.30; eQTL 18 lncRNA-level / 4 host / 3 none = 72.0%; 5/25 GWAS overlap (LINC01572, MEF2C-AS1, NCK1-DT, PAXBP1-AS1, ZFHX4-AS1); coloc PP4 0.0154 / 0.0031.
- The replication DE CSV (01:31:26) and summary.json (01:31:38) were regenerated **after** the `astro_lncrna_de.py` edit (01:30:54), confirming the new full-library normalization was actually re-run and propagated.

---

## Did the Cycle-1 fixes hold? (verification)

| Cycle-1 / factcheck item | Status in current tree |
|---|---|
| **MF-1** TTTY10/TTTY14 Y-linked disclosed in discovery | ✅ HELD. Results §1 now discloses "two of the 25 core members—TTTY10 and TTTY14—are chromosome-Y transcripts … interpret cautiously." Option (b) chosen (keep 25, disclose). **BUT** see MF-2 below — the X-linked sibling case was not addressed. |
| **MF-2** "~70 kb" unsupported number | ✅ HELD. Zero occurrences of "70 kb"/"~70"/"70000" in any manuscript file. Replaced consistently with "within the MDD risk-locus window (±100 kb; LD proxy)" in Results, Discussion, Fig 4 legend. |
| **SF-1** Methods GWAS-source wording | ✅ HELD **in Methods** (now "full ontology-aggregated catalog associations … not restricting to any single primary study", MONDO IDs listed, [50–53] = landmark cites). ❌ **NOT propagated to Data Availability** — see MF-3. |
| **SF-2** full-library replication normalization | ✅ HELD. `full_lib_sizes = counts_astro.sum(axis=1)` computed before lncRNA subsetting (main, line 366), passed to `_cell_level_wilcoxon`, CP10K over full library (lines 200–203). 2 new tests pass. Headline signs unchanged. |
| **SF-3** PP4 false precision | ✅ HELD in main text (no 4-decimal PP4 anywhere in `*.md`; Fig4 PDF uses soft "PP4 < 0.05"). ⚠️ precise values re-appear in xlsx ST7 data column (defensible in a supp table) but the ST7/Supp-Info **note** misreports them — see MF-4. |
| **SF-4** MEF2C [37]/[53] citation | ✅ HELD. MEF2C-AS1/MDD-GWAS claim now consistently [53] in Results (l.28, l.55) and Discussion (l.9, l.27). [37] now used only in Methods for the coloc GWAS source (Levey GCST009979). |
| **factcheck Issue-1** "15 of 16" in Introduction | ✅ HELD in Introduction (now "13 of 14 tested"). ❌ **resurfaces in Supplementary_Information.docx** — see MF-4. |
| **factcheck Issue-2** Department of Health Pharmacy | ✅ HELD (title page + cover letter + manuscript DOCX all "Health Pharmacy"; zero "Molecular Biology"). |
| **factcheck Issue-3** "~72% at the lncRNA level" qualifier | ✅ HELD (abstract, highlights, Fig4 all qualified). |
| **factcheck Issue-4** "(formerly main-text Figure 4)" tag | ✅ HELD (removed from SUPP_noteS1_F5.md; zero occurrences). |
| **factcheck Issue-5** ORCID in cover letter | ❌ NOT done — still "[ORCID — author to insert]" in cover_letter.docx — see SF-2 below. |
| Cycle-1 STAT3 [56] edit | ⚠️ introduced a NEW Results-vs-Discussion citation split — see SF-1 below. |

**Bottom line on regression:** the *manuscript markdown* (`*.md`) is clean and internally consistent — every Cycle-1 markdown fix held. The regressions/incompletions are in **artifacts and statements that the Cycle-1 commit did not rebuild**: the Supplementary Information DOCX, the xlsx ST7 note, the Data Availability statement, and the cover-letter ORCID. These are the must-fixes below.

---

## MUST-FIX

### MF-1 (carried-forward logic gap, NOT addressed by Cycle-1). A third sex-chromosome lncRNA — RAP2C-AS1 (chrX) — is retained, named, and counted as a headline class member with no sex-chromosome caveat, while XIST (chrX) is called an "artifact" and TTTY10/14 (chrY) are excluded
**Location**: `results/M7_genetic_anchor/core_loci.tsv` (RAP2C-AS1, chr X); `05_results.md` line 26 (globally-suppressed class "…and **RAP2C-AS1**"); `06_discussion.md` line 29 (Candidate biomarkers list "…**RAP2C-AS1**"); `07_figure_legends.md` Fig 3b legend (globally-suppressed class includes RAP2C-AS1); `results/M7_replication/Supplementary_replication_table.tsv` (RAP2C-AS1 row, `excluded_sex_chromosome=False`, retained and counted concordant); Fig5.pdf (RAP2C-AS1 shown tested, marked ** p<0.01, concordant down).

**Defect**: The manuscript's stated sex-chromosome policy is applied inconsistently across **three** chrX/chrY members of the 25-core:
- **XIST (chrX)** → called a "sex-chromosome artifact" and excluded (Results §1).
- **TTTY10/TTTY14 (chrY)** → disclosed as Y-linked, interpreted cautiously, excluded from the replication test (MF-1 Cycle-1 fix).
- **RAP2C-AS1 (chrX)** → retained with no caveat, named as a "globally-suppressed class" member and a "candidate biomarker," and **counted as one of the 13/14 concordant replication wins** (Supp Table 8 flags it `excluded_sex_chromosome=False`).

By the paper's own logic ("treat sex-chromosome transcripts cautiously; XIST on chrX is an artifact"), a chrX lncRNA in mixed-sex disease-vs-control comparisons is exactly as susceptible to sex-composition confounding as XIST. A genetics reviewer who notices RAP2C-AS1 on chrX will ask why XIST (chrX) is an artifact but RAP2C-AS1 (chrX) is a marquee biomarker candidate — the same internal-consistency charge MF-1 raised for chrY, now unanswered for chrX. The optics are slightly milder than XIST (RAP2C-AS1 is down-regulated, i.e. same direction as the signature, not opposite) but the logical gap is identical.

**Concrete fix** (pick one, apply consistently across all chrX/chrY members): EITHER (a) add one sentence in Results §1 acknowledging that RAP2C-AS1 is also X-linked and therefore carries the same sex-composition caveat as the Y-linked pair (and decide whether to exclude it from the replication count — if excluded, the headline becomes 12/13 or recompute; if retained, justify); OR (b) state explicitly that the cohorts are sex-balanced / sex was a covariate, so X/Y members are retained — and apply that justification uniformly (which would then also re-admit XIST, so this is the weaker option). Option (a) with an explicit one-line caveat is cleanest. At minimum, the word "autosomal" must not be used loosely: Fig 5 legend already calls the 14 tested "autosomal core lncRNAs," which is **factually wrong** — RAP2C-AS1 (chrX) is among the 14 tested, so they are not all autosomal.

> Note the **Fig 5 legend** (07_figure_legends.md line 21) explicitly says "Cell-level differential expression … of the 14 tested **autosomal** core lncRNAs." This is a factual error: RAP2C-AS1 (chrX) is one of the 14. Even under option (b), delete "autosomal" here.

### MF-2 (regression — stale artifact). Supplementary_Information.docx contradicts the main manuscript on the headline replication statistic and on three other v7 numbers; it was NOT rebuilt by the Cycle-1 commit
**Location**: `submission/07_brain_research_submission/Supplementary_Information.docx` (built 2026-06-22 22:31, i.e. **before** the Cycle-1 fixes at ~01:30 on 06-23); source `build_supplementary_legends.py`.

**Defect**: The Supplementary Information legends carry the **pre-v7** framing throughout, directly contradicting the main text and the cover letter / highlights / xlsx:

| Quantity | Supp_Info.docx (stale) | Main manuscript v7 (correct) |
|---|---|---|
| Replication tested / concordant (ST8 legend) | "16 testable; **15 of 16** showed concordant direction" | 16 present, **14 tested, 13 concordant** (2 Y-linked excluded) |
| Replication binomial P / sidedness (ST8 legend) | "binomial P = **5.2 × 10⁻⁴, one-tailed**" | **P = 1.8 × 10⁻³, two-sided** |
| Y-linked exclusion (ST8 legend) | not mentioned at all | TTTY10/TTTY14 excluded, stated |
| GWAS enrichment test (ST7 legend) | "**Fisher's exact** P > 0.05" | **permutation** test (1,000 perms), P = 0.79/1.0/1.0/0.30 |
| Coloc summary (ST7 legend) | "maximum **PP4 = 0.031**" | actual max PP4 = 0.0154; "well below thresholds" |
| ALS donors (Fig S4 legend) | "For ALS (**15 effective donors**)" | **13 donors** (consistent everywhere else) |
| F5 modality count (Fig S5 legend) | "**five-modality** … (3) k-mer … (5) **coexpression network connectivity (degree, betweenness centrality)**" | **three** modalities (sequence/structure/turnover); no coexpression-network modality exists in v7 Methods or SUPP_noteS1 |

This is the single most damaging finding for submission: the Supplementary Information that ships in the same package as the manuscript states the replication succeeded **15 of 16 (one-tailed P = 5.2 × 10⁻⁴)** while the abstract, results, discussion, cover letter, highlights, and xlsx ST8 all say **13 of 14 (two-sided P = 1.8 × 10⁻³)**. A reviewer reading both will conclude the authors changed the analysis and forgot to update the supplement — and will distrust every other number. The "Fisher's exact" / "five-modality coexpression-network" / "15 ALS donors" items compound this: they describe analyses the v7 paper does not run.

**Concrete fix**: Rebuild `Supplementary_Information.docx` from the current v7 numbers. In `build_supplementary_legends.py`: (i) ST8 legend → "16 of 25 present; 2 Y-linked (TTTY10/TTTY14) excluded for consistency with XIST; 14 tested; **13 of 14** concordant, **binomial two-sided P = 1.8 × 10⁻³**"; (ii) ST7 legend → replace "Fisher's exact" with "permutation (1,000 iterations) against length-matched random intervals; P = 0.79/1.0/1.0/0.30" and drop/repair "maximum PP4 = 0.031" (actual max = 0.0154, and to honor SF-3 prefer "approximate coloc PP4 well below conventional thresholds"); (iii) Fig S4 legend → ALS "13 donors"; (iv) Fig S5 legend → "**three** feature modalities (RNA-FM sequence, ViennaRNA structure, sequence-derived turnover proxy); k-mer features were used in ablation only," and **delete the coexpression-network-connectivity modality** entirely (it is not in v7). Then regenerate the DOCX (with the mandated `.bak` of the existing file first).

### MF-3 (regression — incomplete SF-1 propagation). The Data Availability statement still attributes the GWAS loci to "the cited primary studies," contradicting the Cycle-1-fixed Methods
**Location**: `10_statements.md` line 29 (Data Availability): "The disorder GWAS risk loci were obtained from the GWAS Catalog summary loci of **the cited primary studies** (AD, ALS, MS, MDD)." (File last edited at commit 86aa49c, i.e. before the Cycle-1 commit 71f60d9 that fixed SF-1 in Methods.)

**Defect**: Cycle-1 SF-1 corrected the Methods to say the loci are the **full ontology-aggregated GWAS Catalog associations**, explicitly "not restricting to any single primary study," with [50–53] cited only as landmark studies. The Data Availability statement was not updated and still says the loci came from "the cited primary studies" — re-introducing the exact misattribution SF-1 removed. Methods and Data Availability now disagree about the provenance of the locus sets. (This also feeds the stale "Fisher's exact" claim in the Supp Info, since both predate the SF-1 fix.)

**Concrete fix**: Edit `10_statements.md` line 29 to match Methods, e.g.: "The disorder GWAS risk loci were the full set of curated GWAS-Catalog associations mapped to each disorder's MONDO disease-ontology term (2026-06-01 release, GRCh38; landmark studies [50–53]); brain cis-eQTL annotations were from GTEx v8." Then rebuild any artifact that embeds the Data Availability text.

### MF-4 (xlsx ST7 note — internal numeric contradiction). The ST7 "NOTE" in Supplementary_Tables.xlsx states "maximum PP4 = 0.031" and "Fisher's exact P > 0.05," neither of which matches the table's own data or the manuscript's method
**Location**: `Supplementary_Tables.xlsx`, sheet "ST7 Genetic colocation", NOTE row: "GWAS-locus enrichment analysis was non-significant (**Fisher's exact P > 0.05**). Colocalization analysis (coloc PP4) was inconclusive (maximum **PP4 = 0.031**; all loci classified Tier-2)."

**Defect**: Two errors in one note. (1) The ST7 data column itself lists PP4 = **0.0154** (NCK1-DT) and **0.0031** (MEF2C). The note's "maximum PP4 = 0.031" matches neither (it is an order-of-magnitude typo of 0.0031 and is *larger* than the true max 0.0154). (2) "Fisher's exact" is the wrong test name — the enrichment is a **permutation** test in both the code (`overlap_enrichment.build_background`) and the manuscript. The xlsx ST8 sheet was correctly rebuilt to v7 (13/14, two-sided, 1.8e-3) but ST7's note retained the stale wording. (Same root cause as MF-2: `build_supplementary_tables_v7.py` ST7 note text was not updated.)

**Concrete fix**: In `build_supplementary_tables_v7.py`, ST7 note → "GWAS-locus enrichment was non-significant by permutation test (1,000 iterations; P = 0.79/1.0/1.0/0.30). Approximate colocalization (signal-check only; full cis summary statistics not used) did not support a shared causal variant (PP4 well below conventional thresholds). Tier-2." Regenerate the xlsx.

---

## SHOULD-FIX

### SF-1 (NEW, introduced by the Cycle-1 STAT3 edit). The same LIFR-AS1 "downstream signaling implicated in reactive astrocyte transitions" claim is anchored to different references in Results vs Discussion — re-creating exactly the SF-4 pattern Cycle-1 fixed for MEF2C
**Location**: `05_results.md` line 28 ("LIFR-AS1 … whose downstream **JAK–STAT3** signaling has been implicated in reactive astrocyte transitions **[56]**" — Herrmann 2008, STAT3); vs `06_discussion.md` line 9 ("LIFR-AS1 … whose downstream signaling has been implicated in reactive astrocyte transitions and the formation of glial scar borders **[2, 38]**" — Liddelow 2017 + Anderson 2016).

**Defect**: Cycle-1 added new ref [56] (Herrmann 2008, STAT3) to soften the Results "drives" → "implicated." But it left the parallel Discussion sentence citing [2, 38] for the identical biological claim, and the Results sentence now does **not** cite [2, 38] while the Discussion does **not** cite [56]. So the same statement about LIFR/downstream-signaling in reactive transitions is supported by a STAT3 paper in Results and by Liddelow/Anderson in Discussion. This is the same "same claim, two different refs in two sections" inconsistency that SF-4 (Cycle-1) eliminated for MEF2C-AS1 — now reborn for LIFR-AS1. A careful reviewer cross-reading the two sections will flag it.

**Concrete fix**: Use one consistent citation set for the LIFR-AS1/downstream-signaling-in-reactive-transitions claim in both sections — e.g. cite [56] (STAT3, the most specific) alongside [2, 38] in **both** Results and Discussion, or pick [2, 38, 56] as the shared set and use it identically in both places.

### SF-2 (carried-forward, factcheck Issue-5). Cover letter still has an ORCID placeholder
**Location**: `cover_letter.docx` header: "ORCID: **[ORCID — author to insert]**".

**Defect**: The real ORCID (0000-0001-6390-4136) is on the title page but the cover letter — a built artifact in the submission package — still carries the placeholder. Submission-readiness gap; not a cross-section contradiction, but it ships as-is.

**Concrete fix**: Fill in "ORCID: 0000-0001-6390-4136" in the cover-letter source/DOCX.

### SF-3 (orphan reference + missing dataset citation). Reference [23] (Fagiani et al. 2025) — the source paper for the entire MS cohort — is never cited by its bracket number anywhere in the manuscript
**Location**: `09_references.md` entry 23 (Fagiani et al. 2025, Nat Commun, the MS dataset paper); the MS dataset is referred to only by author name ("Fagiani et al., 2025") in `05_results.md` line 5, `04_methods.md` line 9, and Fig 1 legend — never as "[23]." Verified: a citation-expansion pass over all body files finds [23] cited **zero** times (the only reference number with no in-text bracket), while the parallel ALS source is correctly cited as [22].

**Defect**: One of the four pillar datasets (MS = the entire MS arm, 20,089 astrocytes) has its primary publication sitting as an **orphan entry** in the reference list, while the ALS source [22], MDD, AD [19,20] datasets are all bracket-cited. An editor running a reference-integrity check will flag ref 23 as uncited; a reviewer will note the MS dataset paper is not formally cited. (Confirmed pre-existing — present since the v5 fork — not a Cycle-1 regression, but missed by all three prior factcheck rounds.)

**Concrete fix**: Add "[23]" to the first mention of the Fagiani/MS dataset in Methods (line 9) and Results (line 5), e.g. "multiple sclerosis (MS; Fagiani et al., 2025 [23]; GSE277430)" — mirroring how [22] is attached to the ALS Gittings dataset. Then the orphan is resolved.

---

## NICE-TO-HAVE

### NTH-1 (carried-forward, not addressed). Fig 1c still lists MDD ratio 11.0, breaking its own "increasing severity across the spectrum" narrative
**Location**: `07_figure_legends.md` Fig 1c ("…increasing severity … AD 3.16, ALS 7.36, MS demyelinated 14.39, **MDD 11.0**"); `05_results.md` line 7 lists only 3.16/7.36/14.39 and frames a monotonic spectrum.
**Defect**: MDD 11.0 (from 22 down / 2 up; denominator = 2) is non-monotonic — it sits between ALS 7.36 and MS 14.39, contradicting "increasing severity across the spectrum," and the text quietly omits it while the legend keeps it. Unchanged since Cycle-1.
**Fix**: Either annotate MDD's ratio as unstable (n_up = 2) in the legend, or drop MDD from the ratio panel; make the legend's "increasing severity" wording consistent with whichever disorders are listed.

### NTH-2. Abstract "~72% carry a brain cis-eQTL at the lncRNA level (18/25 lncRNA-level)" is redundantly worded
**Location**: `02_abstract.md` line 3. The phrase says "at the lncRNA level" and then "(18/25 lncRNA-level)" — "lncRNA level" twice. A by-product of the Issue-3 qualifier fix.
**Fix**: Tighten to "~72% (18/25) carry a brain cis-eQTL at the lncRNA level."

### NTH-3. Code comment mislabels the normalization fix as "SF-4" (it was SF-2)
**Location**: `code/10_replication_AD/astro_lncrna_de.py` lines 180 and 363 ("matching the discovery pipeline (SF-4 fix)" / "Full-transcriptome per-cell library size (SF-4)"). In Cycle-1, the full-library normalization was **SF-2**; SF-4 was the MEF2C citation. Cosmetic; does not affect behavior, but a reviewer reading the code may be confused by the cross-reference.
**Fix**: Change the two "SF-4" comment tags to "SF-2."

---

## What is genuinely fine (not manufactured)
- The 79-test suite passes; pipeline runs as deposited; all paths resolve via `__file__`/`Path`.
- Every quantitative claim in the *manuscript markdown* reproduces from the regenerated result files (replication, enrichment, eQTL, coloc, DAA proportions, AUCs). The SF-2 normalization re-run did **not** change any reported sign or headline (13/14 holds).
- The manuscript DOCX, highlights DOCX, cover-letter DOCX, **and xlsx ST1/ST8** all agree with the current v7 markdown. (The disagreements are confined to Supplementary_Information.docx, the xlsx ST7 note, and the Data Availability statement — MF-2/MF-3/MF-4.)
- MF-2 ("~70 kb") and SF-3 (precise PP4) Cycle-1 fixes are fully propagated through the main text and the figure PDFs.
- Permutation null is seeded (deterministic), the +1/(n+1) empirical-p pseudocount is correct, the Wakefield log-ABF formula matches its docstring, and the coloc is honestly framed as a signal-check throughout code/results/manuscript.
- The two-sided binomial (conservative), the "co-regulated not 14 independent tests" caveat, the in-silico / AD-only / single-region / pseudoreplication / Tier-2 / no-enrichment / no-coloc disclosures are all stated honestly and repeatedly. The hedging is calibrated to the evidence.

---

## VERDICT

**4 must-fix items remain before this is submittable.**

The *manuscript markdown* is in excellent shape — every Cycle-1 markdown fix held with no regression, and the science/stats/hedging are honest and reproducible. The defects are concentrated in **package artifacts the Cycle-1 commit rebuilt incompletely**, plus one logic gap Cycle-1 did not reach:

1. **MF-2 (Supplementary_Information.docx is pre-v7)** — most damaging: it asserts the replication was 15/16 (one-tailed P = 5.2e-4) while the manuscript says 13/14 (two-sided P = 1.8e-3), and also carries wrong test names, a wrong ALS donor count, and a non-existent F5 modality. Must rebuild before submission.
2. **MF-4 (xlsx ST7 note)** — "maximum PP4 = 0.031" and "Fisher's exact" contradict the table's own data and the actual method. Must rebuild.
3. **MF-3 (Data Availability statement)** — still attributes GWAS loci to "the cited primary studies," contradicting the SF-1-fixed Methods. Must reconcile.
4. **MF-1 (RAP2C-AS1, chrX)** — a third sex-chromosome member is silently retained and counted while XIST (chrX) is an "artifact" and TTTY (chrY) is excluded; plus Fig 5 legend wrongly calls the 14 tested "autosomal." Must add a caveat / fix "autosomal."

The three should-fix items (new LIFR-AS1 Results-vs-Discussion citation split from the STAT3 edit; cover-letter ORCID placeholder; Fagiani [23] orphan/uncited MS-dataset reference) are real and would draw editor/reviewer attention but do not individually block submission.

**Not submittable as-is** — chiefly because the Supplementary Information that ships with the manuscript states a different replication result than the manuscript itself. The fix is mechanical (rebuild three artifacts from the current numbers + reconcile two text statements + one sex-chromosome caveat), not a re-analysis: all underlying data files are already correct and consistent.
