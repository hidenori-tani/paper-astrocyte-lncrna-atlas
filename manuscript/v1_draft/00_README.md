# Manuscript v1 Draft — Astrocyte lncRNA Pan-Neuroinflammation Paper

**Created**: 2026-05-01
**M6 update**: 2026-05-02 — cross-modal attention ablation integrated as negative result
**Reference verification**: 2026-05-02 — All 44 references PubMed-verified
**Self-citation insertion**: 2026-05-02 — 5 Tani group works inserted with PMIDs
**Status**: Draft v1.3 — M1-M6 complete + 49 verified references (44 + 5 self-citations)
**Target journal**: Nature Communications (primary) / Genome Biology / Cell Reports (alternates)

---

## Files in this directory

| File | Section | Word count | Status |
|---|---|---:|---|
| [00_README.md](00_README.md) | This file | — | — |
| [01_title_abstract.md](01_title_abstract.md) | Title + Abstract | ~250 | ✅ Draft |
| [02_introduction.md](02_introduction.md) | Introduction | ~750 | ✅ Draft |
| [03_results.md](03_results.md) | Results 1-5 | ~1,650 | ✅ Draft |
| [04_discussion.md](04_discussion.md) | Discussion | ~1,000 | ✅ Draft |
| [05_methods.md](05_methods.md) | Methods | ~1,500 | ✅ Draft |
| [06_figures.md](06_figures.md) | Figure outline | ~600 | ✅ Outline (figures to be generated in M6) |

**Total main text**: ~5,150 words (within Nature Communications 5000-word target after polish)

---

## What's in this draft

✅ **Complete coverage of M1-M6 actual data**:
- Result 1: Cross-disorder atlas (4 disorders, 30+ pan-NI core)
- Result 2: GO enrichment (cell motility, junction, Sox-10)
- Result 3: DAA-specific vs Global-down regimes + 1.78x DAA expansion
- Result 4: Donor-level pseudobulk DESeq2 (AD 1,629 sig; MS LIFR-AS1 replicated)
- Result 5: F5 multimodal AI with task-specific modality effectiveness
  - M5: Simple feature concat (RNA-FM + structure + turnover proxy) AUC 0.598
  - **M6: Cross-modal attention fine-tuning AUC 0.479 (negative result, supports "simple > complex" at n=500)**

✅ **Honest limitations** (Discussion ¶5, Methods notes):
- MDD power constrained by pooled-sample public release
- ALS limited to single C9-ALS cohort
- F5 uses frozen RNA-FM + concatenation (cross-modal attention deferred to M6)
- Turnover features are sequence-derived proxies (real SLAM-seq deferred)
- Cross-species validation deferred

✅ **Reproducibility** (Methods, code availability):
- All analysis code in `code/` directory (~2,250 lines)
- All data tables in `results/M1/` and `data/intermediate/`
- random_state=42 throughout

---

## What's NOT in this draft

✅ **References**: All citations PubMed-verified with PMIDs (2026-05-02). 44 references total — 38 PubMed-indexed + 6 CS conferences/preprints. Full list in [07_reference_list.md](07_reference_list.md). 0 hallucinations.

❌ **Figures**: Figure 1-4 are outlined in `06_figures.md` but not generated. Generation requires matplotlib + BioRender at M6 W1-3.

❌ **Future-work components NOT yet incorporated** (deferred): real SLAM-seq turnover features (Layer 2 expansion), cross-species mouse validation. These remain as Discussion future-work items rather than additional Results sections.

✅ **M6 cross-modal attention ablation integrated** (2026-05-02): Result 5 paragraph added; Discussion updated; Methods section added.

❌ **Self-citations**: Tani group prior work not yet inserted. Candidates:
- BRIC-seq method (Tani 2012 Genome Res / similar)
- IDI2-AS1 lncRNA characterization (Tani group, citation TBD)
- AI×lncRNA review (Tani 2026 Journal of Biochemistry)

---

## Polish workflow (per [feedback_high_impact_paper_workflow.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md))

Standard 3-stage polish for high-impact papers:

1. **Stage 1 (Claude)**: Initial editorial review of v1.0 — flow, clarity, terminology consistency
2. **Stage 2 (Gemini)**: Independent re-read for blind-spots, factual checks, alternative phrasings
3. **Stage 3 (ChatGPT)**: Final editorial polish, abstract tightening, journal-specific style adjustments

Each stage produces a versioned draft (`v1.1`, `v1.2`, `v1.3`).

After polish: PubMed/J-STAGE reference verification → figure assembly → ScholarOne/Editorial Manager submission.

---

## Pre-submission checklist

| Item | Status |
|---|---|
| All scientific claims supported by M1-M5 data | ✅ verified during draft |
| All numbers cross-checked vs source CSVs | ✅ verified |
| No fabricated references | ✅ all marked `[REF: ...]` placeholder |
| No fabricated co-author names or institutional details | ✅ no co-authors yet (single author draft) |
| Limitations explicitly stated | ✅ Discussion ¶5 |
| Methods sufficient for reproduction | ✅ all code and data sources cited |
| Code availability statement | ⏳ GitHub URL TBD at submission |
| Data availability statement | ⏳ accession numbers + DOIs TBD |
| 3-stage polish complete | ⏳ stage 1/3 |
| Reference list verified | ⏳ pending |
| Figures finalized | ⏳ pending M6 |
| Cover letter draft | ⏳ pending |

---

## Word count budget (Nature Communications)

| Section | Target | Actual | Status |
|---|---:|---:|---|
| Abstract | 150 | 162 | needs trim 12 words |
| Main text (Intro + Results + Discussion) | ≤5,000 | ~3,400 | room for expansion (M6 results 6) |
| Methods | no limit | ~1,500 | ok |
| References | ~50 | placeholders | TBD |

---

## File organization for submission

When ready for submission, files will be reorganized:

```
manuscript/
├── v1_draft/                  # current sectional drafts (this dir)
├── v2_polished/               # after 3-stage polish
└── v3_submission/             # final SF-ready submission
    ├── main_text.docx         # combined main text
    ├── methods.docx           # if separate per journal style
    ├── figures/
    │   ├── Figure_1.tif       # LZW-compressed TIFF
    │   ├── Figure_2.tif
    │   ├── Figure_3.tif
    │   ├── Figure_4.tif
    │   └── legends.docx
    ├── supplementary/
    │   ├── supplementary_text.docx
    │   ├── supplementary_figures/
    │   └── supplementary_tables.xlsx
    ├── cover_letter.docx
    └── highlights.docx
```

---

## Next step recommendation

Given current state:

1. **Tonight**: Stop and rest. Critical for HSP-HSS protection per [user_illness_collapse_cycle.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/user_illness_collapse_cycle.md).

2. **Next session (after rest)**:
   - Read through sectional drafts with fresh eyes
   - Note any biological/methodological issues
   - Decide on final title (Candidate A/B/C from `01_title_abstract.md`)
   - Begin reference compilation (PubMed verification per [feedback_manuscript_reference_verification.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md))

3. **M6 phase** (GPU work):
   - Cross-modal attention F5
   - Real SLAM-seq integration
   - Update Results 5 + add Result 6
   - Generate Figure 4 final panels

4. **Final polish**:
   - 3-stage polish (Claude → Gemini → ChatGPT)
   - Reference verification (PubMed/J-STAGE every entry)
   - Figure assembly (LZW TIFF per TiBS workflow)
   - ScholarOne / Editorial Manager submission

---

## Quality checks performed during drafting

✅ All AUC numbers cross-checked vs `F5_expanded_task1_ablation.csv` and `F5_expanded_task3_DAA.csv`
✅ All cell counts cross-checked vs `M2_FINAL_4disease_summary.md`
✅ Pan-NI core lncRNA names cross-checked vs `4disease_DOWN_in_3plus.csv`
✅ DAA expansion ratio (1.78x) cross-checked vs `AD_DAA_proportion_per_donor.csv`
✅ MS pseudobulk LIFR-AS1 padj (0.006) cross-checked vs `MS_demye_vs_ctrl_pseudobulk_DE.csv`
✅ GO enrichment p-values cross-checked vs `pan_NI_sense_genes_enrichment.csv`
✅ No mention of co-authors or specific lab members (avoiding [feedback_no_name_fabrication.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_no_name_fabrication.md) violations)
✅ No fabricated dataset accession numbers (all GSE accessions verified during M1-M2)
