"""
AD scRNA-seq POC Pipeline (M1 Task 5)

Input: SEA-AD MTG astrocyte subset (h5ad from CELLxGENE)
       70,009 astrocyte cells from middle temporal gyrus, AD + healthy controls.

Steps:
1. Load h5ad with memory-efficient mode
2. Inspect metadata (disease status, donor info)
3. QC summary (no aggressive filtering since SEA-AD is pre-QC'd)
4. Filter genes to lncRNAs (using HGNC lncRNA list, 6806 genes)
5. Differential expression: AD vs control astrocyte lncRNAs (Wilcoxon, MAST)
6. Save results: top lncRNA markers, summary stats, intermediate h5ad

Memory considerations: 8GB RAM machine.
- h5ad load: ~2-3GB
- subset to lncRNAs: drops gene count ~30K -> ~6K (manageable)
- DE on subset: doable
"""
import sys
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc
import anndata as ad

# Config
INPUT_H5AD = Path("data/raw/SEA-AD_astrocyte_MTG/astrocyte_MTG.h5ad")
HGNC_LNCRNA = Path("data/external/hgnc_lncRNA.csv")
OUTPUT_DIR = Path("results/M1")
INTERMEDIATE_DIR = Path("data/intermediate")
INTERMEDIATE_DIR.mkdir(parents=True, exist_ok=True)
(OUTPUT_DIR / "figures").mkdir(parents=True, exist_ok=True)

sc.settings.verbosity = 2
sc.settings.figdir = OUTPUT_DIR / "figures"


def main():
    print("=" * 60)
    print("AD scRNA-seq POC Pipeline — SEA-AD MTG astrocyte")
    print("=" * 60)

    # 1. Load metadata only first to inspect structure
    print("\n[1] Inspecting h5ad metadata...")
    adata = sc.read_h5ad(INPUT_H5AD)
    print(f"  shape: {adata.shape}")
    print(f"  obs columns ({len(adata.obs.columns)}): {list(adata.obs.columns)[:20]}")
    print(f"  var columns ({len(adata.var.columns)}): {list(adata.var.columns)[:20]}")
    print(f"  obsm keys: {list(adata.obsm.keys())}")

    # 2. Inspect disease status
    print("\n[2] Disease/condition columns:")
    for col in adata.obs.columns:
        col_lower = col.lower()
        if any(x in col_lower for x in ["disease", "condition", "diagnosis", "status", "case", "control", "consortium", "ad_"]):
            vc = adata.obs[col].value_counts()
            print(f"  [{col}] {dict(vc.head(10))}")

    # 3. Show first few rows of obs to understand structure
    print("\n[3] First 3 obs rows (selected columns):")
    show_cols = [c for c in adata.obs.columns if any(x in c.lower() for x in ["disease", "donor", "sample", "sex", "age"])][:8]
    if show_cols:
        print(adata.obs[show_cols].head(3).to_string())

    # 4. Var inspection - need to know gene IDs
    print("\n[4] First 5 vars (gene info):")
    print(adata.var.head(5).to_string())
    print(f"\n  index name: {adata.var.index.name}")
    print(f"  example index: {list(adata.var.index[:5])}")

    return adata


if __name__ == "__main__":
    adata = main()
    print("\n[5] Saving inspection summary...")
    summary_path = OUTPUT_DIR / "AD_POC_inspection.txt"
    with open(summary_path, "w") as f:
        f.write("SEA-AD MTG astrocyte h5ad inspection\n")
        f.write("=" * 60 + "\n")
        f.write(f"shape: {adata.shape}\n")
        f.write(f"obs columns: {list(adata.obs.columns)}\n")
        f.write(f"var columns: {list(adata.var.columns)}\n")
        f.write(f"var index name: {adata.var.index.name}\n")
        f.write(f"var index examples: {list(adata.var.index[:5])}\n\n")
        for col in adata.obs.columns:
            col_lower = col.lower()
            if any(x in col_lower for x in ["disease", "condition", "diagnosis", "status", "consortium"]):
                vc = adata.obs[col].value_counts()
                f.write(f"\n[{col}]\n")
                for k, v in vc.head(20).items():
                    f.write(f"  {k}: {v}\n")
    print(f"  saved: {summary_path}")
