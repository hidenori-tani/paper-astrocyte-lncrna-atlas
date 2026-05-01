"""
Figure 4: F5 multimodal AI framework reveals task-specific modality effectiveness.

Panels:
- 4b: Training data composition (500 lncRNAs by class)
- 4c: Ablation results - Task 1 (Pan-NI vs Negative)
- 4d: Ablation results - Task 3 (DAA-specific vs Global)
- 4e: M5 simple concat vs M6 cross-modal attention comparison
"""
import sys
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
from style import apply_style, save_figure, CLASS_COLORS, SINGLE_COL, DOUBLE_COL

apply_style()
RESULTS_DIR = Path("results/M1")


# ============== 4b: Training data composition ==============
def panel_4b():
    classes = ["DAA-specific", "Global-down", "Pan-UP", "Negative"]
    counts = [100, 100, 50, 250]
    colors = [CLASS_COLORS["DAA_specific"], CLASS_COLORS["Global_down"],
              CLASS_COLORS["Pan_UP"], CLASS_COLORS["negative"]]

    fig, ax = plt.subplots(figsize=(SINGLE_COL, 2.4))
    bars = ax.bar(np.arange(len(classes)), counts, color=colors,
                  edgecolor="black", linewidth=0.4, width=0.65)
    for i, c in enumerate(counts):
        ax.text(i, c + 8, str(c), ha="center", va="bottom", fontsize=7)
    ax.set_xticks(np.arange(len(classes)))
    ax.set_xticklabels(classes, fontsize=7, rotation=15, ha="right")
    ax.set_ylabel("Number of lncRNAs")
    ax.set_ylim(0, 280)
    ax.set_title("a  F5 training set (n=500)", loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig4a_training_composition")
    plt.close()


# ============== 4c: Task 1 ablation ==============
def panel_4c():
    df = pd.read_csv(RESULTS_DIR / "F5_expanded_task1_ablation.csv")
    df = df[df["model"] == "gbc"].copy()
    # Order by AUC ascending
    df = df.sort_values("auc_mean")

    fig, ax = plt.subplots(figsize=(DOUBLE_COL/2 + 0.5, 3.0))
    y = np.arange(len(df))
    aucs = df["auc_mean"].values
    sds = df["auc_std"].values

    # Color: highlight RNA-FM (best individual) and F5 Full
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
    ax.set_title("b  Task 1: Pan-NI vs Negative (n=500)", loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig4b_task1_ablation")
    plt.close()


# ============== 4d: Task 3 ablation ==============
def panel_4d():
    df = pd.read_csv(RESULTS_DIR / "F5_expanded_task3_DAA.csv")
    df = df.sort_values("auc_mean")

    fig, ax = plt.subplots(figsize=(DOUBLE_COL/2 + 0.5, 2.6))
    y = np.arange(len(df))
    aucs = df["auc_mean"].values
    sds = df["auc_std"].values

    colors = []
    for m in df["modality"]:
        if m == "Turnover proxy":
            colors.append("#D55E00")  # highlighted as winner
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
    ax.set_title("c  Task 3: DAA-specific vs Global-down (n=250)\n  Turnover proxy wins (highlighted)",
                 loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig4c_task3_DAA_ablation")
    plt.close()


# ============== 4e: M5 vs M6 (cross-modal attention) ==============
def panel_4e():
    with open(RESULTS_DIR / "M6_colab_result.json") as f:
        m6 = json.load(f)
    fold_aucs = m6["fold_aucs"]
    m6_mean = m6["mean_auc"]
    m6_std = m6["std_auc"]
    m5 = m6["comparison_M5_simple_concat"]

    fig, ax = plt.subplots(figsize=(SINGLE_COL, 2.6))

    # Bar chart: M5 vs M6 mean
    x = [0, 1]
    means = [m5, m6_mean]
    sds = [0.049, m6_std]  # M5 sd from F5_expanded_task1_ablation (gbc + k-mer)
    colors = ["#0072B2", "#D55E00"]
    labels = ["M5\nSimple concat\n(GBC)", "M6\nCross-modal attn\n(fine-tuned)"]
    ax.bar(x, means, yerr=sds, color=colors, edgecolor="black", linewidth=0.4,
           width=0.5, error_kw={"capsize": 3, "elinewidth": 0.6})

    # Plot individual fold dots for M6
    rng = np.random.default_rng(42)
    jitter = rng.uniform(-0.08, 0.08, size=len(fold_aucs))
    ax.scatter(np.full(len(fold_aucs), 1) + jitter, fold_aucs,
               s=18, color="black", alpha=0.7, edgecolors="white", linewidth=0.5)

    ax.axhline(0.5, color="red", linestyle="--", linewidth=0.6, alpha=0.6)
    ax.text(1.4, 0.51, "chance", fontsize=6, color="red")

    # Annotate M5 - M6
    delta = m6_mean - m5
    ax.annotate(f"Δ = {delta:+.3f}", xy=(0.5, 0.7), ha="center",
                fontsize=8, fontweight="bold", color="#D55E00")

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=7)
    ax.set_ylabel("AUC (5-fold CV)")
    ax.set_ylim(0.3, 0.75)
    ax.set_title("d  Simple > Complex at n=500\n(M6 negative result)",
                 loc="left", fontweight="bold", fontsize=9)
    plt.tight_layout()
    save_figure(fig, "Fig4d_M5_vs_M6")
    plt.close()


def main():
    print("Generating Figure 4 panels...")
    panel_4b(); print("  ✓ 4b: Training composition")
    panel_4c(); print("  ✓ 4c: Task 1 ablation")
    panel_4d(); print("  ✓ 4d: Task 3 ablation")
    panel_4e(); print("  ✓ 4e: M5 vs M6")
    print("Done.")


if __name__ == "__main__":
    main()
