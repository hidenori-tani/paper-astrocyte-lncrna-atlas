"""
Schematic figures using matplotlib (no BioRender required):
- Fig 1a: 4-disorder integration schematic
- Fig 2b: pan-NI lncRNA × sense gene network
- Fig 3e: reactive astrocyte transition cartoon
- Fig 4overview: F5 multimodal architecture
"""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Rectangle, Ellipse, Polygon, ConnectionPatch
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe

sys.path.insert(0, str(Path(__file__).parent))
from style import apply_style, save_figure, DISEASE_COLORS, CLASS_COLORS, SINGLE_COL, DOUBLE_COL

apply_style()


# ============== Fig 1a: 4-disorder integration ==============
def fig1a_integration():
    fig, ax = plt.subplots(figsize=(DOUBLE_COL, 3.0))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6)
    ax.axis("off")

    # Disease boxes (left side)
    diseases = [
        ("Alzheimer's\ndisease (AD)", "SEA-AD MTG\n88 donors\n70,009 astrocytes", DISEASE_COLORS["AD"], 5.0),
        ("Amyotrophic lateral\nsclerosis (ALS)", "C9-ALS frontal cortex\n13 donors\n11,618 astrocytes", DISEASE_COLORS["ALS"], 3.5),
        ("Multiple sclerosis\n(MS)", "GSE277430 cortex/WM\n23 samples\n20,089 astrocytes", DISEASE_COLORS["MS"], 2.0),
        ("Major depressive\ndisorder (MDD)", "GSE262854 amygdala\n12 patients pooled\n2,065 astrocytes", DISEASE_COLORS["MDD"], 0.5),
    ]
    for name, info, color, y in diseases:
        # Disease label box
        box = FancyBboxPatch((0.3, y), 2.6, 1.1,
                             boxstyle="round,pad=0.05,rounding_size=0.15",
                             facecolor=color, alpha=0.85, edgecolor="black", linewidth=0.6)
        ax.add_patch(box)
        ax.text(1.6, y + 0.55, name, ha="center", va="center",
                fontsize=8, fontweight="bold", color="white",
                path_effects=[pe.withStroke(linewidth=0.5, foreground="black")])

        # Info box
        info_box = FancyBboxPatch((3.2, y), 3.5, 1.1,
                                  boxstyle="round,pad=0.05,rounding_size=0.1",
                                  facecolor="white", edgecolor=color, linewidth=1.0)
        ax.add_patch(info_box)
        ax.text(4.95, y + 0.55, info, ha="center", va="center", fontsize=7)

        # Arrow to integration
        ax.annotate("", xy=(9.5, 3.0), xytext=(6.85, y + 0.55),
                    arrowprops=dict(arrowstyle="->", color=color, lw=1.0, alpha=0.7))

    # Central integrated box
    integ_box = FancyBboxPatch((9.7, 1.8), 3.9, 2.4,
                                boxstyle="round,pad=0.1,rounding_size=0.25",
                                facecolor="#222222", edgecolor="black", linewidth=1.0)
    ax.add_patch(integ_box)
    ax.text(11.65, 3.6, "Cross-disorder\nintegration", ha="center", va="center",
            fontsize=10, fontweight="bold", color="white")
    ax.text(11.65, 2.8, "103,781 astrocytes\n136 donors", ha="center", va="center",
            fontsize=9, color="#FFD700")
    ax.text(11.65, 2.1, "lncRNA pan-NI atlas", ha="center", va="center",
            fontsize=8, color="white", style="italic")

    plt.tight_layout()
    save_figure(fig, "Fig1a_integration_schematic")
    plt.close()


# ============== Fig 2b: pan-NI lncRNA × sense gene network ==============
def fig2b_network():
    fig, ax = plt.subplots(figsize=(DOUBLE_COL, 5.0))
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")

    # 14 sense genes from GO enrichment
    sense_genes = [
        "ARHGAP5", "UFL1", "NCK1", "RAP2C", "GNA14",
        "ZFHX4", "ZFPM2", "PKN2", "PAXBP1", "MEF2C",
        "RASSF8", "LIFR", "FZD4", "PTPRG"
    ]
    # Functional groups (from GO analysis)
    fn_groups = {
        "ARHGAP5": "Cell motility / RhoGAP",
        "NCK1": "Cell motility / SH3 adaptor",
        "PKN2": "Cell motility / kinase",
        "RAP2C": "Cell motility / GTPase",
        "GNA14": "Cell motility / G-protein",
        "RASSF8": "Cell motility / RAS effector",
        "FZD4": "Wnt receptor",
        "LIFR": "JAK-STAT3 inflammation",
        "PTPRG": "Tyrosine phosphatase",
        "MEF2C": "Transcription factor / MDD GWAS",
        "ZFHX4": "Transcription factor",
        "ZFPM2": "GATA cofactor",
        "PAXBP1": "PAX-binding",
        "UFL1": "UFM1 ligase",
    }
    # Place sense genes in outer circle
    n = len(sense_genes)
    angles = np.linspace(np.pi / 2, np.pi / 2 + 2*np.pi, n, endpoint=False)
    R_outer = 1.05
    R_inner = 0.55  # for lncRNA names

    for i, (gene, ang) in enumerate(zip(sense_genes, angles)):
        # Sense gene (outer)
        x_o, y_o = R_outer * np.cos(ang), R_outer * np.sin(ang)
        # antisense lncRNA (inner)
        x_i, y_i = R_inner * np.cos(ang), R_inner * np.sin(ang)

        # Connection line (gradient effect via two arrows)
        ax.plot([x_i, x_o], [y_i, y_o], color="#999999", linewidth=0.6, alpha=0.6, zorder=1)

        # Color by functional group (motility = blue, inflammation = orange, TF = green)
        fn = fn_groups.get(gene, "")
        if "motility" in fn or "GTPase" in fn:
            color = "#0072B2"  # blue
        elif "inflammation" in fn or "Wnt" in fn:
            color = "#D55E00"  # orange
        elif "Transcription" in fn or "GATA" in fn:
            color = "#009E73"  # green
        else:
            color = "#666666"  # gray

        # Sense gene circle
        circ = Circle((x_o, y_o), 0.10, facecolor=color, edgecolor="black", linewidth=0.5, zorder=3)
        ax.add_patch(circ)
        # Text near sense gene (radially outward)
        text_r = R_outer + 0.16
        tx, ty = text_r * np.cos(ang), text_r * np.sin(ang)
        # Adjust text rotation/alignment based on angle
        ha = "left" if np.cos(ang) > 0.05 else ("right" if np.cos(ang) < -0.05 else "center")
        va = "center"
        ax.text(tx, ty, gene, ha=ha, va=va, fontsize=7, fontweight="bold")

        # antisense lncRNA circle
        is_dt = gene in ["FZD4", "NCK1"]
        suffix = "-DT" if is_dt else "-AS1"
        circ2 = Circle((x_i, y_i), 0.07, facecolor="white", edgecolor=color, linewidth=1.0, zorder=3)
        ax.add_patch(circ2)
        # Show lncRNA name inside or labeled
        # Skip text inside circle to avoid clutter

    # Center label
    ax.text(0, 0.05, "Pan-NI core\nlncRNAs", ha="center", va="center",
            fontsize=9, fontweight="bold")
    ax.text(0, -0.18, "(antisense / divergent)", ha="center", va="center",
            fontsize=7, style="italic", color="#666666")

    # Legend
    handles = [
        Circle((0, 0), 0.1, facecolor="#0072B2", edgecolor="black", linewidth=0.5),
        Circle((0, 0), 0.1, facecolor="#D55E00", edgecolor="black", linewidth=0.5),
        Circle((0, 0), 0.1, facecolor="#009E73", edgecolor="black", linewidth=0.5),
        Circle((0, 0), 0.1, facecolor="#666666", edgecolor="black", linewidth=0.5),
    ]
    labels = ["Motility / GTPase", "Inflammation / Wnt", "Transcription factor", "Other"]
    ax.legend(handles, labels, loc="lower center", ncol=4,
              bbox_to_anchor=(0.5, -0.05), fontsize=7, frameon=False)

    ax.set_title("b  Pan-NI antisense lncRNAs and their host gene partners",
                 loc="left", fontweight="bold", fontsize=10, pad=12)
    plt.tight_layout()
    save_figure(fig, "Fig2b_lncRNA_host_network")
    plt.close()


# ============== Fig 3 schematic: Reactive astrocyte transition ==============
def fig3_schematic():
    fig, ax = plt.subplots(figsize=(DOUBLE_COL, 3.5))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6)
    ax.axis("off")

    # Left: Homeostatic astrocyte
    # Cell body
    cell1 = Ellipse((2.5, 3.0), 1.6, 1.2, facecolor="#9ED9CC", edgecolor="black", linewidth=0.8, alpha=0.9, zorder=2)
    ax.add_patch(cell1)
    # Processes (radiating fine lines)
    for ang in np.linspace(0, 2*np.pi, 14, endpoint=False):
        x_end = 2.5 + 1.3 * np.cos(ang)
        y_end = 3.0 + 0.95 * np.sin(ang)
        x_mid = 2.5 + 0.85 * np.cos(ang)
        y_mid = 3.0 + 0.65 * np.sin(ang)
        ax.plot([2.5, x_mid, x_end], [3.0, y_mid, y_end], color="#5DA399",
                linewidth=1.0, alpha=0.7, zorder=1, solid_capstyle="round")
    ax.text(2.5, 3.0, "Astro_2\n(homeostatic)", ha="center", va="center", fontsize=8, fontweight="bold")
    ax.text(2.5, 1.4, "Healthy cortex", ha="center", fontsize=8, color="#5DA399", fontweight="bold")
    ax.text(2.5, 0.9, "Branched processes\n  Pan-NI lncRNAs intact\n  MIR4300HG normal",
            ha="center", va="top", fontsize=7, color="#444444")

    # Right: Reactive (DAA) astrocyte
    cell2 = Ellipse((11.5, 3.0), 1.8, 1.4, facecolor="#F4A582", edgecolor="black", linewidth=0.8, alpha=0.9, zorder=2)
    ax.add_patch(cell2)
    # Retracted/stubby processes
    for ang in np.linspace(0, 2*np.pi, 8, endpoint=False):
        x_end = 11.5 + 1.05 * np.cos(ang)
        y_end = 3.0 + 0.85 * np.sin(ang)
        ax.plot([11.5, x_end], [3.0, y_end], color="#B45F3A",
                linewidth=1.5, alpha=0.85, zorder=1, solid_capstyle="round")
    ax.text(11.5, 3.0, "Astro_6-SEAAD\n(DAA)", ha="center", va="center", fontsize=8, fontweight="bold")
    ax.text(11.5, 1.4, "Disease cortex (1.77× expansion)", ha="center", fontsize=8, color="#B45F3A", fontweight="bold")
    ax.text(11.5, 0.9, "Process retraction\n  ARHGAP5-AS1, LIFR-AS1 down (global)\n  RMST, LINC01515 down (DAA-specific)",
            ha="center", va="top", fontsize=7, color="#444444")

    # Big arrow in middle showing transition
    arrow = FancyArrowPatch((4.5, 3.0), (9.5, 3.0),
                             arrowstyle="-|>", mutation_scale=30,
                             linewidth=2.0, color="#444444")
    ax.add_patch(arrow)
    ax.text(7.0, 4.3, "Reactive transition", ha="center", fontsize=9, fontweight="bold")
    ax.text(7.0, 3.7, "Loss of homeostatic\nlncRNA regulation", ha="center", fontsize=7, color="#666666", style="italic")

    # Top labels
    ax.text(2.5, 5.5, "HOMEOSTATIC", ha="center", fontsize=9, fontweight="bold", color="#5DA399",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#E0F4F0", edgecolor="#5DA399"))
    ax.text(11.5, 5.5, "REACTIVE / DAA", ha="center", fontsize=9, fontweight="bold", color="#B45F3A",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#FCE5D8", edgecolor="#B45F3A"))

    plt.tight_layout()
    save_figure(fig, "Fig3e_reactive_transition_schematic")
    plt.close()


# ============== Fig 4 architecture: F5 multimodal AI ==============
def fig4_architecture():
    fig, ax = plt.subplots(figsize=(DOUBLE_COL, 4.5))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")

    # ==== Input layer (left) ====
    ax.text(2.0, 7.5, "Input modalities", ha="center", fontsize=9, fontweight="bold")

    # Modality 1: Sequence
    seq_box = FancyBboxPatch((0.3, 5.4), 3.4, 1.2,
                              boxstyle="round,pad=0.05,rounding_size=0.15",
                              facecolor="#0072B2", alpha=0.85, edgecolor="black", linewidth=0.6)
    ax.add_patch(seq_box)
    ax.text(2.0, 6.3, "1. Sequence", ha="center", fontsize=8, fontweight="bold", color="white")
    ax.text(2.0, 5.85, "RNA-FM (frozen + last 2 layers)", ha="center", fontsize=7, color="white")
    ax.text(2.0, 5.55, "640-dim mean-pooled embeddings", ha="center", fontsize=6.5, color="white", style="italic")

    # Modality 2: Structure
    struct_box = FancyBboxPatch((0.3, 3.7), 3.4, 1.2,
                                 boxstyle="round,pad=0.05,rounding_size=0.15",
                                 facecolor="#56B4E9", alpha=0.85, edgecolor="black", linewidth=0.6)
    ax.add_patch(struct_box)
    ax.text(2.0, 4.6, "2. Structure", ha="center", fontsize=8, fontweight="bold", color="white")
    ax.text(2.0, 4.15, "ViennaRNA RNAfold", ha="center", fontsize=7, color="white")
    ax.text(2.0, 3.85, "MFE, paired ratio (4 features)", ha="center", fontsize=6.5, color="white", style="italic")

    # Modality 3: Turnover
    turn_box = FancyBboxPatch((0.3, 2.0), 3.4, 1.2,
                               boxstyle="round,pad=0.05,rounding_size=0.15",
                               facecolor="#D55E00", alpha=0.85, edgecolor="black", linewidth=0.6)
    ax.add_patch(turn_box)
    ax.text(2.0, 2.9, "3. Turnover proxy", ha="center", fontsize=8, fontweight="bold", color="white")
    ax.text(2.0, 2.45, "GC content + log-length", ha="center", fontsize=7, color="white")
    ax.text(2.0, 2.15, "(BRIC-seq motivated)", ha="center", fontsize=6.5, color="white", style="italic")

    # ==== Fusion (middle) ====
    ax.text(7.0, 7.5, "Fusion", ha="center", fontsize=9, fontweight="bold")

    # Two paths shown
    # M5 simple concat
    m5_box = FancyBboxPatch((5.5, 4.6), 3.0, 1.2,
                             boxstyle="round,pad=0.05,rounding_size=0.15",
                             facecolor="#999999", alpha=0.85, edgecolor="black", linewidth=0.6)
    ax.add_patch(m5_box)
    ax.text(7.0, 5.5, "M5: Feature concat", ha="center", fontsize=8, fontweight="bold", color="white")
    ax.text(7.0, 5.05, "+ GradientBoosting", ha="center", fontsize=7, color="white")
    ax.text(7.0, 4.75, "(simple, n=500 OK)", ha="center", fontsize=6.5, color="white", style="italic")

    # M6 cross-modal attention
    m6_box = FancyBboxPatch((5.5, 2.6), 3.0, 1.2,
                             boxstyle="round,pad=0.05,rounding_size=0.15",
                             facecolor="#666666", alpha=0.85, edgecolor="black", linewidth=0.6)
    ax.add_patch(m6_box)
    ax.text(7.0, 3.5, "M6: Cross-modal attn", ha="center", fontsize=8, fontweight="bold", color="white")
    ax.text(7.0, 3.05, "+ fine-tuning RNA-FM", ha="center", fontsize=7, color="white")
    ax.text(7.0, 2.75, "(complex, overfits at n=500)", ha="center", fontsize=6.5, color="white", style="italic")

    # ==== Output (right) ====
    ax.text(12.0, 7.5, "Output", ha="center", fontsize=9, fontweight="bold")
    out_box = FancyBboxPatch((10.4, 3.6), 3.2, 1.2,
                              boxstyle="round,pad=0.05,rounding_size=0.15",
                              facecolor="#222222", edgecolor="black", linewidth=0.8)
    ax.add_patch(out_box)
    ax.text(12.0, 4.5, "Classifier head", ha="center", fontsize=8, fontweight="bold", color="white")
    ax.text(12.0, 4.05, "Pan-NI vs Negative", ha="center", fontsize=7, color="white")
    ax.text(12.0, 3.75, "DAA-specific vs Global", ha="center", fontsize=7, color="#FFD700")

    # ==== Arrows ====
    # Inputs → fusion
    for y_in, y_out in [(6.0, 5.2), (4.3, 5.2), (2.6, 5.2)]:
        ax.annotate("", xy=(5.5, y_out), xytext=(3.7, y_in),
                    arrowprops=dict(arrowstyle="->", color="black", lw=0.8))
    for y_in, y_out in [(6.0, 3.2), (4.3, 3.2), (2.6, 3.2)]:
        ax.annotate("", xy=(5.5, y_out), xytext=(3.7, y_in),
                    arrowprops=dict(arrowstyle="->", color="black", lw=0.6, alpha=0.5))

    # Fusion → output
    ax.annotate("", xy=(10.4, 4.5), xytext=(8.5, 5.2),
                arrowprops=dict(arrowstyle="->", color="black", lw=1.0))
    ax.annotate("", xy=(10.4, 4.0), xytext=(8.5, 3.2),
                arrowprops=dict(arrowstyle="->", color="black", lw=0.8, alpha=0.5))

    # Result annotations
    ax.text(9.5, 5.6, "AUC 0.598", ha="center", fontsize=7, color="#0072B2", fontweight="bold")
    ax.text(9.5, 2.6, "AUC 0.479", ha="center", fontsize=7, color="#D55E00", fontweight="bold")

    # Title
    ax.text(7.0, 0.6, "F5 multimodal architecture: identity captured by sequence,\nstate transition captured by turnover dynamics",
            ha="center", fontsize=8, style="italic", color="#444444")

    plt.tight_layout()
    save_figure(fig, "Fig4overview_F5_architecture")
    plt.close()


def main():
    print("Generating schematic figures (matplotlib only)...")
    fig1a_integration(); print("  ✓ Fig 1a: 4-disorder integration schematic")
    fig2b_network(); print("  ✓ Fig 2b: pan-NI lncRNA × host gene network")
    fig3_schematic(); print("  ✓ Fig 3e: reactive astrocyte transition")
    fig4_architecture(); print("  ✓ Fig 4 overview: F5 multimodal architecture")
    print("Done.")


if __name__ == "__main__":
    main()
