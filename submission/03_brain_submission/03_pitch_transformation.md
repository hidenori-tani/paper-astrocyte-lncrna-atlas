# 03 Pitch Transformation — "Systems Framework" → "Clinical Neuroscience Atlas"

**作成日**: 2026-05-16
**目的**: Brain (Oxford) の "methodological paper reject" を回避し、neurology audience の clinical interest に直結する pitch へ転換する
**前提**: 原稿の科学的内容は変えない。**語り方・配置・前面化要素のみ調整**する

---

## 1. 軸転換の概観

| 要素 | Cell Systems 用 pitch | Brain 用 pitch |
|---|---|---|
| 核心の物語 | "multimodal AI framework for lncRNA functional prediction" | "**cross-disorder atlas of astrocyte lncRNAs with clinical implications for 4 neurological diseases**" |
| 主役 | F5 framework・modality ablation・systems biology framing | **30 pan-neuroinflammation lncRNAs**・DAA vs globally-suppressed の **臨床的意味**・therapeutic / biomarker prospect |
| 脇役 | atlas・disease specificity | F5 framework（手法として簡潔記述） |
| 想定読者 | systems biologist・computational biologist | **clinical neurologist + neuroscientist + translational researcher** |
| 適切誌の証明 | "operationalizes systems-level lncRNA biology" | "Brain は AD/ALS/MS/MDD すべてが射程・cross-disorder atlas は Brain の伝統的得意領域" |

---

## 2. タイトル候補

### 現状（Cell Systems 用、12 words）
> Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions

### Brain 用候補

**A（疾患明示型・推奨）— 22 words**:
> Cross-disorder atlas of astrocyte long non-coding RNAs identifies markers of reactive transitions across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder

- メリット: 4疾患を明示・clinical neurologist の検索に直接ヒット・"long non-coding RNAs" を spell out（neurology audience は lncRNA 略語不慣れの可能性）
- デメリット: 長い

**B（簡潔型）— 14 words**:
> Long non-coding RNA signatures of reactive astrocyte transitions converge across four neurological disorders

- メリット: 簡潔・"converge" が cross-disorder の核心を伝える
- デメリット: 4疾患名が消える

**C（biomarker 強調型）— 16 words**:
> Pan-neuroinflammation atlas of astrocyte long non-coding RNAs identifies candidate biomarkers across four neurological disorders

- メリット: "biomarker" が neurology の clinical interest を直撃
- デメリット: 30 lncRNAs の具体性が引っ込む

**D（therapeutic target 強調型）— 17 words**:
> Cross-disorder atlas identifies astrocyte long non-coding RNA candidates for therapeutic targeting across neuroinflammatory disorders

- メリット: "therapeutic targeting" が translational appeal
- デメリット: dry computational discovery と therapeutic targeting の距離が editor に違和感を与えうる

### 推奨

**A を主案、B を予備**。

理由: Brain editor は 4 疾患明示のタイトルを見て即座に「うちの読者向き」と判断できる。長さは Brain の許容範囲（過去掲載論文で 20+ words のタイトル多数）。

---

## 3. Abstract 構造の転換

### Cell Systems 用（149 words・非構造・systems framework 軸）

```
Reactive astrocyte transitions drive pathology...
[continuous prose, "multimodal AI framework", "task-specific modality effectiveness"]
```

### Brain 用（400 words 上限・structured・clinical implications 軸）

```
**Background** (80-120 words):
- AD/ALS/MS/MDD の clinical burden・unmet need
- 反応性アストロサイトが 4 疾患共通の effector である近年知見
- 非コード RNA 制御層の cross-disease scale での欠落 (gap statement)
- 本研究の clinical-translational question

**Methods** (80-120 words):
- 97,692 human cortical astrocytes from 4 disorders
- snRNA-seq integration（手法を 1-2 文で）
- multimodal AI framework（F5・3 modalities・1-2 文で）

**Results** (120-160 words):
- 30 pan-NI lncRNAs（具体的に enumerate）
- DAA-specific (RMST, LINC01515, MEF2C-AS1) vs globally-suppressed (LIFR-AS1, ARHGAP5-AS1)
- F5 で turnover features が DAA-specific 予測に AUC 0.64 vs 0.44
- 14/15 down-regulated が astrocyte-neuron contact / motility regulators の antisense/divergent loci
- GWAS colocalization / eQTL（要M5確認）

**Conclusions** (60-80 words):
- 4 疾患共通の reactive astrocyte lncRNA program を初めて記述
- candidate therapeutic targets と biomarkers の優先順位を提供
- precision medicine for neuroinflammatory disorders への基盤
```

→ 別ファイル [06_abstract_400w_structured.md] で起草。

---

## 4. 本文セクション別 pitch 調整

### Introduction
**現状**: lncRNA biology の computational gap → multimodal AI で解決という systems framing
**Brain 用**:
- 第1段落: 4 疾患の clinical burden（患者数・mortality・disability）
- 第2段落: 反応性アストロサイトが 4 疾患共通の effector である臨床病理学的証拠
- 第3段落: 非コード RNA 制御層の cross-disease scale での欠落
- 第4段落: 本研究の問いと approach（"computational atlas"・"multimodal AI" は手段として記述）
- 第5段落: clinical-translational significance preview

### Results
**変更なし**（数値・図・主張はそのまま）。subsection title のみ neurology audience 向けに整える：
- "Cross-disorder discovery of pan-neuroinflammation astrocyte lncRNAs"
- "DAA-specific vs globally-suppressed lncRNA classes mark distinct reactive states"
- "Multimodal AI framework identifies modality-specific predictors of lncRNA function"
- "Pan-neuroinflammation lncRNAs target astrocyte-neuron contact and motility regulators"

### Discussion
**現状**: methodology の generalizability・"task-specific modality effectiveness" を最終段落で強調
**Brain 用**:
- 主要発見の整理
- **新設**: Clinical implications subsection（therapeutic targets / biomarkers / cross-disorder mechanism unification）
- limitations（dry-only・wet validation 必要・ortholog mapping）
- 最終段落: 4 疾患共通機構の clinical translation 展望（"framework" "modality effectiveness" は後退）

---

## 5. Cover Letter での軸

### Cell Systems 用での "three reasons"
1. operationalizes systems-level lncRNA biology
2. discovery-stage computational resource for downstream investigation
3. generalizable methodological proposition for non-coding RNA prediction

### Brain 用での "three reasons"
1. **首次包括的 atlas**: 4 疾患（AD/ALS/MS/MDD）共通の反応性アストロサイト lncRNA program を初めて記述
2. **臨床含意**: 30 pan-NI lncRNAs は therapeutic targets / biomarkers としての優先順位を提供し、precision medicine for neuroinflammatory disorders に直結
3. **Brain audience 適合**: AD/ALS/MS/MDD のいずれも Brain の伝統的射程内・4 疾患統合視点は neurology 全体の読者にとって価値が高い

詳細は [04_cover_letter_brain.md](04_cover_letter_brain.md)。

---

## 6. "methodological reject" 回避のチェックリスト

Brain は "preliminary reports and methodological papers are rejected" と明文化。以下を全文確認：

- [ ] Title に "framework" "method" 単語を入れない（"atlas" "markers" "across disorders" 前面）
- [ ] Abstract で F5 framework は手段として 1-2 文に圧縮、結果と臨床含意で大半を使う
- [ ] Introduction の問いを "Can we predict lncRNA function multimodally?" でなく "What lncRNA programs converge across 4 neurological disorders?" に置く
- [ ] Discussion で "task-specific modality effectiveness as a property" のような methodological generalization claim を後退
- [ ] Clinical implications subsection を新設して therapeutic / biomarker prospect を具体化
- [ ] Cover letter 全体で "broad neurological audience" を強調

---

## 7. 変更しない要素（科学的内容の不変性）

- 30 lncRNAs の具体名と count
- DAA-specific vs globally-suppressed の二分類
- F5 AUC 0.64 vs 0.44 の数値
- 97,692 cells / 4 disorders / cohort 構成
- 自己引用の検証済みリスト
- limitations の正直な記述

→ **pitch transformation は語り方の問題であり、データねつ造や over-claim ではない**。

---

## 関連ファイル

- [01_decision_memo.md](01_decision_memo.md) — Brain 直接投稿の経緯
- [02_format_compliance_check.md](02_format_compliance_check.md) — format 差分マップ
- [04_cover_letter_brain.md](04_cover_letter_brain.md) — Brain 用 cover letter
- [06_abstract_400w_structured.md](06_abstract_400w_structured.md) — 400 words structured abstract（後日）
- [../../manuscript/v2_polished/](../../manuscript/v2_polished/) — 現原稿
