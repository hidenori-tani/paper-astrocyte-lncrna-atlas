"""
Covariate-adjusted donor-level differential expression in SEA-AD astrocytes (revision R1).

Addresses Reviewer #1 (main point 2), Reviewer #2 (point 2) and Reviewer #3 (covariates):
the submitted analysis adjusted for nothing. Here donors are the unit of inference and the
design includes sex, age at death and assay chemistry (a technical batch variable).

Also produces, for Reviewer #3 point 7, the separation of astrocyte-subtype composition
from within-subtype expression change.
"""
import json, hashlib
from pathlib import Path
import numpy as np, pandas as pd, anndata as ad

H5 = "data/raw/SEA-AD_astrocyte_MTG/seaad_astrocyte_MTG.h5ad"
OUT = Path("results/M9_covariate_adjusted"); OUT.mkdir(parents=True, exist_ok=True)
DEPOSIT = Path("results/M12_deposit"); DEPOSIT.mkdir(parents=True, exist_ok=True)

LOW_COUNT_MIN_DONORS = 3  # a gene must be detected in at least this many donors

def deposit(counts, meta, name):
    """Write the exact donor x gene matrix handed to DESeq2 (Reviewer #2, point 14)."""
    counts.round().astype(int).to_csv(DEPOSIT / f"{name}_pseudobulk_counts.csv.gz",
                                      compression="gzip")
    meta.to_csv(DEPOSIT / f"{name}_donor_metadata.csv")
    print(f"    deposited {name}: {counts.shape[0]} donors x {counts.shape[1]} genes")

def sha256(p, buf=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(buf), b""): h.update(c)
    return h.hexdigest()

def parse_age(s):
    """SEA-AD reports ages censored at 90; take the leading integer."""
    import re
    m = re.match(r"(\d+)", str(s))
    return float(m.group(1)) if m else np.nan

def pseudobulk(a, lnc_mask, cells=None, tag=""):
    obs = a.obs if cells is None else a.obs[cells]
    X = a.raw.X if a.raw is not None else a.X
    if cells is not None: X = X[cells.values]
    donors = obs.donor_id.astype(str).unique()
    mat = np.zeros((len(donors), int(lnc_mask.sum())), dtype=np.float64)
    idx = np.where(lnc_mask.values)[0]
    meta = []
    for i, d in enumerate(donors):
        m = (obs.donor_id.astype(str) == d).values
        mat[i] = np.asarray(X[m][:, idx].sum(axis=0)).ravel()
        r = obs.loc[m]
        meta.append(dict(donor_id=d, n_cells=int(m.sum()),
                         condition="case" if r.disease.iloc[0] == "dementia" else "ctrl",
                         sex=str(r.sex.iloc[0]),
                         age=parse_age(r["Age at death"].iloc[0]),
                         assay=str(r.assay.iloc[0]).replace("'", "").replace(" ", "_")))
    names = (a.raw.var_names if a.raw is not None else a.var_names)[idx]
    return pd.DataFrame(mat, index=donors, columns=list(names)), pd.DataFrame(meta).set_index("donor_id")

def deseq(counts, meta, design, label):
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.ds import DeseqStats
    keep = (counts > 0).sum(axis=0) >= LOW_COUNT_MIN_DONORS
    c = counts.loc[:, keep]
    print(f"    [{label}] design ~ {' + '.join(design)} | donors {c.shape[0]} | genes {c.shape[1]}")
    dds = DeseqDataSet(counts=c.round().astype(int), metadata=meta,
                       design_factors=design, refit_cooks=True, n_cpus=4)
    dds.deseq2()
    res = DeseqStats(dds, contrast=["condition", "case", "ctrl"], n_cpus=4)
    res.summary()
    df = res.results_df.copy(); df["ensembl_id"] = df.index
    return df.dropna(subset=["padj"]).sort_values("padj")

if __name__ == "__main__":
    print("sha256:", sha256(H5))
    a = ad.read_h5ad(H5)
    src_var = a.raw.var if a.raw is not None else a.var
    lnc = src_var["feature_type"] == "lncRNA"
    sym = src_var["feature_name"].to_dict()
    print(f"cells {a.n_obs}, lncRNA features {int(lnc.sum())}")

    counts, meta = pseudobulk(a, lnc)
    meta["age"] = meta.age.fillna(meta.age.median())
    meta["age_z"] = (meta.age - meta.age.mean()) / meta.age.std()
    print("\ndonor table:"); print(pd.crosstab(meta.condition, meta.sex).to_string())
    print(pd.crosstab(meta.condition, meta.assay).to_string())
    print(f"age: case {meta[meta.condition=='case'].age.mean():.1f} vs ctrl {meta[meta.condition=='ctrl'].age.mean():.1f}")

    deposit(counts.loc[:, (counts > 0).sum(axis=0) >= LOW_COUNT_MIN_DONORS],
            meta, "AD_SEAAD_discovery")

    runs = {
        "unadjusted":       ["condition"],
        "sex_adjusted":     ["sex", "condition"],
        "sex_age_adjusted": ["sex", "age_z", "condition"],
        "full_adjusted":    ["sex", "age_z", "assay", "condition"],
    }
    summary = {}
    for name, design in runs.items():
        df = deseq(counts, meta, design, name)
        df["gene_symbol"] = df.ensembl_id.map(sym)
        df.to_csv(OUT / f"AD_pseudobulk_{name}.csv", index=False)
        n_dn = int(((df.padj < 0.05) & (df.log2FoldChange < 0)).sum())
        summary[name] = dict(design=design, n_tested=int(len(df)),
                             n_sig=int((df.padj < 0.05).sum()), n_sig_down=n_dn)
        print(f"    -> tested {len(df)}, padj<0.05 {int((df.padj<0.05).sum())}, of which down {n_dn}")

    # Reviewer #3 point 7: subtype composition vs within-subtype expression
    comp = (a.obs.groupby(["donor_id", "Supertype"], observed=True).size()
              .unstack(fill_value=0))
    comp = comp.div(comp.sum(axis=1), axis=0)
    # unstack leaves a CategoricalIndex on the columns, which join() cannot extend;
    # sort so that this file does not depend on the order categories were encountered
    # (composition_vs_expression.py writes the same table and must agree byte for byte)
    comp.columns = [str(c) for c in comp.columns]
    comp = comp.reindex(sorted(comp.columns), axis=1)
    comp = comp.join(meta[["condition"]])
    comp.to_csv(OUT / "AD_supertype_composition_per_donor.csv")
    print("\nsupertype proportion by condition (mean):")
    print(comp.groupby("condition").mean().round(4).to_string())

    # within-subtype: repeat in the dominant homeostatic supertype only
    m2 = a.obs.Supertype.astype(str) == "Astro_2"
    c2, mt2 = pseudobulk(a, lnc, cells=m2, tag="Astro_2")
    mt2["age"] = mt2.age.fillna(mt2.age.median())
    mt2["age_z"] = (mt2.age - mt2.age.mean()) / mt2.age.std()
    deposit(c2.loc[:, (c2 > 0).sum(axis=0) >= LOW_COUNT_MIN_DONORS],
            mt2, "AD_SEAAD_within_Astro_2")
    df2 = deseq(c2, mt2, ["sex", "age_z", "assay", "condition"], "Astro_2_within")
    df2["gene_symbol"] = df2.ensembl_id.map(sym)
    df2.to_csv(OUT / "AD_pseudobulk_within_Astro_2_full_adjusted.csv", index=False)
    summary["within_Astro_2_full_adjusted"] = dict(
        design=["sex","age_z","assay","condition"], n_tested=int(len(df2)),
        n_sig=int((df2.padj<0.05).sum()),
        n_sig_down=int(((df2.padj<0.05)&(df2.log2FoldChange<0)).sum()))
    print(f"    -> within Astro_2: tested {len(df2)}, padj<0.05 {int((df2.padj<0.05).sum())}")

    (OUT / "summary.json").write_text(json.dumps(
        dict(file=H5, sha256=sha256(H5), n_cells=int(a.n_obs),
             n_donors=int(meta.shape[0]), runs=summary), indent=2))
    print("\nwrote", OUT / "summary.json")
