"""
AD scRNA-seq POC: Differential Expression Analysis (lncRNA focus)

Input: SEA-AD MTG astrocyte h5ad (preprocessed, integrated)
Output:
- Top lncRNA markers for Dementia vs Normal in astrocytes
- Volcano plot data
- Summary report

Memory strategy: subset to lncRNAs first, then run DE.
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc

INPUT_H5AD = Path("data/raw/SEA-AD_astrocyte_MTG/astrocyte_MTG.h5ad")
OUTPUT_DIR = Path("results/M1")
INTERMEDIATE_DIR = Path("data/intermediate")
INTERMEDIATE_DIR.mkdir(parents=True, exist_ok=True)
(OUTPUT_DIR / "figures").mkdir(parents=True, exist_ok=True)

sc.settings.verbosity = 2
sc.settings.figdir = OUTPUT_DIR / "figures"


def main():
    print("=" * 60)
    print("AD POC: lncRNA Differential Expression — SEA-AD MTG")
    print("=" * 60)

    print("\n[1] Loading h5ad...")
    adata = sc.read_h5ad(INPUT_H5AD)
    print(f"  shape: {adata.shape}")

    # 2. Inspect feature_type (biotype)
    print("\n[2] Gene biotype distribution:")
    biotype_counts = adata.var["feature_type"].value_counts()
    print(biotype_counts.head(15).to_string())

    # 3. Subset to lncRNAs
    lncrna_mask = adata.var["feature_type"] == "lncRNA"
    n_lncrna = lncrna_mask.sum()
    print(f"\n[3] lncRNA genes in dataset: {n_lncrna}")

    if n_lncrna == 0:
        # Fall back: try other naming
        print("  ! No 'lncRNA' biotype. Checking alternatives...")
        for alt in ["long_noncoding_RNA", "lincRNA", "non_coding"]:
            n = (adata.var["feature_type"] == alt).sum()
            print(f"    '{alt}': {n}")
        # Try contains
        contains = adata.var["feature_type"].str.contains("ncRNA|lnc|noncoding", case=False, na=False)
        print(f"    contains lnc/noncoding: {contains.sum()}")
        if contains.sum() > 0:
            lncrna_mask = contains

    adata_lnc = adata[:, lncrna_mask].copy()
    del adata
    gc.collect()
    print(f"\n[4] lncRNA-only subset shape: {adata_lnc.shape}")

    # 5. Set up disease grouping
    print("\n[5] Disease groups:")
    print(adata_lnc.obs["disease"].value_counts().to_string())

    # 6. Save lncRNA-only intermediate
    intermediate_path = INTERMEDIATE_DIR / "SEA-AD_MTG_astrocyte_lncRNA_only.h5ad"
    adata_lnc.write(intermediate_path)
    print(f"\n[6] Saved intermediate: {intermediate_path}")

    # 7. Differential expression: dementia vs normal
    print("\n[7] Running differential expression (Wilcoxon)...")
    # Ensure layer/raw
    print(f"  X dtype: {adata_lnc.X.dtype}, sparse: {hasattr(adata_lnc.X, 'toarray')}")
    # Some preprocessing may be needed - check if X is normalized
    sample_sum = adata_lnc.X[:10].sum(axis=1)
    print(f"  first 10 cell sums (post-lncRNA-subset): {np.array(sample_sum).flatten()[:5]}")

    sc.tl.rank_genes_groups(
        adata_lnc,
        groupby="disease",
        groups=["dementia"],
        reference="normal",
        method="wilcoxon",
        use_raw=False,
        pts=True,
    )

    # 8. Extract DE results
    de_df = sc.get.rank_genes_groups_df(adata_lnc, group="dementia")
    print(f"  DE columns: {list(de_df.columns)}")
    de_df["gene_symbol"] = de_df["names"].map(adata_lnc.var["feature_name"].to_dict())
    # Handle column name variations (scanpy v1.10 vs v1.12)
    pct_group_col = "pct_nz_group" if "pct_nz_group" in de_df.columns else ("pts" if "pts" in de_df.columns else None)
    pct_ref_col = "pct_nz_reference" if "pct_nz_reference" in de_df.columns else ("pts_rest" if "pts_rest" in de_df.columns else None)
    keep_cols = ["names", "gene_symbol", "logfoldchanges", "pvals", "pvals_adj", "scores"]
    rename_map = {"names": "ensembl_id", "logfoldchanges": "log2FC", "pvals": "pval", "pvals_adj": "padj", "scores": "score"}
    if pct_group_col:
        keep_cols.append(pct_group_col)
        rename_map[pct_group_col] = "pct_dementia"
    if pct_ref_col:
        keep_cols.append(pct_ref_col)
        rename_map[pct_ref_col] = "pct_normal"
    de_df = de_df[keep_cols].rename(columns=rename_map)

    out_csv = OUTPUT_DIR / "AD_POC_lncRNA_DE_dementia_vs_normal.csv"
    de_df.to_csv(out_csv, index=False)
    print(f"\n[8] DE results saved: {out_csv}")

    # 9. Summary statistics
    print("\n[9] DE Summary:")
    n_sig = (de_df["padj"] < 0.05).sum()
    n_up = ((de_df["padj"] < 0.05) & (de_df["log2FC"] > 0.25)).sum()
    n_down = ((de_df["padj"] < 0.05) & (de_df["log2FC"] < -0.25)).sum()
    print(f"  Total lncRNAs tested: {len(de_df)}")
    print(f"  Significant (padj < 0.05): {n_sig}")
    print(f"  Up in dementia (log2FC > 0.25): {n_up}")
    print(f"  Down in dementia (log2FC < -0.25): {n_down}")

    print("\n[10] Top 20 UP in dementia:")
    top_up = de_df[(de_df["padj"] < 0.05) & (de_df["log2FC"] > 0)].nlargest(20, "log2FC")
    print(top_up[["ensembl_id", "gene_symbol", "log2FC", "padj"]].to_string(index=False))

    print("\n[11] Top 20 DOWN in dementia:")
    top_down = de_df[(de_df["padj"] < 0.05) & (de_df["log2FC"] < 0)].nsmallest(20, "log2FC")
    print(top_down[["ensembl_id", "gene_symbol", "log2FC", "padj"]].to_string(index=False))

    # 12. Save summary report
    summary_path = OUTPUT_DIR / "AD_POC_DE_summary.txt"
    with open(summary_path, "w") as f:
        f.write("AD POC: lncRNA DE — SEA-AD MTG astrocyte\n")
        f.write("=" * 60 + "\n")
        f.write(f"Dataset: SEA-AD MTG astrocyte (CELLxGENE)\n")
        f.write(f"Cells: {adata_lnc.n_obs} (after lncRNA gene subset)\n")
        f.write(f"  dementia: {(adata_lnc.obs['disease']=='dementia').sum()}\n")
        f.write(f"  normal: {(adata_lnc.obs['disease']=='normal').sum()}\n")
        f.write(f"lncRNAs tested: {adata_lnc.n_vars}\n")
        f.write(f"Significant (padj<0.05): {n_sig}\n")
        f.write(f"  Up in dementia (|log2FC|>0.25): {n_up}\n")
        f.write(f"  Down in dementia (|log2FC|>0.25): {n_down}\n")
        f.write("\nTop 20 UP in dementia:\n")
        f.write(top_up[["ensembl_id", "gene_symbol", "log2FC", "padj"]].to_string(index=False))
        f.write("\n\nTop 20 DOWN in dementia:\n")
        f.write(top_down[["ensembl_id", "gene_symbol", "log2FC", "padj"]].to_string(index=False))
    print(f"\n[12] Summary report saved: {summary_path}")


if __name__ == "__main__":
    main()
