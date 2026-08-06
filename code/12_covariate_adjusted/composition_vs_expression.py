"""
Reviewer #3 point 7: separate astrocyte-subtype COMPOSITION shift from WITHIN-subtype
expression change. Composition is tested per donor; expression is re-tested inside the
dominant homeostatic supertype only, with the same covariate-adjusted design.
"""
import json
from pathlib import Path
import numpy as np, pandas as pd, anndata as ad
from scipy.stats import mannwhitneyu

import sys; sys.path.insert(0, "code/12_covariate_adjusted")
from ad_covariate_DE import pseudobulk, deseq, parse_age, H5, sha256

OUT = Path("results/M9_covariate_adjusted"); OUT.mkdir(parents=True, exist_ok=True)

a = ad.read_h5ad(H5)
src_var = a.raw.var if a.raw is not None else a.var
lnc = src_var["feature_type"] == "lncRNA"
sym = src_var["feature_name"].to_dict()

# ---- composition ----
obs = a.obs.copy()
obs["Supertype"] = obs["Supertype"].astype(str)
obs["donor_id"] = obs["donor_id"].astype(str)
comp = obs.groupby(["donor_id", "Supertype"]).size().unstack(fill_value=0)
comp.columns = [str(c) for c in comp.columns]
comp = comp.div(comp.sum(axis=1), axis=0)
cond = obs.groupby("donor_id").disease.first().map(
    lambda d: "case" if d == "dementia" else "ctrl")
comp["condition"] = cond
comp.to_csv(OUT / "AD_supertype_composition_per_donor.csv")

rows = []
for st in [c for c in comp.columns if c != "condition"]:
    x = comp.loc[comp.condition == "case", st]; y = comp.loc[comp.condition == "ctrl", st]
    u, p = mannwhitneyu(x, y, alternative="two-sided")
    rows.append(dict(supertype=st, mean_case=round(x.mean(), 4), mean_ctrl=round(y.mean(), 4),
                     median_case=round(x.median(), 4), median_ctrl=round(y.median(), 4),
                     mannwhitney_p=float(p)))
ct = pd.DataFrame(rows).sort_values("mannwhitney_p")
from statsmodels.stats.multitest import multipletests
ct["fdr"] = multipletests(ct.mannwhitney_p, method="fdr_bh")[1]
ct.to_csv(OUT / "AD_supertype_composition_test.csv", index=False)
print("=== subtype COMPOSITION (donor-level proportions, Mann-Whitney) ===")
print(ct.round(5).to_string(index=False))

# ---- within-subtype expression, dominant supertype ----
m2 = (obs.Supertype == "Astro_2").values
c2, mt2 = pseudobulk(a, lnc, cells=pd.Series(m2, index=obs.index))
mt2["age"] = mt2.age.fillna(mt2.age.median())
mt2["age_z"] = (mt2.age - mt2.age.mean()) / mt2.age.std()
print(f"\n=== WITHIN Astro_2 (homeostatic), n donors {len(mt2)} ===")
df2 = deseq(c2, mt2, ["sex", "age_z", "assay", "condition"], "Astro_2_within")
df2["gene_symbol"] = df2.ensembl_id.map(sym)
df2.to_csv(OUT / "AD_pseudobulk_within_Astro_2_full_adjusted.csv", index=False)
print(f"  tested {len(df2)}, padj<0.05 {int((df2.padj<0.05).sum())}, "
      f"down {int(((df2.padj<0.05)&(df2.log2FoldChange<0)).sum())}")

full = pd.read_csv(OUT / "AD_pseudobulk_full_adjusted.csv")
anchor = set(full[(full.padj < 0.05) & (full.log2FoldChange < 0)].gene_symbol.dropna())
w = df2.set_index("gene_symbol")
s = pd.Series({g: w.log2FoldChange.get(g, np.nan) for g in anchor}).dropna()
print(f"\n  all-astrocyte anchor genes testable within Astro_2: {len(s)}")
print(f"  of these, still down within Astro_2: {int((s<0).sum())} ({100*(s<0).mean():.1f}%)")
sig = set(w[(w.padj < 0.05) & (w.log2FoldChange < 0)].index)
print(f"  still significant within Astro_2: {len(anchor & sig)} / {len(anchor)}")

(OUT / "composition_summary.json").write_text(json.dumps(dict(
    composition_test=ct.to_dict("records"),
    within_Astro_2=dict(n_donors=int(len(mt2)), n_tested=int(len(df2)),
                        n_sig=int((df2.padj<0.05).sum()),
                        anchor_testable=int(len(s)), anchor_still_down=int((s<0).sum()),
                        anchor_still_sig=int(len(anchor & sig)))), indent=2))
print("\nwrote composition_summary.json")
