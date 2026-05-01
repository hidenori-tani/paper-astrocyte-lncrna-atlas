"""4-disease pan-neuroinflammation lncRNA analysis (AD + ALS + MS + MDD)"""
from pathlib import Path
import numpy as np
import pandas as pd

OUTPUT_DIR = Path("results/M1")


def main():
    ad = pd.read_csv(OUTPUT_DIR / "AD_POC_lncRNA_DE_dementia_vs_normal.csv")[["gene_symbol", "log2FC", "padj", "ensembl_id"]].rename(columns={"log2FC": "log2FC_AD", "padj": "padj_AD"})
    als = pd.read_csv(OUTPUT_DIR / "ALS_POC_lncRNA_DE_ALS_vs_normal.csv")[["gene_symbol", "log2FC", "padj", "ensembl_id"]].rename(columns={"log2FC": "log2FC_ALS", "padj": "padj_ALS"})
    ms = pd.read_csv(OUTPUT_DIR / "MS_POC_lncRNA_DE_demye_vs_ctrl.csv")[["gene_symbol", "log2FC", "padj"]].rename(columns={"log2FC": "log2FC_MS", "padj": "padj_MS"})
    mdd = pd.read_csv(OUTPUT_DIR / "MDD_POC_lncRNA_DE_MDD_vs_ctrl.csv")[["gene_symbol", "log2FC", "padj"]].rename(columns={"log2FC": "log2FC_MDD", "padj": "padj_MDD"})

    print(f"Sizes: AD={len(ad)}, ALS={len(als)}, MS={len(ms)}, MDD={len(mdd)}")

    # AD-ALS by ensembl
    m = ad.merge(als[["ensembl_id", "log2FC_ALS", "padj_ALS"]], on="ensembl_id", how="inner")
    print(f"AD ∩ ALS: {len(m)}")
    # Then merge with MS and MDD by gene_symbol
    m = m.merge(ms, on="gene_symbol", how="inner")
    print(f"AD ∩ ALS ∩ MS: {len(m)}")
    m = m.merge(mdd, on="gene_symbol", how="inner")
    print(f"AD ∩ ALS ∩ MS ∩ MDD: {len(m)}")

    # Significance and direction
    sig_AD = m["padj_AD"] < 0.05
    sig_ALS = m["padj_ALS"] < 0.05
    sig_MS = m["padj_MS"] < 0.05
    sig_MDD = m["padj_MDD"] < 0.05

    up_AD = sig_AD & (m["log2FC_AD"] > 0.25)
    down_AD = sig_AD & (m["log2FC_AD"] < -0.25)
    up_ALS = sig_ALS & (m["log2FC_ALS"] > 0.25)
    down_ALS = sig_ALS & (m["log2FC_ALS"] < -0.25)
    up_MS = sig_MS & (m["log2FC_MS"] > 0.25)
    down_MS = sig_MS & (m["log2FC_MS"] < -0.25)
    up_MDD = sig_MDD & (m["log2FC_MDD"] > 0.25)
    down_MDD = sig_MDD & (m["log2FC_MDD"] < -0.25)

    n_down_4 = (down_AD & down_ALS & down_MS & down_MDD).sum()
    n_up_4 = (up_AD & up_ALS & up_MS & up_MDD).sum()
    print(f"\n=== 4-disease analysis ===")
    print(f"DOWN in ALL 4: {n_down_4}")
    print(f"UP in ALL 4: {n_up_4}")
    print(f"DOWN in ≥3 of 4: {((down_AD.astype(int)+down_ALS.astype(int)+down_MS.astype(int)+down_MDD.astype(int)) >= 3).sum()}")
    print(f"UP in ≥3 of 4: {((up_AD.astype(int)+up_ALS.astype(int)+up_MS.astype(int)+up_MDD.astype(int)) >= 3).sum()}")
    print(f"DOWN in ≥2 of 4: {((down_AD.astype(int)+down_ALS.astype(int)+down_MS.astype(int)+down_MDD.astype(int)) >= 2).sum()}")
    print(f"UP in ≥2 of 4: {((up_AD.astype(int)+up_ALS.astype(int)+up_MS.astype(int)+up_MDD.astype(int)) >= 2).sum()}")

    # Save full
    m["n_down"] = down_AD.astype(int) + down_ALS.astype(int) + down_MS.astype(int) + down_MDD.astype(int)
    m["n_up"] = up_AD.astype(int) + up_ALS.astype(int) + up_MS.astype(int) + up_MDD.astype(int)
    m["mean_log2FC"] = m[["log2FC_AD", "log2FC_ALS", "log2FC_MS", "log2FC_MDD"]].mean(axis=1)
    m.to_csv(OUTPUT_DIR / "4disease_comparison.csv", index=False)

    # Top 4-disease DOWN
    pan_down = m[down_AD & down_ALS & down_MS & down_MDD].copy()
    pan_down["combined_down_score"] = -m[["log2FC_AD","log2FC_ALS","log2FC_MS","log2FC_MDD"]].mean(axis=1)
    print(f"\n=== ⭐ TOP DOWN in ALL 4 (Pan-NI core panel) ===")
    if len(pan_down) > 0:
        cols = ["ensembl_id","gene_symbol","log2FC_AD","log2FC_ALS","log2FC_MS","log2FC_MDD","padj_AD","padj_MS","padj_MDD"]
        print(pan_down.nlargest(20, "combined_down_score")[cols].to_string(index=False))

    pan_up = m[up_AD & up_ALS & up_MS & up_MDD].copy()
    pan_up["combined_up_score"] = m[["log2FC_AD","log2FC_ALS","log2FC_MS","log2FC_MDD"]].mean(axis=1)
    print(f"\n=== ⭐ TOP UP in ALL 4 ===")
    if len(pan_up) > 0:
        cols = ["ensembl_id","gene_symbol","log2FC_AD","log2FC_ALS","log2FC_MS","log2FC_MDD","padj_AD","padj_MS","padj_MDD"]
        print(pan_up[cols].to_string(index=False))

    # 3-of-4 set
    print(f"\n=== TOP 30 DOWN in ≥3 of 4 ===")
    three_down = m[(down_AD.astype(int)+down_ALS.astype(int)+down_MS.astype(int)+down_MDD.astype(int)) >= 3].copy()
    three_down["combined_down"] = -m[["log2FC_AD","log2FC_ALS","log2FC_MS","log2FC_MDD"]].mean(axis=1)
    if len(three_down) > 0:
        cols = ["gene_symbol","log2FC_AD","log2FC_ALS","log2FC_MS","log2FC_MDD"]
        print(three_down.nlargest(30, "combined_down")[cols].to_string(index=False))

    pan_down.nlargest(50, "combined_down_score").to_csv(OUTPUT_DIR / "4disease_DOWN_in_all.csv", index=False)
    pan_up.to_csv(OUTPUT_DIR / "4disease_UP_in_all.csv", index=False)
    three_down.to_csv(OUTPUT_DIR / "4disease_DOWN_in_3plus.csv", index=False)


if __name__ == "__main__":
    main()
