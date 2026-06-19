# 3-Stage Polish Plan — Cell Systems Submission

**作成日**: 2026-05-12
**対象**: Cell Systems 投稿向け manuscript + inquiry letter + cover letter
**標準ワークフロー**: [feedback_high_impact_paper_workflow.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md)

---

## 3段階polish の流れ（TiBS流確立済）

```
Stage 1: Claude (v1 → v2)
  ↳ 初期 editorial review・flow・terminology・hype word 除去

Stage 2: Gemini (v2 → v3)
  ↳ Independent re-read for blind-spots・factual checks・alternative phrasings

Stage 3: ChatGPT (v3 → v4)
  ↳ Final editorial polish・abstract tightening・journal-specific style
```

各 stage の prompt を以下に格納。本フォルダ内の inquiry email / cover letter / manuscript section を順次 polish。

---

## 対象ドキュメント別の polish スケジュール

### A. Pre-submission Inquiry Email（Inquiry先行ルートを選択時の最優先）

| Stage | Tool | Input | Output | 推定所要 |
|-------|------|-------|--------|---------|
| 1 | Claude | [03_inquiry_email.md](03_inquiry_email.md) v1 | v2 (Claude polish) | 1時間 |
| 2 | Gemini | v2 | v3 | 1時間 |
| 3 | ChatGPT | v3 | v4 (final) | 1時間 |
| 4 | 先生 final review | v4 | submit-ready | 30分 |

### B. Cover Letter（Full submission 時）

同じ流れで [04_cover_letter.md](04_cover_letter.md) v1 → v4

### C. Manuscript 全章（Full submission 時）

各章ごと 3-stage polish。優先順位：

1. **Abstract**（最重要・150 words 厳守）
2. **Introduction**
3. **Discussion**
4. **Results**（数値の正確性のみ確認・rephrase は最小限）
5. **Methods**（STAR 形式への再構成と同時実施）

各章 1-2日。全体で 1-2 週間。

---

## Stage 2 Prompts（Gemini 用）

### Inquiry Email 用 Gemini Prompt

```
You are Dr. Gemini, an independent reviewer experienced in evaluating pre-submission inquiries to top systems biology journals (Cell Systems, Molecular Systems Biology, npj Systems Biology).

Below is a pre-submission inquiry letter from Dr. Hidenori Tani to Cell Systems regarding a cross-disorder lncRNA atlas paper. The previous version of this paper received a soft desk rejection from Nature Neuroscience (rationale: "more appropriate for a specialist journal than for the broad readership"), and the author is now repositioning for Cell Systems based on Gemini's earlier assessment that Cell Systems is the "natural home for pure-Dry papers" of this type.

Please critically review this Inquiry letter and provide:

1. **Scope alignment**: Does the letter convincingly position the work within Cell Systems' specific scope (systems biology, computational frameworks, quantitative biology with mechanistic insight)? What is missing or over-claimed?

2. **Stock phrase / cliché audit**: Identify any phrases that sound generic ("we believe", "natural fit because", "of great interest to your readership", etc.) and propose substitutions.

3. **Factual sanity check**: Are the numerical claims internally consistent? (97,692 astrocytes / 4 disorders / 30 lncRNAs / AUC 0.64 vs 0.44 / "14 of 15 antisense or divergent")

4. **Negative result framing**: The letter mentions "a useful negative result—cross-modal attention fine-tuning underperforms simple concatenation at n=500". Is this framing appropriate for Cell Systems editorial culture, which tends to value negative results in systems biology? Should it be emphasized more, less, or recontextualized?

5. **Closing tone**: Is the closing sufficiently confident without being aggressive, or sufficiently deferential without being weak?

6. **Length and flow**: At ~380 words, is this letter too long for a Cell Systems Inquiry? (The previous Nat Neuro Inquiry was ~285 words.)

7. **Comparison to past success**: For Cell Systems specifically, what successful inquiries you have observed for atlas/resource papers tend to emphasize? Are we missing those elements?

Provide your review in numbered sections corresponding to the questions above. Be concrete: cite specific phrases from the letter you would change, and propose alternatives.

[Inquiry letter v2 text below — paste from 03_inquiry_email.md]
```

### Cover Letter 用 Gemini Prompt

```
You are Dr. Gemini, an independent reviewer with extensive experience evaluating cover letters for Cell Press journals.

Below is a cover letter draft for full submission to Cell Systems of a cross-disorder lncRNA atlas paper. The Pre-submission Inquiry phase [has resulted in / will be skipped — choose].

Please critically review this cover letter for:

1. **First-paragraph hook**: Does the opening grab the editor's attention immediately? Cell Systems editors triage many submissions—does this letter pass the 30-second scan test?

2. **"Three reasons" framing in Paragraph 4**: This is a common cover-letter device. Is it effective here, or does it sound like a checklist? Should it be restructured?

3. **Scope-fit argumentation**: Are the three claims of fit (operationalizes systems-level lncRNA biology / discovery-stage resource / generalizable methodological proposition) genuinely Cell Systems-specific, or could they apply to any computational journal? Tighten the differentiation.

4. **Negative result framing**: As with the Inquiry letter, the cover letter mentions the cross-modal attention underperformance. Is this framing appropriate for cover letter context?

5. **Data and code availability statement**: Is this adequate or should it be expanded (e.g., specifying Zenodo DOI, Code Ocean capsule)?

6. **Closing**: "We would welcome your assessment of this work and look forward to your editorial decision." Is this professional enough for Cell Systems?

7. **Missing elements**: What does a great Cell Systems cover letter typically include that this one lacks?

Provide your review with concrete suggested rewrites for any phrases you flag.

[Cover letter v2 text below — paste from 04_cover_letter.md]
```

### Manuscript Section 用 Gemini Prompt（汎用）

```
You are Dr. Gemini, an independent reviewer with deep expertise in [lncRNA biology / computational neuroscience / multimodal AI / systems biology — adapt per section].

Below is the [Introduction / Discussion / Methods] section of a manuscript on cross-disorder astrocyte lncRNAs prepared for submission to Cell Systems.

Please review for:

1. **Factual accuracy**: Are all numerical and statistical claims internally consistent? Are all citations to other published work correctly framed?

2. **Hype word audit**: Identify and propose removal of words/phrases such as "first", "novel", "paradigm", "groundbreaking", "to our knowledge", "we believe", "strikingly", "interestingly".

3. **Cell Systems editorial style fit**: Cell Systems values: (i) quantitative argument, (ii) explicit treatment of uncertainty and limitations, (iii) modality-conditional thinking, (iv) generalizable methodological contributions. Does this section align?

4. **Citation gaps**: Are there major recent papers (2023-2026) in the lncRNA/astrocyte/systems-biology space that should be cited but aren't?

5. **Negative result framing**: Where the manuscript reports the cross-modal attention underperformance, is this framed as a useful insight or as a defensive disclaimer? Push toward the former.

6. **Flow and connection**: Are paragraph transitions natural? Does the argument build coherently?

7. **Limitations section quality**: Does it pre-empt likely reviewer concerns without being weak?

Provide a numbered review with concrete suggestions.

[Section text below]
```

---

## Stage 3 Prompts（ChatGPT 用）

### Inquiry Email 用 ChatGPT Prompt

```
You are Dr. ChatGPT, a senior editorial polish specialist with experience finalizing pre-submission inquiries for Cell Press journals.

You are receiving a pre-submission inquiry letter for Cell Systems that has already been through:
- Stage 1: Claude initial draft (v1 → v2)
- Stage 2: Gemini independent review (v2 → v3)

Your task is the final editorial polish (v3 → v4) before submission.

Focus on:

1. **Concision**: Tighten every sentence. Cell Systems editors read fast.
2. **Verb economy**: Replace nominalizations with active verbs ("performed an analysis of" → "analyzed").
3. **Cell Systems editorial voice**: Direct, quantitative, modality-conditional, mechanism-aware.
4. **Specific opening sentence**: First sentence should be sharp, specific, and immediately convey the paper's core contribution.
5. **Closing sentence**: Professional, confident, no padding.
6. **Length target**: 280-350 words is ideal for Cell Systems Inquiry.
7. **Subject line**: Propose 2-3 candidate subject lines for the email.

Output:
- Final polished letter (v4)
- A brief change log noting what was modified from v3
- Subject line recommendations

[v3 text below — paste from Gemini-reviewed version]
```

### Cover Letter 用 ChatGPT Prompt

同じ要領で cover letter 用に specialize。

### Manuscript Section 用 ChatGPT Prompt

同様。各章ごとに journal-specific style 微調整。

---

## Stage 1 (Claude) の追加適用

既に v2_polished は Stage 1 完了済。**Cell Systems 用に再 Stage 1 を実施するべきか**：

→ **推奨**：Cell Systems 用に **abstract と inquiry letter** は再 Stage 1 して journal-specific 用語に調整。Manuscript 本体は v2_polished のまま Stage 2 (Gemini) に渡してよい。

---

## ワークフロー実行手順

### Day 1（5/12 火）
- ✅ 草案作成完了（このフォルダの 03, 04 ファイル）
- Stage 1 (Claude) micro-polish — abstract / inquiry letter のみ

### Day 2（5/13 水）
- Gemini に inquiry letter v2 を投げ Stage 2 polish 取得
- Gemini フィードバックを v2 に反映 → v3 作成

### Day 3（5/14 木）
- ChatGPT に v3 を投げ Stage 3 polish 取得
- ChatGPT フィードバックを反映 → v4 (final)
- 先生 final review
- **Cell Systems editorial office へ Inquiry email 送信**（Eastern US Thursday 朝）

### Day 4-5（5/15-16）
- 内藤記念奨励金 5/15 学内提出（既存ライン）
- Cell Systems Inquiry response 待機（Friday return 想定）

### Day 5（5/16 金 or 5/17 土）
- Cell Systems Inquiry response 受信
- **Positive**: Full submission 準備に着手（cover letter Stage 2/3 + manuscript polish + STAR Methods 再構成 + figures + Editorial Manager）
- **Negative**: 次誌（Brain / Acta Neuropathologica / Mol Psychiatry）への即 pivot

---

## Polish ログのフォーマット

Stage ごとに変更を記録：

```markdown
## Stage X (Tool) Polish Log — [Date]

### Issues identified and fixed
1. [Issue] → [Fix]
2. ...

### Issues NOT fixed (deliberate)
- [Issue] — Reason for keeping

### Word count change
- vN: XXX words
- vN+1: YYY words
```

---

## 参考 memory

- [feedback_high_impact_paper_workflow.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md) — 3段階polish 標準化
- [feedback_scholarone_proof_iteration.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_scholarone_proof_iteration.md) — Editorial Manager proof は 2-3 round
- [project_tibs_turnover_review.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/project_tibs_turnover_review.md) — TiBS 投稿で 3段階polish 実証
