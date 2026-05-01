# Manuscript v1 — Title & Abstract

**Status**: Draft v1.0 (2026-05-01) — needs M6 results integration + reference verification

---

## Working Titles (3 candidates)

### Candidate A (descriptive, atlas-focused)
> **A pan-neuroinflammation atlas of astrocyte long non-coding RNAs reveals turnover-regulated reactive transition markers across four neurological disorders**

### Candidate B (mechanistic, AI-focused) — **RECOMMENDED for Nature Communications**
> **Dynamic-aware multimodal integration identifies astrocyte long non-coding RNAs that distinguish disease-associated from globally-suppressed reactive states across neurological disorders**

### Candidate C (compact, biomarker-focused)
> **Cross-disorder atlas of astrocyte lncRNAs identifies LIFR-AS1, ARHGAP5-AS1, and RMST as pan-neuroinflammation reactive transition markers**

**Final selection**: M6 末で決定（results 6 cross-species validation の有無で確定）

---

## Abstract (target: ~150 words for Nature Communications)

**Draft v1.0 (162 words):**

Reactive astrocyte transitions drive pathology across diverse neuroinflammatory disorders, but their long non-coding RNA (lncRNA) regulators remain poorly characterized at cross-disease scale. Here we integrate single-nucleus RNA sequencing of 97,692 human astrocytes from Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS), multiple sclerosis (MS), and major depressive disorder (MDD), identifying 30+ lncRNAs concordantly dysregulated across disorders. Two functional regimes emerge: a *disease-associated astrocyte (DAA)–specific class* (RMST, LINC01515, MEF2C-AS1) marking reactive state transitions, and a *globally-suppressed class* (LIFR-AS1, ARHGAP5-AS1) reflecting pan-disease stress. Functional analysis reveals that pan-neuroinflammation lncRNAs preferentially target astrocyte-neuron contact and motility regulators. Using a multimodal AI framework (RNA-FM embeddings + RNA secondary structure + turnover proxy features), we demonstrate that turnover-related features outperform sequence representations for predicting DAA-specific reactive markers (AUC 0.64 vs 0.44). Our work establishes a cross-disorder atlas of astrocyte lncRNAs and motivates dynamic-aware multimodal models as a paradigm for non-coding RNA functional prediction.

---

## Highlights (3 bullet points for editor pitch)

- **Cross-disorder integration of 97,692 astrocytes from AD, ALS, MS, MDD** identifies a 30+ lncRNA pan-neuroinflammation core panel
- **Two molecular regimes**: DAA-specific reactive transition markers (RMST, LINC01515) versus globally-suppressed disease lncRNAs (LIFR-AS1, ARHGAP5-AS1)
- **Multimodal AI framework** demonstrates that turnover-related features carry task-specific signal complementary to sequence embeddings, validating dynamic-aware lncRNA prediction

---

## Significance Statement (Cell Reports format alternative)

The role of long non-coding RNAs (lncRNAs) in astrocyte responses to neurological disorders has primarily been studied one disease and one transcript at a time. We construct the first cross-disorder atlas of astrocyte lncRNAs spanning Alzheimer's disease, ALS, multiple sclerosis, and major depressive disorder, and identify shared lncRNA signatures of reactive astrocyte transitions. By integrating sequence representations with RNA structure and turnover-related features through a multimodal AI framework, we discover that distinct biological regimes—lncRNA *identity* versus *functional state transitions*—are best captured by different feature modalities. This provides a generalizable computational approach for systems-level lncRNA biology and reveals therapeutic candidates relevant across neurological disorders.

---

## Notes for revision

- Word counts to verify with target journal:
  - Nature Communications: 150 words abstract, 5000 words main
  - Cell Reports: 150 words abstract, no main text limit
  - Mol Cell: 150 words abstract, 6000 words main
- Title decision deferred to M6 (cross-species results may favor different framing)
- Abstract as-written is honest about M5 limitations (uses "AUC 0.64 vs 0.44" not optimistic future numbers)
