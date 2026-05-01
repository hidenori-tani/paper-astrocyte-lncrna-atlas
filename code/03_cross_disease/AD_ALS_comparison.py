"""
Cross-disease lncRNA comparison: AD (SEA-AD MTG) vs ALS (C9-ALS Frontal Cortex)

Identify shared (cross-disease) and disease-specific lncRNAs.
This is a preview of M3 Layer 1's cross-disease analysis.
"""
from pathlib import Path
import pandas as pd
import numpy as np

OUTPUT_DIR = Path("results/M1")


def main():
    print("=" * 60)
    print("Cross-Disease lncRNA Comparison: AD vs ALS")
    print("=" * 60)

    ad = pd.read_csv(OUTPUT_DIR / "AD_POC_lncRNA_DE_dementia_vs_normal.csv")
    als = pd.read_csv(OUTPUT_DIR / "ALS_POC_lncRNA_DE_ALS_vs_normal.csv")
    print(f"\nAD lncRNAs tested: {len(ad)}")
    print(f"ALS lncRNAs tested: {len(als)}")

    # Merge by ensembl_id
    merged = ad[["ensembl_id", "gene_symbol", "log2FC", "padj"]].merge(
        als[["ensembl_id", "log2FC", "padj"]],
        on="ensembl_id",
        suffixes=("_AD", "_ALS"),
    )
    print(f"Common lncRNAs (both diseases tested): {len(merged)}")

    # Categorize
    sig_AD = merged["padj_AD"] < 0.05
    sig_ALS = merged["padj_ALS"] < 0.05
    up_AD = (merged["log2FC_AD"] > 0.25) & sig_AD
    down_AD = (merged["log2FC_AD"] < -0.25) & sig_AD
    up_ALS = (merged["log2FC_ALS"] > 0.25) & sig_ALS
    down_ALS = (merged["log2FC_ALS"] < -0.25) & sig_ALS

    print(f"\nSignificance overlap (padj<0.05 in both):")
    n_both_sig = (sig_AD & sig_ALS).sum()
    print(f"  Both sig: {n_both_sig}")

    # Concordance (same direction)
    concord_up = (up_AD & up_ALS).sum()
    concord_down = (down_AD & down_ALS).sum()
    discord_AD_up_ALS_down = (up_AD & down_ALS).sum()
    discord_AD_down_ALS_up = (down_AD & up_ALS).sum()
    print(f"\nDirection concordance:")
    print(f"  UP in both: {concord_up}")
    print(f"  DOWN in both: {concord_down}")
    print(f"  UP in AD, DOWN in ALS: {discord_AD_up_ALS_down}")
    print(f"  DOWN in AD, UP in ALS: {discord_AD_down_ALS_up}")

    # Disease-specific
    only_AD_sig = (sig_AD & ~sig_ALS).sum()
    only_ALS_sig = (~sig_AD & sig_ALS).sum()
    print(f"\nDisease-specific:")
    print(f"  AD only (sig in AD, not ALS): {only_AD_sig}")
    print(f"  ALS only (sig in ALS, not AD): {only_ALS_sig}")

    # Top concordant DOWN
    print(f"\n=== Top 20 DOWN in BOTH AD and ALS (cross-disease neuroinflammation candidates) ===")
    both_down = merged[down_AD & down_ALS].copy()
    both_down["combined_score"] = -(both_down["log2FC_AD"] + both_down["log2FC_ALS"])
    print(both_down.nlargest(20, "combined_score")[["ensembl_id", "gene_symbol", "log2FC_AD", "padj_AD", "log2FC_ALS", "padj_ALS"]].to_string(index=False))

    # Top concordant UP
    print(f"\n=== Top 20 UP in BOTH AD and ALS ===")
    both_up = merged[up_AD & up_ALS].copy()
    both_up["combined_score"] = both_up["log2FC_AD"] + both_up["log2FC_ALS"]
    print(both_up.nlargest(20, "combined_score")[["ensembl_id", "gene_symbol", "log2FC_AD", "padj_AD", "log2FC_ALS", "padj_ALS"]].to_string(index=False))

    # Save merged
    merged.to_csv(OUTPUT_DIR / "AD_ALS_lncRNA_comparison.csv", index=False)
    print(f"\nSaved: {OUTPUT_DIR / 'AD_ALS_lncRNA_comparison.csv'}")

    # Save concordant lists
    both_down.nlargest(50, "combined_score").to_csv(OUTPUT_DIR / "AD_ALS_lncRNA_DOWN_in_both.csv", index=False)
    both_up.nlargest(50, "combined_score").to_csv(OUTPUT_DIR / "AD_ALS_lncRNA_UP_in_both.csv", index=False)


if __name__ == "__main__":
    main()
