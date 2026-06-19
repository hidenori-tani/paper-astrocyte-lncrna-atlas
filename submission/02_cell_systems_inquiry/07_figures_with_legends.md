# Figures with Legends — Cell Systems Pre-submission Inquiry Package

**Date**: 2026-05-12
**Status**: 全主要図（4 main + 1 overview）生成済・Inquiry 送信レベル
**図ファイル場所**: `manuscript/v1_draft/figures/`
**形式**: PNG (preview) + TIF LZW-compressed (submission-grade)

---

## 図一覧（送信パッケージ用）

| Figure | Panel | File (PNG/TIF) | Status | 質的評価 |
|--------|-------|---------------|--------|---------|
| **Fig 1** | a (integration schematic) | `Fig1a_integration_schematic.{png,tif}` | ✅ | Cohort metadata 明示・clean |
| Fig 1 | b (DE counts per disorder) | `Fig1b_DE_counts.{png,tif}` | ✅ | UP/DOWN bidirectional・disorder ordering clear |
| Fig 1 | c (DOWN/UP ratio) | `Fig1c_DOWN_UP_ratio.{png,tif}` | ✅ | LZW TIF 確認済 |
| Fig 1 | d (pan-NI core heatmap, top 25) | `Fig1d_panNI_heatmap.{png,tif}` | ✅ | log2FC color scale・concordance ordering |
| **Fig 2** | a (g:Profiler enrichment) | `Fig2a_GO_enrichment.{png,tif}` | ✅ | Motility/Locomotion top・Sox-10 motif highlighted |
| Fig 2 | b (lncRNA-host network) | `Fig2b_lncRNA_host_network.{tif}` | ✅ | LZW TIF |
| **Fig 3** | c (volcano DAA) | `Fig3c_volcano_DAA.{png,tif}` | ✅ | RMST/LINC01515/MEF2C-AS1/LINC02328 labeled |
| Fig 3 | d (MIR4300HG paradox) | `Fig3d_MIR4300HG_by_supertype.{png,tif}` | ✅ | Astro_6-SEAAD lowest highlighted |
| **Fig 4** | overview (F5 architecture) | `Fig4overview_F5_architecture.{png,tif}` | ✅ | Identity vs State Transition 概念図 |
| Fig 4 | b (Task 1 ablation) | `Fig4b_task1_ablation.{png,tif}` | ✅ | n=500・GBC・chance line・ranked |
| **Fig 4** | c (Task 3 DAA ablation) ⭐ | `Fig4c_task3_DAA_ablation.{png,tif}` | ✅ | **Inquiry 中核図**・Turnover wins・RNA-FM at chance |
| Fig 4 | d (M5 vs M6 negative result) | `Fig4d_M5_vs_M6.{png,tif}` | ✅ | Δ=-0.119・fold dots・"Simple > Complex" |

⭐ = Inquiry letter で言及される claim を直接支える図

---

## Figure Legends — Inquiry-grade（200-250 words each）

### Figure 1. Cross-disorder atlas of human cortical astrocyte long non-coding RNAs.

**(a)** Schematic of the four-disorder single-nucleus RNA-sequencing integration. Four publicly available human cortical datasets — SEA-AD MTG for Alzheimer's disease (AD; 88 donors, 70,009 astrocytes), C9-ALS frontal cortex for amyotrophic lateral sclerosis (ALS; 13 donors, 11,618 astrocytes), GSE277430 cortex/white matter for multiple sclerosis (MS; 23 samples, 14,400 astrocytes), and GSE262854 amygdala for major depressive disorder (MDD; 12 patients pooled, 2,065 astrocytes) — were uniformly reprocessed and integrated. Following batch correction and quality filtering, the unified cross-disorder atlas contains 97,692 cortical astrocytes from 136 donors. **(b)** Number of long non-coding RNAs (lncRNAs) significantly differentially expressed (cell-level Wilcoxon, FDR<0.05) per disorder, separated by direction (orange: UP in disease; blue: DOWN). Down-regulation predominates across all four disorders, increasingly so with neuroinflammatory acuity. **(c)** Per-disorder ratio of DOWN to UP differentially expressed lncRNAs, ordered AD<ALS<MS<MDD. **(d)** Heatmap of the top 25 pan-neuroinflammation core lncRNAs (rows, ordered by cross-disorder concordance) across four disorders (columns). Color encodes log2 fold change (disease vs control); blue = down, red = up. The DAA-specific class (e.g., RMST, MEF2C-AS1, LINC01515) and globally-suppressed class (e.g., LIFR-AS1, ARHGAP5-AS1) are visible as distinct clusters.

---

### Figure 2. Pan-neuroinflammation lncRNAs target astrocyte–neuron contact and motility regulators.

**(a)** g:Profiler functional enrichment of the sense-gene partners of the pan-neuroinflammation core lncRNA panel. x-axis: -log10(adjusted P). Dot size: number of enriched genes. Dot color: source category (blue = GO Biological Process; green = GO Cellular Component; yellow = miRNA target; gray = transcription factor motif). Cell motility, locomotion, cell-cell junction, and the Sox-10 transcription factor motif dominate the top-ranked terms, providing a coherent biological interpretation for the loss of antisense and divergent regulators in reactive astrocytes. Red dashed line: FDR=0.05 threshold. **(b)** Network visualization of pan-neuroinflammation core antisense and divergent lncRNAs (gray nodes) and their sense-gene partners (colored by functional category: blue, cell motility; orange, intercellular junction; green, transcription factor). Edges represent sense-antisense or divergent locus relationships. Fourteen of fifteen strongly down-regulated pan-neuroinflammation lncRNAs originate from antisense or divergent loci of genes governing homeostatic astrocyte function — suggesting a unified loss-of-regulation mechanism for the process retraction documented in reactive astrocytes.

---

### Figure 3. Two molecular regimes: DAA-specific reactive markers versus globally-suppressed pan-neuroinflammation lncRNAs.

**(a)** Disease-associated astrocyte (DAA) proportion expansion in dementia donors (n=42) versus normal donors (n=46) from the SEA-AD cohort. Box plots show donor-level DAA fraction; Mann-Whitney one-sided P. DAA expansion of 1.78x in dementia confirms the reactive-state expansion expected in disease cortex. **(b)** Heatmap of pan-neuroinflammation core lncRNA expression across six astrocyte supertypes (Astro_1 through Astro_6-SEAAD). The DAA-specific class clusters together with reactive-state expression patterns; the globally-suppressed class shows uniformly low expression across supertypes. **(c)** Volcano plot of lncRNA differential expression in Astro_6-SEAAD (DAA-equivalent) versus other supertypes. Significantly down-regulated lncRNAs in DAA are highlighted in blue, up-regulated in orange. The DAA-specific class members (RMST, LINC01515, MEF2C-AS1, LINC02328) are explicitly labeled. **(d)** MIR4300HG paradox: although MIR4300HG is up-regulated disease-wide at the bulk-disorder level, its mean expression is lowest in Astro_6-SEAAD (orange bar) — illustrating why DAA-supertype-resolved analysis is essential to distinguish reactive-state-specific signals from confounded bulk-level patterns.

---

### Figure 4. F5 multimodal AI framework reveals task-specific modality effectiveness.

**(a)** F5 architecture overview. Three input modalities — (1) Sequence: pretrained RNA-FM 640-dimensional mean-pooled embeddings (Chen et al. 2022); (2) Structure: ViennaRNA RNAfold-derived features (MFE and paired ratio, 4 dimensions); (3) Turnover proxy: GC content and log-length (2 dimensions, BRIC-seq-motivated) — are fused either by simple feature concatenation (M5: GradientBoostingClassifier; AUC 0.598) or by cross-modal attention fine-tuning of RNA-FM (M6; AUC 0.479). Two prediction tasks are evaluated by a shared classifier head: Pan-NI vs Negative, and DAA-specific vs Global. **(b)** Task 1 (Pan-NI vs Negative; n=500) ablation results. Mean ± SD AUC over 5-fold CV; GradientBoosting classifier. RNA-FM sequence embeddings rank highest among single modalities (AUC 0.593); F5 Full and F5+k-mer match this performance. Turnover proxy alone provides no signal for this task (AUC 0.481). **(c)** Task 3 (DAA-specific vs Globally-suppressed; n=250) ablation results. Turnover proxy alone is the strongest single modality (AUC 0.6375 ± 0.080), significantly above chance; RNA-FM, by contrast, performs at chance level (AUC 0.4443 ± 0.071; 95% CI includes 0.5), indicating a decoupling of primary sequence from state-transition discrimination. **(d)** Cross-modal attention fine-tuning (M6) underperforms the simple feature concatenation baseline (M5) at n=500 (Δ = -0.119; M6 individual fold AUCs shown as dots). This boundary-defining negative result delineates the practical scale at which complex multimodal architectures fail to outperform simple alternatives in lncRNA functional prediction.

---

## Inquiry 送信パッケージ — 添付候補

Cell Systems Inquiry には以下を添付：

### 候補A（推奨・最小限）
1. **Inquiry email** (v3 final・本文として)
2. **Figures PDF**: Fig 1, Fig 2, Fig 3, Fig 4 を 4 ページにまとめた PDF
3. **Figure legends**: Word ファイル化 or PDF 末尾に追加

### 候補B（拡張）
1. Inquiry email
2. Figures PDF
3. Figure legends Word
4. **Title + Abstract** Word（149 words 版・[01_title_abstract.md](../../manuscript/v2_polished/01_title_abstract.md)）

### 候補C（最大）
B + **Resource summary 1 page**（lncRNA atlas の community resource としての価値説明）

→ **推奨は B**：Inquiry 標準（title + abstract + figures + legends）の完全形

---

## Compound Figure 組み立て計画

各 Figure を 1 ページの compound figure として組み立てる必要あり。現状は個別 panel ファイル。

### 推奨アプローチ

**Option 1（最速・5/13 中）**: Python（matplotlib `gridspec`）で compound figure を生成
- Fig 1: a (top, wide) + b/c (middle row) + d (bottom)
- Fig 2: a (left) + b (right)
- Fig 3: c (top) + d (bottom) — Fig3a/b は省略可（Inquiry レベル）
- Fig 4: overview (top, wide) + b/c (middle row) + d (bottom)

**Option 2（手動・1-2時間）**: Adobe Illustrator / Inkscape で配置
- より柔軟だが時間コスト大

**Option 3（最簡）**: 各 panel を個別 page で PDF 結合（Inquiry 段階としては許容範囲）
- pdftk or PyPDF2 で結合
- legend は別ファイル

→ **推奨は Option 1**：M6 polish 時に再生成するため、Inquiry 用は最速の compound 自動生成。

---

## 次のアクション

1. **Compound figure 自動生成スクリプト**を `code/08_figures/inquiry_compound.py` として作成
2. **Figure legends Word化**（python-docx で出力）
3. **Send-ready package** を 02_cell_systems_inquiry/ 配下に集約

ChatGPT polish の方針（key invalid のため）：
- A. 先生に手動で ChatGPT (web版) で実行いただく
- B. `llm keys set openai` で新キー設定後、再実行
- C. v2.1 のまま送信（Stage 3 省略）

どれにしますか？
