"""
MS lncRNA DE analysis: MS demyelinated cortex astrocytes vs Control cortex astrocytes
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc

INPUT = Path("data/intermediate/MS_astrocyte_subset.h5ad")
OUTPUT_DIR = Path("results/M1")
HGNC_PATH = Path("data/external/hgnc_lncRNA.csv")

sc.settings.verbosity = 2


def main():
    print("Loading...")
    adata = sc.read_h5ad(INPUT)
    print(f"  shape: {adata.shape}")
    print(f"  By disease: {dict(adata.obs['disease'].value_counts())}")

    # Filter to lncRNAs using HGNC symbol list
    if HGNC_PATH.exists():
        hgnc = pd.read_csv(HGNC_PATH)
        lnc_symbols = set(hgnc["symbol"].dropna())
        lnc_mask = adata.var.index.isin(lnc_symbols)
    else:
        lnc_mask = adata.var.index.str.startswith(("LINC", "AC", "AL", "AP", "MIR"))
    print(f"  lncRNAs in dataset: {lnc_mask.sum()} / {adata.n_vars}")

    adata_lnc = adata[:, lnc_mask].copy()
    del adata; gc.collect()

    # Compare MS demye vs CTRL cortex
    print("\nMS demye vs CTRL cortex...")
    keep = adata_lnc.obs["pathology_class"].isin(["CX_Demye", "CX_Ctrl"])
    sub = adata_lnc[keep].copy()
    print(f"  subset: {sub.shape}, {dict(sub.obs['pathology_class'].value_counts())}")

    sc.tl.rank_genes_groups(sub, groupby="pathology_class", groups=["CX_Demye"], reference="CX_Ctrl", method="wilcoxon", use_raw=False, pts=True)
    de = sc.get.rank_genes_groups_df(sub, group="CX_Demye")
    de = de.rename(columns={"names": "gene_symbol", "logfoldchanges": "log2FC", "pvals": "pval", "pvals_adj": "padj", "scores": "score"})
    out = OUTPUT_DIR / "MS_POC_lncRNA_DE_demye_vs_ctrl.csv"
    de.to_csv(out, index=False)
    print(f"  saved: {out}")

    n_sig = (de["padj"] < 0.05).sum()
    n_up = ((de["padj"] < 0.05) & (de["log2FC"] > 0.25)).sum()
    n_down = ((de["padj"] < 0.05) & (de["log2FC"] < -0.25)).sum()
    print(f"\n  Total: {len(de)}, sig: {n_sig}, UP: {n_up}, DOWN: {n_down}")
    print("\n  Top 15 UP in MS demye:")
    print(de[(de.padj<0.05)&(de.log2FC>0)].nlargest(15, "log2FC")[["gene_symbol", "log2FC", "padj"]].to_string(index=False))
    print("\n  Top 15 DOWN in MS demye:")
    print(de[(de.padj<0.05)&(de.log2FC<0)].nsmallest(15, "log2FC")[["gene_symbol", "log2FC", "padj"]].to_string(index=False))


if __name__ == "__main__":
    main()
