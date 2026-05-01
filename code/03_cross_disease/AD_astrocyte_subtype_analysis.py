"""
AD astrocyte subtype analysis: Is the Pan-NI core lncRNA panel
preferentially dysregulated in disease-associated astrocyte (DAA) subtype?

SEA-AD defines 6 astrocyte supertypes including Astro_6-SEAAD
(disease-associated, ~AD-specific).
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc

INPUT = Path("data/raw/SEA-AD_astrocyte_MTG/astrocyte_MTG.h5ad")
OUTPUT_DIR = Path("results/M1")


def main():
    print("Loading...")
    adata = sc.read_h5ad(INPUT)
    print(f"  shape: {adata.shape}")
    print(f"  Supertypes: {dict(adata.obs['Supertype'].value_counts())}")

    # Filter to lncRNAs
    lncrna_mask = adata.var["feature_type"] == "lncRNA"
    adata = adata[:, lncrna_mask].copy()
    print(f"  lncRNAs: {adata.shape}")

    # Pan-NI core panel (from 4-disease analysis)
    pan_NI_DOWN = [
        "ARHGAP5-AS1", "LIFR-AS1", "LINC02774", "LINC02328", "LINC00174",
        "RMST", "ZFHX4-AS1", "PTPRG-AS1", "FZD4-DT", "MEF2C-AS1",
        "LINC00844", "NCK1-DT", "LINC02256", "PKN2-AS1", "PAXBP1-AS1",
        "RAP2C-AS1", "LINC01515", "LINC01572", "LIFR-AS1", "ZFPM2-AS1",
        "RASSF8-AS1", "GNA14-AS1", "UFL1-AS1",
    ]
    pan_NI_UP = ["MIR4300HG", "DLEU2", "SNHG14"]

    # Map symbols to ensembl
    sym_to_ens = {}
    for ens, sym in adata.var["feature_name"].items():
        if sym in pan_NI_DOWN + pan_NI_UP:
            sym_to_ens[sym] = ens
    print(f"\n  Pan-NI core mapped to ensembl: {len(sym_to_ens)}")

    # 1. DAA (Astro_6-SEAAD) vs other astrocytes - which lncRNAs distinguish?
    print("\n=== Test 1: DAA (Astro_6-SEAAD) vs all other astrocytes ===")
    adata.obs["is_DAA"] = (adata.obs["Supertype"] == "Astro_6-SEAAD").astype(str)
    print(f"  DAA cells: {(adata.obs['is_DAA']=='True').sum()}")
    print(f"  non-DAA cells: {(adata.obs['is_DAA']=='False').sum()}")

    sc.tl.rank_genes_groups(adata, groupby="is_DAA", groups=["True"], reference="False", method="wilcoxon", use_raw=False)
    daa_de = sc.get.rank_genes_groups_df(adata, group="True")
    daa_de["gene_symbol"] = daa_de["names"].map(adata.var["feature_name"].to_dict())

    # Check pan-NI panel in DAA DE
    print("\n  Pan-NI DOWN candidates in DAA-vs-other comparison:")
    pan_in_daa = daa_de[daa_de["gene_symbol"].isin(pan_NI_DOWN)].sort_values("logfoldchanges")
    print(pan_in_daa[["gene_symbol", "logfoldchanges", "pvals_adj"]].head(20).to_string(index=False))

    print("\n  Pan-NI UP candidates in DAA-vs-other:")
    pan_up_in_daa = daa_de[daa_de["gene_symbol"].isin(pan_NI_UP)]
    print(pan_up_in_daa[["gene_symbol", "logfoldchanges", "pvals_adj"]].to_string(index=False))

    daa_de.rename(columns={"names": "ensembl_id", "logfoldchanges": "log2FC", "pvals_adj": "padj"})[
        ["ensembl_id", "gene_symbol", "log2FC", "padj"]
    ].to_csv(OUTPUT_DIR / "AD_DAA_vs_other_lncRNA_DE.csv", index=False)

    # 2. Per-supertype expression of pan-NI core
    print("\n=== Test 2: Pan-NI core expression by supertype ===")

    # Create dataframe: rows=cells, cols=pan-NI lncRNAs (their expression)
    pan_genes = list(sym_to_ens.values())
    expr = adata[:, pan_genes].X.toarray()
    expr_df = pd.DataFrame(expr, columns=[adata.var.loc[g, "feature_name"] for g in pan_genes])
    expr_df["Supertype"] = adata.obs["Supertype"].astype(str).values
    expr_df["disease"] = adata.obs["disease"].astype(str).values

    # Mean expression per supertype (numeric only)
    numeric_cols = [c for c in expr_df.columns if c not in ("Supertype", "disease")]
    mean_by_super = expr_df.groupby("Supertype")[numeric_cols].mean().T
    print("\n  Mean expression of Pan-NI core lncRNAs by supertype:")
    print(mean_by_super.to_string())
    mean_by_super.to_csv(OUTPUT_DIR / "AD_panNI_expression_by_supertype.csv")

    # 3. DAA proportion in dementia vs normal
    print("\n=== Test 3: DAA proportion expansion in dementia ===")
    daa_prop = adata.obs.groupby(["donor_id", "disease"])["Supertype"].apply(
        lambda x: (x == "Astro_6-SEAAD").mean()
    ).reset_index()
    daa_prop.columns = ["donor_id", "disease", "DAA_proportion"]
    print(f"\n  DAA proportion mean by disease:")
    print(daa_prop.groupby("disease")["DAA_proportion"].agg(["mean", "median", "std"]).to_string())

    from scipy.stats import mannwhitneyu
    dem = daa_prop[daa_prop["disease"] == "dementia"]["DAA_proportion"]
    nor = daa_prop[daa_prop["disease"] == "normal"]["DAA_proportion"]
    if len(dem) > 0 and len(nor) > 0:
        u, p = mannwhitneyu(dem, nor, alternative="greater")
        print(f"\n  Mann-Whitney (DAA proportion higher in dementia): U={u}, p={p:.4e}")

    daa_prop.to_csv(OUTPUT_DIR / "AD_DAA_proportion_per_donor.csv", index=False)


if __name__ == "__main__":
    main()
