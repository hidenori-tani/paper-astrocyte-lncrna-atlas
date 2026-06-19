# Cell Systems Pre-submission Inquiry — v2 (after Gemini Stage 2 polish)

**Date polished**: 2026-05-12
**Tool**: Gemini CLI (0.38.2)
**Previous version**: [03_inquiry_email.md](03_inquiry_email.md) v1
**Next stage**: Stage 3 ChatGPT polish → v3 final

---

## 🚨 Gemini からの重要指摘（先生の判断必要）

### AUC 0.44 の解釈問題

Gemini 査読より：
> "AUC 0.64 vs 0.44: This is a striking and potentially 'dangerous' pair of numbers. An AUC of 0.44 is **worse than chance (0.5)**. If this is true, it means the features are **anti-predictive** or the model is systematically failing. If it's a typo for 0.54, fix it. If it's truly 0.44, you must frame it as 'significantly below chance, indicating a **decoupling** of sequence embeddings from state transitions.'"

**現状の解釈**: 既存原稿 [03_results.md](../../manuscript/v2_polished/03_results.md) および [04_discussion.md](../../manuscript/v2_polished/04_discussion.md) で AUC=0.44 は実数値として記載されている。

**先生の判断が必要**：
1. **A**: AUC=0.44 は真の実測値 → Gemini 提案通り "decoupling" or "anti-predictive" として明示的に framing する
2. **B**: 計算/転記ミスの可能性 → results CSV を再確認する
3. **C**: AUC=0.44 が n=250 の小サンプル変動範囲内 → 「~chance」として framing し過度に強調しない

→ **推奨アクション**: `results/M1/F5_expanded_task3_DAA.csv` の数値を再検証 + 5-fold CV の confidence interval を確認

---

## Gemini Stage 2 Review — 7セクション要旨

### 1. Scope Alignment
**指摘**: 前半が astrocyte 生物学の記述に重く、Cell Systems が好む "modality-conditional framework" の強調が遅い
**対応**: 第1段落から systems question として framing し、astrocyte data を "primary testbed for a generalizable approach" と位置づけ

### 2. Stock Phrase / Cliché Audit
| Original | Revised |
|---------|---------|
| "I am writing to inquire whether..." | "We are submitting a pre-submission inquiry for..." |
| "We believe this work is a natural fit..." | "This work addresses the Cell Systems mandate for..." |
| "I would greatly appreciate your assessment..." | "We look forward to your feedback on whether this framework aligns with..." |
| "Of interest to your readership" | （削除） |

### 3. Factual Sanity Check
- ✅ "14 of 15": high-signal statistic, keep
- 🚨 **AUC 0.44**: 上記の通り要検証

### 4. Negative Result Framing
**指摘**: "useful negative result" は弱い framing。**"benchmark-derived constraint"** として positioning すべき。
**理由**: Cell Systems は "lessons learned" を歓迎する文化。complex model の失敗は credibility を高める。

### 5. Closing Tone
**指摘**: "academic-submissive" すぎる。**"technical partnership"** トーンへ。

### 6. Length and Flow
**指摘**: 380 words は最大値。第1段落の gene 名列挙（RMST, LINC01515 等）が90 wordsを占有しており、editor の attention を散らす可能性。
**対応**: gene symbol は class examples のみに pruning。

### 7. Successful Cell Systems Inquiries の特徴
Regev / Traver labs 等の successful inquiry に共通する3要素：
1. **Computational bottleneck** they solved
2. **Data-modality synergy** ("1+1=3")
3. **Code/data availability** (Open Science)

→ v1 は #3 のみカバー。**#1 と #2 を sharpen**する必要あり。

---

## v2 Email Body (Gemini proposed)

```
Subject: Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic

Dear Cell Systems Editors,

We are submitting a pre-submission inquiry for our manuscript, "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions."

While lncRNAs are key regulators of cellular identity, we lack a systems-level understanding of which biological modalities—sequence, structure, or metabolic turnover—best predict their roles in disease states. We address this by integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes across four major disorders (AD, ALS, MS, and MDD). We identify 30 lncRNAs concordantly dysregulated across all pathologies, revealing two functionally distinct regimes: a "Reactive-Transition" class (e.g., RMST) and a "Global-Stress" class (e.g., LIFR-AS1). Notably, 14 of 15 pan-disease down-regulated lncRNAs originate from antisense/divergent loci of genes governing homeostatic motility, suggesting a unified mechanism for process retraction in reactive glia.

To interpret these signatures, we developed a multimodal AI framework that benchmarks the relative predictive power of pretrained sequence embeddings (RNA-FM) vs. sequence-derived turnover proxies. Our systematic ablation reveals a modality-dependent functional logic: sequence identity is best captured by transformer-based embeddings, whereas state transitions are significantly better discriminated by turnover features (AUC 0.64 vs 0.44). Furthermore, we define an architectural boundary for systems biology: at the scale of n=500 lncRNAs, simple feature concatenation outperforms complex cross-modal attention fine-tuning, providing a practical guideline for future multimodal architecture selection in low-N biological contexts.

We believe this work is a strong fit for the "Systems Frameworks" or "Resource" category of Cell Systems. It moves beyond a descriptive atlas by operationalizing lncRNA biology through a quantitative, modality-conditional framework. The study generalizes to a central question in systems biology: when do mechanistic features outperform learned representations?

The manuscript is ~5,100 words, with four main figures. All analysis code and the unified cross-disorder object are prepared for public release to facilitate community-driven lncRNA discovery.

We look forward to your feedback on whether this work aligns with the scope of Cell Systems.

Sincerely,

Hidenori Tani, Ph.D.
Yokohama University of Pharmacy
hidenori.tani@yok.hamayaku.ac.jp
```

---

## v1 → v2 Change Summary

| Change | Rationale |
|--------|-----------|
| Opening "I am writing to inquire" → "We are submitting a pre-submission inquiry" | より直接的・professional |
| 第1段落を biology → systems question で開始 | Cell Systems の論調に整合 |
| Gene symbol 列挙を class examples のみに pruning | 第1段落の 90 words を解放・editor の attention 確保 |
| "useful negative result" → "architectural boundary... practical guideline" | "lessons learned" framing で credibility 向上 |
| "natural fit because" → "strong fit for the 'Systems Frameworks' or 'Resource' category" | 雑誌固有の category 名を使用 |
| "I would greatly appreciate" → "We look forward to your feedback" | confident & standard tone |
| 連絡先省略（email のみ） | inquiry letter として簡潔に |

---

## ⚠️ 要解決事項（Stage 3 ChatGPT 前に確定すべき）

### 1. AUC 0.44 の科学的解釈
- results CSV を再確認
- 真値なら "decoupling" framing を採用
- 自己引用済の Tani 2025 JB Review が AI×lncRNA を扱っているので、参照可能か再考

### 2. "Systems Frameworks" or "Resource" カテゴリの確認
- Cell Systems 公式の article type に "Systems Frameworks" がカテゴリとして存在するか要確認（[Cell Systems article types](https://www.cell.com/cell-systems/article-types) 再アクセス）
- 存在しない場合は "Article" のみに修正

### 3. 連絡先の完全版
- v2 では email のみ。v3 (final) で住所・電話・ORCID を再追加するか判断

### 4. Subject Line 確定
- Gemini 提案: "Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic"
- 代替: "Pre-submission inquiry: Cross-disorder lncRNA atlas of human astrocytes (multimodal AI)"

---

## 次ステップ

1. **AUC 0.44 検証**（先生作業 or Claude側で results CSV 確認）
2. **Cell Systems article type 確認**（"Systems Frameworks" カテゴリ存否）
3. **Stage 3 ChatGPT polish** → v3 (final) 作成
4. **先生 final review** → docx化 → 木曜送信

私の即実行可能タスクは **(1) AUC 0.44 の results CSV 再検証** と **(2) Cell Systems article type 確認** です。続けますか？
