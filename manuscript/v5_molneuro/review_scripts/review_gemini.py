#!/usr/bin/env python3
"""Submit manuscript v5_molneuro to Gemini 2.5 Pro for round-specific review.

Usage: python3 review_gemini.py {round1|round2|round3} <manuscript_md> <output_md>
"""
import os
import sys
from pathlib import Path
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv(Path.home() / "claude-work" / ".env")
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY"))

PAPER_META = """Manuscript: "Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"
Single author: Hidenori Tani (Yokohama University of Pharmacy)
Target journal: Molecular Neurobiology (Springer, hybrid, IF ~5-6)
Previous decision: GLIA (Wiley) desk reject 2026-05-25 by EIC Shane Liddelow. Constructive feedback noted "wholly interesting", "thorough integration", "interesting conceptually" but cited (1) entirely computational, (2) mechanistic claims overrun evidence, (3) MDD pooled / ALS limited donors, (4) ML AUC modest.
Phase 1 completed: 49/49 references verified via PubMed/CrossRef (3 DOI corrections applied: Irwin 2023, Tani 2025a, Tani 2025c).
Phase 2 completed: 6 internal consistency issues fixed (abstract overclaim, Figure 4 panel mismatch, 5 missing SI citations, citation-claim mismatch in JAK-STAT3 section).
Analytical content: 97,692 cortical astrocyte nuclei from 136 donors; 30-lncRNA pan-neuroinflammation core (2 in all-4, 28 in ≥3-of-4 disorders); DAA-specific class (RMST, LINC01515, MEF2C-AS1) vs globally-suppressed class (LIFR-AS1, ARHGAP5-AS1); 14/15 most down-regulated lncRNAs from antisense/divergent loci; F5 multimodal framework (RNA-FM + ViennaRNA + turnover proxies); task-specific modality effectiveness (turnover AUC 0.64 for DAA discrimination)."""

PROMPTS = {
    "round1": f"""You are reviewing a manuscript for *Molecular Neurobiology* (Springer). ChatGPT (GPT-4o) has already produced a Round 1 review focused on structural and logical coherence; consider this a SECOND-ORDER review focused on what a critical biologist might flag that GPT might have missed.

{PAPER_META}

Your review focus for THIS ROUND (Round 1, biologist perspective): **biological coherence and fact-check**.

Evaluate:
- Are the disease-association claims for MEF2C, NEAT1, BACE1-AS, and other named lncRNAs accurate to the cited primary literature?
- Are claims about RMST function (SOX2 interaction, neurogenesis, cancer) accurate?
- Is the DAA framework (Habib 2020) correctly used vs misappropriated?
- Is the description of SEA-AD Astro_6 supertype consistent with the actual SEA-AD taxonomy?
- Are statements about JAK-STAT3 in reactive astrogliosis correctly attributed?
- Are antisense vs divergent lncRNA mechanistic claims biologically defensible?
- Are missing 2024-2026 lncRNA neuroscience references that should be cited?

Provide:
1. **Biological accuracy issues** (specific quotes with section reference)
2. **Missing recent references** (with PMID if known; 2024-2026 priority)
3. **Logical leaps GPT may have missed** (especially around mechanism inference)
4. **Specific revisions** with rationale""",

    "round2": f"""You are reviewing a manuscript for *Molecular Neurobiology*. ChatGPT has already produced Round 2 (technical accuracy) and revisions integrated.

{PAPER_META}

Your focus for THIS ROUND (Round 2, integration with field): **differentiation from competing work and novelty calibration**.

Evaluate:
- How does this atlas compare to Habib 2020 (DAA), Sadick 2022 (subtype-specific astrocyte), Schröder 2024 (PRDM16-DT)? Is novelty justified?
- Are there 2024-2026 cross-disorder astrocyte single-cell studies that would compete with or strengthen this work?
- How does the F5 multimodal framework compare to LncADeep 2.0 (Zhou 2026), Patel 2026 explainable-AI framework? Is the differentiation clear?
- Is the antisense-host gene "loss of contact" interpretation a fresh framing, or is it already established in the literature?
- Are claims of "novel" or "first" appropriately calibrated?
- Self-citation count audit: how many Tani lab papers cited? (Flag if disproportionate.)

Provide:
1. **Differentiation strength** (1-10 score) with justification
2. **Missing competing references** (2024-2026)
3. **Novelty calibration** assessment (under-claim or over-claim?)
4. **Self-citation audit** (count + recommendation)
5. **Specific revisions** with rationale""",

    "round3": f"""You are reviewing a manuscript for *Molecular Neurobiology*. FINAL POLISH round. ChatGPT (Round 3 reviewer concerns) has been integrated.

{PAPER_META}

Your focus for THIS ROUND (Round 3): **figures, tables, captions, and visual element integration**.

Evaluate:
- Is each main figure caption self-contained (a reader can understand the figure from caption alone)?
- Are panel letters used in order? Does each panel cited in body match the actual figure?
- Are statistical annotations (P-values, FDR, AUC values) consistent between figure captions, body text, and supplementary tables?
- Are all Supplementary Figures (SF1-5) and Supplementary Tables (ST1-6) cited in body?
- Is the cover letter's narrative tightly aligned with the manuscript's key claims?
- Does the abstract deliver the one-sentence take-home in the first or second sentence?

Provide:
1. **Per-figure caption quality** (1-3 sentences per figure)
2. **Statistical annotation consistency** check
3. **In-text Supplementary citation** completeness
4. **Cover letter and abstract polish** items
5. **Final cosmetic items** (typos, redundancies, dangling phrases)""",
}


def main():
    round_name = sys.argv[1]
    manuscript_path = Path(sys.argv[2])
    output_path = Path(sys.argv[3])

    manuscript = manuscript_path.read_text()
    print(f"Manuscript: {manuscript_path} ({len(manuscript.split())} words)")
    print(f"Round: {round_name}")
    print(f"Sending to Gemini 2.5 Pro...")

    model = genai.GenerativeModel("gemini-2.5-pro")
    response = model.generate_content([
        PROMPTS[round_name],
        f"Manuscript:\n\n{manuscript}",
    ])
    review = response.text
    output_path.write_text(review)
    print(f"Gemini review ({round_name}) saved to {output_path}")
    print(f"Review length: {len(review.split())} words")


if __name__ == "__main__":
    main()
