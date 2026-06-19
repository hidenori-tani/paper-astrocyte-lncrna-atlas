# Inquiry Letter External Review Prompts

**目的**: Nature Neuroscience pre-submission inquiry letter を Gemini と ChatGPT に independent review してもらう
**作成日**: 2026-05-02

---

## Prompt 1: Gemini 用（構造・事実・説得力 audit）

以下をそのままコピー&ペーストしてください:

---

```
You are an experienced editor at a top-tier neuroscience journal (Nature Neuroscience tier). I need you to critically review a pre-submission inquiry letter that I am preparing to send to Nature Neuroscience.

# Context
- This is a PRE-SUBMISSION INQUIRY (not a full submission). Goal: get the editor to reply "yes, please send the full manuscript."
- The work is a cross-disorder lncRNA atlas of human cortical astrocytes (4 diseases: AD, ALS, MS, MDD) plus a multimodal AI framework.
- The full manuscript is 4,931 words, 4 main figures, fully completed.
- Author: Associate Professor at a Japanese pharmacy university (mid-career, h-index 23, 48 original papers).
- Target word count for the inquiry: under 300 words.

# Letter to review

[ここに inquiry_letter.md の "Inquiry letter (paste into portal)" セクション本文をペースト]

# What I want from you

Please critique the letter on these dimensions, in this order:

1. **Hook strength (first paragraph)**: Does the opening grab an editor who reads 50+ inquiries per week? If not, suggest a sharper opening.

2. **Claims-to-evidence ratio**: For each claim ("first cross-disorder atlas," "tractable candidates," "generalizable property"), is the supporting evidence in the letter strong enough? Flag any claim that feels under-supported or over-claimed.

3. **Hype audit**: Identify any words/phrases that sound like hype ("first," "novel," "groundbreaking," "paradigm," "comprehensive," "unprecedented"). Suggest neutral substitutes.

4. **Specificity check**: Are the numbers (97,692 cells, 30 lncRNAs, AUC 0.64 vs 0.44) doing useful work, or could they be trimmed for length?

5. **Fit framing**: Does the letter make a clear case for WHY Nature Neuroscience specifically (vs Neuron or Molecular Cell)? Suggest one sentence to strengthen the journal-fit argument if missing.

6. **Closing strength**: Does the closing paragraph give the editor a clear reason to say yes?

7. **Length**: Is the letter the right length, or could 30-50 words be cut without losing impact?

# Output format

Return your review as:
- **Top 3 issues** (most impactful problems, ranked)
- **Sentence-level suggestions** (specific rewrites, original → suggested)
- **One holistic question** that an editor would ask after reading this letter, and whether the letter answers it

Be direct and critical. Do not soften your feedback. I would rather hear "this opening is weak" than "the opening is good but could be slightly stronger."
```

---

## Prompt 2: ChatGPT 用（トーン・文体・読者視点 polish）

以下をそのままコピー&ペーストしてください:

---

```
You are a senior science writer who has helped researchers craft successful Nature/Cell/Science cover letters and pre-submission inquiries for 20 years. I need a tough critique of an inquiry letter draft.

# Context
- This is a pre-submission inquiry (not a full submission) for Nature Neuroscience.
- The author is a Japanese mid-career molecular biologist (associate professor) writing in English as a second language.
- The work: cross-disorder lncRNA atlas of human astrocytes spanning Alzheimer's, ALS, MS, and major depressive disorder, plus a multimodal AI framework that compares pretrained sequence embeddings against turnover-derived features.
- Target: convince an editor to invite full submission.
- Word budget: under 300 words.

# The draft

[ここに inquiry_letter.md の "Inquiry letter (paste into portal)" セクション本文をペースト]

# Your job

Read the letter as if you were the deciding editor. Then give me three things:

## A. Tone & voice audit

- Does this read like a confident, established researcher, or like someone hedging? Flag any hedges ("we believe," "may be," "could provide") that weaken the claims.
- Are there any phrases that sound translated-from-Japanese (overly formal, indirect, or constructed)? Suggest more native-English rewrites.
- Conversely, are there places where the tone is TOO promotional and would make a Nature editor skeptical?

## B. Persuasion structure

A great Nat Neuro inquiry tends to follow this arc:
1. **Problem the field has** (1-2 sentences, specific)
2. **What we did** (1-2 sentences, with one concrete number)
3. **What we found** (2-3 sentences, with the most surprising / counterintuitive finding highlighted)
4. **Why this journal specifically** (1 sentence)
5. **Polite ask** (1 sentence)

Map the current draft to this arc. Where does it deviate, and is the deviation costing the letter impact?

## C. Three concrete rewrites

Pick the THREE sentences in the draft that you think are weakest. For each, provide:
- Original sentence
- Why it's weak (one line)
- Suggested rewrite (one line)

Do not flatter me. If the letter is mediocre, say so directly. If specific phrases sound clichéd or self-evident to a Nature editor (e.g., "we believe this work would interest your readership"), call them out.

# Final question

After your audit: would you, as the editor, reply "yes, send the full manuscript"? Why or why not, in one paragraph.
```

---

## 使い方

1. 上記 2 つの prompt をそれぞれ Gemini と ChatGPT に送信
2. 返ってきたコメントを `gemini_review.md` / `chatgpt_review.md` として同フォルダに保存
3. 私（Claude）に共有していただければ、両者のフィードバックを統合して **v2 inquiry letter** を作成します
4. v2 を確定後、Nature Neuroscience portal に送信

## なぜ役割分担したか

- **Gemini**: 構造・事実・説得力の audit（editor 視点）
- **ChatGPT**: トーン・文体・persuasion arc の polish（writer 視点）

両方とも同じ letter を評価しますが、視点が異なるので重複が少なくなります。両者のコメントが食い違った場合は、私が判断して統合します。

## 注意事項

- Letter の本文は両 AI に貼り付ける際、`inquiry_letter.md` の "Inquiry letter (paste into portal)" セクションのみをコピーしてください（フォルダ構造や Notes セクションは不要）
- どちらの AI も英語のままで問題ありません（先生が日本語で要約しなくても OK）
- Privacy 観点: メールアドレスや名前を AI に渡したくない場合は、letter 末尾の signature 部分（"Sincerely, Hidenori Tani..."）を伏せ字にしても review 品質は変わりません
