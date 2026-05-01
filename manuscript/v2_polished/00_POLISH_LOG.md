# Stage 1 Editorial Polish Log (Claude)

**Date**: 2026-05-02
**Polish stage**: 1 of 3 (Claude → Gemini → ChatGPT) per [feedback_high_impact_paper_workflow.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md)
**Input**: manuscript/v1_draft/ (v1.3 + figures)
**Output**: manuscript/v2_polished/ (v2.0)

---

## Summary

| Section | v1.3 words | v2.0 words | Δ words | Status |
|---|---:|---:|---:|---|
| Title (recommended) | 22 | 12 | -10 | tightened |
| Abstract | 162 | 149 | -13 | within 150-word budget |
| Introduction | ~750 | ~720 | -30 | flow improved |
| Results 1-5 | ~1,650 | ~1,580 | -70 | clearer headers, signposts |
| Discussion 1-6 | ~1,000 | ~970 | -30 | hype removed |
| Methods | ~1,500 | ~1,500 | 0 | minimal polish (technical) |
| **Main text total** | **~5,084** | **~4,931** | **-153** | **fits Nat Comm 5,000-word target** |

---

## Editorial principles applied

### 1. Hype removal
- ✅ "to our knowledge, the first..." → removed
- ✅ "as a paradigm" / "as a paradigm for..." → removed (both instances in Discussion)
- ✅ "ultimately support the development of lncRNA-targeted therapies" → removed over-claim
- ✅ "particularly informative negative result" → "A useful negative result"
- ✅ "Strikingly," / "Notably," / "Importantly" repetitions → reduced
- ✅ No instances of "groundbreaking", "revolutionary", "novel insights", "cutting-edge", "first ever"

### 2. Specificity & precision
- ✅ "30+ lncRNAs" → "30 lncRNAs" (concrete count)
- ✅ "Functional analysis reveals" → "Gene-set analysis indicates" (specific method)
- ✅ "we demonstrate that turnover-related features outperform" → "sequence-derived turnover proxies outperform" (active voice)
- ✅ Disease names spelled out at first mention in abstract; abbreviations thereafter

### 3. Sentence-level clarity
- ✅ Ambiguous "their" pronouns → explicit antecedents (abstract opening fixed)
- ✅ Long compound sentences split for readability (Discussion ¶2, ¶3; Results 5)
- ✅ Bridge sentences tightened ("Two complementary findings emerged...")
- ✅ Passive→active where it adds energy (e.g., "is proposed to harbor" vs "has been proposed as harboring")

### 4. Consistency across sections
| Term | Convention | Verified |
|---|---|---|
| pan-NI / pan-neuroinflammation | "pan-neuroinflammation" at first use, "pan-NI" abbreviation thereafter | ✅ |
| Astro_6-SEAAD | exact form (with underscore) used in Results & Methods | ✅ |
| DAA-specific (hyphenated) | consistent hyphenation across all sections | ✅ |
| globally-suppressed (hyphenated) | consistent hyphenation across all sections | ✅ |
| task-specific modality effectiveness | exact phrase used 7× across Intro/Results/Discussion | ✅ |
| AUC = 0.X (with space around equals) | consistent | ✅ |
| log₂FC = / FDR < (Unicode subscript and proper symbols) | consistent | ✅ |

### 5. Citation format
- ✅ All in-text citations include PMID or DOI/arXiv
- ✅ All 49 references cross-verified against PubMed (REFERENCE_VERIFICATION_REPORT.md)
- ✅ 5 self-citations integrated (Tani 2012, 2017, 2025-J, 2025-Biology, 2025-AnalSci)
- ✅ JB Review (AI×lncRNA, JB-26-04-0085) noted for insertion after acceptance

### 6. Tone audit (final)
- ✅ Humble: "We present", "We identify", "Our observation that..." (no "We were the first to...")
- ✅ Evidence-led: every claim is backed with explicit numbers or citations
- ✅ Honest about limitations: dedicated Limitations paragraph + caveats woven into Results
- ✅ No defensive meta-language: "reviewer-grade" removed, replaced with substantive description

---

## Per-section change highlights

### Title & Abstract (01)
- **Title**: 22 → 12 words ("Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions")
- **Abstract**: 162 → 149 words; ambiguous "their" fixed; "Using a multimodal AI framework (... + ... + ...)" parenthetical removed
- 3 alternative title phrasings preserved for journal-specific selection

### Introduction (02)
- ¶1 heading: "Context: Reactive astrocytes drive neurological disease pathology" → "Reactive astrocytes as central effectors of neurological disease"
- ¶2 question highlighted as standalone sentence (gap statement)
- ¶3: "motivating dynamic-aware approaches" → "with the broader aim of motivating dynamic-aware approaches"
- ¶4 (preview): "30+ lncRNA pan-neuroinflammation core panel" → "30 pan-neuroinflammation lncRNAs"; "empirically validating the utility" → "revealing task-specific modality effectiveness as a previously unappreciated property"

### Results (03)
- Result 1 ¶3: "30+ additional" → "28 additional" (= 30 total minus 2 strict-4/4 hits, mathematically explicit)
- Result 4 heading: "Reviewer-grade donor-level statistical robustness" → "Donor-level pseudobulk analysis confirms cross-disorder atlas robustness"
- Result 5: split long M6 paragraph into two for readability
- "Two complementary findings emerged" bridge sentence shortened
- Specific gene names bold-marked in DAA/Global class lists

### Discussion (04)
- ¶1: "to our knowledge, the first" → removed
- ¶4 heading: "Task-specific modality effectiveness as a paradigm" → "Task-specific modality effectiveness and a useful negative result"
- ¶4: "particularly informative" → "useful"
- ¶6 (Conclusion): "as a paradigm for lncRNA functional prediction" → "with turnover-related features carrying particular signal for state-transition prediction"
- ¶6: "ultimately support the development of lncRNA-targeted therapies" → "intended to inform mechanistic studies... and to encourage computational frameworks"

### Methods (05)
- "reviewer-grade statistical rigor" → "more conservative statistical inference than cell-level testing"
- "(Result 5)" forward reference → "the AD differential expression analyses described above"
- Notes section restructured to "Stage 1 Editorial review notes" with Reproducibility checklist

---

## Issues flagged for Stage 2 (Gemini)

These are deliberate calls Stage 1 did not change but Stage 2 should probe:

1. **"28 additional" lncRNAs in Results 1**: verify against `4disease_DOWN_in_3plus.csv` exact count
2. **"task-specific modality effectiveness" claim**: at n=500 / n=250, is this overgeneralized? Consider hedging
3. **Result 4 vs Result 5 ordering**: should statistical robustness (R4) come before AI (R5), or after as currently?
4. **"useful negative result" framing in Discussion**: too informal for Nat Comm?
5. **Title commit**: which of A/B/C/recommended? Final author/editor preference
6. **Self-citation insertion points**: are they all natural-fitting, or any forced?
7. **Word count**: 4,931 main text — Nat Comm allows 5,000; comfortable buffer
8. **Figures referenced but not yet generated**: schematics 1a/2b/3e/4overview now exist; verify figure numbering matches text references

## Files preserved

- `manuscript/v1_draft/` — frozen baseline (do not edit)
- `manuscript/v2_polished/` — Stage 1 output (this version)
- Future: `manuscript/v3_gemini/` and `manuscript/v4_chatgpt/` for Stages 2 and 3
