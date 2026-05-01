"""
3-disease cross-comparison: AD vs ALS vs MS lncRNA DE

Key questions:
1. Which lncRNAs are concordantly DOWN in all 3 (pan-neuroinflammation core)?
2. Which are concordantly UP in all 3?
3. Disease-specific patterns?
"""
from pathlib import Path
import numpy as np
import pandas as pd

OUTPUT_DIR = Path("results/M1")


def load_with_symbol(path, fc_col, p_col, sym_col):
    df = pd.read_csv(path)
    df = df.rename(columns={fc_col: "log2FC", p_col: "padj", sym_col: "gene_symbol"})
    return df[["gene_symbol", "log2FC", "padj"]]


def main():
    print("Loading 3 disease DE results...")

    ad = pd.read_csv(OUTPUT_DIR / "AD_POC_lncRNA_DE_dementia_vs_normal.csv")
    ad = ad[["gene_symbol", "log2FC", "padj", "ensembl_id"]].rename(
        columns={"log2FC": "log2FC_AD", "padj": "padj_AD"}
    )

    als = pd.read_csv(OUTPUT_DIR / "ALS_POC_lncRNA_DE_ALS_vs_normal.csv")
    als = als[["gene_symbol", "log2FC", "padj", "ensembl_id"]].rename(
        columns={"log2FC": "log2FC_ALS", "padj": "padj_ALS"}
    )

    ms = pd.read_csv(OUTPUT_DIR / "MS_POC_lncRNA_DE_demye_vs_ctrl.csv")
    ms = ms[["gene_symbol", "log2FC", "padj"]].rename(
        columns={"log2FC": "log2FC_MS", "padj": "padj_MS"}
    )

    print(f"  AD: {len(ad)}, ALS: {len(als)}, MS: {len(ms)}")

    # AD and ALS use Ensembl IDs as gene_symbol when symbol unavailable
    # MS uses HGNC symbols only
    # Merge AD-ALS on ensembl_id, then merge with MS on gene_symbol

    ad_als = ad.merge(als[["ensembl_id", "log2FC_ALS", "padj_ALS"]], on="ensembl_id", how="inner")
    print(f"  AD ∩ ALS: {len(ad_als)}")

    ad_als_ms = ad_als.merge(ms, on="gene_symbol", how="inner")
    print(f"  AD ∩ ALS ∩ MS: {len(ad_als_ms)}")

    # Significance and direction
    sig_AD = ad_als_ms["padj_AD"] < 0.05
    sig_ALS = ad_als_ms["padj_ALS"] < 0.05
    sig_MS = ad_als_ms["padj_MS"] < 0.05

    up_AD = sig_AD & (ad_als_ms["log2FC_AD"] > 0.25)
    down_AD = sig_AD & (ad_als_ms["log2FC_AD"] < -0.25)
    up_ALS = sig_ALS & (ad_als_ms["log2FC_ALS"] > 0.25)
    down_ALS = sig_ALS & (ad_als_ms["log2FC_ALS"] < -0.25)
    up_MS = sig_MS & (ad_als_ms["log2FC_MS"] > 0.25)
    down_MS = sig_MS & (ad_als_ms["log2FC_MS"] < -0.25)

    n_all_3_sig = (sig_AD & sig_ALS & sig_MS).sum()
    print(f"\n=== Pan-disease analysis ===")
    print(f"Sig in all 3: {n_all_3_sig}")
    print(f"DOWN in all 3 (pan-NI core): {(down_AD & down_ALS & down_MS).sum()}")
    print(f"UP in all 3: {(up_AD & up_ALS & up_MS).sum()}")
    print(f"DOWN in 2 of 3 (any): {((down_AD.astype(int)+down_ALS.astype(int)+down_MS.astype(int)) >= 2).sum()}")
    print(f"UP in 2 of 3 (any): {((up_AD.astype(int)+up_ALS.astype(int)+up_MS.astype(int)) >= 2).sum()}")

    # Add summary cols
    ad_als_ms["n_sig"] = sig_AD.astype(int) + sig_ALS.astype(int) + sig_MS.astype(int)
    ad_als_ms["n_down"] = down_AD.astype(int) + down_ALS.astype(int) + down_MS.astype(int)
    ad_als_ms["n_up"] = up_AD.astype(int) + up_ALS.astype(int) + up_MS.astype(int)
    ad_als_ms["mean_log2FC"] = ad_als_ms[["log2FC_AD", "log2FC_ALS", "log2FC_MS"]].mean(axis=1)

    # Save full
    out = OUTPUT_DIR / "3disease_comparison.csv"
    ad_als_ms.to_csv(out, index=False)
    print(f"\nSaved: {out}")

    # Top pan-disease DOWN
    pan_down = ad_als_ms[down_AD & down_ALS & down_MS].copy()
    pan_down["combined_down_score"] = -(ad_als_ms["log2FC_AD"] + ad_als_ms["log2FC_ALS"] + ad_als_ms["log2FC_MS"])
    print(f"\n=== Top 20 DOWN in ALL 3 diseases (pan-neuroinflammation core) ===")
    print(pan_down.nlargest(20, "combined_down_score")[["ensembl_id", "gene_symbol", "log2FC_AD", "log2FC_ALS", "log2FC_MS", "padj_AD", "padj_ALS", "padj_MS"]].to_string(index=False))

    pan_up = ad_als_ms[up_AD & up_ALS & up_MS].copy()
    pan_up["combined_up_score"] = ad_als_ms["log2FC_AD"] + ad_als_ms["log2FC_ALS"] + ad_als_ms["log2FC_MS"]
    print(f"\n=== Top 20 UP in ALL 3 diseases ===")
    print(pan_up.nlargest(20, "combined_up_score")[["ensembl_id", "gene_symbol", "log2FC_AD", "log2FC_ALS", "log2FC_MS", "padj_AD", "padj_ALS", "padj_MS"]].to_string(index=False))

    pan_down.nlargest(50, "combined_down_score").to_csv(OUTPUT_DIR / "3disease_DOWN_in_all.csv", index=False)
    pan_up.nlargest(50, "combined_up_score").to_csv(OUTPUT_DIR / "3disease_UP_in_all.csv", index=False)


if __name__ == "__main__":
    main()
