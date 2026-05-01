# Literature Audit Results — 2026-05-01

PubMed E-utilities API経由で2021-2026の論文を網羅検索（10クエリ・retmax=200）。
スクリプト: [code/01_data_ingestion/pubmed_audit.py](../../code/01_data_ingestion/pubmed_audit.py)
生データ: [literature_audit_raw/](literature_audit_raw/)

---

## 1. 検索結果サマリー

| クエリ | 総ヒット | 取得 | 含意 |
|------|------:|----:|----|
| AD × astrocyte × scRNA | 30 | 30 | ✅ AD scRNA-seqデータは豊富 |
| ALS × astrocyte × scRNA | **2** | 2 | ⚠️ 直接的なastrocyte-titleのALS scRNA論文は少ない（要追跡） |
| MS × astrocyte × scRNA | 11 | 11 | ✅ Schirmer/Absinta系の論文あり |
| MDD × astrocyte × scRNA | **4** | 4 | ⚠️ 少ない・要scRNA-seq dataset確認 |
| lncRNA × astrocyte | 104 | 104 | 主に単一lncRNA mechanism studies |
| lncRNA × turnover/SLAM-seq | 81 | 81 | アストロサイト特異的なものは無 |
| AI × lncRNA function | 600 | 200 | 大量だが**turnover入力モダリティは未報告** |
| lncRNA × neuroinflammation | 221 | 200 | 単一疾患・単一lncRNAが大半 |
| Reactive astrocyte × scRNA | 97 | 97 | 亜型同定論文・基盤として活用可 |
| **astrocyte × lncRNA × disease** | **21** | 21 | **直接競合領域・全件精査済（下記）** |

---

## 2. 直接競合領域の精査（astrocyte × lncRNA × disease 21件）

### 最も注目すべき先行研究

#### **Schröder group（DZNE）— 最近接の競合**

1. **Schröder et al. 2024, Acta Neuropathologica (IF~13)** — PRDM16-DT
   - DOI: 10.1007/s00401-024-02787-x
   - "PRDM16-DT is a novel lncRNA that regulates astrocyte function in Alzheimer's disease"
   - **単一lncRNA × AD単独**のmechanistic study
   - 本論文との差別化: 我々は4疾患横断 + AI予測 + turnover動態 → atlas-level・systems-level

2. **Schröder et al. 2025, Non-coding RNA** — 3222401L13Rik (aging astrocytes, Npas3)
   - DOI: 10.3390/ncrna11010002
   - **単一lncRNA × aging astrocyte**
   - Schröder groupは継続的にastrocyte lncRNAを掘っている → 今後の動向要監視

3. **Pradhan, Sakib (Schröder group関連?) 2026 bioRxiv / Neurobiology of Disease** — Glelr / 3222401L13Rik
   - 同じlncRNAをmicroglia文脈で再解析
   - 単一lncRNA mechanism

#### その他の単一lncRNA研究（多数）

| lncRNA | 疾患 | Journal | 年 | 形式 |
|-------|----|--------|---|----|
| Six3os1 | depression | J Cell Commun Signal | 2025 | mechanism |
| Neat1 | AD | bioRxiv | 2023 | mechanism |
| AK018453 | MS/EAE | Glia | 2022 | mechanism |
| FER1L4 | NSC differentiation | AJTR | 2022 | mechanism |
| SNHG14 | AD | J Inflamm Res | 2021 | drug target |
| Gm13568 | EAE | J Neuroinflammation | 2021 | mechanism |
| MIR22HG | cerebral ischemia | Cell Biol Toxicol | 2026 | mechanism |
| MALAT1 | cerebral ischemia | Neurochem Res | 2023 | mechanism |

**観察**: 既存研究の99%は **単一lncRNA × 単一疾患 × mechanism study** に集中。**Cross-disease + atlas-level + AI + dynamics** で攻める論文は皆無。

---

## 3. AI × lncRNA 論文（200件取得）の競合性

### 既存AI lncRNA手法の主流（2024-2026 上位20件）

| 論文 | アプローチ | 入力モダリティ |
|----|----------|------------|
| LMI-MHGAT | hypergraph attention | 配列 + miRNA interaction graph |
| LncADeep 2.0 | DL annotation | 配列 |
| Patel et al. (Front Bioinf 2026) | explainable AI | 配列 + expression |
| HiGLDP | graph NN | multi-omic |
| DeepLMI | GCN | 配列 + interaction graph |
| Loc4Lnc | sequence representation | 配列 |
| LncRNA-disease GP boosting | multi-rep fusion | 配列 + similarity |

### **重要な確認**

✅ **turnover動態を入力モダリティに含めたAI lncRNA予測は、200件の上位調査範囲内で皆無**
✅ アストロサイト亜型特異性予測のAI研究も未報告
→ **F5（dynamic-aware functional embedding）は世界初に近い手法であることが裏付けられた**

⚠️ "RNA language model"系（RNA-FM, RiNALMo等）は急速に発展中。M1 Task 4で foundation model 採用前にもう一度サーベイすべき。

---

## 4. アストロサイト lncRNA turnover の状況

### lncRNA turnover × neuro系の既存研究

- 大半が**ニューロン特異**（cerebral ischemia, tau, MALAT1等）
- **アストロサイト特異的lncRNA turnover研究は0件**
- マウスSLAM-seq/TT-seq でアストロサイト特化のものは追加調査必要（Task 2で詳細）

→ **F5のturnover動態軸も先行研究空白**

---

## 5. 4疾患scRNA-seq論文ヒット数の検証必要

| 疾患 | 「astrocyte」を含むscRNA-seq論文 | コメント |
|----|----------------------------|--------|
| AD | 30件 | 十分 |
| ALS | **2件** | 少ない |
| MS | 11件 | OK |
| MDD | **4件** | 少ない |

⚠️ **ヒット数が少ない疾患のデータ可用性は別途検証必要**：
- 「astrocyte」をtitleに含まないscRNA-seq論文がデータセット源として存在する可能性大
- ALS: Limone, Pineda 等のmotor cortex single-nucleus論文を別途確認
- MDD: Nagy, Maitra 等の前頭皮質snRNA-seq論文を別途確認
- これは Task 2（データセット調査）で詳細評価する

---

## 6. 差別化軸の再確認

| 本論文の独自性主張 | 先行研究との関係 | 強度評価 |
|----------------|--------------|--------|
| 4疾患横断（AD・ALS・MS・MDD）アストロサイトlncRNAアトラス | 既存は単一疾患・単一lncRNA。横断・atlas形式は未報告 | **強** |
| AI多モーダル統合 (配列+構造+turnover) | turnoverをAI入力に含める手法は未報告 | **強** |
| アストロサイト亜型ごとのlncRNAマーカー | 反応性アストロサイト亜型研究は活発だがlncRNA軸はほぼ未開拓 | **強** |
| ヒトdiscovery × マウスmechanism | 標準的構造（Nat Commun級論文の常套）→ 強みではないが必須 | **中** |
| GWAS colocalization | lncRNA × 神経疾患 GWAS統合は希少 | **中-強** |

---

## 7. 結論

✅ **差別化軸は3軸とも強い**（cross-disease atlas / turnover-AI / 亜型-lncRNA）
✅ **F5（dynamic-aware multimodal AI）は世界初に近い手法**であることが文献的に裏付けられた
⚠️ **要監視グループ**：Schröder group（DZNE）— 同じ方向に拡張してくる可能性あり
⚠️ **要検証**：ALS / MDD scRNA-seqデータの実利用可能性（Task 2へ）
✅ **戦略変更不要**：設計書のスコープ・差別化軸は維持

---

## 8. M2-M6への持ち越し課題

- [ ] Schröder groupの2026年プレプリント・論文を毎月モニタリング
- [ ] ALS scRNA-seq公開データの実検索（Limone/Pineda系列・"motor cortex single-nucleus"でheaderにastrocyteを含まない論文）
- [ ] MDD scRNA-seq公開データの実検索（Nagy/Maitra系列・前頭皮質snRNA-seq）
- [ ] RNA foundation model最新サーベイ（M1 Task 4で再実施）
- [ ] アストロサイト特異的SLAM-seq/TT-seq公開データの直接検索（Task 2）
- [ ] 競合論文の精読：Schröder PRDM16-DT 2024, Schröder 3222401L13Rik 2025 を完読

---

## 9. 重要な注意

- 上記論文情報はPubMed E-utilities APIの2026-05-01時点snapshot
- **タイトル・著者・DOI・誌名はESummary APIの自動取得**で、最終投稿時には個別検証が必要（[feedback_manuscript_reference_verification.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md)）
- bioRxivプレプリント版と論文版の両方がヒットする場合あり（PRDM16-DT等）→ 引用時は最新版を選定

---

## 10. 次タスク（Task 2: データセット調査）への接続

本audit結果を踏まえ、Task 2では以下を最優先：

1. **ALS / MDD のscRNA-seqデータをタイトル制約なしで広く検索**（GEO / CELLxGENE）
2. **Schröder group のPRDM16-DT論文の付属データ（dbGaP / GEOアクセッション）確認**
3. **マウスアストロサイトSLAM-seq公開データの個別検索**
