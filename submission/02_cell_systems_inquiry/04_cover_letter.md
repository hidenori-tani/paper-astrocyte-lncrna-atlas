# Cover Letter — Cell Systems Full Submission (Draft)

**作成日**: 2026-05-12
**Status**: v1.0 (Claude initial draft — Inquiry positive 後 or full submission 直行時に使用)

---

## Cover Letter — v1.0

```
[Date]

Editor-in-Chief
Cell Systems
Cell Press / Elsevier

RE: Manuscript submission — "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions"

Dear Editor,

Please find enclosed our manuscript "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions" for consideration as an Article in Cell Systems.

Reactive astrocyte state transitions are now recognized as central effectors of neurological disease pathology across distinct disorder classes, yet the non-coding regulatory networks governing these transitions have remained largely uncharted at cross-disease scale. By integrating single-nucleus RNA sequencing of 97,692 human cortical astrocytes from Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder, we identify 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four disorders. These pan-neuroinflammation lncRNAs partition into two functionally separable classes: a disease-associated astrocyte (DAA)–specific class (RMST, LINC01515, MEF2C-AS1) that marks reactive state transitions, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1) that reflects pan-disease astrocyte stress. Strikingly, 14 of 15 strongly down-regulated pan-neuroinflammation lncRNAs originate from antisense or divergent loci of genes encoding astrocyte–neuron contact and motility regulators, providing a coherent loss-of-regulation explanation for the homeostatic process retraction documented in reactive astrocytes.

To interpret these signatures, we developed a multimodal AI framework (F5) that integrates pretrained RNA language model embeddings, RNA secondary structure, and sequence-derived turnover proxies. Through systematic ablation we demonstrate task-specific modality effectiveness: sequence embeddings discriminate lncRNA identity, whereas turnover-related features discriminate functional state transitions (DAA-specific vs globally-suppressed AUC 0.64 vs 0.44). A complementary, useful negative result—cross-modal attention fine-tuning underperforms simple concatenation at n=500—delineates the practical limits of complex multimodal architectures at single-atlas scale, an observation with implications for systems-level non-coding RNA prediction beyond our specific dataset.

We believe this work is a strong fit for Cell Systems for three reasons. First, it operationalizes systems-level lncRNA biology through a quantitative, modality-conditional framework. Second, it provides a discovery-stage computational resource that prioritizes specific lncRNA candidates for downstream mechanistic and therapeutic investigation across multiple neurological disease classes. Third, it advances a generalizable methodological proposition—that distinct biological regimes are best captured by distinct feature modalities—that should interest readers working on non-coding RNA functional prediction in any tissue or disease context.

The manuscript is unpublished and not under consideration elsewhere. All analyses are based on publicly available data; all custom analysis code will be made publicly available upon publication, and we have prepared an anonymous reviewer-access link for peer review. The author declares no competing interests.

Suggested reviewers and excluded reviewers are provided in the appropriate Editorial Manager fields. We have indicated three reviewer exclusions on substantive professional grounds.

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

## v1 → polish 方針

### Stage 2 (Gemini) 想定指摘

- **第4段落の "three reasons" は cliché ではないか**
- **"discovery-stage resource"** の言い回し（Inquiry letter で既出）の重複可否
- **"useful negative result"** の語感（Cell Systems 編集者の好み）
- **"strikingly" は hype word リストに該当**するので削除候補

### Stage 3 (ChatGPT) 想定指摘

- Cell Systems 編集者が好む語彙：systems biology, quantitative framework, modality-conditional, ablation, resource
- closing の "We would welcome your assessment" は適度な deference か
- ORCID 確実に記載

---

## Cover Letter のキー要素チェック

| 必須要素 | 含まれているか |
|---------|---------------|
| Manuscript title | ✅ |
| 投稿先 journal 名 | ✅ |
| Article type 指定 | ✅ "Article" |
| Novelty の 1-2 段落要約 | ✅ |
| Journal scope への適合性説明 | ✅（"three reasons"）|
| Unpublished / not under consideration の宣言 | ✅ |
| Data and code availability の言及 | ✅ |
| Suggested / excluded reviewers の言及 | ✅ |
| 著者の COI 宣言 | ✅ |
| 連絡先（email + ORCID + 所属） | ✅ |
| Lead Contact の指定 | 🟡 cover letter には不要・Resource Availability で記載 |

---

## ⚠️ 投稿前に確定が必要な事項

1. **ORCID**: 先生の ORCID ID を埋める
2. **Funding sources**: 既存 grant や応募中の grant を Acknowledgments で記載するか判断
3. **Co-authors**: 現状単著だが、最終的に共著にするか確定（学生・共同研究者の貢献度評価）
4. **Excluded reviewers**: [05_reviewers_list.md](05_reviewers_list.md) で3名以内に絞る

---

## 関連 memory

- [feedback_high_impact_paper_workflow.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md) — TiBS流 cover letter ワークフロー
