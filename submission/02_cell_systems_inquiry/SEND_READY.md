# 🚀 SEND-READY — Cell Systems Pre-submission Inquiry

**Date prepared**: 2026-05-12
**Status**: ✅ All artifacts ready for sending
**Final version**: v3.1 reconciled (Claude → Gemini → ChatGPT → reconciled)
**Decision**: A方針確定 (Inquiry先行・APC=0 routing)

---

## 📧 送信情報

| 項目 | 値 |
|------|-----|
| **送信先** | `systems@cell.com` |
| **From** | hidenori.tani@yok.hamayaku.ac.jp |
| **Subject** | Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders |
| **推奨送信時刻** | 2026-05-13 (水) 22:00 JST または 5-14 (木) 朝（Eastern US Thursday 朝の review window） |
| **想定返答** | 2026-05-15 (金) Friday close of business or 5-16 (土) |

---

## 📎 添付ファイル（3件）

すべて [docx/](docx/) と [figures/](figures/) フォルダに格納済。

| # | ファイル | 内容 | サイズ |
|---|---------|------|-------|
| 1 | [docx/Tani_CellSystems_Inquiry_v3.1.docx](docx/Tani_CellSystems_Inquiry_v3.1.docx) | Inquiry letter 本体 (325 words) | 38KB |
| 2 | [docx/Tani_CellSystems_Inquiry_TitleAbstract.docx](docx/Tani_CellSystems_Inquiry_TitleAbstract.docx) | Title + Abstract (130 words・150 word limit OK) | 37KB |
| 3 | [docx/Tani_CellSystems_Inquiry_FigureLegends.docx](docx/Tani_CellSystems_Inquiry_FigureLegends.docx) | Figure 1–4 legends (~200-280 words each) | 39KB |
| 4 | [figures/all_figures.pdf](figures/all_figures.pdf) | 4 compound figures (1 PDF, 4 pages) | 408KB |

**注**: Inquiry email 本文は v3.1 docx の Subject line 以外をペーストするだけ。docx そのものを添付するか、本文ペースト＋title/abstract/figures のみ添付するか、いずれも慣行的に許容。

---

## 📝 Email 送信時の手順

### 推奨フォーマット

```
To: systems@cell.com
From: hidenori.tani@yok.hamayaku.ac.jp
Subject: Pre-submission Inquiry: Multimodal Framework for lncRNA Functional Prediction Across Disorders

[Body = v3.1 letter content, paste from Tani_CellSystems_Inquiry_v3.1.docx]

Attachments:
- Tani_CellSystems_Inquiry_TitleAbstract.docx
- Tani_CellSystems_Inquiry_FigureLegends.docx
- all_figures.pdf
```

### Email body — v3.1 final（ペースト用）

```
Dear Cell Systems Editors,

We submit a pre-submission inquiry for our manuscript "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions," which addresses a systems-level question: which biological modalities—sequence, structure, or metabolic turnover—best predict lncRNA roles in disease states?

By integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder, we identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four disorders. These resolve into two functional regimes: a "Reactive-Transition" class (e.g., RMST) and a "Global-Stress" class (e.g., LIFR-AS1). Notably, 14 of 15 pan-disease down-regulated lncRNAs originate from antisense or divergent loci of genes governing astrocyte–neuron contact and motility, suggesting a unified loss-of-regulation mechanism for the process retraction documented in reactive glia.

To interpret these signatures, we developed a multimodal AI framework benchmarking pretrained sequence embeddings (RNA-FM) against sequence-derived turnover proxies. Systematic ablation reveals a modality-dependent functional logic: sequence embeddings best capture lncRNA identity, whereas turnover features alone discriminate state transitions (5-fold CV AUC 0.64 ± 0.08 vs 0.44 ± 0.07; the latter at chance level, indicating a decoupling of primary sequence from state-transition prediction). Furthermore, at n = 500 lncRNAs, simple feature concatenation outperforms cross-modal attention fine-tuning, defining an architectural boundary for multimodal lncRNA prediction in low-N biological contexts.

This study fits the Cell Systems Article category by operationalizing lncRNA biology through a quantitative, modality-conditional framework, moving beyond descriptive atlases. It directly addresses a central systems-biology question: when do mechanistic features outperform learned representations of sequence?

The manuscript is approximately 5,000 words with four main figures, within the journal's Article format. All analysis code and the unified cross-disorder data object are prepared for public release with anonymous reviewer access during peer review.

We welcome your feedback on whether this work fits the scope of Cell Systems.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
601 Matano-cho, Totsuka-ku, Yokohama 245-0066, Japan
Tel: +81-45-859-1300
Email: hidenori.tani@yok.hamayaku.ac.jp
```

---

## ✅ 送信前 final checklist

- [ ] **v3.1 docx を最終目視確認**（Tani_CellSystems_Inquiry_v3.1.docx）
- [ ] **Figure legends の数値確認**（全 AUC, donor counts, lncRNA names）
- [ ] **Title + Abstract docx 確認**
- [ ] **all_figures.pdf を Preview で開いて 4 page あるか確認**
- [ ] **送信先 systems@cell.com を再確認**（公式 [Cell Systems Information for Authors](https://www.cell.com/cell-systems/information-for-authors)）
- [ ] **送信タイミング**: Eastern US Thursday 朝までに到着するよう Wednesday EOD JST
- [ ] **送信後の控え**: 送信した email を archive folder に保管

---

## 📦 ファイル構成（02_cell_systems_inquiry 配下）

```
02_cell_systems_inquiry/
├── SEND_READY.md                           ← このファイル
├── 00_INDEX.md                             ← 全体目次
├── 01_decision_memo.md                     ← A方針 (Inquiry先行) 確定
├── 02_format_compliance_check.md           ← Cell Systems format 適合チェック
├── 03_inquiry_email.md                     ← v1 (Claude)
├── 03_inquiry_email_v2_gemini.md           ← v2 (Gemini polish)
├── 03_inquiry_email_v2.1_pre_stage3.md     ← v2.1 (factual corrections)
├── 03_inquiry_email_v3_chatgpt.md          ← v3 (ChatGPT raw・参考)
├── 03_inquiry_email_v3.1_reconciled.md     ← v3.1 ⭐ 最終版（採用）
├── 04_cover_letter.md                      ← Full submission用（次stage）
├── 05_reviewers_list.md                    ← reviewer候補（先生検証必要）
├── 06_polish_plan.md                       ← 3段階polish 計画＋prompts
├── 07_figures_with_legends.md              ← legends + assembly notes
├── 08_chatgpt_polish_blocker.md            ← API key issue 解決（解消済）
├── build_docx.py                           ← docx 生成スクリプト
├── docx/                                   ← ⭐ 送信用 docx 3点
│   ├── Tani_CellSystems_Inquiry_v3.1.docx
│   ├── Tani_CellSystems_Inquiry_TitleAbstract.docx
│   └── Tani_CellSystems_Inquiry_FigureLegends.docx
└── figures/                                ← ⭐ 送信用 figure package
    ├── Figure_1_compound.{png,pdf}
    ├── Figure_2_compound.{png,pdf}
    ├── Figure_3_compound.{png,pdf}
    ├── Figure_4_compound.{png,pdf}
    └── all_figures.pdf                     ← 添付用 4-page PDF
```

---

## 🔄 想定される編集者レスポンスシナリオ

### Positive（scope内・full submission 推奨）
→ 即座に full submission 準備に移行：
1. STAR Methods 再構成（既存 methods → Cell Press STAR 形式）
2. Resource Availability セクション追加
3. Acknowledgments / Author Contributions / Declarations 追加
4. References を Cell Press 形式へ
5. Cover letter v3 polish（[04_cover_letter.md](04_cover_letter.md) 元）
6. Suggested / Excluded reviewers リスト確定（[05_reviewers_list.md](05_reviewers_list.md)）
7. GitHub repo private + reviewer link 準備
8. Editorial Manager 投稿

### Negative（scope外・specialist journal 推奨）
→ 24時間以内に次誌へ pivot：
- **Brain** (IF~14, hybrid, neurology specialty)
- **Acta Neuropathologica** (IF~12, hybrid, neurodegeneration)
- **Molecular Psychiatry** (IF~11, hybrid, MDD 軸 pivot)

### Mixed / 質問あり
→ 個別対応・追加情報提供

### 2週間応答なし
→ リマインドせず pivot

---

## 📚 関連 memory

- [project_astrocyte_lncrna_paper_submission.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/project_astrocyte_lncrna_paper_submission.md) — 投稿状況 memory（要更新）
- [feedback_high_impact_paper_workflow.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md) — TiBS流 3 段階 polish 実証
- [feedback_manuscript_reference_verification.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md) — 自己引用 PubMed/DOI 全件検証
- [feedback_credential_inspection_redact.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_credential_inspection_redact.md) — API key redact 遵守

---

## ⏰ Timeline（再確認）

| 日付 | アクション |
|------|-----------|
| **2026-05-12 (火)** | ✅ パッケージ完成（v3.1 + docx + figures + SEND_READY） |
| 2026-05-13 (水) | 先生 final review・docx 目視確認・必要に応じ微修正 |
| **2026-05-14 (木) 朝（JST）** | Cell Systems editorial office へ email 送信 |
| 2026-05-15 (金) | 内藤記念奨励金 学内提出（並走） |
| 2026-05-16 (金/土) | Cell Systems Friday response 受信予定 |
| 2026-05-29 (金) | 内藤記念奨励金 財団提出（並走） |
