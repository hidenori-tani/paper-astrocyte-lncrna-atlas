# 00 INDEX — Glia (Wiley) submission package

**Target**: *Glia* (Wiley), Original Research Article
**Submission portal**: https://mc.manuscriptcentral.com/glia/
**Route**: subscription publishing (APC = 0)
**Date prepared**: 2026-05-19

---

## Contents

| File | Purpose |
|---|---|
| `00_INDEX.md` | This file — folder contents |
| `01_decision_memo_glia.md` | Pivot rationale: why Glia after Brain desk reject |
| `04_cover_letter_glia.md` | Cover letter source (addressed to Kettenmann/Ransom) |
| `05_reviewers_list_glia.md` | Suggested reviewers (8 reviewers across 3 tiers) |
| `SUBMISSION_GUIDE.md` | Step-by-step ScholarOne portal walkthrough |
| `manuscript.docx` | Final manuscript (built from `../../manuscript/v4_glia/`) |
| `cover_letter.docx` | Final cover letter |
| `graphical_abstract_text.md` | Graphical Abstract text — markdown source（参考用）|
| `graphical_abstract_text.docx` | Graphical Abstract text — **提出用 DOCX**（50 words / 433 chars）|
| `graphical_abstract.pdf` | **Graphical Abstract image — 提出用 PDF（ベクター）** |
| `graphical_abstract.png` | Graphical Abstract image — PNG プレビュー (1500×1500 px @ 300 dpi) |
| `graphical_abstract.tif` | Graphical Abstract image — TIFF/LZW ラスタフォールバック (1500×1500 px @ 300 dpi) |

---

## Source material

- **Manuscript source markdown**: `../../manuscript/v4_glia/`
  - `01_title_page.md` — Title, authors, Main Points (246 chars), keywords
  - `02_abstract_250w.md` — Abstract (234 words, single-paragraph informative)
  - `03_introduction.md` — Introduction (4 paragraphs)
  - `04_methods.md` — Methods (IMRaD)
  - `05_results.md` — Results (5 sections)
  - `06_discussion.md` — Discussion (incl. translational implications)
  - `07_figure_legends.md` — 4 main figure legends
  - `08_front_matter.md` — Acknowledgments, data availability, code availability, supplementary
  - `09_references_glia.md` — 49 references in Glia name-year format
  - `build_glia_docx.py` — DOCX assembler (Python; uses python-docx)
  - `build_graphical_abstract.py` — Graphical Abstract image generator (matplotlib + PIL)

- **Figures (reused from Brain submission)**:
  - `../03_brain_submission/Figure_1.tif` through `Figure_4.tif` (LZW TIFF, 300 dpi)
  - `../03_brain_submission/Figure_1.pdf` through `Figure_4.pdf` (PDF previews)

---

## Build / rebuild

```bash
cd /Users/tanihidenori/claude-work/research/paper-lncRNA-Brain
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3 manuscript/v4_glia/build_glia_docx.py
```

Outputs `manuscript.docx` and `cover_letter.docx` into this folder.

---

## Format compliance summary

| Spec | Required | Actual |
|---|---|---|
| Title length | <40 words | ~17 ✅ |
| Main Points | 2–3 bullets, ≤250 chars | 3 bullets, 246 chars ✅ |
| Abstract | ≤250 words, informative | 234 words ✅ |
| Body structure | IMRaD | ✅ |
| Reference style | Name-year (Harvard) | ✅ (49 refs) |
| Data availability | required | ✅ |
| First-person plural | avoid for single author | 0 instances of "we"/"our"/"us" ✅ |
| Single-author voice | first-person singular or passive | passive throughout ✅ |

---

## Status

✅ **Submission-ready** — manuscript.docx, cover_letter.docx, and reviewer list complete. Awaiting先生's manual upload via ScholarOne portal.
