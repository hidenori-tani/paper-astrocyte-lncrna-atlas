"""
Expand F5 training labels from 68 -> 500+ using existing DE results.

Strategy:
- Class A (DAA-specific): Top 100 from AD DAA-vs-other DE (negative log2FC, padj<0.05)
- Class B (Global-down, dementia-wide): Top 100 from AD pseudobulk dementia-vs-normal (negative log2FC)
                                          but NOT in DAA-specific top
- Class C (Pan-NI UP): Pan-disease UP candidates from any disease
- Class D (Negative): Random HGNC lncRNAs NOT in any of A/B/C

Output: lncRNA_labels_expanded.csv with up to 500 unique entries
"""
from pathlib import Path
import pandas as pd
import numpy as np

OUTPUT_DIR = Path("data/intermediate/F5_training")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR = Path("results/M1")


def main():
    print("=" * 60)
    print("Expanding F5 Training Labels")
    print("=" * 60)

    # 1. AD DAA-vs-other DE (subtype level)
    daa_de = pd.read_csv(RESULTS_DIR / "AD_DAA_vs_other_lncRNA_DE.csv")
    print(f"\nAD DAA DE shape: {daa_de.shape}")

    # 2. AD overall pseudobulk DE
    ad_pb = pd.read_csv(RESULTS_DIR / "AD_dementia_vs_normal_pseudobulk_DE.csv")
    print(f"AD pseudobulk DE shape: {ad_pb.shape}")

    # 3. ALS, MS, MDD DE results
    als_de = pd.read_csv(RESULTS_DIR / "ALS_POC_lncRNA_DE_ALS_vs_normal.csv")
    ms_de = pd.read_csv(RESULTS_DIR / "MS_POC_lncRNA_DE_demye_vs_ctrl.csv")
    mdd_de = pd.read_csv(RESULTS_DIR / "MDD_POC_lncRNA_DE_MDD_vs_ctrl.csv")
    print(f"ALS DE: {len(als_de)}, MS DE: {len(ms_de)}, MDD DE: {len(mdd_de)}")

    # ============== Class A: DAA-specific DOWN ==============
    daa_down = daa_de[(daa_de["log2FC"] < -0.2) & (daa_de["padj"] < 0.05)].copy()
    daa_down = daa_down.sort_values("log2FC")
    print(f"\nClass A (DAA-specific DOWN, |log2FC|>0.2, padj<0.05): {len(daa_down)}")

    # Take top 100 by log2FC magnitude
    class_A = daa_down.head(100).copy()
    class_A["class_label"] = "DAA_specific"
    class_A["is_panNI"] = 1
    class_A_set = set(class_A["ensembl_id"])

    # ============== Class B: Global-DOWN (dementia, but NOT DAA-specific) ==============
    ad_pb_down = ad_pb[(ad_pb["log2FoldChange"] < -0.5) & (ad_pb["padj"] < 0.01)].copy()
    ad_pb_down = ad_pb_down.sort_values("log2FoldChange")

    # Get ensembl IDs that are NOT in class A
    class_B_pool = ad_pb_down[~ad_pb_down["ensembl_id"].isin(class_A_set)]
    class_B = class_B_pool.head(100).copy()
    class_B["log2FC"] = class_B["log2FoldChange"]
    class_B["class_label"] = "Global_down"
    class_B["is_panNI"] = 1
    print(f"Class B (Global DOWN, not DAA-specific): {len(class_B)}")

    # ============== Class C: Pan-NI UP ==============
    ad_pb_up = ad_pb[(ad_pb["log2FoldChange"] > 0.5) & (ad_pb["padj"] < 0.01)].copy()
    ad_pb_up = ad_pb_up.sort_values("log2FoldChange", ascending=False)
    class_C = ad_pb_up.head(50).copy()
    class_C["log2FC"] = class_C["log2FoldChange"]
    class_C["class_label"] = "Pan_UP"
    class_C["is_panNI"] = 1
    class_C_set = set(class_C["ensembl_id"])
    print(f"Class C (Pan-NI UP): {len(class_C)}")

    # ============== Class D: Negatives (not significant in AD pb) ==============
    ad_pb_ns = ad_pb[ad_pb["padj"] > 0.5].copy()  # very non-significant
    excluded = class_A_set | set(class_B["ensembl_id"]) | class_C_set
    ad_pb_ns = ad_pb_ns[~ad_pb_ns["ensembl_id"].isin(excluded)]
    np.random.seed(42)
    class_D = ad_pb_ns.sample(n=min(250, len(ad_pb_ns)), random_state=42).copy()
    class_D["log2FC"] = class_D["log2FoldChange"]
    class_D["class_label"] = "negative"
    class_D["is_panNI"] = 0
    print(f"Class D (Negative): {len(class_D)}")

    # ============== Combine ==============
    cols = ["ensembl_id", "gene_symbol", "log2FC", "padj", "class_label", "is_panNI"]
    expanded = pd.concat([
        class_A[cols],
        class_B[cols],
        class_C[cols],
        class_D[cols],
    ]).reset_index(drop=True)
    print(f"\n=== Total expanded labels: {len(expanded)} ===")
    print(expanded["class_label"].value_counts().to_string())

    # Save
    out = OUTPUT_DIR / "lncRNA_labels_expanded.csv"
    expanded.to_csv(out, index=False)
    print(f"\nSaved: {out}")

    # Show some examples
    print("\nExamples per class:")
    for cls in expanded["class_label"].unique():
        sub = expanded[expanded["class_label"] == cls].head(5)
        print(f"\n  {cls}:")
        print(sub[["gene_symbol", "log2FC", "padj"]].to_string(index=False))


if __name__ == "__main__":
    main()
