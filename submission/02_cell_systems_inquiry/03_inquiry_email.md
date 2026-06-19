# Cell Systems Pre-submission Inquiry — Email Draft

**作成日**: 2026-05-12
**Status**: v1.0 (Claude initial draft — Stage 2 Gemini + Stage 3 ChatGPT polish 未実施)
**送信先**: systems@cell.com
**送信タイミング**: Wednesday EOD（Thursday review に間に合うように）

---

## Subject line 候補

- **推奨**: "Pre-submission inquiry: Cross-disorder lncRNA atlas of human astrocytes (multimodal AI)"
- 代替: "Inquiry: pan-neuroinflammation astrocyte lncRNA atlas with task-specific multimodal AI"

---

## Email body — v1.0 (Claude draft)

```
Dear Cell Systems Editors,

I am writing to inquire whether the manuscript "Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions" would be of interest for consideration in Cell Systems.

The work integrates single-nucleus RNA sequencing of 97,692 human cortical astrocytes from Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder, and identifies 30 long non-coding RNAs (lncRNAs) concordantly dysregulated across all four disorders. Two functionally separable regimes emerge from astrocyte subtype-resolved analysis: a disease-associated astrocyte (DAA)–specific class (RMST, LINC01515, MEF2C-AS1) marking reactive state transitions, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1) reflecting pan-disease astrocyte stress. Notably, 14 of 15 strongly down-regulated pan-neuroinflammation lncRNAs originate from antisense or divergent loci of genes encoding astrocyte–neuron contact and motility regulators, suggesting a coherent loss-of-regulation mechanism for the homeostatic process retraction documented in reactive astrocytes.

To interpret these signatures computationally, we developed a multimodal AI framework integrating pretrained RNA language model embeddings (RNA-FM), RNA secondary structure features, and sequence-derived turnover proxies. Through systematic ablation, we find that distinct biological regimes are best captured by different feature modalities: sequence embeddings discriminate lncRNA identity, whereas turnover-related features discriminate state transitions (DAA-specific vs globally-suppressed AUC 0.64 vs 0.44). We also report a useful negative result—cross-modal attention fine-tuning underperforms simple concatenation at n=500—delineating practical limits of complex multimodal architectures at single-atlas scale.

We believe this work is a natural fit for Cell Systems because it operationalizes systems-level lncRNA biology through a quantitative, modality-conditional framework, and because it provides a discovery-stage computational resource that prioritizes candidates for downstream mechanistic study. The methodological contribution—task-specific modality effectiveness as a property of non-coding RNA functional prediction—generalizes beyond the reactive astrocyte context to a broader question in systems biology: when do mechanistic features (turnover, structure) outperform learned representations of sequence?

The full manuscript is approximately 5,100 words with four main figures and five supplementary figures. The manuscript is built entirely on publicly available data, with all analysis code prepared for public release. The work is unpublished and not under consideration elsewhere.

I would greatly appreciate your assessment of whether this work falls within the scope of Cell Systems.

Sincerely,

Hidenori Tani, Ph.D.
Associate Professor
Yokohama University of Pharmacy
601 Matano-cho, Totsuka-ku, Yokohama 245-0066, Japan
Tel: +81-45-859-1300
Email: hidenori.tani@yok.hamayaku.ac.jp
```

---

## v1 → v2/v3 polish 方針

### v1 (Claude) → v2 (Gemini) — 想定指摘

- **stock phrases 除去**: "natural fit because" "we believe" などは Gemini 査読で要削除
- **冗長性チェック**: 4段落の長さ妥当性、特に第4段落の "modality-conditional framework" 説明が冗長すぎないか
- **AUC 数値**: Cell Systems 編集者は数値を歓迎する傾向（Nat Neuro と異なる）。Keep でよいか確認
- **"useful negative result"** という表現は Cell Systems の文化に合うか（systems biology 系は negative results を歓迎するが、editor 向け文では強調すぎか）
- **closing**: "I would greatly appreciate your assessment..." は Nat Neuro v2 で削除済の deferential phrase。Cell Systems では適度な deference は許容範囲か

### v2 (Gemini) → v3 (ChatGPT) — 想定指摘

- **flow tightening**: 段落間 transition の自然さ
- **Cell Systems 編集者が好む語彙への置換**: "systems biology", "operationalize", "quantitative framework" は OK・しかし重複しすぎないか
- **closing の polish**: より confident かつ professional に
- **PI 情報**: 投稿規定通りか確認

---

## 既存 Nat Neuro inquiry v2 との差分

| 観点 | Nat Neuro v2 | Cell Systems v1 |
|------|-------------|-----------------|
| Opening | "While reactive astrocytes drive pathology..." | "I am writing to inquire whether..." （直接的） |
| AI フレーミング | "discovery-stage resource... in the spirit of Habib 2020 / Mathys 2019" | "operationalizes systems-level lncRNA biology through a quantitative, modality-conditional framework" |
| Negative result | 含まず | "useful negative result—cross-modal attention fine-tuning underperforms simple concatenation" として明示 |
| Audience appeal | "broad readership" 想定 | "systems biology / non-coding RNA functional prediction" 想定 |
| Length | 285 words | ~380 words（Cell Systems は figures + legends 同梱なので長め可） |
| Numbers | AUC 数値を削除 | AUC 0.64 vs 0.44 を保持 |

---

## 添付物（Cell Systems Inquiry 要件）

Cell Systems の Inquiry は **title + abstract + figures with legends** を email に添付するのが慣行。

**準備物**：
1. ✅ Title — 確定（"Cross-disorder lncRNA atlas of human astrocytes identifies turnover-coupled markers of reactive transitions"）
2. ✅ Abstract — 149 words（[01_title_abstract.md](../../manuscript/v2_polished/01_title_abstract.md)）
3. ⏳ Figures — 4 main figures with legends（M6 W1-3 生成待ち）
   - **Inquiry 段階では、図の outline で代替可能**かを Cell Systems に確認可。ただし**生成済みが望ましい**。
   - 代替案：[06_figures.md](../../manuscript/v2_polished/06_figures.md) の概念図 outline を text 形式で送付

---

## ⚠️ 重要な Inquiry 段階の判断

Cell Systems Inquiry は **figures with legends** を要求する。現状 figures は outline のみ。以下の選択：

**A. Figures 生成後に Inquiry**（推奨・1-2週間遅れ）
- M6 W1-3 で図生成 → Inquiry 送信 → Friday 返答
- 万全な状態で送れる

**B. Outline で Inquiry**（即時可能）
- 図 outline + abstract のみで送信
- 編集者が「図がないと判断できない」と返してくる可能性あり
- 一部の編集者は abstract のみで scope 判定する

**C. Figures 暫定版で Inquiry**（中間）
- 5/13-14 で粗くても matplotlib panel を生成
- BioRender 部分は schematic で代替
- 中間版 figures で Inquiry → Friday 返答

→ **推奨は C**。abstract と図がそろえば編集者が判断しやすく、polish 完璧でなくとも scope 判定は取れる。

---

## 送信前 checklist

- [ ] v1 → v2 (Gemini polish)
- [ ] v2 → v3 (ChatGPT polish)
- [ ] PDF/docx 化（添付候補：abstract + figures with legends）
- [ ] Cell Systems email address 確認（systems@cell.com で正しいか公式サイト再確認）
- [ ] Subject line 最終決定
- [ ] 先生 final review
- [ ] Thursday 朝（Eastern US）に間に合う送信時刻
