# v6_gene — Submission package for *Gene* (Elsevier)

**Manuscript:** Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder
**Author:** Hidenori Tani (single author)
**Pivot:** Molecular Neurobiology desk reject (2026-06-19, Editor B. Albensi, no peer review) → *Gene*

---

## ✅ Target journal verification (CLAUDE.md hard rule — 3 steps)

**Journal:** *Gene* (Elsevier B.V.) — ISSN 0378-1119

- **Step (1) OpenAlex** (2026-06-19): `is_oa`=False, `is_in_doaj`=False, gold APC $2,940 → **hybrid**.
- **Step (2) Guide for Authors PDF** (`../../guide/…Gene….pdf`, Read): *"For open access articles, all authors … responsible for payment of the article publishing charge (APC)…"* (APC = OA only) and *"… additional rights for subscription and open access articles"* (both routes = hybrid).
- **Step (3)** re-verified live, not from memory.

### ⇒ *Gene* is **hybrid → subscription route = APC $0** (do NOT pick the OA option at licensing).

---

## 📦 Gene submission package (this folder)

| Item | File | Notes |
|---|---|---|
| Manuscript | `manuscript_gene.docx` (build: `build_gene_docx.py`) | Gene-adapted: numbered §1–5 (+sub), 5. Conclusions, GenAI declaration, CRediT, declarations before refs, lean title page, 49 refs, line numbers. **Core corrected 30→25** (see below). Abstract 245 w. |
| Highlights | `01_highlights.md` | 5 bullets, all ≤85 chars |
| Cover letter | `02_cover_letter_gene.md` | to Gene Editors |
| Suggested reviewers | `03_suggested_reviewers.md` | 5 names; emails for 先生 to verify (not fabricated) |
| Main figures | `figures/Fig1–4.tif` + `.pdf` | my Gene-**compliant** composites: 600 dpi RGB, legend-matched, panel letters a–e fixed, **no title baked in** (Elsevier rule), 25-consistent |
| Supplementary | `supplementary/final_qa/SupplementaryTable1–6.xlsx`, `SupplementaryFig1–5.tif`, `SupplementaryInformation.docx` | **final QA-approved files recovered from the Mol Neurobiol submission** (25-consistent) |

> The **final Mol Neurobiol submission package was recovered** at `../../submission/06_mol_neurobiol_submission/`.
> Its figures (`Fig1–4.tif`) are QA'd but carry a baked "Figure N." title (Elsevier asks for no title on the
> figure), so the Gene main figures here are my title-free composites instead. The recovered figures are an
> available alternative if titles are stripped.

---

## ✅ Core-count reconciliation (30 → 25) — RESOLVED

The v5/Mol-Neurobiol **main text** claimed a "**30**-lncRNA core" with "two significant in all four
(ARHGAP5-AS1, LIFR-AS1)". This was a **stale error**: the submission's own **SupplementaryTable2 (25 down +
2 up), SupplementaryInformation ("25 lncRNAs concordantly down-regulated"), and Fig 1d (25 rows)** all say **25**,
and re-running the cross-disorder comparison from `results/M1` reproduces **exactly 25** down-concordant.
The data also show ARHGAP5-AS1 and LIFR-AS1 are significant in **3** disorders (AD/ALS/MS) with strong but
non-significant MDD direction (padj_MDD = 1.0; pooled-6v6 underpowering); **only LINC00174** is significant in all four.

**Corrections applied to the Gene manuscript** (`02/03/05/06/07` Gene-section overrides + build_gene_docx corrections):
- "30-lncRNA core" → **25** (abstract, intro, results, discussion, Fig 1d legend)
- "two significant in all four (ARHGAP5-AS1, LIFR-AS1)" → **LINC00174 the one significant in all four**; ARHGAP5-AS1/LIFR-AS1 significant in AD/ALS/MS + concordant-but-underpowered in MDD
- "remaining 28" → **24**
- DAA expansion **1.78× → 1.77×** (= 6.95/3.92; also fixed in the Fig 2c schematic image)
- MIR4300HG "sole up-regulated" → **principal** (XIST also up = sex-chromosome artifact, noted)

Verified in built docx: `30-lncRNA`=0, `30 pan-neuroinflammation`=0, `significant in all four`=0, `remaining 28`=0, `1.78`=0; `25-lncRNA`=3, `remaining 24`=1, `1.77`=2 (residual "30" = citation [30] only).

### Minor residual (documented, not blocking)
- Astrocyte total **97,692** (manuscript/figures/SI) vs per-cohort sum **98,092** (≈400-cell, 0.4%; pre-existing, in the original package too). Left as the stated QC total 97,692.

---

## Gene requirements (from guide PDF) — compliance
Research paper · no overall word limit · abstract ≤250 (245 ✓) · Highlights 3–5 ≤85 chars ✓ · keywords 1–7 (6 ✓) ·
numbered sections ✓ · references = Your-Paper-Your-Way at initial submission (current numbered style OK) ·
data-repository link ✓ (GitHub in Data/Code availability) · Declaration of competing interest ✓ · Declaration of generative AI ✓ · CRediT ✓.

## 先生 action items
- EM upload: https://www.editorialmanager.com/gene/ — Article type "Research paper", **Subscription route (APC $0)**.
- Verify suggested-reviewer institutional emails.
- Make GitHub repo public (`github.com/hidenori-tani/paper-astrocyte-lncrna-atlas`).
- Choose main figures: my title-free composites (default) or the recovered QA figures with titles stripped.

> Superseded: my earlier `supplementary/SupplementaryTables.xlsx` (reconstruction) — replaced by the recovered final `final_qa/` set.
