"""MS pseudobulk DE: donor-level DESeq2 with sex covariate"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc
from pydeseq2.dds import DeseqDataSet
from pydeseq2.ds import DeseqStats

INPUT = Path("data/intermediate/MS_astrocyte_subset.h5ad")
OUTPUT_DIR = Path("results/M1")
HGNC_PATH = Path("data/external/hgnc_lncRNA.csv")


def make_pseudobulk(adata, sample_col, condition_col):
    print(f"  Pseudobulk on {sample_col} x {condition_col}")
    obs = adata.obs.copy()
    obs["_grp"] = obs[sample_col].astype(str) + "__" + obs[condition_col].astype(str)
    groups = obs["_grp"].unique()

    n_genes = adata.n_vars
    pb = np.zeros((len(groups), n_genes), dtype=np.float64)
    meta = []
    X = adata.X
    for i, g in enumerate(groups):
        mask = (obs["_grp"] == g).values
        pb[i] = np.array(X[mask].sum(axis=0)).flatten()
        m = {sample_col: obs.loc[mask, sample_col].iloc[0], condition_col: obs.loc[mask, condition_col].iloc[0], "n_cells": mask.sum(), "_grp": g}
        # Add sex if available
        if "sex" in obs.columns:
            m["sex"] = obs.loc[mask, "sex"].iloc[0]
        meta.append(m)

    meta_df = pd.DataFrame(meta).set_index("_grp")
    counts_df = pd.DataFrame(pb, index=meta_df.index, columns=adata.var_names)
    return counts_df, meta_df


def run_de(counts_df, meta_df, design, contrast):
    keep = (counts_df > 0).sum(axis=0) >= 3
    counts_df = counts_df.loc[:, keep]
    counts_int = counts_df.round().astype(int)
    print(f"  Genes after low-count filter: {counts_df.shape[1]}")

    dds = DeseqDataSet(
        counts=counts_int,
        metadata=meta_df,
        design_factors=design,
        refit_cooks=True,
        n_cpus=4,
    )
    dds.deseq2()
    print("  pyDESeq2 fit done.")

    stats = DeseqStats(dds, contrast=contrast, n_cpus=4)
    stats.summary()
    res = stats.results_df.copy()
    res["gene_symbol"] = res.index
    return res


def main():
    print("Loading...")
    adata = sc.read_h5ad(INPUT)
    print(f"  shape: {adata.shape}")

    # lncRNA filter
    hgnc = pd.read_csv(HGNC_PATH)
    lnc = set(hgnc["symbol"].dropna())
    mask = adata.var.index.isin(lnc)
    adata = adata[:, mask].copy()
    print(f"  lncRNA subset: {adata.shape}")

    # Compare MS demye + mye vs CTRL_cortex (donor-level: pathology_class)
    print("\n=== MS demye vs CTRL_cortex pseudobulk ===")
    keep = adata.obs["pathology_class"].isin(["CX_Demye", "CX_Ctrl"])
    sub = adata[keep].copy()
    print(f"  cells: {sub.shape}, samples: {sub.obs['sample_id'].nunique()}")

    # Use sample_id as donor proxy
    counts, meta = make_pseudobulk(sub, "sample_id", "pathology_class")
    print(f"  pseudobulk: {counts.shape}")
    print(f"  meta:\n{meta.groupby('pathology_class').size().to_string()}")

    res = run_de(counts, meta, design="pathology_class", contrast=["pathology_class", "CX_Demye", "CX_Ctrl"])
    out = OUTPUT_DIR / "MS_demye_vs_ctrl_pseudobulk_DE.csv"
    res.to_csv(out, index=False)
    print(f"  saved: {out}")

    n_sig = (res["padj"] < 0.05).sum() if not res["padj"].isna().all() else 0
    print(f"  Total: {len(res)}, sig (padj<0.05): {n_sig}")
    if n_sig > 0:
        print("\n  Top 15 by padj:")
        print(res.nsmallest(15, "padj")[["gene_symbol", "log2FoldChange", "padj"]].to_string(index=False))


if __name__ == "__main__":
    main()
