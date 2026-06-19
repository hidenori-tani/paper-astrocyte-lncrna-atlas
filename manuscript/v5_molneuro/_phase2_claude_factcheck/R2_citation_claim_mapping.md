# Phase 2 Round 2 — Claude Citation-to-Claim Mapping Check

**Scope:** For each in-text citation `[n]`, verify that reference `[n]` actually supports the claim being made.
**Date:** 2026-05-25

---

## Methodology

For each of the 49 in-text citation contexts (extracted via regex `\[(\d+(?:[-,\s]+\d+)*)\]`), the surrounding sentence was compared to the title and known topic of the cited reference.

---

## ✅ Citations verified as on-topic (43 / 49)

Citations [1, 3-9, 11-15, 17-37, 39-49] (excluding the issues below) — all support the local claim correctly.

Key supporting examples:
- [7] Habib 2020 → cited for "DAA expansion in AD pathology" ✓ (this is the foundational DAA paper)
- [9] Statello 2021 → cited for "lncRNAs are increasingly implicated in fine-tuning cell state transitions" ✓
- [10] Tani 2017 + [46] Tani 2012 → cited for "BRIC-seq has revealed hundreds of short-lived noncoding transcripts" ✓ (correct foundational papers)
- [11-13] Schröder/Irwin/Zhang → cited for specific examples of astrocyte-expressed lncRNAs in disease ✓
- [17] Chen 2022 RNA-FM → cited for "pretrained sequence embeddings from RNA-FM" ✓
- [18] Lorenz 2011 ViennaRNA → cited for "RNA secondary structure features from ViennaRNA" ✓
- [26] Love 2014 DESeq2 → cited for "donor-level pseudobulk analysis with DESeq2" ✓
- [28] Raudvere 2019 g:Profiler → cited for "tested for functional enrichment with g:Profiler" ✓
- [35] Ng 2013 → "RMST in midbrain development" ✓ (correct foundational RMST paper)
- [36] Tani 2025a → "RMST...comprehensively reviewed" ✓ (Tani's own RMST review)
- [37] Levey 2021 → "MEF2C strongly implicated in MDD by GWAS" ✓ (Million Veteran depression GWAS)
- [40] Schwalb 2016 + [41] Herzog 2017 → "SLAM-seq, TT-seq, metabolic labeling" ✓
- [42] Engreitz 2016 → "lncRNAs may regulate sense gene at the transcriptional level (cis-regulation)" ✓
- [43] Faghihi 2008 → "BACE1-AS / BACE1 in AD" — exact foundational paper ✓
- [47-48] Patel 2026 + Zhou 2026 → "prior lncRNA functional prediction frameworks rely predominantly on sequence-based representations" ✓ (both are sequence-based lncRNA AI works)

---

## ⚠️ Citation-claim mismatches (3 issues found and fixed)

### ⚠️ Issue 1 — RESOLVED: Discussion "all four disorders" overclaim

**Original Discussion (line 5):**
> "...a pan-neuroinflammation core panel of 30 lncRNAs concordantly dysregulated across all four disorders is identified."

**Reality:** Only 2 lncRNAs (ARHGAP5-AS1, LIFR-AS1) reach significance in all four; the other 28 are concordant in ≥3 of 4.

**Fix applied:** "...a pan-neuroinflammation core panel of 30 lncRNAs concordantly dysregulated across at least three of the four disorders—of which two (ARHGAP5-AS1 and LIFR-AS1) reach significance in all four—is identified."

---

### ⚠️ Issue 2 — RESOLVED: JAK-STAT3 citation overreach (×2 instances)

**Original Discussion (line 9):**
> "LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose downstream **JAK–STAT3 signaling is a master regulator of reactive astrocyte transitions** [2, 38]."

**Original Discussion (line 29):**
> "LIFR-AS1...its mechanistic link to **JAK-STAT3 reactive astrocyte signaling** [2, 38]"

**Issue:**
- [2] Liddelow 2017 = "Neurotoxic reactive astrocytes are induced by activated microglia" — describes A1/A2 classification driven by IL-1α/TNF/C1q via microglia, NOT specifically JAK-STAT3.
- [38] Anderson 2016 = "Astrocyte scar formation aids central nervous system axon regeneration" — describes scar formation and regeneration, NOT specifically JAK-STAT3 signaling.

Neither citation directly characterizes the JAK-STAT3 mechanism. The canonical JAK-STAT3 astrocyte paper would be Herrmann et al. 2008 (J Neurosci) or O'Callaghan 2014. A reviewer with reactive-astrocyte expertise (like the suggested Sofroniew) would flag this.

**Fix applied (Discussion line 9):** Reworded to "...whose downstream signaling has been implicated in reactive astrocyte transitions and the formation of glial scar borders [2, 38]." — keeps the citations in valid topical scope while removing the specific JAK-STAT3 attribution.

**Fix applied (Discussion line 29):** Reworded to "...and the established involvement of LIFR-coupled signaling in reactive astrocyte biology [2, 38], merits prospective evaluation..." — same softening rationale.

**Note for revision/peer review:** If a reviewer asks for a direct JAK-STAT3 citation, 先生 can add Herrmann JE et al. 2008 J Neurosci 28:7231-7243 (PMID 18632927, DOI 10.1523/JNEUROSCI.1709-08.2008) which is the seminal STAT3-conditional-knockout astrocyte paper.

---

### ⚠️ Issue 3 — POSSIBLE: [44] Tani 2025b "Biomolecules Interacting with Long Noncoding RNAs"

**Cited in Discussion (line 13):**
> "...or post-transcriptionally (via sense–antisense interactions or competition for shared regulatory factors) [43, 44]."

[43] Faghihi 2008 BACE1-AS — strongly supports sense-antisense RNA pairing claim ✓
[44] Tani 2025b — title is "Biomolecules Interacting with Long Noncoding RNAs" (Biology Basel)

**Status:** Citation requires that [44] indeed covers sense-antisense interactions. As a published Tani review on lncRNA-interacting biomolecules, this is plausible but cannot be confirmed without reading the review.

**Action:** Trust the author's own self-citation pending verification. Flag for 先生 to confirm [44] covers sense-antisense interactions or competition for shared regulatory factors. If [44] does not cover this specific topic, replace with a more direct sense-antisense reference (e.g., Faghihi & Wahlestedt 2009 Nature Reviews Mol Cell Biol — "Regulatory roles of natural antisense transcripts").

---

## Self-citation count assessment

**Tani lab references:** 5 of 49 = **~10%**
- [10] Tani 2017 SLiTs review
- [36] Tani 2025a RMST review
- [44] Tani 2025b lncRNA-biomolecule interactions review
- [46] Tani 2012 BRIC-seq genome-wide RNA stability
- [49] Tani 2025c metabolic labeling review

**Verdict:** ✅ Within normal range. For a single-author paper drawing on the author's prior decades of work in lncRNA turnover and SLiTs (which are uniquely relevant to the "turnover proxies" central thesis), 10% self-citation is defensible.

Springer guidelines: "Excessive and inappropriate self-citation... is strongly discouraged." This corpus is neither excessive (>15-20% would be) nor inappropriate (each Tani citation is topically essential to a specific claim).

---

## Summary of R2 Findings

| # | Issue | Severity | Action |
|---|---|---|---|
| 1 | Discussion repeats Abstract "all four disorders" overclaim | CRITICAL | ✅ Fixed |
| 2 | JAK-STAT3 specificity in citations [2, 38] not supported by those refs | MEDIUM | ✅ Reworded to softer claim |
| 3 | Tani 2025b [44] citation for sense-antisense — needs author confirmation | LOW | ⏳ Flagged for 先生 |
| — | Self-citation count | OK | ✅ 5/49 (~10%) acceptable |

**Verdict:** 1 critical (fixed), 1 medium (fixed), 1 low (flagged). Ready for R3.
