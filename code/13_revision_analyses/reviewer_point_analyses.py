"""
Analyses requested by the reviewers that are not part of the main signature pipeline.

R#1 point 3  threshold sensitivity
R#1 point 4  explicit gene-ontology background
R#1 point 5  MEG3 / MALAT1 as named comparators
R#2 point 5  detectable / expressed / testable per cohort under uniform annotation
R#2/R#3      MDD reported as exploratory only
"""
import json, re
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr

OUT = Path("results/M11_revision"); OUT.mkdir(parents=True, exist_ok=True)
AD = (pd.read_csv("results/M9_covariate_adjusted/AD_pseudobulk_full_adjusted.csv")
        .dropna(subset=["gene_symbol"]).drop_duplicates("gene_symbol"))
NULL = AD[AD.padj >= 0.5]
COH = {
 "MS_Fagiani_discovery":        "results/M1/MS_demye_vs_ctrl_pseudobulk_DE.csv",
 "ALS_C9orf72_discovery":       "results/M1/ALS_vs_normal_pseudobulk_DE.csv",
 "MS_Jakel2019_independent":    "results/M8_validation/MS_Jakel2019_astrocyte_lncRNA_pseudobulk_DE.csv",
 "ALS_Takeuchi2025_independent":"results/M8_validation/ALS_Takeuchi2025_astrocyte_lncRNA_pseudobulk_DE.csv",
}
TAB = {k: pd.read_csv(v).drop_duplicates("gene_symbol").set_index("gene_symbol") for k, v in COH.items()}
rng = np.random.default_rng(42)

def conc(genes, t):
    lf = t.log2FoldChange
    s = pd.Series({g: lf.get(g, np.nan) for g in genes}).dropna()
    b = pd.Series({g: lf.get(g, np.nan) for g in NULL.gene_symbol}).dropna()
    if len(s) < 5: return None
    obs = (s < 0).mean()
    dr = np.array([(b.sample(len(s), replace=True, random_state=int(rng.integers(1e9))) < 0).mean()
                   for _ in range(2000)])
    p = (dr >= obs).mean()
    return dict(n=int(len(s)), frac_down=round(float(obs), 3), null=round(float((b < 0).mean()), 3),
                p=("<0.0005" if p == 0 else round(float(p), 4)))

# ---------- R#1 point 3: threshold sensitivity ----------
print("=" * 96); print("R#1 point 3 — THRESHOLD SENSITIVITY"); print("=" * 96)
rows = []
for q in (0.01, 0.05, 0.10):
    for lfc in (0.0, 0.25, 0.50):
        sig = AD[(AD.padj < q) & (AD.log2FoldChange < -lfc)]
        r = dict(padj=q, min_abs_log2FC=lfc, n_signature=int(len(sig)))
        for k, t in TAB.items():
            c = conc(sig.gene_symbol, t)
            r[k] = f"{100*c['frac_down']:.1f}% (n={c['n']}, P{'' if str(c['p']).startswith('<') else '='}{c['p']})" if c else "n/a"
        rows.append(r)
sens = pd.DataFrame(rows)
sens.to_csv(OUT / "R1p3_threshold_sensitivity.csv", index=False)
print(sens.to_string(index=False))

# ---------- R#1 point 5: MEG3 / MALAT1 ----------
print("\n" + "=" * 96); print("R#1 point 5 — MEG3 and MALAT1"); print("=" * 96)
rows = []
for g in ("MEG3", "MALAT1", "NEAT1"):
    r = {"lncRNA": g}
    a = AD[AD.gene_symbol == g]
    r["AD_log2FC"] = round(float(a.log2FoldChange.iloc[0]), 3) if len(a) else None
    r["AD_padj"] = float(a.padj.iloc[0]) if len(a) else None
    r["in_AD_signature"] = bool(len(a) and a.padj.iloc[0] < 0.05 and a.log2FoldChange.iloc[0] < 0)
    for k, t in TAB.items():
        r[k] = round(float(t.log2FoldChange.get(g)), 3) if g in t.index else None
    rows.append(r)
mm = pd.DataFrame(rows); mm.to_csv(OUT / "R1p5_MEG3_MALAT1.csv", index=False)
print(mm.to_string(index=False))

# ---------- R#2 point 5: detectable / expressed / testable ----------
print("\n" + "=" * 96); print("R#2 point 5 — DETECTABLE / EXPRESSED / TESTABLE PER COHORT"); print("=" * 96)
core = pd.read_csv("results/M10_replicated_core/replicated_core_panelB.csv")
panelB = pd.read_csv("results/M10_replicated_core/AD_signature_panelB_autosomal.csv")
rows = []
for label, genes in (("replicated core (n=%d)" % len(core), core.gene_symbol),
                     ("full signature (n=%d)" % len(panelB), panelB.gene_symbol)):
    for k, t in TAB.items():
        present = t.index.intersection(genes)
        expressed = t.loc[present][t.loc[present].baseMean >= 1]
        testable = t.loc[present].dropna(subset=["padj"])
        rows.append(dict(set=label, cohort=k, n_queried=len(genes), annotated_and_tested=len(present),
                         expressed_baseMean_ge1=len(expressed), testable_padj=len(testable)))
det = pd.DataFrame(rows); det.to_csv(OUT / "R2p5_detectability.csv", index=False)
print(det.to_string(index=False))

# ---------- MDD: exploratory only ----------
print("\n" + "=" * 96); print("MDD — EXPLORATORY ONLY (no donor-level inference possible)"); print("=" * 96)
mdd = pd.read_csv("results/M1/MDD_POC_lncRNA_DE_MDD_vs_ctrl.csv")
sym = [c for c in mdd.columns if "name" in c.lower() or "symbol" in c.lower() or c == "names"]
print("MDD table columns:", list(mdd.columns)[:8], "| using:", sym[:1])
if sym:
    m = mdd.drop_duplicates(sym[0]).set_index(sym[0])
    lfc = [c for c in m.columns if "logfoldchange" in c.lower() or c.lower() in ("log2fc", "logfc")]
    if lfc:
        s = pd.Series({g: m[lfc[0]].get(g, np.nan) for g in core.gene_symbol}).dropna()
        print(f"replicated-core members with an MDD estimate: {len(s)}/{len(core)}; "
              f"down {int((s<0).sum())} ({100*(s<0).mean():.1f}%) — descriptive only")
        json.dump(dict(n_estimable=int(len(s)), n_down=int((s < 0).sum())),
                  open(OUT / "MDD_exploratory.json", "w"), indent=2)

json.dump(dict(threshold_sensitivity=rows[:0] or "see csv"), open(OUT / "done.json", "w"))
print("\nwrote", OUT)
