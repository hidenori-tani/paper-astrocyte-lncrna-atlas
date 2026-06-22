"""replication_test.py — Task 11: AD pan-NI core replication in Grubman 2019 cohort.

Provenance note
---------------
Independent replication cohort: Grubman et al. (2019) Nature Neuroscience 22:2087-2097.
"A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease
 reveals cell-type-specific gene expression regulation."
GEO accession: GSE138852.  PMID: 31768052.
DOI: 10.1038/s41593-019-0539-4.

This is NOT Mathys et al. 2019 (Nature 570:332-337; ROSMAP prefrontal cortex).
GSE138852 is entorhinal cortex (Grubman).
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Sequence

import pandas as pd
from scipy.stats import binomtest

# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

# Y-linked sex-chromosome lncRNAs are excluded from the replication test for
# consistency with the discovery atlas's exclusion of XIST (sex-chromosome artifact).
# The excluded set is DERIVED from core_loci.tsv (chromosome == 'Y') by
# _load_y_linked_lncrnas() below — NOT hard-coded by gene name. For the current pan-NI
# core it evaluates to {TTTY10, TTTY14} (both chr Y), which are known to show
# sex-biased expression; keeping them in a mixed-sex cohort would introduce the same
# artifact class as XIST.

GRUBMAN_CITATION = {
    "accession": "GSE138852",
    "reference": (
        "Grubman A et al. (2019) A single-cell atlas of entorhinal cortex from "
        "individuals with Alzheimer's disease reveals cell-type-specific gene "
        "expression regulation. Nature Neuroscience 22:2087-2097."
    ),
    "pmid": 31768052,
    "doi": "10.1038/s41593-019-0539-4",
    "brain_region": "entorhinal cortex",
    "note_provenance": (
        "CORRECTED: previously mislabeled as Mathys et al. 2019 Nature 570:332-337 "
        "(ROSMAP prefrontal cortex). GSE138852 is Grubman et al. 2019 "
        "(entorhinal cortex, Nature Neuroscience)."
    ),
}


def replication_rate(
    discovery_dir: str,
    repl_df: pd.DataFrame,
    gene_col: str,
    lfc_col: str,
    p_col: str,
    core_genes: Sequence[str],
    fdr_col: str,
    fdr_thresh: float = 0.05,
    p_nominal: float = 0.05,
) -> dict:
    """Compute replication statistics for a set of core lncRNAs.

    Parameters
    ----------
    discovery_dir : str
        Discovery direction for ALL core genes: "down" or "up".
    repl_df : pd.DataFrame
        DE table from the replication cohort. Must contain gene_col, lfc_col, p_col,
        and fdr_col.
    gene_col : str
        Name of the gene-name column in repl_df.
    lfc_col : str
        Name of the log2 fold-change column in repl_df.
    p_col : str
        Name of the nominal p-value column in repl_df.
    core_genes : sequence of str
        Gene names to test (e.g. the 16 testable AD pan-NI core lncRNAs).
    fdr_col : str
        Name of the FDR/BH-adjusted p-value column.
    fdr_thresh : float
        FDR significance threshold (default 0.05).
    p_nominal : float
        Nominal p-value threshold (default 0.05).

    Returns
    -------
    dict with keys:
        n_tested                  — number of core genes present in repl_df
        n_concordant_direction    — concordant with discovery direction (any p)
        n_sig_concordant          — concordant AND p < p_nominal
        n_sig_fdr_concordant      — concordant AND fdr < fdr_thresh
        direction_concordance_rate — n_concordant_direction / n_tested
        binomial_p                — two-sided binomial test vs p=0.5
    """
    if discovery_dir not in ("down", "up"):
        raise ValueError(f"discovery_dir must be 'down' or 'up', got {discovery_dir!r}")

    # Index the replication DF by gene name for fast lookup
    df = repl_df.set_index(gene_col)

    # Restrict to core genes that exist in the replication cohort
    testable = [g for g in core_genes if g in df.index]
    n_tested = len(testable)

    if n_tested == 0:
        return {
            "n_tested": 0,
            "n_concordant_direction": 0,
            "n_sig_concordant": 0,
            "n_sig_fdr_concordant": 0,
            "direction_concordance_rate": float("nan"),
            "binomial_p": float("nan"),
        }

    subset = df.loc[testable]

    # Concordance: lfc sign must match discovery direction
    if discovery_dir == "down":
        concordant_mask = subset[lfc_col] < 0
    else:
        concordant_mask = subset[lfc_col] > 0

    n_concordant = int(concordant_mask.sum())
    n_sig_concordant = int((concordant_mask & (subset[p_col] < p_nominal)).sum())
    n_sig_fdr_concordant = int((concordant_mask & (subset[fdr_col] < fdr_thresh)).sum())

    direction_rate = n_concordant / n_tested

    binom_result = binomtest(n_concordant, n_tested, 0.5, alternative="two-sided")
    binomial_p = float(binom_result.pvalue)

    return {
        "n_tested": n_tested,
        "n_concordant_direction": n_concordant,
        "n_sig_concordant": n_sig_concordant,
        "n_sig_fdr_concordant": n_sig_fdr_concordant,
        "direction_concordance_rate": direction_rate,
        "binomial_p": binomial_p,
    }


# ---------------------------------------------------------------------------
# Main: load data, compute, write outputs
# ---------------------------------------------------------------------------

# Paths relative to repo root (resolved from this file's location)
_REPO_ROOT = Path(__file__).resolve().parents[2]
_CORE_LOCI = _REPO_ROOT / "results" / "M7_genetic_anchor" / "core_loci.tsv"
_COHORT2_DE = _REPO_ROOT / "results" / "M7_replication" / "cohort2_astro_lncRNA_DE.csv"
_COHORT2_META = _REPO_ROOT / "results" / "M7_replication" / "cohort2_meta.json"
_OUT_SUMMARY = _REPO_ROOT / "results" / "M7_replication" / "replication_summary.json"
_OUT_TABLE = (
    _REPO_ROOT / "results" / "M7_replication" / "Supplementary_replication_table.tsv"
)


def _load_core_lncrnas() -> list[str]:
    """Return the 25 AD pan-NI core lncRNA gene names (lncRNA rows only)."""
    df = pd.read_csv(_CORE_LOCI, sep="\t")
    return df.loc[df["kind"] == "lncRNA", "lncRNA"].tolist()


def _load_y_linked_lncrnas() -> set[str]:
    """Return the set of core lncRNAs on chromosome Y, derived from core_loci.tsv.

    Computed from the chromosome column (chr == 'Y' after stripping any 'chr' prefix),
    NOT hard-coded by gene name. For the current pan-NI core this is {TTTY10, TTTY14}.
    These are excluded from the directional replication test for consistency with the
    discovery atlas's exclusion of XIST (sex-chromosome artifact).
    """
    df = pd.read_csv(_CORE_LOCI, sep="\t")
    lnc = df[df["kind"] == "lncRNA"].copy()
    chrom = (
        lnc["chr"].astype(str)
        .str.replace("chr", "", case=False, regex=False)
        .str.upper()
    )
    return set(lnc.loc[chrom == "Y", "lncRNA"])


def _build_per_gene_table(
    core_genes: list[str],
    repl_df: pd.DataFrame,
    excluded_sex_chrom: set[str] | None = None,
) -> pd.DataFrame:
    """Build per-gene supplementary table for the 16 present core lncRNAs.

    Genes in excluded_sex_chrom are included in the table with
    excluded_sex_chromosome=True for transparency, but are NOT counted in the
    concordance test.  This mirrors the discovery atlas's transparent treatment
    of XIST (sex-chromosome artifact).

    The table reports both nominal P and BH-adjusted FDR for the cell-level and batch
    pseudobulk arms (fdr_cell, fdr_pseudobulk) so that the Fig 5 "9 FDR survivors" claim
    is substantiated directly from the deposited table (ST8).
    """
    if excluded_sex_chrom is None:
        excluded_sex_chrom = set()
    df = repl_df.set_index("gene")
    rows = []
    # Include all present genes (retained + excluded) for a complete table
    all_genes_to_show = [g for g in core_genes if g in df.index]
    # Also add back excluded sex-chrom genes so the table is transparent
    all_genes_to_show_set = set(all_genes_to_show)
    for g in excluded_sex_chrom:
        if g in df.index and g not in all_genes_to_show_set:
            all_genes_to_show.append(g)
    for gene in sorted(all_genes_to_show):
        row = df.loc[gene]
        lfc_cell = float(row["log2FC_cell"])
        p_cell = float(row["p_cell"])
        fdr_cell = float(row["fdr_cell"])
        lfc_pb = float(row["log2FC_pseudobulk"])
        p_pb = float(row["p_pseudobulk"])
        fdr_pb = float(row["fdr_pseudobulk"])
        concordant_cell = lfc_cell < 0  # discovery direction = "down"
        is_excluded = gene in excluded_sex_chrom
        rows.append({
            "gene": gene,
            "discovery_dir": "down",
            "log2FC_cell": round(lfc_cell, 4),
            "p_cell": round(p_cell, 6),
            "fdr_cell": round(fdr_cell, 6),
            "log2FC_pseudobulk": round(lfc_pb, 4),
            "p_pseudobulk": round(p_pb, 6),
            "fdr_pseudobulk": round(fdr_pb, 6),
            "concordant_cell": concordant_cell,
            "excluded_sex_chromosome": is_excluded,
        })
    return pd.DataFrame(rows)


def main() -> None:
    # ------------------------------------------------------------------
    # 1. Update cohort2_meta.json: fix Mathys → Grubman provenance
    # ------------------------------------------------------------------
    with open(_COHORT2_META) as fh:
        meta = json.load(fh)

    # Replace the erroneous Mathys reference
    if "source" in meta:
        meta["source"]["reference"] = GRUBMAN_CITATION["reference"]
        meta["source"]["pmid"] = GRUBMAN_CITATION["pmid"]
        meta["source"]["doi"] = GRUBMAN_CITATION["doi"]
        meta["source"]["provenance_note"] = GRUBMAN_CITATION["note_provenance"]

    with open(_COHORT2_META, "w") as fh:
        json.dump(meta, fh, indent=2)
    print(f"[OK] cohort2_meta.json updated (Mathys→Grubman PMID {GRUBMAN_CITATION['pmid']})")

    # ------------------------------------------------------------------
    # 2. Load inputs
    # ------------------------------------------------------------------
    core_all = _load_core_lncrnas()          # 25 lncRNAs
    repl_df = pd.read_csv(_COHORT2_DE)

    # The 16 testable genes are in cohort2_meta.json; derive programmatically
    present_in_cohort = set(repl_df["gene"])
    core_present = [g for g in core_all if g in present_in_cohort]
    # Exclude Y-linked sex-chromosome lncRNAs for consistency with the discovery atlas's
    # exclusion of XIST (chrX sex-chromosome artifact). The excluded set is DERIVED from
    # core_loci.tsv (chromosome == 'Y'), not hard-coded; it evaluates to {TTTY10, TTTY14}.
    y_linked = _load_y_linked_lncrnas()
    excluded_present = sorted(y_linked & set(core_present))
    core_testable = [g for g in core_present if g not in y_linked]
    n_excluded_sex_chrom = len(core_present) - len(core_testable)
    exclusion_rule = "chromosome == 'Y' in core_loci.tsv (XIST-consistent sex-chromosome exclusion)"
    print(f"[INFO] Core lncRNAs: {len(core_all)} total, {len(core_present)} present in cohort, "
          f"{n_excluded_sex_chrom} excluded (Y-linked, rule='{exclusion_rule}': {excluded_present}), "
          f"{len(core_testable)} retained for the directional replication test")

    # ------------------------------------------------------------------
    # 3. Compute replication stats for cell-level and pseudobulk
    # ------------------------------------------------------------------
    stats_cell = replication_rate(
        discovery_dir="down",
        repl_df=repl_df,
        gene_col="gene",
        lfc_col="log2FC_cell",
        p_col="p_cell",
        core_genes=core_testable,
        fdr_col="fdr_cell",
        fdr_thresh=0.05,
    )

    stats_pb = replication_rate(
        discovery_dir="down",
        repl_df=repl_df,
        gene_col="gene",
        lfc_col="log2FC_pseudobulk",
        p_col="p_pseudobulk",
        core_genes=core_testable,
        fdr_col="fdr_pseudobulk",
        fdr_thresh=0.05,
    )

    # ------------------------------------------------------------------
    # 4. Print headline numbers
    # ------------------------------------------------------------------
    print("\n=== AD pan-NI core replication (Grubman 2019 entorhinal cortex) ===")
    print(f"  Cell-level  : {stats_cell['n_concordant_direction']}/{stats_cell['n_tested']} "
          f"concordant ({stats_cell['direction_concordance_rate']:.0%}), "
          f"{stats_cell['n_sig_concordant']} nominally sig., "
          f"binomial p = {stats_cell['binomial_p']:.4f}")
    print(f"  Pseudobulk  : {stats_pb['n_concordant_direction']}/{stats_pb['n_tested']} "
          f"concordant ({stats_pb['direction_concordance_rate']:.0%}), "
          f"{stats_pb['n_sig_concordant']} nominally sig., "
          f"binomial p = {stats_pb['binomial_p']:.4f}")

    # ------------------------------------------------------------------
    # 5. Write replication_summary.json
    # ------------------------------------------------------------------
    n_present = len(core_present)
    n_excluded_sc = len(excluded_present)
    summary = {
        "cohort": GRUBMAN_CITATION,
        "n_discovery_core_lncrnas": len(core_all),
        "n_present_in_cohort": n_present,
        "n_absent_in_cohort": len(core_all) - n_present,
        "n_excluded_sex_chromosome": n_excluded_sc,
        "excluded_sex_chromosome_genes": excluded_present,
        "sex_chromosome_exclusion_rule": exclusion_rule,
        "n_testable_in_cohort": len(core_testable),
        "discovery_direction_all": "down",
        "cell_level": stats_cell,
        "pseudobulk": stats_pb,
        "interpretation": (
            f"Of {n_present} AD pan-NI core lncRNAs present in the "
            f"Grubman 2019 entorhinal cortex cohort, {n_excluded_sc} "
            f"Y-linked sex-chromosome lncRNAs ({', '.join(excluded_present)}; "
            f"derived as {exclusion_rule}) were excluded "
            f"for consistency with the discovery atlas's exclusion of XIST "
            f"(sex-chromosome artifact with known sex-biased expression), "
            f"leaving {len(core_testable)} tested. "
            f"Of these, {stats_cell['n_concordant_direction']} "
            f"({stats_cell['direction_concordance_rate']:.0%}) were down-regulated in "
            f"the same direction as discovery at the cell level "
            f"(binomial two-sided p = {stats_cell['binomial_p']:.4e}; "
            f"n_nominal_p05 = {stats_cell['n_sig_concordant']}). "
            "Batch pseudobulk analysis (3 AD vs 3 control batches) was underpowered "
            "for most genes."
        ),
    }

    with open(_OUT_SUMMARY, "w") as fh:
        json.dump(summary, fh, indent=2)
    print(f"\n[OK] Written: {_OUT_SUMMARY}")

    # ------------------------------------------------------------------
    # 6. Write per-gene supplementary table
    #    (includes TTTY10/14 marked excluded_sex_chromosome=True for transparency)
    # ------------------------------------------------------------------
    per_gene_df = _build_per_gene_table(
        core_testable, repl_df,
        excluded_sex_chrom=set(excluded_present),
    )
    per_gene_df.to_csv(_OUT_TABLE, sep="\t", index=False)
    print(f"[OK] Written: {_OUT_TABLE}")


if __name__ == "__main__":
    main()
