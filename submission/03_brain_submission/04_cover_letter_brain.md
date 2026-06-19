# 04 Cover Letter — Brain (Oxford) Full Submission

**作成日**: 2026-05-16
**Status**: v1.0 draft（Claude initial・Stage 2/3 polish 後日）
**Target journal**: Brain (Oxford University Press)
**Article type**: Original Article

---

## Cover Letter — v1.0 (Claude draft)

```
[Date]

The Editor-in-Chief
Brain
Oxford University Press

RE: Manuscript submission — Original Article
"Cross-disorder atlas of astrocyte long non-coding RNAs identifies markers of reactive transitions across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"

Dear Editor,

Please find enclosed our manuscript for consideration as an Original Article in Brain.

Reactive astrocyte state transitions are now recognized as central effectors of neurological disease pathology across Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS), multiple sclerosis (MS), and major depressive disorder (MDD). Yet the non-coding regulatory programs underlying these transitions have remained uncharted at cross-disease scale, leaving a gap in the molecular framework needed to prioritise therapeutic targets and biomarkers for neuroinflammatory disorders.

By integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes from these four disorders, we identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four diseases. These pan-neuroinflammation lncRNAs partition into two functionally distinct classes with direct clinical relevance: a disease-associated astrocyte (DAA)–specific class (RMST, LINC01515, MEF2C-AS1) that marks reactive state transitions and may serve as candidate therapeutic targets for blocking pathological astrocyte conversion, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1) that reflects pan-disease astrocyte stress and may inform biomarker development. Notably, 14 of 15 strongly down-regulated pan-neuroinflammation lncRNAs originate from antisense or divergent loci of genes encoding astrocyte-neuron contact and motility regulators, providing a coherent molecular explanation for the homeostatic process retraction documented in reactive astrocytes across neurological disorders.

To prioritise these candidates for downstream investigation, we developed a complementary computational analysis integrating pretrained RNA language model embeddings, RNA secondary structure, and sequence-derived turnover features. This analysis identifies turnover-related features as the strongest predictors for distinguishing DAA-specific markers (AUC 0.64) from globally-suppressed lncRNAs (AUC 0.44), offering an empirical basis for selecting top-priority candidates for mechanistic and translational follow-up.

We believe this work is well suited to Brain for three reasons. First, it provides the first cross-disorder atlas of astrocyte lncRNAs spanning AD, ALS, MS, and MDD — four neurological disorders that together account for substantial global disease burden and that are uniformly within Brain's traditional scope. Second, the work delivers immediately actionable clinical implications: a prioritised list of candidate therapeutic targets (DAA-specific lncRNAs whose modulation could blunt pathological astrocyte transitions) and candidate biomarkers (globally-suppressed lncRNAs reflecting pan-disease stress). Third, the cross-disorder convergence we report supports an emerging unifying view of neuroinflammation that should interest Brain's broad neurological readership, from clinical specialists to translational researchers.

The manuscript is unpublished and not under consideration elsewhere. All single-nucleus RNA sequencing datasets analysed are publicly available; all custom analysis code will be made available upon publication, and we have prepared an anonymous reviewer-access link for peer review. The author declares no competing interests.

Suggested and excluded reviewers are provided in the submission portal. We have indicated reviewer exclusions on substantive professional grounds.

We would welcome your assessment of this work and look forward to your editorial decision.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
601 Matano-cho, Totsuka-ku, Yokohama 245-0066, Japan
Tel: +81-45-859-1300
Email: hidenori.tani@yok.hamayaku.ac.jp
ORCID: [先生のORCID入力]
```

---

## Cell Systems 版 → Brain 版 の差分

| 要素 | Cell Systems 版 | Brain 版 |
|---|---|---|
| 主役 | "multimodal AI framework"・"systems-level lncRNA biology" | **"cross-disorder atlas"・"4 neurological disorders"** |
| F5 framework の位置 | 第2段落で前面・"three reasons" 第1で強調 | 第3段落で支援的に・cover letter 全体の 1/5 程度 |
| Clinical 含意 | 言及程度（"therapeutic candidates"）| **第2段落で前面化**・"therapeutic targets"・"biomarker development"・"clinical relevance" |
| Three reasons | systems biology framework・computational resource・methodological generalization | **cross-disorder atlas・actionable clinical implications・broad neurological readership** |
| 読者像 | systems biologist・computational biologist | **clinical neurologist・neuroscientist・translational researcher** |
| 語彙 | systems, modality, ablation, framework, paradigm, operationalize | atlas, disorders, clinical, therapeutic, biomarker, translational, neurological |

---

## v1 → polish 方針

### Stage 2 (Gemini) 想定指摘
- 第1段落 "uniformly within Brain's traditional scope" は flattery と取られる可能性 → トーン調整
- 第2段落 "may serve as candidate therapeutic targets" は条件付き表現で OK だが "blocking pathological astrocyte conversion" は強すぎる可能性 → 婉曲化検討
- "first cross-disorder atlas" の "first" 主張 → 文献検索で類似先行が無いか再確認（[feedback_manuscript_reference_verification.md] 自己引用検証ルール）
- 第4段落 "three reasons" 構造 cliché 性 → 自然な流れに改稿検討

### Stage 3 (ChatGPT) 想定指摘
- AMA reference style（superscript numbered）に合わせて文献言及がある場合の体裁
- Brain editor が好む語彙：clinical translation, unmet need, precision medicine, mechanism unification
- closing tone・deference の度合い

---

## Cover Letter キー要素チェック

| 必須要素 | 含まれているか |
|---------|---------------|
| Manuscript title | ✅（タイトル候補 A） |
| 投稿先 journal 名 | ✅ Brain |
| Article type 指定 | ✅ Original Article |
| Novelty の 1-2 段落要約 | ✅ |
| Journal scope への適合性説明 | ✅（three reasons）|
| Unpublished / not under consideration の宣言 | ✅ |
| Data and code availability の言及 | ✅ |
| Suggested / excluded reviewers の言及 | ✅ |
| 著者の COI 宣言 | ✅ |
| 連絡先（email + ORCID + 所属） | ✅ |

---

## ⚠️ 投稿前に確定が必要な事項

1. **タイトル最終確定**: A / B / C / D の候補から先生が選定（推奨 A）
2. **ORCID**: 先生の ORCID ID を埋める
3. **Funding sources**: 科研費 / 内藤記念採択結果待ちの記載方針
4. **Co-authors**: 現状単著・最終的に共著にするか確定
5. **"first cross-disorder atlas" の主張**: PubMed で類似先行が無いか先生が確認
6. **第4段落 "three reasons" 構造**: 維持 or 自然 prose 化

---

## 関連

- [01_decision_memo.md](01_decision_memo.md)
- [02_format_compliance_check.md](02_format_compliance_check.md)
- [03_pitch_transformation.md](03_pitch_transformation.md)
- [../02_cell_systems_inquiry/04_cover_letter.md](../02_cell_systems_inquiry/04_cover_letter.md) — Cell Systems 用（参照元）
- メモリ：feedback_high_impact_paper_workflow.md / feedback_manuscript_reference_verification.md
