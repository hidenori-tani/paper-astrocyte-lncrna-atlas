"""
Figure 2: Pan-NI lncRNAs target astrocyte-neuron contact and motility regulators.

Panel:
- 2a: g:Profiler enrichment dot plot (sense gene functional enrichment)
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


def panel_2a():
    df = pd.read_csv(RESULTS_DIR / "pan_NI_sense_genes_enrichment.csv")
    # Top hits per source
    df = df.sort_values("p_value")
    # Pick representative top results across sources (max 12 for readability)
    keep = df.head(12).copy()
    keep["log_p"] = -np.log10(keep["p_value"])
    keep["term_short"] = keep["term_name"].str.slice(0, 50)

    # Sort for plotting (highest -log p at top)
    keep = keep.sort_values("log_p", ascending=True)

    fig, ax = plt.subplots(figsize=(DOUBLE_COL, 3.5))
    sources = keep["source"].unique()
    color_map = {
        "GO:BP": "#0072B2",
        "GO:MF": "#56B4E9",
        "GO:CC": "#009E73",
        "KEGG": "#CC79A7",
        "REAC": "#E69F00",
        "WP": "#D55E00",
        "TF": "#666666",
        "MIRNA": "#F0E442",
        "HPA": "#999999",
        "CORUM": "#222222",
    }

    y = np.arange(len(keep))
    sizes = (keep["intersection_size"] / keep["intersection_size"].max() * 200) + 30

    for src in sources:
        mask = keep["source"] == src
        ax.scatter(keep.loc[mask, "log_p"], y[mask],
                   s=sizes[mask], c=color_map.get(src, "gray"),
                   edgecolors="black", linewidths=0.5, alpha=0.85, label=src)

    ax.set_yticks(y)
    ax.set_yticklabels(keep["term_short"].values, fontsize=7)
    ax.set_xlabel("−log₁₀(adjusted P)")
    ax.axvline(-np.log10(0.05), color="red", linestyle="--", linewidth=0.6, alpha=0.6)
    ax.text(-np.log10(0.05) + 0.05, len(y) - 0.5, "FDR=0.05", fontsize=6, color="red")

    ax.legend(loc="lower right", fontsize=6, title="Source", title_fontsize=6)

    # Bubble size legend
    handles_size = []
    for n in [3, 5, 7]:
        handles_size.append(plt.scatter([], [], s=(n/keep["intersection_size"].max()*200)+30,
                                         color="gray", edgecolors="black", linewidths=0.4))
    ax.legend(handles=handles_size, labels=["3", "5", "7"], loc="upper right",
              title="Genes", title_fontsize=6, fontsize=6, scatterpoints=1)

    ax.set_title("a  Pan-NI sense gene enrichment (g:Profiler)", loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig2a_GO_enrichment")
    plt.close()


def main():
    print("Generating Figure 2 panels...")
    panel_2a(); print("  ✓ 2a: GO enrichment dot plot")
    print("Done.")


if __name__ == "__main__":
    main()
