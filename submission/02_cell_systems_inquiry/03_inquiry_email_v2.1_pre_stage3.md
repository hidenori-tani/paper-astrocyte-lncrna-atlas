# Cell Systems Pre-submission Inquiry — v2.1 (pre-Stage3 corrections)

**Date**: 2026-05-12
**Lineage**: v1 (Claude) → v2 (Gemini Stage 2) → **v2.1 (factual corrections)** → v3 (ChatGPT Stage 3, pending)

---

## v2.1 で適用した修正（v2 Gemini 版からの差分）

| # | 修正項目 | v2 (Gemini) | v2.1 (corrected) | 根拠 |
|---|---------|-------------|------------------|------|
| 1 | AUC framing | "AUC 0.64 vs 0.44" | "AUC 0.64 ± 0.08 vs 0.44 ± 0.07 — the latter indistinguishable from chance" | `F5_expanded_task3_DAA.csv` 実測 std 確認・CI 0.30-0.58 が 0.5 を含む |
| 2 | 投稿カテゴリ | "Systems Frameworks or Resource category" | "Article category" | Cell Systems 公式に "Systems Frameworks" カテゴリは**存在しない**（[manusights ガイド 2026](https://manusights.com/blog/cell-systems-submission-guide) 確認） |
| 3 | Word count 表記 | "~5,100 words, four main figures" | "approximately 5,000 words and four main figures, within the journal's Article format" | Cell Systems Article は 5,000-word 上限 |
| 4 | Subject line | "Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic" | （維持・Gemini 提案） | OK |

---

## v2.1 Email — Final pre-Stage3

```
Subject: Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic

Dear Cell Systems Editors,

We are submitting a pre-submission inquiry for our manuscript, "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions."

While lncRNAs are key regulators of cellular identity, we lack a systems-level understanding of which biological modalities—sequence, structure, or metabolic turnover—best predict their roles in disease states. We address this by integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes across four major disorders (AD, ALS, MS, and MDD). We identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all pathologies, revealing two functionally distinct regimes: a "Reactive-Transition" class (e.g., RMST) and a "Global-Stress" class (e.g., LIFR-AS1). Notably, 14 of 15 pan-disease down-regulated lncRNAs originate from antisense or divergent loci of genes governing homeostatic motility, suggesting a unified loss-of-regulation mechanism for the process retraction documented in reactive glia.

To interpret these signatures, we developed a multimodal AI framework that benchmarks the relative predictive power of pretrained sequence embeddings (RNA-FM) against sequence-derived turnover proxies. Our systematic ablation reveals a modality-dependent functional logic: sequence identity is best captured by transformer-based embeddings, whereas state transitions are significantly better discriminated by turnover features (5-fold CV AUC 0.64 ± 0.08 vs 0.44 ± 0.07; the latter is indistinguishable from chance, indicating a decoupling of primary sequence from state-transition prediction). Furthermore, we define an architectural boundary for systems biology: at n = 500 lncRNAs, simple feature concatenation outperforms complex cross-modal attention fine-tuning, providing a practical guideline for multimodal architecture selection in low-N biological contexts.

We believe this work is a strong fit for Cell Systems as an Article. It moves beyond a descriptive atlas by operationalizing lncRNA biology through a quantitative, modality-conditional framework. The study addresses a central question in systems biology: when do mechanistic features (turnover, structure) outperform learned representations of sequence?

The manuscript is approximately 5,000 words with four main figures, within the journal's Article format. All analysis code and the unified cross-disorder data object are prepared for public release with anonymous reviewer access to facilitate community-driven lncRNA discovery.

We look forward to your feedback on whether this work aligns with the scope of Cell Systems.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
hidenori.tani@yok.hamayaku.ac.jp
```

---

## v2.1 — Word count

- 推定: **~370 words**（Cell Systems Inquiry の standard range 280-380 words 内・若干 trimming 余地あり）

---

## Stage 3 ChatGPT 用 prompt（次ステップ）

下記を ChatGPT (GPT-4o or o1) に投げて Stage 3 polish 取得：

```
You are Dr. ChatGPT, a senior editorial polish specialist with experience finalizing pre-submission inquiries for Cell Press journals.

You are receiving a pre-submission inquiry letter for Cell Systems that has already been through:
- Stage 1: Claude initial draft (v1)
- Stage 2: Gemini independent review (v2) — substantial reframing toward Cell Systems voice
- Stage 2.1: Factual corrections (AUC interpretation with confidence intervals; article category corrected to "Article"; word count aligned to 5,000-word Cell Systems Article limit)

Your task is the final editorial polish (v2.1 → v3) before submission.

Focus on:

1. CONCISION: Tighten every sentence. Cell Systems editors read fast. Current length ~370 words; aim for 280-340 words without sacrificing claims.

2. VERB ECONOMY: Replace nominalizations with active verbs ("performed an analysis of" → "analyzed").

3. CELL SYSTEMS EDITORIAL VOICE: Direct, quantitative, modality-conditional, mechanism-aware. Editor Dr. Quincey Justman and team value: (i) explicit treatment of uncertainty, (ii) generalizable methodological contributions, (iii) community resource framing.

4. OPENING SENTENCE: Should be sharp and immediately convey core contribution. Currently starts with "We are submitting a pre-submission inquiry for..." — is this strong enough, or should it begin with the scientific gap?

5. CLOSING SENTENCE: Professional, confident, no padding. Current: "We look forward to your feedback on whether this work aligns with the scope of Cell Systems."

6. AUC FRAMING: The phrase "the latter is indistinguishable from chance, indicating a decoupling of primary sequence from state-transition prediction" is the corrected version. Is this scientifically precise yet still attention-grabbing for the editor? Suggest alternatives if needed.

7. SUBJECT LINE: "Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic" — propose 2 alternatives and rank them.

8. STRUCTURAL FLOW: Are paragraph transitions natural? Could any paragraph be merged or split?

Output:
- Final polished letter (v3)
- A brief change log noting what was modified from v2.1
- Subject line recommendations with ranking

[v2.1 text below — paste]
```

---

## 投稿前 final checklist（v3 完成後）

- [ ] Stage 3 ChatGPT polish 完了
- [ ] 先生による final review
- [ ] Subject line 確定
- [ ] Email body 確定
- [ ] Title / Abstract（149 words 版）の添付準備
- [ ] Figures with legends の準備（M6 W1-2 で生成 or outline 形式で送付の判断）
- [ ] Email 送信先確認: systems@cell.com
- [ ] 送信タイミング: Wednesday EOD（Eastern US Thursday 朝の review window）

---

## ⚠️ Inquiry段階で Figures が outline のみの問題

Cell Systems Inquiry は **figures with legends** を要求するが、現状 figures は outline のみ（matplotlib 生成・BioRender まだ）。

**3つの選択肢**：
- **A. Figures 生成後に送信（推奨）**: 5/14 木に間に合わせるなら 5/13 水中に粗い matplotlib panels を生成。BioRender は schematic 簡易版で代替。1日でできる範囲
- **B. Outline 形式で送信**: Inquiry email 内に figure description を埋め込み・「figures available upon request」と注記。Editor 判断で OK のところもある
- **C. 図完成を待つ（M6 W3 完了後）**: 5/13 から 1-2 週間遅延（5/20-26 頃送信）

→ **推奨は A**。図の polish は M6 で完璧化するが、Inquiry 用に「scope 判定可能なレベル」の粗い図は 5/13 中に出せる。
