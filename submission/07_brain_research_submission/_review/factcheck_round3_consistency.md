# Fact-check Round 3 — Internal Consistency + Overclaim
**Branch:** v7-genetic-anchor  
**Date:** 2026-06-23  
**Reviewer:** Claude (read-only, no edits)

---

## STATUS: 4 ISSUES REQUIRE FIXES BEFORE SUBMISSION

One **CRITICAL** inconsistency (stale replication number in Introduction), one **HIGH** issue (department name mismatch), one **MODERATE** issue (eQTL precision ambiguity in abstract/highlights), and one **LOW** cosmetic issue (stale parenthetical in Supplementary Note). No Tier-2 overclaims found; Tier framing is solid throughout.

---

## Issue 1 — CRITICAL: "15 of 16" in Introduction (stale pre-v7 number)

**Location:** `03_introduction.md`, paragraph 4 (the end-of-intro summary paragraph)

**Quote (offending sentence):**
> "this signature replicates in an independent AD cohort (**15 of 16 testable core lncRNAs concordantly down-regulated**), and a subset of these loci coincide with established disease risk genes"

**Problem:** Every other section in the manuscript — Abstract, Results (§Replication), Discussion (Summary, §Replication, Limitations, Conclusion), Figure 5 legend, highlights.docx, and cover_letter.docx — uses the correct v7 number: **13 of 14 tested** (16 present; 2 Y-linked excluded; 14 tested; 13 concordant). The Introduction still carries the old "15 of 16" figure from a previous version. This is a factual error that would be caught by any reviewer who reads the abstract alongside the introduction.

**Fix:** In `03_introduction.md`, replace:
```
(15 of 16 testable core lncRNAs concordantly down-regulated)
```
with:
```
(13 of 14 tested core lncRNAs concordantly down-regulated; 16 present in cohort, 2 Y-linked excluded)
```

---

## Issue 2 — HIGH: Department name mismatch between title page and cover letter

**Location:** `01_title_page.md` line 15 vs `cover_letter.docx`

**Title page reads:**
> "Department of **Molecular Biology, School of Pharmaceutical Sciences**, Yokohama University of Pharmacy"

**Cover letter reads (twice):**
> "Department of **Health Pharmacy**, Yokohama University of Pharmacy"

**Correct affiliation** per CLAUDE.md user profile:
> 投稿用正式所属：**Department of Health Pharmacy**, Yokohama University of Pharmacy

The title page uses a non-standard department name that does not match the author's declared submission affiliation. This inconsistency will appear on the compiled manuscript PDF and may cause confusion.

**Fix:** Update `01_title_page.md` line 15 to read:
> Department of Health Pharmacy, Yokohama University of Pharmacy, 601 Matano-cho, Totsuka-ku, Yokohama, Kanagawa 245-0066, Japan

---

## Issue 3 — MODERATE: "~72% carry a brain cis-eQTL" is ambiguous in Abstract and Highlights

**Locations:** `02_abstract.md` (last genetic sentence); `highlights.docx` (bullet 4); `06_discussion.md` (§Replication, par. 2)

**Abstract and Discussion discussion §2 say:**
> "~72% carry a brain cis-eQTL"

**Results §Genetic anchor (05_results.md) clarifies the precise denominator:**
> "approximately 72% (18/25) are under direct **lncRNA-level** genetic regulation in the brain"
> (separately: 4 have eQTL only at host-gene level, 3 have none)

**Fig 4 legend also says:**
> "~72% under lncRNA-level genetic regulation"

**Problem:** The abstract and discussion passage say "~72% carry a brain cis-eQTL" without specifying *lncRNA-level*. A reader could interpret this as meaning 88% (18+4=22/25 have any eQTL), since the host-gene eQTL group (4 lncRNAs) is omitted. This is not an overclaim per se, but it is imprecise: if ~72% is cited, it should be qualified as "at the lncRNA level" to prevent ambiguity.

**Fix:** In `02_abstract.md`, change:
> "~72% carry a brain cis-eQTL"

to:
> "~72% carry a brain cis-eQTL at the lncRNA level"

Same change in `highlights.docx` bullet 4: "~72% carry brain cis-eQTL (GTEx v8)" → "~72% carry brain cis-eQTL at the lncRNA level (GTEx v8)".

In `06_discussion.md` §Replication paragraph 2, same brief qualifier addition.

---

## Issue 4 — LOW: Stale parenthetical "(formerly main-text Figure 4)" in Supplementary Note S1

**Location:** `SUPP_noteS1_F5.md`, line 25 (Supplementary Fig. 5 legend)

**Quote:**
> "**Supplementary Fig. 5** Exploratory F5 multimodal analytical framework probing the predictive value of feature modalities for lncRNA classification **(formerly main-text Figure 4)**."

**Problem:** In v7 the figure numbering is: Fig1=atlas, Fig2=host genes, Fig3=two regimes, Fig4=genetic anchor, Fig5=replication. The F5 framework is now Supplementary Figure 5. The "(formerly main-text Figure 4)" tag is a stale internal note from an earlier version when F5/multimodal was a main-text figure. It should not appear in the submitted document; readers will have no context for this note and it implies an editorial inconsistency.

**Fix:** Delete "(formerly main-text Figure 4)" from the Supplementary Fig. 5 legend line in `SUPP_noteS1_F5.md`.

---

## Issue 5 — INFORMATIONAL (not a fix-required error): ORCID placeholder in cover letter

**Location:** `cover_letter.docx`, header section

**Quote:**
> "ORCID: [ORCID — author to insert]"

The actual ORCID (0000-0001-6390-4136) is filled in on `01_title_page.md` but not in the cover letter. This is a submission-readiness gap, not an inconsistency across sections. Author should fill in ORCID before submitting the cover letter.

---

## Grep results for forbidden strings

### In `manuscript/v7_genetic_anchor/` + `submission/07_brain_research_submission/` (excluding `_review/`)

| Pattern | Result |
|---------|--------|
| `15/16` | **FOUND** — `03_introduction.md` line 9 (=Issue 1 above) |
| `15 of 16` | **FOUND** — `03_introduction.md` line 9 (same instance) |
| `Mathys` | FOUND in `09_references.md` only (Refs 3 and 14 = legitimate citations); **ZERO hits in body text** (abstract, intro, results, discussion, legends, supp note) |
| `30-lncRNA` | **ZERO hits** |
| `97,692` / `97692` | **ZERO hits** |

Note: "Mathys" appears only as a cited author in the reference list. There are no "Mathys 2019 cohort" claims or residual references to that dataset in the body text. This is clean.

---

## Cross-section consistency check (full)

### Replication numbers (13/14, 16/25, 2 Y-linked excluded)

| Section | Number quoted | Consistent? |
|---------|--------------|-------------|
| Abstract | 13 of 14; 16 of 25 present; 2 Y-linked excluded | ✓ |
| Introduction | **15 of 16** | ✗ FAIL (Issue 1) |
| Results §Replication | 13 of 14; 16 present; 14 tested | ✓ |
| Discussion §Summary | 13 of 14; 16 of 25; 2 excluded | ✓ |
| Discussion §Replication | 13 of 14; 16 present; 14 tested | ✓ |
| Discussion §Limitations | 16 present; 2 Y-linked excluded; 14 tested | ✓ |
| Discussion §Conclusion | 13 of 14; 16 present; 14 tested | ✓ |
| Fig 5 legend | 13 of 14; 16 present; 14 tested | ✓ |
| highlights.docx | 13/14 tested; 16 present; 2 Y-linked excluded | ✓ |
| cover_letter.docx | 13 of 14 tested; 16 present; 2 excluded | ✓ |

**Summary: Introduction alone is stale. All other sections are consistent.**

### Genetic overlap (5/25 GWAS, ~72% eQTL, no enrichment, no coloc)

All sections (Abstract, Introduction, Results, Discussion, Fig 4 legend, highlights, cover letter) consistently state:
- 5 of 25 core lncRNAs overlap disorder GWAS loci (MEF2C-AS1, LINC01572, NCK1-DT, PAXBP1-AS1, ZFHX4-AS1): ✓ consistent
- Panel is not globally enriched for GWAS risk loci (permutation P ≥ 0.30 across all four disorders): ✓ consistent
- No colocalization (PP4 < 0.05 for both priority hits): ✓ consistent
- MEF2C-AS1 = host-gene eQTL only, not lncRNA-level: ✓ stated consistently in Results, Discussion, and Fig 4 legend
- NCK1-DT = lncRNA-level eQTL, lead eVariant ~70 kb (LD-proxy) from MDD locus: ✓ consistent

Note on TIER_DECISION.md: TIER_DECISION.md says "2 core lncRNAs overlap a GWAS locus and have concordant eQTL evidence." The manuscript says "5 of 25 overlap at least one disorder GWAS locus." These are not contradictory — TIER_DECISION is counting the subset with *concordant* eQTL evidence (2), while the manuscript counts total GWAS overlaps (5). Both claims are present in the manuscript and clearly distinguished.

### DAA-specific class member lists

| Section | Members listed |
|---------|---------------|
| Abstract | RMST, LINC01515, MEF2C-AS1 (abbreviated) |
| Introduction | RMST, LINC01515, LINC02328, MEF2C-AS1 |
| Results §DAA | RMST, LINC01515, LINC02328, MEF2C-AS1, ZFHX4-AS1, UFL1-AS1 (full list) |
| Discussion §Molecular handles | RMST, LINC01515, LINC02328, MEF2C-AS1, ZFHX4-AS1, UFL1-AS1 (full list) |
| Cover letter | RMST, LINC01515, MEF2C-AS1 (abbreviated) |

**Verdict: Consistent.** Abstract and cover letter give an abbreviated list; full list is in Results and Discussion. No contradiction.

### LINC00174 = all-four; ARHGAP5-AS1 and LIFR-AS1 = three-of-four

All sections consistently state:
- LINC00174 is significant in all four disorders: ✓
- ARHGAP5-AS1 and LIFR-AS1 are significant in three (AD, ALS, MS) and concordantly down-regulated but not significant in MDD: ✓

### ALS donor count (13)

Consistently 13 donors in Abstract, Methods, Results, Fig 1 legend: ✓

### MS sample count (23 samples; 16 for pseudobulk)

- Total dataset: 23 samples including 12 chronic active demyelinated lesions — stated consistently in Abstract, Results, Methods, Fig 1 legend: ✓
- Pseudobulk analysis subset: 16 samples — stated in Methods pseudobulk section and Results §Pseudobulk robustness: ✓
- The discrepancy between "23" and "16" is correctly explained: pseudobulk requires donor-level metadata, which only 16 samples had. This is not an inconsistency but correctly documented.

### "136 donors" claim in Introduction

Introduction states "comprising 103,781 astrocytes from 136 donors" (88+13+23+12=136). This is arithmetically consistent but could be questioned since the MS count is "23 samples" not confirmed unique donors, and MDD is "12 patients pooled." This is a minor precision caveat (the abstract uses "donors" only for AD and ALS, saying "23 samples" and "12 patients" for MS and MDD), but not a factual error within the manuscript context.

---

## Figure/Table reference check

| Reference | Appears in Results | Legend exists | Consistent? |
|-----------|------------------|---------------|-------------|
| Figure 1 (a–e) | Yes | Fig 1 legend in 07_figure_legends.md | ✓ |
| Figure 2 (a–c) | Yes | Fig 2 legend | ✓ |
| Figure 3 (a–d) | Yes | Fig 3 legend | ✓ |
| Figure 4 | Yes (genetic anchor) | Fig 4 legend (GWAS/eQTL) | ✓ |
| Figure 5 | Yes (replication) | Fig 5 legend | ✓ |
| Supplementary Figure 1a | Results §Atlas | — (file exists as Supplementary_Figure_S1.png) | ✓ |
| Supplementary Figure 2 | Results §Atlas | — | ✓ |
| Supplementary Figure 3 | Results §DAA | — | ✓ |
| Supplementary Figure 4a, 4b | Results §Pseudobulk | — | ✓ |
| Supplementary Figure 5 (a–e) | Results §Supp Note + SUPP_noteS1_F5.md | Supp Fig 5 legend in SUPP_noteS1 | ✓ (but note stale "(formerly main-text Figure 4)" tag — Issue 4) |
| Supplementary Tables 1–8 | Various | — (xlsx file exists) | ✓ |
| Supplementary Note S1 | Results final section | Supp Note S1 = SUPP_noteS1_F5.md | ✓ |

No dangling figure references or duplicate numbers found.

---

## Overclaim / Tier-2 check

### GWAS enrichment
All relevant sections clearly state the panel is **not** globally enriched for GWAS risk loci and give permutation P values. No sentence implies genome-wide enrichment. ✓ CLEAN

### Colocalization
All relevant sections explicitly state no colocalization was established, give PP4 values (< 0.05), and attribute the limitation to the GTEx API returning only significant eQTL pairs. ✓ CLEAN

### MEF2C-AS1 as host-gene locus only
Results, Discussion, and Fig 4 legend all explicitly state MEF2C-AS1 has no lncRNA-level eQTL and that its concordant signal is at the host gene MEF2C. ✓ CLEAN; no sentence reads MEF2C-AS1 as a lncRNA eQTL.

### Causal verbs
One instance of "drives" found in Results §DAA and confirmed identical in Discussion:
> "the antisense partner of leukemia inhibitory factor receptor, whose downstream JAK–STAT3 signaling **drives** reactive astrocyte transitions [38]"

**Assessment: Acceptable.** The subject of "drives" is LIFR's downstream JAK–STAT3 signaling (an established biology attributed to ref [38], Anderson 2016 — which describes LIF/JAK-STAT in reactive astrocyte scar formation), not LIFR-AS1 itself. The lncRNA is not claimed to drive transitions; only that the signaling pathway of its sense gene partner does. This is a biological background statement, not a claim about the lncRNA. However, a careful reviewer could note that Anderson 2016 (ref [38]) is primarily about axon regeneration and scar formation via STAT3, not JAK-STAT *driving* reactive transitions per se; ref [2] (Liddelow 2017) is the canonical reactive astrocyte induction paper. In Discussion §Two molecular regimes, the same point is phrased more carefully: "whose downstream signaling has been **implicated** in reactive astrocyte transitions [2, 38]" — correctly using [2] as well and hedging with "implicated." The Results phrasing ("drives") is slightly stronger than the Discussion phrasing ("implicated"), creating a minor hedging inconsistency between Results and Discussion on this one point. This is a low-severity issue but note-worthy.

### "Candidate pan-neuroinflammation reactive transition regulators" in Conclusion
> "identifies LIFR-AS1, ARHGAP5-AS1, RMST, LINC01515, and MEF2C-AS1 as **candidate** pan-neuroinflammation reactive transition regulators"

The word "candidate" adequately hedges this. These are identified as candidates for follow-up, not proven regulators. ✓ ACCEPTABLE

### "context not causation" maintained
The genetic layer is consistently framed as "providing genetic context" rather than establishing causation, and the phrase "context, not causation" or equivalent appears multiple times in Discussion and Limitations. ✓ CLEAN

---

## Hedging calibration summary

| Claim | Location | Hedging | Verdict |
|-------|----------|---------|---------|
| JAK–STAT3 "drives" reactive transitions | Results §DAA | Attributed to LIFR signaling via ref [38]; results uses "drives," discussion uses "implicated" | Minor inconsistency (Results stronger than Discussion) |
| Loss of lncRNAs "may contribute" to process retraction | Results, Discussion | "may contribute" / "plausibly" / "proposing a candidate mechanism" | ✓ Well hedged |
| "candidate pan-neuroinflammation reactive transition regulators" | Discussion Conclusion | "candidate" present | ✓ Acceptable |
| GWAS context | All | "provides genetic context," "not globally enriched," "no colocalization" | ✓ Clean |
| Replication | All (except Introduction Issue 1) | "directional concordance," "AD arm only," "partial test," "underpowered pseudobulk" | ✓ Well hedged |

---

## Overall Verdict

**4 actionable issues; manuscript is otherwise internally consistent and Tier-2 framing is solid.**

**Priority order for author:**
1. **[MUST FIX before submission]** Issue 1: "15 of 16" in `03_introduction.md` → "13 of 14 tested"
2. **[MUST FIX before submission]** Issue 2: Department name in `01_title_page.md` → "Department of Health Pharmacy"
3. **[MUST FIX before submission]** Issue 5: Fill in ORCID in `cover_letter.docx` (currently placeholder)
4. **[Recommended]** Issue 3: Add "at the lncRNA level" qualifier to "~72% carry a brain cis-eQTL" in abstract, highlights, discussion
5. **[Low priority / cosmetic]** Issue 4: Remove "(formerly main-text Figure 4)" from `SUPP_noteS1_F5.md` legend
6. **[Very low / optional]** Results §DAA: consider changing "JAK–STAT3 signaling **drives**" to "JAK–STAT3 signaling **has been implicated in driving**" for consistency with the more hedged phrasing in Discussion §Two molecular regimes
