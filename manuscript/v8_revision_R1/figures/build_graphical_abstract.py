"""
Graphical abstract for the revised manuscript (R1).

The graphical abstract submitted with the original version summarised the three claims
that this revision withdraws (the 25-lncRNA "pan-neuroinflammation core", its split into
a disease-associated and a globally suppressed class, and host-gene enrichment), and its
conclusion line asserted a shared signature across all four disorders. That is the
opposite of what the revised paper reports, so it is rebuilt here from the same result
files that produce the main figures.

Output: ./Graphical_Abstract.pdf / .png   (225 x 90 mm, top 10 mm clear of the EM stamp)
"""
from pathlib import Path
import json
import numpy as np, pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch, FancyBboxPatch
from matplotlib.lines import Line2D

FIG = Path("manuscript/v8_revision_R1/figures")
R = Path("results")
AD_C, MS_C, ALS_C, NEUTRAL = "#009E73", "#56B4E9", "#D55E00", "#666666"
GRID = "#D9D9D9"; INK = "#1A1A1A"; MUTED = "#5A5A5A"

MM = 1.0 / 25.4
W_MM, H_MM = 130.0, 52.0     # the journal asks that it be "readable at a size of 5 x 13 cm";
                             # 130 x 52 mm keeps the required 1328:531 ratio and is that size,
                             # so the authored point sizes are the sizes the reader sees
TOP_MM = 9.2                 # kept clear of the Editorial Manager stamp (y 1.49-8.55 mm)
FLOOR_PT = 7.5

mpl.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": FLOOR_PT, "axes.labelsize": FLOOR_PT, "axes.titlesize": 9,
    "legend.fontsize": FLOOR_PT, "xtick.labelsize": FLOOR_PT, "ytick.labelsize": FLOOR_PT,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "axes.edgecolor": "#4A4A4A", "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": "#BFBFBF", "ytick.color": "#BFBFBF",
    "xtick.labelcolor": MUTED, "ytick.labelcolor": MUTED,
    "figure.dpi": 600, "savefig.dpi": 600,
    "pdf.fonttype": 42, "ps.fonttype": 42, "savefig.bbox": "standard",
})

# ---------------------------------------------------------------- numbers
head = json.loads((R / "M10_replicated_core/panel_headline_numbers.json").read_text())["panelB_autosomal"]
panelB = pd.read_csv(R / "M10_replicated_core/AD_signature_panelB_autosomal.csv")
SIG = set(panelB.gene_symbol)

COH = [("AD, independent", None, AD_C, True, "replicates"),
       ("MS, discovery", R/"M1/MS_demye_vs_ctrl_pseudobulk_DE.csv", MS_C, False, "concordant"),
       ("MS, independent",
        R/"M8_validation/MS_Jakel2019_astrocyte_lncRNA_pseudobulk_DE.csv", MS_C, True, "inconclusive"),
       ("ALS, discovery", R/"M1/ALS_vs_normal_pseudobulk_DE.csv", ALS_C, False, "inverted"),
       ("ALS, independent",
        R/"M8_validation/ALS_Takeuchi2025_astrocyte_lncRNA_pseudobulk_DE.csv", ALS_C, True, "inverted")]

rows = []
for name, path, colour, indep, verdict in COH:
    if path is None:                        # the AD replication is reported in its own file
        rows.append((name, head["grubman_down_pct"], head["grubman_null_pct"],
                     head["grubman_testable"], colour, indep, verdict))
        continue
    t = pd.read_csv(path).drop_duplicates("gene_symbol").set_index("gene_symbol")
    s = pd.Series({g: t.log2FoldChange.get(g, np.nan) for g in SIG}).dropna()
    rows.append((name, 100 * (s < 0).mean(), None, len(s), colour, indep, verdict))

# ---------------------------------------------------------------- draw
fig = plt.figure(figsize=(W_MM * MM, H_MM * MM))
top = 1 - TOP_MM / H_MM
BOTTOM = 0.30                      # room for the tick labels and the conclusion line

fig.text(0.018, top,
         f"An astrocyte lncRNA signature defined in Alzheimer's disease\n"
         f"({head['n']:,} lncRNAs, 88 donors), then tested out of sample everywhere else",
         fontsize=8.5, va="top", color=INK, linespacing=1.35)

axr = fig.add_axes([0.28, BOTTOM, 0.70, top - 0.235 - BOTTOM])
yy = np.arange(len(rows))[::-1]
for i, (name, pct, nullpct, n, colour, indep, verdict) in enumerate(rows):
    axr.barh(yy[i], pct, color=colour, height=0.60,
             hatch="////" if indep else None, edgecolor="white", lw=0.8, zorder=3)
    axr.text(pct + 2.5, yy[i], f"{pct:.0f}%  {verdict}", va="center", color=INK)
axr.set_yticks(yy); axr.set_yticklabels([r[0] for r in rows])
axr.set_ylim(-0.65, len(rows) - 0.35)
axr.set_xlim(0, 168); axr.set_xticks([0, 50, 100])
for sp in ("top", "right"): axr.spines[sp].set_visible(False)
axr.grid(True, axis="x", color=GRID, linewidth=0.5)
axr.set_axisbelow(True)
axr.legend(handles=[Patch(facecolor="#999999", label="discovery"),
                    Patch(facecolor="#999999", hatch="////", edgecolor="white",
                          label="independent")],
           frameon=False, loc="lower right", handlelength=1.1, borderaxespad=0.0,
           labelspacing=0.25)

fig.text(0.018, 0.05,
         "Disorder-specific, not pan-neuroinflammatory: the signature that replicates\n"
         "in Alzheimer's disease is inverted in amyotrophic lateral sclerosis.",
         fontsize=8.5, color=INK, va="bottom", linespacing=1.35)

for ext in ("pdf", "png"):
    fig.savefig(FIG / f"Graphical_Abstract.{ext}")
plt.close(fig)
print(f"Graphical_Abstract written ({W_MM:.0f} x {H_MM:.0f} mm)")
for name, pct, nullpct, n, _, indep, verdict in rows:
    print(f"  {name:<34} {pct:5.1f}%  n={n:<5} {verdict}")
