# Stage 3 ChatGPT Polish — API Key Issue & Manual Route

**Date**: 2026-05-12
**Issue**: `llm` CLI に保存された OpenAI API key が invalid (401 error)
**Status**: Blocker・先生の判断待ち

---

## 状況

`llm` CLI 経由で ChatGPT-4o polish を試みたところ：

```
Error code: 401 - {'error': {'message': 'Incorrect API key provided:
sk-proj-***...***438A. You can find your API key at https://platform.openai.com/account/api-keys.',
'type': 'invalid_request_error', 'code': 'invalid_api_key', 'status': 401}}
```

→ 既存キーは expired/rotated/invalid。

---

## 選択肢（先生の判断必要）

### A. ChatGPT Web 版で手動実行（推奨・最速）

1. ChatGPT (chat.openai.com) を開く
2. **GPT-4o** または **o1** モデルを選択
3. 下記の prompt をペースト
4. 出力を保存し、私が v3 として組み込む

**Prompt**（コピペ用）：

```
You are Dr. ChatGPT, a senior editorial polish specialist with experience finalizing pre-submission inquiries for Cell Press journals (Cell, Cell Systems, Molecular Cell, Cell Reports).

You are receiving a pre-submission inquiry letter for Cell Systems that has already been through:
- Stage 1: Claude initial draft (v1)
- Stage 2: Gemini independent review (v2) — substantial reframing toward Cell Systems voice
- Stage 2.1: Factual corrections (AUC interpretation with confidence intervals; article category corrected to "Article"; word count aligned to 5,000-word Cell Systems Article limit)

Your task is the FINAL editorial polish (v2.1 → v3) before sending to Cell Systems editorial office.

CONTEXT:
- Author: Hidenori Tani, PhD, Associate Professor, Yokohama University of Pharmacy
- Submission: pre-submission inquiry to Cell Systems
- Editor response expected: Friday close of business (Eastern US)
- Previous Nature Neuroscience inquiry was rejected with "more appropriate for a specialist journal than for the broad readership"
- AUC numbers are VERIFIED from underlying CSV: Turnover proxy 0.6375 ± 0.080, RNA-FM 0.4443 ± 0.071 (5-fold CV)
- The interpretation "indistinguishable from chance" is scientifically correct (95% CI of RNA-FM AUC includes 0.5)

FOCUS POINTS FOR YOUR POLISH:

1. CONCISION: Tighten every sentence. Cell Systems editors read fast. Current length 343 words; target range 280-340 words.

2. VERB ECONOMY: Replace nominalizations with active verbs ("performed an analysis of" → "analyzed"). Eliminate "we believe", "we found that", "in order to".

3. CELL SYSTEMS EDITORIAL VOICE: Direct, quantitative, modality-conditional, mechanism-aware. Cell Systems values:
   (i) explicit treatment of uncertainty
   (ii) generalizable methodological contributions
   (iii) community resource framing
   (iv) negative/boundary results as positive contributions

4. OPENING SENTENCE: Currently "We are submitting a pre-submission inquiry for our manuscript..." — Is this strong enough, or should it begin with the scientific gap? Propose alternative if appropriate.

5. CLOSING SENTENCE: Currently "We look forward to your feedback on whether this work aligns with the scope of Cell Systems." — Professional and confident enough?

6. AUC FRAMING: The phrase "5-fold CV AUC 0.64 ± 0.08 vs 0.44 ± 0.07; the latter is indistinguishable from chance, indicating a decoupling of primary sequence from state-transition prediction" — Is this scientifically precise yet still attention-grabbing? Suggest alternative phrasings.

7. SUBJECT LINE: Currently "Inquiry: Multimodal AI framework for cross-disorder lncRNA functional logic" — Propose 2 alternatives and rank all 3.

8. STRUCTURAL FLOW: Are paragraph transitions natural? Could any paragraph be merged or split?

OUTPUT FORMAT:

## v3 Polished Letter
[Complete polished email body, including Subject and Sincerely closing]

## v2.1 → v3 Change Log
[Markdown table: Original | Revised | Rationale]

## Subject Line Recommendations
[Ranked list of 3 candidates with one-line rationale each]

## Optional Improvements Beyond Polish
[Any structural suggestions that go beyond polish but might be worth considering]

INPUT (v2.1):
---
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
---
```

### B. 新 OpenAI API key を `llm` CLI に設定（私が再実行）

```bash
llm keys set openai
# プロンプトで新 key を入力
# 終了後、私が cat /tmp/chatgpt_stage3_polish_prompt.txt | llm -m chatgpt-4o を再実行
```

→ key 操作には先生のキーボード入力が必要（私からは redact ルールに従い直接見ない）

### C. v2.1 のまま送信（Stage 3 省略）

v2.1 は既に：
- v1 (Claude Stage 1) → v2 (Gemini Stage 2) を経て高品質
- 重大な事実誤りは修正済（AUC framing・article category・word count）
- 343 words = Cell Systems Inquiry の standard range 内
- Memory の [feedback_high_impact_paper_workflow.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md) では 3 段階推奨だが、TiBS 投稿後の経験で「2 段階で十分」と先生が判断した場合は OK

→ ただし Stage 3 で得られる追加価値（concision・verb economy・subject line ranking）は失われる

---

## 推奨

**A. ChatGPT Web 版で手動実行**を推奨。

理由：
- 先生の作業負担 5-10 分（prompt コピペ → 出力受け取り）
- Stage 3 polish の質が最も高い（GPT-4o / o1 直接利用）
- API key 操作不要・セキュリティ的にクリーン
- 結果を私が即組み込み可能

**作業手順**：
1. ChatGPT Web を開く
2. 上記 prompt 全文をコピペ
3. 出力を保存 → 私に渡す（テキスト貼り付け or ファイル経由）
4. 私が v3 final を作成・docx 化

---

## 並行作業状況（私側）

ChatGPT polish 待機中も以下を並行で進めます：

- ✅ 全主要図の品質確認（完了）
- ✅ Figure legends 作成（完了 — [07_figures_with_legends.md](07_figures_with_legends.md)）
- ⏳ Compound figure 自動生成スクリプト作成
- ⏳ Send-ready package 集約（docx化・PDF結合）

→ ChatGPT polish 結果到着次第、v3 を反映して最終 docx を完成させます。
