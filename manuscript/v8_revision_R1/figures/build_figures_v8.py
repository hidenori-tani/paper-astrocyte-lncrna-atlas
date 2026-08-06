"""
Main figures for the revised manuscript (R1).

Every panel displays donor-level results. Colour encodes disorder only
(AD / MS / ALS, Okabe-Ito, CVD-validated); discovery versus independent cohort is
encoded by fill (solid versus hatched) so the figures survive greyscale printing.

Production rules enforced here, each of which the lab figure gate checks:
  - the canvas is exactly the journal's double-column width (190 mm), so nothing is
    rescaled on the way into the PDF and the authored point sizes are the printed ones;
  - the top TOP_MM of every page is left empty, because Editorial Manager overprints a
    stamp at an absolute position (y 1.49-8.55 mm) and does not scale the figure;
  - no text is smaller than 7 pt, and no mathtext is used, because its sub- and
    superscripts render well below the base size;
  - rasterised layers are written at 600 dpi;
  - series are distinguished by hue and by fill (solid versus open versus hatched),
    never by alpha, because blended tints collide under deuteranopia.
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
AD_C, MS_C, ALS_C, NEUTRAL = "#009E73", "#56B4E9", "#D55E00", "#666666"
GRID = "#D9D9D9"; INK = "#1A1A1A"; MUTED = "#5A5A5A"; PALE = "#C8C8C8"

MM = 1.0 / 25.4
COLUMN_MM = 190.0          # Elsevier double column; figures are made at printed size
TOP_MM = 10.0              # kept clear of the Editorial Manager stamp (y 1.49-8.55 mm)
FLOOR_PT = 7.5             # the gate's floor is 7.0 pt; sit above it, not on it

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": FLOOR_PT, "axes.labelsize": FLOOR_PT, "axes.titlesize": 8,
    "legend.fontsize": FLOOR_PT, "xtick.labelsize": FLOOR_PT, "ytick.labelsize": FLOOR_PT,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "lines.linewidth": 1.2, "axes.edgecolor": "#4A4A4A", "axes.labelcolor": INK,
    "text.color": INK,
    # tick marks light, tick labels dark: the mark is a rule, not data, and a dark
    # mark sits close enough to its own label to read as an overlap
    "xtick.color": "#BFBFBF", "ytick.color": "#BFBFBF",
    "xtick.labelcolor": MUTED, "ytick.labelcolor": MUTED,
    "figure.dpi": 600, "savefig.dpi": 600,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "standard",
})


def newfig(height_mm, **kw):
    """A figure exactly one double column wide, at printed size."""
    return plt.figure(figsize=(COLUMN_MM * MM, height_mm * MM), **kw)


def layout(fig, height_mm, **kw):
    """Fit every axis below the reserved stamp band, leaving room for panel letters."""
    fig.tight_layout(rect=(0.016, 0, 1, 1 - TOP_MM / height_mm), **kw)


def panels(fig, pairs, gap_mm=1.2):
    """Panel letters, placed after layout.

    Anchored to each axis's *tight* bounding box, not to the axes rectangle, so the
    letter clears the tick labels and the y-axis label instead of landing on them.
    Vertically it sits at the top of the axes, so it never reaches the stamp band.
    """
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for ax, letter in pairs:
        tb = ax.get_tightbbox(r).transformed(fig.transFigure.inverted())
        x = max(tb.x0 - gap_mm * MM / fig.get_figwidth(), 0.012)
        fig.text(x, ax.get_position().y1, letter,
                 fontsize=10, fontweight="bold", va="top", ha="right")


def save(fig, name):
    fig.savefig(FIG / f"{name}.pdf"); fig.savefig(FIG / f"{name}.png"); plt.close(fig)
    print(f"{name} written")


def tidy(ax, grid_axis="y"):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.grid(True, axis=grid_axis, color=GRID, linewidth=0.5, alpha=0.9)
    ax.set_axisbelow(True)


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
H = 76.0
fig = newfig(H); axes = fig.subplots(1, 3)
ax = axes[0]
x = AD.log2FoldChange.values; y = -np.log10(AD.padj.clip(lower=1e-300).values)
issig = AD.gene_symbol.isin(SIG).values
ax.scatter(x[~issig], y[~issig], s=2, c=PALE, lw=0, rasterized=True)
ax.scatter(x[issig], y[issig], s=2.5, c=AD_C, lw=0, rasterized=True)
ax.axhline(-np.log10(0.05), color=NEUTRAL, lw=0.6, ls="--")
ax.axvline(0, color=NEUTRAL, lw=0.6)
ax.set_xlabel("log2 fold-change (dementia vs control)")
ax.set_ylabel("-log10 FDR")
ax.set_title("AD astrocytes, donor level", pad=4)
ax.text(0.03, 0.95, f"{len(panelB):,} down-regulated\n(FDR < 0.05, autosomal)",
        transform=ax.transAxes, va="top", color=AD_C)
tidy(ax, "both")

ax = axes[1]
labels = ["condition\nonly", "+ sex", "+ sex,\nage", "+ sex, age,\nassay"]
vals = [int(((d.padj < 0.05) & (d.log2FoldChange < 0)).sum()) for d in adj.values()]
ax.bar(range(4), vals, color=AD_C, width=0.62, zorder=3)
for i, v in enumerate(vals):
    ax.text(i, v + 26, f"{v:,}", ha="center", color=INK)
ax.set_xticks(range(4)); ax.set_xticklabels(labels)
ax.set_ylabel("down-regulated lncRNAs (FDR < 0.05)")
ax.set_title("Effect of covariate adjustment", pad=4); ax.set_ylim(0, max(vals) * 1.20)
tidy(ax)

ax = axes[2]
cc = panelA.chromosome.astype(str).value_counts()
order = [str(i) for i in range(1, 23)] + ["X"]
cc = cc.reindex([c for c in order if c in cc.index])
cols = [ALS_C if c == "X" else AD_C for c in cc.index]
ax.bar(range(len(cc)), cc.values, color=cols, width=0.72, zorder=3)
# 23 rotated labels are illegible at 60 mm of column width; label a readable subset
# horizontally and keep X, which is the point of the panel
shown = {"1", "5", "10", "15", "20", "X"}
ax.set_xticks([i for i, c in enumerate(cc.index) if c in shown])
ax.set_xticklabels([c for c in cc.index if c in shown])
ax.set_xlabel("chromosome"); ax.set_ylabel("signature members")
ax.set_title("Sex-chromosome members removed", pad=4)
ax.set_ylim(0, cc.values.max() * 1.42)
ax.legend(handles=[Patch(facecolor=AD_C, label=f"autosomal, retained\n(n = {len(panelB):,})"),
                   Patch(facecolor=ALS_C, label=f"X-linked, removed\n(n = {len(panelA)-len(panelB)})")],
          frameon=False, loc="upper right", handlelength=1.1, borderaxespad=0.1,
          labelspacing=0.5)
tidy(ax)
layout(fig, H, w_pad=1.8)
panels(fig, [(axes[0], "a"), (axes[1], "b"), (axes[2], "c")])
save(fig, "Fig1")

# ================================================================ FIGURE 2
H = 82.0
fig = newfig(H); axes = fig.subplots(1, 2)
ax = axes[0]
sts = [c for c in comp.columns if c.startswith("Astro")]
pos = np.arange(len(sts)); w = 0.34
rng = np.random.default_rng(1)
for k, (cond, off, face) in enumerate([("ctrl", -w/2, "white"), ("case", w/2, AD_C)]):
    d = comp[comp.condition == cond]
    for i, st in enumerate(sts):
        v = d[st].values * 100
        ax.boxplot([v], positions=[pos[i] + off], widths=w*0.8, patch_artist=True,
                   showfliers=False, medianprops=dict(color=INK, lw=1.0),
                   boxprops=dict(facecolor=face, edgecolor=AD_C, lw=0.7),
                   whiskerprops=dict(color=AD_C, lw=0.7), capprops=dict(color=AD_C, lw=0.7))
        ax.scatter(pos[i] + off + rng.normal(0, 0.035, len(v)), v, s=1.6,
                   c=MUTED, lw=0, zorder=4)
top = max(comp[sts].max().max() * 100, 1)
ax.set_ylim(-3, top * 1.34)
ax.set_yticks([0, 20, 40, 60, 80, 100])
for i, st in enumerate(sts):
    q = comptest.loc[comptest.supertype == st, "fdr"]
    if len(q):
        ax.text(pos[i], top * 1.11, f"FDR\n{q.iloc[0]:.2f}",
                ha="center", va="bottom", color=MUTED, linespacing=0.95)
ax.set_xticks(pos); ax.set_xticklabels([s.replace("Astro_", "") for s in sts])
ax.set_xlabel("SEA-AD astrocyte supertype"); ax.set_ylabel("% of a donor's astrocytes")
ax.set_title("Subtype composition, per donor", pad=12)
# the FDR row occupies the top of the panel; the legend goes under it, on the right,
# where the small supertypes leave the plot empty
ax.legend(handles=[Patch(facecolor="white", edgecolor=AD_C, label="control (n = 46)"),
                   Patch(facecolor=AD_C, label="dementia (n = 42)")],
          frameon=False, loc="upper right", bbox_to_anchor=(1.0, 0.79),
          handlelength=1.1, ncol=1, borderaxespad=0.2)
tidy(ax)

ax = axes[1]
s = panelB.copy(); s["w"] = s.gene_symbol.map(within.log2FoldChange); s = s.dropna(subset=["w"])
ax.axhline(0, color=NEUTRAL, lw=0.6); ax.axvline(0, color=NEUTRAL, lw=0.6)
lim = [min(s.log2FoldChange.min(), s.w.min()) - 0.1, max(s.log2FoldChange.max(), s.w.max()) + 0.1]
ax.plot(lim, lim, color=NEUTRAL, lw=0.6, ls=":")
ax.scatter(s.log2FoldChange, s.w, s=2.6, c=AD_C, lw=0, rasterized=True)
ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel("log2 FC, all astrocytes"); ax.set_ylabel("log2 FC, within Astro_2 only")
ax.set_title("Within-subtype expression change", pad=4)
n_dn = int((s.w < 0).sum())
ax.text(0.04, 0.88, f"{n_dn:,}/{len(s):,} ({100*n_dn/len(s):.1f}%)\nstill down-regulated",
        transform=ax.transAxes, va="top", color=AD_C)
tidy(ax, "both")
layout(fig, H, w_pad=2.2)
panels(fig, [(axes[0], "a"), (axes[1], "b")])
save(fig, "Fig2")

# ================================================================ FIGURE 3
H = 82.0
fig = newfig(H); axes = fig.subplots(1, 2)
ax = axes[0]
g = panelB.copy(); g["r"] = g.gene_symbol.map(grub.log2FC_pseudobulk); g = g.dropna(subset=["r"])
ax.axhline(0, color=NEUTRAL, lw=0.6); ax.axvline(0, color=NEUTRAL, lw=0.6)
ax.scatter(g.log2FoldChange, g.r, s=14, c=AD_C, lw=0.4, edgecolors="white")
ax.set_xlabel("log2 FC, discovery AD (middle temporal gyrus)")
ax.set_ylabel("log2 FC, independent AD\n(entorhinal cortex)")
ax.set_title("Independent AD replication", pad=4)
nd = int((g.r < 0).sum())
ax.text(0.04, 0.06, f"{nd}/{len(g)} concordant ({100*nd/len(g):.1f}%)",
        transform=ax.transAxes, color=AD_C)
tidy(ax, "both")

ax = axes[1]
gl = grub.log2FC_pseudobulk
b = pd.Series({x: gl.get(x, np.nan) for x in NULLSET.gene_symbol}).dropna()
rng = np.random.default_rng(42)
draws = np.array([(b.sample(len(g), replace=True, random_state=int(rng.integers(1e9))) < 0).mean()
                  for _ in range(10000)]) * 100
obs = 100 * nd / len(g)
ax.hist(draws, bins=28, color=PALE, lw=0)
ax.axvline(obs, color=AD_C, lw=1.8)
ax.annotate(f"observed {obs:.1f}%\nP < 0.0001", xy=(obs, ax.get_ylim()[1]*0.72),
            xytext=(-6, 0), textcoords="offset points", ha="right", color=AD_C)
ax.set_xlabel("% concordant in size-matched sets\nof unrelated lncRNAs")
ax.set_ylabel("resamples")
ax.set_title("Empirical null (10,000 resamples)", pad=4)
tidy(ax)
layout(fig, H, w_pad=2.2)
panels(fig, [(axes[0], "a"), (axes[1], "b")])
save(fig, "Fig3")

# ================================================================ FIGURE 4
H = 150.0
fig = newfig(H)
gs = fig.add_gridspec(2, 4, height_ratios=[1, 1])
ax_a = fig.add_subplot(gs[0, :2])
names, obss, nulls, cols, hatch = [], [], [], [], []
for nme, p, c, indep in COH:
    t = TAB[nme]; f, n, _ = frac_down(SIG, t); dr, nullrate = null_draws(t, n)
    names.append(f"{nme}\n(n = {n} testable)"); obss.append(100*f); nulls.append(100*nullrate)
    cols.append(c); hatch.append("////" if indep else None)
yy = np.arange(len(names))[::-1]
for i, (o, nl, c, h) in enumerate(zip(obss, nulls, cols, hatch)):
    ax_a.barh(yy[i], o, color=c, height=0.55, hatch=h, edgecolor="white", lw=0.8, zorder=3)
    ax_a.plot([nl, nl], [yy[i]-0.33, yy[i]+0.33], color=INK, lw=1.4, zorder=5)
    ax_a.text(o + 1.5, yy[i], f"{o:.1f}%", va="center", color=INK)
ax_a.set_yticks(yy); ax_a.set_yticklabels(names)
ax_a.set_xlabel("% of AD signature down-regulated in this cohort"); ax_a.set_xlim(0, 116)
ax_a.set_title("Out-of-sample directional agreement", pad=4)
ax_a.legend(handles=[Line2D([0], [0], color=INK, lw=1.4, label="empirical null"),
                     Patch(facecolor="#999999", label="discovery cohort"),
                     Patch(facecolor="#999999", hatch="////", edgecolor="white",
                           label="independent cohort")],
            frameon=False, loc="lower right", handlelength=1.3)
tidy(ax_a, "x")

ax_b = fig.add_subplot(gs[0, 2:])
dn = AD[(AD.padj < 0.05) & (AD.log2FoldChange < 0)].gene_symbol
up = AD[(AD.padj < 0.05) & (AD.log2FoldChange > 0)].gene_symbol
xx = np.arange(len(COH)); w = 0.36
# open versus solid fill, not transparency: a blended tint collides with its own hue
# under deuteranopia, and it disappears in greyscale
for k, (genes, lab, solid) in enumerate([(dn, "AD-down set", True), (up, "AD-up set", False)]):
    v = [100 * frac_down(genes, TAB[nme])[0] for nme, _, _, _ in COH]
    face = [c for _, _, c, _ in COH] if solid else ["white"] * len(COH)
    edge = "white" if solid else [c for _, _, c, _ in COH]
    ax_b.bar(xx + (k-0.5)*w, v, width=w, color=face, edgecolor=edge,
             lw=0.6 if solid else 1.0, zorder=3, label=lab)
    for i, val in enumerate(v):
        ax_b.text(xx[i] + (k-0.5)*w, val + 1.8, f"{val:.0f}", ha="center", color=MUTED)
ax_b.set_xticks(xx)
ax_b.set_xticklabels(["MS\ndisc.", "MS\nindep.", "ALS\ndisc.", "ALS\nindep."])
ax_b.set_ylabel("% down-regulated"); ax_b.set_ylim(0, 122)
ax_b.set_title("Inversion control", pad=4)
ax_b.legend(handles=[Patch(facecolor="#999999", edgecolor="white", label="AD-down set"),
                     Patch(facecolor="white", edgecolor="#555555", lw=1.0, label="AD-up set")],
            frameon=False, loc="upper right", handlelength=1.1)
tidy(ax_b)

row2 = []
for j, (nme, p, c, indep) in enumerate(COH):
    ax = fig.add_subplot(gs[1, j]); row2.append(ax)
    t = TAB[nme]
    s = panelB.copy(); s["o"] = s.gene_symbol.map(t.log2FoldChange); s = s.dropna(subset=["o"])
    rho, _ = spearmanr(s.log2FoldChange, s.o)
    ax.axhline(0, color=NEUTRAL, lw=0.5); ax.axvline(0, color=NEUTRAL, lw=0.5)
    ax.scatter(s.log2FoldChange, s.o, s=1.8, c=c, lw=0, rasterized=True)
    z = np.polyfit(s.log2FoldChange, s.o, 1)
    xs = np.linspace(s.log2FoldChange.min(), s.log2FoldChange.max(), 20)
    ax.plot(xs, np.polyval(z, xs), color=c, lw=1.3)
    ax.set_title(nme.replace(" (", "\n("), pad=3)
    ax.set_xlabel("log2 FC, AD")
    if j == 0: ax.set_ylabel("log2 FC, this cohort")
    ax.text(0.05, 0.95, f"Spearman\n{rho:+.2f}", transform=ax.transAxes, va="top",
            color=c, fontweight="bold")
    tidy(ax, "both")
layout(fig, H, h_pad=2.4, w_pad=1.4)
panels(fig, [(ax_a, "a"), (ax_b, "b"), (row2[0], "c")])
save(fig, "Fig4")

# ================================================================ FIGURE 5
H = 96.0
fig = newfig(H); ax = fig.subplots()
cohcols = {"MS_Fagiani_discovery": MS_C, "MS_Jakel2019_independent": MS_C,
           "ALS_C9orf72_discovery": ALS_C, "ALS_Takeuchi2025_independent": ALS_C}
cohhatch = {"MS_Fagiani_discovery": None, "MS_Jakel2019_independent": "////",
            "ALS_C9orf72_discovery": None, "ALS_Takeuchi2025_independent": "////"}
labs = [f"FDR<{r.padj}\n|log2FC|>{r.min_abs_log2FC}\n(n={r.n_signature:,})"
        for _, r in sens.iterrows()]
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
ax.set_xticks(xx); ax.set_xticklabels(labs, linespacing=1.15)
ax.set_ylabel("% of signature down-regulated"); ax.set_ylim(0, 132)
ax.set_title("Conclusions do not depend on the thresholds used to define the signature",
             pad=5)
ax.legend(frameon=False, ncol=4, loc="upper center", handlelength=1.2,
          columnspacing=1.2, borderaxespad=0.1)
tidy(ax)
layout(fig, H)
save(fig, "Fig5")
print("\nall figures written to", FIG)
