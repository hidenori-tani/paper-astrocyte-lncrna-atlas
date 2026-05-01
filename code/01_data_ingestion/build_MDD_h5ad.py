"""
Build MDD AnnData from 10X Cell Ranger output (Control + MDD amygdala).

Since we only have group-level labels, we'll use cell-type clustering
to identify astrocytes (no precomputed annotation in this release).
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc
import anndata as ad

CTRL_DIR = Path("data/raw/GSE262854_MDD/Control")
MDD_DIR = Path("data/raw/GSE262854_MDD/MDD")
OUT_PATH = Path("data/intermediate/MDD_full.h5ad")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)


def main():
    print("[1] Loading Control 10X matrix...")
    ctrl = sc.read_10x_mtx(CTRL_DIR, var_names="gene_symbols", cache=False)
    ctrl.obs["condition"] = "Control"
    ctrl.obs_names = "Control_" + ctrl.obs_names
    print(f"  Control: {ctrl.shape}")

    print("\n[2] Loading MDD 10X matrix...")
    mdd = sc.read_10x_mtx(MDD_DIR, var_names="gene_symbols", cache=False)
    mdd.obs["condition"] = "MDD"
    mdd.obs_names = "MDD_" + mdd.obs_names
    print(f"  MDD: {mdd.shape}")

    print("\n[3] Concatenating...")
    adata = ad.concat([ctrl, mdd], axis=0, join="inner", merge="same")
    del ctrl, mdd; gc.collect()
    print(f"  combined: {adata.shape}")
    print(f"  by condition: {dict(adata.obs['condition'].value_counts())}")

    print("\n[4] Quick QC + normalization...")
    adata.var["mt"] = adata.var_names.str.startswith(("MT-", "mt-"))
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True, log1p=False)
    print(f"  QC metrics computed. Median genes/cell: {adata.obs['n_genes_by_counts'].median()}")

    # Filter cells with very few genes or high MT%
    n_before = adata.n_obs
    sc.pp.filter_cells(adata, min_genes=200)
    adata = adata[adata.obs["pct_counts_mt"] < 20].copy()
    print(f"  After QC: {n_before} -> {adata.n_obs}")

    # Normalize for clustering
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)

    print("\n[5] Cell type identification (astrocyte markers)...")
    # Score known astrocyte markers
    astro_markers = ["AQP4", "GFAP", "SLC1A2", "ALDH1L1", "S100B", "GJA1"]
    available = [m for m in astro_markers if m in adata.var_names]
    print(f"  Astrocyte markers in data: {available}")

    sc.tl.score_genes(adata, gene_list=available, score_name="astro_score")
    print(f"  astro_score distribution: {adata.obs['astro_score'].describe().round(3).to_dict()}")

    # Quick clustering and assign astrocytes
    sc.pp.highly_variable_genes(adata, n_top_genes=2000, batch_key="condition")
    sc.pp.scale(adata, max_value=10)
    sc.tl.pca(adata, n_comps=30)
    sc.pp.neighbors(adata, n_neighbors=15)
    sc.tl.leiden(adata, resolution=0.4)
    print(f"  Leiden clusters: {adata.obs['leiden'].value_counts().sort_index().to_dict()}")

    # Astrocyte clusters: those with high astro_score
    cluster_score = adata.obs.groupby("leiden")["astro_score"].mean()
    print(f"\n  Cluster mean astro_score:\n{cluster_score.sort_values(ascending=False).to_string()}")
    astro_threshold = max(0.3, cluster_score.quantile(0.7))
    astro_clusters = cluster_score[cluster_score >= astro_threshold].index.tolist()
    print(f"\n  Selected astrocyte clusters (threshold {astro_threshold:.3f}): {astro_clusters}")

    adata.obs["is_astrocyte"] = adata.obs["leiden"].isin(astro_clusters)
    n_astro = adata.obs["is_astrocyte"].sum()
    print(f"  Astrocyte cells: {n_astro}")

    print(f"\n[6] Saving full annotated h5ad: {OUT_PATH}")
    adata.write(OUT_PATH, compression="gzip")
    print(f"  size: {OUT_PATH.stat().st_size / 1e6:.0f} MB")

    # Also save astrocyte-only subset
    astro = adata[adata.obs["is_astrocyte"]].copy()
    astro_path = OUT_PATH.parent / "MDD_astrocyte_subset.h5ad"
    astro.write(astro_path, compression="gzip")
    print(f"  astrocyte subset: {astro_path} ({astro_path.stat().st_size / 1e6:.0f} MB)")
    print(f"  by condition: {dict(astro.obs['condition'].value_counts())}")


if __name__ == "__main__":
    main()
