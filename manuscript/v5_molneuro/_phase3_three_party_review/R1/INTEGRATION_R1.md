# Phase 3 Round 1 — Three-Party Review Integration

**Reviewers:** ChatGPT (GPT-4o) · Gemini (2.5 Pro) · Claude (Opus 4.7)
**Date:** 2026-05-25

---

## Consolidated findings matrix

| # | Finding | ChatGPT | Gemini | Claude | Verdict | Action |
|---|---------|:-:|:-:|:-:|--------|--------|
| 1 | "30 across all four" residual confusion | ✓ (abstract puffery) | — | — | ALREADY FIXED in Phase 2 R1; verified clean in v5 | No action |
| 2 | "Unifying molecular interpretation" → "hypothesis" softening | ✓ | ✓ (causal vs correlational) | ✓ (extrapolation) | **APPLY** | Reword Abstract + Discussion |
| 3 | RMST-SOX2 extrapolation overreach (neurogenesis → adult astrocyte) | — | ✓ | ✓ | **APPLY** | Reword Discussion §2 |
| 4 | NEAT1 source is preprint — should be flagged | — | ✓ | — | **APPLY** | Add "(preprint)" tag to Introduction citation [12] |
| 5 | MS dataset GSE277430 inaccessibility | — | ✓ **(HALLUCINATION)** | — | REJECT | GSE277430 IS PUBLIC (verified via NCBI GEO API; public since 2025-07-31; PubMed 41006208). No action. |
| 6 | JAK-STAT3 citation needs to also cite Liddelow [2] | — | ✓ | — | ALREADY FIXED in Phase 2 R2 (now cites [2, 38] and reworded to softer claim) | No action |
| 7 | Add 2024-2026 missing refs (Wu H19/MS PMID 38389146; Zhang p21/ferroptosis PMID 38278772) | — | ✓ | — | **VERIFY then APPLY** if PMIDs valid; otherwise reject |
| 8 | DAA framework: Astro_6-SEAAD is AD-specific, not validated across 4 diseases | — | ✓ | — | **APPLY** | Add clarifying sentence to Discussion §2 |
| 9 | Modest AUC 0.64 needs benchmark context | ✓ | — | — | **APPLY** | Add 1 sentence to Discussion §3 |
| 10 | "Translational follow-up" in Abstract over-promises | — | — | ✓ | **APPLY** | Soften to "biomarker investigation" |
| 11 | Discussion §1 duplicates Results | — | — | ✓ | **APPLY** | Compress §1 to 2 sentences |
| 12 | Result 1 — open with headline "30 lncRNAs" before 2/4 vs ≥3/4 split | — | — | ✓ | **APPLY** | Re-order sentences |
| 13 | "Task-specific modality effectiveness" framing buried in Result 5 | — | — | ✓ | OPTIONAL | Defer to R2 polish |
| 14 | Introduction §3 dense (188 words) | — | — | ✓ | OPTIONAL | Defer; not a reviewer blocker |
| 15 | Figure caption clarity (Figure 1, 4) — claims not fully supported | ✓ | — | — | Re-examine | Verify after PMID checks |
| 16 | Mechanistic claims overreach in Discussion | ✓ | ✓ | — | **APPLY** (overlaps with #2/#3) | Captured |

---

## Actions to apply this round

### A. Soften "unifying molecular interpretation" → "unifying hypothesis"

**Abstract (current):**
> "...providing a unifying molecular interpretation of homeostatic process retraction in reactive astrocytes."

**→ Revised:**
> "...suggesting that the retraction of homeostatic processes in reactive astrocytes may be driven in part by the coordinated loss of these antisense and divergent lncRNAs."

### B. RMST-SOX2 extrapolation explicit

**Discussion §2 (current):**
> "modulation of RMST or its SOX2 interaction in astrocytes represents a testable hypothesis for blunting DAA conversion."

**→ Revised:**
> "While the RMST-SOX2 interaction was originally characterized in midbrain neurogenesis [35], we hypothesize that this regulatory module may be re-purposed in adult reactive astrocytes to control state transitions; testing this hypothesis is a priority for future work."

### C. NEAT1 preprint tag

**Introduction (current):**
> "...NEAT1 in reactive astrocyte memory deficits [12]..."

**→ Revised:**
> "...NEAT1 in reactive astrocyte reactivity and memory deficits in a mouse model of Alzheimer's disease (preprint [12])..."

### D. DAA framework clarification

**Discussion §2 — add:**
> "It should be noted that the DAA-specific class was operationally defined within the SEA-AD AD cohort, where the Astro_6-SEAAD supertype provides a validated DAA reference [7, 19]. Whether this exact molecular signature also marks a DAA-equivalent state in ALS, MS, or MDD remains to be tested with cohort-matched taxonomies."

### E. Modest-AUC benchmark context

**Discussion §3 — add:**
> "The Task 3 AUC of 0.64 from turnover proxies alone—while modest in absolute terms—is comparable to, and in some cases exceeds, performance metrics reported by recent sequence-based lncRNA functional predictors on small (n ≲ 500) labeled astrocyte panels [47, 48], and notably arises from only two features (GC content and log-length) rather than 640-dimensional pretrained embeddings."

### F. Abstract translational claim softening

**Abstract last sentence (current):**
> "...and provides a prioritized resource for mechanistic and translational follow-up."

**→ Revised:**
> "...and provides a prioritized resource for mechanistic dissection and biomarker investigation."

### G. Discussion §1 compression (5 sentences → 2)

Defer to Round 3 (polish-level edit). Capturing here for later.

### H. Result 1 sentence reorder (headline first)

**Result 1 paragraph 3 (current opening):**
> "Cross-disorder integration identified a concordant pan-neuroinflammation core. Two lncRNAs—ARHGAP5-AS1 and LIFR-AS1—were significantly down-regulated across all four disorders..."

**→ Revised opening:**
> "Cross-disorder integration identified a 30-lncRNA pan-neuroinflammation core (Figure 1d, Supplementary Table 2). Of these, two—ARHGAP5-AS1 and LIFR-AS1—were significantly down-regulated across all four disorders (FDR < 0.05 and |log₂FC| > 0.25 in each), while the remaining 28 were concordantly down-regulated in three of four disorders..."

### I. 2024-2026 reference additions (Wu, Zhang)

**Action:** Verify PMIDs first via PubMed ESummary, then add to Discussion §1 if confirmed.

---

## Items NOT applied this round (rejected / deferred)

- **#5 GSE277430 inaccessibility (Gemini)** — REJECTED. Verified via direct NCBI GEO API call: GSE277430 is public since 2025-07-31 (PubMed 41006208). Gemini hallucinated the inaccessibility claim. Documented in `_hallucination_log.md`.
- **#13, #14** — Deferred to R3 (final polish).

---

## Summary

- ChatGPT (575 w): identified 5 issues, ~3 align with prior Phase 2 fixes, 2 fresh (AUC justification, mechanistic overreach phrasing)
- Gemini (1842 w): identified 8 issues; 1 hallucination (GSE277430), 2 already fixed (JAK-STAT3), 5 fresh and valuable (NEAT1 preprint, DAA misuse, RMST extrapolation, 2 missing refs)
- Claude (independent): identified 7 issues, mostly structural emphasis and sentence-level

**Applied this round:** A, B, C, D, E, F, H (7 substantive revisions). Deferred to R3: G, I.
