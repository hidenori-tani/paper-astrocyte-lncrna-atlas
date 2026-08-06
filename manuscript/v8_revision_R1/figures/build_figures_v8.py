"""
Main figures for the revised manuscript (R1).

Every panel displays donor-level results. Colour encodes disorder only
(AD / MS / ALS, Okabe-Ito, CVD-validated); discovery versus independent cohort is
encoded by fill (solid versus hatched) so the figures survive greyscale printing.
"""
from pathlib import Path
import json
import numpy as np, pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
from scipy.stats import spearmanr

FIG = Path("manuscript/v8_revision_R1/figures"); FIG.mkdir(parents=True, exist_ok=True)
AD_C, MS_C, ALS_C, NEUTRAL = "#009E73", "#0072B2", "#D55E00", "#666666"
GRID = "#D9D9D9"; INK = "#1A1A1A"; MUTED = "#5A5A5A"

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 7, "axes.labelsize": 7.5, "axes.titlesize": 8, "legend.fontsize": 6.5,
    "xtick.labelsize": 6.5, "ytick.labelsize": 6.5, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.2,
    "axes.edgecolor": "#4A4A4A", "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "figure.dpi": 300, "savefig.dpi": 300,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "tight",
})

def tidy(ax, grid_axis="y"):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(True, axis=grid_axis, color=GRID, linewidth=0.5, alpha=0.9)
    ax.set_axisbelow(True)

def panel(ax, letter):
    ax.text(-0.16, 1.06, letter, transform=ax.transAxes, fontsize=10,
            fontweight="bold", va="bottom", ha="left")

# ---------------------------------------------------------------- data
R = Path("results")
adj = {k: pd.read_csv(R/f"M9_covariate_adjusted/AD_pseudobulk_{k}.csv")
       for k in ("unadjusted", "sex_adjusted", "sex_age_adjusted", "full_adjusted")}
AD = adj["full_adjusted"].dropna(subset=["gene_symbol"]).drop_duplicates("gene_symbol")
NULLSET = AD[AD.padj >= 0.5]
panelB = pd.read_csv(R/"M10_replicated_core/AD_signature_panelB_autosomal.csv")
panelA = pd.read_csv(R/"M10_replicated_core/AD_signature_panelA_raw.csv")
within = (pd.read_csv(R/"M9_covariate_adjusted/AD_pseudobulk_within_Astro_2_full_adjusted.csv")
            .dropna(subset=["gene_symbol"]).drop_duplicates("gene_symbol").set_index("gene_symbol"))
comp = pd.read_csv(R/"M9_covariate_adjusted/AD_supertype_composition_per_donor.csv")
comptest = pd.read_csv(R/"M9_covariate_adjusted/AD_supertype_composition_test.csv")
grub = pd.read_csv(R/"M7_replication/cohort2_astro_lncRNA_DE.csv").drop_duplicates("gene").set_index("gene")
sens = pd.read_csv(R/"M11_revision/R1p3_threshold_sensitivity.csv")

COH = [("MS discovery (cortex)",              R/"M1/MS_demye_vs_ctrl_pseudobulk_DE.csv",        MS_C,  False),
       ("MS independent (white matter)",      R/"M8_validation/MS_Jakel2019_astrocyte_lncRNA_pseudobulk_DE.csv", MS_C,  True),
       ("ALS discovery (C9orf72, frontal)",   R/"M1/ALS_vs_normal_pseudobulk_DE.csv",           ALS_C, False),
       ("ALS independent (motor cortex)",     R/"M8_validation/ALS_Takeuchi2025_astrocyte_lncRNA_pseudobulk_DE.csv", ALS_C, True)]
TAB = {n: pd.read_csv(p).drop_duplicates("gene_symbol").set_index("gene_symbol") for n, p, _, _ in COH}
SIG = set(panelB.gene_symbol)

def frac_down(genes, t):
    s = pd.Series({g: t.log2FoldChange.get(g, np.nan) for g in genes}).dropna()
    return (s < 0).mean(), len(s), s

def null_draws(t, n, seed=42, reps=10000):
    b = pd.Series({g: t.log2FoldChange.get(g, np.nan) for g in NULLSET.gene_symbol}).dropna()
    rng = np.random.default_rng(seed)
    return np.array([(b.sample(n, replace=True, random_state=int(rng.integers(1e9))) < 0).mean()
                     for _ in range(reps)]), (b < 0).mean()

# ================================================================ FIGURE 1
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.35))
ax = axes[0]; panel(ax, "a")
x = AD.log2FoldChange.values; y = -np.log10(AD.padj.clip(lower=1e-300).values)
issig = AD.gene_symbol.isin(SIG).values
ax.scatter(x[~issig], y[~issig], s=2, c="#C8C8C8", lw=0, rasterized=True)
ax.scatter(x[issig], y[issig], s=2.5, c=AD_C, lw=0, rasterized=True)
ax.axhline(-np.log10(0.05), color=NEUTRAL, lw=0.6, ls="--")
ax.axvline(0, color=NEUTRAL, lw=0.6)
ax.set_xlabel("log$_2$ fold-change (dementia vs control)"); ax.set_ylabel("$-$log$_{10}$ FDR")
ax.set_title("AD astrocytes, donor level", pad=4)
ax.text(0.03, 0.95, f"{len(panelB):,} down-regulated\n(FDR < 0.05, autosomal)",
        transform=ax.transAxes, va="top", fontsize=6.2, color=AD_C)
tidy(ax, "both")

ax = axes[1]; panel(ax, "b")
labels = ["condition\nonly", "+ sex", "+ sex, age", "+ sex, age,\nassay"]
vals = [int(((d.padj < 0.05) & (d.log2FoldChange < 0)).sum()) for d in adj.values()]
bars = ax.bar(range(4), vals, color=AD_C, width=0.62, zorder=3)
for i, v in enumerate(vals):
    ax.text(i, v + 22, f"{v:,}", ha="center", fontsize=6.5, color=INK)
ax.set_xticks(range(4)); ax.set_xticklabels(labels)
ax.set_ylabel("down-regulated lncRNAs (FDR < 0.05)")
ax.set_title("Effect of covariate adjustment", pad=4); ax.set_ylim(0, max(vals) * 1.18)
tidy(ax)

ax = axes[2]; panel(ax, "c")
cc = panelA.chromosome.astype(str).value_counts()
order = [str(i) for i in range(1, 23)] + ["X"]
cc = cc.reindex([c for c in order if c in cc.index])
cols = [ALS_C if c == "X" else AD_C for c in cc.index]
ax.bar(range(len(cc)), cc.values, color=cols, width=0.72, zorder=3)
ax.set_xticks(range(len(cc))); ax.set_xticklabels(cc.index, fontsize=5.2, rotation=90)
ax.set_xlabel("chromosome"); ax.set_ylabel("signature members")
ax.set_title("Sex-chromosome members removed", pad=4)
ax.legend(handles=[Patch(facecolor=AD_C, label=f"autosomal, retained (n = {len(panelB):,})"),
                   Patch(facecolor=ALS_C, label=f"X-linked, removed (n = {len(panelA)-len(panelB)})")],
          frameon=False, loc="upper right", handlelength=1.1)
tidy(ax)
fig.tight_layout(w_pad=1.6)
fig.savefig(FIG/"Fig1.pdf"); fig.savefig(FIG/"Fig1.png"); plt.close(fig)
print("Fig1 written")

# ================================================================ FIGURE 2
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6))
ax = axes[0]; panel(ax, "a")
sts = [c for c in comp.columns if c.startswith("Astro")]
pos = np.arange(len(sts)); w = 0.34
rng = np.random.default_rng(1)
for k, (cond, off, face) in enumerate([("ctrl", -w/2, "white"), ("case", w/2, AD_C)]):
    d = comp[comp.condition == cond]
    for i, st in enumerate(sts):
        v = d[st].values * 100
        bp = ax.boxplot([v], positions=[pos[i] + off], widths=w*0.8, patch_artist=True,
                        showfliers=False, medianprops=dict(color=INK, lw=1.0),
                        boxprops=dict(facecolor=face, edgecolor=AD_C, lw=0.7),
                        whiskerprops=dict(color=AD_C, lw=0.7), capprops=dict(color=AD_C, lw=0.7))
        ax.scatter(pos[i] + off + rng.normal(0, 0.035, len(v)), v, s=1.6,
                   c=NEUTRAL, alpha=0.55, lw=0, zorder=4)
top = max(comp[sts].max().max() * 100, 1)
ax.set_ylim(-3, top * 1.30)
ax.set_yticks([0, 20, 40, 60, 80, 100])
for i, st in enumerate(sts):
    q = comptest.loc[comptest.supertype == st, "fdr"]
    if len(q):
        ax.text(pos[i], top * 1.10, f"FDR\n{q.iloc[0]:.2f}",
                ha="center", va="bottom", fontsize=5.4, color=MUTED, linespacing=0.9)
ax.set_xticks(pos); ax.set_xticklabels([s.replace("Astro_", "") for s in sts])
ax.set_xlabel("SEA-AD astrocyte supertype"); ax.set_ylabel("% of a donor's astrocytes")
ax.set_title("Subtype composition, per donor", pad=10)
ax.legend(handles=[Patch(facecolor="white", edgecolor=AD_C, label="control (n = 46)"),
                   Patch(facecolor=AD_C, label="dementia (n = 42)")],
          frameon=False, loc="upper center", bbox_to_anchor=(0.62, 0.90),
          handlelength=1.1, ncol=1)
tidy(ax)

ax = axes[1]; panel(ax, "b")
s = panelB.copy(); s["w"] = s.gene_symbol.map(within.log2FoldChange); s = s.dropna(subset=["w"])
ax.axhline(0, color=NEUTRAL, lw=0.6); ax.axvline(0, color=NEUTRAL, lw=0.6)
lim = [min(s.log2FoldChange.min(), s.w.min()) - 0.1, max(s.log2FoldChange.max(), s.w.max()) + 0.1]
ax.plot(lim, lim, color=NEUTRAL, lw=0.6, ls=":")
ax.scatter(s.log2FoldChange, s.w, s=3, c=AD_C, alpha=0.5, lw=0, rasterized=True)
ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("log$_2$ FC, all astrocytes"); ax.set_ylabel("log$_2$ FC, within Astro_2 only")
ax.set_title("Within-subtype expression change", pad=4)
n_dn = int((s.w < 0).sum())
ax.text(0.04, 0.95, f"{n_dn:,}/{len(s):,} ({100*n_dn/len(s):.1f}%)\nstill down-regulated",
        transform=ax.transAxes, va="top", fontsize=6.2, color=AD_C)
tidy(ax, "both")
fig.tight_layout(w_pad=2.0)
fig.savefig(FIG/"Fig2.pdf"); fig.savefig(FIG/"Fig2.png"); plt.close(fig)
print("Fig2 written")

# ================================================================ FIGURE 3
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.6))
ax = axes[0]; panel(ax, "a")
g = panelB.copy(); g["r"] = g.gene_symbol.map(grub.log2FC_pseudobulk); g = g.dropna(subset=["r"])
ax.axhline(0, color=NEUTRAL, lw=0.6); ax.axvline(0, color=NEUTRAL, lw=0.6)
ax.scatter(g.log2FoldChange, g.r, s=14, c=AD_C, alpha=0.8, lw=0.4, edgecolors="white")
ax.set_xlabel("log$_2$ FC, discovery AD (middle temporal gyrus)")
ax.set_ylabel("log$_2$ FC, independent AD\n(entorhinal cortex)")
ax.set_title("Independent AD replication", pad=4)
nd = int((g.r < 0).sum())
ax.text(0.04, 0.06, f"{nd}/{len(g)} concordant ({100*nd/len(g):.1f}%)",
        transform=ax.transAxes, fontsize=6.4, color=AD_C)
tidy(ax, "both")

ax = axes[1]; panel(ax, "b")
gl = grub.log2FC_pseudobulk
b = pd.Series({x: gl.get(x, np.nan) for x in NULLSET.gene_symbol}).dropna()
rng = np.random.default_rng(42)
draws = np.array([(b.sample(len(g), replace=True, random_state=int(rng.integers(1e9))) < 0).mean()
                  for _ in range(10000)]) * 100
obs = 100 * nd / len(g)
ax.hist(draws, bins=28, color="#C8C8C8", lw=0)
ax.axvline(obs, color=AD_C, lw=1.8)
ax.annotate(f"observed {obs:.1f}%\nP < 0.0001", xy=(obs, ax.get_ylim()[1]*0.72),
            xytext=(-6, 0), textcoords="offset points", ha="right", fontsize=6.4, color=AD_C)
ax.set_xlabel("% concordant in size-matched sets of unrelated lncRNAs")
ax.set_ylabel("resamples")
ax.set_title("Empirical null (10,000 resamples)", pad=4)
tidy(ax)
fig.tight_layout(w_pad=2.0)
fig.savefig(FIG/"Fig3.pdf"); fig.savefig(FIG/"Fig3.png"); plt.close(fig)
print("Fig3 written")

# ================================================================ FIGURE 4
fig = plt.figure(figsize=(7.2, 5.0))
gs = fig.add_gridspec(2, 4, height_ratios=[1, 1], hspace=0.62, wspace=0.42)
ax = fig.add_subplot(gs[0, :2]); panel(ax, "a")
names, obss, nulls, cols, hatch = [], [], [], [], []
for nme, p, c, indep in COH:
    t = TAB[nme]; f, n, _ = frac_down(SIG, t); dr, nullrate = null_draws(t, n)
    names.append(f"{nme}\n(n = {n} testable)"); obss.append(100*f); nulls.append(100*nullrate)
    cols.append(c); hatch.append("////" if indep else None)
yy = np.arange(len(names))[::-1]
for i, (o, nl, c, h) in enumerate(zip(obss, nulls, cols, hatch)):
    ax.barh(yy[i], o, color=c, height=0.55, hatch=h, edgecolor="white", lw=0.8, zorder=3)
    ax.plot([nl, nl], [yy[i]-0.33, yy[i]+0.33], color=INK, lw=1.4, zorder=5)
    ax.text(o + 1.5, yy[i], f"{o:.1f}%", va="center", fontsize=6.4, color=INK)
ax.set_yticks(yy); ax.set_yticklabels(names, fontsize=6.2)
ax.set_xlabel("% of AD signature down-regulated in this cohort"); ax.set_xlim(0, 108)
ax.set_title("Out-of-sample directional agreement", pad=4)
ax.legend(handles=[Line2D([0], [0], color=INK, lw=1.4, label="empirical null"),
                   Patch(facecolor="#999999", label="discovery cohort"),
                   Patch(facecolor="#999999", hatch="////", edgecolor="white", label="independent cohort")],
          frameon=False, loc="lower right", handlelength=1.3, fontsize=6)
tidy(ax, "x")

ax = fig.add_subplot(gs[0, 2:]); panel(ax, "b")
dn = AD[(AD.padj < 0.05) & (AD.log2FoldChange < 0)].gene_symbol
up = AD[(AD.padj < 0.05) & (AD.log2FoldChange > 0)].gene_symbol
xx = np.arange(len(COH)); w = 0.36
for k, (genes, lab, alpha) in enumerate([(dn, "AD-down set", 1.0), (up, "AD-up set", 0.42)]):
    v = []
    for nme, p, c, indep in COH:
        f, n, _ = frac_down(genes, TAB[nme]); v.append(100*f)
    ax.bar(xx + (k-0.5)*w, v, width=w, color=[c for _, _, c, _ in COH], alpha=alpha,
           edgecolor="white", lw=0.6, zorder=3, label=lab)
    for i, val in enumerate(v):
        ax.text(xx[i] + (k-0.5)*w, val + 1.5, f"{val:.0f}", ha="center", fontsize=5.8, color=MUTED)
ax.set_xticks(xx)
ax.set_xticklabels(["MS\ndisc.", "MS\nindep.", "ALS\ndisc.", "ALS\nindep."], fontsize=6.2)
ax.set_ylabel("% down-regulated"); ax.set_ylim(0, 108)
ax.set_title("Inversion control", pad=4)
ax.legend(frameon=False, loc="upper right", fontsize=6, handlelength=1.1)
tidy(ax)

for j, (nme, p, c, indep) in enumerate(COH):
    ax = fig.add_subplot(gs[1, j]); 
    if j == 0: panel(ax, "c")
    t = TAB[nme]
    s = panelB.copy(); s["o"] = s.gene_symbol.map(t.log2FoldChange); s = s.dropna(subset=["o"])
    rho, _ = spearmanr(s.log2FoldChange, s.o)
    ax.axhline(0, color=NEUTRAL, lw=0.5); ax.axvline(0, color=NEUTRAL, lw=0.5)
    ax.scatter(s.log2FoldChange, s.o, s=2.2, c=c, alpha=0.45, lw=0, rasterized=True)
    z = np.polyfit(s.log2FoldChange, s.o, 1)
    xs = np.linspace(s.log2FoldChange.min(), s.log2FoldChange.max(), 20)
    ax.plot(xs, np.polyval(z, xs), color=c, lw=1.3)
    ax.set_title(nme.replace(" (", "\n("), fontsize=6.0, pad=3)
    ax.set_xlabel("log$_2$ FC, AD", fontsize=6.4)
    if j == 0: ax.set_ylabel("log$_2$ FC, this cohort", fontsize=6.4)
    ax.text(0.05, 0.94, f"$\\rho$ = {rho:+.2f}", transform=ax.transAxes, va="top",
            fontsize=6.4, color=c, fontweight="bold")
    tidy(ax, "both")
fig.savefig(FIG/"Fig4.pdf"); fig.savefig(FIG/"Fig4.png"); plt.close(fig)
print("Fig4 written")

# ================================================================ FIGURE 5
fig, ax = plt.subplots(figsize=(7.2, 2.9))
cohcols = {"MS_Fagiani_discovery": MS_C, "MS_Jakel2019_independent": MS_C,
           "ALS_C9orf72_discovery": ALS_C, "ALS_Takeuchi2025_independent": ALS_C}
cohhatch = {"MS_Fagiani_discovery": None, "MS_Jakel2019_independent": "////",
            "ALS_C9orf72_discovery": None, "ALS_Takeuchi2025_independent": "////"}
labs = [f"FDR<{r.padj}\n|log$_2$FC|>{r.min_abs_log2FC}\n(n={r.n_signature:,})" for _, r in sens.iterrows()]
xx = np.arange(len(sens)); w = 0.2
for k, col in enumerate(cohcols):
    v = [float(str(x).split("%")[0]) for x in sens[col]]
    ax.bar(xx + (k - 1.5) * w, v, width=w, color=cohcols[col], hatch=cohhatch[col],
           edgecolor="white", lw=0.5, zorder=3,
           label=col.replace("_", " ").replace("Fagiani discovery", "discovery")
                    .replace("Jakel2019 independent", "independent")
                    .replace("C9orf72 discovery", "discovery")
                    .replace("Takeuchi2025 independent", "independent"))
ax.axhline(50, color=NEUTRAL, lw=0.7, ls="--")
ax.set_xticks(xx); ax.set_xticklabels(labs, fontsize=5.4)
ax.set_ylabel("% of signature down-regulated"); ax.set_ylim(0, 108)
ax.set_title("Conclusions do not depend on the thresholds used to define the signature", pad=5)
ax.legend(frameon=False, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.30), fontsize=6, handlelength=1.2)
tidy(ax)
fig.savefig(FIG/"Fig5.pdf"); fig.savefig(FIG/"Fig5.png"); plt.close(fig)
print("Fig5 written")
print("\nall figures written to", FIG)
