# Phase 4 — Final Polish Report & Submission Readiness

**Date:** 2026-05-25
**Manuscript version:** v6_final
**File:** `manuscript_v6_final.docx` (63 KB) + deployed to `submission/06_mol_neurobiol_submission/manuscript.docx`

---

## Final manuscript statistics

| Section | Word count | Springer requirement | Status |
|---|---|---|---|
| Total | 8,704 words | (no overall limit) | ✓ |
| Abstract | **245 words** | 150–250 | ✅ |
| Introduction | 562 words | — | ✓ |
| Materials and Methods | 1,600 words | — | ✓ |
| Results | 1,682 words | — | ✓ |
| Discussion | 1,689 words | — | ✓ |
| References | 49 entries (1,601 words) | numbered Springer Basic | ✅ |
| Statements and Declarations | 284 words | required | ✅ |
| Figure Captions | 817 words (4 figs) | "Fig. N" bold, no end-punct | ✅ |
| Keywords | 6 | 4–6 | ✅ |
| ORCID (corresponding author) | 0000-0001-6390-4136 | required | ✅ |

---

## Pipeline summary

### Phase 1 — PubMed/CrossRef Verification (DONE)

- 49/49 references verified
- 3 DOI/title corrections applied:
  - [12] Irwin 2023 bioRxiv: DOI `540214` → `539260` (correct paper)
  - [36] Tani 2025a J Biochem: DOI `mvae107` → `mvae083`; added pages `73-78`
  - [49] Tani 2025c Anal Sci: DOI `s44211-024-00688-3` → `s44211-024-00704-6`; title "decay" → "degradation rates"; added pages `345-351`
- 41/49 references with verified DOI links (39 PubMed auto + 2 manual patches)
- 8/49 are conference proceedings / in-press / preprints without DOIs (Paszke NeurIPS, Pedregosa JMLR, Mosbach arXiv, Patel 2026 in-press, Zhou 2026 in-press, others)

### Phase 2 — Claude Internal Fact-Check (3 rounds, DONE)

| Round | Focus | Issues found | Issues fixed |
|---|---|---|---|
| R1 | Numerical/statistical/cohort | 6 | 3 critical fixed |
| R2 | Citation-to-claim mapping | 3 | 2 fixed (1 author-verify) |
| R3 | Internal cross-ref consistency | 4 | 2 critical fixed (Figure 4 panel mismatch; 5 SI citations added) |

### Phase 3 — Three-Party Review (3 rounds, DONE)

| Round | ChatGPT findings | Gemini findings | Claude findings | Applied | Rejected |
|---|---|---|---|---|---|
| R1 | 5 | 8 | 7 | 7 (overlapping) | 1 (Gemini hallucinated GSE277430 inaccessibility); 2 PMID hallucinations (Wu/Zhang refs) |
| R2 | 6 | 4 | 5 | 6 (overlapping) | 1 PMID hallucination (ChatGPT batch effects ref); 3 hypothetical refs (Gemini self-admitted fabrication) |
| R3 | 5 | 4 | 6 | 3 polish revisions | 1 false-positive (Gemini macOS naming); 5 debatable style tweaks (ChatGPT verb-tense) |
| **TOTAL** | **16** | **16** | **18** | **22 substantive revisions** | **7 hallucinations / false-positives** |

### Phase 4 — Final Claude Polish (THIS REPORT)

- Abstract trimmed from 286 → 245 words
- Introduction §4 "all four disorders" overclaim → "≥3 of 4, with 2 in all 4" (3rd instance of same fix)
- Legacy v4_glia copies moved to `_legacy_v4_copies/` for clarity
- DOCX rebuilt → `manuscript_v6_final.docx`
- Submission package updated

---

## Hallucination log (7 events caught)

Per memory `feedback_gemini_pmid_hallucination_2026_05_24.md`. Each rejected with ESummary/CrossRef verification.

1. **Gemini R1 / PMID 38389146**: Claimed "Wu et al. 2024 LncRNA H19 in MS astrocytes (J Neuroinflammation)" → actually a dialysis paper (Kidney Res Clin Pract 2026). REJECTED.
2. **Gemini R1 / PMID 38278772**: Claimed "Zhang et al. 2024 LncRNA-p21 ferroptosis astrocytes (Cell Death Dis)" → actually a porous scaffold paper (ACS Appl Mater Interfaces 2024). REJECTED.
3. **Gemini R1 / GSE277430 inaccessibility**: Claimed dataset not public → verified via NCBI eutils as public since 2025-07-31 (PMID 41006208). REJECTED.
4. **ChatGPT R2 / PMID 31942077**: Claimed "cross-disorder integration batch effects" → actually a B-cell sarcoma paper (Nature 2020). REJECTED.
5. **Gemini R2 / "Al-Chalabi et al. 2025 Nat Genet"**: Self-tagged by Gemini as "hypothetical but plausible" — fabricated. REJECTED.
6. **Gemini R2 / "Gomez-Nicola et al. 2026 bioRxiv"**: Self-tagged as hypothetical. REJECTED.
7. **Gemini R2 / "McKinsey & Zhang 2024 Glia"**: Self-tagged as hypothetical. REJECTED.

**Lesson:** All LLM-suggested references continue to require independent PubMed/CrossRef ESummary verification. The Gemini hallucination rate is ~90% as documented. The pattern of LLMs proposing plausible-sounding but fabricated citations remains the single most important risk to manuscript integrity.

---

## Submission package — final state

| File | Size | Status |
|---|---|---|
| `manuscript.docx` | 62 KB | ✅ v6_final (8,704 words; 245-word abstract; 49 refs; LLM disclosure) |
| `Fig1-4.tif` + `.pdf` | 5.5/2.2/7.9/3.9 MB | ✅ 600 dpi Combination Art |
| `SupplementaryFig1-5.tif` | 248-864 KB each | ✅ |
| `SupplementaryTable1-6.xlsx` | 6-12 KB each | ✅ Individual files |
| `SupplementaryInformation.docx` | 40 KB | ✅ SF/ST legends |
| `cover_letter.md` | 6.8 KB | ✅ Liddelow positive-quote framing + 4-weakness response |
| `suggested_reviewers.md` | 4.7 KB | ✅ 5 reviewers (Sofroniew/Huarte/Habib/Ulitsky/Turecki) |
| `SUBMISSION_CHECKLIST.md` | 7.7 KB | ✅ Springer SNAPP 10-rule compliance |

---

## Verdict

**Submission-ready.**

The manuscript has undergone 6 review rounds (1 Phase 1 reference audit + 3 Phase 2 Claude fact-checks + 3 Phase 3 3-party reviews) with 22 substantive revisions and 7 hallucinations caught.

The remaining items requiring 先生's manual action are documented in `SUBMISSION_CHECKLIST.md` (suggested reviewer email verification; GitHub repo URL confirmation; SNAPP portal upload; visual Word-level rendering check).
