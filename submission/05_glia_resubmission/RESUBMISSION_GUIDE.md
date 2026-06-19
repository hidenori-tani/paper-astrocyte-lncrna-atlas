# Glia (Wiley) — Resubmission Guide (2026-05-20)

**Manuscript**: Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder
**Submission ID**: `a03a5548-dbb4-45ae-b854-64dbd32d924c`
**Portal**: https://mc.manuscriptcentral.com/glia/  → **Manuscript Details** page (Draft returned)
**Date prepared**: 2026-05-20

---

## 1. Editorial request to address

> "Kindly provide each figures and tables (including supplementary tables and figures (if provided)) as separate files and if the figure is in line art then kindly provide in .PNG/.JPEG format and if the figure is a system output image then kindly provide it in .TIFF format."

**Interpretation**: every figure and every table must be uploaded as an individual file. The initial submission did not include separate supplementary files; the assembled XLSX, TIFF/PNG and DOCX files below complete the package.

---

## 2. Files in this folder (upload these)

### Main manuscript files (already accepted previously — re-upload if portal requires)

| File | Purpose |
|---|---|
| `../04_glia_submission/manuscript.docx` | Main manuscript (unchanged from prior submission) |
| `../04_glia_submission/cover_letter.docx` | Cover letter (unchanged) |
| `../04_glia_submission/graphical_abstract.pdf` | Graphical Abstract image (vector, primary) |
| `../04_glia_submission/graphical_abstract.tif` | Graphical Abstract image (TIFF/LZW fallback) |
| `../04_glia_submission/graphical_abstract.png` | Graphical Abstract image (PNG preview) |
| `../04_glia_submission/graphical_abstract_text.docx` | Graphical Abstract text (50 words) |

### Main figures (TIFF, 300 dpi, LZW)

| File | Format | Notes |
|---|---|---|
| `Figure_1.tif` | TIFF (LZW) | Cross-disorder atlas — heatmap + forest plot |
| `Figure_2.tif` | TIFF (LZW) | Functional enrichment + host-gene network |
| `Figure_3.tif` | TIFF (LZW) | DAA-specific vs globally-suppressed regimes |
| `Figure_4.tif` | TIFF (LZW) | F5 multimodal framework + ablation |
| `Figure_1.pdf` through `Figure_4.pdf` | PDF | Vector previews retained as auxiliary previews |

All four figures contain heatmaps, volcano plots, forest plots and other matplotlib-rendered system outputs, so TIFF is the appropriate format per Wiley's instruction.

### Supplementary Figures (TIFF + PNG, 300 dpi)

| File | Description |
|---|---|
| `Supplementary_Figure_1.tif` / `.png` | Cohort and QC summary across the four disorders |
| `Supplementary_Figure_2.tif` / `.png` | Pan-NI core lncRNA log2FC heatmap (full panel × 4 disorders) |
| `Supplementary_Figure_3.tif` / `.png` | Donor-level DAA proportion distribution (SEA-AD) |
| `Supplementary_Figure_4.tif` / `.png` | AD and MS donor-level pseudobulk DESeq2 volcano plots (cited in main text) |
| `Supplementary_Figure_5.tif` / `.png` | F5 feature importance and per-modality contribution (Task 1) |

### Supplementary Tables (XLSX, multi-sheet)

| File | Sheets |
|---|---|
| `Supplementary_Tables.xlsx` | ST1 Dataset summary · ST2 Pan-NI core panel · ST3 Locus structure · ST4 g:Profiler enrichment · ST5 F5 ablation · ST6 Top 50 features |

### Supplementary Information (DOCX)

| File | Contents |
|---|---|
| `Supplementary_Information.docx` | All Supplementary Figure 1–5 and Supplementary Table 1–6 legends |

### Build scripts (kept for provenance, not uploaded)

- `build_supplementary_tables.py` — generates `Supplementary_Tables.xlsx`
- `build_supplementary_figures.py` — generates Supplementary Figures 1–5
- `build_supplementary_legends.py` — generates `Supplementary_Information.docx`

---

## 3. ScholarOne upload sequence (Manuscript Details page)

For each item below, use **Add File** → choose file → set **File Designation** as listed:

| File | File Designation | Form |
|---|---|---|
| `Figure_1.tif` | Figure 1 (Main) | TIFF, LZW |
| `Figure_2.tif` | Figure 2 (Main) | TIFF, LZW |
| `Figure_3.tif` | Figure 3 (Main) | TIFF, LZW |
| `Figure_4.tif` | Figure 4 (Main) | TIFF, LZW |
| `Supplementary_Figure_1.tif` | Supplementary Figure | TIFF, LZW |
| `Supplementary_Figure_2.tif` | Supplementary Figure | TIFF, LZW |
| `Supplementary_Figure_3.tif` | Supplementary Figure | TIFF, LZW |
| `Supplementary_Figure_4.tif` | Supplementary Figure | TIFF, LZW |
| `Supplementary_Figure_5.tif` | Supplementary Figure | TIFF, LZW |
| `Supplementary_Tables.xlsx` | Supplementary Table | XLSX (6 sheets) |
| `Supplementary_Information.docx` | Supplementary Information | DOCX (legends only) |

If the portal also requires the manuscript and cover letter to be re-attached, use the originals from `../04_glia_submission/`:

| File | File Designation |
|---|---|
| `manuscript.docx` | Main Document |
| `cover_letter.docx` | Cover Letter |
| `graphical_abstract.pdf` | Graphical Abstract (Image) |
| `graphical_abstract_text.docx` | Graphical Abstract (Text) |

---

## 4. PDF previews (optional)

Wiley generally accepts TIFF as the sole figure file. The PDF previews of the main figures (`Figure_1.pdf` … `Figure_4.pdf`) are kept in this folder for the author's own QC; they need not be uploaded unless the portal explicitly requests vector originals.

For the Supplementary Figures, only TIFF (system-output) + PNG are provided; PNG previews are convenience copies and do not need to be uploaded.

---

## 5. Quick verification

Files in this folder should look like the following:

```
05_glia_resubmission/
├── Figure_1.tif        Figure_1.pdf
├── Figure_2.tif        Figure_2.pdf
├── Figure_3.tif        Figure_3.pdf
├── Figure_4.tif        Figure_4.pdf
├── Supplementary_Figure_1.tif  Supplementary_Figure_1.png
├── Supplementary_Figure_2.tif  Supplementary_Figure_2.png
├── Supplementary_Figure_3.tif  Supplementary_Figure_3.png
├── Supplementary_Figure_4.tif  Supplementary_Figure_4.png
├── Supplementary_Figure_5.tif  Supplementary_Figure_5.png
├── Supplementary_Tables.xlsx
├── Supplementary_Information.docx
├── build_supplementary_tables.py
├── build_supplementary_figures.py
├── build_supplementary_legends.py
└── RESUBMISSION_GUIDE.md   ← this file
```

Run on a Mac:

```bash
ls -la /Users/tanihidenori/claude-work/research/paper-lncRNA-Brain/submission/05_glia_resubmission/
```

---

## 6. After re-upload

1. Submit through the portal — the manuscript should return to the editorial assessment queue.
2. Glia editorial assessment typically completes within ~1–2 weeks. The submission ID `a03a5548-dbb4-45ae-b854-64dbd32d924c` should remain valid.
3. If the portal requires a new cover letter explaining the resubmission, a one-paragraph addendum can be added to the existing `cover_letter.docx`:

   > "Per the editorial office's request, each main figure (Figures 1–4), each supplementary figure (Supplementary Figures 1–5), and the supplementary tables (Supplementary Tables 1–6, as a multi-sheet XLSX) are now provided as separate files in the formats specified (TIFF for system-output images; PNG previews for convenience). A consolidated Supplementary Information DOCX containing all supplementary figure and table legends is also attached."
