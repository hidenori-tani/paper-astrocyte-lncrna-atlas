"""
Out-of-sample directional concordance of the AD donor-level signature (revision R1).

Rationale (reviewers #1/#2/#3): the original 25-lncRNA core was selected on cell-level
statistics computed in the SAME four cohorts in which its consistency was then reported.
Direction in ALS/MS/MDD is therefore partly built into the selection. Here the anchor set
is defined on AD donor-level pseudobulk ALONE and tested out-of-sample, against a null
built from AD-null lncRNAs (padj >= 0.5) resampled to the same set size.
"""
import json
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr

OUT = Path("results/M8_validation"); OUT.mkdir(parents=True, exist_ok=True)
N_PERM, SEED = 10000, 42

AD = pd.read_csv("results/M9_covariate_adjusted/AD_pseudobulk_full_adjusted.csv").dropna(subset=["gene_symbol"]).drop_duplicates("gene_symbol")
ANCHOR = AD[(AD.padj < 0.05) & (AD.log2FoldChange < 0)]
NULLSET = AD[AD.padj >= 0.5]
CORE25 = pd.read_csv("results/M1/4disease_DOWN_in_3plus.csv").gene_symbol.tolist()

COHORTS = {
 "MS_Fagiani_discovery_cortex":   ("results/M1/MS_demye_vs_ctrl_pseudobulk_DE.csv",        "discovery"),
 "ALS_C9orf72_discovery_frontal": ("results/M1/ALS_vs_normal_pseudobulk_DE.csv",           "discovery"),
 "MS_Jakel2019_independent_WM":   ("results/M8_validation/MS_Jakel2019_astrocyte_lncRNA_pseudobulk_DE.csv",   "independent"),
 "ALS_Takeuchi2025_independent_motor": ("results/M8_validation/ALS_Takeuchi2025_astrocyte_lncRNA_pseudobulk_DE.csv", "independent"),
}

def concordance(genes, tab, rng):
    t = pd.read_csv(tab).drop_duplicates("gene_symbol").set_index("gene_symbol")
    lf = t.log2FoldChange
    s = pd.Series({g: lf.get(g, np.nan) for g in genes}).dropna()
    b = pd.Series({g: lf.get(g, np.nan) for g in NULLSET.gene_symbol}).dropna()
    if len(s) < 5 or len(b) < 20:
        return dict(n_tested=int(len(s)), note="insufficient overlap")
    obs = float((s < 0).mean())
    draws = np.array([(b.sample(len(s), replace=True,
                        random_state=int(rng.integers(1e9))) < 0).mean() for _ in range(N_PERM)])
    p = float((draws >= obs).mean())
    return dict(n_tested=int(len(s)), n_down=int((s < 0).sum()), frac_down=round(obs, 4),
                null_frac_down=round(float((b < 0).mean()), 4), n_null=int(len(b)),
                p_empirical=(f"<{1/N_PERM}" if p == 0 else round(p, 5)))

rng = np.random.default_rng(SEED)
report = {"n_anchor": int(len(ANCHOR)), "n_core25": len(CORE25), "n_perm": N_PERM, "seed": SEED,
          "anchor_definition": "AD donor-level pseudobulk, design ~ sex + age + assay + condition, padj<0.05 and log2FC<0",
          "null_definition": "AD donor-level pseudobulk, padj>=0.5", "cohorts": {}}

for name, (tab, kind) in COHORTS.items():
    t = pd.read_csv(tab).drop_duplicates("gene_symbol").set_index("gene_symbol")
    s = ANCHOR.copy(); s["o"] = s.gene_symbol.map(t.log2FoldChange); s = s.dropna(subset=["o"])
    rho, prho = spearmanr(s.log2FoldChange, s.o)
    report["cohorts"][name] = dict(
        kind=kind, table=tab,
        anchor=concordance(ANCHOR.gene_symbol.tolist(), tab, rng),
        core25=concordance(CORE25, tab, rng),
        spearman_vs_AD_l2fc=dict(n=int(len(s)), rho=round(float(rho), 4), p=float(prho)))

(OUT / "concordance_report_covariate_adjusted.json").write_text(json.dumps(report, indent=2))
print(json.dumps(report, indent=2))
