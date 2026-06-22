"""
assemble_table.py
─────────────────
Task 6: Master genetic-ANNOTATION table + pre-registered Tier decision.

HONEST DOWNGRADE (v7, Codex review)
  The earlier version of this module emitted `eqtl_concordant`,
  `host_eqtl_concordant`, and `coloc_pp4` columns. Two of those computations were
  unsound:
    * `host_eqtl_concordant` was set from host-gene-BODY overlap with the GWAS
      locus (a proxy for the eVariant position), which manufactures "concordance"
      — most visibly for MEF2C-AS1.
    * `coloc_pp4` came from coloc_stretch.py, whose approximate-Bayes-factor
      implementation is not a valid colocalization (see coloc_stretch.py docstring).
  The manuscript no longer claims eVariant-GWAS concordance or colocalization, so
  this table reports POSITIONAL GWAS overlap and DESCRIPTIVE eQTL annotation only.

Inputs (results/M7_genetic_anchor/):
  core_loci.tsv          — 25 lncRNA + 14 host rows
  overlap_matrix.tsv     — per-lncRNA GWAS-overlap flags (5 overlapping)
  eqtl_annotation.tsv    — per-gene eQTL annotation from GTEx v8
  enrichment_stats.json  — per-disorder permutation enrichment p-values

Output:
  genetic_anchor_master.tsv  — one row per core lncRNA, columns:
      lncRNA, chr, direction, host_gene, gwas_overlap, overlap_disorders,
      eqtl_present, eqtl_level
  TIER_DECISION.md

Tier decision (downgraded):
  Tier-2 : ≥1 core lncRNA with gwas_overlap=True (positional ±100 kb overlap with a
           disorder GWAS locus), reported as genetic CONTEXT; the panel is not
           globally enriched for GWAS risk loci (enrichment p read from json).
  Tier-0 : no positional GWAS overlap.
  (The former Tier-1 — colocalizing eQTL evidence — is no longer reachable because
   colocalization is not claimed.)
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Dict, List

# Allow imports from this directory whether run directly or via pytest conftest.py
_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from overlap_enrichment import DISORDERS

# ──────────────────────────────────────────────────────────────────────────────
# Paths
# ──────────────────────────────────────────────────────────────────────────────
_REPO = Path(__file__).resolve().parent.parent.parent   # → paper-lncRNA-Brain/
_M7   = _REPO / "results" / "M7_genetic_anchor"

CORE_LOCI_TSV         = _M7 / "core_loci.tsv"
OVERLAP_MATRIX_TSV    = _M7 / "overlap_matrix.tsv"
EQTL_TSV              = _M7 / "eqtl_annotation.tsv"
ENRICHMENT_STATS_JSON = _M7 / "enrichment_stats.json"
MASTER_TSV            = _M7 / "genetic_anchor_master.tsv"
TIER_MD               = _M7 / "TIER_DECISION.md"

# Tier-decision wording (exact strings, pre-registered, downgraded)
_CLAIM: Dict[int, str] = {
    0: "no significant genetic association was observed",
    2: (
        "a subset of core lncRNAs reside in established disease GWAS loci, "
        "providing genetic context; the panel is not globally enriched for GWAS risk loci"
    ),
}


# ──────────────────────────────────────────────────────────────────────────────
# Enrichment significance (computed, not hard-coded)
# ──────────────────────────────────────────────────────────────────────────────

def read_enrichment_sig(
    stats_json: Path = ENRICHMENT_STATS_JSON,
) -> tuple[bool, Dict[str, float]]:
    """Read per-disorder permutation enrichment p-values from enrichment_stats.json.

    Returns (enrichment_sig, per_disorder_p).
    Rule: enrichment_sig is True iff ANY disorder has enrichment_p < 0.05.

    This replaces the previous hard-coded `enrichment_sig=False`.
    """
    with open(stats_json) as fh:
        data = json.load(fh)
    per_disorder: Dict[str, float] = {}
    for disorder, d in data.get("disorders", {}).items():
        per_disorder[disorder] = float(d.get("enrichment_p", 1.0))
    enrichment_sig = any(p < 0.05 for p in per_disorder.values())
    return enrichment_sig, per_disorder


# ──────────────────────────────────────────────────────────────────────────────
# Tier logic (downgraded: positional overlap only)
# ──────────────────────────────────────────────────────────────────────────────

def decide_tier(
    rows: List[Dict],
    enrichment_sig: bool,
) -> Dict:
    """Pre-registered Tier decision for the pan-NI genetic-annotation analysis.

    Parameters
    ----------
    rows : list of dicts, each a core-lncRNA master row. Only `gwas_overlap` (bool)
        and `lncRNA` are consulted.
    enrichment_sig : bool
        True if the global GWAS-overlap permutation enrichment is significant for
        any disorder (computed by read_enrichment_sig); reported in the rationale.

    Returns
    -------
    dict with keys: tier (int), rationale (str), permitted_claim (str)
    """
    overlap_hits = [r for r in rows if r.get("gwas_overlap")]
    if overlap_hits:
        drivers = [r["lncRNA"] for r in overlap_hits]
        enr_txt = "significant" if enrichment_sig else "not significant"
        return {
            "tier": 2,
            "rationale": (
                f"{len(overlap_hits)} core lncRNA(s) positionally overlap a disorder "
                f"GWAS locus (±100 kb): {', '.join(drivers)}. Panel-level permutation "
                f"enrichment is {enr_txt}. Reported as genetic context only "
                "(no colocalization claimed)."
            ),
            "permitted_claim": _CLAIM[2],
        }

    return {
        "tier": 0,
        "rationale": "No positional GWAS overlap found for any core lncRNA.",
        "permitted_claim": _CLAIM[0],
    }


# ──────────────────────────────────────────────────────────────────────────────
# I/O helpers
# ──────────────────────────────────────────────────────────────────────────────

def _load_tsv(path: Path) -> List[Dict]:
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def _parse_bool_flag(val) -> bool:
    """Parse 'yes'/'no'/'1'/'0'/True/False to bool."""
    if isinstance(val, bool):
        return val
    if isinstance(val, int):
        return bool(val)
    return str(val).strip().lower() in ("yes", "true", "1")


# ──────────────────────────────────────────────────────────────────────────────
# Master table builder
# ──────────────────────────────────────────────────────────────────────────────

def assemble_master(
    core_loci: List[Dict],
    overlap: List[Dict],
    eqtl: List[Dict],
) -> List[Dict]:
    """Build one-row-per-core-lncRNA master annotation table (downgraded).

    Columns:
      lncRNA, chr, direction, host_gene, gwas_overlap, overlap_disorders,
      eqtl_present, eqtl_level

    Positional GWAS overlap and descriptive eQTL level only — NO concordance and
    NO colocalization columns.
    """
    overlap_by_gene: Dict[str, Dict] = {r["lncRNA"]: r for r in overlap}
    eqtl_by_gene: Dict[str, Dict] = {}
    for r in eqtl:
        gene_col = r.get("gene", r.get("lncRNA", ""))
        eqtl_by_gene[gene_col] = r

    # Only lncRNA rows (kind='lncRNA') go into master table
    lncrna_rows = [r for r in core_loci if r.get("kind") == "lncRNA"]

    master: List[Dict] = []
    for row in lncrna_rows:
        gene  = row["lncRNA"]
        chrom = row["chr"]
        direc = row.get("direction", "")
        host  = row.get("host_gene", "")

        # --- gwas_overlap and overlap_disorders ---
        ov_row = overlap_by_gene.get(gene, {})
        overlap_disorders = [d for d in DISORDERS if ov_row.get(d, "0") == "1"]
        gwas_overlap = len(overlap_disorders) > 0

        # --- eQTL annotation (descriptive only) ---
        eq_row       = eqtl_by_gene.get(gene, {})
        eqtl_present = _parse_bool_flag(eq_row.get("eqtl_present", "no"))
        eqtl_level   = eq_row.get("eqtl_level", "none")
        host_gene    = eq_row.get("host_gene", "") or host

        master.append({
            "lncRNA":            gene,
            "chr":               chrom,
            "direction":         direc,
            "host_gene":         host_gene,
            "gwas_overlap":      gwas_overlap,
            "overlap_disorders": ",".join(overlap_disorders) if overlap_disorders else "",
            "eqtl_present":      eqtl_present,
            "eqtl_level":        eqtl_level,
        })

    return master


# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────

def main() -> None:
    # ── Load inputs ──────────────────────────────────────────────────────────
    core_loci = _load_tsv(CORE_LOCI_TSV)
    overlap   = _load_tsv(OVERLAP_MATRIX_TSV)
    eqtl      = _load_tsv(EQTL_TSV)

    # ── Build master table ────────────────────────────────────────────────────
    master = assemble_master(core_loci, overlap, eqtl)

    # ── Write TSV (positional overlap + descriptive eQTL only) ────────────────
    cols = [
        "lncRNA", "chr", "direction", "host_gene",
        "gwas_overlap", "overlap_disorders",
        "eqtl_present", "eqtl_level",
    ]
    with open(MASTER_TSV, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols, delimiter="\t")
        writer.writeheader()
        for row in master:
            out = dict(row)
            out["gwas_overlap"] = "True" if row["gwas_overlap"] else "False"
            out["eqtl_present"] = "True" if row["eqtl_present"] else "False"
            writer.writerow(out)
    print(f"Wrote {MASTER_TSV}")

    # ── Enrichment significance (computed from json, not hard-coded) ──────────
    enrichment_sig, per_disorder_p = read_enrichment_sig()
    tier_result = decide_tier(master, enrichment_sig=enrichment_sig)
    tier = tier_result["tier"]
    rationale = tier_result["rationale"]
    permitted_claim = tier_result["permitted_claim"]

    # ── Identify drivers (positional overlap + eQTL level, no concordance) ────
    driver_lines: List[str] = []
    for row in master:
        if not row["gwas_overlap"]:
            continue
        if row["eqtl_present"]:
            evidence = f"brain eQTL present ({row['eqtl_level']}-level)"
        else:
            evidence = "no brain eQTL"
        driver_lines.append(
            f"- **{row['lncRNA']}** ({row['overlap_disorders']}): "
            f"positional GWAS overlap; {evidence}"
        )

    # ── Write TIER_DECISION.md ─────────────────────────────────────────────
    enr_lines = [f"  - {d}: enrichment p = {per_disorder_p.get(d, float('nan')):.4f}"
                 for d in DISORDERS]
    md_lines = [
        "# Tier Decision — Pan-NI Genetic Annotation (downgraded)",
        "",
        f"## Achieved Tier: **{tier}**",
        "",
        f"**Rationale:** {rationale}",
        "",
        "**Permitted claim (exact wording):**",
        f"> {permitted_claim}",
        "",
        "## Evidence drivers (positional GWAS overlap)",
        "",
        "Core lncRNAs that positionally overlap a disorder GWAS locus (±100 kb),",
        "with their descriptive brain-eQTL level:",
        "",
    ] + driver_lines + [
        "",
        "## Enrichment (permutation, computed from enrichment_stats.json)",
        "",
        f"enrichment_sig (any disorder p < 0.05) = **{enrichment_sig}**",
    ] + enr_lines + [
        "",
        "## Notes",
        "",
        "- This table reports POSITIONAL GWAS overlap and DESCRIPTIVE eQTL level only.",
        "- eVariant–GWAS concordance and colocalization (PP4) are NOT reported: the",
        "  former host-gene-body proxy manufactured concordance, and the approximate",
        "  coloc (coloc_stretch.py) is not a valid colocalization. The manuscript makes",
        "  neither claim.",
        "- Overlap window: GWAS locus ±100 kb (permissive given the large merged-locus",
        "  sets: 862 AD / 583 MDD / 180 MS / 32 ALS).",
    ]

    TIER_MD.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"Wrote {TIER_MD}")

    # ── Console summary ────────────────────────────────────────────────────────
    print(f"\nTIER = {tier}")
    print(f"Rationale: {rationale}")
    print(f"Permitted claim: {permitted_claim}")
    print(f"enrichment_sig = {enrichment_sig} (per-disorder p: {per_disorder_p})")
    print()
    print("Core lncRNAs with positional GWAS overlap:")
    for row in master:
        if row["gwas_overlap"]:
            print(
                f"  {row['lncRNA']:<20} disorders={row['overlap_disorders']:<8} "
                f"eqtl_present={row['eqtl_present']}  eqtl_level={row['eqtl_level']}"
            )


if __name__ == "__main__":
    main()
