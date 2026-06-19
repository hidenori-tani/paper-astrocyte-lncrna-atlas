#!/usr/bin/env python3
"""Submit manuscript v5_molneuro to GPT-4o for round-specific review.

Usage: python3 review_chatgpt.py {round1|round2|round3} <manuscript_md> <output_md>
"""
import os
import sys
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv(Path.home() / "claude-work" / ".env")
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

PAPER_META = """Manuscript: "Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"
Single author: Hidenori Tani (Yokohama University of Pharmacy)
Target journal: Molecular Neurobiology (Springer, hybrid, IF ~5-6)
Previous decision: GLIA (Wiley) desk reject 2026-05-25 by EIC Shane Liddelow; positive comments on "thorough integration" and "interesting conceptually" but rejected for (1) entirely computational, (2) mechanistic claims overrun evidence, (3) MDD pooled / ALS limited donors, (4) ML AUC modest (DAA 0.64).
Submission package status: manuscript.docx + Fig1-4 + SupplementaryFig1-5 + SupplementaryTable1-6 + cover_letter + suggested_reviewers all prepared.
Analytical content: 97,692 cortical astrocyte nuclei from 136 donors; 30-lncRNA pan-neuroinflammation core panel; DAA-specific class (RMST, LINC01515, MEF2C-AS1) vs globally-suppressed class (LIFR-AS1, ARHGAP5-AS1); 14/15 most down-regulated lncRNAs from antisense/divergent loci; F5 multimodal framework (RNA-FM + ViennaRNA + turnover proxies); task-specific modality effectiveness (turnover AUC 0.64 for DAA discrimination)."""

PROMPTS = {
    "round1": f"""You are reviewing a manuscript prepared for submission to *Molecular Neurobiology* (Springer).

{PAPER_META}

Your review focus for THIS ROUND (Round 1): **structural integrity and logical flow**.

Evaluate:
- Does each section's logic flow internally (Intro → Methods → Results → Discussion)?
- Do claims in Abstract match the body content (verify each abstract claim against the Results)?
- Are the four panel statements in each figure caption supported by described analyses?
- Is the central claim (task-specific modality effectiveness) consistently invoked across Intro / Results / Discussion?
- How well does the manuscript pre-empt the GLIA editorial weaknesses (entirely computational; mechanistic overreach; modest AUC)?

Provide:
1. **Strengths** (3-5 bullets, specific to the manuscript)
2. **Critical structural / logical issues** (5-10 specific items with section names)
3. **Concrete revision suggestions** (rewording / restructuring with rationale)
4. **Verdict**: would you recommend major / minor / accept revision before submission?

Be technical and specific. Cite specific paragraphs or section names. Do not be flattering.""",

    "round2": f"""You are reviewing a manuscript for *Molecular Neurobiology*. ChatGPT (Round 1) and Gemini have already reviewed structural issues and revisions have been integrated.

{PAPER_META}

Your review focus for THIS ROUND (Round 2): **technical accuracy and computational rigor**.

Evaluate:
- Are method descriptions technically accurate? Specifically: Scanpy / DESeq2 / pyDESeq2 / Harmony usage, Wilcoxon vs pseudobulk choices, RNA-FM embedding pooling, ViennaRNA RNAfold features, 5-fold CV setup, GradientBoosting / LogReg model selection.
- Are statistical claims correctly stated? (cell counts; donor counts; FDR thresholds; AUC ± SD; mean fold-change values; Mann-Whitney one-sided test)
- Is the cross-disorder integration justified? (different platforms, different cell counts per disorder, different annotation provenance)
- Is the F5 framework's "task-specific modality effectiveness" claim adequately supported by the ablation results, or is it an over-interpretation of small AUC differences within noise (consider 5-fold SD overlap)?
- Self-citation count: how many Tani lab references are cited (Tani 2017, Tani 2025a, Tani 2025b, Tani 2012)? Flag if disproportionate.

Provide:
1. **Technical / statistical inaccuracies** (specific to method descriptions and stats)
2. **Missing key references** (lncRNA biology, single-cell brain transcriptomics; PMID if known)
3. **Overclaim assessment** (is "task-specific modality effectiveness" defensible?)
4. **Self-citation count and recommendation**
5. **Specific revisions** with rationale""",

    "round3": f"""You are reviewing a manuscript for *Molecular Neurobiology* — FINAL POLISH round. Rounds 1 and 2 addressed structural and technical issues.

{PAPER_META}

Your review focus for THIS ROUND (Round 3): **anticipated reviewer concerns and last-mile polish**.

Evaluate:
- What concerns would a critical peer reviewer (RNA biology / astrocyte biology PI) raise at this journal?
- What questions should the author pre-empt?
- Are figures and tables described adequately in-text? (Are panel letters introduced in order; does each panel have explanatory text?)
- Are claims about novelty (cross-disorder atlas; antisense locus interpretation; turnover proxy AUC > sequence AUC for DAA) adequately defended vs prior work (Habib 2020 DAA; Sadick 2022; Liddelow 2017)?
- Cover letter and suggested reviewers — are they appropriate for the journal scope?
- Abstract: does it deliver one clear take-home in the first sentence?

Provide:
1. **Top 5 predicted reviewer concerns** (with anticipated questions)
2. **Author response preparation** suggestions (one paragraph per concern)
3. **Last-mile polish items** (specific sentences to tighten; redundancies to cut)
4. **Abstract quality** assessment (suggest a tightened version if needed)
5. **Cover letter assessment** (one paragraph)""",
}


def main():
    round_name = sys.argv[1]
    manuscript_path = Path(sys.argv[2])
    output_path = Path(sys.argv[3])

    manuscript = manuscript_path.read_text()
    print(f"Manuscript: {manuscript_path} ({len(manuscript.split())} words)")
    print(f"Round: {round_name}")
    print(f"Sending to GPT-4o...")

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": PROMPTS[round_name]},
            {"role": "user", "content": f"Manuscript:\n\n{manuscript}"},
        ],
        temperature=0.3,
    )
    review = response.choices[0].message.content
    output_path.write_text(review)
    print(f"ChatGPT review ({round_name}) saved to {output_path}")
    print(f"Review length: {len(review.split())} words")


if __name__ == "__main__":
    main()
