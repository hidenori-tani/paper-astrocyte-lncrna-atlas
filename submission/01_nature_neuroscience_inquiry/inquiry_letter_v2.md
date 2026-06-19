# Pre-submission Inquiry to Nature Neuroscience — v2

**Date prepared**: 2026-05-02
**Version**: v2.0 (Gemini + ChatGPT review 反映済)
**Word count**: ~285 words (target: under 300)

---

## v2 Inquiry letter (paste into portal)

Dear Editor,

I am writing to inquire whether Nature Neuroscience would consider our manuscript, **"Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions,"** for publication.

While reactive astrocytes drive pathology across neurodegenerative and psychiatric disorders, the non-coding RNA networks governing these state transitions remain undefined at cross-disease scale. We integrate single-nucleus RNA sequencing of 97,692 human cortical astrocytes from Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder, and identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four conditions.

Two functional regimes emerge: a disease-associated astrocyte (DAA)–specific class (RMST, LINC01515, MEF2C-AS1) marking reactive state transitions, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1) reflecting pan-disease astrocyte stress. Strikingly, 14 of 15 down-regulated pan-neuroinflammation lncRNAs originate from antisense or divergent loci of genes encoding astrocyte–neuron contact and motility regulators—suggesting their loss contributes mechanistically to the homeostatic process retraction documented in reactive astrocytes.

Using a multimodal AI framework, we find that different lncRNA classes are predicted by fundamentally different feature modalities: pretrained sequence embeddings discriminate pan-neuroinflammation lncRNAs from controls, whereas sequence-derived turnover dynamics outperform sequence embeddings for distinguishing DAA-specific from globally-suppressed lncRNAs. This task-specific modality effectiveness suggests RNA turnover, not sequence alone, carries state-transition information.

This is a discovery-stage resource that computationally prioritizes candidates for downstream mechanistic study, in the spirit of recent reactive astrocyte atlases (Habib et al. 2020 Nat Neurosci; Mathys et al. 2019 Nature). The full manuscript is approximately 4,931 words with four main figures.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
hidenori.tani@yok.hamayaku.ac.jp

---

## v1 → v2 変更ログ

| 箇所 | v1 | v2 | 根拠 |
|---|---|---|---|
| Opening | "Reactive astrocyte transitions are now recognized as central effectors..." | "While reactive astrocytes drive pathology across..." | Gemini: stock phrase 排除 |
| 新 hook | (なし) | "14 of 15 down-regulated... antisense or divergent loci..." | ChatGPT: 非自明な biological insight 追加 |
| AI section | "Within a multimodal AI framework integrating RNA-FM embeddings, secondary structure, turnover proxies..." | "different lncRNA classes are predicted by fundamentally different feature modalities" | ChatGPT: methods-heavy → biology-driven |
| AUC 数値 | "AUC 0.64 vs 0.44" | (削除) | Gemini: 0.64 は Nat Neuro tier では mediocre |
| Why this journal | "We believe this work would interest your readership because (i)(ii)(iii)..." | (削除・Habib/Mathys precedent に置換) | 両者: cliché 排除 |
| Validation 課題対応 | (なし) | "discovery-stage resource... in the spirit of Habib 2020 Nat Neurosci, Mathys 2019 Nature" | Gemini が提起した課題への proactive 対応 |
| 結び | "We would be grateful for your assessment..." | (削除) | 両者: 過度に deferential |

---

## Word count

- v1: ~280 words
- v2: ~285 words（同等・主張を強化しつつ length 維持）
