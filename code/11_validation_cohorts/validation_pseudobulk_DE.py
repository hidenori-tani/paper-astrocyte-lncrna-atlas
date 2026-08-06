"""
Donor-level pseudobulk DE in independent validation cohorts (revision R1).

Cohorts (CELLxGENE, uniform GENCODE feature annotation):
  - ALS : Takeuchi et al. 2025 Brain (10.1093/brain/awaf426), primary motor cortex
  - MS  : Jakel et al. 2019 Nature (10.1038/s41586-019-0903-2), white matter

Donors are the unit of inference (addresses pseudoreplication critique).
Sex is included as a covariate where both levels are present in both arms.
"""
import sys, json, hashlib
from pathlib import Path
import numpy as np, pandas as pd, anndata as ad

OUT = Path("results/M8_validation"); OUT.mkdir(parents=True, exist_ok=True)
DEPOSIT = Path("results/M12_deposit"); DEPOSIT.mkdir(parents=True, exist_ok=True)

def deposit(counts, meta, name):
    """Write the exact donor x gene matrix handed to DESeq2 (Reviewer #2, point 14)."""
    counts.round().astype(int).to_csv(DEPOSIT / f"{name}_pseudobulk_counts.csv.gz",
                                      compression="gzip")
    meta.to_csv(DEPOSIT / f"{name}_donor_metadata.csv")
    print(f"  deposited {name}: {counts.shape[0]} donors x {counts.shape[1]} genes")

COHORTS = {
    "ALS_Takeuchi2025": dict(
        path="data/raw/validation_ALS_Takeuchi2025/takeuchi2025_als_motorcortex.h5ad",
        case="amyotrophic lateral sclerosis", ref="normal"),
    "MS_Jakel2019": dict(
        path="data/raw/validation_MS_Jakel2019/jakel2019_ms_wm.h5ad",
        case="multiple sclerosis", ref="normal"),
}

def sha256(p, buf=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(buf), b""):
            h.update(chunk)
    return h.hexdigest()

def pseudobulk(a, donor_col="donor_id"):
    """Sum raw counts per donor. Returns (counts_df donors x genes, meta_df)."""
    X = a.raw.X if a.raw is not None else a.X
    var_names = a.raw.var_names if a.raw is not None else a.var_names
    obs = a.obs
    donors = obs[donor_col].astype(str).unique()
    mat = np.zeros((len(donors), X.shape[1]), dtype=np.float64)
    meta = []
    for i, d in enumerate(donors):
        m = (obs[donor_col].astype(str) == d).values
        mat[i] = np.asarray(X[m].sum(axis=0)).ravel()
        row = {"donor_id": d, "n_cells": int(m.sum())}
        for c in ("disease", "sex", "development_stage", "assay"):
            if c in obs.columns:
                row[c] = obs.loc[m, c].astype(str).iloc[0]
        meta.append(row)
    return (pd.DataFrame(mat, index=donors, columns=list(var_names)),
            pd.DataFrame(meta).set_index("donor_id"))

def run(name, cfg):
    print(f"\n{'='*80}\n{name}\n{'='*80}")
    p = cfg["path"]
    digest = sha256(p)
    print(f"  file   : {p}\n  sha256 : {digest}")
    a = ad.read_h5ad(p)
    a = a[a.obs.cell_type == "astrocyte"].copy()
    print(f"  astrocytes: {a.shape}")

    # lncRNA features only, via the dataset's own GENCODE feature_type (uniform across CELLxGENE)
    src_var = a.raw.var if a.raw is not None else a.var
    lnc = src_var["feature_type"] == "lncRNA"
    print(f"  lncRNA features: {int(lnc.sum())} / {len(lnc)}")

    counts, meta = pseudobulk(a)
    counts = counts.loc[:, lnc.values]
    meta = meta[meta.disease.isin([cfg["case"], cfg["ref"]])]
    counts = counts.loc[meta.index]
    meta["condition"] = np.where(meta.disease == cfg["case"], "case", "ctrl")
    print(f"  donors: {meta.condition.value_counts().to_dict()}  (cells/donor: "
          f"{meta.n_cells.min()}-{meta.n_cells.max()})")

    # covariate: keep sex only if both sexes appear in both arms (otherwise unidentifiable)
    design = ["condition"]
    if "sex" in meta.columns:
        tab = pd.crosstab(meta.condition, meta.sex)
        if (tab > 0).all().all() and tab.shape[1] > 1:
            design = ["sex", "condition"]
    print(f"  design : ~ {' + '.join(design)}")
    if "sex" in meta.columns:
        print(pd.crosstab(meta.condition, meta.sex).to_string())

    keep = (counts > 0).sum(axis=0) >= 3
    counts = counts.loc[:, keep]
    print(f"  genes after low-count filter: {counts.shape[1]}")
    deposit(counts, meta, name)

    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    dds = DeseqDataSet(counts=counts.round().astype(int), metadata=meta,
                       design_factors=design, refit_cooks=True, n_cpus=4)
    dds.deseq2()
    res = DeseqStats(dds, contrast=["condition", "case", "ctrl"], n_cpus=4)
    res.summary()
    df = res.results_df.copy()
    df["ensembl_id"] = df.index
    df["gene_symbol"] = df.ensembl_id.map(src_var["feature_name"].to_dict())
    df = df.dropna(subset=["padj"]).sort_values("padj")
    out = OUT / f"{name}_astrocyte_lncRNA_pseudobulk_DE.csv"
    df.to_csv(out, index=False)
    print(f"  saved  : {out}  (n={len(df)}, padj<0.05: {(df.padj<0.05).sum()})")
    return dict(cohort=name, file=p, sha256=digest, n_astrocytes=int(a.n_obs),
                donors=meta.condition.value_counts().to_dict(), design=design,
                n_tested=int(len(df)), n_sig=int((df.padj < 0.05).sum()))

if __name__ == "__main__":
    prov = [run(k, v) for k, v in COHORTS.items()]
    (OUT / "provenance.json").write_text(json.dumps(prov, indent=2))
    print("\nprovenance written.")
