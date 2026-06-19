# Phase 2 Round 3 — Claude Internal Cross-Reference Consistency Check

**Scope:** Figure / Supplementary Figure / Supplementary Table references in body text vs actual figure captions / SI inventory.
**Date:** 2026-05-25

---

## Source-of-truth inventory

### Main figures (from `07_figure_legends_molneuro_styled.md`)

- **Fig. 1** Cross-disorder atlas — panels (a)(b)(c)(d)(e)
- **Fig. 2** Pan-NI lncRNAs partner with motility regulators — panels (a)(b)(c)
- **Fig. 3** Two molecular regimes — panels (a)(b)(c)(d)
- **Fig. 4** F5 multimodal framework — panels (a)(b)(c)(d) ← **only 4 panels, NOT 5**

### Supplementary files (from `build_supplementary_legends.py`)

- **SF1** Cohort and lncRNA testing summary — panels (a)(b)(c)
- **SF2** Pan-NI core log2 FC heatmap
- **SF3** Donor-level DAA proportions box plot
- **SF4** Pseudobulk DESeq2 volcano plots — panels (a)(b)
- **SF5** F5 feature importance — panels (a)(b)
- **ST1** Cohort summary
- **ST2** Pan-NI core panel
- **ST3** Antisense/divergent locus structure
- **ST4** g:Profiler enrichment
- **ST5** F5 ablation results
- **ST6** Top 50 feature importance

---

## ⚠️ Issue 1 — CRITICAL: Figure 4 panel mismatch (FIXED)

**Original body text:**
- Line 44: "ablation revealed two complementary findings (Figure 4c, d; Supplementary Table 5)"
- Line 50: "task-specific modality effectiveness... (Figure 4d)"
- Line 52: "below the simple feature-concatenation baseline (AUC = 0.598; **Figure 4e**)"

**Problem:** Figure 4 caption has only 4 panels (a/b/c/d). "Figure 4e" does not exist.

**Diagnosis:** The body text was authored expecting 5 panels (a-e), but the figure builder generated 4 panels. Without re-rendering the figure, the cleanest fix is to renumber body citations to match the existing 4-panel figure:
- The task-specific modality effectiveness summary belongs to caption panel (c) (the ablation panel covering both Task 1 and Task 3 AUCs).
- The deep-fusion comparison belongs to caption panel (d).

**Fix applied:**
- Line 44: "Figure 4c, d" → "Figure 4c" (both ablation findings are within panel c)
- Line 50: "Figure 4d" → "Figure 4c" (modality effectiveness summary)
- Line 52: "Figure 4e" → "Figure 4d" (deep-fusion comparison)

✅ Fixed.

---

## ⚠️ Issue 2 — IMPORTANT: 5 supplementary items not cited in body (PARTIALLY FIXED)

**Audit of body-text supplementary citations:**

| Item | Cited in body? | Where |
|---|---|---|
| SF1 | ❌ → ✅ FIXED | Now cited in Results line 5 |
| SF2 | ❌ → ✅ FIXED | Now cited in Results line 9 |
| SF3 | ❌ → ✅ FIXED | Now cited in Results line 23 |
| SF4 | ✅ | Results line 34 (4a and 4b) |
| SF5 | ❌ → ✅ FIXED | Now cited in Results line 46 |
| ST1 | ✅ | Methods line 5, Results line 5 |
| ST2 | ✅ | Results line 9 |
| ST3 | ✅ | Results line 11 |
| ST4 | ✅ | Results line 17 |
| ST5 | ✅ | Results line 44 |
| ST6 | ❌ → ✅ FIXED | Now cited in Results line 46 (with SF5) |

**All 5 missing citations now added.** Springer guideline "Figures should always be cited in text in consecutive numerical order" is satisfied; Supplementary Information items are also all cited per best practice.

---

## ⚠️ Issue 3 — MINOR: Figure 2 panels b and c

**Status:** Body text cites "Figure 2a" (Results line 17). Panels 2b and 2c are described in the caption but not explicitly cited.

**Springer guideline check:** "Figures should always be cited in text in consecutive numerical order. Figure parts should be denoted by lowercase letters (a, b, c, etc.)." This guideline does not strictly require each panel to be cited, only the figure as a whole.

**Action:** Acceptable as-is. No fix required. (Body text describes the host-gene set findings with adequate detail that maps to panel 2b implicitly.)

**Optional improvement:** Insert explicit citations like "...with the network of antisense-host gene partnerships visualised in Figure 2b" and "...a conceptual schematic of the proposed loss-of-function mechanism is shown in Figure 2c."

---

## ⚠️ Issue 4 — MINOR: Figure 3c citation collapsed with 3b

**Status:** Results line 23 cites "Figure 3b, c" in a single phrase. Both panels are subsequently discussed in the same paragraph.

**Action:** Acceptable. No fix required.

---

## Discussion section: figure references

The Discussion section makes **no** explicit "Figure N" citations (verified by grep). This is acceptable Mol Neurobiol practice (Discussion often refers back to Results in prose without re-citing figures).

---

## Summary of R3 Findings

| # | Issue | Severity | Action |
|---|---|---|---|
| 1 | Figure 4 panel a-e citation when figure has only a-d | CRITICAL | ✅ Fixed (renumbered 4c → 4c, 4d → 4c, 4e → 4d) |
| 2 | SF1, SF2, SF3, SF5, ST6 not cited in body | IMPORTANT | ✅ Fixed (5 citations added) |
| 3 | Figure 2b/2c not explicitly cited | MINOR | Acceptable |
| 4 | Figure 3b/3c collapsed citation | MINOR | Acceptable |

**Verdict:** 1 critical (fixed), 1 important (fixed), 2 minor (acceptable). Phase 2 complete. Ready for Phase 3 (3-party review).
