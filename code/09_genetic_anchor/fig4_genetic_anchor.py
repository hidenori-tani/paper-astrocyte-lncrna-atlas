"""
Figure 4: Genetic anchor of pan-NI core astrocyte lncRNAs (Tier-2 honest)

Three panels:
  A  Dotplot  — 5 GWAS-overlapping lncRNAs x 4 disorders
  B  eQTL breadth bar  — 18 lncRNA-level / 4 host-only / 3 none
  C  Enrichment context (honest null)  — per-disorder fraction + n.s. p-values

Outputs (saved next to this script call from repo root):
  manuscript/v7_genetic_anchor/figures/Fig4.pdf   (vector)
  manuscript/v7_genetic_anchor/figures/Fig4.png   (150 dpi preview)
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

DISORDERS = ["AD", "ALS", "MS", "MDD"]

DISORDER_COLORS = {
    "AD":  "#0072B2",  # blue   (Wong palette)
    "ALS": "#D55E00",  # vermillion
    "MS":  "#009E73",  # bluish green
    "MDD": "#CC79A7",  # reddish purple
}

# lncRNAs with ≥1 GWAS overlap, ordered by total genetic support (gwas N + eqtl)
GWAS_OVERLAP_LNCRNAS = [
    "MEF2C-AS1",   # AD+MDD, host-level eQTL concordant to MDD
    "LINC01572",   # AD+MDD, no eQTL
    "NCK1-DT",     # MDD, lncRNA-level eQTL concordant to MDD
    "PAXBP1-AS1",  # AD, lncRNA-level eQTL
    "ZFHX4-AS1",   # MDD, lncRNA-level eQTL
]

RESULT_DIR = Path("results/M7_genetic_anchor")
OUT_DIR = Path("manuscript/v7_genetic_anchor/figures")


# ---------------------------------------------------------------------------
# Data builders
# ---------------------------------------------------------------------------

def build_fig4_dataframe(master_tsv: str) -> pd.DataFrame:
    """Return long-form frame {lncRNA, disorder, gwas_overlap, eqtl_level, concordant}.

    Each lncRNA is repeated 4 times (once per disorder).
    gwas_overlap is per-disorder (from overlap_matrix), NOT the global flag.
    concordant is per-(lncRNA, disorder) — True only when the eQTL direction
    matches the GWAS risk direction for that specific disorder.
    """
    master = pd.read_csv(master_tsv, sep="\t")

    # Per-disorder overlap matrix
    overlap_path = Path(master_tsv).parent / "overlap_matrix.tsv"
    matrix = pd.read_csv(overlap_path, sep="\t", index_col=0)

    # Per-disorder concordance from eqtl_annotation.tsv
    eqtl_path = Path(master_tsv).parent / "eqtl_annotation.tsv"
    eqtl_df = pd.read_csv(eqtl_path, sep="\t")
    eqtl_df = eqtl_df.set_index("gene")

    rows = []
    for _, row in master.iterrows():
        lnc = row["lncRNA"]
        eqtl_level = str(row["eqtl_level"]) if pd.notna(row["eqtl_level"]) else "none"
        for disorder in DISORDERS:
            # per-disorder GWAS overlap from matrix
            if lnc in matrix.index and disorder in matrix.columns:
                gwas_ov = bool(matrix.loc[lnc, disorder])
            else:
                gwas_ov = False

            # per-disorder concordance
            concordant = False
            if lnc in eqtl_df.index:
                col_name = f"concordant_{disorder}"
                if col_name in eqtl_df.columns:
                    val = eqtl_df.loc[lnc, col_name]
                    concordant = (str(val).lower() == "yes")

            rows.append({
                "lncRNA": lnc,
                "disorder": disorder,
                "gwas_overlap": gwas_ov,
                "eqtl_level": eqtl_level,
                "concordant": concordant,
            })

    return pd.DataFrame(rows)


def _load_enrichment() -> dict:
    with open(RESULT_DIR / "enrichment_stats.json") as fh:
        data = json.load(fh)
    return data["disorders"]


def _eqtl_counts(master: pd.DataFrame) -> dict:
    """Return {lncRNA_level, host_level, none} counts."""
    counts = master["eqtl_level"].value_counts()
    return {
        "lncRNA-level eQTL": int(counts.get("lncRNA", 0)),
        "Host-gene eQTL only": int(counts.get("host", 0)),
        "No eQTL": int(counts.get("none", 0)),
    }


# ---------------------------------------------------------------------------
# Figure
# ---------------------------------------------------------------------------

def build_fig4(
    master_tsv: str = "results/M7_genetic_anchor/genetic_anchor_master.tsv",
    out_dir: str | Path = OUT_DIR,
) -> Path:
    """Build and save Figure 4.  Returns path to PDF."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # -------- load data --------
    long_df = build_fig4_dataframe(master_tsv)
    master = pd.read_csv(master_tsv, sep="\t")
    enrich = _load_enrichment()
    eqtl_ct = _eqtl_counts(master)

    # Subset long_df to GWAS-overlapping lncRNAs for panel A
    panel_a_df = long_df[long_df["lncRNA"].isin(GWAS_OVERLAP_LNCRNAS)].copy()
    # Ensure deterministic lncRNA order (most support first)
    panel_a_df["lncRNA"] = pd.Categorical(
        panel_a_df["lncRNA"], categories=GWAS_OVERLAP_LNCRNAS, ordered=True
    )
    panel_a_df = panel_a_df.sort_values(["lncRNA", "disorder"])

    # -------- style --------
    mpl.rcParams.update({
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
    })

    # -------- layout --------
    # ~7 wide x 9 tall (journal double-column height)
    fig = plt.figure(figsize=(7.2, 9.0))

    # GridSpec: A on top (tall), B and C side by side below
    from matplotlib.gridspec import GridSpec
    gs = GridSpec(
        2, 2,
        figure=fig,
        height_ratios=[2.5, 1.0],
        hspace=0.45,
        wspace=0.45,
        left=0.12, right=0.96,
        top=0.95, bottom=0.08,
    )
    ax_a = fig.add_subplot(gs[0, :])   # full-width panel A
    ax_b = fig.add_subplot(gs[1, 0])   # panel B (left)
    ax_c = fig.add_subplot(gs[1, 1])   # panel C (right)

    # ------------------------------------------------------------------
    # Panel A: dotplot
    # ------------------------------------------------------------------
    _draw_panel_a(ax_a, panel_a_df)

    # ------------------------------------------------------------------
    # Panel B: eQTL breadth
    # ------------------------------------------------------------------
    _draw_panel_b(ax_b, eqtl_ct)

    # ------------------------------------------------------------------
    # Panel C: enrichment context (honest null)
    # ------------------------------------------------------------------
    _draw_panel_c(ax_c, enrich)

    # -------- panel labels --------
    for ax, label, xoff in [
        (ax_a, "A", -0.07),
        (ax_b, "B", -0.22),
        (ax_c, "C", -0.22),
    ]:
        ax.text(
            xoff, 1.04, label,
            transform=ax.transAxes,
            fontsize=11, fontweight="bold", va="bottom",
        )

    # -------- save --------
    pdf_path = out_dir / "Fig4.pdf"
    png_path = out_dir / "Fig4.png"
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight")
    fig.savefig(png_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return pdf_path


# ---------------------------------------------------------------------------
# Sub-panel drawing helpers
# ---------------------------------------------------------------------------

def _draw_panel_a(ax: plt.Axes, df: pd.DataFrame) -> None:
    """
    Dotplot: rows = 5 GWAS lncRNAs, cols = AD/ALS/MS/MDD.
    Marker encoding:
      - Marker present   → GWAS overlap for that disorder
      - Fill (solid)     → lncRNA-level eQTL
      - Ring (unfilled)  → host-level eQTL
      - Open × (blank)   → no eQTL (sparse marker)
      - Star outline     → concordant (eQTL direction matches GWAS risk)
    """
    disorders = DISORDERS
    lncrnas = GWAS_OVERLAP_LNCRNAS

    # Marker size for dots
    DOT_SIZE = 180
    STAR_SIZE = 50

    # eQTL level → face color / edge style
    # filled disk = lncRNA eQTL; ring = host eQTL; x = no eQTL
    def get_style(eqtl_level: str):
        if eqtl_level == "lncRNA":
            return dict(marker="o", facecolor_fill=True, alpha=1.0)
        elif eqtl_level == "host":
            return dict(marker="o", facecolor_fill=False, alpha=1.0)
        else:
            return dict(marker="X", facecolor_fill=False, alpha=0.4)

    # background grid
    ax.set_facecolor("#f8f8f8")
    for xi in range(len(disorders)):
        ax.axvline(xi, color="white", linewidth=1.2, zorder=1)
    for yi in range(len(lncrnas)):
        ax.axhline(yi, color="white", linewidth=1.2, zorder=1)

    plotted_any = False
    for row in df.itertuples(index=False):
        lnc = row.lncRNA
        dis = row.disorder
        gw = row.gwas_overlap
        el = row.eqtl_level
        conc = row.concordant

        if not gw:
            continue  # only plot dots where GWAS overlap exists
        plotted_any = True

        xi = disorders.index(dis)
        yi = lncrnas.index(lnc)

        col = DISORDER_COLORS[dis]
        style = get_style(el)

        if style["facecolor_fill"]:
            # solid filled disk
            ax.scatter(
                xi, yi, s=DOT_SIZE,
                marker=style["marker"],
                facecolor=col, edgecolor=col,
                linewidth=0.8, zorder=3,
            )
        elif el == "host":
            # ring: white fill, colored edge
            ax.scatter(
                xi, yi, s=DOT_SIZE,
                marker=style["marker"],
                facecolor="white", edgecolor=col,
                linewidth=1.8, zorder=3,
            )
        else:
            # no eQTL: faint X
            ax.scatter(
                xi, yi, s=DOT_SIZE * 0.8,
                marker=style["marker"],
                facecolor="none", edgecolor=col,
                linewidth=1.2, alpha=style["alpha"], zorder=3,
            )

        # concordance star overlay
        if conc:
            ax.scatter(
                xi, yi, s=STAR_SIZE * 3.5,
                marker="*",
                facecolor="gold", edgecolor="black",
                linewidth=0.6, zorder=4,
            )

    # Axes formatting
    ax.set_xticks(range(len(disorders)))
    ax.set_xticklabels(disorders, fontsize=8)
    ax.set_yticks(range(len(lncrnas)))
    ax.set_yticklabels(lncrnas, fontsize=8, fontstyle="italic")
    ax.set_xlim(-0.6, len(disorders) - 0.4)
    ax.set_ylim(-0.6, len(lncrnas) - 0.4)
    ax.tick_params(axis="both", length=0)
    ax.set_xlabel("Disorder", labelpad=6)
    ax.set_title(
        "GWAS-overlapping lncRNAs in the pan-NI core (5/25)",
        fontsize=9, pad=10,
    )

    # --- coloc annotation box ---
    ax.text(
        0.99, -0.12,
        "No formal colocalization (PP4 < 0.05 for all; approximate analysis only)",
        transform=ax.transAxes,
        fontsize=6, color="#666666", ha="right", va="top",
        style="italic",
    )

    # --- legend ---
    legend_elements = [
        mpatches.Patch(facecolor="#555555", edgecolor="#555555", label="GWAS overlap + lncRNA eQTL (filled)"),
        mpatches.Patch(facecolor="white", edgecolor="#555555", linewidth=1.8, label="GWAS overlap + host eQTL (ring)"),
        mpatches.Patch(facecolor="none", edgecolor="#555555", linewidth=1.0, label="GWAS overlap, no eQTL (×)"),
        plt.Line2D([0], [0], marker="*", color="w", markerfacecolor="gold",
                   markeredgecolor="black", markersize=10, label="eQTL direction concordant with GWAS risk"),
    ]
    # disorder color patches
    for dis in DISORDERS:
        legend_elements.append(
            mpatches.Patch(facecolor=DISORDER_COLORS[dis], label=dis)
        )
    ax.legend(
        handles=legend_elements,
        loc="upper left",
        bbox_to_anchor=(1.02, 1.0),
        borderaxespad=0,
        fontsize=6.5,
        title="Marker key",
        title_fontsize=7,
    )


def _draw_panel_b(ax: plt.Axes, eqtl_ct: dict) -> None:
    """Horizontal bar: eQTL regulation breadth among 25 core lncRNAs."""
    labels = list(eqtl_ct.keys())
    values = list(eqtl_ct.values())
    colors = ["#0072B2", "#56B4E9", "#BBBBBB"]

    y_pos = np.arange(len(labels))
    bars = ax.barh(y_pos, values, color=colors, edgecolor="white", height=0.6)

    # value labels
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_width() + 0.3, bar.get_y() + bar.get_height() / 2,
            f"{val}", va="center", ha="left", fontsize=7,
        )
    # percent labels inside
    total = sum(values)
    for bar, val in zip(bars, values):
        pct = 100 * val / total
        if val >= 3:
            ax.text(
                bar.get_width() / 2, bar.get_y() + bar.get_height() / 2,
                f"{pct:.0f}%", va="center", ha="center",
                fontsize=6.5, color="white" if val >= 10 else "#333333",
                fontweight="bold",
            )

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=7)
    ax.set_xlabel("Number of lncRNAs (n=25)", fontsize=7)
    ax.set_xlim(0, max(values) + 4)
    ax.set_title("Brain eQTL regulation breadth\n(18/25 = 72%)", fontsize=8, pad=6)
    ax.tick_params(axis="y", length=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def _draw_panel_c(ax: plt.Axes, enrich: dict) -> None:
    """Bar chart: per-disorder GWAS overlap fraction with enrichment p annotated."""
    disorders = DISORDERS
    fracs = [enrich[d]["core_overlap_frac"] for d in disorders]
    pvals = [enrich[d]["enrichment_p"] for d in disorders]
    counts = [enrich[d]["core_overlap_count"] for d in disorders]
    colors = [DISORDER_COLORS[d] for d in disorders]

    x = np.arange(len(disorders))
    bars = ax.bar(x, fracs, color=colors, edgecolor="white", width=0.6)

    # annotate with count/25 and p-value
    for xi, (frac, pv, cnt) in enumerate(zip(fracs, pvals, counts)):
        ax.text(
            xi, frac + 0.005,
            f"{cnt}/25",
            ha="center", va="bottom", fontsize=6.5,
        )
        ns_label = f"p={pv:.2f} n.s." if pv >= 0.05 else f"p={pv:.3f}"
        ax.text(
            xi, frac + 0.025,
            ns_label,
            ha="center", va="bottom", fontsize=6,
            color="#888888", style="italic",
        )

    ax.set_xticks(x)
    ax.set_xticklabels(disorders, fontsize=8)
    ax.set_ylabel("Fraction of core lncRNAs\noverlapping GWAS loci", fontsize=7)
    ax.set_ylim(0, 0.28)
    ax.set_title("No genome-wide enrichment\n(permutation, n=1,000)", fontsize=8, pad=6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # reference line for null expectation visual
    ax.axhline(0.0, color="#cccccc", linewidth=0.5, linestyle="--")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser(description="Generate Figure 4 (genetic anchor)")
    parser.add_argument(
        "--master", default="results/M7_genetic_anchor/genetic_anchor_master.tsv",
        help="Path to genetic_anchor_master.tsv"
    )
    parser.add_argument(
        "--out-dir", default=str(OUT_DIR),
        help="Output directory for figures"
    )
    args = parser.parse_args()

    pdf = build_fig4(master_tsv=args.master, out_dir=args.out_dir)
    png = Path(str(pdf).replace(".pdf", ".png"))
    print(f"PDF: {pdf}  ({pdf.stat().st_size:,} bytes)")
    print(f"PNG: {png}  ({png.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
