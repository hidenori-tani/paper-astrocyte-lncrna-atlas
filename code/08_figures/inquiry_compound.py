"""
Compound figure generation for Cell Systems pre-submission inquiry.

Assembles individual panels (already generated in manuscript/v1_draft/figures/)
into 4 compound figures, one per Figure 1-4, formatted for inquiry submission.

Usage:
    cd /Users/tanihidenori/claude-work/research/paper-lncRNA-Brain
    python3 code/08_figures/inquiry_compound.py

Output:
    submission/02_cell_systems_inquiry/figures/
        Figure_1_compound.{png,pdf}
        Figure_2_compound.{png,pdf}
        Figure_3_compound.{png,pdf}
        Figure_4_compound.{png,pdf}
        all_figures.pdf  (combined PDF for email attachment)
"""
import sys
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.image import imread
from matplotlib.backends.backend_pdf import PdfPages

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
PANEL_DIR = REPO_ROOT / "manuscript/v1_draft/figures"
OUT_DIR = REPO_ROOT / "submission/02_cell_systems_inquiry/figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def load_panel(name):
    """Load a PNG panel."""
    path = PANEL_DIR / f"{name}.png"
    if not path.exists():
        print(f"  ⚠️  Missing: {path.name}")
        return None
    return imread(path)


def assemble_compound(fig_number, layout):
    """
    Assemble a compound figure from individual panels.

    layout: dict with keys like 'gridspec' (rows, cols) and 'panels'
            (list of dicts with 'name', 'row', 'col', 'rowspan', 'colspan')
    """
    rows, cols = layout["gridspec"]
    fig = plt.figure(figsize=(layout.get("figsize", (10, 11))))
    gs = fig.add_gridspec(rows, cols, hspace=0.20, wspace=0.18)

    for p in layout["panels"]:
        img = load_panel(p["name"])
        if img is None:
            continue
        rs = p.get("rowspan", 1)
        cs = p.get("colspan", 1)
        ax = fig.add_subplot(gs[p["row"]:p["row"] + rs, p["col"]:p["col"] + cs])
        ax.imshow(img)
        ax.axis("off")

    fig.suptitle(layout["title"], fontsize=13, fontweight="bold", y=0.995, ha="left", x=0.02)

    out_png = OUT_DIR / f"Figure_{fig_number}_compound.png"
    out_pdf = OUT_DIR / f"Figure_{fig_number}_compound.pdf"
    fig.savefig(out_png, dpi=200, bbox_inches="tight")
    fig.savefig(out_pdf, bbox_inches="tight")
    plt.close(fig)
    print(f"  ✓ Figure {fig_number} → {out_png.name} + .pdf")
    return out_pdf


def main():
    print(f"Source panels: {PANEL_DIR}")
    print(f"Output dir:    {OUT_DIR}\n")

    # ---- Figure 1: Cross-disorder atlas ----
    fig1_layout = {
        "title": "Figure 1. Cross-disorder atlas of human cortical astrocyte lncRNAs.",
        "figsize": (11, 12),
        "gridspec": (3, 2),
        "panels": [
            {"name": "Fig1a_integration_schematic", "row": 0, "col": 0, "colspan": 2},
            {"name": "Fig1b_DE_counts",             "row": 1, "col": 0},
            {"name": "Fig1c_DOWN_UP_ratio",         "row": 1, "col": 1},
            {"name": "Fig1d_panNI_heatmap",         "row": 2, "col": 0, "colspan": 2},
        ],
    }
    f1 = assemble_compound(1, fig1_layout)

    # ---- Figure 2: Functional enrichment ----
    fig2_layout = {
        "title": "Figure 2. Pan-neuroinflammation lncRNAs target astrocyte-neuron contact and motility regulators.",
        "figsize": (12, 6),
        "gridspec": (1, 2),
        "panels": [
            {"name": "Fig2a_GO_enrichment",       "row": 0, "col": 0},
            {"name": "Fig2b_lncRNA_host_network", "row": 0, "col": 1},
        ],
    }
    f2 = assemble_compound(2, fig2_layout)

    # ---- Figure 3: DAA-specific vs Global ----
    fig3_layout = {
        "title": "Figure 3. Two molecular regimes: DAA-specific reactive markers vs globally-suppressed lncRNAs.",
        "figsize": (10, 9),
        "gridspec": (2, 1),
        "panels": [
            {"name": "Fig3c_volcano_DAA",             "row": 0, "col": 0},
            {"name": "Fig3d_MIR4300HG_by_supertype",  "row": 1, "col": 0},
        ],
    }
    f3 = assemble_compound(3, fig3_layout)

    # ---- Figure 4: F5 multimodal AI ----
    fig4_layout = {
        "title": "Figure 4. F5 multimodal AI framework reveals task-specific modality effectiveness.",
        "figsize": (12, 12),
        "gridspec": (3, 2),
        "panels": [
            {"name": "Fig4overview_F5_architecture", "row": 0, "col": 0, "colspan": 2},
            {"name": "Fig4b_task1_ablation",         "row": 1, "col": 0},
            {"name": "Fig4c_task3_DAA_ablation",     "row": 1, "col": 1},
            {"name": "Fig4d_M5_vs_M6",               "row": 2, "col": 0, "colspan": 2},
        ],
    }
    f4 = assemble_compound(4, fig4_layout)

    # ---- Combined PDF for email attachment (using pypdf merger) ----
    combined_pdf = OUT_DIR / "all_figures.pdf"
    from pypdf import PdfWriter, PdfReader
    writer = PdfWriter()
    for pdf in [f1, f2, f3, f4]:
        if pdf is None or not pdf.exists():
            continue
        reader = PdfReader(pdf)
        for page in reader.pages:
            writer.add_page(page)
    with open(combined_pdf, "wb") as fp:
        writer.write(fp)
    print(f"\n✓ Combined PDF: {combined_pdf}")
    print(f"  Pages: 4 (one per main figure)")


if __name__ == "__main__":
    main()
