# Manuscript v2_polished × Cell Systems Format Compliance Check

**作成日**: 2026-05-12
**Manuscript 状態**: v2.0 polished (Stage 1 Claude polish, 2026-05-02)
**Target journal**: Cell Systems

---

## サマリ表

| 項目 | Cell Systems 要件 | 現状 v2_polished | 適合 | アクション |
|------|------------------|-----------------|------|-----------|
| Article type | Article (≤7 figs) | 4 main figures | ✅ | Article で投稿 |
| Title | 自由（concise推奨） | 12 words | ✅ | OK |
| Abstract / Summary | ≤150 words | 149 words | ✅ | OK |
| Highlights | 3-4 bullets (~85 chars each) | 3 bullets ある | 🟡 | 文字数確認必要 |
| Main text 構造 | Title→Authors→Lead Contact→Summary→Intro→Results→Discussion→Resource Availability→Acknowledgments→Author Contributions→Declarations | 一般的構造（Resource Availability等なし） | 🟡 | セクション追加必要 |
| Word count main | "one sitting"・ハード上限なし | ~5,150 words | ✅ | OK（短縮余裕あり） |
| STAR Methods | 必須・word count外 | 通常 Methods 形式 | ❌ | **STAR形式へ再構成** |
| Figures | ≤7・color、resolution | 4 main + 5 supplementary | ✅ | 図生成は M6 W1-3 で実施予定 |
| Figure legends | 200-300 words each | outline のみ | 🟡 | 生成時に legend 確定 |
| References | Cell Press 形式 | 一般形式 | 🟡 | Cell Press 形式へ整形 |
| Resource Availability セクション | Lead Contact + Materials + Data & Code 3小節必須 | 不在 | ❌ | **新規作成** |
| Data Availability | GEO accession + 即時 reviewer access | M1-M2 で確認済 | 🟡 | 投稿時の文言整理 |
| Code Availability | GitHub + reviewer 匿名アクセス必須 | 未公開 | ❌ | **GitHub repo 準備・private リンク作成** |
| Acknowledgments | 必須 | 未記載 | ❌ | **新規作成** |
| Author Contributions | 必須 | 単著なので簡潔 | 🟡 | 単著ステートメント |
| Declaration of Interests | 必須 | 未記載 | ❌ | **新規作成（COI なし）** |
| Cover letter | 必須 | 未作成 | ❌ | [04_cover_letter.md](04_cover_letter.md) 参照 |
| Suggested reviewers | 推奨 | 未作成 | 🟡 | [05_reviewers_list.md](05_reviewers_list.md) 参照 |
| Excluded reviewers | ≤3名 | 未作成 | 🟡 | 同上 |

凡例：✅ 適合、🟡 軽微な調整、❌ 要新規作成・大改修

---

## ❌ 要対応項目（5件）

### 1. STAR Methods への再構成 **【最重要】**

Cell Press STAR Methods は固有のセクション構造を持つ：

```
STAR METHODS
├── KEY RESOURCES TABLE
├── RESOURCE AVAILABILITY
│   ├── Lead Contact
│   ├── Materials Availability
│   └── Data and Code Availability
├── EXPERIMENTAL MODEL AND SUBJECT DETAILS
│   (本論文は dry なので "Datasets and human cohort metadata" などに置換)
├── METHOD DETAILS
│   ├── snRNA-seq data integration
│   ├── Astrocyte cell identification
│   ├── Cross-disorder DE analysis
│   ├── Pseudobulk DESeq2
│   ├── Gene-set enrichment
│   ├── Cross-modal F5 framework
│   └── ...
├── QUANTIFICATION AND STATISTICAL ANALYSIS
└── ADDITIONAL RESOURCES (optional)
```

**現状 [05_methods.md](../../manuscript/v2_polished/05_methods.md) を分解して再構成する必要あり**。各小節に bold heading を付与。

参考：[STAR Methods guide for Cell authors](https://els-jbs-prod-cdn.jbs.elsevierhealth.com/pb-assets/journals/research/cell/methods/Methods_Guide-1621906500907.pdf)

### 2. Resource Availability セクション（新規）

Methods の冒頭または main text 末尾に独立小節として配置：

```markdown
## Resource Availability

### Lead contact
Further information and requests for resources should be directed to and will be fulfilled by the Lead Contact, Hidenori Tani (hidenori.tani@yok.hamayaku.ac.jp).

### Materials availability
This study did not generate new unique reagents.

### Data and code availability
- All raw single-nucleus RNA sequencing datasets used in this study are publicly available through GEO under the following accession numbers: GSE174367 (Mathys), GSE174332 (Limone), GSE180759 (Schirmer), GSEXXXXX (Maitra), [etc - 投稿時に全件確定].
- All custom analysis code is available at https://github.com/[user]/astrocyte-lncrna-pan-NI [accession at publication; reviewer access via anonymous link upon request].
- Any additional information required to reanalyze the data reported in this paper is available from the Lead Contact upon request.
```

### 3. Code Availability の実装

Cell Systems は **reviewer の即時匿名アクセス**を要求。

**選択肢**：
- A. GitHub private repo + Editorial Manager 提出時に reviewer-only link 提供
- B. Zenodo DOI 取得 + private until publication
- C. Code Ocean capsule（Cell Systems が推奨する再現性プラットフォーム）

**推奨**: A（GitHub private + reviewer link）。M6 W1-2 で repo を整備、investigator link を Editorial Manager に貼る。

### 4. Acknowledgments・Author Contributions・Declarations の追加

```markdown
## Acknowledgments
This work was supported by [funding sources – 投稿時に確定]. We thank [collaborators if any] for helpful discussions.

## Author contributions
H.T. conceived the project, designed the analyses, performed all computational work, interpreted the results, and wrote the manuscript.

## Declaration of interests
The author declares no competing interests.
```

### 5. Cover Letter（[04_cover_letter.md](04_cover_letter.md) で別途作成）

---

## 🟡 軽微な調整項目

### Highlights の文字数確認

Cell Press は通常 **highlight 1つあたり ~85 characters**（spaces含む）。

現状 v2_polished の highlights：
```
- A cross-disorder integration of 97,692 cortical astrocytes from four neurological disorders identifies 30 lncRNAs concordantly dysregulated in disease. (152 chars)
- Two functional regimes—DAA-specific reactive transition markers (RMST, LINC01515) and globally-suppressed disease lncRNAs (LIFR-AS1, ARHGAP5-AS1)—emerge from astrocyte subtype-resolved analysis. (193 chars)
- Within a multimodal AI framework, turnover-related features carry stronger predictive signal than pretrained sequence embeddings for distinguishing DAA-specific from globally-suppressed lncRNAs (AUC 0.64 vs 0.44). (213 chars)
```

→ いずれも 85 chars 超過。**短縮が必要**。

**推奨修正版**（85 chars以内）：
```
- Cross-disorder atlas of 97,692 human astrocytes reveals 30 pan-disease lncRNAs (79)
- DAA-specific and globally-suppressed lncRNA classes mark reactive astrocyte states (83)
- Turnover features outperform sequence embeddings for predicting DAA-specific lncRNAs (85)
- Multimodal AI prioritizes lncRNAs for mechanistic study of reactive astrocytes (78)
```

### References — Cell Press 形式への整形

Cell Press は author-year でなく numbered citation（Nat Comm に近い）。現状の reference list は Nat Comm 想定なので大きな修正は不要。**citation style file (CSL)** を使えば自動変換可能。

### Figure legends の完成

現在 outline のみ。Cell Press 図 legend は通常 250-350 words（first sentence = title）。M6 W3 で全 legend を執筆。

---

## ✅ 適合済み項目

- Title length・Abstract word count・Article 規模・Limitation 明示・Tone（"first" "paradigm" 等除去済）

---

## アクションサマリ

### 即実施可能（先生確認不要）

- Resource Availability 草案作成 → 投稿時に accession 番号を確定
- Acknowledgments / Author Contributions / Declarations 草案作成
- Highlights 短縮版作成

### 先生判断が必要

- STAR Methods 再構成のタイミング（Inquiry 先行 or 並行）
- GitHub repo 公開方針（private + reviewer link か、public 化か）
- Funding 情報（科研費 + 内藤記念採択待ち の場合は "submitted" or 不記載）

### M6 タイミング（Inquiry positive 後 or full submission 直行時）

- Figures 生成（matplotlib + BioRender + LZW TIFF）
- Figure legends 完成
- Supplementary tables Excel 化
- 3段階polish 全章
- Reference list Cell Press 形式整形
- Editorial Manager portal 操作・metadata 入力

---

## 出典

- [Cell Systems Information for Authors](https://www.cell.com/cell-systems/information-for-authors)
- [Cell Systems Article Types](https://www.cell.com/cell-systems/article-types)
- [STAR Methods guide](https://els-jbs-prod-cdn.jbs.elsevierhealth.com/pb-assets/journals/research/cell/methods/Methods_Guide-1621906500907.pdf)
- [Cell Systems FAQ](https://www.cell.com/cell-systems/faq)
- [Cell Systems Journal Policies](https://www.cell.com/cell-systems/information-for-authors/journal-policies)
- [Cell Systems Final File Requirements](https://www.cell.com/pb-assets/journals/EM/MasterFFCs/CELSFFC-1753703596767.pdf)
