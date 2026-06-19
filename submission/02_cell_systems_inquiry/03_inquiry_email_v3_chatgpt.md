# Cell Systems Pre-submission Inquiry — v3 (Stage 3 ChatGPT polish)

**Date**: 2026-05-12
**Tool**: ChatGPT-4o via `llm` CLI
**Previous version**: [03_inquiry_email_v2.1_pre_stage3.md](03_inquiry_email_v2.1_pre_stage3.md)
**Status**: ChatGPT polish output（要先生確認・推奨は v3.1 reconciled版）

---

## ⚠️ v3 への所感（先生の判断必要）

**ChatGPT は trim を強くかけており、word count 220 words（target 280-340 を下回る）**。以下の科学的具体性が削られています：

| v2.1 | v3 (ChatGPT) | 影響 |
|------|--------------|------|
| "antisense or divergent loci of genes governing homeostatic motility" | "loci that suggest a shared mechanism for reactive glial motility loss" | ⚠️ antisense/divergent の **mechanism specificity** 喪失（本論文の核心メカニズム） |
| "pretrained sequence embeddings (RNA-FM)" | "pretrained sequence embeddings" | RNA-FM 言及消失（reviewer が知りたい technical detail） |
| "cross-modal attention fine-tuning" | "complex models" | ⚠️ M5 vs M6 negative result の **technical specificity** 喪失 |
| "indistinguishable from chance, indicating a decoupling of primary sequence from state-transition prediction" | "the latter equates to random prediction, indicating sequence does not predict state transitions" | やや簡略化（許容範囲） |
| "5,000 words with four main figures, within the journal's Article format. All analysis code and the unified cross-disorder data object are prepared for public release with anonymous reviewer access" | "5,000 words with four main figures. We are prepared to release all analysis code and data." | reviewer 匿名アクセス言及消失 |

→ **推奨**: v3 をベースに、上記 specificity を復元した **v3.1 reconciled** を作成（次ファイル）。

---

## v3 (ChatGPT raw output)

```
Subject: Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders

Dear Cell Systems Editors,

Our study, "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions," addresses the systems-level challenge of predicting lncRNA roles in disease states. By analyzing 97,692 human cortical astrocytes from AD, ALS, MS, and MDD, we identified 30 lncRNAs dysregulated across these pathologies. This reveals two functional regimes: "Reactive-Transition" (e.g., RMST) and "Global-Stress" (e.g., LIFR-AS1). Remarkably, 14 out of 15 down-regulated lncRNAs originate from loci that suggest a shared mechanism for reactive glial motility loss.

We developed a multimodal AI framework to assess predictive power across biological modalities, utilizing pretrained sequence embeddings and turnover proxies. Our results show turnover features significantly surpass sequence embeddings for predicting state transitions (5-fold CV AUC 0.64 ± 0.08 vs. 0.44 ± 0.07; the latter equates to random prediction, indicating sequence does not predict state transitions). Additionally, surpassing complex models with simple feature concatenation at n = 500 lncRNAs provides a boundary condition for multimodal architecture in low-N contexts.

This study fits the Cell Systems Article category by integrating a quantitative, modality-conditional framework that extends beyond descriptive atlases. It directly tackles the systems biology question: When do mechanistic features outperform sequence representations?

The manuscript is approximately 5,000 words with four main figures. We are prepared to release all analysis code and data. We welcome your feedback on this work's suitability for Cell Systems.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
hidenori.tani@yok.hamayaku.ac.jp
```

**Word count**: 220 words

---

## Subject Line Recommendations (ChatGPT 提案 3 候補)

1. **"Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders"** ← ChatGPT 推奨
2. "Inquiry: Systems-Level lncRNA Analysis with Multimodal AI"
3. "Inquiry: Integrative AI for lncRNA Functional Logic in Reactivity"

---

## v2.1 → v3 Change Log（ChatGPT 出力）

| Original | Revised | Rationale |
|---------|---------|-----------|
| "We are submitting a pre-submission inquiry..." | "Our study..." | Focuses immediately on scientific content |
| "5-fold CV AUC ... indistinguishable from chance" | "the latter equates to random prediction" | Enhances clarity |
| "We believe this work is a strong fit..." | "This study fits the Cell Systems Article category" | Removes hedging |
| "We look forward to your feedback..." | "We welcome your feedback..." | Strengthens confidence |

---

## ChatGPT 「Optional Improvements Beyond Polish」

> **Paragraph Structure**: Consider further breaking down the paragraph detailing findings and methods into separate sections. One could focus on results (lncRNA identification and categories) and the other on methodological approach (AI framework details and implications). This separation could improve readability.

→ Inquiry letter としては段落数 4-5 で十分。Full submission の cover letter / abstract で適用検討。
