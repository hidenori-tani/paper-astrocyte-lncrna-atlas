"""
Extract ALS astrocytes (+ matched normal) from CELLxGENE Census.

Input: CELLxGENE Census (homo_sapiens, version 2025-11-08)
Output: data/raw/CELLxGENE_ALS_astrocyte/ALS_astrocyte_matched.h5ad

Strategy:
- ALS astrocytes from frontal cortex + occipital cortex (16K cells)
- Normal astrocytes from same tissues (50K+ cells - subsample to ~16K for balance)
- Use cellxgene_census.get_anndata() for memory-efficient extraction
"""
from pathlib import Path
import gc
import numpy as np
import cellxgene_census
import scanpy as sc

OUTPUT_DIR = Path("data/raw/CELLxGENE_ALS_astrocyte")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    print("Opening Census (2025-11-08)...")
    with cellxgene_census.open_soma(census_version="2025-11-08") as census:
        # ALS astrocytes
        print("\n[1] Querying ALS astrocytes...")
        als = cellxgene_census.get_anndata(
            census=census,
            organism="Homo sapiens",
            obs_value_filter=(
                "disease == 'amyotrophic lateral sclerosis' "
                "and cell_type == 'astrocyte' "
                "and tissue in ['frontal cortex', 'occipital cortex']"
            ),
        )
        print(f"  ALS astrocytes: {als.shape}, donors: {als.obs['donor_id'].nunique()}")

        # Matched normal astrocytes from same tissues - sample ~16K
        print("\n[2] Querying normal astrocytes (matched tissue)...")
        normal = cellxgene_census.get_anndata(
            census=census,
            organism="Homo sapiens",
            obs_value_filter=(
                "disease == 'normal' "
                "and cell_type == 'astrocyte' "
                "and tissue in ['frontal cortex', 'occipital cortex']"
            ),
        )
        print(f"  Normal astrocytes: {normal.shape}, donors: {normal.obs['donor_id'].nunique()}")

    # Subsample normal to ~match ALS size
    target_size = min(als.n_obs, 18000)
    if normal.n_obs > target_size:
        rng = np.random.default_rng(42)
        keep = rng.choice(normal.n_obs, size=target_size, replace=False)
        normal = normal[keep].copy()
        print(f"  Normal subsampled to: {normal.shape}")

    # Add disease label as categorical for clarity
    als.obs["disease_label"] = "ALS"
    normal.obs["disease_label"] = "normal"

    # Concatenate
    print("\n[3] Concatenating ALS + normal...")
    combined = als.concatenate(normal, batch_key="combined_batch", index_unique=None)
    print(f"  Combined: {combined.shape}")
    print(f"  By disease_label: {dict(combined.obs['disease_label'].value_counts())}")

    # Save
    output_path = OUTPUT_DIR / "ALS_astrocyte_matched.h5ad"
    combined.write(output_path, compression="gzip")
    print(f"\n[4] Saved: {output_path}")
    print(f"  File size: {output_path.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
