---
title: アストロサイト lncRNA × 神経炎症パン疾患 Dry論文 設計書
type: design-spec
status: approved (2026-05-01)
target_submission: 2026-11
target_journals: [Nature Communications, Genome Biology, Molecular Cell, Molecular Psychiatry, Brain, Cell Reports]
created: 2026-05-01
last_updated: 2026-05-01
related_strategy: llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md
related_memory: project_astrocyte_lncrna_strategy.md
---

# アストロサイト lncRNA × 神経炎症パン疾患 Dry論文 設計書

## 仮タイトル（working）

**"Dynamic-aware functional embedding of astrocyte-state-driving lncRNAs across neuroinflammatory disorders"**

代替案：
- "Turnover-regulated lncRNAs orchestrate reactive astrocyte transitions: a cross-disorder multi-omics atlas with AI prediction"

最終タイトルは原稿polish段階（M6）で決定する。

---

## 1. Executive Summary

本論文は、AD・ALS・MS・MDDの4つの神経炎症性疾患を横断する反応性アストロサイト亜型遷移を駆動する**turnover制御性lncRNA**を、ヒトscRNA-seq discovery × マウス mechanism validation × 多モーダルAI予測の三層構造で同定するDry論文である。

ノベルティの核は **"dynamic-aware functional embedding for lncRNAs"**——lncRNAの配列・二次構造に加えてturnover動態を入力に含めるマルチモーダルAIモデルを構築し、アストロサイト機能を予測する点にある。これは先生のBRIC-seq開発者としての専門性とAI for Science経験が同時に活きる、世界で先生にしか書けない切り口である。

**着地目標**: Nature Communications（IF~15）／ 第2志望 Genome Biology（IF~12）／ Floor Cell Reports（IF~8）

**期間**: 2026-05〜2026-10（6ヶ月）／ 投稿 2026-11

---

## 2. Central Question

> AD・ALS・MS・MDDの4疾患を横断する反応性アストロサイト亜型遷移を駆動する**turnover制御性lncRNA**は何か？それらの機能を、配列・構造・動態を統合したAIで予測できるか？

### 副次的問い

1. ヒト疾患scRNA-seqにおいて、4疾患共通の反応性アストロサイト亜型を駆動するlncRNAは存在するか？
2. それらlncRNAのturnover（半減期）は、homeostaticからreactive状態への遷移過程でどう変化するか？
3. turnover動態を入力モダリティに加えたlncRNA AI予測モデルは、配列のみの既存モデル（lncFinder, DeepLNC等）より精度が向上するか？
4. 同定したlncRNAは、4疾患のGWAS座とcolocalizeするか？

---

## 3. 戦略的位置づけ

### 既存戦略文書との関係

本論文は [llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md](../../llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md)（2026-04-26決定戦略）の **ステージ0準備期** を超え、**ステージ1の独立論文化** に踏み込む決断である。

### 戦略的タイムライン上の位置

| 時期 | 動き | 本論文の位置 |
|------|-----|------------|
| 2026-05〜10 | 本論文 Dry解析 | 主活動 |
| 2026-08〜09 | 科研費基盤C執筆 | **執筆中論文として申請書に記載** |
| 2026-11 | 本論文投稿 | — |
| 2027-07 | 科研費基盤C結果通知 | 投稿済論文が査読中／受理済の状態を作る |
| 2028-04 | 教授昇進審査ライン | 採択を業績に組み込む |

### 「炎症lncRNA学」拡張軸戦略との整合

既存主軸（lncRNA × 免疫・炎症）の延長として、神経炎症（アストロサイト）に拡張する。**分野シフトではなく射程拡張**。

---

## 4. アーキテクチャ（三層構造）

### Layer 1: Discovery — ヒトscRNA-seq統合

**目的**：4疾患を横断する反応性アストロサイト亜型を同定し、各亜型のlncRNAマーカーを抽出する。

**データソース**（M1で精査・確定）：
- AD: Mathys et al. 系列, Sadick et al., Limone et al. 等の公開scRNA-seq
- ALS: Limone et al. (motor cortex), Pineda et al. 等
- MS: Schirmer et al., Absinta et al., Jäkel et al. 等
- MDD: Nagy et al., Maitra et al. 等の前頭皮質scRNA-seq

> ⚠️ 上記論文名は現時点での候補レベル。M1で先生がPubMedで全件確認・最新版精査・ライセンス確認を行う（[feedback_no_name_fabrication.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_no_name_fabrication.md) ルール）。

**解析パイプライン**：
1. 各疾患scRNA-seqダウンロード（GEO / SRA / dbGaP）
2. QC: cells/genes filter, doublet removal (Scrublet), MT% threshold
3. 統合: Harmony / scVI でbatch effect補正
4. アストロサイト細胞抽出: AQP4 / GFAP / SLC1A2 マーカー
5. 亜型クラスタリング: homeostatic / reactive states / DAA (disease-associated astrocyte)
6. lncRNA差次発現解析: GENCODE annotated lncRNAs（high-confidence）に絞る
7. 疾患横断保存lncRNA vs 疾患特異lncRNA の分離

**主要ツール**: Scanpy (Python), Seurat (R), Harmony, scVI, MAST/DESeq2

---

### Layer 2: Mechanism — マウスturnover動態

**目的**：アストロサイトlncRNAのturnover（half-life）動態を、homeostatic vs reactive状態で比較する。

**データソース**（M1で精査・確定）：
- マウスアストロサイト SLAM-seq / TT-seq 公開データ
- Bru-seq / 4sU-DRB データ（神経系）
- 神経炎症モデルマウス（5xFAD, SOD1G93A, EAE, CSDS）の動態データ（あれば）

**解析パイプライン**：
1. 公開動態RNA-seqの取得・再アライメント
2. lncRNA half-life計算（GRAND-SLAM等の手法 or 自前pipeline）
3. アストロサイト特異的発現lncRNAの動態抽出
4. homeostatic vs reactive状態でのturnover変化定量
5. **"dynamic-switching lncRNAs"** の同定（reactive遷移時にturnoverが大きく変化）
6. ヒト⇔マウス ortholog mapping（lncRNAは保存性低めなので合成性・ゲノム位置・周辺遺伝子で対応付け）

> ⚠️ ortholog mappingはlncRNA特有の困難（配列保存性低・syntenyで判断）。M2-M3でヒト⇔マウスマッピング戦略を確定する必要あり。

**主要ツール**: GRAND-SLAM, salmon, STAR, custom scripts (Python)

---

### Layer 3: AI Prediction — 多モーダル統合（"Dynamic-aware Functional Embedding"）

**目的**：配列＋二次構造＋turnover動態の3モダリティを統合し、lncRNAのアストロサイト機能を予測するAIモデルを構築する。

**入力モダリティ**：
1. **配列**: RNA-FM / RiNALMo / Splice-BERT 等のpretrained foundation modelによるembedding
2. **二次構造**: RNAfold / LinearFold によるMFE構造、shape feature
3. **turnover動態**: Layer 2で得られたlncRNA half-life値・状態間変動量（**🌟世界初に近いコンポーネント**）

**アーキテクチャ**：
- 各モダリティを別々のencoderで特徴抽出 → cross-modal attention または concatenation → 機能予測head
- 比較対象: 配列のみ / 配列+構造 / 全3モダリティ（ablation study）

**出力**：
- アストロサイト亜型特異性スコア（homeostatic / reactive / DAA）
- 機能カテゴリ予測（neuroinflammation / synaptic regulation / metabolic / その他）

**訓練データ**：
- Layer 1で同定したマーカーlncRNAを正解ラベルとする
- 既知機能lncRNA（RNAcentral, lncRNAdb等）を補助訓練に
- Cross-validation: 染色体ベース split（情報漏洩防止）

**ベンチマーク**：
- lncFinder, DeepLNC, LncRNA2Function 等の既存手法
- 配列のみmodel vs full multimodal model（ablation）

**主要ツール**: PyTorch, HuggingFace Transformers, RNA-FM repo, BioPython

---

## 5. V1 多層 in silico バリデーション

Pure dry論文をNat Commun級に通すには、reviewerの「wet validation要求」を事前に潰す多層検証が必要。

| 検証層 | 内容 | 期待される反論 vs 防御 |
|-------|----|--------------------|
| **5.1 複数コホート再現性** | 各疾患≥2独立コホートで主要発見再現 | "single-cohort findings" 反論を排除 |
| **5.2 Cross-species保存性** | ヒトdiscovery → マウスmechanism → ortholog保存lncRNAに絞った再評価 | "human-only computational" 反論を排除 |
| **5.3 GWAS colocalization** | 4疾患GWAS catalog（OpenTargets, GWAS Catalog） × lncRNA座のCOLOC解析 | "no causal evidence" 反論への対応 |
| **5.4 eQTL/sQTL関連** | GTEx brain tissues, PsychENCODE eQTL データでlncRNA座のregulatory variant同定 | "no genetic regulation" 反論を排除 |
| **5.5 Perturb-seq応答** | 公開神経系Perturb-seq（あれば）でlncRNA摂動時のアストロサイト遺伝子応答を確認 | "no perturbation evidence" 反論への部分対応 |
| **5.6 AIベンチマーク** | 既存lncRNA function predictor（lncFinder, DeepLNC等）に対する性能比較 + ablation study | "AI貢献度不明" 反論を排除 |

### Wet validation拡張オプション（投稿後）

V1で投稿し、査読revision段階で要求があれば共同研究者開拓→wet追加。原稿完成後を起点とした「V1 → V2拡張」二段階戦略を維持する。

---

## 6. 投稿先候補（Pivot Ladder）

[feedback_high_impact_paper_workflow.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md) のTiBSワークフロー（3段階polish + LZW TIFF + Editorial Manager流儀）を全工程で適用。

| 階層 | 雑誌 | 想定IF | 適合性ノート |
|-----|-----|------|----------|
| 第1志望 | **Nature Communications** | ~15 | open access・分野横断・dry論文受理多 |
| 第2志望 | **Genome Biology** | ~12 | computational genomics王道・lncRNA論文多数 |
| 第3志望 | **Molecular Cell** | ~14 | RNA biology重視・先生のlncRNA基盤に整合 |
| 第4志望 | **Molecular Psychiatry** | ~9-11 | MDD連関を打ち出すと有利・ナラティブ整合 |
| 第5志望 | **Brain** | ~14 | 神経学臨床・AD/ALS/MS連関で受理可能性 |
| Floor | **Cell Reports** | ~8 | open access・確実 |

各誌のscope確認・editor sounding は M5-M6 で実施する。

---

## 7. タイムライン（T1: 6ヶ月）+ 月末ゲート

```
M1 (2026-05): データセット精査 + パイプライン構築開始
              ⤷ 月末ゲート①: スコープ確定 / 必要データの利用可能性確認
M2 (2026-06): scRNA-seq統合・QC完了
              ⤷ 月末ゲート②: アストロサイト亜型確定 / 状態判断ゲート
M3 (2026-07): 亜型lncRNAマーカー + turnover解析（Layer 1+2）
              ⤷ 月末ゲート③: Layer 1+2 結果固定 / 状態判断ゲート
M4 (2026-08): AI多モーダルモデル構築・訓練
              ⤷ 月末ゲート④: AI出力確認 / 並行で科研費基盤C執筆開始
M5 (2026-09): GWAS colocalization・eQTL統合・全validation
              ⤷ 月末ゲート⑤: ⚠️学期再開・負荷自己評価必須 / T2/T3シフト判断
M6 (2026-10): 原稿執筆 + 3段階polish + 図 (BioRender)
              ⤷ 月末ゲート⑥: 投稿可否判断
2026-11:      Nature Communications 投稿
```

### 月末ゲートの内容（必須）

各M末で以下を必ず確認：

1. **科学的進捗**: 計画 vs 実績、ボトルネック特定
2. **自分の状態**: 脳疲労・睡眠・気分・食欲（[user_brain_fatigue_root_cause.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/user_brain_fatigue_root_cause.md)）
3. **既存4本ライン状況**: TiBS / JB / Hepatology / IUBMB の revision 進捗
4. **シフト判断**: T1で押すか、T2（9ヶ月）/ T3（12ヶ月）にシフトするか

**シフト基準**: 月末ゲートで以下のいずれかが該当すれば、T2/T3シフトを真剣に検討する：
- 脳疲労マーカー（早朝覚醒3日以上連続・自律神経症状再発・希死念慮の閾値超え）
- 既存ラインの緊急対応（major revision降ってきた等）
- 計画進捗が30%以上遅延

---

## 8. 主要リスクレジスター

| リスク | 影響 | 確率 | 対処 |
|------|----|----|----|
| **脳疲労・うつ再発** | 致命的 | 中 | 月末ゲート + 自発OFF + 救急セット5ステップ + 半夏厚朴湯/葛根湯/CBD |
| **既存4本ラインのrevision衝突** | 高 | 中-高 | 月末ゲートで負荷再評価・必要ならT2/T3シフト |
| **GPU計算資源不足** | 中 | 中 | 横浜薬科大GPU / Google Colab Pro+ / AISTクラウド経路調査（M1で確定） |
| **4疾患scRNA-seq網羅性不足** | 中 | 低-中 | M1で確定・不足あれば疾患入れ替え（例: PD/FTD追加）|
| **AIベンチマーク不利** | 中 | 低 | turnover動態モダリティが差別化要素 |
| **ヒト⇔マウス ortholog mapping困難** | 中 | 中 | M2-M3で synteny-based mapping pipeline確立 |
| **競合先行（特にMDD亜型lncRNA）** | 中 | 中 | T1速攻投稿で先行者メリット維持・bioRxiv プレプリント早期公開検討 |
| **査読でwet validation要求** | 中 | 中 | V1多層in silicoで防御・必要ならrevision段階で共同研究者開拓 |
| **教授昇進審査までの業績組み込み** | — | — | 受理が2027年内なら2028-04審査に間に合う |

---

## 9. リソース要件

### 計算資源
- **GPU**: A100相当 ≥1台 を Layer 3 訓練期（M4）で必要
  - 候補: 横浜薬科大学院生用GPU / Google Colab Pro+ / Lambda Cloud / AIST経路
  - 月額: $50-200想定
- **CPU/メモリ**: scRNA-seq統合は 256GB RAM 推奨（学内サーバー利用）
- **ストレージ**: scRNA-seq raw + intermediate で 2-5TB

### ソフトウェア環境
- **Python**: Scanpy, scvi-tools, PyTorch, HuggingFace Transformers, BioPython
- **R**: Seurat, DESeq2, MAST, COLOC
- **その他**: GRAND-SLAM, RNA-FM, RNAfold, BioRender (figures)

### データソース
- 公開データのみ（GEO, SRA, dbGaP, GTEx, OpenTargets, GWAS Catalog, RNAcentral, GENCODE）
- 一部 dbGaP は申請が必要（M1で確認）

### 人的リソース
- 主執行: 先生
- 学生関与: 一部解析を学生に分担可能か検討（M2でN先生・川嶋先生に相談可）

---

## 10. 倫理・データ利用

- 公開データの利用規約遵守
- dbGaP申請が必要なデータは M1 で抽出 → IRB相当の手続き確認
- ヒトサンプル個人情報は識別不可化済の公開データのみ使用
- 学内倫理委員会への報告要否を M1 で確認

---

## 11. ナラティブ・社会実装

[user_global_impact_aspiration.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/user_global_impact_aspiration.md) ・ [user_2025_depression_sick_leave.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/user_2025_depression_sick_leave.md) との接続。

申請書・論文では個人体験は書かないが、動機の深さは滲み出る：

- **社会課題**: うつ病・認知症・ALS・MSの患者数増加、神経炎症メカニズム未解明
- **着地イメージ**: AI駆動lncRNA予測でアストロサイト関連疾患の創薬標的を見つける
- **長期ビジョン**: ノイマン確率思考×外部予算戦略の実証、教授昇進・早稲田移籍ラインへの貢献

---

## 12. 残された未決事項（M1で確定）

以下は本設計書で「方向は決めたが具体は未定」の項目。M1（2026-05）の最初2週間で先生が確定する：

1. **scRNA-seqデータセットの最終確定**: 各疾患≥2コホートを PubMed/GEO で全件サーベイ
2. **マウスSLAM-seq/TT-seqデータの利用可能性**: 神経・グリア特化のものがあるか
3. **AI foundation model選択**: RNA-FM / RiNALMo / Splice-BERT のいずれを使うか
4. **GPU環境の確定**: 学内 / Colab / Lambda / AIST のどれを軸にするか
5. **dbGaP申請の要否**: ヒトデータの一部が要申請か
6. **bioRxivプレプリント早期公開戦略**: 競合先行リスク対応として検討

---

## 13. 関連メモリ・文書

### 戦略文書
- [llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md](../../llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md)（戦略の根拠）

### Memory（行動原則）
- project_astrocyte_lncrna_strategy.md（戦略メモリ）
- feedback_high_impact_paper_workflow.md（TiBS流ワークフロー）
- feedback_manuscript_reference_verification.md（自己引用検証）
- feedback_no_name_fabrication.md（固有名詞検証）
- feedback_hallucination_critical.md（高ステークス文書ハルシネーション禁止）
- feedback_hss_brake.md（突っ走り防止）
- feedback_voluntary_off_switch.md（自発OFF装置）
- feedback_paper_docx_rebuild.md（DOCXビルド）
- user_illness_collapse_cycle.md（5-6年クラッシュサイクル）
- user_brain_fatigue_root_cause.md（脳疲労の上流性）
- user_creativity_pattern.md（BRIC-seq命名者・SLiTs命名者）
- user_global_impact_aspiration.md（最深層動機）
- user_promotion_requirements.md（教授昇進3条件）

### 既存執筆ライン（並走）
- project_tibs_turnover_review.md（TiBS, 投稿済）
- project_review_AI_lncRNA.md（JB Review, 投稿済）
- project_kcnq1ot1_liver_paper.md（Hepatology Research, 投稿済）
- project_iubmb_life_enquiry.md（IUBMB Life, 投稿済）
- project_idi2as1_allergy_paper.md（次誌選定中）
- project_naito_grant.md（5/26提出予定）

---

## 14. 設計書の運用

- 本書は **生きた設計書**。M1〜M6の各月末ゲート結果を踏まえて更新する
- 大幅な方針変更（疾患入れ替え・タイムラインシフト等）は本書を改訂し、`status` フィールドと `last_updated` を更新する
- 関連解析コード・データは `research/paper-lncRNA-Brain/` 以下のサブディレクトリに格納（推奨構造は実装プラン側で決定）

---

## 15. 承認

- **設計承認**: 2026-05-01（先生）
- **次ステップ**: 実装プラン作成（writing-plans skill）→ M1キックオフ
