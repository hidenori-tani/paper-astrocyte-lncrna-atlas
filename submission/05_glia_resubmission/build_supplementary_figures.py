"""Build Supplementary Figures 1-5 for the Glia resubmission.

Outputs:
- Supplementary_Figure_1.tif/.png  — Cohort and QC summary across disorders
- Supplementary_Figure_2.tif/.png  — Pan-NI core full heatmap (lncRNA × disorder log2FC)
- Supplementary_Figure_3.tif/.png  — Donor-level DAA proportion distribution (AD)
- Supplementary_Figure_4.tif/.png  — AD (4a) and MS (4b) donor-level pseudobulk volcano plots
- Supplementary_Figure_5.tif/.png  — F5 feature importance and per-modality contribution

All figures saved at 300 dpi as TIFF (LZW) plus PNG previews.
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
M1 = ROOT / "results" / "M1"
OUT_DIR = Path(__file__).resolve().parent
DPI = 300

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.titlesize": 10,
        "axes.labelsize": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "savefig.bbox": "tight",
    }
)


def save_fig(fig: plt.Figure, stem: str) -> None:
    png = OUT_DIR / f"{stem}.png"
    tif = OUT_DIR / f"{stem}.tif"
    fig.savefig(png, dpi=DPI)
    # Convert PNG to LZW TIFF via Pillow
    img = Image.open(png)
    img.save(tif, format="TIFF", compression="tiff_lzw", dpi=(DPI, DPI))
    plt.close(fig)
    print(f"  wrote {tif.name} ({tif.stat().st_size // 1024} KB) + {png.name}")


def supplementary_figure_1() -> None:
    """Cohort and QC summary across the four disorders."""
    disorders = ["AD", "ALS", "MS", "MDD"]
    astro_total = [70009, 11618, 20089, 2065]
    lncRNAs_tested = [15492, 14873, 2978, 3840]
    de_significant = [924, 518, 376, 36]
    colors = ["#3a78c2", "#c25d3a", "#3aa67c", "#a23ac2"]

    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2), constrained_layout=True)

    ax = axes[0]
    ax.bar(disorders, astro_total, color=colors, edgecolor="black", linewidth=0.6)
    ax.set_ylabel("Cortical astrocyte nuclei (n)")
    ax.set_title("(a) Astrocyte nuclei retained\nper disorder", fontsize=9.5)
    ax.set_yscale("log")
    for x, y in zip(disorders, astro_total):
        ax.text(x, y * 1.15, f"{y:,}", ha="center", va="bottom", fontsize=8)
    ax.set_ylim(top=astro_total[0] * 4)

    ax = axes[1]
    ax.bar(disorders, lncRNAs_tested, color=colors, edgecolor="black", linewidth=0.6)
    ax.set_ylabel("GENCODE lncRNAs interrogated (n)")
    ax.set_title("(b) lncRNAs tested for\ndifferential expression", fontsize=9.5)
    for x, y in zip(disorders, lncRNAs_tested):
        ax.text(x, y + 400, f"{y:,}", ha="center", va="bottom", fontsize=8)
    ax.set_ylim(top=max(lncRNAs_tested) * 1.2)

    ax = axes[2]
    ax.bar(disorders, de_significant, color=colors, edgecolor="black", linewidth=0.6)
    ax.set_ylabel("Significant lncRNAs (FDR < 0.05; n)")
    ax.set_title("(c) Differentially expressed\nlncRNAs per disorder", fontsize=9.5)
    for x, y in zip(disorders, de_significant):
        ax.text(x, y + 20, f"{y}", ha="center", va="bottom", fontsize=8)
    ax.set_ylim(top=max(de_significant) * 1.2)

    fig.suptitle("Supplementary Figure 1. Cohort and lncRNA testing summary across the four-disorder atlas.", fontsize=10.5)
    save_fig(fig, "Supplementary_Figure_1")


def supplementary_figure_2() -> None:
    """Pan-NI core full heatmap (lncRNA × disorder log2FC)."""
    down = pd.read_csv(M1 / "4disease_DOWN_in_3plus.csv")
    up3 = pd.read_csv(M1 / "3disease_UP_in_all.csv")
    # MIR4300HG only (drop XIST = X-chromosome housekeeping)
    up3 = up3[up3["gene_symbol"] == "MIR4300HG"].copy()
    for col in ["log2FC_MDD", "padj_MDD"]:
        if col not in up3.columns:
            up3[col] = np.nan
    keep = ["gene_symbol", "log2FC_AD", "log2FC_ALS", "log2FC_MS", "log2FC_MDD"]
    panel = pd.concat([down[keep], up3[keep]], ignore_index=True)
    panel = panel.dropna(subset=["gene_symbol"]).reset_index(drop=True)
    panel = panel.set_index("gene_symbol")
    panel.columns = ["AD", "ALS", "MS", "MDD"]
    # Sort by mean log2FC (most-down first)
    panel["sort_key"] = panel.mean(axis=1, skipna=True)
    panel = panel.sort_values("sort_key").drop(columns="sort_key")

    n = len(panel)
    fig, ax = plt.subplots(figsize=(6.5, max(7, n * 0.28)), constrained_layout=True)
    vmax = float(np.nanmax(np.abs(panel.values)))
    vmax = max(vmax, 1.0)
    im = ax.imshow(panel.values, cmap="RdBu_r", vmin=-vmax, vmax=vmax, aspect="auto")
    ax.set_xticks(range(panel.shape[1]))
    ax.set_xticklabels(panel.columns, fontsize=9)
    ax.set_yticks(range(n))
    ax.set_yticklabels(panel.index, fontsize=8)
    ax.set_title("Supplementary Figure 2.\nPan-neuroinflammation core lncRNA log2FC across four disorders.", fontsize=10)
    # Annotate NaN cells
    for i in range(n):
        for j, col in enumerate(panel.columns):
            v = panel.iloc[i, j]
            if pd.isna(v):
                ax.text(j, i, "—", ha="center", va="center", fontsize=7, color="black")
            else:
                ax.text(j, i, f"{v:+.2f}", ha="center", va="center", fontsize=6.5,
                        color="white" if abs(v) > vmax * 0.45 else "black")
    cbar = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.04)
    cbar.set_label("log$_2$ fold-change (disease vs control)", fontsize=8)
    save_fig(fig, "Supplementary_Figure_2")


def supplementary_figure_3() -> None:
    """Donor-level DAA proportion distribution (Alzheimer's disease, SEA-AD)."""
    df = pd.read_csv(M1 / "AD_DAA_proportion_per_donor.csv")
    df = df.dropna(subset=["DAA_proportion"]).copy()
    # Convert to percentage
    df["DAA_pct"] = df["DAA_proportion"] * 100
    groups = {"normal": "Cognitively normal", "dementia": "Dementia"}
    palette = {"normal": "#6c8ebf", "dementia": "#c25d5d"}

    fig, ax = plt.subplots(figsize=(6.2, 5.0), constrained_layout=True)
    positions = []
    data = []
    labels = []
    for i, key in enumerate(["normal", "dementia"]):
        sub = df[df["disease"] == key]["DAA_pct"].values
        if len(sub) == 0:
            continue
        positions.append(i)
        data.append(sub)
        labels.append(f"{groups[key]}\n(n={len(sub)})")

    bp = ax.boxplot(
        data,
        positions=positions,
        widths=0.55,
        patch_artist=True,
        medianprops={"color": "black", "linewidth": 1.4},
        flierprops={"marker": "o", "markersize": 3, "alpha": 0.4},
    )
    for patch, key in zip(bp["boxes"], ["normal", "dementia"]):
        patch.set_facecolor(palette[key])
        patch.set_alpha(0.55)
        patch.set_edgecolor("black")

    rng = np.random.default_rng(0)
    for i, (sub, key) in enumerate(zip(data, ["normal", "dementia"])):
        jitter = rng.uniform(-0.1, 0.1, size=len(sub))
        ax.scatter(positions[i] + jitter, sub, s=14, color=palette[key], edgecolor="black",
                   linewidth=0.4, alpha=0.75, zorder=3)

    ax.set_xticks(positions)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Astro_6-SEAAD fraction (% of cortical astrocytes)")
    fig.suptitle("Supplementary Figure 3. Donor-level Astro_6-SEAAD (DAA)\nproportions in the SEA-AD MTG cohort.", fontsize=10.5)

    # Annotate fold-change
    means = [np.mean(d) for d in data]
    if len(means) == 2:
        fc = means[1] / means[0] if means[0] > 0 else float("inf")
        ax.text(
            0.98, 0.96,
            f"Mean: {means[0]:.2f}% vs {means[1]:.2f}%\n{fc:.2f}-fold expansion in dementia",
            transform=ax.transAxes, ha="right", va="top", fontsize=8,
            bbox=dict(facecolor="white", edgecolor="grey", boxstyle="round,pad=0.3"),
        )
    save_fig(fig, "Supplementary_Figure_3")


def _draw_volcano(ax, df: pd.DataFrame, *, lfc_col: str, pval_col: str, symbol_col: str, title: str, fdr_thresh: float = 0.05, lfc_thresh: float = 0.25, n_label_up: int = 5, n_label_down: int = 5) -> None:
    df = df.dropna(subset=[lfc_col, pval_col]).copy()
    df["neg_log10_padj"] = -np.log10(df[pval_col].clip(lower=1e-300))
    df["color"] = "grey"
    sig_up = (df[pval_col] < fdr_thresh) & (df[lfc_col] > lfc_thresh)
    sig_down = (df[pval_col] < fdr_thresh) & (df[lfc_col] < -lfc_thresh)
    df.loc[sig_up, "color"] = "#c43c3c"
    df.loc[sig_down, "color"] = "#3868b5"

    ax.scatter(df[lfc_col], df["neg_log10_padj"], s=7, c=df["color"], alpha=0.55, edgecolors="none")
    ax.axhline(-np.log10(fdr_thresh), color="grey", linestyle="--", linewidth=0.6)
    ax.axvline(lfc_thresh, color="grey", linestyle="--", linewidth=0.6)
    ax.axvline(-lfc_thresh, color="grey", linestyle="--", linewidth=0.6)
    ax.set_xlabel("log$_2$ fold-change (disease vs control)")
    ax.set_ylabel("$-$log$_{10}$ FDR")
    ax.set_title(title, fontsize=9.5, loc="left")

    # Expand x and y range a bit to make room for labels
    xlim = ax.get_xlim()
    ax.set_xlim(xlim[0] - 0.3, xlim[1] + 0.3)
    ylim = ax.get_ylim()
    ax.set_ylim(0, ylim[1] * 1.1)

    # Label top hits — vertically separate using small offsets per rank
    def label_subset(subset: pd.DataFrame, n: int, dy_sign: int) -> None:
        subset = subset.nlargest(n, "neg_log10_padj")
        for rank, (_, row) in enumerate(subset.iterrows()):
            sym = str(row[symbol_col])
            if not sym or sym == "nan" or sym.startswith("ENSG"):
                continue
            dy = 6 + rank * 1.5
            ax.annotate(
                sym,
                xy=(row[lfc_col], row["neg_log10_padj"]),
                xytext=(5 if row[lfc_col] >= 0 else -5, dy * dy_sign),
                textcoords="offset points",
                fontsize=7,
                color="black",
                ha="left" if row[lfc_col] >= 0 else "right",
                arrowprops=dict(arrowstyle="-", color="grey", lw=0.3, shrinkA=0, shrinkB=2),
            )

    label_subset(df[sig_up], n_label_up, 1)
    label_subset(df[sig_down], n_label_down, 1)

    # Counts annotation
    ax.text(
        0.02, 0.98,
        f"Up: {int(sig_up.sum())}\nDown: {int(sig_down.sum())}",
        transform=ax.transAxes, va="top", ha="left", fontsize=8,
        bbox=dict(facecolor="white", edgecolor="grey", boxstyle="round,pad=0.25"),
    )


def supplementary_figure_4() -> None:
    """Pseudobulk volcano plots: AD (panel a) and MS (panel b)."""
    ad = pd.read_csv(M1 / "AD_dementia_vs_normal_pseudobulk_DE.csv")
    ms = pd.read_csv(M1 / "MS_demye_vs_ctrl_pseudobulk_DE.csv")

    fig, axes = plt.subplots(2, 1, figsize=(8.5, 9.5), constrained_layout=True)
    _draw_volcano(
        axes[0], ad,
        lfc_col="log2FoldChange", pval_col="padj", symbol_col="gene_symbol",
        title="(a) AD donor-level pseudobulk DESeq2  (dementia vs cognitively normal, n = 88 donors)",
    )
    _draw_volcano(
        axes[1], ms,
        lfc_col="log2FoldChange", pval_col="padj", symbol_col="gene_symbol",
        title="(b) MS donor-level pseudobulk DESeq2  (demyelinated vs control cortex, n = 16 samples)",
    )
    fig.suptitle("Supplementary Figure 4. Donor-level pseudobulk DESeq2 volcano plots confirming\nthe cross-disorder atlas robustness.", fontsize=10.5)
    save_fig(fig, "Supplementary_Figure_4")


def supplementary_figure_5() -> None:
    """F5 feature importance and per-modality contribution (Task 1)."""
    fi = pd.read_csv(M1 / "F5_expanded_feature_importance.csv")
    fi = fi.sort_values("importance", ascending=False).reset_index(drop=True)

    def tag(name: str) -> str:
        name = str(name)
        if name.startswith("RNAFM_"):
            return "RNA-FM (sequence)"
        if name in {"mfe", "mfe_per_nt", "paired_ratio", "length", "structure_length", "normalized_energy"}:
            return "Structure"
        if name in {"gc_content", "log_length", "GC", "transcript_length"}:
            return "Turnover proxy"
        return "k-mer / other"

    fi["modality"] = fi["feature"].map(tag)

    palette = {
        "RNA-FM (sequence)": "#3a78c2",
        "Structure": "#c25d3a",
        "Turnover proxy": "#3aa67c",
        "k-mer / other": "#9a9a9a",
    }

    top = fi.head(25).copy()
    fig, axes = plt.subplots(1, 2, figsize=(13, 6.2), gridspec_kw={"width_ratios": [1.5, 1]}, constrained_layout=True)

    ax = axes[0]
    colors = [palette[m] for m in top["modality"]]
    ax.barh(range(len(top)), top["importance"][::-1], color=colors[::-1], edgecolor="black", linewidth=0.4)
    ax.set_yticks(range(len(top)))
    ax.set_yticklabels(top["feature"][::-1], fontsize=7.5)
    ax.set_xlabel("Gradient Boosting feature importance")
    ax.set_title("(a) Top 25 features by Task-1 GBM importance", fontsize=10, loc="left")
    handles = [plt.Rectangle((0, 0), 1, 1, color=palette[m]) for m in palette]
    ax.legend(handles, list(palette.keys()), fontsize=7.5, loc="lower right", frameon=True, framealpha=0.95)
    ax.set_xlim(0, top["importance"].max() * 1.12)

    # Per-modality aggregate importance
    agg = fi.groupby("modality")["importance"].agg(["sum", "mean", "count"]).reset_index()
    agg = agg.sort_values("sum", ascending=True)
    ax = axes[1]
    bar_colors = [palette[m] for m in agg["modality"]]
    ax.barh(agg["modality"], agg["sum"], color=bar_colors, edgecolor="black", linewidth=0.5)
    xmax = agg["sum"].max()
    for i, row in agg.reset_index(drop=True).iterrows():
        ax.text(
            row["sum"] + xmax * 0.02, i,
            f"Σ={row['sum']:.3f}  (n={int(row['count'])} feats)",
            va="center", ha="left", fontsize=8,
        )
    ax.set_xlabel("Summed feature importance")
    ax.set_title("(b) Aggregate importance by feature modality", fontsize=10, loc="left")
    ax.set_xlim(0, xmax * 1.6)
    ax.tick_params(axis="y", labelsize=9)

    fig.suptitle("Supplementary Figure 5. F5 feature importance for the pan-neuroinflammation vs negative classifier (Task 1).", fontsize=10.5)
    save_fig(fig, "Supplementary_Figure_5")


def main() -> None:
    print("Building Supplementary Figures…")
    supplementary_figure_1()
    supplementary_figure_2()
    supplementary_figure_3()
    supplementary_figure_4()
    supplementary_figure_5()
    print("Done.")


if __name__ == "__main__":
    main()
