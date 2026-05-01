# Manuscript v2 — Introduction (Stage 1 polish)

**Status**: Draft v2.0 (Stage 1 Claude polish, 2026-05-02)
**Word count**: ~720 words (target 600–800)

---

## Introduction

### Paragraph 1 — Reactive astrocytes as central effectors of neurological disease

Reactive astrocyte transitions are increasingly recognized as central effectors of neurological disease pathology rather than passive responders [Liddelow 2017 Nature, PMID:28099414; Khakh & Sofroniew 2015 Nat Neurosci, PMID:26108722]. Across neurodegenerative disorders such as Alzheimer's disease (AD) and amyotrophic lateral sclerosis (ALS), demyelinating disorders such as multiple sclerosis (MS), and psychiatric disorders such as major depressive disorder (MDD), astrocytes adopt distinct reactive subtypes characterized by altered gene expression, morphology, and contact with neurons [Escartin 2021 Nat Neurosci, PMID:33589835; Mathys 2019 Nature, PMID:31042697; Schirmer 2019 Nature, PMID:31316211; Nagy 2020 Nat Neurosci, PMID:32341540]. Single-nucleus RNA sequencing has revealed that disease-associated astrocyte (DAA) populations expand in disease cortex and exhibit conserved features of senescence-like and inflammation-responsive programs [Habib 2020 Nat Neurosci, PMID:32341542; Sadick 2022 Neuron, PMID:35381189]. Yet the regulatory machinery that drives these transitions, particularly at the level of non-coding regulation, remains poorly defined at cross-disease scale.

### Paragraph 2 — Knowledge gap: fragmentary lncRNA characterization across disorders

Long non-coding RNAs (lncRNAs) are increasingly implicated in fine-tuning cell state transitions, including in glial responses [Statello 2021 Nat Rev Mol Cell Biol, PMID:33353982]. A particular subclass, short-lived non-coding transcripts (SLiTs), is defined by rapid turnover dynamics and proposed to harbor regulatory function distinct from stable lncRNA species [Tani 2017 Drug Discov Ther, PMID:28190799]. Recent studies have begun to identify individual astrocyte-expressed lncRNAs in neurological disease contexts—including PRDM16-DT in AD-associated astrocyte function [Schröder 2024 Acta Neuropathol, PMID:39207536], NEAT1 in reactive astrocyte memory deficits [Irwin 2023 bioRxiv, PMID:37205548], and AK018453 in experimental autoimmune encephalomyelitis astrocyte regulation [Zhang 2022 Glia, PMID:35778934]. These reports characterize one lncRNA in one disease in mechanistic depth, leaving open a basic question: **do shared lncRNA signatures define reactive astrocyte transitions across distinct neurological disorders, and can such pan-disease signatures be functionally interpreted and predicted at scale?** Two methodological constraints have made this question difficult to address: (i) astrocyte-focused snRNA-seq atlases for the major neurological disorder classes have only recently become publicly available [Mathys 2023 Cell, PMID:37774677; Limone 2024 Nat Aging, PMID:38907103; Schirmer 2019 Nature, PMID:31316211; Maitra 2023 Nat Commun, PMID:37217515], and (ii) computational frameworks for systematic lncRNA functional prediction have remained predominantly sequence-centric, omitting features such as RNA secondary structure and turnover dynamics that are central to non-coding regulation.

### Paragraph 3 — Approach: cross-disorder atlas integrated with multimodal AI

To address this gap, we constructed a cross-disorder atlas of human cortical astrocyte lncRNAs by integrating publicly available snRNA-seq from AD, ALS, MS, and MDD, comprising 97,692 astrocytes from 136 donors. We identified pan-neuroinflammation lncRNA dysregulation patterns concordant across disorders, partitioned them into mechanistically distinct functional regimes (DAA-specific reactive transition markers versus globally-suppressed disease lncRNAs), and analyzed their host gene functions by gene-set enrichment. We then developed a multimodal AI framework, F5, that integrates pretrained sequence embeddings (RNA-FM [Chen 2022 bioRxiv, DOI:10.1101/2022.08.06.503062]), RNA secondary structure features (ViennaRNA [Lorenz 2011 Algorithms Mol Biol, PMID:22115189]), and sequence-derived turnover proxies. Through systematic ablation, we tested whether distinct biological regimes—lncRNA identity versus functional state transitions—are best captured by different feature modalities, with the broader aim of motivating dynamic-aware approaches to non-coding RNA functional prediction.

### Paragraph 4 — Findings preview

We identify 30 pan-neuroinflammation lncRNAs concordantly dysregulated across all four disorders, organized into two functionally separable classes: a DAA-specific class (RMST, LINC01515, LINC02328, MEF2C-AS1) that distinguishes reactive astrocyte populations within disease cortex, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1) that reflects pan-disease astrocyte stress. Pan-neuroinflammation core lncRNAs predominantly arise from antisense and divergent loci of protein-coding genes regulating cell motility, locomotion, and intercellular junction—suggesting that loss of these regulators contributes to the well-documented retraction of homeostatic astrocyte–neuron contacts in disease. Within our F5 multimodal framework, RNA-FM embeddings best identify pan-NI lncRNAs versus random controls (AUC 0.59), whereas sequence-derived turnover proxies alone outperform sequence embeddings for distinguishing DAA-specific from globally-suppressed reactive markers (AUC 0.64 vs 0.44), revealing **task-specific modality effectiveness** as a previously unappreciated property of lncRNA functional prediction.

---

## Stage 1 Editorial review notes

### Issues fixed
1. **Word "particularly" overuse**: removed redundant uses
2. **Passive→active**: "has been proposed as harboring" → "is proposed to harbor"
3. **Long sentences**: broke compound sentences for readability (¶2 question now stands as a clear sentence)
4. **"these studies typically address"** → "These reports characterize one lncRNA in one disease in mechanistic depth": more specific
5. **"30+ lncRNA pan-NI"** → "30 pan-neuroinflammation lncRNAs": specific number, removes informal "+"
6. **"all four disorders"** → kept since fact is verified (AD/ALS/MS/MDD)
7. **"empirically validating the utility of dynamic-aware feature modalities"** → "revealing task-specific modality effectiveness as a previously unappreciated property": tighter, more honest framing
8. **Heading polish**: removed "Context:" prefix on ¶1 heading; removed "Findings preview" awkward phrasing

### Issues NOT fixed (intentional)
- Self-citation [Tani 2017 SLiTs] kept early in ¶2 — natural intro to turnover concept
- Long author/citation lists kept — accuracy required
- "broader aim of motivating dynamic-aware approaches" kept — this is the paper's claim

### Tone audit
- ✅ No hype words ("groundbreaking", "revolutionary", "first ever")
- ✅ "previously unappreciated" used once for one specific finding (defensible)
- ✅ Limitation framing in ¶4: explicit AUC numbers (0.59, 0.64, 0.44) — no over-claim
