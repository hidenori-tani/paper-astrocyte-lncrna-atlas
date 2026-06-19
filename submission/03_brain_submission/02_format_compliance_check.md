# 02 Format Compliance Check — Brain (Oxford) Original Article

**作成日**: 2026-05-16
**Manuscript 状態**: v2.0 polished（Cell Systems 想定で Stage 1 polish 済み）
**Target journal**: Brain (Oxford University Press)
**主出典**: https://academic.oup.com/brain/pages/General_Instructions

---

## サマリ表（Cell Systems → Brain 差分）

| 項目 | Brain 要件 | 現状 v2_polished | 適合 | アクション |
|------|----------|---------------|------|---------|
| Article type | Original Article | Article（Cell Press）想定 | 🟡 | Article type 切替 |
| Title | concise | 12 words | 🟡 | **臨床含意明示版へ調整**（pitch transformation 参照） |
| Abstract | **≤400 words・structured 推奨**（Background / Methods / Results / Conclusions の 4 subheading）| 149 words 非構造 | ❌ | **大幅拡張＋構造化** |
| Highlights | 不要 | 3 bullets ある | 🟡 | 削除可（残しても害なし） |
| Main text 構造 | Introduction / Materials and Methods / Results / Discussion（standard）| Cell Press 構造想定 | 🟡 | **standard 構造へ復元** |
| Word count main | **6,000 words** | ~5,150 words | ✅ | 余裕あり（臨床含意章を追記する分の余地） |
| STAR Methods | **不要** | STAR 再構成準備中だった | ✅ | **STAR 化作業を止める・standard Methods 維持** |
| Figures + Tables | **計8まで** | 4 main + 5 supplementary | ✅ | main 4 + table 数枚で 8 以内 |
| Figure legends | 通常形式 | outline | 🟡 | 図生成時に確定 |
| References | **AMA 11th ed. superscript numbered**・上限なし | 一般形式 | ❌ | **AMA 形式へ全件変換** |
| Resource Availability セクション | 不要 | 不在 | ✅ | Cell Systems 用なので不要 |
| Data Availability | 一般的な記載 | M1-M2 確認済 | 🟡 | 投稿時の文言整理 |
| Code Availability | 一般的な記載 | 未公開 | 🟡 | GitHub 公開方針確定 |
| Acknowledgments | 必須 | 未記載 | ❌ | 新規作成 |
| Author Contributions | 必須 | 単著なので簡潔 | 🟡 | 単著ステートメント |
| Funding | 必須記載 | 未記載 | ❌ | 既存 grant + 内藤記念採択結果待ち |
| Declaration of Interests / Competing Interests | 必須 | 未記載 | ❌ | 新規作成（COI なし） |
| Cover letter | 必須 | Cell Systems 用あり | ❌ | **Brain 用に書き直し** |
| Suggested reviewers | （Brain ガイドラインに明記なし・通常推奨）| Cell Systems 用候補あり | 🟡 | neurology 系を強化 |
| Excluded reviewers | （同上）| Cell Systems 用あり | 🟡 | 同じ流用可能 |
| Pre-submission inquiry | **不可（Original Article）**| - | ❌ | **直接 full submission** |
| Methodological paper reject | "preliminary reports and methodological papers are rejected" | F5 framework が methodological に見える | ⚠️ | **pitch transformation 必須** |

凡例：✅ 適合、🟡 軽微な調整、❌ 要新規作成・大改修、⚠️ scope リスク

---

## ❌ 要対応項目（重要度順）

### 1. Abstract の 400 words structured 化【最重要・scope リスク回避にも直結】

**現状（149 words 非構造）**:
> Reactive astrocyte transitions drive pathology across diverse neuroinflammatory disorders... [149 words]

**Brain 標準（structured, ≤400 words）**:
```
**Background**: clinical 背景・gap statement・本研究の問い（80-120 words）
**Methods**: snRNA-seq cohort・解析手法・AI framework の概要（80-120 words）
**Results**: 30 lncRNAs・DAA vs globally-suppressed・F5 AUC 結果・GWAS/eQTL 関連（120-160 words）
**Conclusions**: 臨床含意・therapeutic target / biomarker prospect・neurology relevance（60-80 words）
```

**設計指針**:
- "framework" "ablation" "modality" 等の computational vocabulary を後退
- "patients" "neuroinflammation" "therapeutic" "biomarker" "clinical translation" 語を前面
- 計算手法は Methods subsection で簡潔記載（具体的 AUC 等は Results）

別ファイル [06_abstract_400w_structured.md](06_abstract_400w_structured.md) で起草予定。

### 2. AMA Reference Style 変換

Brain は **AMA 11th edition の superscript numbered 形式**：

```
Triggs WJ, et al. Lateralized asymmetry of facial motor evoked potentials. Neurology. 2005;65:541-544.
```

引用は本文中で `text.^1,2` のように superscript で示す。

**変換戦略**:
- Zotero / Mendeley の CSL に "American Medical Association 11th edition" が標準収録されている
- 現 reference list（[07_reference_list.md](../../manuscript/v2_polished/07_reference_list.md)）の各エントリを AMA 形式に手動 or 自動変換
- 自己引用（Tani 系）は [feedback_manuscript_reference_verification.md] ルールで PubMed 検証必須

別ファイル [07_references_AMA_conversion.md](07_references_AMA_conversion.md) で実施計画。

### 3. STAR Methods → Standard Methods 復元

Cell Systems 用に STAR 化準備中だったが、Brain は **standard Methods**：

```
Materials and Methods
  Datasets and human cohort metadata
  snRNA-seq data integration and quality control
  Astrocyte identification and subtyping
  Cross-disorder differential expression analysis
  Pseudobulk DESeq2 analysis
  Gene-set enrichment analysis
  Multimodal AI framework (F5)
  Statistical analysis
  Data and code availability
```

→ [02_format_compliance_check.md (Cell Systems 版)](../02_cell_systems_inquiry/02_format_compliance_check.md) の §1 STAR 再構成計画は**スキップ**。現 [05_methods.md](../../manuscript/v2_polished/05_methods.md) の構造をほぼ維持。

### 4. 臨床含意章の追記（Discussion セクション拡張）

methodological reject 回避のため、Discussion に **clinical implications** subsection を新設：

```markdown
## Clinical implications

### Therapeutic target candidates
The 30 pan-neuroinflammation lncRNAs...
RMST modulation in DAA states offers a precision-medicine handle for...
LIFR-AS1 / ARHGAP5-AS1 globally suppressed loci suggest combination...

### Biomarker development
Pan-disease lncRNA signatures may stratify reactive astrocyte burden in CSF / brain biopsy / postmortem...

### Cross-disorder mechanism unification
The convergence of AD, ALS, MS, MDD on shared astrocyte lncRNA programs supports...
```

**word budget**: 5,150 → 5,800-6,000 words の範囲で 600-800 words 追加可能。

### 5. Acknowledgments / Author Contributions / Funding / Declarations

```markdown
## Acknowledgments
The author thanks [collaborators if any] for helpful discussions.

## Funding
This work was supported by [JSPS KAKENHI grant number ... / pending grants — 投稿時確定].

## Competing interests
The author declares no competing interests.

## Author contributions
H.T. conceived the project, designed the analyses, performed all computational work, interpreted the results, and wrote the manuscript.
```

### 6. Cover Letter — Brain 用に書き直し

→ [04_cover_letter_brain.md](04_cover_letter_brain.md) で別途起草。

---

## 🟡 軽微な調整項目

### Title 調整

現タイトル: "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions"（12 words）

→ Brain 向け推奨: **「turnover-coupled」を弱め、neurology audience が直感する語へ調整**

候補:
- "Cross-disorder atlas of astrocyte long non-coding RNAs identifies markers of reactive transitions across Alzheimer's, ALS, multiple sclerosis, and major depressive disorder"（22 words・neurology audience に明確）
- "Long non-coding RNA signatures of reactive astrocyte transitions converge across four neurological disorders"（13 words・bowed 簡潔）
- "Pan-neuroinflammation atlas of astrocyte long non-coding RNAs across Alzheimer's disease, ALS, multiple sclerosis, and depression"（15 words）

詳細は [03_pitch_transformation.md](03_pitch_transformation.md)。

### Highlights は削除（or 残置）

Brain は highlights を求めないが、cover letter 補強として残しても害なし。submission portal の指示に従う。

### Figure 数の整理

現在 4 main + 5 supplementary。Brain は計 8 (main + table) まで。
- Main 4 図 + Table 2-3 = 6-7 で収まる
- Supplementary は別 file 扱いで本数制限外（通常）

---

## ✅ 維持できる項目（v2_polished から大改修不要）

- 30 lncRNAs・DAA vs globally-suppressed の核心結果
- F5 multimodal AI framework の数値（AUC 0.64 vs 0.44）
- snRNA-seq cohort（97,692 cells from 4 disorders）
- 自己引用検証ルール（[feedback_manuscript_reference_verification.md] 既適用）

---

## アクション順序（5-19 月曜から想定）

### Week 1（5/19-5/23）
- [ ] Abstract 400 words structured 起草（[06_abstract_400w_structured.md]）
- [ ] Title 候補 3-5 案 → 先生が選定
- [ ] Discussion に Clinical implications subsection 追記（v3_brain ドラフト）
- [ ] Cover letter v1 polish

### Week 2（5/26-5/30、内藤記念 5/29 と衝突注意）
- [ ] AMA references 変換（Zotero CSL）
- [ ] Suggested reviewers neurology 系強化
- [ ] Figure 整理（main 4 + table 2-3 で 8 以内）
- [ ] Funding section 確定（科研費 / 内藤結果待ち の文言）

### Week 3（6/2-6/6）
- [ ] 3 段階 polish（Claude → Gemini → ChatGPT）
- [ ] GitHub repo 公開方針確定
- [ ] Editorial Manager portal 操作・metadata 入力
- [ ] **投稿**

---

## 出典

- [Brain General Instructions to Authors](https://academic.oup.com/brain/pages/General_Instructions)
- [Brain Information for Authors](https://academic.oup.com/brain/pages/Information_for_Authors)
- AMA Manual of Style, 11th Edition
