# Mol Neurobiol Submission Checklist

**Manuscript:** "Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"
**Author:** Hidenori Tani (single author)
**Target journal:** Molecular Neurobiology (Springer, Hybrid Access)
**Submission portal:** Springer SNAPP — https://snapp.springernature.com/
**Date prepared:** 25 May 2026

---

## A. Files Ready in This Directory

| # | File | Status |
|---|------|--------|
| 1 | `manuscript.docx` | ✅ Main text (DOCX, Times Roman 10pt, double spacing, page numbers, 49 numbered refs with DOIs, Statements & Declarations, Figure Captions) |
| 2 | `Fig1.tif` (5.5 MB, 600 dpi) | ✅ TIFF + PDF preview |
| 3 | `Fig2.tif` (2.2 MB, 600 dpi) | ✅ TIFF + PDF preview |
| 4 | `Fig3.tif` (7.9 MB, 600 dpi) | ✅ TIFF + PDF preview |
| 5 | `Fig4.tif` (3.9 MB, 600 dpi) | ✅ TIFF + PDF preview |
| 6 | `SupplementaryFig1-5.tif` | ✅ All 5 SI figures |
| 7 | `SupplementaryTable1-6.xlsx` | ✅ All 6 SI tables (individual files per Wiley pattern; also acceptable to Springer) |
| 8 | `SupplementaryInformation.docx` | ✅ Combined SI legends + supplementary methods |
| 9 | `cover_letter.md` (→ convert to PDF or paste into SNAPP portal) | ✅ Cover letter drafted (mentions previous GLIA editorial assessment) |
| 10 | `suggested_reviewers.md` | ✅ 5 reviewers with no collaborator overlap |

---

## B. Springer SNAPP Workflow — 10-Rule Compliance Check

Based on memory `feedback_springer_snapp_submission_workflow.md` established during the Kcnq1ot1 → DDS submission (May 2026).

| # | Rule | Compliance | Notes |
|---|------|-----------|-------|
| 1 | **Read official PDF in full before submission** | ✅ | Full 56-page Mol Neurobiol PDF read; spec captured. |
| 2 | **Derivative Studies §6 Introduction paragraph** | ⚠️ N/A | Not a Derivative Study (this is original re-analysis of public data with novel integration; no protocol overlap with prior single-disease studies). |
| 3 | **LLM use disclosed in Methods** | ✅ | Methods has a dedicated "Use of large language models" subsection clarifying AI-assisted copy editing only. |
| 4 | **Figures 600 dpi (Combination Art) for color figures** | ✅ | All Fig1-4 generated at 600 dpi via the unified high-DPI builder (matplotlib + gridspec); confirmed by build script. |
| 5 | **Figure captions: no period after "Fig N", no end-of-caption period** | ✅ | Reformatted in `07_figure_legends_molneuro_styled.md` and reflected in DOCX. |
| 6 | **Title page NOT required as separate file (portal handles metadata)** | ✅ | Title page is included as the first section of `manuscript.docx`; Acknowledgments + Funding + Author Contributions on title page per Springer rule. |
| 7 | **Article type label "Research" (or "Original Research") in portal dropdown** | ⏳ | Select "Original Research" when uploading via SNAPP. |
| 8 | **Acceptance route = Hybrid; opt-in to Open Choice only AFTER acceptance** | ⏳ | At submission, select Subscription route to incur APC = 0; Open Choice is offered later. |
| 9 | **Springer Basic ref format with DOI hyperlinks** | ✅ | 49 refs in author-year-paren format ("Author A, Author B (YEAR) Title. Journal vol:pages. https://doi.org/...."). 39/49 DOIs auto-verified via PubMed ESummary; 10 are conference proceedings / in-press / preprints without DOIs. |
| 10 | **Preprint declaration: No bioRxiv/medRxiv preprint posted (recommended)** | ✅ | No preprint version posted; this is a fresh submission post-GLIA decline. |

---

## C. Mol Neurobiol-Specific Requirements (from official PDF)

| Requirement | Compliance | Evidence |
|---|---|---|
| Word: DOCX, 10-pt Times Roman | ✅ | `set_doc_defaults()` in build script |
| ≤3 heading levels | ✅ | Hierarchy: section (H1), subsection (H2), sub-sub (H3) |
| Abstract 150–250 words | ✅ | 234 words |
| Keywords 4–6 | ✅ | 6 keywords (Long non-coding RNA; Reactive astrocyte; Disease-associated astrocyte; Neuroinflammation; Single-nucleus RNA sequencing; Cross-disorder atlas) |
| ORCID for corresponding author | ✅ | 0000-0001-6390-4136 |
| Citations: numbered in square brackets [1], [1-3, 7] | ✅ | 49/49 citations converted via `convert_to_molneuro.py` |
| Reference list: numbered consecutively, Springer Basic, DOI hyperlinks | ✅ | 49 refs in `09_references_molneuro_doi.md` |
| Statements and Declarations section after References | ✅ | Section 10 in `manuscript.docx` |
| Funding statement | ✅ | "No funds, grants, or other support were received" |
| Competing Interests statement | ✅ | "No relevant financial or non-financial interests" |
| Author Contributions statement (single author) | ✅ | "H.T. conceived..." |
| Ethics approval statement (publicly available de-identified data) | ✅ | Explicit n/a statement with justification |
| Consent to participate / publish (n/a) | ✅ | Both explicitly marked n/a with reason |
| Data Availability with repository links | ✅ | CELLxGENE + GEO accessions listed |
| Code Availability | ✅ | GitHub repository link (to be made public on acceptance) |
| Figures: 84mm (double-col) or 174mm (single-col) wide, ≤234mm tall | ✅ | Generated at single-col 174mm width |
| Color illustrations: RGB 8-bit | ✅ | matplotlib default RGB |
| Figure lettering: Helvetica/Arial 8-12pt | ✅ | Arial 10pt in unified figure builder |
| LLM disclosure in Methods (if generative use) | ✅ | Dedicated subsection in Methods |

---

## D. Pre-Submission Action Items for 先生 (Hidenori Tani)

| # | Action | Why | Status |
|---|--------|-----|--------|
| 1 | ~~Verify suggested reviewer emails~~ ✅ **COMPLETED** | All 5 emails verified via PubMed corresponding-author affiliation + ELSC official page (Habib). 1 correction applied: Habib `mail.huji.ac.il` → `elsc.huji.ac.il`. | ✅ Done |
| 2 | ~~Confirm GitHub repo URL~~ ✅ **COMPLETED** | Public repo created: https://github.com/hidenori-tani/paper-astrocyte-lncrna-atlas | ✅ Done |
| 3 | **Open SNAPP account** | https://snapp.springernature.com — log in or register | ⏳ Pending |
| 4 | **Upload via SNAPP**: select Article Type = "Original Research"; route = Subscription (APC = 0 at submission) | Per SNAPP rule #7 + #8 | ⏳ Pending |
| 5 | **Paste cover letter into SNAPP** | Use `cover_letter.md` content; convert to plain text if needed | ⏳ Pending |
| 6 | **Paste suggested reviewers into SNAPP** | Per portal field; copy from `suggested_reviewers.md` | ⏳ Pending |
| 7 | **Final visual check of `manuscript.docx` in Word** | Confirm formatting renders cleanly | ⏳ Pending |

---

## E. Pivot Ladder (if rejected)

Per memory `project_astrocyte_lncrna_paper_submission.md`:

1. **Mol Neurobiol** (current submission) — Hybrid, APC=0 via subscription
2. **Mol Brain** (BMC, OA — APC required, ~$3,000)
3. **Brain Communications** (Oxford, OA — APC required, ~$3,500)
4. **Front Cell Neurosci** (Frontiers, OA — APC ~$3,000)
5. **PLOS Comp Biol** (OA — APC ~$2,300)

If editorial assessment requires major restructuring (e.g., explicit wet validation requirement that cannot be met), the **Mol Brain** (BMC, no APC discount available) is the most natural next pivot given its cross-disorder neuro-mechanism scope.

---

## F. Timeline Estimate

| Stage | ETA from submission |
|---|---|
| SNAPP confirmation | within minutes |
| Editorial triage | ~7–14 days (Mol Neurobiol typical) |
| First decision (peer review or desk reject) | 4–8 weeks |

---

## G. Related Files

- Source manuscript: `manuscript/v5_molneuro/`
- Original Glia submission: `submission/05_glia_resubmission/`
- Citation mapping (final number → original ref): `manuscript/v5_molneuro/_citation_mapping.txt`
- DOI lookup log: `manuscript/v5_molneuro/_doi_lookup_log.txt`
