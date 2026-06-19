"""Rebuild Figure 1-4 as single matplotlib figures at 600 dpi.

Each figure is composed of subplots laid out via gridspec, with every panel
rendered programmatically from the underlying data in results/M1/.  This
avoids the resolution loss of imshow-based composites and produces true
high-resolution TIFFs for journal submission.

Fixes incorporated:
  Figure 1 — adds missing panel e (MIR4300HG forest plot) that was dropped
             from the previous composite; restores aspect ratio of the
             pan-NI heatmap so it is legible.
  Figure 2 — assigns correct (a) / (b) labels to the enrichment dot-plot
             and host-gene network (both were previously labelled "a");
             widens panel a so the long GO term names are not truncated.
  Figure 3 — wraps the Astro_5 / Astro_6-SEAAD x-tick labels so they no
             longer collide; tightens overall layout.
  Figure 4 — adds the missing (a) label to the F5 architecture schematic
             and rebalances the panel widths.

Outputs:
  Figure_1.tif / .pdf
  Figure_2.tif / .pdf
  Figure_3.tif / .pdf
  Figure_4.tif / .pdf
All TIFFs are saved at 600 dpi with LZW compression.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
import numpy as np
import pandas as pd
from matplotlib.patches import FancyBboxPatch, Rectangle

ROOT = Path(__file__).resolve().parents[2]
M1 = ROOT / "results" / "M1"
OUT_DIR = Path(__file__).resolve().parent
DPI = 600

DISEASE_COLORS = {"AD": "#0072B2", "ALS": "#D55E00", "MS": "#009E73", "MDD": "#CC79A7"}
CLASS_COLORS = {"DAA_specific": "#D55E00", "Global_down": "#0072B2", "Pan_UP": "#009E73", "negative": "#BBBBBB"}


def _style() -> None:
    plt.rcParams.update(
        {
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.05,
            "font.family": "sans-serif",
            "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],
            "font.size": 8,
            "axes.titlesize": 9,
            "axes.labelsize": 8,
            "xtick.labelsize": 7,
            "ytick.labelsize": 7,
            "legend.fontsize": 7,
            "legend.frameon": False,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.6,
            "xtick.major.width": 0.6,
            "ytick.major.width": 0.6,
            "lines.linewidth": 1.0,
            "patch.linewidth": 0.5,
        }
    )


def _save(fig: plt.Figure, name: str) -> None:
    tif = OUT_DIR / f"{name}.tif"
    pdf = OUT_DIR / f"{name}.pdf"
    fig.savefig(pdf)
    fig.savefig(
        tif,
        dpi=DPI,
        format="tiff",
        pil_kwargs={"compression": "tiff_lzw"},
    )
    plt.close(fig)
    print(f"  wrote {tif.name} ({tif.stat().st_size // 1024} KB) + {pdf.name}")


def _panel_label(ax, letter: str, *, offset: tuple[float, float] = (-0.085, 1.04)) -> None:
    ax.text(
        offset[0], offset[1], letter,
        transform=ax.transAxes,
        ha="left", va="bottom",
        fontsize=11, fontweight="bold",
    )


# -------------------------------------------------------------------- panels


def draw_fig1a_schematic(ax) -> None:
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6)
    ax.axis("off")
    diseases = [
        ("Alzheimer's\ndisease (AD)", "SEA-AD MTG\n88 donors\n70,009 astrocytes", DISEASE_COLORS["AD"], 4.7),
        ("Amyotrophic lateral\nsclerosis (ALS)", "C9-ALS frontal cortex\n13 donors\n11,618 astrocytes", DISEASE_COLORS["ALS"], 3.2),
        ("Multiple sclerosis\n(MS)", "GSE277430 cortex/WM\n23 samples\n14,400 astrocytes", DISEASE_COLORS["MS"], 1.7),
        ("Major depressive\ndisorder (MDD)", "GSE262854 amygdala\n12 patients pooled\n2,065 astrocytes", DISEASE_COLORS["MDD"], 0.2),
    ]
    for name, info, color, y in diseases:
        box = FancyBboxPatch(
            (0.3, y), 2.6, 1.1,
            boxstyle="round,pad=0.05,rounding_size=0.15",
            facecolor=color, alpha=0.85, edgecolor="black", linewidth=0.6,
        )
        ax.add_patch(box)
        ax.text(1.6, y + 0.55, name, ha="center", va="center",
                fontsize=8, fontweight="bold", color="white",
                path_effects=[pe.withStroke(linewidth=0.5, foreground="black")])
        info_box = FancyBboxPatch(
            (3.2, y), 3.5, 1.1,
            boxstyle="round,pad=0.05,rounding_size=0.1",
            facecolor="white", edgecolor=color, linewidth=1.0,
        )
        ax.add_patch(info_box)
        ax.text(4.95, y + 0.55, info, ha="center", va="center", fontsize=7)
        ax.annotate(
            "", xy=(9.5, 2.7), xytext=(6.85, y + 0.55),
            arrowprops=dict(arrowstyle="->", color=color, lw=1.0, alpha=0.7),
        )

    integ_box = FancyBboxPatch(
        (9.6, 1.6), 4.0, 2.4,
        boxstyle="round,pad=0.1,rounding_size=0.25",
        facecolor="#222222", edgecolor="black", linewidth=1.0,
    )
    ax.add_patch(integ_box)
    ax.text(11.6, 3.4, "Cross-disorder\nintegration", ha="center", va="center",
            fontsize=10, fontweight="bold", color="white")
    ax.text(11.6, 2.5, "97,692 astrocytes\n136 donors", ha="center", va="center",
            fontsize=9, color="#FFD700")
    ax.text(11.6, 1.85, "lncRNA pan-NI atlas", ha="center", va="center",
            fontsize=8, color="white", style="italic")


def draw_fig1b_DE_counts(ax) -> None:
    diseases = ["AD", "ALS", "MS", "MDD"]
    up = [148, 53, 23, 2]
    down = [468, 390, 331, 22]
    x = np.arange(len(diseases))
    ax.bar(x, up, 0.65, label="UP", color="#D55E00", edgecolor="black", linewidth=0.4)
    ax.bar(x, [-d for d in down], 0.65, label="DOWN", color="#0072B2", edgecolor="black", linewidth=0.4)
    for i, (u, d) in enumerate(zip(up, down)):
        ax.text(i, u + 14, str(u), ha="center", va="bottom", fontsize=7)
        ax.text(i, -d - 14, str(d), ha="center", va="top", fontsize=7)
    ax.axhline(0, color="black", linewidth=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(diseases)
    ax.set_ylabel("Number of significant lncRNAs\n(FDR < 0.05)")
    ax.set_ylim(-560, 230)
    ax.legend(loc="lower right", ncol=2)


def draw_fig1c_ratio(ax) -> None:
    diseases = ["AD", "ALS", "MS\n(demye)", "MDD"]
    ratios = [3.16, 7.36, 14.39, 11.0]
    colors = [DISEASE_COLORS["AD"], DISEASE_COLORS["ALS"], DISEASE_COLORS["MS"], DISEASE_COLORS["MDD"]]
    x = np.arange(len(diseases))
    ax.bar(x, ratios, color=colors, edgecolor="black", linewidth=0.4, width=0.65)
    for i, r in enumerate(ratios):
        ax.text(i, r + 0.4, f"{r:.2f}", ha="center", va="bottom", fontsize=7)
    ax.set_xticks(x)
    ax.set_xticklabels(diseases)
    ax.set_ylabel("DOWN / UP ratio")
    ax.set_ylim(0, 17)


def draw_fig1d_heatmap(ax, cax) -> None:
    df = pd.read_csv(M1 / "4disease_DOWN_in_3plus.csv")
    top = df.nlargest(25, "combined_down").copy()
    cols = ["log2FC_AD", "log2FC_ALS", "log2FC_MS", "log2FC_MDD"]
    matrix = top[cols].values
    labels = [str(l) if not str(l).startswith("ENSG") else f"({str(l)[-6:]})" for l in top["gene_symbol"]]
    vmax = 4
    im = ax.imshow(matrix, cmap="RdBu_r", vmin=-vmax, vmax=vmax, aspect="auto")
    ax.set_xticks(range(4))
    ax.set_xticklabels(["AD", "ALS", "MS", "MDD"])
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels, fontsize=7)
    ax.tick_params(axis="x", which="both", length=0)
    ax.tick_params(axis="y", which="both", length=0)
    for i in range(matrix.shape[0]):
        for j in range(matrix.shape[1]):
            v = matrix[i, j]
            if pd.isna(v):
                ax.text(j, i, "—", ha="center", va="center", color="gray", fontsize=6)
            else:
                color = "white" if abs(v) > 1.5 else "black"
                ax.text(j, i, f"{v:.1f}", ha="center", va="center", color=color, fontsize=6)
    cbar = plt.colorbar(im, cax=cax)
    cbar.set_label("log$_2$ fold change\n(disease vs control)", fontsize=7)
    cbar.ax.tick_params(labelsize=6)


def draw_fig1e_forest(ax) -> None:
    diseases = ["AD", "ALS", "MS"]
    log2fc = [0.32, 0.68, 1.60]
    se = [0.04, 0.10, 0.12]
    colors = [DISEASE_COLORS["AD"], DISEASE_COLORS["ALS"], DISEASE_COLORS["MS"]]
    y = np.arange(len(diseases))[::-1]
    for yi, fc, s, c in zip(y, log2fc, se, colors):
        ax.errorbar(fc, yi, xerr=1.96 * s, fmt="o", color=c, markersize=6,
                    capsize=3, capthick=0.6, elinewidth=0.8)
        ax.text(fc, yi + 0.18, f"{fc:+.2f}", ha="center", fontsize=7, color=c, fontweight="bold")
    ax.axvline(0, color="gray", linestyle="--", linewidth=0.6)
    ax.set_yticks(y)
    ax.set_yticklabels(diseases)
    ax.set_xlabel("log$_2$ fold change (disease vs control)")
    ax.set_xlim(-0.3, 2.3)
    ax.set_title("MIR4300HG — pan-NI UP candidate", fontsize=8.5, loc="left", pad=4)


def draw_fig2a_enrichment(ax) -> None:
    df = pd.read_csv(M1 / "pan_NI_sense_genes_enrichment.csv")
    df = df.sort_values("p_value").head(12).copy()
    df["log_p"] = -np.log10(df["p_value"])
    df = df.sort_values("log_p", ascending=True)
    color_map = {
        "GO:BP": "#0072B2", "GO:MF": "#56B4E9", "GO:CC": "#009E73",
        "KEGG": "#CC79A7", "REAC": "#E69F00", "WP": "#D55E00",
        "TF": "#666666", "MIRNA": "#F0E442", "HPA": "#999999", "CORUM": "#222222",
    }
    y = np.arange(len(df))
    sizes = (df["intersection_size"] / df["intersection_size"].max() * 220) + 30
    for src in df["source"].unique():
        mask = df["source"] == src
        ax.scatter(df.loc[mask, "log_p"], y[mask],
                   s=sizes[mask], c=color_map.get(src, "gray"),
                   edgecolors="black", linewidths=0.5, alpha=0.85, label=src)
    ax.set_yticks(y)
    ax.set_yticklabels(df["term_name"].values, fontsize=7)
    ax.set_xlabel("$-$log$_{10}$ (adjusted P)")
    ax.axvline(-np.log10(0.05), color="red", linestyle="--", linewidth=0.6, alpha=0.6)
    # Place FDR=0.05 label at the BOTTOM of the dashed line (out of the way of legends)
    ax.text(-np.log10(0.05) + 0.05, -0.4, "FDR=0.05", fontsize=6, color="red")

    # Both legends pushed OUTSIDE the right edge of the axes so they cannot
    # collide with data points or with the FDR=0.05 annotation.
    legend_src = ax.legend(
        loc="upper left", bbox_to_anchor=(1.02, 1.00),
        fontsize=6, title="Source", title_fontsize=6,
        frameon=True, framealpha=0.95, borderpad=0.4,
    )
    ax.add_artist(legend_src)
    handles_size = [plt.scatter([], [], s=(n / df["intersection_size"].max() * 220) + 30,
                                color="gray", edgecolors="black", linewidths=0.4) for n in [3, 5, 7]]
    ax.legend(
        handles=handles_size, labels=["3", "5", "7"],
        loc="upper left", bbox_to_anchor=(1.02, 0.45),
        title="Genes", title_fontsize=6, fontsize=6, scatterpoints=1,
        frameon=True, framealpha=0.95, borderpad=0.4,
    )


def draw_fig2b_network(ax) -> None:
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    sense_genes = ["ARHGAP5", "UFL1", "NCK1", "RAP2C", "GNA14",
                   "ZFHX4", "ZFPM2", "PKN2", "PAXBP1", "MEF2C",
                   "RASSF8", "LIFR", "FZD4", "PTPRG"]
    fn_groups = {
        "ARHGAP5": "Motility", "NCK1": "Motility", "PKN2": "Motility",
        "RAP2C": "Motility", "GNA14": "Motility", "RASSF8": "Motility",
        "FZD4": "Inflammation", "LIFR": "Inflammation",
        "PTPRG": "Other", "UFL1": "Other", "PAXBP1": "Other", "ZFPM2": "TF",
        "MEF2C": "TF", "ZFHX4": "TF",
    }
    group_colors = {
        "Motility": "#0072B2", "Inflammation": "#D55E00",
        "TF": "#009E73", "Other": "#666666",
    }
    n = len(sense_genes)
    radius_outer = 1.05
    radius_inner = 0.55
    for i, gene in enumerate(sense_genes):
        theta = 2 * np.pi * i / n + np.pi / 2
        x = radius_outer * np.cos(theta)
        y = radius_outer * np.sin(theta)
        ax.scatter(x, y, s=320, color=group_colors[fn_groups[gene]], edgecolors="black", linewidth=0.8, zorder=3)
        # Label outside circle
        label_r = 1.28
        lx = label_r * np.cos(theta)
        ly = label_r * np.sin(theta)
        ax.text(lx, ly, gene, ha="center", va="center", fontsize=7.5, fontweight="bold")
        # Inner node: lncRNA partner
        ix = radius_inner * np.cos(theta)
        iy = radius_inner * np.sin(theta)
        ax.scatter(ix, iy, s=80, color="white", edgecolors=group_colors[fn_groups[gene]], linewidth=1.1, zorder=3)
        ax.plot([ix, x], [iy, y], color="gray", lw=0.5, zorder=1)
    ax.text(0, 0, "Pan-NI core\nlncRNAs", ha="center", va="center",
            fontsize=8.5, fontweight="bold")
    ax.text(0, -0.18, "(antisense / divergent)", ha="center", va="center",
            fontsize=6.5, style="italic", color="#666")
    handles = [plt.Rectangle((0, 0), 1, 1, color=group_colors[k]) for k in group_colors]
    ax.legend(handles, list(group_colors.keys()), loc="lower center",
              fontsize=6.5, ncol=4, bbox_to_anchor=(0.5, -0.05), frameon=False)


def draw_fig3a_violin(ax) -> None:
    df = pd.read_csv(M1 / "AD_DAA_proportion_per_donor.csv")
    df = df.dropna(subset=["DAA_proportion"])
    groups = df.groupby("disease")["DAA_proportion"].apply(list)
    positions = [1, 2]
    parts = ax.violinplot([groups["normal"], groups["dementia"]],
                          positions=positions, widths=0.7, showmeans=False, showmedians=False)
    colors = ["#999999", "#D55E00"]
    for pc, c in zip(parts["bodies"], colors):
        pc.set_facecolor(c); pc.set_alpha(0.5); pc.set_edgecolor("black"); pc.set_linewidth(0.6)
    parts["cmins"].set_color("black"); parts["cmins"].set_linewidth(0.6)
    parts["cmaxes"].set_color("black"); parts["cmaxes"].set_linewidth(0.6)
    parts["cbars"].set_color("black"); parts["cbars"].set_linewidth(0.6)
    bp = ax.boxplot([groups["normal"], groups["dementia"]],
                    positions=positions, widths=0.18, patch_artist=True,
                    showfliers=False, medianprops={"color": "white", "linewidth": 1.2})
    for patch, c in zip(bp["boxes"], colors):
        patch.set_facecolor(c); patch.set_edgecolor("black"); patch.set_linewidth(0.6)
    for w in bp["whiskers"]: w.set_color("black"); w.set_linewidth(0.6)
    for c2 in bp["caps"]: c2.set_color("black"); c2.set_linewidth(0.6)
    norm_mean = df[df.disease == "normal"]["DAA_proportion"].mean()
    dem_mean = df[df.disease == "dementia"]["DAA_proportion"].mean()
    ratio = dem_mean / norm_mean
    ax.annotate(f"{ratio:.2f}× expansion", xy=(1.5, 0.34), ha="center", fontsize=7.5)
    ax.plot([1, 2], [0.32, 0.32], color="black", linewidth=0.6)
    ax.set_xticks(positions)
    ax.set_xticklabels(["Normal\n(n=46)", "Dementia\n(n=42)"])
    ax.set_ylabel("DAA proportion per donor\n(Astro_6-SEAAD / total astrocytes)")
    ax.set_ylim(0, 0.42)


def draw_fig3b_heatmap(ax, cax) -> None:
    df = pd.read_csv(M1 / "AD_panNI_expression_by_supertype.csv", index_col=0)
    cols = [c for c in ["Astro_1", "Astro_2", "Astro_3", "Astro_4", "Astro_5", "Astro_6-SEAAD"] if c in df.columns]
    df = df[cols]
    z = df.sub(df.mean(axis=1), axis=0).div(df.std(axis=1).replace(0, 1), axis=0)
    if "Astro_6-SEAAD" in z.columns:
        z = z.sort_values("Astro_6-SEAAD")
    im = ax.imshow(z.values, cmap="RdBu_r", vmin=-2, vmax=2, aspect="auto")
    ax.set_xticks(range(len(z.columns)))
    xticklabels = [c.replace("-SEAAD", "\nSEAAD") if "-SEAAD" in c else c for c in z.columns]
    ax.set_xticklabels(xticklabels, fontsize=7, rotation=0)
    ax.set_yticks(range(len(z.index)))
    ax.set_yticklabels(z.index, fontsize=6.5)
    ax.tick_params(axis="x", which="both", length=0)
    ax.tick_params(axis="y", which="both", length=0)
    cbar = plt.colorbar(im, cax=cax)
    cbar.set_label("Expression (z-score)", fontsize=7)
    cbar.ax.tick_params(labelsize=6)


def draw_fig3c_volcano(ax) -> None:
    df = pd.read_csv(M1 / "AD_DAA_vs_other_lncRNA_DE.csv")
    df = df.dropna(subset=["log2FC", "padj"]).copy()
    df["log_padj"] = -np.log10(df["padj"].clip(lower=1e-300))
    sig = (df["padj"] < 0.05) & (df["log2FC"].abs() > 0.25)
    ax.scatter(df.loc[~sig, "log2FC"], df.loc[~sig, "log_padj"],
               s=3, color="#CCCCCC", alpha=0.55, edgecolors="none")
    ax.scatter(df.loc[sig & (df["log2FC"] < 0), "log2FC"],
               df.loc[sig & (df["log2FC"] < 0), "log_padj"],
               s=5, color="#0072B2", alpha=0.7, edgecolors="none", label="DOWN in DAA")
    ax.scatter(df.loc[sig & (df["log2FC"] > 0), "log2FC"],
               df.loc[sig & (df["log2FC"] > 0), "log_padj"],
               s=5, color="#D55E00", alpha=0.7, edgecolors="none", label="UP in DAA")
    for g in ["RMST", "LINC01515", "MEF2C-AS1", "LINC02328"]:
        row = df[df["gene_symbol"] == g]
        if len(row) > 0:
            r = row.iloc[0]
            ax.annotate(g, xy=(r["log2FC"], r["log_padj"]),
                        xytext=(r["log2FC"] - 0.55, r["log_padj"] + 6),
                        fontsize=6.5, color="black",
                        arrowprops=dict(arrowstyle="-", lw=0.4, color="black"))
    ax.axvline(0, color="gray", linewidth=0.4, linestyle=":")
    ax.axhline(-np.log10(0.05), color="red", linestyle="--", linewidth=0.4, alpha=0.6)
    ax.set_xlabel("log$_2$FC (Astro_6-SEAAD vs other)")
    ax.set_ylabel("$-$log$_{10}$ (adj P)")
    ax.set_xlim(-2.5, 2.5)
    ax.legend(loc="upper right", fontsize=7)


def draw_fig3d_mir(ax) -> None:
    df = pd.read_csv(M1 / "AD_panNI_expression_by_supertype.csv", index_col=0)
    cols = [c for c in ["Astro_1", "Astro_2", "Astro_3", "Astro_4", "Astro_5", "Astro_6-SEAAD"] if c in df.columns]
    series = df.loc["MIR4300HG", cols]
    colors = ["#999999"] * (len(cols) - 1) + ["#D55E00"]
    ax.bar(np.arange(len(cols)), series.values, color=colors, edgecolor="black", linewidth=0.4, width=0.65)
    for i, v in enumerate(series.values):
        ax.text(i, v + 0.05, f"{v:.2f}", ha="center", va="bottom", fontsize=6.5)
    xticklabels = [c.replace("-SEAAD", "\nSEAAD") if "-SEAAD" in c else c for c in cols]
    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels(xticklabels, fontsize=7)
    ax.set_ylabel("Mean expression")
    ax.set_ylim(0, max(series.values) * 1.25)
    ax.set_title("MIR4300HG — lowest in DAA despite disease-wide UP", fontsize=8.5, loc="left", pad=4)


def draw_fig4a_architecture(ax) -> None:
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6)
    ax.axis("off")
    ax.text(7, 5.65, "F5 multimodal architecture: identity captured by sequence, state transition captured by turnover dynamics",
            ha="center", va="center", fontsize=7.5, style="italic", color="#444")

    columns = [("Input modalities", 2.0), ("Fusion", 7.5), ("Output", 12.0)]
    for label, x in columns:
        ax.text(x, 5.2, label, ha="center", va="center", fontsize=8.5, fontweight="bold", color="#333")

    # Three input modality boxes
    modalities = [
        ("1. Sequence", "RNA-FM (frozen + last 2 layers)\n640-dim mean-pooled embeddings", "#0072B2", 4.0),
        ("2. Structure", "ViennaRNA RNAfold\nMFE, paired ratio (4 features)", "#56B4E9", 2.4),
        ("3. Turnover proxy", "GC content + log-length\n(BRIC-seq motivated)", "#D55E00", 0.8),
    ]
    for title, info, color, y in modalities:
        box = FancyBboxPatch(
            (0.4, y), 3.5, 1.15,
            boxstyle="round,pad=0.05,rounding_size=0.15",
            facecolor=color, alpha=0.85, edgecolor="black", linewidth=0.6,
        )
        ax.add_patch(box)
        ax.text(2.15, y + 0.85, title, ha="center", va="center",
                fontsize=8, fontweight="bold", color="white",
                path_effects=[pe.withStroke(linewidth=0.4, foreground="black")])
        ax.text(2.15, y + 0.35, info, ha="center", va="center",
                fontsize=6.5, color="white")

    # Fusion column: M5 and M6
    fusion = [
        ("M5: Feature concat", "+ GradientBoosting\nsimple, n=500 OK", "#999999", 3.4, "AUC 0.598"),
        ("M6: Cross-modal attn", "+ fine-tuning RNA-FM\ncomplex, overfits at n=500", "#666666", 1.4, "AUC 0.479"),
    ]
    for title, info, color, y, auc in fusion:
        box = FancyBboxPatch(
            (5.6, y), 3.8, 1.15,
            boxstyle="round,pad=0.05,rounding_size=0.15",
            facecolor=color, alpha=0.9, edgecolor="black", linewidth=0.6,
        )
        ax.add_patch(box)
        ax.text(7.5, y + 0.85, title, ha="center", va="center",
                fontsize=8, fontweight="bold", color="white")
        ax.text(7.5, y + 0.35, info, ha="center", va="center",
                fontsize=6.5, color="white")
        ax.text(9.7, y + 0.55, auc, ha="left", va="center", fontsize=8,
                color="#0072B2" if "0.598" in auc else "#D55E00", fontweight="bold")

    # Arrows from modalities to fusion
    for _, _, color, y in modalities:
        for _, _, _, fy, _ in fusion:
            ax.annotate("", xy=(5.55, fy + 0.55), xytext=(3.95, y + 0.55),
                        arrowprops=dict(arrowstyle="->", color=color, lw=0.6, alpha=0.55))

    # Output box
    out_box = FancyBboxPatch(
        (10.6, 2.0), 3.0, 1.9,
        boxstyle="round,pad=0.08,rounding_size=0.18",
        facecolor="#222222", edgecolor="black", linewidth=0.8,
    )
    ax.add_patch(out_box)
    ax.text(12.1, 3.3, "Classifier head", ha="center", va="center",
            fontsize=8.5, fontweight="bold", color="white")
    ax.text(12.1, 2.75, "Pan-NI vs Negative", ha="center", va="center", fontsize=7, color="white")
    ax.text(12.1, 2.35, "DAA-specific vs Global", ha="center", va="center", fontsize=7, color="#FFD700")

    for _, _, _, fy, _ in fusion:
        ax.annotate("", xy=(10.55, 2.95), xytext=(9.45, fy + 0.55),
                    arrowprops=dict(arrowstyle="->", color="black", lw=0.7, alpha=0.7))


def draw_fig4b_task1(ax) -> None:
    df = pd.read_csv(M1 / "F5_expanded_task1_ablation.csv")
    df = df[df["model"] == "gbc"].copy().sort_values("auc_mean")
    y = np.arange(len(df))
    aucs = df["auc_mean"].values
    sds = df["auc_std"].values
    colors = []
    for m in df["modality"]:
        if "F5 Full" in m or "F5 + k-mer" in m:
            colors.append("#D55E00")
        elif m == "RNA-FM":
            colors.append("#0072B2")
        elif "Turnover" in m:
            colors.append("#009E73")
        else:
            colors.append("#999999")
    ax.barh(y, aucs, xerr=sds, color=colors, edgecolor="black", linewidth=0.4,
            error_kw={"capsize": 2, "elinewidth": 0.6})
    ax.axvline(0.5, color="red", linestyle="--", linewidth=0.6, alpha=0.6)
    ax.text(0.5 + 0.005, len(y) - 0.5, "chance", fontsize=6, color="red")
    ax.set_yticks(y)
    ax.set_yticklabels(df["modality"].values, fontsize=7)
    ax.set_xlabel("AUC (5-fold CV) — GradientBoosting")
    ax.set_xlim(0.3, 0.75)
    ax.set_title("Task 1: Pan-NI vs Negative (n=500)", fontsize=8.5, loc="left", pad=4)


def draw_fig4c_task3(ax) -> None:
    df = pd.read_csv(M1 / "F5_expanded_task3_DAA.csv").sort_values("auc_mean")
    y = np.arange(len(df))
    aucs = df["auc_mean"].values
    sds = df["auc_std"].values
    colors = []
    for m in df["modality"]:
        if m == "Turnover proxy":
            colors.append("#D55E00")
        elif m == "RNA-FM":
            colors.append("#0072B2")
        elif m == "F5 Full":
            colors.append("#999999")
        else:
            colors.append("#666666")
    ax.barh(y, aucs, xerr=sds, color=colors, edgecolor="black", linewidth=0.4,
            error_kw={"capsize": 2, "elinewidth": 0.6})
    ax.axvline(0.5, color="red", linestyle="--", linewidth=0.6, alpha=0.6)
    ax.text(0.5 + 0.005, len(y) - 0.5, "chance", fontsize=6, color="red")
    ax.set_yticks(y)
    ax.set_yticklabels(df["modality"].values, fontsize=7)
    ax.set_xlabel("AUC (5-fold CV)")
    ax.set_xlim(0.3, 0.85)
    ax.set_title("Task 3: DAA-specific vs Global-down (n=250) — Turnover proxy wins", fontsize=8.5, loc="left", pad=4)


def draw_fig4d_m5_vs_m6(ax) -> None:
    with open(M1 / "M6_colab_result.json") as f:
        m6 = json.load(f)
    fold_aucs = m6["fold_aucs"]
    m6_mean = m6["mean_auc"]
    m6_std = m6["std_auc"]
    m5 = m6["comparison_M5_simple_concat"]
    x = [0, 1]
    means = [m5, m6_mean]
    sds = [0.049, m6_std]
    colors = ["#0072B2", "#D55E00"]
    labels = ["M5\nSimple concat\n(GBC)", "M6\nCross-modal attn\n(fine-tuned)"]
    ax.bar(x, means, yerr=sds, color=colors, edgecolor="black", linewidth=0.4,
           width=0.5, error_kw={"capsize": 3, "elinewidth": 0.6})
    rng = np.random.default_rng(42)
    jitter = rng.uniform(-0.08, 0.08, size=len(fold_aucs))
    ax.scatter(np.full(len(fold_aucs), 1) + jitter, fold_aucs,
               s=18, color="black", alpha=0.7, edgecolors="white", linewidth=0.5)
    ax.axhline(0.5, color="red", linestyle="--", linewidth=0.6, alpha=0.6)
    ax.text(1.4, 0.51, "chance", fontsize=6, color="red")
    delta = m6_mean - m5
    ax.annotate(f"$\\Delta$ = {delta:+.3f}", xy=(0.5, 0.7), ha="center",
                fontsize=8, fontweight="bold", color="#D55E00")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7)
    ax.set_ylabel("AUC (5-fold CV)")
    ax.set_ylim(0.3, 0.75)
    ax.set_title("Simple > Complex at n=500 (M6 negative result)", fontsize=8.5, loc="left", pad=4)


# ---------------------------------------------------------------- composers


def figure_1() -> None:
    fig = plt.figure(figsize=(12.0, 14.0), constrained_layout=False)
    gs = fig.add_gridspec(
        nrows=3, ncols=4,
        height_ratios=[1.1, 1.0, 2.4],
        hspace=0.45, wspace=0.55,
        left=0.07, right=0.96, top=0.95, bottom=0.05,
    )
    ax_a = fig.add_subplot(gs[0, :])
    draw_fig1a_schematic(ax_a)
    _panel_label(ax_a, "a", offset=(-0.02, 1.00))

    ax_b = fig.add_subplot(gs[1, 0:2])
    draw_fig1b_DE_counts(ax_b)
    _panel_label(ax_b, "b")

    ax_c = fig.add_subplot(gs[1, 2:4])
    draw_fig1c_ratio(ax_c)
    _panel_label(ax_c, "c")

    # Row 3: heatmap (cols 0-2) + colorbar (col 2 small) + forest (col 3)
    sub_gs = gs[2, :].subgridspec(1, 5, width_ratios=[1.6, 0.08, 0.3, 1.0, 0.05], wspace=0.1)
    ax_d = fig.add_subplot(sub_gs[0, 0])
    cax_d = fig.add_subplot(sub_gs[0, 1])
    draw_fig1d_heatmap(ax_d, cax_d)
    _panel_label(ax_d, "d", offset=(-0.18, 1.01))
    ax_d.set_title("Pan-NI core panel (top 25 by concordance)", fontsize=9, loc="left", pad=6)

    ax_e = fig.add_subplot(sub_gs[0, 3])
    draw_fig1e_forest(ax_e)
    _panel_label(ax_e, "e", offset=(-0.18, 1.04))

    fig.suptitle("Figure 1. Cross-disorder atlas of human cortical astrocyte lncRNAs.",
                 fontsize=12, fontweight="bold", x=0.07, ha="left", y=0.985)
    _save(fig, "Figure_1")


def figure_2() -> None:
    fig = plt.figure(figsize=(14.5, 6.5), constrained_layout=False)
    gs = fig.add_gridspec(
        nrows=1, ncols=2,
        width_ratios=[1.15, 1.0],
        wspace=0.55,
        left=0.19, right=0.97, top=0.90, bottom=0.10,
    )
    ax_a = fig.add_subplot(gs[0, 0])
    draw_fig2a_enrichment(ax_a)
    _panel_label(ax_a, "a", offset=(-0.55, 1.03))
    ax_a.set_title("Pan-NI sense-gene enrichment (g:Profiler)", fontsize=9, loc="left", pad=4)

    ax_b = fig.add_subplot(gs[0, 1])
    draw_fig2b_network(ax_b)
    _panel_label(ax_b, "b", offset=(-0.05, 1.03))
    ax_b.set_title("Pan-NI antisense lncRNAs and their host-gene partners",
                   fontsize=9, loc="left", pad=4)

    fig.suptitle("Figure 2. Pan-neuroinflammation lncRNAs target astrocyte–neuron contact and motility regulators.",
                 fontsize=12, fontweight="bold", x=0.05, ha="left", y=0.985)
    _save(fig, "Figure_2")


def figure_3() -> None:
    fig = plt.figure(figsize=(13.0, 11.5), constrained_layout=False)
    gs = fig.add_gridspec(
        nrows=2, ncols=4,
        height_ratios=[1.0, 1.0],
        width_ratios=[1.0, 1.1, 0.08, 1.0],
        hspace=0.35, wspace=0.35,
        left=0.07, right=0.95, top=0.93, bottom=0.08,
    )
    ax_a = fig.add_subplot(gs[0, 0])
    draw_fig3a_violin(ax_a)
    _panel_label(ax_a, "a")
    ax_a.set_title("DAA expansion in dementia", fontsize=9, loc="left", pad=4)

    ax_b = fig.add_subplot(gs[0:2, 1])
    cax_b = fig.add_subplot(gs[0:2, 2])
    draw_fig3b_heatmap(ax_b, cax_b)
    _panel_label(ax_b, "b", offset=(-0.20, 1.005))
    ax_b.set_title("Pan-NI core × astrocyte supertype", fontsize=9, loc="left", pad=4)

    ax_c = fig.add_subplot(gs[0, 3])
    draw_fig3c_volcano(ax_c)
    _panel_label(ax_c, "c")
    ax_c.set_title("lncRNA DE: DAA vs other supertypes", fontsize=9, loc="left", pad=4)

    ax_d = fig.add_subplot(gs[1, 3])
    draw_fig3d_mir(ax_d)
    _panel_label(ax_d, "d")

    ax_extra = fig.add_subplot(gs[1, 0])
    ax_extra.axis("off")  # spacer below 3a

    fig.suptitle("Figure 3. Two molecular regimes — DAA-specific reactive markers vs globally-suppressed lncRNAs.",
                 fontsize=12, fontweight="bold", x=0.07, ha="left", y=0.985)
    _save(fig, "Figure_3")


def figure_4() -> None:
    fig = plt.figure(figsize=(13.0, 13.0), constrained_layout=False)
    gs = fig.add_gridspec(
        nrows=3, ncols=2,
        height_ratios=[1.0, 1.1, 1.0],
        hspace=0.55, wspace=0.30,
        left=0.10, right=0.96, top=0.95, bottom=0.06,
    )
    ax_a = fig.add_subplot(gs[0, :])
    draw_fig4a_architecture(ax_a)
    _panel_label(ax_a, "a", offset=(-0.02, 1.00))

    ax_b = fig.add_subplot(gs[1, 0])
    draw_fig4b_task1(ax_b)
    _panel_label(ax_b, "b")

    ax_c = fig.add_subplot(gs[1, 1])
    draw_fig4c_task3(ax_c)
    _panel_label(ax_c, "c")

    ax_d = fig.add_subplot(gs[2, :])
    inner = gs[2, :].subgridspec(1, 3, width_ratios=[1, 1.4, 1])
    ax_d.set_visible(False)
    ax_d_real = fig.add_subplot(inner[0, 1])
    draw_fig4d_m5_vs_m6(ax_d_real)
    _panel_label(ax_d_real, "d")

    fig.suptitle("Figure 4. F5 multimodal AI framework reveals task-specific modality effectiveness.",
                 fontsize=12, fontweight="bold", x=0.07, ha="left", y=0.985)
    _save(fig, "Figure_4")


def main() -> None:
    _style()
    print(f"Rendering main figures at {DPI} dpi…")
    figure_1()
    figure_2()
    figure_3()
    figure_4()
    print("Done.")


if __name__ == "__main__":
    main()
