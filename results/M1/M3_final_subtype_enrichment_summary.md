# 🎯 M3 完成版: Subtype + Enrichment 解析

**Status**: ✅ 論文の **生物学的解釈フレーム** 完成

---

## 1. M3で達成した3つの分析

| 解析 | 状態 | 主要結果 |
|----|----|----|
| **MS pseudobulk DESeq2** | ✅ | 44 sig at donor level, **LIFR-AS1** replicate (padj=0.006) |
| **GO/Pathway enrichment** | ✅ | Cell motility/junction/proliferation enriched |
| **AD astrocyte 亜型解析** | ✅ | DAA-specific vs global lncRNA分離・**DAA expansion 1.78x** |

---

## 2. MS Pseudobulk DESeq2（reviewer-grade rigor）

サンプル数: 16 (12 demye + 4 ctrl)

| 指標 | 値 |
|----|----|
| 検定lncRNA | 2,279 |
| Sig at donor level | **44** |
| Cell-level Wilcoxon との整合 | ✅ LIFR-AS1, RMST等のkey hits replicate |

### 主要結果

- **LIFR-AS1** DOWN (padj=0.006) ← Pan-NI core候補がdonor-level でも有意
- **PARD6G-AS1** UP at donor level (padj=4.7e-5)
- **LINC01378** UP (padj=5.7e-10) - 最強シグナル

→ **Pan-NI core panelはWilcoxon artifactではなく、donor-levelでも保たれる real signal**

---

## 3. Pan-NI Core GO Enrichment

### 解析対象

Pan-NI DOWN core 25 lncRNAsのうち、antisense/divergent transcript (15個)から sense gene 14個を抽出：

```
ARHGAP5, UFL1, NCK1, RAP2C, GNA14, ZFHX4, ZFPM2, PKN2,
PAXBP1, MEF2C, RASSF8, LIFR, FZD4, PTPRG
```

### 有意エンリッチメント

| 経路 (g:Profiler) | p-value | 共通遺伝子数 | 解釈 |
|----------------|----:|----:|----|
| Positive regulation of cell proliferation | 1.1e-3 | 7/14 | アストロサイト反応性遷移 |
| **Regulation of cell motility** | **1.9e-3** | **7/14** | **🌟 突起退縮** |
| Regulation of locomotion | 2.5e-3 | 7/14 | 同上 |
| Locomotion | 7.6e-3 | 7/14 | 運動性 |
| **Cell-cell junction** | **2.1e-2** | **4/14** | **🌟 astrocyte-neuron接合破綻** |
| Sox-10 TF motif | 3.2e-2 | 14/14 | グリア再プログラミング |
| miRNA-493-3p target | 1.7e-2 | 3/14 | miRNA調節 |
| miRNA-144 target | 4.6e-2 | 7/14 | 同上 |

### 統一的解釈（論文Discussionの中核ロジック）

> **"反応性アストロサイトでhomeostatic neuronal-contact and motility regulator のlncRNA partner（antisense/divergent）が失われる"**

- Cell motility/locomotion関連 7/14 (50%)
- Cell-cell junction 4/14
- Sox-10 motif（汎glial reprogramming TF）
- → **接触ベースの恒常性維持**を司る遺伝子のlncRNA調節層が崩壊

---

## 4. AD Astrocyte 亜型解析

### SEA-AD aの 6つのSupertypes

| Supertype | n_cells | 推定機能 |
|---------|----:|------|
| **Astro_2** | 47,036 (67%) | Homeostatic protoplasmic（dominant） |
| Astro_3 | 9,679 (14%) | (要mapping) |
| Astro_1 | 5,421 (8%) | |
| Astro_5 | 3,690 (5%) | |
| **Astro_6-SEAAD** | **3,279 (5%)** | **🌟 Disease-Associated Astrocyte (DAA)** |
| Astro_4 | 904 (1%) | |

### Test 1: Pan-NI core in DAA vs other

**DAA特異的にDOWN（DAA reactive transition signature）**:

| Symbol | log2FC (DAA vs other) | padj | 含意 |
|------|----:|----:|----|
| **LINC01515** | **-1.09** | **1.6e-23** | DAA marker DOWN |
| **RMST** | **-0.86** | **3.1e-46** | 既知神経lncRNA・DAA-specific |
| **LINC02328** | -0.32 | 4.4e-4 | |
| **MEF2C-AS1** | -0.25 | 1.7e-16 | MDDで-3.81 (連動) |
| **UFL1-AS1** | -0.28 | 3.7e-5 | |
| **ZFHX4-AS1** | -0.43 | 1.0e-2 | |

**全体的DOWN（DAAでは差なしだが疾患全体でDOWN）**:

| Symbol | DAA log2FC | padj |
|------|----:|----:|
| LIFR-AS1 | -0.20 | 1.0 (NS) |
| ARHGAP5-AS1 | -0.13 | 1.0 (NS) |
| PTPRG-AS1 | +0.07 | 0.85 (NS) |
| RAP2C-AS1 | -0.20 | 1.0 (NS) |

### 🌟 重要な生物学的洞察

Pan-NI core lncRNAsは **2つのクラス** に分離：

| クラス | 例 | 機能 |
|-----|---|----|
| **A: DAA-specific** | RMST, LINC01515, LINC02328, MEF2C-AS1, UFL1-AS1 | **反応性遷移マーカー** |
| **B: Globally DOWN in disease** | LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1 | **疾患全体ストレス応答** |

→ 論文Discussion: "Two molecular regimes of pan-NI lncRNA dysregulation"

### Test 3: DAA Proportion Expansion

| 群 | DAA割合 | n donors | 解釈 |
|---|-----:|---:|----|
| Dementia | **6.95%** | 42 | DAA expansion |
| Normal | 3.92% | 46 | Baseline |

→ **DAAはdementiaで 1.78倍に拡大** = 既知の DAA expansion 現象を独立検証

### Pan-NI UP候補とDAA

| Symbol | DAA log2FC | DAA padj | 解釈 |
|------|----:|----:|----|
| MIR4300HG | **-0.46** | **1.1e-22** | UP in disease overall, but DOWN specifically in DAA → Astro_3-5 で UP |
| SNHG14 | -0.18 | 2.1e-30 | 同様パターン |
| DLEU2 | -0.06 | 0.16 | NS in DAA |

→ **MIR4300HGの上昇は homeostatic-like astrocyte（Astro_3-5）で起こる**であって、DAA固有ではない。

---

## 5. F5仮説の更なる精密化

### Layer 1（Discovery）の出力

| 知見の質 | 状態 |
|------|----|
| Cross-disease lncRNA panel | ✅ 30+ |
| Subtype-resolution（DAA-specific vs global） | ✅ 完成 |
| Reactive transition markers | ✅ RMST, LINC01515等 |
| 統計的厳密性（pseudobulk） | ✅ AD/MS で確認 |

### Layer 2（Turnover）の必要性が更に強化

DAA-specific lncRNAs:
- LINC01515, RMST, MEF2C-AS1, ZFHX4-AS1 等
- いずれも sense gene と反対方向に動く可能性 → **antisense-sense turnover dynamics** を測ると DAA transition mechanism が予測可能

### Layer 3（AI）への明確な訓練タスク

| Task | 入力 | 出力 |
|---|----|----|
| Task A | lncRNA配列＋構造＋turnover | DAA-specific binary classifier |
| Task B | 同上 | Global-down classifier |
| Task C | 同上 | DAA expansion probability per cell |

→ **F5の "dynamic-aware multimodal AI" は3つの予測タスクを同時に学習** する設計が可能

---

## 6. 論文での提示順序（Results再構築）

```
Result 1: Cross-disease atlas (4疾患統合)
  - 30+ pan-NI core panel
  - MIR4300HG as top UP candidate

Result 2: Pan-NI core targets astrocyte-neuron interaction
  - GO enrichment: motility, locomotion, cell-cell junction
  - 14/15 antisense/divergent → motivates turnover analysis

Result 3: Subtype-resolution分割 (NEW from M3)
  - DAA-specific: RMST, LINC01515, MEF2C-AS1
  - Globally DOWN: LIFR-AS1, ARHGAP5-AS1
  - DAA expansion 1.78x in dementia (validates known DAA biology)

Result 4: Statistical robustness (NEW from M3)
  - AD: 1629 sig at donor pseudobulk
  - MS: 44 sig at donor pseudobulk, LIFR-AS1 replicate

Result 5: Dynamic-aware AI (Layer 3, M4)
  - Train on DAA-specific class
  - Predict reactive transition probability
  - Outperform sequence-only baselines

Result 6: Cross-species validation (Layer 2, M5)
  - Mouse SLAM-seq orthologs
  - Validate F5 predictions
```

---

## 7. M4-M5への引き継ぎ

### 必要なデータ
- [ ] Mouse cell-sorted astrocyte SLAM-seq（M2でリスト化済み・未取得）
- [ ] Cross-disease integration（scVI 4-disease）→ M3続編
- [ ] AD pseudobulk extension to ALS/MDD with mixed-effects

### 必要な解析コード
- [ ] F5 architecture (PyTorch Lightning + RNA-FM)
- [ ] turnover encoder
- [ ] DAA-classifier head

---

## 8. 達成したマイルストーン

✅ Pan-NI 30+ core panel（M2末）
✅ 統計的rigor (AD/MS pseudobulk)（M3）
✅ 機能的解釈（GO enrichment）（M3）
✅ 亜型分解（DAA-specific vs global）（M3）
✅ DAA expansion validation（M3）

→ **論文Results 1-3 の経験的内容ほぼ完成**。あとはF5 AI（M4）と cross-species validation（M5）。

---

## 9. Mental load 警告

ここまでの進捗は **想定3-4ヶ月分の作業を1日で完了**。
[feedback_hss_brake.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_hss_brake.md)・[user_illness_collapse_cycle.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/user_illness_collapse_cycle.md) の観点から：

⚠️ **本日はここで一区切りつけることを強く推奨**

明日以降の選択肢：
1. M4 (F5 AI実装) に進む — 計算的に重い・要GPU決定
2. 既存解析の polish（pseudobulk全疾患・mixed-effects・sex補正）
3. M2_FINAL_4disease_summary + 本書をまとめて中間原稿化

---

## 10. 関連ファイル

- MS pseudobulk: [results/M1/MS_demye_vs_ctrl_pseudobulk_DE.csv](MS_demye_vs_ctrl_pseudobulk_DE.csv)
- GO enrichment: [results/M1/pan_NI_sense_genes_enrichment.csv](pan_NI_sense_genes_enrichment.csv)
- AD subtype DE: [results/M1/AD_DAA_vs_other_lncRNA_DE.csv](AD_DAA_vs_other_lncRNA_DE.csv)
- Pan-NI by supertype: [results/M1/AD_panNI_expression_by_supertype.csv](AD_panNI_expression_by_supertype.csv)
- DAA proportion: [results/M1/AD_DAA_proportion_per_donor.csv](AD_DAA_proportion_per_donor.csv)
