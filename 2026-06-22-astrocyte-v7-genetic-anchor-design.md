---
title: Astrocyte lncRNA atlas v7「遺伝的アンカー」改訂 設計書
type: design-spec
status: approved (2026-06-22)
supersedes: extends 2026-05-01-astrocyte-lncrna-paper-design.md (§5 validation layers, partially executed)
created: 2026-06-22
last_updated: 2026-06-22
related_memory: project_astrocyte_lncrna_atlas_gene_2026_06_19.md
---

# Astrocyte lncRNA atlas v7「遺伝的アンカー」改訂 設計書

## 0. 一行サマリー

6誌 desk reject された純dry記述アトラスに、**ヒト疾患遺伝学（GWAS × 脳eQTL）の収束証拠**という直交 in-silico 検証層を足し、弱いF5 AIを supplement に格下げ、看板を「記述的 resource」から「遺伝的に裏付いた横断アトラス」へ尖鋭化する。投稿先は computational-only を受け入れる誌（full-OA容認）に後段で確定（3手順検証）。

---

## 1. 背景と問題（なぜ改訂するか）

### 1.1 reject 履歴（repo の submission/ から判明）

Cell Systems(inquiry) → Brain(OUP, desk) → Glia → Glia(format差し戻し後・不通過) → Molecular Neurobiology(desk) → Gene(desk, 2026-06-22) の **計6誌不通過**。最もscope適合な Glia（アストロサイト専門誌）と Brain（神経学トップ）でも通っていない。

### 1.2 一貫した reject 理由（Gene の文言）

> "based entirely on computational re-analysis ... without independent experimental validation ... conclusions remain largely predictive and descriptive ... studies relying solely on bioinformatic or computational analyses without supporting experimental evidence or mechanistic validation are generally not prioritized."

### 1.3 根本診断（現原稿 v5_molneuro/v6_gene と当初設計 §5 の突合）

当初設計 §5 は「査読者の wet validation 要求を事前に潰す多層 in-silico 検証」を定義していたが、**ほぼ全層が未実装のまま投稿されていた**：

| 設計§5の検証層 | 現原稿 |
|---|---|
| §5.1 複数コホート再現 | ✗ 各疾患ほぼ1コホート・ALS/MDDはdonor-level検定なし |
| §5.2 cross-species保存 | ✗ なし |
| §5.3 GWAS colocalization | ✗ なし |
| §5.4 eQTL/sQTL | ✗ なし |
| §5.5 Perturb-seq応答 | ✗ なし |
| §5.6 AI既存手法ベンチ | ✗ 内部ablationのみ |

加えて：
- **F5 AI が弱い**：Task1 AUC 0.593／Task3 turnover 0.637・sequence **0.444（chance以下）**／attention fusion 0.479（baseline以下）。near-chance〜以下で信頼性を削いでいる。
- **文体が hedged**：「suggesting」「plausibly contributes」「prioritized resource for ... investigation」＝記述的・仮説生成型。

→ **根本は3つ**：①直交する因果/遺伝的 in-silico 検証の欠落、②弱すぎるAI、③記述的フレーミング。

---

## 2. 目標と成功基準

- **目標**：computational-only を明示的に受け入れる査読誌で査読に到達し、acceptに至る論文に作り替える。
- **方針（先生決定 2026-06-22）**：in-silico 検証で強化 → dry受容誌（full-OA容認）に投稿。高IF general 誌には二度と挑まない。
- **成功基準（科学）**：reject直撃の「no causal/validation」を、ヒト遺伝学の収束証拠で dry に埋める。下記 §6 の二段 success criteria を満たす。
- **コスト制約**：解析は全て公開データ＝$0。投稿先APCは後段判断（$0優先・full-OA容認）。

---

## 3. 採用アプローチ：案1「遺伝的アンカー・focused」

3案（案1 focused / 案2 フル装備 / 案3 lead case study）から **案1** を採用（先生決定）。理由：reject理由（因果証拠欠如）に直撃、公開データで$0実行可、6回rejectの論文への過剰投資・燃え尽きを回避、弱いAIを正直に処理。

---

## 4. スコープ（足すもの）

### 4.1 GWAS × brain-eQTL 遺伝的アンカー（新規・最重要）

**入力**
- pan-NI core lncRNA（down 25 + up 2）のゲノム座標（GENCODE）— `results/M1/4disease_*.csv` ＋ GENCODE annotation から導出
- host/sense 遺伝子（既知：ARHGAP5, UFL1, NCK1, RAP2C, GNA14, ZFHX4, ZFPM2, PKN2, PAXBP1, MEF2C, RASSF8, LIFR, FZD4, PTPRG ほか）
- 疾患GWAS sumstats（公開）：AD=Bellenguez 2022／ALS=van Rheenen 2021／MS=IMSGC 2019／MDD=Howard 2019（必要に応じ Als 2023）。GWAS Catalog ないし各論文 supplementary の genome-wide significant 座（lead SNP＋locus境界）
- 脳eQTL（公開）：GTEx v8 brain（特に cortex）／MetaBrain（cortex）／PsychENCODE

**主解析＝軽量版（先生決定：軽量版を主）**
- (a) **位置オーバーラップ**：各 core lncRNA 座（±窓 or LDベース locus）が疾患 GWAS 有意座に重なるか。lncRNA × 4疾患で表化。
- (b) **enrichment 検定**：core lncRNA 座が、発現・長さ・染色体でマッチした背景 lncRNA 群に比べ、疾患 GWAS 座の近傍に有意に富むか（permutation）。
- (c) **eQTL アノテーション**：core lncRNA（or host遺伝子）に有意な脳 eQTL があるか。その eQTL SNP が疾患 GWAS SNP と一致 / LD にあるか。

**stretch＝フルcoloc（余力で・先生決定）**
- GWAS と eQTL の双方にシグナルがある座で coloc（R `coloc`・ABF）→ PP4。PP4>0.5/0.75 を colocalizing と判定。

**出力**
- **新 Figure 4（本文）**：遺伝的アンカー要約（core lncRNA × 疾患の GWAS overlap＋eQTL＋coloc PP4 の dotplot/heatmap。MEF2C-AS1/MEF2C×MDD 等の収束ヒットを強調）
- **新 Supplementary Table**：lncRNA ごとの遺伝的アノテーション全量

**正直枠付け（必須）**：lncRNA 固有 eQTL は疎。∴ 「座レベル＋host遺伝子レベルの遺伝的支持」として報告し、transcript レベル因果は overclaim しない。

### 4.2 AD cross-cohort 再現

- 第2 AD snRNA-seq コホート（Mathys 2023 ROSMAP / Mathys 2019 / Sadick 2022 のいずれか）を取得 → astrocyte 抽出（AQP4/GFAP/SLC1A2）→ lncRNA DE（disease vs control）→ **AD pan-NI core 部分集合が再現するか**（方向一致・FDR）を検定。再現率を報告。
- 全再処理が重すぎる場合は、第2コホートの処理済/pseudobulk 公開リソースで代替。

### 4.3 F5 AI の格下げ＋構造変更（先生決定：本文から外す）

- Result 5（F5）と現 Figure 4 を **Supplementary Note / Supplementary Figure に格下げ**。本文は 2–3 文の exploratory note に留める。
- 図の再編：**新 Figure 4 = 遺伝的アンカー図**。旧 F5 図群は Supplementary へ。図番号・参照を全再付番。

### 4.4 看板（thesis）の尖鋭化

- 新 thesis：**「4疾患を横断して、アストロサイト接触/運動性を制御する lncRNA 群の協調的喪失が反応性アストロサイト遷移の共有特徴であり、これはヒト疾患遺伝学（GWAS×脳eQTL）によっても支持される」**
- de-hedge：遺伝的支持がある箇所は断定。Abstract／Intro 末段／Discussion 冒頭／Conclusion を改訂。

---

## 5. スコープ外（YAGNI・案2回避）

- cross-species 保存解析 — やらない
- Perturb-seq 応答 — やらない
- F5 AI の本格強化（N増・既存手法ベンチ・below-chance解消）— やらない（格下げのみ）
- Mendelian randomization — やらない（eQTL instrument 疎・coloc で代替）
- cross-cohort 再現は **AD のみ**。ALS/MS/MDD の第2コホートは追わない

---

## 6. 実現可能性・データ源・リスクと contingency

### 6.1 実現可能性
- DE 結果は `results/M1/*.csv` にローカル既存（core リスト・log₂FC）。生 snRNA-seq 再DL不要（4.1 は座標と外部GWAS/eQTLのみ）。
- 新規DL：GWAS sumstats × 4／脳eQTL（GTEx/MetaBrain/PsychENCODE）／第2 AD コホート（4.2のみ）。全て公開GET＝$0。
- 新規コード：`code/09_genetic_anchor/`（座標化・overlap・enrichment・eQTL注釈・coloc）＋ `code/10_replication_AD/`。pytest 付き。

### 6.2 二段 success criteria（事前定義・honest）
- **Tier-1（強）**：≥3 core lncRNA が GWAS-locus overlap＋colocalizing 脳eQTL（PP4>0.5）を ≥1疾患で示す → 「genetically anchored」主張を正当化。
- **Tier-2（fallback）**：core 座が疾患 GWAS 座近傍に有意 enrich＋host遺伝子 eQTL 証拠 → 「genetic contextualization」主張（弱めだが妥当）。**どちらに転んでも overclaim しない**。結果の強さに応じて Abstract/Discussion の断定度を調整。

### 6.3 主リスク
- lncRNA eQTL 疎で coloc がほぼ null → Tier-2 に落とす（事前合意済み）。
- 第2 AD コホートの再処理が重い → 処理済リソース or pseudobulk で代替、最悪 4.2 を縮小（ただし 4.1 は維持）。

---

## 7. 成果物（deliverables）

1. `code/09_genetic_anchor/`（解析＋pytest）、`code/10_replication_AD/`
2. 新 **Figure 4**（遺伝的アンカー）＋ 旧F5図の Supplementary 化、全図再付番
3. 新 **Supplementary Table**（遺伝的アノテーション）＋ AD 再現結果表
4. 改訂本文：Abstract／Introduction／Results（遺伝アンカー節を新設・F5節を縮小）／Discussion／Conclusion／figure legends
5. 数値の harmonize 維持（25 / 103,781 等、v6_gene build の補正を v7 source に確定反映）
6. 投稿パッケージ（確定誌の体裁・別 submission/ サブフォルダ）

---

## 8. 投稿先（後段・別途）

- 「computational-only を明示的に受け入れる誌」を確定する段で **必ず3手順検証**（OpenAlex is_oa/is_in_doaj/apc_prices → guidelines PDF の "subscription publishing option"/OA文言 → 旧memory不信）。$0優先だが本路線は full-OA 容認。
- 既検証（2026-06-22 OpenAlex）：$0-hybrid=Brain Research/CBC/J Neurochem/Mol Cell Neurosci。full-OA=Genomics$2410/Neurobiol Dis$2500/NCRNA Research$780。**本設計では確定しない**。

---

## 9. QA 計画（先生の確立した標準）

- 新解析コード：pytest 単体テスト（実バグは Codex 厳査読で潰す）
- 新規参照：PMID を EFetch 実在検証 → Claude fact-check ×3 → 3者レビュー（gpt/gemini/claude）→ Codex
- 投稿前最終チェック（feedback_final_check_verify_figures_and_limits）：① guide PDF 全文 grep で語数/abstract/参照/Highlights 上限を実測突合 ② 全図 PDF を pdftotext|grep で stale 語走査 ③ EM コンパイル PDF を端から端まで通読
- overclaim 走査：遺伝アンカーの主張が §6.2 の達成 Tier を超えていないか最終確認

---

## 10. 承認

- 設計承認：2026-06-22（先生）— アプローチ案1・軽量coloc主/フルcolocはstretch・F5本文格下げ、を明示了承
- 次ステップ：writing-plans skill で実装プラン作成（M1: 遺伝的アンカー解析 → M2: AD再現 → M3: 本文改訂＋QA → M4: 投稿先確定＋3手順検証＋パッケージ）
