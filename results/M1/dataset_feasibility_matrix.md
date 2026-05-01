# Dataset Feasibility Matrix — 2026-05-01

NCBI GEO E-utilities API経由でscRNA-seq公開データを網羅検索（broad query: 疾患 × scRNA/snRNA、astrocyte限定なし）。
スクリプト: [code/01_data_ingestion/geo_dataset_search.py](../../code/01_data_ingestion/geo_dataset_search.py)
生データ: [geo_search_raw/](geo_search_raw/)

---

## 1. 検索結果サマリー（GEO）

| クエリ | total hits | retrieved | GSE数 | 評価 |
|------|---------:|--------:|----:|----|
| AD × human × scRNA/snRNA | 194 | 194 | **163** | ✅ 豊富 |
| ALS × human × scRNA/snRNA | 41 | 41 | **35** | ✅ 十分 |
| MS × human × scRNA/snRNA × CNS | 75 | 75 | **35** | ✅ 十分 |
| MDD × human × scRNA/snRNA | 31 | 31 | **25** | ✅ 十分 |
| Mouse astrocyte × dynamic RNA-seq | 0 | 0 | 0 | ⚠️ **専用データ無し** |
| Broad mouse SLAM/TT/Bru-seq | 1029 | (50 sampled) | — | △ 全脳・他細胞種 |
| Mouse reactive astrocyte (5xFAD/SOD1/EAE) × scRNA | 15 | 15 | 15 | ✅ 反応性亜型データあり |

### 重要な発見

✅ **4疾患すべてのscRNA-seqデータが十分量公開されている**——文献監査の「ALS/MDD少ない」懸念は title限定検索のartifact。タイトルにastrocyteを含まない疾患atlasに豊富にデータあり。

⚠️ **マウスアストロサイト特化dynamic RNA-seq（SLAM-seq/TT-seq/Bru-seq）はGEOで見つからない**——Layer 2の戦略再考が必要（後述）。

---

## 2. 4疾患 × Top候補データセット（M1での初回スクリーニング）

### AD（Alzheimer's Disease）— 候補豊富

| GSE | 公開日 | タイトル要約 | 注目度 |
|-----|-------|-----------|----|
| GSE325391 | recent | Adult human immature neurons in AD aging | 候補 |
| GSE325931 | 2026-03 | iPSC-derived neuron-astrocyte microglia interaction | 共培養モデル候補 |
| GSE307094 | 2026-02 | Single-cell transcriptional patterns in adult neurogenesis model | 候補 |
| GSE301700 | 2026-04 | Autophagy activators / Tau proteostasis | 評価中 |
| GSE288106 | 2026-03 | Alterations in single-cell transcriptomic levels in AD | 候補 |
| GSE280720 | 2026-04 | Functional characterization of CNS / peripheral immune | 候補 |

→ 加えて、**Schröder 2024 PRDM16-DT論文の付属データ**を別途確認必要（直接競合）

### ALS（Amyotrophic Lateral Sclerosis）— 候補十分

| GSE | 公開日 | タイトル要約 | 注目度 |
|-----|-------|-----------|----|
| GSE288365 / GSE268995 | 2026-04 | **Molecular Drivers of Neuroinflammation in ALS** | ⭐ 神経炎症フォーカス・最有力候補 |
| GSE314526 / GSE313918 / GSE290359 | 2026-01 | Differential Cellular Mechanisms in ALS Language/Executive Decline | 候補 |
| GSE308462 | 2026 | ALS molecular subtypes scRNA-seq | 候補 |
| GSE204704 | 2025-08 | Live scRNA-seq from ALS donors | 候補 |
| GSE226482 | 2025-04 | scRNA-seq of spinal motor neurons | 候補（脊髄系） |
| GSE288856 | 2025-11 | Clonal CD8+ T Cells in leptomeninges | 候補（免疫系） |

### MS（Multiple Sclerosis）— 反応性アストロサイト研究多数

| GSE | 公開日 | タイトル要約 | 注目度 |
|-----|-------|-----------|----|
| GSE284005 | 2025-10 | **Single-cell spatial transcriptomics atlas of MS** | ⭐ 空間情報あり最有力 |
| GSE280341 / GSE277435 / GSE277430 | 2025-07 | **Senescent-like glia rewire networks in MS** | ⭐ グリア中心・最有力 |
| GSE297690 / GSE297365 / GSE297192 | 2025-10 | Integrative scRNA in progressive MS induced neural | 候補 |
| GSE301908 | 2025-10 | Pathogenic inflammatory niche spatial transcriptomics | 候補（空間） |

### MDD（Major Depressive Disorder）— 専用snRNA-seqあり

| GSE | 公開日 | タイトル要約 | 注目度 |
|-----|-------|-----------|----|
| GSE262854 | 2025-03 | **MDD and control patients by snRNA-seq** | ⭐ 専用データセット・最有力 |
| GSE246443 | 2025-01 | **Single-nucleus chromatin accessibility / MDD** | snATAC-seq・補助候補 |
| GSE319830 | 2026-03 | Multimodal uncinate fasciculus | 候補（脳領域特化） |
| GSE307586 / GSE307587 | 2025-09 | Spatiomolecular mapping of heterogeneous cell types | 候補（spatial） |
| GSE272760 | 2024-07 | Oligodendrocytes/precursor cells / MDD clinical | 候補 |
| GSE308075 | 2025-09 | Peripheral Treg Th1-like in MDD | 末梢系 |

→ 加えて、**Nagy/Maitra系列の前頭皮質snRNA-seq論文**を別途PubMed/GEO検索で個別確認が必要

---

## 3. ⚠️ Layer 2（マウスturnover動態）の戦略再考

### 問題

「Mouse astrocyte × SLAM-seq/TT-seq/Bru-seq」の**専用データセットはGEO上で見つからなかった**。

### 解決オプション（優先順）

#### Option A: Cell-sorted astrocyte SLAM-seq公開データの直接検索
- マウスアストロサイトをFACS/MACSでソート → bulk SLAM-seq/TT-seq
- M1 W2-W3で個別文献検索（Aldh1l1-Cre / GLAST / GFAP-Cre系統 + SLAM-seq）

#### Option B: 全脳SLAM-seq + 計算的細胞種deconvolution
- 全脳組織 × SLAM-seqデータからアストロサイトサインを抽出
- Bisque / CIBERSORTx等のdeconvolutionで細胞種特異性復元
- 精度の限界あり

#### Option C: scRNA-seq同時計測の動態系列を使う
- scNT-seq（single-cell metabolic labeling + scRNA-seq, Cao et al. 2020）
- sci-fate / NASC-seq等の単一細胞動態系
- アストロサイト特化はなくても、神経系で取られていれば cell type別動態を抽出可

#### Option D: Indirect dynamics from multimodal proxies
- 直接turnoverデータがなくても、配列特徴（intron length, exon count, 5'/3' UTR length）から半減期を推定する既存モデル（Sharova 2009, Yang 2003等）
- アストロサイトlncRNAに対してこれらの推定値を計算 → モデル入力
- 「直接測定」より弱いが、Layer 3 AIの入力としては機能する

### 推奨方針（M1での提案）

**A→C→D の優先順で並行調査**：

- A: マウスアストロサイトFACS sortingベースのRNA dynamic studyの存在確認（M1 W2）
- C: scNT-seq/sci-fate公開データの確認（M1 W2）
- D: 配列ベース半減期推定をfallbackとして実装可能性確認

**設計書のLayer 2は維持しつつ、データ源を「直接測定 + 配列推定のハイブリッド」に修正**するのが現実的。これにより F5（dynamic-aware multimodal AI）のコンセプトは維持できる。

---

## 4. dbGaP申請の要否評価

| データソース | アクセス | 申請要否 |
|----------|--------|------|
| GEO公開データ | 公開 | 不要 |
| dbGaP制限データ | 制限付き | **要IRB相当手続き** |
| Synapse（PsychENCODE等） | Tiered | データに応じて |
| CELLxGENE | 公開（処理済） | 不要 |

⚠️ **MDDの主要scRNA-seq（特にPsychENCODE系）はSynapse経由でControlled Access**の可能性が高い。M1 W2でアクセス申請手続きの現実性を確認。

---

## 5. ライセンス・使用条件

GEO公開データの大半は **公的研究目的に自由使用可** だが、以下を注意：

- 一部データは「投稿論文での引用」を求める
- dbGaP/Synapseの controlled access は **申請承認前に解析開始しない**
- iPSC由来細胞データは別ライセンス可能性あり

---

## 6. M2 Task1: データダウンロード優先順位

M1ゲート通過後、M2で実際にダウンロードする優先順：

| 優先 | データセット | 理由 |
|----|----------|----|
| 1st | GSE262854 (MDD snRNA-seq) | MDD専用データ・希少 |
| 2nd | GSE284005 (MS spatial atlas) | 空間情報追加で論文価値UP |
| 3rd | GSE288365/GSE268995 (ALS neuroinflammation) | 神経炎症フォーカスがF5戦略と合致 |
| 4th | Schröder 2024 AD付属データ | 直接競合の解析方針確認 |
| 5th | GSE280341 (MS senescent glia) | 反応性アストロサイト亜型同定 |

---

## 7. 結論

| 項目 | 評価 |
|----|----|
| 4疾患scRNA-seq可用性 | ✅ 十分（25-163 GSE/疾患） |
| Layer 2 マウスturnoverデータ | ⚠️ 戦略修正必要（A/C/Dハイブリッド） |
| Schröder競合 | 要監視・付属データ確認 |
| dbGaP/Synapse申請負荷 | M1 W2で精査 |
| 全体feasibility | **継続可能** ・ Layer 2のみ修正必要 |

---

## 8. M1残タスクへの引継

- [ ] Task 2 W2: 候補トップ5の詳細メタデータ取得（細胞数・サンプル数・組織・匿名化レベル）
- [ ] Task 2 W2: dbGaP/Synapse申請要否の最終判定
- [ ] Task 2 W2: Layer 2データ戦略の最終決定（A/C/Dハイブリッド or 別案）
- [ ] Task 3 W2: 計算環境構築
- [ ] Task 4 W2: AI Foundation Model選定
- [ ] Task 5 W3-4: AD POC（GSE325931 or GSE288106を使用予定）
- [ ] Task 6 W4: M1ゲートレポート

---

## 9. 注意

- 上記GSE情報は2026-05-01 GEO E-utilities snapshot
- 個別データセット使用時は最新版・最終アクセス制約を必ず再確認
- 論文引用情報は最終投稿時に [feedback_manuscript_reference_verification.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md) に従い再検証
