# Adversarial peer review + code audit — v7 (genetic anchor + AD replication)

**Manuscript:** Cross-disorder astrocyte lncRNA atlas (AD/ALS/MS/MDD); 25-lncRNA pan-neuroinflammation core
**Target:** Brain Research (Elsevier)
**Branch:** v7-genetic-anchor
**Reviewer mode:** local, read-only. No edits to manuscript/code; no network calls. 76/76 unit tests pass (`pytest code/09_genetic_anchor/tests code/10_replication_AD/tests`).

---

## 0. One-paragraph verdict

v7 is a large, honest, and largely well-executed improvement over the desk-rejected versions. The Tier-2 framing of the genetic layer is disciplined — abstract, results, and discussion are unusually careful not to overclaim enrichment, colocalization, or causality, and the language matches `TIER_DECISION.md` almost exactly. The independent AD replication is real and the headline statistic (15/16 concordant, binomial P = 5.2 × 10⁻⁴) reproduces exactly from the result files and the code. **However, there are two must-fix problems that an attentive reviewer or editor will catch and that go to data integrity, plus several should-fix statistical-overreach and consistency issues.** The deeper, unfixable problem is that this remains a fully computational re-analysis of public data; the replication and genetic layers add credibility but do not constitute the *experimental* validation that the desk rejections demanded. See §1 and §7 for the honest answer on whether that is enough.

---

## 1. Does v7 fix the desk-reject reason? (honest)

Desk-reject reason (6 venues): "computational-only, descriptive, no validation."

v7 adds: (a) independent AD replication; (b) genetic context (declared Tier-2); (c) demotion of the weak F5 ML to a supplementary negative result. These are the *right* moves and they materially change the paper from "descriptive atlas" to "atlas + independent reproducibility test + genetic contextualization."

**But it is still vulnerable, and the framing is doing a lot of work:**

- The "validation" is *in silico reproducibility in a second public dataset*, not orthogonal experimental validation (qPCR, RNA-FISH, knockdown). A Brain Research editor who reads "computational-only, no validation" literally will note that no wet-lab experiment was added. The discussion is honest about this (Limitation 5: "the present atlas is entirely computational… require mechanistic validation"). That honesty helps, but it also concedes the exact point the desk rejections raised.
- The genetic layer is, by the authors' own Tier-2 decision, a **null result** for the headline genetic question (no enrichment, no colocalization). It adds *context*, not *support*. A skeptical editor could read the genetic section as "we looked for a genetic anchor and didn't find one," which does not strengthen the validation case — it only strengthens the *honesty* case.
- The replication is **AD-only**. Three of the four disorders (ALS, MS, MDD) — i.e. the entire cross-disorder novelty claim — are **not** independently replicated. The paper's central selling point is "pan-neuroinflammation / cross-disorder," yet only the AD arm survives an independent test. This is the single biggest residual vulnerability.

Net: v7 is plausibly *sendable* to Brain Research (which publishes computational neuroscience and is less validation-absolutist than the venues that desk-rejected it), but reviewers will still press on (i) cross-disorder replication being AD-only and (ii) absence of any wet validation. It is no longer an *automatic* desk reject; it is a *defensible* submission whose acceptance hinges on the editor accepting in-silico replication as sufficient "validation."

---

## 2. Statistical validity — replication

**2a. Is the directional binomial P = 5.2 × 10⁻⁴ appropriate, or does it overstate evidence?**

Verified: `binomtest(15, 16, 0.5, "two-sided") = 5.19 × 10⁻⁴` (reproduced). The number is arithmetically correct and the result files agree (`replication_summary.json`, `Supplementary_replication_table.tsv` — 15/16 `concordant_cell=True`, only LINC00844 discordant).

The directional binomial is a *reasonable* summary at n = 16, and the manuscript correctly prefers it over per-gene significance given low power. **But it overstates evidence in two specific ways the authors should disclose:**

- **Non-independence of the 16 genes.** The binomial assumes the 16 lncRNAs are independent Bernoulli trials under H0: p = 0.5. They are not. Several are co-regulated antisense/divergent transcripts of functionally related host genes (cell-motility/contact module), and astrocyte reactivity is a single latent axis — if AD astrocytes are globally transcriptionally suppressed, *most* lncRNAs go down together, inflating the apparent concordance well beyond what 16 independent coin flips would give. The true effective n is < 16. The P-value is therefore anticonservative. **Fix:** add one sentence acknowledging that the 16 genes are not independent (shared reactive-state axis), so the binomial P is a lower bound on the true P and should be read as descriptive concordance, not a calibrated test.
- **The H0 baseline of 0.5 is itself questionable.** If genome-wide most lncRNAs trend down in AD astrocytes (the paper's own Fig 1b/1c shows down:up ratios of 3–14×), then the *null* probability that a randomly chosen lncRNA is "down in AD" is not 0.5 — it is much higher. Testing against 0.5 inflates significance. A genome-matched null (probability that 16 random expressed lncRNAs are concordantly down) would be the honest comparator. **Fix:** either state this limitation explicitly or report the binomial against the empirical genome-wide down-fraction rather than 0.5.

**2b. Cell-level Wilcoxon on 472 vs 1,699 nuclei — pseudoreplication?**

Yes. This is textbook pseudoreplication: 472 AD nuclei come from only 3 AD donor-batches and 1,699 control nuclei from 3 control batches. Cells within a donor are not independent (shared genotype, library prep, batch). The cell-level Wilcoxon P-values (e.g. `p_cell = 0.0` for several genes in the supplementary table, meaning underflow to <1e-300) are **massively anticonservative** — they reflect nucleus count, not donor-level evidence. The manuscript is *aware* of this (Methods: "treats each cell as independent, potentially inflating significance for donor-level effects") and wisely leans on the *direction* concordance rather than the cell-level P-values, and provides the (underpowered) donor-pseudobulk arm as the honest test. This is handled acceptably, but:

- The figure and text report "12 reached nominal significance (P < 0.05) and 11 survived FDR" **using the pseudoreplicated cell-level P-values**. A reviewer will object that "11 survive FDR" is meaningless when the P-values are nucleus-count-driven. **Fix:** explicitly label these as cell-level (pseudoreplicated) counts and de-emphasize them; the *direction* concordance is the defensible claim, not the per-gene FDR survival.

**2c. Region mismatch (entorhinal cortex replication vs MTG discovery).** Disclosed and even spun as a strength ("robust to region"). Fair, but it is also a confound: EC and MTG differ in baseline astrocyte composition and AD vulnerability. The honest read is "concordant despite region difference," which the manuscript states. Acceptable.

**2d. Y-chromosome lncRNAs in the replication panel (NEW ISSUE — should-fix).** Two of the 16 "testable" core lncRNAs are **TTTY10 and TTTY14 (chromosome Y)** (see `core_loci.tsv`, `Supplementary_replication_table.tsv`). Both are counted as "concordant down in AD." If the AD vs control donor sets in Grubman 2019 are not sex-balanced, Y-linked transcripts will appear "down in AD" purely from sex composition, not disease biology — a classic confound. Worse, XIST (the X-inactivation transcript) is explicitly excluded elsewhere in the paper as a "sex-chromosome artifact," yet Y-linked TTTY10/TTTY14 are retained in the core *and* counted toward the 15/16 replication. This is inconsistent. **Fix:** report donor sex for the 3v3 batches; if unbalanced, either drop TTTY10/TTTY14 from the replication count (15/16 → recompute on 13/14) or flag them as sex-confounded. At minimum, justify keeping Y-linked transcripts when XIST was discarded.

---

## 3. Statistical validity — genetic

**3a. Length-matched random-interval null vs gene-matched null — appropriate?** The chosen null (`overlap_enrichment.py: build_background`) draws length-matched random GRCh38 intervals. A gene-matched null (sampling from the ~37k tested lncRNAs' actual coordinates) would be more rigorous because it preserves the genome's gene-density structure — GWAS loci cluster in gene-dense regions, so a random-interval null *under*-counts background overlaps and makes enrichment *easier* to declare. The code and `enrichment_stats.json["background_note"]` argue this makes the test "conservative." **That logic is correct for the direction they care about: they are declaring NO enrichment (P ≥ 0.30).** A null that biases *toward* enrichment, yet still yields non-significance, makes the "no enrichment" conclusion *stronger*, not weaker. So for a Tier-2 (null) claim, the null choice is acceptable and even self-penalizing. (If they were claiming enrichment, a gene-matched null would be mandatory.) **One caveat:** the inline docstring of `build_background` contradicts itself — it says the empirical p is "an upper bound on the enrichment significance" while the module header (lines 14-17) and `enrichment_stats.json` say it is conservative / lower-bound. Sloppy but immaterial to the conclusion. Should be cleaned up.

**3b. Is 5/25 meaningful given GWAS loci cover a large genome fraction?** No — and the manuscript correctly says so. With **862 AD and 583 MDD "loci"** in the curated set (verified by `wc -l` on `gwas_loci_*.tsv`), each padded by ±100 kb, the genome fraction covered is large, so 5/25 overlaps is exactly what chance predicts (permutation P = 0.79 AD, 0.30 MDD). The paper's framing ("five overlaps provide genetic *context* … not an inherited risk signal") is the honest reading. **Worth flagging:** 862 "AD loci" is far more than the ~75 genome-wide-significant risk loci reported by Bellenguez 2022 [ref 50]. This implies the curated pull + 500 kb merge captured many redundant/sub-locus associations. This does not break the null conclusion (it makes "no enrichment" more conservative), but "five of 25 reside within established disorder GWAS loci" is being measured against a *very* permissive locus definition. Recommend stating the number of merged loci per disorder in Methods/Supp so reviewers can see the denominator.

**3c. Is the eQTL "concordance" (±100 kb LD proxy) a fair test?** It is a *weak* proxy, honestly labeled as such ("LD proxy," "NOT formal colocalisation"). Two real concerns:

- The `_evariant_concordant_with_loci` / `_gwas_snps_for_locus` machinery only has access to *nominally significant* GTEx eVariants and to GWAS *locus intervals* (not per-SNP positions). Concordance = "an eVariant falls within the GWAS locus ±100 kb." At ±100 kb on both the locus and (effectively) the gene, almost any eQTL near a wide locus will be "concordant." This is a proximity test, not an LD/colocalization test. The manuscript mostly says this, but the word "concordant" in the abstract/Fig 4 risks being read as colocalization-adjacent.
- **The MEF2C-AS1 host_eqtl_concordant=True flag is the weakest link and it drives the Tier-2 decision.** `assemble_table.py` (lines 370–398) computes `host_eqtl_concordant` for MEF2C-AS1 by testing whether the **host gene *body*** overlaps the GWAS locus ±100 kb — explicitly "as a proxy for the eVariant position" because raw eVariant positions are not stored. This essentially *re-derives the gwas_overlap fact* and relabels it "concordant eQTL." Combined with NCK1-DT (which *does* have a genuine lncRNA-level eVariant flagged concordant_MDD=yes), these are the two `tier2_hits` in `decide_tier`. So **half of the evidence base for "Tier-2" is a gene-body-overlap proxy, not an actual eQTL concordance test.** The manuscript is admirably explicit that MEF2C-AS1's signal is host-level only and that it does *not* claim an lncRNA eQTL — but it should also disclose that the "host eQTL concordant" determination is a gene-body-overlap proxy, not a tested eVariant position.

**3d. Is coloc honestly reported as negative?** Yes, exemplary. `coloc_pp4.tsv`: NCK1-DT PP4 = 0.0154, MEF2C PP4 = 0.0031, both ≪ 0.5. `TIER_DECISION.md`, abstract, results, discussion, and Fig 4 legend all state "no colocalization … claim no colocalization … treat as a limitation." The code (`coloc_stretch.py`) documents the GTEx-API limitation (only nominally significant pairs, not full cis-scan) in the docstring, the `note` column, and the manuscript. This is the most honest part of the paper.

---

## 4. Overclaim scan vs Tier-2

Permitted Tier-2 claim (`TIER_DECISION.md`): *"a subset of core lncRNAs reside in established disease GWAS loci, providing genetic context; the panel is not globally enriched for GWAS risk loci."*

I scanned abstract, introduction, results, discussion, and figure legends for any sentence implying enrichment, colocalization, or causality. **Result: no hard overclaim found.** The genetic language is consistently hedged to Tier-2. Representative compliant sentences:

- Abstract: *"the panel is not globally enriched for GWAS risk loci and no colocalization was established, consistent with these lncRNAs acting as reactive-astrocyte state markers rather than germline risk loci."* ✔ within Tier-2.
- Results §"A subset…": *"the panel as a whole is **not globally enriched**… The five overlaps provide genetic *context* for individual members, not an inherited risk signal across the panel."* ✔
- Results: *"We therefore claim **no colocalization** and treat this as a limitation."* ✔
- Discussion: *"the genetic layer therefore provides context for individual members rather than evidence that the core represents germline risk loci."* ✔

**Soft items to watch (not hard violations):**

- The recurring rhetorical move *"Rather than a weakness, this is informative"* / *"the absence of enrichment is exactly what distinguishes an expression-state signature from a risk-locus panel"* (Discussion §"Independent replication and genetic context") is borderline. It re-frames a null genetic result as a positive design feature. It is *defensible* (an expression-state signature genuinely should not be enriched for germline risk), but a tough reviewer will read it as spin on a null. See §5.
- Title of Fig 4: *"…reside in established disease risk loci, without genome-wide GWAS enrichment."* Fine, but pairing "reside in established disease risk loci" (sounds positive) with the null in the same breath could mislead a skim-reader. Acceptable as written because the negative clause is present.
- Abstract phrase *"reside within established disorder GWAS loci"* for MEF2C-AS1 et al. — accurate, but given §3b (862 permissive AD loci), "established … risk loci" slightly oversells the specificity. Minor.

**Conclusion:** No sentence exceeds the Tier-2 limit. The framing risk is tonal (spinning the null), not a factual overclaim.

---

## 5. Honesty of "state markers, not germline risk loci"

Is *"the core behaves as reactive-state expression markers, not germline risk loci"* defensible, or a rationalization of a null?

**It is genuinely defensible — this is the correct biological interpretation, not just spin.** The core was *derived* from disease-vs-control differential expression, i.e. it was selected to be state-responsive. A set selected on expression change has no reason to be enriched for germline risk variants; those are different layers of biology. So finding no GWAS enrichment is the *expected* result for an expression-derived signature, and saying so is honest, not evasive.

**The caveat is rhetorical, not scientific:** the paper *originally set out to find a "genetic anchor"* (the directory is literally `M7_genetic_anchor`, the branch is `v7-genetic-anchor`, and the Tier system was pre-registered to grade *how much* genetic support exists). The genetic anchor analysis returned Tier-2 = "context only, no anchor." The discussion then reframes this null as a feature. That reframing is *valid* but readers deserve to see it stated plainly once: "we tested for a genetic anchor and did not find genome-wide enrichment or colocalization; the overlaps we report are context." The Limitations section (item 4) does say this cleanly. So the honesty is present; the only risk is the repeated upbeat re-framing in the body diluting it. **Recommendation:** keep the upbeat framing to one place; let the Limitations statement carry the plain-language null.

---

## 6. Code audit — bugs, wrong stats, manuscript-vs-code mismatches

**6a. MUST-FIX — Provenance contradiction (Mathys vs Grubman) still live in two code files and one metadata note.** GSE138852 is **Grubman et al. 2019, Nat Neurosci 22:2087-2097 (entorhinal cortex)**. Mathys et al. 2019 (Nature 570:332-337) is a *different* dataset (ROSMAP prefrontal cortex). `replication_test.py` and `cohort2_meta.json["source"]` were corrected to Grubman, and the manuscript (Methods, Results, ref 55) correctly cites Grubman. **But the correction is incomplete:**
  - `code/10_replication_AD/fetch_cohort2.py` lines 1-13 (module docstring) and line 247 still say *"Mathys et al. 2019 (GSE138852)"* / `"reference": "Mathys et al. (2019) Nature 570:332-337"`. This is the script that *generates* `cohort2_meta.json`; if re-run, it would re-introduce the wrong citation (it is only corrected post-hoc by `replication_test.main()` patching the JSON).
  - `code/10_replication_AD/astro_lncrna_de.py` line 2 (docstring) and line 332 (`print("Task 10: ... Mathys 2019 (GSE138852)")`) still say Mathys.
  - `cohort2_meta.json` line 19 `note_donors` still says *"6 AD, 6 control per **Mathys 2019** paper."*
  
  This is a data-integrity red flag: mis-citing the replication cohort is exactly the kind of error that, if a reviewer spots the residual "Mathys" strings in the deposited code, undermines trust in the whole replication. **Fix:** scrub every "Mathys" reference in the code/metadata to Grubman (the science is unaffected — the dataset is correct; only the citation string is wrong), and regenerate `cohort2_meta.json` from a corrected `fetch_cohort2.py` so the provenance is consistent at the source.

**6b. MUST-FIX (labeling) — the replication "log2FC" is not a log2 fold change.** `astro_lncrna_de.py: _cell_level_wilcoxon` computes `log2fc = mean_ad - mean_ct` on `np.log1p(CP10k)` values (lines 187, 208) with the in-code comment *"already in log1p space; treat as pseudo-log2FC."* `np.log1p` is **natural log**, so this column is Δ(ln(1+CP10k)), not log2FC. It is written to `cohort2_astro_lncRNA_DE.csv` / `Supplementary_replication_table.tsv` under the header `log2FC_cell`, and Fig 5 / the supplementary table present these as fold-changes. **Sign is correct** (so the directional concordance and binomial P are unaffected — this is why the headline result still holds), but every *magnitude* labeled "log2FC_cell" is mis-scaled (off by a factor of ln(2) ≈ 0.693 and not a true fold change). **Fix:** either convert to genuine log2 fold change (`/ np.log(2)` on the natural-log difference, or compute mean log2(1+CP10k) directly) or relabel the column "Δ mean log-normalized expression (natural log)" in the table and legend. Do not leave a "log2FC" header on natural-log differences in deposited data.

**6c. Should-fix — pseudobulk `log2FC` and `p` mixing of metrics.** In `Supplementary_replication_table.tsv` the pseudobulk column *is* a real DESeq2 `log2FoldChange` (from pyDESeq2), while the cell column is the natural-log pseudo-FC above. So the table places two differently-defined "log2FC" columns side by side (`log2FC_cell` ≠ scale of `log2FC_pseudobulk`). A reader comparing them will be misled. Fix follows from 6b (relabel cell column).

**6d. Should-fix — `host_eqtl_concordant` is a gene-body-overlap proxy, not an eVariant test (see §3c).** `assemble_table.py` lines 370–398. Not a *bug* (it runs as documented), but the determination that drives one of the two Tier-2 hits is weaker than the word "concordant" implies. The TIER_DECISION.md note (lines 59-60) discloses this; the manuscript should too.

**6e. Minor — `coloc_stretch.py` hard-codes locus coordinates that disagree with `core_loci.tsv`.** In `main()`, NCK1-DT GWAS locus is hard-coded chr3:136681578-136765048 (matches `gwas_loci_MDD.tsv` ✔) but the comment block also lists MEF2C "chr5:88249501-88919777" which differs from both the AD locus in `gwas_loci_AD.tsv` (88499708-88927603) and MEF2C-AS1 in `core_loci.tsv` (88883276-89467616). Since coloc is reported negative/inconclusive, this does not affect any claim, but the hard-coded constants are a traceability liability if anyone re-runs. Document or source from the TSVs.

**6f. Verified-correct items (no action):**
  - `binomtest` calls and reported P-values reproduce exactly (15/16 → 5.19e-4; 13/16 → 2.13e-2; 16/16 would be 3.05e-5). ✔
  - eQTL-level counts: 18 lncRNA-level + 4 host-level + 3 none = 25 (`eqtl_annotation.tsv`), matching abstract/Fig4 "18 / 4 / 3" and "~72% (18/25)." ✔
  - Astrocyte arithmetic: 70,009 (AD) + 11,618 (ALS) + 20,089 (MS) + 2,065 (MDD) = 103,781. ✔ matches abstract/results.
  - `norm_chr` handles 23/24/25/26→X/Y/X/MT and strips "chr"; interval-overlap logic in `locus_overlaps` and `_evariant_concordant_with_loci` is standard and correct. ✔
  - Tier logic (`decide_tier`): Tier-1 needs ≥3 coloc PP4>0.5 (not met); Tier-2 needs ≥1 overlap with concordant eQTL (NCK1-DT lncRNA-level + MEF2C-AS1 host proxy) → correctly returns Tier-2. ✔
  - Coloc PP4 honest-negative reporting consistent across all files. ✔
  - 76/76 unit tests pass. ✔

**6g. Manuscript-vs-figure numeric nits:**
  - Fig 1c legend gives the MDD down:up ratio as **"MDD 11.0"**, but Results §1 lists only "3.16 (AD), 7.36 (ALS), and 14.39 (MS)" and omits MDD. Add MDD = 11.0 to the results text or remove it from the legend so the two agree.
  - Supp Note S1: Task-1 baseline AUC appears as both **0.593** (line 13, GradientBoosting sequence-only) and **0.598** (lines 19/27, "simple feature-concatenation baseline"). These are different models (sequence-only vs full concat), but the near-identical values invite confusion; clarify which is which.

---

## 7. Remaining fatal weaknesses + prioritized revisions

### Residual weaknesses a reviewer will cite
1. **Cross-disorder claim is not cross-disorder–replicated.** Only AD is independently replicated; ALS/MS/MDD — the novelty — rest entirely on single per-cohort discovery analyses. This is the strongest line of attack.
2. **No orthogonal experimental validation.** Still 100% in silico on public data; the desk-reject critique is mitigated but not eliminated.
3. **MDD arm is structurally weak.** "12 patients pooled into two condition-level matrices" means MDD has effectively *n = 1 vs 1* at the donor level; the entire MDD contribution to the "pan" signature is cell-level Wilcoxon on pooled data. The paper discloses this, but it undercuts the "four-disorder convergence" headline.
4. **Pseudoreplication-driven P-values** presented as "11 survive FDR" in the replication (§2b).
5. **Genetic layer is a graded null** that adds honesty more than support (§5).

### MUST-FIX before submission
- **(M1)** Scrub all residual "Mathys 2019" strings from `fetch_cohort2.py`, `astro_lncrna_de.py`, and `cohort2_meta.json["note_donors"]`; regenerate metadata from corrected source. (§6a) — *data integrity.*
- **(M2)** Fix or relabel the natural-log "log2FC_cell" column in the replication output/table/figure. (§6b) — *deposited-data correctness.*
- **(M3)** Disclose the pseudoreplication + non-independence caveats on the binomial/FDR replication claims (one or two sentences). (§2a, §2b)
- **(M4)** Resolve the Y-chromosome lncRNA (TTTY10/TTTY14) sex-confound vs the XIST exclusion: report 3v3 donor sex, and either drop them from the replication count or justify retaining them. (§2d)

### SHOULD-FIX
- **(S1)** State that `host_eqtl_concordant` for MEF2C-AS1 is a gene-body-overlap proxy, not a tested eVariant position. (§3c/§6d)
- **(S2)** Report the number of merged GWAS loci per disorder (AD = 862 etc.) so the "5/25 reside in loci" denominator is visible; note the permissiveness. (§3b)
- **(S3)** Consolidate the "the null is actually informative" reframing to one location; let Limitations carry the plain null statement. (§5)
- **(S4)** Reconcile Fig 1c MDD = 11.0 with the Results text. (§6g)
- **(S5)** Soften "11 survive FDR" to a cell-level (pseudoreplicated) descriptor. (§2b)

### NICE-TO-HAVE
- Fix the self-contradicting `build_background` docstring (upper-bound vs conservative). (§3a)
- Clarify the 0.593 vs 0.598 AUC labels in Supp Note S1. (§6g)
- Source `coloc_stretch.py` locus constants from the TSVs instead of hard-coding. (§6e)
- Consider a sensitivity binomial against the empirical genome-wide down-fraction (not 0.5) for the replication, as a robustness check. (§2a)

### Honest submittability call
**Submittable to Brain Research after the MUST-FIXES (M1–M4).** None of the must-fixes touch the headline result (the 15/16 directional replication and the Tier-2 genetic framing both survive), so they are correctable without re-analysis. The paper does **not** have a fatal methodological flaw — the statistics, while leaning on directional/pseudoreplicated tests, are *honestly framed* and the genetic null is correctly reported. Its deeper limitation (in-silico-only, AD-only replication of a cross-disorder claim) is real and will draw reviewer fire, but it is a *scope/strength-of-evidence* issue appropriate for peer review at a mid-tier journal like Brain Research, not a disqualifier. Fix M1 (the lingering "Mathys" mislabel) first and with priority — a reviewer who downloads the code and greps "Mathys" against a paper that cites Grubman will question the entire replication's integrity, even though the underlying dataset is in fact correct.
