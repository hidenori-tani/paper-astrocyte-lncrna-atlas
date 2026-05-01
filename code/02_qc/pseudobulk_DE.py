"""
Pseudobulk DE analysis (proper donor-level statistics)

Strategy:
- Aggregate counts per donor x disease (pseudobulk)
- Run DESeq2 (via pyDESeq2) on aggregated counts
- This is the standard for reviewer-grade scRNA-seq DE

Inputs:
- AD: SEA-AD MTG astrocyte
- ALS: C9-ALS Frontal Cortex astrocyte subset

Note: SEA-AD has float-normalized data; we use the 'raw' layer if available.
"""
import argparse
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc

OUTPUT_DIR = Path("results/M1")


def make_pseudobulk(adata, groupby_cols):
    """Sum counts per donor x disease group."""
    print(f"  Making pseudobulk on: {groupby_cols}")
    print(f"  Input shape: {adata.shape}")

    # Identify column name for raw counts
    if "counts" in adata.layers:
        X = adata.layers["counts"]
    else:
        X = adata.X

    # Group cells
    obs = adata.obs.copy()
    obs["_pb_group"] = obs[groupby_cols].astype(str).agg("__".join, axis=1)
    groups = obs["_pb_group"].unique()

    # Aggregate
    n_genes = adata.n_vars
    pb_counts = np.zeros((len(groups), n_genes), dtype=np.float64)
    pb_meta = []
    for i, g in enumerate(groups):
        mask = (obs["_pb_group"] == g).values
        sub = X[mask]
        pb_counts[i] = np.array(sub.sum(axis=0)).flatten()
        meta_row = {col: obs.loc[mask, col].iloc[0] for col in groupby_cols}
        meta_row["n_cells"] = mask.sum()
        meta_row["pb_group"] = g
        pb_meta.append(meta_row)

    meta_df = pd.DataFrame(pb_meta).set_index("pb_group")
    counts_df = pd.DataFrame(pb_counts, index=meta_df.index, columns=adata.var_names)
    return counts_df, meta_df


def run_pydeseq(counts_df, meta_df, design_col, var_df=None, label="DE"):
    """Run pyDESeq2 on pseudobulk."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats

    # Filter low-count genes
    keep = (counts_df > 0).sum(axis=0) >= 3
    counts_df = counts_df.loc[:, keep]
    print(f"  Genes after low-count filter: {counts_df.shape[1]}")

    counts_int = counts_df.round().astype(int)
    dds = DeseqDataSet(
        counts=counts_int,
        metadata=meta_df,
        design_factors=design_col,
        refit_cooks=True,
        n_cpus=4,
    )
    dds.deseq2()
    print(f"  pyDESeq2 fit done.")

    # Get contrast
    cats = meta_df[design_col].astype(str).unique()
    print(f"  Categories: {cats}")

    # pyDESeq2 contrast: [factor, level_to_test, baseline_level]
    case_label = [c for c in cats if c not in ["normal"]][0]
    contrast = [design_col, case_label, "normal"]
    print(f"  Contrast: {contrast}")
    stats = DeseqStats(dds, contrast=contrast, n_cpus=4)
    stats.summary()
    res = stats.results_df.copy()
    res["ensembl_id"] = res.index
    if var_df is not None and "feature_name" in var_df.columns:
        res["gene_symbol"] = res["ensembl_id"].map(var_df["feature_name"].to_dict())
    return res


def analyze(adata_path, disease_col, case_label, ref_label, output_prefix, donor_col="donor_id"):
    print(f"\n{'='*60}\n{output_prefix}\n{'='*60}")
    print(f"Loading {adata_path}...")
    adata = sc.read_h5ad(adata_path)
    print(f"  Shape: {adata.shape}")

    # Filter to lncRNA
    if "feature_type" in adata.var.columns:
        lncmask = adata.var["feature_type"] == "lncRNA"
    else:
        hgnc = pd.read_csv("data/external/hgnc_lncRNA.csv")
        lncmask = adata.var.index.isin(set(hgnc["ensembl_gene_id"].dropna()))
    adata = adata[:, lncmask].copy()
    gc.collect()
    print(f"  lncRNA subset: {adata.shape}")

    # Pseudobulk per donor x disease
    counts_df, meta_df = make_pseudobulk(adata, [donor_col, disease_col])
    print(f"  Pseudobulk shape: {counts_df.shape}")
    print(f"  Donor x disease distribution:")
    print(meta_df.groupby(disease_col).size().to_string())

    # Filter to two diseases of interest
    keep_meta = meta_df[meta_df[disease_col].isin([case_label, ref_label])]
    keep_counts = counts_df.loc[keep_meta.index]
    print(f"  After disease filter: {keep_counts.shape}")

    # Run DE
    res = run_pydeseq(keep_counts, keep_meta, disease_col, var_df=adata.var)

    # Filter and save
    res = res.dropna(subset=["padj"])
    res = res.sort_values("padj")
    out = OUTPUT_DIR / f"{output_prefix}_pseudobulk_DE.csv"
    res.to_csv(out, index=False)
    print(f"\n  Saved: {out}")
    print(f"  Total tested: {len(res)}")
    print(f"  Significant (padj<0.05): {(res['padj']<0.05).sum()}")
    return res


if __name__ == "__main__":
    print("AD pseudobulk DE...")
    ad_res = analyze(
        "data/raw/SEA-AD_astrocyte_MTG/astrocyte_MTG.h5ad",
        disease_col="disease",
        case_label="dementia",
        ref_label="normal",
        output_prefix="AD_dementia_vs_normal",
    )

    print("\n\nALS pseudobulk DE...")
    als_res = analyze(
        "data/intermediate/ALS_FC_astrocyte_subset.h5ad",
        disease_col="disease",
        case_label="amyotrophic lateral sclerosis",
        ref_label="normal",
        output_prefix="ALS_vs_normal",
    )
