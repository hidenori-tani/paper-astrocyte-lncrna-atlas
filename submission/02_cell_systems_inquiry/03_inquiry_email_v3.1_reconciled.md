# Cell Systems Pre-submission Inquiry — v3.1 (Reconciled Final)

**Date**: 2026-05-12
**Lineage**: v1 (Claude) → v2 (Gemini) → v2.1 (factual corrections) → v3 (ChatGPT) → **v3.1 (reconciled: ChatGPT tone + restored specificity)**
**Status**: **Send-ready candidate**（先生 final review 後に確定）

---

## v3.1 で適用したアプローチ

ChatGPT v3 の改善点（tone・confidence・concision）を採用しつつ、削られた科学的 specificity を復元：

| 復元項目 | 理由 |
|---------|------|
| "antisense or divergent loci" の明示 | 14/15 の mechanism specificity は本論文の核心 |
| RNA-FM 言及 | reviewer が知りたい technical detail |
| "cross-modal attention fine-tuning" 言及 | M6 negative result の technical specificity |
| "anonymous reviewer access" 言及 | Cell Systems data/code policy 適合性のシグナル |

ChatGPT 採用：
- "We believe" 除去
- "We look forward" → "We welcome"
- AUC framing の簡略化（"indistinguishable from chance" の本質を保ちつつ flow 改善）

---

## v3.1 Email — Final

```
Subject: Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders

Dear Cell Systems Editors,

We submit a pre-submission inquiry for our manuscript "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions," which addresses a systems-level question: which biological modalities — sequence, structure, or metabolic turnover — best predict lncRNA roles in disease states?

By integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder, we identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four disorders. These resolve into two functional regimes: a "Reactive-Transition" class (e.g., RMST) and a "Global-Stress" class (e.g., LIFR-AS1). Notably, 14 of 15 pan-disease down-regulated lncRNAs originate from antisense or divergent loci of genes governing astrocyte–neuron contact and motility, suggesting a unified loss-of-regulation mechanism for the process retraction documented in reactive glia.

To interpret these signatures, we developed a multimodal AI framework benchmarking pretrained sequence embeddings (RNA-FM) against sequence-derived turnover proxies. Systematic ablation reveals a modality-dependent functional logic: sequence embeddings best capture lncRNA identity, whereas turnover features alone discriminate state transitions (5-fold CV AUC 0.64 ± 0.08 vs 0.44 ± 0.07; the latter at chance level, indicating a decoupling of primary sequence from state-transition prediction). Furthermore, at n = 500 lncRNAs, simple feature concatenation outperforms cross-modal attention fine-tuning, defining an architectural boundary for multimodal lncRNA prediction in low-N biological contexts.

This study fits the Cell Systems Article category by operationalizing lncRNA biology through a quantitative, modality-conditional framework, moving beyond descriptive atlases. It directly addresses a central systems-biology question: when do mechanistic features outperform learned representations of sequence?

The manuscript is approximately 5,000 words with four main figures, within the journal's Article format. All analysis code and the unified cross-disorder data object are prepared for public release with anonymous reviewer access during peer review.

We welcome your feedback on whether this work fits the scope of Cell Systems.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
hidenori.tani@yok.hamayaku.ac.jp
```

**Word count**: ~325 words（target 280-340 内 ✅）

---

## v3.1 vs v3 (ChatGPT) 差分

| 観点 | v3 (ChatGPT) | v3.1 (reconciled) |
|------|--------------|-------------------|
| Word count | 220 | ~325 |
| 開始フレーズ | "Our study..." | "We submit a pre-submission inquiry for our manuscript..., which addresses a systems-level question: which biological modalities..." |
| 4疾患略号 | "AD, ALS, MS, and MDD" のみ | full names + 略号 spelled out |
| Antisense/divergent | （削除） | ✅ 保持 |
| RNA-FM 言及 | （削除） | ✅ 保持 |
| Cross-modal attention | "complex models" | ✅ "cross-modal attention fine-tuning" |
| Anonymous reviewer access | （削除） | ✅ 保持 |
| Closing | "We welcome your feedback on this work's suitability for Cell Systems." | "We welcome your feedback on whether this work fits the scope of Cell Systems." |

---

## v3.1 vs v2.1 差分（最終版）

| 観点 | v2.1 | v3.1 |
|------|------|------|
| Word count | 343 | 325 |
| Opening 質問形式 | "While lncRNAs are key regulators..." | **"which addresses a systems-level question: which biological modalities..."** ← 直接質問形式で開始 |
| "We believe" | あり | 削除 |
| Closing | "We look forward to your feedback..." | "We welcome your feedback on whether this work fits the scope of Cell Systems." |
| Subject line | "Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic" | "Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders" |

---

## 採用判断オプション

| 選択 | letter | word count | 特徴 |
|------|--------|-----------|------|
| A（推奨） | **v3.1 reconciled** | 325 | ChatGPT tone + 完全な科学的 specificity |
| B | v3 (ChatGPT raw) | 220 | 最短・最 confident・technical detail 喪失 |
| C | v2.1 | 343 | Gemini tone・全 specificity 保持・"we believe" 残存 |

→ **推奨は A (v3.1)**。先生の判断を待ちます。

---

## Final 送信パッケージ（v3.1 採用時）

```
Subject: Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders
To: systems@cell.com
From: hidenori.tani@yok.hamayaku.ac.jp

[Email body = v3.1]

Attachments:
1. all_figures.pdf (4 pages, 408 KB)
2. figure_legends.docx (4 figures, 200-250 words each)
3. (optional) title_abstract.docx (149-word abstract)
```

---

## 投稿前 final checklist

- [ ] v3.1 を採用するか判断
- [ ] Subject line 確定
- [ ] Figures with legends を docx化（次タスク）
- [ ] (Optional) Title + Abstract docx化
- [ ] 送信先 systems@cell.com 再確認
- [ ] 送信タイミング: Eastern US Thursday 朝までに到着するよう Wednesday EOD
