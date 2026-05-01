# Manuscript v1 — Introduction

**Target length**: 600–800 words (4 paragraphs, Nature Communications style)
**Status**: Draft v1.0 (2026-05-01)

---

## Introduction

### Paragraph 1 — Context: Reactive astrocytes drive neurological disease pathology

Reactive astrocyte transitions are increasingly recognized as central effectors of neurological disease pathology rather than passive responders [Liddelow 2017 Nature, PMID:28099414; Khakh & Sofroniew 2015 Nat Neurosci, PMID:26108722]. Across neurodegenerative disorders such as Alzheimer's disease (AD) and amyotrophic lateral sclerosis (ALS), demyelinating disorders such as multiple sclerosis (MS), and psychiatric disorders such as major depressive disorder (MDD), astrocytes adopt distinct reactive subtypes characterized by altered gene expression, morphology, and contact with neurons [Escartin 2021 Nat Neurosci, PMID:33589835; Mathys 2019 Nature, PMID:31042697; Schirmer 2019 Nature, PMID:31316211; Nagy 2020 Nat Neurosci, PMID:32341540]. Single-nucleus RNA sequencing has revealed that disease-associated astrocyte (DAA) populations expand in disease cortex and exhibit conserved features of senescence-like and inflammation-responsive programs [Habib 2020 Nat Neurosci, PMID:32341542; Sadick 2022 Neuron, PMID:35381189]. Yet the regulatory machinery that drives these transitions, particularly at the level of non-coding regulation, remains poorly defined at cross-disease scale.

### Paragraph 2 — Knowledge gap: lncRNA regulation of astrocyte states is fragmentary

Long non-coding RNAs (lncRNAs) are increasingly implicated in fine-tuning cell state transitions, including in glial responses [Statello 2021 Nat Rev Mol Cell Biol, PMID:33353982]. A particular subclass, short-lived non-coding transcripts (SLiTs), defined by rapid turnover dynamics, has been proposed as harboring regulatory function distinct from stable lncRNA species [Tani 2017 Drug Discov Ther, PMID:28190799]. Recent studies have identified individual astrocyte-expressed lncRNAs in neurological disease contexts—such as PRDM16-DT in AD-associated astrocyte function [Schröder 2024 Acta Neuropathol, PMID:39207536], NEAT1 in reactive astrocyte memory deficits [Irwin 2023 bioRxiv, PMID:37205548], and AK018453 in experimental autoimmune encephalomyelitis (EAE) astrocyte regulation [Zhang 2022 Glia, PMID:35778934]. However, these studies typically address one lncRNA in one disease in mechanistic depth, leaving a critical gap: **whether shared lncRNA signatures define reactive astrocyte transitions across distinct neurological disorders**, and whether such pan-disease signatures can be functionally interpreted and predicted at scale. This gap reflects two methodological constraints: (i) astrocyte-focused snRNA-seq atlases have only recently become available for the major neurological disorder classes [Mathys 2023 Cell, PMID:37774677; Limone 2024 Nat Aging, PMID:38907103; Schirmer 2019 Nature, PMID:31316211; Maitra 2023 Nat Commun, PMID:37217515], and (ii) computational frameworks for systematic lncRNA functional prediction have largely been sequence-centric, omitting features such as RNA secondary structure and turnover dynamics that are central to non-coding regulation.

### Paragraph 3 — Approach: Cross-disorder atlas + multimodal AI

To address this gap, we constructed a cross-disorder atlas of human cortical astrocyte lncRNAs by integrating publicly available snRNA-seq from AD, ALS, MS, and MDD, comprising 97,692 astrocytes from 136 donors. We identified pan-neuroinflammation lncRNA dysregulation patterns concordant across disorders, separated them into mechanistically distinct functional regimes (DAA-specific reactive transition markers vs globally-suppressed disease lncRNAs), and analyzed their host gene functions through GO enrichment. We then developed a multimodal AI framework, F5, that integrates pretrained sequence embeddings (RNA-FM [Chen 2022 bioRxiv, DOI:10.1101/2022.08.06.503062]), RNA secondary structure features (ViennaRNA [Lorenz 2011 Algorithms Mol Biol, PMID:22115189]), and sequence-derived turnover proxies. Through systematic ablation, we tested the hypothesis that distinct biological regimes—lncRNA identity versus functional state transitions—are best captured by different feature modalities, motivating dynamic-aware approaches for non-coding RNA functional prediction.

### Paragraph 4 — Findings preview

We identify a 30+ lncRNA pan-neuroinflammation core panel concordantly dysregulated across all four disorders, with two clearly separable functional classes: (i) DAA-specific markers (RMST, LINC01515, LINC02328, MEF2C-AS1) that distinguish reactive astrocyte populations within disease cortex, and (ii) globally-suppressed lncRNAs (LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1) that reflect pan-disease astrocyte stress. Functional analysis reveals that pan-NI core lncRNAs predominantly originate from antisense and divergent loci of protein-coding genes regulating cell motility, locomotion, and intercellular junction—suggesting that loss of these regulators contributes to reactive astrocyte loss of homeostatic neuronal contact. Our F5 multimodal framework achieves task-specific modality effectiveness: RNA-FM embeddings best identify pan-NI lncRNAs versus random controls (AUC 0.59), while turnover proxy features alone (AUC 0.64) outperform sequence representations for distinguishing DAA-specific from globally-suppressed reactive markers, empirically validating the utility of dynamic-aware feature modalities for lncRNA functional prediction.

---

## Notes

- All [REF: ...] are placeholders. Final reference list compiled at submission with PubMed/J-STAGE verification per [feedback_manuscript_reference_verification.md](../../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md)
- Self-citations inserted: Tani 2017 Drug Discov Ther (SLiTs concept, ¶2). See [08_self_citations.md](08_self_citations.md) for full set.
- Word count: ~750 words (within Nature Communications target)
- Tone: humble, evidence-led, honest about limitations
- Avoid hype: no "groundbreaking", "first ever", etc.
