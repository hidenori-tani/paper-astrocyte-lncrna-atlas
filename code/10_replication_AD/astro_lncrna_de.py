"""
astro_lncrna_de.py — Astrocyte lncRNA differential expression in the independent
Grubman et al. 2019 (GSE138852) AD replication cohort (entorhinal cortex).

Reference: Grubman A et al. (2019) Nature Neuroscience 22:2087-2097.
PMID: 31768052.  DOI: 10.1038/s41593-019-0539-4.  GEO: GSE138852.
NOTE: GSE138852 is Grubman et al. 2019 (entorhinal cortex),
NOT Mathys et al. 2019 (Nature 570:332-337; ROSMAP prefrontal cortex).

Methods (mirroring M1 discovery):
  1. Cell-level: Wilcoxon rank-sum on log-normalised counts (AD vs control).
     SUPPORTING ONLY — nuclei within a donor are not statistically independent.
  2. Donor-pair batch pseudobulk (3 AD vs 3 control batches): sum raw counts per
     batch (donor pair) → 3 AD vs 3 control pseudo-samples; pydeseq2 DESeq2-equivalent
     (available v0.5.4). This is NOT a 6-vs-6 donor-level analysis — the public Grubman
     GSE138852 release is batch-pooled. The batch pseudobulk and the across-gene
     directional binomial test are the PRIMARY statistical summaries.

lncRNA identification: pattern-based (LINC prefix, -AS/-DT suffix, SNHG, TTTY,
NEAT1, MALAT1, XIST, HOTAIR, GAS, NORAD, MIR*HG) supplemented by an optional
curated annotation_set argument.  All 16 testable AD pan-NI core lncRNAs are
covered by the pattern.

Output: results/M7_replication/cohort2_astro_lncRNA_DE.csv
"""
from __future__ import annotations

import gzip
import json
import os
import re
import warnings
from pathlib import Path
from typing import Collection

import numpy as np
import pandas as pd
from scipy.stats import mannwhitneyu
from statsmodels.stats.multitest import multipletests

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / "data" / "replication_AD"
RESULTS_DIR = REPO_ROOT / "results" / "M7_replication"
CORE_LOCI_TSV = REPO_ROOT / "results" / "M7_genetic_anchor" / "core_loci.tsv"

COUNTS_GZ = DATA_DIR / "GSE138852_counts.csv.gz"
COVARIATES_GZ = DATA_DIR / "GSE138852_covariates.csv.gz"
OUTPUT_CSV = RESULTS_DIR / "cohort2_astro_lncRNA_DE.csv"

# Label used by Grubman 2019 (GSE138852) covariates for astrocytes
ASTROCYTE_LABEL = "astro"

# Batch → condition mapping (3 AD, 3 control donor-pairs)
# batch_id is derived from cell barcode suffix (e.g., AD5_AD6, Ct3_Ct4)
AD_BATCHES = {"AD1_AD2", "AD3_AD4", "AD5_AD6"}
CT_BATCHES = {"Ct1_Ct2", "Ct3_Ct4", "Ct5_Ct6"}

# ---------------------------------------------------------------------------
# lncRNA annotation
# ---------------------------------------------------------------------------

# Compiled pattern covering HGNC lncRNA naming conventions present in Grubman 2019 (GSE138852)
_LNCRNA_PAT = re.compile(
    r"(^LINC\d"         # LINC##### prefix
    r"|-AS\d+$"         # gene-AS1, gene-AS2 ... (antisense)
    r"|-DT$"            # gene-DT (divergent transcript)
    r"|^SNHG\d"         # Small Nucleolar RNA Host Gene
    r"|^KCNQ\d+OT"      # KCNQ1OT1 etc.
    r"|^TTTY\d"         # Testis-specific Y-encoded (lncRNA class)
    r"|^NEAT\d"         # NEAT1
    r"|^MALAT\d"        # MALAT1
    r"|^XIST$"          # XIST
    r"|^HOTAIR$"        # HOTAIR
    r"|^GAS\d"          # GAS5 etc.
    r"|^NORAD$"         # NORAD
    r"|^MIR\d+HG$"      # miRNA host genes (e.g. MIR100HG)
    r"|^PURPL$"         # PURPL
    r")"
)


def lncrna_filter(
    genes: list[str],
    annotation_set: Collection[str],
) -> list[str]:
    """Return the subset of *genes* that are classified as lncRNAs.

    Classification is performed by:
    1. Matching *genes* against ``_LNCRNA_PAT`` (HGNC naming conventions).
    2. Union with *annotation_set* (curated external list; may be empty set).

    Parameters
    ----------
    genes:
        Ordered list of gene symbols to filter.
    annotation_set:
        Optional curated set of known lncRNA symbols.  Any gene present here
        is kept regardless of pattern matching.

    Returns
    -------
    list[str]
        Genes classified as lncRNAs, in the same order as the input list.
    """
    ann = set(annotation_set)
    return [
        g for g in genes
        if _LNCRNA_PAT.search(g) or g in ann
    ]


# ---------------------------------------------------------------------------
# Data loading helpers
# ---------------------------------------------------------------------------

def _load_counts_astro() -> tuple[pd.DataFrame, pd.Series]:
    """Load raw count matrix and return (astro_counts_cells_x_genes, batch_series).

    Returns
    -------
    counts_df : pd.DataFrame
        shape (n_astro_cells, n_genes), raw integer counts.
    batch_s : pd.Series
        index=cell_barcode, values=batch_id (e.g. 'AD1_AD2').
    """
    print("[load] Reading covariates …")
    with gzip.open(COVARIATES_GZ, "rt") as f:
        cov = pd.read_csv(f)
    cov = cov.rename(columns={"Unnamed: 0": "cell_id"})

    # Extract batch_id from cell ID suffix (format: BARCODE_DONOR1_DONOR2)
    cov["batch_id"] = cov["cell_id"].apply(lambda x: "_".join(x.split("_")[1:]))

    # Subset to astrocytes
    astro_mask = cov["oupSample.cellType"] == ASTROCYTE_LABEL
    cov_astro = cov[astro_mask].copy()
    astro_cells = set(cov_astro["cell_id"])
    print(f"[load]   astrocytes: {len(cov_astro)}")

    print("[load] Reading count matrix (genes × cells) …")
    with gzip.open(COUNTS_GZ, "rt") as f:
        counts_full = pd.read_csv(f, index_col=0)
    # counts_full: rows=genes, cols=cells  → transpose to cells × genes
    counts_T = counts_full.T  # shape: cells × genes

    # Subset columns to astrocytes
    astro_cols = [c for c in counts_T.index if c in astro_cells]
    counts_astro = counts_T.loc[astro_cols]  # cells × genes
    print(f"[load]   count matrix for astrocytes: {counts_astro.shape}")

    # Build batch series aligned to counts_astro
    batch_map = cov_astro.set_index("cell_id")["batch_id"]
    batch_s = batch_map.reindex(counts_astro.index)

    return counts_astro, batch_s


def _batch_condition(batch_id: str) -> str:
    """Return 'AD' or 'ct' for a given batch_id."""
    if batch_id in AD_BATCHES:
        return "AD"
    if batch_id in CT_BATCHES:
        return "ct"
    raise ValueError(f"Unknown batch_id: {batch_id!r}")


# ---------------------------------------------------------------------------
# Differential expression: cell-level Wilcoxon
# ---------------------------------------------------------------------------

def _cell_level_wilcoxon(
    lnc_counts: pd.DataFrame,
    batch_s: pd.Series,
    full_lib_sizes: pd.Series,
) -> pd.DataFrame:
    """Wilcoxon rank-sum on log-normalised counts per gene.

    Normalisation: standard total-count (CP10K) using the FULL-transcriptome
    per-cell library size, matching the discovery pipeline (SF-2 fix; the
    adversarial cycle-1 label "SF-4" was a numbering-drift alias). The
    library size MUST be computed on the full count matrix BEFORE subsetting to
    lncRNAs; normalising by the lncRNA-subset sum is non-standard because the
    total lncRNA content per cell can shift systematically between conditions.

    Parameters
    ----------
    lnc_counts : pd.DataFrame
        cells × lncRNA_genes, raw counts.
    batch_s : pd.Series
        batch_id per cell (aligned index).
    full_lib_sizes : pd.Series
        Full-transcriptome library size per cell (sum over ALL genes, computed
        before lncRNA subsetting), indexed by cell barcode.

    Returns
    -------
    pd.DataFrame with columns: gene, log2FC_cell, p_cell, fdr_cell
    """
    print("[cell-DE] Log-normalising counts (full-transcriptome library size, CP10K) …")
    # Per-cell library size normalisation to 10,000 (log1p), using the FULL
    # transcriptome library size (standard total-count normalisation).
    lib_sizes = full_lib_sizes.reindex(lnc_counts.index).astype(float)
    # Avoid division by zero
    lib_sizes = lib_sizes.replace(0, 1.0)
    lognorm = np.log1p(lnc_counts.div(lib_sizes, axis=0) * 1e4)

    # Condition labels per cell
    condition = batch_s.apply(_batch_condition)
    ad_idx = condition[condition == "AD"].index
    ct_idx = condition[condition == "ct"].index
    print(f"[cell-DE] AD cells: {len(ad_idx)}, control cells: {len(ct_idx)}")

    genes = lnc_counts.columns.tolist()
    results = []
    for gene in genes:
        ad_vals = lognorm.loc[ad_idx, gene].values
        ct_vals = lognorm.loc[ct_idx, gene].values
        # Wilcoxon rank-sum (Mann-Whitney U)
        try:
            stat, pval = mannwhitneyu(ad_vals, ct_vals, alternative="two-sided")
        except ValueError:
            pval = 1.0
        mean_ad = ad_vals.mean()
        mean_ct = ct_vals.mean()
        # log2FC: AD relative to control (positive = up in AD).
        # lognorm uses np.log1p (natural log); convert to log2 scale by multiplying
        # the natural-log difference by 1/log(2) ≈ 1.4427.  Sign is preserved.
        lnfc = mean_ad - mean_ct
        log2fc = lnfc * (1.0 / np.log(2))
        results.append({"gene": gene, "log2FC_cell": log2fc, "p_cell": pval})

    df = pd.DataFrame(results)
    # BH FDR
    _, fdr, _, _ = multipletests(df["p_cell"].fillna(1.0), method="fdr_bh")
    df["fdr_cell"] = fdr
    return df


# ---------------------------------------------------------------------------
# Differential expression: donor-level pseudobulk (pydeseq2)
# ---------------------------------------------------------------------------

def _pseudobulk_deseq2(
    lnc_counts: pd.DataFrame,
    batch_s: pd.Series,
) -> pd.DataFrame:
    """Donor-pair batch pseudobulk DESeq2 via pydeseq2.

    Sums raw counts per batch (donor pair), giving 3 AD vs 3 control batch samples
    (NOT a 6-vs-6 donor-level analysis; the public Grubman release is batch-pooled).

    Parameters
    ----------
    lnc_counts : pd.DataFrame
        cells × lncRNA_genes, raw integer counts.
    batch_s : pd.Series
        batch_id per cell.

    Returns
    -------
    pd.DataFrame with columns: gene, log2FC_pseudobulk, p_pseudobulk, fdr_pseudobulk,
        n_method_note
    """
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats

    print("[pseudobulk] Aggregating raw counts per batch …")
    # Sum raw counts per batch (pseudobulk)
    pb_list = []
    batch_cond_map = {}
    for batch_id in sorted(batch_s.unique()):
        cells_in_batch = batch_s[batch_s == batch_id].index
        agg = lnc_counts.loc[cells_in_batch].sum(axis=0)
        pb_list.append(agg.rename(batch_id))
        batch_cond_map[batch_id] = _batch_condition(batch_id)

    pb_df = pd.DataFrame(pb_list)  # shape: n_batches × n_genes
    print(f"[pseudobulk] Pseudobulk matrix: {pb_df.shape}")

    # Metadata: condition column
    meta = pd.DataFrame(
        {"condition": [batch_cond_map[b] for b in pb_df.index]},
        index=pb_df.index,
    )
    print("[pseudobulk] Batch conditions:")
    print(meta["condition"].value_counts().to_string())

    # Remove genes with zero counts in ALL pseudobulk samples (DESeq2 cannot handle)
    keep_genes = pb_df.columns[pb_df.sum(axis=0) > 0]
    pb_df = pb_df[keep_genes]
    print(f"[pseudobulk] Genes with non-zero pseudobulk counts: {pb_df.shape[1]}")

    # Reviewer #2 point 14: deposit the exact matrix handed to DESeq2. The unit here is
    # the donor-pair batch, not the donor, because the public Grubman release is pooled.
    deposit_dir = REPO_ROOT / "results" / "M12_deposit"
    deposit_dir.mkdir(parents=True, exist_ok=True)
    pb_df.round().astype(int).to_csv(
        deposit_dir / "AD_Grubman2019_replication_batch_pseudobulk_counts.csv.gz",
        compression="gzip")
    meta.to_csv(deposit_dir / "AD_Grubman2019_replication_batch_metadata.csv")
    print(f"[pseudobulk] deposited AD_Grubman2019_replication: {pb_df.shape[0]} "
          f"batches x {pb_df.shape[1]} genes")

    # pydeseq2 expects counts as integer DataFrame; ensure dtype
    pb_df = pb_df.astype(int)

    print("[pseudobulk] Fitting DESeq2 model …")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        dds = DeseqDataSet(
            counts=pb_df,
            metadata=meta,
            design_factors="condition",
            ref_level=["condition", "ct"],
            quiet=True,
        )
        dds.deseq2()

        ds = DeseqStats(
            dds,
            contrast=["condition", "AD", "ct"],
            quiet=True,
        )
        ds.summary()

    res = ds.results_df.copy()
    res = res.reset_index().rename(columns={"index": "gene"})

    # Align to full gene list (genes dropped by pydeseq2 get NA)
    all_genes_df = pd.DataFrame({"gene": lnc_counts.columns.tolist()})
    merged = all_genes_df.merge(
        res[["gene", "log2FoldChange", "pvalue", "padj"]],
        on="gene",
        how="left",
    )
    merged = merged.rename(columns={
        "log2FoldChange": "log2FC_pseudobulk",
        "pvalue": "p_pseudobulk",
        "padj": "fdr_pseudobulk",
    })
    merged["n_method_note"] = "pydeseq2_v0.5.4_3AD_vs_3ct_batches"

    return merged


# ---------------------------------------------------------------------------
# Core lncRNA loading
# ---------------------------------------------------------------------------

def _load_core_lncrnas() -> list[str]:
    """Return the 25 pan-NI core lncRNA gene symbols from core_loci.tsv."""
    df = pd.read_csv(CORE_LOCI_TSV, sep="\t")
    lncrna_df = df[df["kind"] == "lncRNA"]
    return list(lncrna_df["lncRNA"].values)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    print("=" * 65)
    print("Task 10: Astrocyte lncRNA DE in Grubman et al. 2019 (GSE138852, entorhinal cortex)")
    print("=" * 65)

    # 1. Load data
    counts_astro, batch_s = _load_counts_astro()

    # 2. Filter to lncRNAs
    all_genes = counts_astro.columns.tolist()
    lncrna_genes = lncrna_filter(all_genes, annotation_set=set())
    print(f"\n[lncRNA] Genes in matrix: {len(all_genes)}")
    print(f"[lncRNA] lncRNA genes (pattern-based): {len(lncrna_genes)}")

    # Full-transcriptome per-cell library size (SF-2; cycle-1 alias "SF-4"): computed on the FULL
    # count matrix BEFORE subsetting to lncRNAs, for standard CP10K normalisation
    # consistent with the discovery pipeline.
    full_lib_sizes = counts_astro.sum(axis=1)

    lnc_counts = counts_astro[lncrna_genes]

    # 3. Cell-level Wilcoxon
    print("\n" + "-" * 40)
    cell_de = _cell_level_wilcoxon(lnc_counts, batch_s, full_lib_sizes=full_lib_sizes)

    # 4. Pseudobulk DESeq2 (pydeseq2)
    print("\n" + "-" * 40)
    pb_de = _pseudobulk_deseq2(lnc_counts, batch_s)

    # 5. Merge
    result = cell_de.merge(pb_de, on="gene", how="outer")
    # Fill method note for any genes that went through cell-level but not pseudobulk
    result["n_method_note"] = result["n_method_note"].fillna(
        "pydeseq2_v0.5.4_3AD_vs_3ct_batches"
    )

    # 6. Save
    result.to_csv(OUTPUT_CSV, index=False)
    print(f"\n[output] Saved: {OUTPUT_CSV}  ({len(result)} genes)")

    # 7. Summary stats
    print("\n" + "=" * 65)
    print("SUMMARY")
    print("=" * 65)
    print(f"Total lncRNAs tested: {len(result)}")

    sig_cell = (result["p_cell"] < 0.05).sum()
    sig_fdr_cell = (result["fdr_cell"] < 0.05).sum()
    sig_pb = (result["p_pseudobulk"] < 0.05).sum()
    sig_fdr_pb = (result["fdr_pseudobulk"] < 0.05).sum()

    print(f"\nCell-level Wilcoxon:")
    print(f"  Nominal p<0.05:   {sig_cell}")
    print(f"  BH-FDR<0.05:      {sig_fdr_cell}")
    print(f"\nPseudobulk DESeq2:")
    print(f"  Nominal p<0.05:   {sig_pb}")
    print(f"  BH-FDR<0.05:      {sig_fdr_pb}")

    # 8. AD pan-NI core lncRNA spotlight
    print("\n" + "=" * 65)
    print("AD pan-NI CORE lncRNAs (16 testable in this cohort)")
    print("=" * 65)
    core_all = _load_core_lncrnas()
    core_testable = [g for g in core_all if g in set(lncrna_genes)]
    print(f"Core lncRNAs in gene list: {len(core_testable)}/25")

    core_res = result[result["gene"].isin(core_testable)].copy()
    core_res = core_res.sort_values("p_cell")

    print(f"\n{'Gene':<18} {'log2FC_cell':>12} {'p_cell':>12} {'fdr_cell':>10} "
          f"{'log2FC_pb':>10} {'p_pb':>12} {'fdr_pb':>10}")
    print("-" * 90)
    for _, row in core_res.iterrows():
        print(
            f"{row['gene']:<18} {row['log2FC_cell']:>12.4f} {row['p_cell']:>12.4g} "
            f"{row['fdr_cell']:>10.4g} {row['log2FC_pseudobulk']:>10.4f} "
            f"{row['p_pseudobulk']:>12.4g} {row['fdr_pseudobulk']:>10.4g}"
        )

    n_nom_down = ((core_res["p_cell"] < 0.05) & (core_res["log2FC_cell"] < 0)).sum()
    n_nom_up = ((core_res["p_cell"] < 0.05) & (core_res["log2FC_cell"] > 0)).sum()
    n_nom_pb_down = (
        (core_res["p_pseudobulk"] < 0.05) & (core_res["log2FC_pseudobulk"] < 0)
    ).sum()
    print(f"\nCore genes nominally DOWN (p<0.05, cell-level): {n_nom_down}/16")
    print(f"Core genes nominally UP   (p<0.05, cell-level): {n_nom_up}/16")
    print(f"Core genes nominally DOWN (p<0.05, pseudobulk): {n_nom_pb_down}/16")


if __name__ == "__main__":
    main()
