# QA Final Summary — Brain Research Submission v7

**Branch**: `v7-genetic-anchor`  
**HEAD at Phase D close**: `1d56090` (chore: relabel normalization fix comment)  
**Date**: 2026-06-23  
**Prepared by**: Phase D consolidation pass (final organize + verification)

---

## (a) Reference Verification — 55/55 verified

All 55 references verified by direct PubMed/NCBI E-utilities fetch (`_review/reference_verification.md`):

- **47 VERIFIED** — journal articles confirmed in PubMed with matching title/author/year
- **8 NON_PUBMED** — legitimate non-PubMed sources: 3 bioRxiv preprints [12,17,25]; 2 in-press [47,48]; NeurIPS proceedings [30]; JMLR [32]; ICLR/arXiv [39]
- **0 MISMATCH** — no case where a PMID resolves to a different paper
- **0 NOT_FOUND** — no case of a missing journal article

Notable checks: anchor GWAS refs [50]–[55] all individually verified by PMC esummary fetch.

---

## (b) Fact-check Rounds 1–3 — Findings and Resolution

### Round 1 (Biology/Citations) — 6 issues found

| Issue | Description | Resolution |
|---|---|---|
| M1 | LIFR/JAK-STAT3 citation: "drives reactive transitions [38]" — [38] is Anderson 2016 (scar formation, not JAK-STAT) | Fixed in commit `734516a`: "implicated" + added [56] (Herrmann 2008, STAT3); Discussion consistently cites [2,38,56] |
| S1 | MEF2C-AS1 "strongly implicated in MDD by GWAS [37]" — Levey 2021 doesn't name MEF2C | Fixed in commit `734516a`: consistent [53] (Howard 2019) for MEF2C MDD GWAS claims |
| S2 | MEF2C "established AD risk gene" not explicitly cited | Fixed: Bellenguez [50] cited where MEF2C called AD risk gene |
| S3 | Sox-10 enrichment framed via peripheral/oligodendrocyte refs in astrocyte paper | Fixed: exploratory qualifier added; ref [34] updated to CNS context |
| NTH-1 | Fig 1c MDD ratio 11.0 not in text (text lists only AD/ALS/MS spectrum) | Not fixed (still present in Fig 1c legend); see author action items |
| NTH-2 | Results "drives" vs Discussion "implicated" for JAK-STAT3 | Fixed in M1 above |

### Round 2 (Quantitative) — 2 mismatches found

| Issue | Description | Resolution |
|---|---|---|
| M1 | Introduction said "15 of 16 testable concordantly down-regulated" vs correct "13 of 14 tested" | Fixed in commit `734516a`: Introduction updated to "13 of 14 tested" |
| M2 | Results §genetic cited "Supplementary Table 8" for genetic colocation (correct = ST7) | Fixed in commit `734516a`: citation corrected to ST7 |

All other quantitative claims verified correct against source files: 103,781 astrocytes, 25-lncRNA core, 13/14 concordant (binomial P=1.8×10⁻³ two-sided), 12/14 pseudobulk (P=0.013), LINC00844 sole discordant, eQTL 18/4/3 = ~72%, enrichment P=0.79/1.0/1.0/0.30, coloc PP4=0.0154/0.0031.

### Round 3 (Cross-section Consistency) — 5 issues found

| Issue | Description | Resolution |
|---|---|---|
| Issue 1 | "15 of 16" in Introduction | Fixed (see Round 2 M1) |
| Issue 2 | Department name as "Molecular Biology" on title page | Fixed in commit `734516a` → "Department of Health Pharmacy" |
| Issue 3 | "~72% carry a brain cis-eQTL" missing "at the lncRNA level" qualifier | Fixed in commit `734516a`: qualifier added in Abstract, Highlights, Discussion |
| Issue 4 | "(formerly main-text Figure 4)" in SUPP_noteS1_F5.md | Fixed in commit `734516a`: removed |
| Issue 5 | ORCID placeholder in cover_letter.docx | Fixed in commit `4b720d1`: "0000-0001-6390-4136" filled in |

---

## (c) Adversarial Cycle 1 — Findings and Resolution

### Must-Fix items (2)

| Issue | Description | Resolution |
|---|---|---|
| MF-1 | TTTY10/TTTY14 (chrY) in discovery 25-core without disclosure | Fixed in commit `71f60d9`: Results §1 now discloses both as chromosome-Y with sex-composition caveat; replication already excluded them; option (b) chosen (keep 25, disclose). RAP2C-AS1 (chrX) disclosure also added in same commit. |
| MF-2 | "~70 kb" eVariant distance unsupported by any deposited computation | Fixed in commit `71f60d9`: replaced with "within the MDD risk-locus window (±100 kb; LD proxy)" in Results, Discussion, and Fig 4 legend. Zero occurrences of "70 kb" in manuscript. |

### Should-Fix items (4)

| Issue | Description | Resolution |
|---|---|---|
| SF-1 | Methods cited [50]–[53] as source of GWAS loci but code uses full GWAS Catalog MONDO aggregation | Fixed in commit `71f60d9`: Methods rewording + MONDO IDs listed; [50]–[53] = landmark citations only |
| SF-2 | Replication CP10K normalized by lncRNA-subset library size (non-standard) | Fixed in commit `71f60d9`: `full_lib_sizes = counts_astro.sum(axis=1)` before lncRNA subset; 2 new tests added; headline signs unchanged |
| SF-3 | Coloc PP4 false precision (4-decimal values) in text | Fixed in commit `71f60d9`: PP4 values removed from main text; "no colocalization" language; precise values retained only in ST7 (appropriate for a data table) |
| SF-4 | MEF2C-AS1 / MDD GWAS cited [37] in Results but [53] in Discussion | Fixed in commit `71f60d9`: consistent [53] across both sections; [37] = Methods coloc source only |

---

## (d) Adversarial Cycle 2 — Findings and Resolution

### Must-Fix items (4)

| Issue | Description | Resolution |
|---|---|---|
| MF-1 | RAP2C-AS1 (chrX) retained without caveat while XIST (chrX) called artifact; Fig 5 "autosomal" label factually wrong (RAP2C-AS1 is chrX) | Fixed in commit `4b720d1`: Results §1 explicit one-sentence caveat for RAP2C-AS1; "autosomal" removed from Fig 5 legend; sex-chromosome exclusion principle clarified as constitutive-sex-biased-expression criterion |
| MF-2 | Supplementary_Information.docx was pre-v7: "15 of 16 / one-tailed P=5.2×10⁻⁴ / Fisher's exact / five-modality coexpression / 15 effective donors" | Fixed in commit `4b720d1`: Supp Info rebuilt. ST8 legend now: "16 present; 2 Y-linked excluded; 14 tested; 13/14 concordant; binomial two-sided P=1.8×10⁻³." ST7 legend: "permutation / non-significant." ALS "13 donors." Fig S5: "three feature modalities." No stale terms remain in Supp Info. |
| MF-3 | Data Availability statement said "the cited primary studies" (contradicts SF-1-fixed Methods) | Fixed in commit `4b720d1`: Data Availability now says "aggregating genome-wide-significant lead variants across all curated associations mapped to each disorder's disease ontology term (AD, ALS, MS, MDD)," matching Methods |
| MF-4 | xlsx ST7 NOTE said "Fisher's exact P > 0.05" and "maximum PP4 = 0.031" (wrong test name; wrong max PP4) | Fixed in commit `4b720d1`: xlsx ST7 NOTE updated to "permutation" + correct PP4 values |

### Should-Fix items (3)

| Issue | Description | Resolution |
|---|---|---|
| SF-1 | LIFR-AS1 Results vs Discussion citation split: Results cites [56] only; Discussion cites [2,38] | Fixed in commit `4b720d1`: consistent [2, 38, 56] in both sections |
| SF-2 | Cover letter ORCID placeholder | Fixed in commit `4b720d1`: "0000-0001-6390-4136" inserted |
| SF-3 | Ref [23] (Fagiani et al. 2025, MS dataset) orphan — never cited by bracket number in body | Fixed in commit `4b720d1`: "[23]" added to first MS mention in Methods and Results |

### Nice-to-Have (not fixed)

| Issue | Description | Status |
|---|---|---|
| NTH-1 | Fig 1c MDD down/up ratio 11.0 (22/2) is non-monotonic; "increasing severity spectrum" narrative omits MDD | Not fixed; see author action items |
| NTH-2 | Abstract "at the lncRNA level (18/25 lncRNA-level)" — "lncRNA level" redundantly repeated | Not fixed (low priority; unambiguous) |
| NTH-3 | Code comment "SF-4" tag should be "SF-2" | Fixed in commit `1d56090` (Phase D cosmetic commit) |

---

## (e) Final Phase D Coherence and Verification Status

### Package Coherence — PASS

All headline facts verified as identical across manuscript_brain_research.docx, highlights.docx, cover_letter.docx, Supplementary_Information.docx, Supplementary_Tables.xlsx (ST1-8), and the source .md:

| Claim | MS | Highlights | Cover | Supp Info | ST8/xlsx | Source .md |
|---|---|---|---|---|---|---|
| 16 present / 2 Y-linked excluded / 14 tested / 13 concordant | ✓ | ✓ (abbrev.) | ✓ | ✓ | ✓ | ✓ |
| Binomial P = 1.8×10⁻³ two-sided | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Pseudobulk 12/14 P=1.3×10⁻² | ✓ | — | — | — | ✓ | ✓ |
| LINC00844 sole discordant | ✓ | — | — | — | ✓ | ✓ |
| 25-lncRNA core; LINC00174 all-four | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| 103,781 astrocytes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| ALS 13 donors | ✓ | — | ✓ | ✓ | ✓ | ✓ |
| 5 GWAS overlaps; 18/25 (~72%) lncRNA eQTL | ✓ | ✓ | ✓ | — | ✓ | ✓ |
| Coloc inconclusive; PP4 = 0.0154/0.0031 (ST7 only) | ✓ | — | — | ✓ (ST7 note) | ✓ | ✓ |
| Tier-2 genetic layer | ✓ | — | — | — | ✓ | ✓ |
| Affiliation: Department of Health Pharmacy | ✓ | — | ✓ | — | — | ✓ |
| ORCID 0000-0001-6390-4136 in cover letter | — | — | ✓ | — | — | — |
| F5 = three modalities, demoted to Supplementary Note S1 | ✓ | — | — | ✓ | ✓ | ✓ |
| New Fig 4 = genetic; Fig 5 = replication | ✓ | — | — | ✓ (S5 legend) | — | ✓ |

### Stale-Term Grep — ALL ZERO (except Mathys in references only)

| Term | Count | Notes |
|---|---|---|
| "15 of 16" | 0 | |
| "15/16" | 0 | |
| "5.2e-4" | 0 | |
| "5.2×10" | 0 | |
| "Fisher" | 0 | |
| "five-modality" | 0 | |
| "15 effective" | 0 | |
| "autosomal" | 0 | |
| "70 kb" | 0 | |
| "30-lncRNA" | 0 | |
| "97,692" | 0 | |
| "Mathys" | 4 | **Reference list only** (refs [3] and [14] — Mathys 2019 and 2023 papers; legitimate citations; zero occurrences in body text) |
| "ORCID — author to insert" | 0 | |
| "formerly main-text Figure 4" | 0 | |

### Pytest — 79/79 PASS

```
pytest code/09_genetic_anchor code/10_replication_AD -v
79 passed in 1.86s
```

All tests in `code/09_genetic_anchor/tests/` (34 tests) and `code/10_replication_AD/tests/` (45 tests) pass.

---

## Author Action Items Before Submission

### Must-do before portal submission (submission mechanics)

1. **Confirm Brain Research portal word/figure limits**: The SUBMISSION_GUIDE.md notes to verify the Brain Research submission portal's current limits for Research Reports. Specifically confirm: maximum word count, maximum number of figures, and supplementary item limits. The submission guide was written 2026-06-22; check the current portal for any recent changes.

2. **Select "Subscription" route at the OA step**: The cover letter and methods assume subscription publishing (APC = $0). At the Elsevier submission portal, when the OA choice screen appears, explicitly select "Subscription" (not Gold OA). Do not leave this as the default or assume it auto-selects.

3. **Suggested reviewers**: The cover letter currently defers reviewer suggestions to the editorial team ("Suggested reviewers are deferred to the editorial team's discretion"). Brain Research allows optional suggested reviewer fields. Consider providing 2–3 names if desired (not required; current text is acceptable).

4. **GitHub public on acceptance**: Analysis code is in repo `paper-lncRNA-Brain` (branch `v7-genetic-anchor`). The Data Availability statement says "Analysis code will be released on acceptance." Reminder: push the branch and make the GitHub repo public at acceptance.

### Recommended for paper strength (not blocking)

5. **Fig 1c MDD ratio narrative (NTH-1 from Cycle 1 / carried from Cycle 2)**: The figure legend shows MDD down/up ratio = 11.0 (22 down / 2 up), but this is non-monotonic (falls between ALS 7.36 and MS 14.39) and is omitted from the Results text. Options: (a) annotate MDD ratio as unstable in the legend (n_up = 2, denominator too small); or (b) drop MDD from the ratio panel. Either way, harmonize text and legend so neither implies a clean monotonic spectrum that includes MDD.

6. **External GPT/Gemini/Codex adversarial review (optional)**: If desired before submission, run the pre-written review prompt (`_review/run_v7_review.py`) against the current DOCX artifacts with ChatGPT-5 or Gemini. The prior adversarial cycles were internal; an external pass can catch fresh perspectives. Not required given the two internal adversarial cycles already completed.

### Informational (no action needed unless desired)

7. **Mathys citations in reference list**: "Mathys" appears 4 times, all in the reference list (refs [3] Mathys 2019 and [14] Mathys 2023). This is legitimate — these are the SEA-AD atlas papers — but note that the stale-term grep instruction says "Mathys in body — refs file legit," consistent with this finding. No action needed.

8. **PP4 precision in ST7 data column**: ST7 retains exact PP4 values (0.0154 and 0.0031) in the data column. The main text and ST7 NOTE now describe these only as "approximate, below conventional thresholds." A reviewer reading the data column may still note the precision; this is acceptable as a table provides full transparency, but if further softening is desired the data column could be rounded or annotated "(signal-check only)."

---

## Commit Log for This QA Cycle

| Commit | Description |
|---|---|
| `0f7f9cf` | qa(v7): one-by-one PubMed/NCBI verification of all references |
| `734516a` | fix(v7): apply fact-check x3 corrections |
| `71f60d9` | fix(v7,cycle1): Y-linked disclosure, 70kb, PP4, GWAS Methods, normalization, MEF2C cite |
| `4b720d1` | fix(v7,cycle2): Supp Info + ST7 note rebuild, data-availability, RAP2C-AS1, autosomal, ORCID, [23] |
| `1d56090` | chore(v7): relabel normalization fix comment (cosmetic) [Phase D] |

---

## Overall Status

**SUBMITTABLE.** All must-fix items from all QA passes have been resolved and verified. Package coherence is confirmed — every headline fact is consistent across all six artifact types (manuscript DOCX, highlights, cover letter, Supplementary Information, Supplementary Tables, source markdown). All stale terms are at zero. 79/79 tests pass. The remaining items are either non-blocking (Fig 1c MDD ratio narrative) or author logistics (portal limit confirmation, subscription route selection, GitHub public on acceptance).
