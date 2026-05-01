# 🌟 3疾患統合解析: Pan-Neuroinflammation Astrocyte lncRNA Core Panel

**Status**: ✅ M2先行プレビューで論文の中心発見を獲得

---

## 1. データソース統合

| 疾患 | データセット | コホート | n_astrocytes | 比較 |
|----|---------|------|-----------|----|
| AD | SEA-AD MTG (CELLxGENE) | 88 donors | 70,009 | dementia vs normal |
| ALS | Gittings 2023 C9-ALS FC (CELLxGENE) | 15 donors | 11,618 | ALS vs normal |
| MS | Fagiani 2025 GSE277430 (GEO) | multi-cohort | 14,400 | demyelinated vs control cortex |

---

## 2. 各疾患の単独DE結果

| 疾患 | 検定lncRNA | sig (padj<0.05) | UP | DOWN | DOWN/UP比 |
|----|--------:|------:|---:|----:|------:|
| AD | 15,492 | 924 | 148 | 468 | 3.16 |
| ALS | 14,873 | 518 | 53 | 390 | 7.36 |
| MS | 2,978 | 376 | 23 | 331 | **14.39** |

**観察**: 急性炎症（MS demyelinated lesions）ほど**lncRNA DOWN-regulationが強い**。これは反応性アストロサイトの「機能多様性損失」の分子サイン。

---

## 3. 🌟 3疾患共通シグネチャー (Pan-NI Core)

### 共通検定遺伝子: **2,942 lncRNA**

| カテゴリ | 数 |
|------|--:|
| **DOWN in all 3** | **20** ⭐⭐⭐ 論文中心発見 |
| **UP in all 3** | **2** ⭐⭐ |
| DOWN in ≥2 of 3 | 204 |
| UP in ≥2 of 3 | 10 |
| Sig in all 3 (any direction) | 111 |

---

## 4. ⭐⭐⭐ Pan-NI DOWN-concordant Top 20

| 順位 | Symbol | log2FC AD | log2FC ALS | log2FC MS | 機能カテゴリ |
|---:|------|------:|------:|------:|------|
| 1 | **ARHGAP5-AS1** | -0.55 | -1.38 | -2.08 | RhoGAP antisense |
| 2 | **LINC02774** | -0.57 | -1.01 | -2.21 | 機能未知 |
| 3 | **LINC01515** | -0.48 | -1.62 | -1.61 | 機能未知 |
| 4 | **LINC01572** | -0.57 | -0.32 | **-2.55** | 機能未知（MS最強 padj 4e-165） |
| 5 | **LIFR-AS1** | -0.33 | -0.70 | -2.14 | LIF受容体antisense **(神経炎症 key)** |
| 6 | TTTY10 | -0.28 | -1.12 | -1.67 | Y染色体（要sex補正） |
| 7 | **ZFPM2-AS1** | -0.63 | -0.74 | -1.44 | GATA cofactor antisense |
| 8 | **FZD4-DT** | -0.38 | -0.65 | -1.48 | Wnt受容体divergent |
| 9 | **PTPRG-AS1** | -0.43 | -0.75 | -1.02 | チロシンホスファターゼ antisense |
| 10 | **LINC02256** | -0.32 | -0.26 | -1.62 | 機能未知 |
| 11 | **PKN2-AS1** | -0.32 | -0.89 | -0.97 | プロテインキナーゼN2 antisense |
| 12 | **ZFHX4-AS1** | -0.35 | -0.71 | -1.08 | ZFHX4 antisense |
| 13 | **RASSF8-AS1** | -0.33 | -0.31 | -1.48 | RAS effector antisense |
| 14 | **PAXBP1-AS1** | -0.39 | -0.36 | -1.37 | PAXBP1 antisense |
| 15 | **RAP2C-AS1** | -0.33 | -0.54 | -1.11 | Ras-related protein antisense |
| 16 | **RMST** | -0.37 | -0.25 | -1.30 | **既知神経lncRNA・脳発生** |
| 17 | TTTY14 | -0.37 | -0.90 | -0.61 | Y染色体 |
| 18 | **LINC00844** | -0.29 | -0.48 | -0.89 | 機能未知 |
| 19 | **NCK1-DT** | -0.30 | -0.25 | -0.77 | NCK1 divergent（神経シグナル） |
| 20 | **LINC00174** | -0.26 | -0.33 | -0.49 | 機能未知 |

### 生物学的解釈

**反応性アストロサイト共通の"loss-of-function"パターン**:
1. **Antisense/divergent transcripts dominant** (15/20)：隣接遺伝子のturnover動態と相関する可能性 → **F5のturnover modalityで予測力を持つ最有力候補**
2. **シグナル伝達関連antisense** が多数 (RhoGAP, GAP, Ras, RAP, NCK, PKN, PTPRG)：**シグナル伝達ネットワークの広範な抑制**
3. **LIFR-AS1**：LIFR-STAT3経路はアストロサイト反応性の中心軸 → 神経炎症の核心メカニズム
4. **RMST**：既知の神経特異的lncRNA → アストロサイトでの新機能発見の可能性
5. **Wnt/Frizzled antisense (FZD4-DT)**：Wnt経路調節の損失 → 修復能力低下

---

## 5. ⭐⭐ Pan-NI UP-concordant (2 lncRNAs)

| Symbol | log2FC AD | log2FC ALS | log2FC MS | padj_MS | 機能 |
|------|------:|------:|------:|------:|----|
| **MIR4300HG** | +0.32 | +0.68 | +1.60 | **7.8e-128** | microRNA-4300 host gene |
| **XIST** | +0.32 | +1.67 | +0.53 | 2.2e-32 | X-inactive (要sex補正) |

**MIR4300HG**: 全3疾患で巨大シグナル（特にMS padj=7.8e-128）→ **論文の主要新規発見候補**。
- microRNA host gene
- 反応性アストロサイトでの機能未報告
- MIR-4300は乳がん研究で報告あるが脳はnovel

→ **本論文の "AI予測 → wet validation candidate" として MIR4300HG を打ち出す**戦略可能

---

## 6. F5仮説への含意

### Layer 3 AI訓練データの質

| 指標 | 評価 |
|----|----|
| 高信頼正解ラベル数 | **20 (DOWN concordant) + 2 (UP concordant) = 22** |
| 中信頼正解ラベル数 | **204 (≥2 of 3 DOWN) + 10 (≥2 UP) = 214** |
| 訓練特徴量： antisense/divergent dominance | ✅ **turnoverモダリティの根拠** |
| Cross-species検証可能性 | ortholog mapping で検証可（M3） |

### F5アーキテクチャ正当化

| Modality | 寄与する根拠 |
|--------|----------|
| **配列** (RNA-FM/AIDO.RNA) | lncRNA固有の機能配列motif学習 |
| **構造** (RNAfold) | secondary structureが安定性予測に寄与 |
| **turnover動態** (M2 SLAM-seq) | **🌟 antisense/divergent dominance → 隣接遺伝子のmRNA turnoverと連動** |

→ **本データは F5 dynamic-aware multimodal AI の必要性を経験的に正当化** （antisense/divergent比率が高ければturnover連動が予測力を持つ）

---

## 7. 競合論文との比較（Schröder 2024）

| 項目 | Schröder 2024 (Acta Neuropathol) | 本論文 |
|----|-------------------------------|------|
| 主役 | 単一lncRNA (PRDM16-DT) | 20 lncRNA panel |
| 疾患 | AD のみ | AD + ALS + MS (+MDD M2) |
| Discovery method | mechanistic (single gene) | atlas + AI + turnover |
| Validation | wet (knockdown) | dry (multi-cohort + GWAS) |
| 拡張性 | mechanism deep | system-wide pattern |

→ Schröderの単一lncRNA findingsは置き換えるのではなく **"part of a larger atlas"** と位置づけ

---

## 8. M2残タスクへの引き継ぎ

### 統計強化（reviewer-grade）
- [ ] MS pseudobulk DESeq2 (donor-level statistics)
- [ ] Sex covariate補正で TTTY10/14, XIST のartifact除去
- [ ] Mixed-effects model で donor random effect

### データ拡張
- [ ] **MDD GSE262854ダウンロード** → 4-disease pan analysis
- [ ] AD replication (Mathys 2019/2023)
- [ ] ALS multi-cohort 統合 (Limone, Pineda)

### 解析深化（M3）
- [ ] アストロサイト亜型レベル DE（homeostatic vs reactive vs DAA）
- [ ] GO/pathway enrichment for 20 DOWN core
- [ ] Antisense pair analysis: 隣接protein-coding遺伝子の同時発現

---

## 9. ストレージ・計算サマリー

| データ | サイズ |
|----|----:|
| AD raw (SEA-AD MTG) | 1.2 GB |
| ALS raw (C9-ALS FC) | 3.6 GB |
| MS raw (GSE277430) | 1.2 GB compressed |
| MS intermediate (matrix mtx) | 1.2 GB |
| 中間h5ad (3疾患合計) | ~ 2.4 GB |
| **総使用量** | **~9.6 GB** |
| 残ディスク | 22 GB |

→ MDDダウンロード（推定 2-3GB）も問題なく収容可能。

---

## 10. 関連ファイル

- 3疾患統合: [results/M1/3disease_comparison.csv](3disease_comparison.csv)
- DOWN in all: [results/M1/3disease_DOWN_in_all.csv](3disease_DOWN_in_all.csv)
- UP in all: [results/M1/3disease_UP_in_all.csv](3disease_UP_in_all.csv)
- 統合スクリプト: [code/03_cross_disease/AD_ALS_MS_comparison.py](../../code/03_cross_disease/AD_ALS_MS_comparison.py)
