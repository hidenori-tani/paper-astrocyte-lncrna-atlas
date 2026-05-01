"""MDD lncRNA DE analysis: MDD vs Control amygdala astrocytes"""
from pathlib import Path
import gc
import pandas as pd
import scanpy as sc

INPUT = Path("data/intermediate/MDD_astrocyte_subset.h5ad")
OUTPUT_DIR = Path("results/M1")
HGNC_PATH = Path("data/external/hgnc_lncRNA.csv")


def main():
    adata = sc.read_h5ad(INPUT)
    print(f"shape: {adata.shape}")
    print(f"by condition: {dict(adata.obs['condition'].value_counts())}")

    # Filter to lncRNAs
    hgnc = pd.read_csv(HGNC_PATH)
    lnc_symbols = set(hgnc["symbol"].dropna())
    lnc_mask = adata.var.index.isin(lnc_symbols)
    adata_lnc = adata[:, lnc_mask].copy()
    print(f"lncRNAs in dataset: {lnc_mask.sum()}")
    del adata; gc.collect()

    sc.tl.rank_genes_groups(adata_lnc, groupby="condition", groups=["MDD"], reference="Control", method="wilcoxon", use_raw=False, pts=True)
    de = sc.get.rank_genes_groups_df(adata_lnc, group="MDD")
    de = de.rename(columns={"names": "gene_symbol", "logfoldchanges": "log2FC", "pvals": "pval", "pvals_adj": "padj", "scores": "score"})

    out = OUTPUT_DIR / "MDD_POC_lncRNA_DE_MDD_vs_ctrl.csv"
    de.to_csv(out, index=False)

    n_sig = (de.padj < 0.05).sum()
    n_up = ((de.padj < 0.05) & (de.log2FC > 0.25)).sum()
    n_down = ((de.padj < 0.05) & (de.log2FC < -0.25)).sum()
    print(f"\nTotal: {len(de)}, sig: {n_sig}, UP: {n_up}, DOWN: {n_down}")

    print("\nTop 15 UP in MDD:")
    print(de[(de.padj<0.05)&(de.log2FC>0)].nlargest(15, "log2FC")[["gene_symbol","log2FC","padj"]].to_string(index=False))
    print("\nTop 15 DOWN in MDD:")
    print(de[(de.padj<0.05)&(de.log2FC<0)].nsmallest(15, "log2FC")[["gene_symbol","log2FC","padj"]].to_string(index=False))


if __name__ == "__main__":
    main()
