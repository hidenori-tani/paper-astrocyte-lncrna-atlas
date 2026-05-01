"""
Extract ALS + matched normal astrocytes from C9-ALS Frontal Cortex dataset.

Input: data/raw/CELLxGENE_ALS_FrontalCortex/ALS_FC.h5ad (3.6GB, 160K cells)
Output: data/intermediate/ALS_FC_astrocyte_subset.h5ad (small subset)

Memory-efficient strategy:
- Load h5ad backed mode if possible
- Filter to astrocytes + relevant disease groups immediately
- Save subset
"""
from pathlib import Path
import gc
import scanpy as sc

INPUT = Path("data/raw/CELLxGENE_ALS_FrontalCortex/ALS_FC.h5ad")
OUT_DIR = Path("data/intermediate")
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT = OUT_DIR / "ALS_FC_astrocyte_subset.h5ad"


def main():
    print(f"Loading {INPUT}...")
    # Load in backed mode to inspect first
    adata = sc.read_h5ad(INPUT, backed="r")
    print(f"  Shape: {adata.shape}")
    print(f"  obs columns: {list(adata.obs.columns)[:30]}")

    # Inspect cell types and diseases
    print(f"\nCell type counts (top 15):")
    print(adata.obs["cell_type"].value_counts().head(15))
    print(f"\nDisease counts:")
    print(adata.obs["disease"].value_counts())

    # Filter mask
    cell_type_mask = adata.obs["cell_type"].astype(str).str.contains("astrocyte", case=False, na=False).values
    disease_mask = adata.obs["disease"].isin(["amyotrophic lateral sclerosis", "normal"]).values
    keep_mask = cell_type_mask & disease_mask
    print(f"\nKeep mask: {keep_mask.sum()} cells")
    print(f"  ALS astrocytes: {(cell_type_mask & (adata.obs['disease'].values == 'amyotrophic lateral sclerosis')).sum()}")
    print(f"  Normal astrocytes: {(cell_type_mask & (adata.obs['disease'].values == 'normal')).sum()}")

    # Load full subset into memory
    print("\nLoading subset into memory...")
    adata.file.close()
    del adata
    gc.collect()

    # Re-read with subset using read in chunks
    adata = sc.read_h5ad(INPUT)
    print(f"  Loaded full: {adata.shape}, RAM heavy step done")

    cell_type_mask = adata.obs["cell_type"].astype(str).str.contains("astrocyte", case=False, na=False)
    disease_mask = adata.obs["disease"].isin(["amyotrophic lateral sclerosis", "normal"])
    subset = adata[cell_type_mask & disease_mask].copy()
    del adata
    gc.collect()
    print(f"  Subset: {subset.shape}")
    print(f"  By disease: {dict(subset.obs['disease'].value_counts())}")

    # Save
    subset.write(OUT, compression="gzip")
    print(f"\nSaved: {OUT} ({OUT.stat().st_size / 1e6:.0f} MB)")


if __name__ == "__main__":
    main()
