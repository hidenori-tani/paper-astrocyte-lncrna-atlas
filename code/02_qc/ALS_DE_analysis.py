"""
ALS scRNA-seq POC: lncRNA Differential Expression Analysis

Input: data/raw/CELLxGENE_ALS_astrocyte/ALS_astrocyte_matched.h5ad
Output:
- Top lncRNA markers for ALS vs Normal in astrocytes
- Cross-disease (AD vs ALS) shared lncRNA preview
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc

INPUT_H5AD = Path("data/intermediate/ALS_FC_astrocyte_subset.h5ad")
OUTPUT_DIR = Path("results/M1")
INTERMEDIATE_DIR = Path("data/intermediate")

sc.settings.verbosity = 2


def main():
    print("=" * 60)
    print("ALS POC: lncRNA Differential Expression")
    print("=" * 60)

    print("\n[1] Loading h5ad...")
    adata = sc.read_h5ad(INPUT_H5AD)
    print(f"  shape: {adata.shape}")
    print(f"  By disease: {dict(adata.obs['disease'].value_counts())}")

    # 2. Var inspection
    print(f"\n[2] Var columns: {list(adata.var.columns)}")
    print(adata.var.head(3).to_string())

    # 3. Filter to lncRNAs
    print("\n[3] Filtering lncRNAs...")
    if "feature_type" in adata.var.columns:
        lncrna_mask = adata.var["feature_type"] == "lncRNA"
    else:
        # Fallback: load HGNC list and filter by Ensembl ID
        hgnc = pd.read_csv("data/external/hgnc_lncRNA.csv")
        lnc_ensembl = set(hgnc["ensembl_gene_id"].dropna().tolist())
        lncrna_mask = adata.var.index.isin(lnc_ensembl)
    print(f"  lncRNA genes: {lncrna_mask.sum()}")

    adata_lnc = adata[:, lncrna_mask].copy()
    del adata
    gc.collect()
    print(f"  Subset shape: {adata_lnc.shape}")

    # 4. Normalize if raw counts
    if adata_lnc.X.dtype in [np.int32, np.int64] or (hasattr(adata_lnc.X, 'dtype') and adata_lnc.X.dtype == np.float32 and adata_lnc.X[:1].sum() > 1000):
        print("\n[4] Normalizing (looks like raw counts)...")
        sc.pp.normalize_total(adata_lnc, target_sum=1e4)
        sc.pp.log1p(adata_lnc)
    else:
        print("\n[4] Skipping normalization (data looks pre-normalized)")

    # 5. DE
    print("\n[5] Running DE (Wilcoxon)...")
    sc.tl.rank_genes_groups(
        adata_lnc,
        groupby="disease",
        groups=["amyotrophic lateral sclerosis"],
        reference="normal",
        method="wilcoxon",
        use_raw=False,
        pts=True,
    )

    # 6. Extract
    de_df = sc.get.rank_genes_groups_df(adata_lnc, group="amyotrophic lateral sclerosis")
    print(f"  DE columns: {list(de_df.columns)}")
    if "feature_name" in adata_lnc.var.columns:
        de_df["gene_symbol"] = de_df["names"].map(adata_lnc.var["feature_name"].to_dict())
    else:
        de_df["gene_symbol"] = de_df["names"]
    pct_g = "pct_nz_group" if "pct_nz_group" in de_df.columns else None
    pct_r = "pct_nz_reference" if "pct_nz_reference" in de_df.columns else None
    keep = ["names", "gene_symbol", "logfoldchanges", "pvals", "pvals_adj", "scores"]
    rename = {"names": "ensembl_id", "logfoldchanges": "log2FC", "pvals": "pval", "pvals_adj": "padj", "scores": "score"}
    if pct_g:
        keep.append(pct_g); rename[pct_g] = "pct_ALS"
    if pct_r:
        keep.append(pct_r); rename[pct_r] = "pct_normal"
    de_df = de_df[keep].rename(columns=rename)

    out_csv = OUTPUT_DIR / "ALS_POC_lncRNA_DE_ALS_vs_normal.csv"
    de_df.to_csv(out_csv, index=False)
    print(f"\n[6] Saved: {out_csv}")

    # 7. Summary
    n_sig = (de_df["padj"] < 0.05).sum()
    n_up = ((de_df["padj"] < 0.05) & (de_df["log2FC"] > 0.25)).sum()
    n_down = ((de_df["padj"] < 0.05) & (de_df["log2FC"] < -0.25)).sum()
    print(f"\n[7] Summary:")
    print(f"  Total tested: {len(de_df)}")
    print(f"  Significant: {n_sig}")
    print(f"  Up in ALS: {n_up}")
    print(f"  Down in ALS: {n_down}")

    print("\n[8] Top 15 UP in ALS:")
    top_up = de_df[(de_df["padj"] < 0.05) & (de_df["log2FC"] > 0)].nlargest(15, "log2FC")
    print(top_up[["gene_symbol", "log2FC", "padj"]].to_string(index=False))

    print("\n[9] Top 15 DOWN in ALS:")
    top_down = de_df[(de_df["padj"] < 0.05) & (de_df["log2FC"] < 0)].nsmallest(15, "log2FC")
    print(top_down[["gene_symbol", "log2FC", "padj"]].to_string(index=False))


if __name__ == "__main__":
    main()
