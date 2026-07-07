#!/usr/bin/env python3
"""External adversarial review of the v7 (genetic-anchor) manuscript for Brain Research.

Sends the assembled v7 manuscript to OpenAI (GPT) and Google Gemini for a tough,
fair peer review. The author has authorized this external send. API keys are read
from ~/claude-work/.env and are NEVER printed.

Usage:
    python3 run_v7_review.py gemini   # -> review_gemini_v7.md
    python3 run_v7_review.py gpt      # -> review_gpt_v7.md
    python3 run_v7_review.py both
"""
import os
import sys
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path.home() / "claude-work" / ".env")

HERE = Path(__file__).parent
V7 = HERE.parent.parent.parent / "manuscript" / "v7_genetic_anchor"
ORDER = ["02_abstract", "03_introduction", "04_methods", "05_results",
         "06_discussion", "07_figure_legends", "09_references"]


def build_bundle() -> str:
    parts = []
    for stem in ORDER:
        p = V7 / f"{stem}.md"
        if p.exists():
            parts.append(p.read_text())
    supp = V7 / "SUPP_noteS1_F5.md"
    if supp.exists():
        parts.append("\n\n# Supplementary Note S1 (demoted F5 analysis)\n\n" + supp.read_text())
    return "\n\n".join(parts)


PAPER_META = """Manuscript: "Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"
Single author: Hidenori Tani (Yokohama University of Pharmacy). Target journal: Brain Research (Elsevier), Research Report.
PRIOR HISTORY: desk-rejected by 6 venues (Cell Systems, Brain[OUP], Glia, Molecular Neurobiology, Gene). Recurring reason: "entirely computational / descriptive / no experimental or mechanistic validation."
CORE: 103,781 cortical astrocytes across 4 disorders; 25-lncRNA pan-neuroinflammation core (LINC00174 significant in all four; ARHGAP5-AS1/LIFR-AS1 in three), split into DAA-specific vs globally-suppressed classes.
v7 ADDITIONS UNDER REVIEW:
(1) INDEPENDENT REPLICATION - Grubman 2019 (GSE138852, entorhinal cortex, 6 AD/6 control). 16/25 core present; after excluding 2 Y-linked sex-chromosome lncRNAs (consistent with XIST exclusion), 14 tested; 13/14 concordant down-regulation (cell-level), binomial p=1.8e-3; pseudobulk 12/14, p=1.3e-2. Cell-level Wilcoxon is pseudoreplicated across only 6 donors; the directional binomial and donor pseudobulk are the conservative summaries.
(2) GENETIC ANCHOR (declared Tier-2, deliberately honest) - 5/25 core lncRNAs overlap AD/MDD GWAS loci (curated GWAS Catalog: 862 AD, 583 MDD, 180 MS, 32 ALS merged loci; overlap is permissive). NO genome-wide GWAS enrichment (permutation, all n.s.). 18/25 have brain cis-eQTL (GTEx). Colocalization NEGATIVE/inconclusive (PP4<0.05; API gives only significant pairs). MEF2C-AS1 concordance is a gene-body overlap at the HOST gene MEF2C, NOT an eQTL of the lncRNA. The authors frame the core as reactive-state expression markers, NOT germline risk loci.
(3) F5 multimodal AI demoted to Supplementary Note S1 (near-chance AUCs)."""

PROMPT = f"""You are a tough but fair peer reviewer for Brain Research (Elsevier). Review the manuscript below adversarially.

{PAPER_META}

Address each, quoting SPECIFIC sentences/sections:
1. Does the v7 strengthening (independent replication + genetic context) actually overcome the prior desk-reject reason ("computational-only, no validation"), or is it still vulnerable at editorial triage? Be blunt.
2. Statistical validity of the replication: n=6/6 donors, entorhinal cortex (replication) vs the discovery's MTG, 14/25 tested, pseudoreplicated cell-level test, underpowered pseudobulk. Is the directional binomial p=1.8e-3 appropriate or overstated?
3. Genetic anchor: is the Tier-2 framing honest? Does ANY sentence overclaim enrichment, colocalization, or causality? Is "state markers not risk genes" defensible or a rationalization of a null?
4. Any remaining FATAL weakness a reviewer would cite for rejection.
5. Missing key references (esp. 2024-2026 cross-disorder astrocyte / lncRNA work).
6. Concrete, PRIORITIZED revisions (must-fix vs nice-to-have).
Be specific, not generic. Output a structured review."""


def run_gemini(bundle: str) -> str:
    import google.generativeai as genai
    genai.configure(api_key=os.environ.get("GOOGLE_API_KEY") or os.environ.get("GEMINI_API_KEY"))
    last_err = None
    for model_name in ("gemini-3.1-pro", "gemini-2.5-pro", "gemini-1.5-pro"):
        try:
            model = genai.GenerativeModel(model_name)
            resp = model.generate_content([PROMPT, f"MANUSCRIPT:\n\n{bundle}"])
            return f"<!-- model: {model_name} -->\n\n" + resp.text
        except Exception as e:  # noqa
            last_err = f"{model_name}: {e}"
            print(f"  gemini {model_name} failed: {e}", file=sys.stderr)
    return f"GEMINI FAILED (all models). Last error: {last_err}"


def run_gpt(bundle: str) -> str:
    from openai import OpenAI
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    last_err = None
    for model_name in ("gpt-5.2", "gpt-5", "gpt-4o"):
        try:
            resp = client.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": PROMPT + f"\n\nMANUSCRIPT:\n\n{bundle}"}],
            )
            return f"<!-- model: {model_name} -->\n\n" + resp.choices[0].message.content
        except Exception as e:  # noqa
            last_err = f"{model_name}: {e}"
            print(f"  gpt {model_name} failed: {e}", file=sys.stderr)
    return f"GPT FAILED (all models). Last error: {last_err}"


def main():
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    bundle = build_bundle()
    print(f"bundle words: {len(bundle.split())}")
    if which in ("gemini", "both"):
        print("sending to Gemini ...")
        (HERE / "review_gemini_v7.md").write_text(run_gemini(bundle))
        print("  saved review_gemini_v7.md")
    if which in ("gpt", "both"):
        print("sending to GPT ...")
        (HERE / "review_gpt_v7.md").write_text(run_gpt(bundle))
        print("  saved review_gpt_v7.md")


if __name__ == "__main__":
    main()
