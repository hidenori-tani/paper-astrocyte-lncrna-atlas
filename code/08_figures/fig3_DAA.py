"""
Figure 3: Two molecular regimes — DAA-specific vs globally-suppressed pan-NI lncRNAs.

Panels:
- 3a: DAA proportion (dementia vs normal) violin/box plot
- 3b: Heatmap of pan-NI core × astrocyte supertypes (Astro_1..Astro_6-SEAAD)
- 3c: Volcano plot — lncRNA DE in Astro_6-SEAAD vs other supertypes
- 3d: MIR4300HG mean expression by supertype
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
from style import apply_style, save_figure, SINGLE_COL, DOUBLE_COL

apply_style()
RESULTS_DIR = Path("results/M1")


# ============== 3a: DAA proportion expansion ==============
def panel_3a():
    df = pd.read_csv(RESULTS_DIR / "AD_DAA_proportion_per_donor.csv")
    # Drop NaN (artifact of donor x disease cartesian groupby)
    df = df.dropna(subset=["DAA_proportion"])
    fig, ax = plt.subplots(figsize=(SINGLE_COL, 2.8))

    groups = df.groupby("disease")["DAA_proportion"].apply(list)

    positions = [1, 2]
    parts = ax.violinplot([groups["normal"], groups["dementia"]],
                          positions=positions, widths=0.7, showmeans=False, showmedians=False)
    colors = ["#999999", "#D55E00"]
    for pc, c in zip(parts["bodies"], colors):
        pc.set_facecolor(c)
        pc.set_alpha(0.5)
        pc.set_edgecolor("black")
        pc.set_linewidth(0.6)
    parts["cmins"].set_color("black"); parts["cmins"].set_linewidth(0.6)
    parts["cmaxes"].set_color("black"); parts["cmaxes"].set_linewidth(0.6)
    parts["cbars"].set_color("black"); parts["cbars"].set_linewidth(0.6)

    # Boxplot overlay
    bp = ax.boxplot([groups["normal"], groups["dementia"]],
                    positions=positions, widths=0.18, patch_artist=True,
                    showfliers=False, medianprops={"color": "white", "linewidth": 1.2})
    for patch, c in zip(bp["boxes"], colors):
        patch.set_facecolor(c)
        patch.set_edgecolor("black")
        patch.set_linewidth(0.6)
    for whisker in bp["whiskers"]:
        whisker.set_color("black"); whisker.set_linewidth(0.6)
    for cap in bp["caps"]:
        cap.set_color("black"); cap.set_linewidth(0.6)

    # Annotation
    norm_mean = df[df.disease == "normal"]["DAA_proportion"].mean()
    dem_mean = df[df.disease == "dementia"]["DAA_proportion"].mean()
    ratio = dem_mean / norm_mean
    ax.annotate(f"{ratio:.2f}× expansion",
                xy=(1.5, 0.32), ha="center", fontsize=7.5)
    ax.plot([1, 2], [0.30, 0.30], color="black", linewidth=0.6)

    ax.set_xticks(positions)
    ax.set_xticklabels(["Normal\n(n=46)", "Dementia\n(n=42)"])
    ax.set_ylabel("DAA proportion per donor\n(Astro_6-SEAAD / total astrocytes)")
    ax.set_ylim(0, 0.42)
    ax.set_title("a  DAA expansion in dementia", loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig3a_DAA_proportion")
    plt.close()


# ============== 3b: Pan-NI core × supertype heatmap ==============
def panel_3b():
    df = pd.read_csv(RESULTS_DIR / "AD_panNI_expression_by_supertype.csv", index_col=0)
    # Clean column order
    cols = ["Astro_1", "Astro_2", "Astro_3", "Astro_4", "Astro_5", "Astro_6-SEAAD"]
    cols = [c for c in cols if c in df.columns]
    df = df[cols]

    # Z-score across supertypes (per row)
    z = df.sub(df.mean(axis=1), axis=0).div(df.std(axis=1).replace(0, 1), axis=0)

    # Sort by value in DAA column descending
    if "Astro_6-SEAAD" in z.columns:
        z = z.sort_values("Astro_6-SEAAD")

    fig, ax = plt.subplots(figsize=(SINGLE_COL, 5.5))
    im = ax.imshow(z.values, cmap="RdBu_r", vmin=-2, vmax=2, aspect="auto")
    ax.set_xticks(range(len(z.columns)))
    ax.set_xticklabels([c.replace("-SEAAD", "\nSEAAD") for c in z.columns], fontsize=7, rotation=0)
    ax.set_yticks(range(len(z.index)))
    ax.set_yticklabels(z.index, fontsize=6)
    ax.tick_params(axis="x", which="both", length=0)
    ax.tick_params(axis="y", which="both", length=0)

    cbar = plt.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.set_label("Expression\n(z-score)", fontsize=7)
    cbar.ax.tick_params(labelsize=6)

    ax.set_title("b  Pan-NI core × astrocyte supertype", loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig3b_supertype_heatmap")
    plt.close()


# ============== 3c: Volcano plot DAA vs other ==============
def panel_3c():
    df = pd.read_csv(RESULTS_DIR / "AD_DAA_vs_other_lncRNA_DE.csv")
    df = df.dropna(subset=["log2FC", "padj"]).copy()
    # Cap padj for plotting
    df["log_padj"] = -np.log10(df["padj"].clip(lower=1e-300))

    fig, ax = plt.subplots(figsize=(SINGLE_COL, 3.0))
    sig = (df["padj"] < 0.05) & (df["log2FC"].abs() > 0.25)
    ax.scatter(df.loc[~sig, "log2FC"], df.loc[~sig, "log_padj"],
               s=2, color="#CCCCCC", alpha=0.5, edgecolors="none")
    ax.scatter(df.loc[sig & (df["log2FC"] < 0), "log2FC"],
               df.loc[sig & (df["log2FC"] < 0), "log_padj"],
               s=4, color="#0072B2", alpha=0.7, edgecolors="none", label="DOWN in DAA")
    ax.scatter(df.loc[sig & (df["log2FC"] > 0), "log2FC"],
               df.loc[sig & (df["log2FC"] > 0), "log_padj"],
               s=4, color="#D55E00", alpha=0.7, edgecolors="none", label="UP in DAA")

    # Annotate key DAA-specific lncRNAs
    key_genes = ["RMST", "LINC01515", "MEF2C-AS1", "LINC02328"]
    for g in key_genes:
        row = df[df["gene_symbol"] == g]
        if len(row) > 0:
            r = row.iloc[0]
            ax.annotate(g, xy=(r["log2FC"], r["log_padj"]),
                        xytext=(r["log2FC"] - 0.6, r["log_padj"] + 5),
                        fontsize=6, color="black",
                        arrowprops=dict(arrowstyle="-", lw=0.4, color="black"))

    ax.axvline(0, color="gray", linewidth=0.4, linestyle=":")
    ax.axhline(-np.log10(0.05), color="red", linestyle="--", linewidth=0.4, alpha=0.6)
    ax.set_xlabel("log₂FC (Astro_6-SEAAD vs other)")
    ax.set_ylabel("−log₁₀(adj P)")
    ax.set_xlim(-2.5, 2.5)
    ax.legend(loc="upper right", fontsize=6)
    ax.set_title("c  lncRNA DE: DAA vs other supertypes", loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig3c_volcano_DAA")
    plt.close()


# ============== 3d: MIR4300HG by supertype ==============
def panel_3d():
    df = pd.read_csv(RESULTS_DIR / "AD_panNI_expression_by_supertype.csv", index_col=0)
    if "MIR4300HG" not in df.index:
        print("  ! MIR4300HG not in data")
        return
    cols = [c for c in ["Astro_1", "Astro_2", "Astro_3", "Astro_4", "Astro_5", "Astro_6-SEAAD"] if c in df.columns]
    series = df.loc["MIR4300HG", cols]

    fig, ax = plt.subplots(figsize=(SINGLE_COL, 2.4))
    colors = ["#999999"] * (len(cols) - 1) + ["#D55E00"]
    bars = ax.bar(np.arange(len(cols)), series.values, color=colors,
                  edgecolor="black", linewidth=0.4, width=0.65)
    for i, v in enumerate(series.values):
        ax.text(i, v + 0.04, f"{v:.2f}", ha="center", va="bottom", fontsize=6)

    ax.set_xticks(np.arange(len(cols)))
    ax.set_xticklabels([c.replace("-SEAAD", "\nSEAAD") for c in cols], fontsize=7)
    ax.set_ylabel("Mean expression")
    ax.set_title("d  MIR4300HG: lowest in DAA despite disease-wide UP",
                 loc="left", fontweight="bold", fontsize=9)
    ax.set_ylim(0, max(series.values) * 1.2)
    plt.tight_layout()
    save_figure(fig, "Fig3d_MIR4300HG_by_supertype")
    plt.close()


def main():
    print("Generating Figure 3 panels...")
    panel_3a(); print("  ✓ 3a: DAA proportion")
    panel_3b(); print("  ✓ 3b: Supertype heatmap")
    panel_3c(); print("  ✓ 3c: Volcano DAA vs other")
    panel_3d(); print("  ✓ 3d: MIR4300HG by supertype")
    print("Done.")


if __name__ == "__main__":
    main()
