# 🚀 Brain (Oxford) Submission Guide — 先生用 portal 入力手順

**作成日**: 2026-05-16
**Status**: 投稿準備完了・先生による portal 入力待ち
**投稿先**: Brain (Oxford University Press), ScholarOne Manuscripts
**Portal URL**: http://mc.manuscriptcentral.com/brain

---

## 📦 投稿パッケージ一覧

[submission/03_brain_submission/](.) に以下のファイルが揃っています：

| # | ファイル | 内容 | アップロード時のラベル |
|---|---|---|---|
| 1 | `manuscript.docx` | Title page + Abstract + Main text + Front matter + References + Figure legends | **Main Document** |
| 2 | `cover_letter.docx` | 編集長宛 cover letter (v2 polish 済み) | **Cover Letter** |
| 3 | `Figure_1.tif` | Cross-disorder atlas (4-panel compound) | **Figure 1** |
| 4 | `Figure_2.tif` | Sense-gene enrichment | **Figure 2** |
| 5 | `Figure_3.tif` | DAA-specific vs globally-suppressed | **Figure 3** |
| 6 | `Figure_4.tif` | F5 multimodal framework | **Figure 4** |

---

## 🎯 投稿前最終チェック（5 分）

| チェック項目 | 確認内容 | 状態 |
|---|---|:---:|
| Title 確定 | "Astrocyte lncRNA atlas across Alzheimer's disease, ALS, multiple sclerosis, and depression" (90 chars / 100 limit) | ✅ |
| Abstract word count | 385 / 400 words limit | ✅ |
| Main text word count | ~4,363 / 6,000 words limit | ✅ |
| References | 49 entries・全 49/49 cited・AMA 11 ed numbered format | ✅ |
| Figures | 4 main figures (within 8 limit) | ✅ |
| Single author | 単著で確定 | ✅ |
| Funding | "No specific funding to declare" | ✅ |
| Competing interests | "No competing interests" | ✅ |
| **ORCID 入力必要** | manuscript.docx の Title page に `[先生のORCID入力]` placeholder あり | ⚠️ |
| **投稿日** | cover_letter.docx の `[Date: 2026-05-16]` を投稿当日に更新 | ⚠️ |

---

## 📝 ScholarOne Brain portal 入力手順

### Step 1: Portal にアクセス・ログイン

1. http://mc.manuscriptcentral.com/brain にアクセス
2. 既存アカウント未保有なら "Create Account" でアカウント作成
3. ログイン後、Dashboard で "Author" タブを開く
4. "Start New Submission" → "Begin Submission"

### Step 2: Manuscript Type 選択

- **Type**: **Original Article** を選択
- Brain の Original Article 要件：6,000 words / 8 figures+tables / 400 words abstract

### Step 3: Title and Abstract 入力

- **Title**: 以下をそのままコピー（90 chars・Brain 100 char limit 内）
  > Astrocyte lncRNA atlas across Alzheimer's disease, ALS, multiple sclerosis, and depression

- **Running Title**: `Astrocyte lncRNA atlas across four disorders`

- **Abstract**: manuscript.docx の Abstract セクション（Background / Methods / Results / Conclusions 各段落）を 4 subheadings の指定欄に分けて貼り付け

### Step 3b: Non-Scientific Summary（323 chars 以内・third person）

portal の "Summary for the non-scientific community" 欄に以下をそのままコピー（**291 chars**）：

> Tani has examined regulatory molecules in brain support cells from patients with Alzheimer's disease, ALS, multiple sclerosis, and depression, and concluded that 30 of these molecules change consistently across all four disorders, offering shared candidates for new therapies and biomarkers.

### Step 4: Keywords

manuscript.docx の Title page から以下 10 個をコピー：

- long non-coding RNA
- reactive astrocyte
- neuroinflammation
- Alzheimer's disease
- amyotrophic lateral sclerosis
- multiple sclerosis
- major depressive disorder
- single-nucleus RNA sequencing
- disease-associated astrocyte
- cross-disorder atlas

### Step 5: Authors and Affiliations

- 単著（Single author）
- **Hidenori Tani, Ph.D.**
- Yokohama University of Pharmacy
- 601 Matano-cho, Totsuka-ku, Yokohama 245-0066, Japan
- hidenori.tani@yok.hamayaku.ac.jp
- ORCID: **【先生のORCID番号を入力】**
- Corresponding author: Hidenori Tani

### Step 6: File Upload

各 PDF / DOCX を該当する file type で uploading：

| Portal の "File Designation" | アップロードするファイル |
|---|---|
| Main Document | `manuscript.docx` |
| Cover Letter | `cover_letter.docx` |
| Figure | `Figure_1.tif` |
| Figure | `Figure_2.tif` |
| Figure | `Figure_3.tif` |
| Figure | `Figure_4.tif` |

順序：Main Document → Cover Letter → Figure 1 → Figure 2 → Figure 3 → Figure 4

### Step 7: Suggested Reviewers（任意）

[05_reviewers_list_brain.md](05_reviewers_list_brain.md) を参考に **先生が PubMed 検証付きで 3 名選定**（Tier 1 推奨領域：DAA biology / AD scRNA-seq / MS astrocyte / lncRNA in CNS）。

**入力フォーマット**:
```
Name: [Full name]
Institution: [Institution name]
Email: [verified institutional email]
Reason: [1-2 sentences on relevance]
```

### Step 8: Excluded Reviewers（任意）

ハラスメント関係者の除外指定可能（最大 2-3 名）。

理由欄は **"personal/professional conflict, prefer not to disclose details"** で十分通る。

### Step 9: Funding / Competing Interests

- **Funding**: "No specific funding to declare"
- **Competing Interests**: "The author declares no competing interests"

### Step 10: Data Availability

manuscript.docx の Data availability セクションをコピー（公開データセット accession 含む）。

### Step 11: 最終確認 → Submit

1. すべての uploaded files を Preview して PDF として表示確認
2. "View Submission" で全項目を最終チェック
3. **Submit** ボタンを押す
4. Submission ID（manuscript number）がメールで届く

---

## 📤 投稿後のフロー

| タイミング | イベント |
|---|---|
| 投稿当日 | 自動受領メール・Submission ID 取得 |
| 1-3 日 | Editorial assistant が format check |
| 1-2 週間 | Editor 段階 triage（desk reject or 査読送付判断） |
| 査読送付された場合 | 2-3 名の reviewer → 4-8 週で査読返答 |
| 査読後 | major revision / minor revision / reject 判断 |

### Desk reject の場合（〜2-3 週で判明）
- Acta Neuropathologica へ pivot（[01_decision_memo.md] の撤退基準参照）

### Revision 要求の場合
- [feedback_high_impact_paper_workflow.md] / [feedback_bbrc_revision_workflow.md] の標準ワークフローに従う

---

## ⚠️ 投稿前最終確認 - 先生作業

投稿ボタンを押す前に：

1. [ ] manuscript.docx を Word で開いて、内容が正しく出力されているか目視確認
2. [ ] ORCID 番号を Title page と portal 両方に正しく入力
3. [ ] 投稿日（`[Date: 2026-05-16]`）を当日に修正
4. [ ] Suggested reviewers 3 名を PubMed 検証付きで選定（メモリ [feedback_no_name_fabrication.md] 厳守）
5. [ ] Excluded reviewers の判断（ハラスメント関係者含めるか）
6. [ ] Cover letter の "first cross-disorder atlas" 主張に問題ないか確認
7. [ ] Figure 4 つすべて開いて、図が崩れていないか確認
8. [ ] Data availability の GitHub URL が "TBD" のままで問題ないか（投稿時は OK、accept 時に確定）

---

## 🛟 投稿システムでのトラブル

- **DOCX が portal で開けない**: PDF に書き出して再アップロード
- **Figure 解像度エラー**: 300 dpi 以上を要求される場合は、TIFF 形式（LZW 圧縮）に変換
- **Word count 警告**: portal で自動 count → manuscript の section heading を一部削減で対応
- **ORCID 必須**: 既登録ない場合は https://orcid.org/register で取得（5 分）

---

## 📋 投稿パッケージのファイル location

```
/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain/submission/03_brain_submission/
├── manuscript.docx          ← Main Document
├── cover_letter.docx        ← Cover Letter
├── Figure_1.tif             ← Figure 1
├── Figure_2.tif             ← Figure 2
├── Figure_3.tif             ← Figure 3
├── Figure_4.tif             ← Figure 4
├── SUBMISSION_GUIDE.md      ← 本ファイル
├── 00_INDEX.md
├── 01_decision_memo.md
├── 02_format_compliance_check.md
├── 03_pitch_transformation.md
├── 04_cover_letter_brain_v2.md
├── 05_reviewers_list_brain.md
└── (manuscript の素材は manuscript/v3_brain/ にあり)
```

---

## 🎉 投稿後にやること

1. メモリ更新: `project_astrocyte_lncrna_paper_submission.md` に "Brain submitted YYYY-MM-DD" を追記
2. SENT_LOG.md 作成（02_cell_systems_inquiry/SENT_LOG.md と同形式）
3. 並走他案件への着手再開（5/29 内藤記念提出に集中）

---

## 関連メモリ

- [feedback_high_impact_paper_workflow.md] — TiBS 流 3 段階 polish ワークフロー
- [feedback_manuscript_reference_verification.md] — 引用検証
- [feedback_no_name_fabrication.md] — reviewer 実名検証
- [feedback_scholarone_proof_iteration.md] — ScholarOne portal proof 2-3 round
