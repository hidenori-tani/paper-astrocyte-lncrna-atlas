"""fig5_replication.py
Independent-cohort replication figure (Figure 5).

Discovery cohort: Pan-NI core astrocyte lncRNAs (this study, 25 genes).
Replication cohort: Grubman et al. 2019, GSE138852, entorhinal cortex.
Result (M4 fix): 13/14 tested non-Y-linked core lncRNAs show concordant DOWN
in cohort-2 AD astrocytes (cell-level, binomial p = 1.8e-3).
(RAP2C-AS1 is X-linked but retained — only the Y-linked TTTY10/TTTY14 are excluded.)

M4 fix: TTTY10 and TTTY14 (Y-linked sex-chromosome lncRNAs) are excluded
from the figure for consistency with the discovery atlas's exclusion of XIST.
They are shown greyed/annotated as excluded (excluded_sex_chromosome=True).
"""

from __future__ import annotations

import json
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # headless backend
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import pandas as pd

# ---------------------------------------------------------------------------
# Paths (relative to repo root — resolved at import time via __file__)
# ---------------------------------------------------------------------------
_MODULE_DIR = Path(__file__).resolve().parent          # code/10_replication_AD/
_REPO_ROOT  = _MODULE_DIR.parents[1]                   # repo root
_TABLE_TSV  = _REPO_ROOT / "results" / "M7_replication" / "Supplementary_replication_table.tsv"
_SUMMARY_JSON = _REPO_ROOT / "results" / "M7_replication" / "replication_summary.json"
_FIG_DIR    = _REPO_ROOT / "manuscript" / "v7_genetic_anchor" / "figures"

# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def build_fig5_dataframe(table_tsv: str | Path = _TABLE_TSV) -> pd.DataFrame:
    """Load the replication table and return a tidy DataFrame for plotting.

    Parameters
    ----------
    table_tsv : path to Supplementary_replication_table.tsv

    Returns
    -------
    pd.DataFrame with columns:
        gene, discovery_dir, log2FC_cell, p_cell,
        log2FC_pseudobulk, p_pseudobulk, concordant_cell
    Sorted by log2FC_cell ascending (most down first).
    """
    df = pd.read_csv(table_tsv, sep="\t")

    # Normalise column names (strip whitespace)
    df.columns = [c.strip() for c in df.columns]

    # Rename 'gene' column from first column if unnamed
    if "gene" not in df.columns:
        df = df.rename(columns={df.columns[0]: "gene"})

    # Coerce types
    for col in ("log2FC_cell", "p_cell", "log2FC_pseudobulk", "p_pseudobulk"):
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # concordant_cell: handle both bool and string representations
    if df["concordant_cell"].dtype == object:
        df["concordant_cell"] = df["concordant_cell"].map(
            {"True": True, "False": False, True: True, False: False}
        )

    # excluded_sex_chromosome column (M4 fix): present only if replication_test
    # was regenerated with the M4 exclusion logic.
    if "excluded_sex_chromosome" in df.columns:
        if df["excluded_sex_chromosome"].dtype == object:
            df["excluded_sex_chromosome"] = df["excluded_sex_chromosome"].map(
                {"True": True, "False": False, True: True, False: False}
            )
    else:
        df["excluded_sex_chromosome"] = False

    df = df.sort_values("log2FC_cell", ascending=True).reset_index(drop=True)
    return df


def render_fig5(
    table_tsv: str | Path = _TABLE_TSV,
    summary_json: str | Path = _SUMMARY_JSON,
    out_dir: str | Path = _FIG_DIR,
) -> tuple[Path, Path]:
    """Build and save Figure 5 as vector PDF + PNG preview.

    Returns
    -------
    (pdf_path, png_path)
    """
    df = build_fig5_dataframe(table_tsv)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Load summary stats
    with open(summary_json) as f:
        summary = json.load(f)

    n_tested   = summary["cell_level"]["n_tested"]        # 14 after M4
    n_concord  = summary["cell_level"]["n_concordant_direction"]  # 13 after M4
    binom_p    = summary["cell_level"]["binomial_p"]      # 1.83e-3 after M4
    n_absent   = summary["n_absent_in_cohort"]            # 9
    n_disc_tot = summary["n_discovery_core_lncrnas"]      # 25
    n_present  = summary.get("n_present_in_cohort", n_tested + summary.get("n_excluded_sex_chromosome", 0))
    n_excl_sc  = summary.get("n_excluded_sex_chromosome", 0)

    # ---- Colour scheme -------------------------------------------------------
    COL_CONCORDANT   = "#2271B5"   # blue  — down (concordant)
    COL_DISCORDANT   = "#E66100"   # orange — up (discordant, LINC00844)
    COL_EXCLUDED     = "#AAAAAA"   # grey  — excluded Y-linked sex-chromosome genes
    COL_SIG_EDGE     = "#1a1a2e"   # dark edge for significant bars

    # ---- Significance annotation -------------------------------------------
    # p < 0.05 at cell level → single asterisk; excluded genes get no label
    df["sig_label"] = df.apply(
        lambda r: "" if r.get("excluded_sex_chromosome", False)
        else ("**" if r["p_cell"] < 0.01 else ("*" if r["p_cell"] < 0.05 else "")),
        axis=1,
    )

    # ---- Figure setup -------------------------------------------------------
    fig_height = max(6.5, 0.38 * len(df) + 1.5)
    fig, ax = plt.subplots(figsize=(6, fig_height))

    genes     = df["gene"].tolist()
    lfc       = df["log2FC_cell"].tolist()
    concord   = df["concordant_cell"].tolist()
    sig_labs  = df["sig_label"].tolist()
    excl_sc   = df["excluded_sex_chromosome"].tolist()
    n_genes   = len(genes)

    y_pos = np.arange(n_genes)

    bar_colors = [
        COL_EXCLUDED if e else (COL_CONCORDANT if c else COL_DISCORDANT)
        for e, c in zip(excl_sc, concord)
    ]
    edge_colors = [COL_SIG_EDGE if s else "none" for s in sig_labs]
    lw_vals     = [0.8 if s else 0.0 for s in sig_labs]

    # Draw bars without alpha first; then apply per-bar alpha manually below
    bars = ax.barh(
        y_pos,
        lfc,
        color=bar_colors,
        edgecolor=edge_colors,
        linewidth=lw_vals,
        height=0.62,
        zorder=3,
    )
    # Apply per-bar alpha: excluded (Y-linked) bars get 0.45, others 1.0
    for bar, e in zip(bars, excl_sc):
        bar.set_alpha(0.45 if e else 1.0)

    # Significance asterisks to the right of each bar
    for i, (v, sl) in enumerate(zip(lfc, sig_labs)):
        if sl:
            offset = 0.03
            x_pos  = v + offset if v >= 0 else v - offset
            ha     = "left" if v >= 0 else "right"
            ax.text(
                x_pos, i, sl,
                va="center", ha=ha,
                fontsize=7.5, color=COL_SIG_EDGE, fontweight="bold",
            )

    # Annotate excluded genes with "excl." label
    for i, (v, e) in enumerate(zip(lfc, excl_sc)):
        if e:
            offset = 0.03
            x_pos  = v - offset
            ax.text(
                x_pos, i, "excl.",
                va="center", ha="right",
                fontsize=6.5, color="#888888", style="italic",
            )

    # ---- Axes formatting ----------------------------------------------------
    ax.set_yticks(y_pos)
    ax.set_yticklabels(genes, fontsize=8.5, style="italic")
    ax.set_xlabel("log₂ fold-change (AD vs. Ctrl, cohort 2 cell-level)", fontsize=9)
    ax.axvline(0, color="black", linewidth=0.9, zorder=4)

    # x-axis symmetry padding
    x_max = max(abs(min(lfc)), abs(max(lfc))) * 1.30
    ax.set_xlim(-x_max, x_max)
    ax.set_ylim(-0.7, n_genes - 0.3)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(axis="x", labelsize=8)
    ax.grid(axis="x", linestyle="--", linewidth=0.4, alpha=0.5, zorder=0)

    # ---- Title (above plot) -------------------------------------------------
    ax.set_title(
        "Independent-cohort replication of AD pan-NI core lncRNAs",
        fontsize=10, fontweight="bold", pad=8,
    )

    # ---- Headline stats box — anchored to axes transform -------------------
    # Build note about excluded genes if applicable
    excl_note = ""
    if n_excl_sc > 0:
        excl_note = f"\n({n_excl_sc} Y-linked excl.)"

    headline = (
        f"{n_concord}/{n_tested} concordant\n"
        f"down-regulation\n"
        f"binomial $p$ = {binom_p:.1e}\n"
        f"Grubman 2019\n"
        f"(entorhinal cortex)\n"
        f"{n_present}/{n_disc_tot} present\n"
        f"{n_tested} tested{excl_note}\n"
        f"({n_absent} absent from cohort)"
    )
    ax.text(
        0.60, 0.55, headline,
        transform=ax.transAxes,
        va="center", ha="left",
        fontsize=7,
        linespacing=1.4,
        bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="#aaaaaa", alpha=0.93),
        zorder=5,
    )

    # ---- Legend -------------------------------------------------------------
    legend_handles = [
        mpatches.Patch(color=COL_CONCORDANT, label="Concordant (down)"),
        mpatches.Patch(color=COL_DISCORDANT, label="Discordant (up) — LINC00844"),
        mpatches.Patch(color=COL_EXCLUDED, alpha=0.45, label="Excluded: Y-linked (TTTY10/14)"),
    ]
    sig_patch = mpatches.Patch(
        facecolor="white", edgecolor=COL_SIG_EDGE, linewidth=0.8,
        label="* $p$ < 0.05   ** $p$ < 0.01 (cell-level)"
    )
    legend_handles.append(sig_patch)
    ax.legend(
        handles=legend_handles,
        fontsize=7,
        loc="lower right",
        framealpha=0.85,
        edgecolor="#cccccc",
    )

    fig.tight_layout(pad=0.8)

    # ---- Save ---------------------------------------------------------------
    pdf_path = out_dir / "Fig5.pdf"
    png_path = out_dir / "Fig5.png"

    fig.savefig(pdf_path, format="pdf", bbox_inches="tight", dpi=300)
    fig.savefig(png_path, format="png", bbox_inches="tight", dpi=150)
    plt.close(fig)

    return pdf_path, png_path


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    pdf, png = render_fig5()
    print(f"Saved: {pdf}")
    print(f"Saved: {png}")
