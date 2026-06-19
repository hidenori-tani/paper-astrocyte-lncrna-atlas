"""Assemble composite Fig 1-4 for *Gene* from the regenerated 600-dpi panels.

Panels are produced by code/08_figures/*.py with corrected v5-legend letters into
./panels/ . Layout matches the v5_molneuro figure legends
(07_figure_legends_molneuro_styled.md):
  Fig 1: a schematic | b DE counts | c DOWN/UP ratio | d pan-NI heatmap | e MIR4300HG forest
  Fig 2: a GO enrichment | b lncRNA-host network | c conceptual schematic
  Fig 3: a DAA proportion | b supertype heatmap | c volcano | d MIR4300HG by supertype
  Fig 4: a architecture | b training composition | c Task1+Task3 ablation | d simple vs complex
No figure title/caption is baked into the image (captions are supplied separately).
Schematic cells (no baked letter) get an overlaid bold letter.
Output: ./Fig1.tif/.pdf … Fig4.tif/.pdf at 600 dpi.
"""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.image import imread

HERE = Path(__file__).parent
PANELS = HERE / "panels"
DPI = 600

LAYOUTS = {
    "Fig1": {
        "figsize": (7.5, 12.0),
        "grid": (3, 2),
        "cells": [
            {"name": "Fig1a_integration_schematic", "row": 0, "col": 0, "colspan": 2, "letter": "a"},
            {"name": "Fig1b_DE_counts",             "row": 1, "col": 0},
            {"name": "Fig1c_DOWN_UP_ratio",         "row": 1, "col": 1},
            {"name": "Fig1d_panNI_heatmap",         "row": 2, "col": 0},
            {"name": "Fig1e_MIR4300HG_forest",      "row": 2, "col": 1},
        ],
    },
    "Fig2": {
        "figsize": (7.5, 8.5),
        "grid": (2, 2),
        "cells": [
            {"name": "Fig2a_GO_enrichment",                 "row": 0, "col": 0},
            {"name": "Fig2b_lncRNA_host_network",           "row": 0, "col": 1},
            {"name": "Fig3e_reactive_transition_schematic", "row": 1, "col": 0, "colspan": 2, "letter": "c"},
        ],
    },
    "Fig3": {
        "figsize": (7.5, 8.0),
        "grid": (2, 2),
        "cells": [
            {"name": "Fig3a_DAA_proportion",          "row": 0, "col": 0},
            {"name": "Fig3b_supertype_heatmap",       "row": 0, "col": 1},
            {"name": "Fig3c_volcano_DAA",             "row": 1, "col": 0},
            {"name": "Fig3d_MIR4300HG_by_supertype",  "row": 1, "col": 1},
        ],
    },
    "Fig4": {
        "figsize": (7.5, 13.0),
        "grid": (3, 2),
        "cells": [
            {"name": "Fig4overview_F5_architecture", "row": 0, "col": 0, "colspan": 2, "letter": "a"},
            {"name": "Fig4a_training_composition",   "row": 1, "col": 0},
            {"name": "Fig4b_task1_ablation",         "row": 1, "col": 1},
            {"name": "Fig4c_task3_DAA_ablation",     "row": 2, "col": 0},
            {"name": "Fig4d_M5_vs_M6",               "row": 2, "col": 1},
        ],
    },
}


def build(tag, layout):
    rows, cols = layout["grid"]
    fig = plt.figure(figsize=layout["figsize"])
    gs = fig.add_gridspec(rows, cols, hspace=0.12, wspace=0.10,
                          left=0.01, right=0.99, top=0.99, bottom=0.01)
    for c in layout["cells"]:
        png = PANELS / f"{c['name']}.png"
        if not png.exists():
            print(f"  ⚠ missing panel {png.name}")
            continue
        ax = fig.add_subplot(gs[c["row"]:c["row"] + c.get("rowspan", 1),
                                c["col"]:c["col"] + c.get("colspan", 1)])
        ax.imshow(imread(png))
        ax.axis("off")
        if "letter" in c:  # schematic cells carry no baked letter
            ax.text(0.0, 1.0, c["letter"], transform=ax.transAxes,
                    fontsize=13, fontweight="bold", va="top", ha="left")
    fig.patch.set_facecolor("white")
    out_tif = HERE / f"{tag}.tif"
    out_pdf = HERE / f"{tag}.pdf"
    fig.savefig(out_tif, dpi=DPI, format="tiff", facecolor="white",
                pil_kwargs={"compression": "tiff_lzw"})
    fig.savefig(out_pdf, dpi=DPI, facecolor="white")
    plt.close(fig)
    # Flatten RGBA -> RGB on white for print safety
    from PIL import Image
    im = Image.open(out_tif)
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[3])
        bg.save(out_tif, compression="tiff_lzw", dpi=(DPI, DPI))
    # small preview PNG for visual QA
    Image.open(out_tif).convert("RGB").resize(
        (im.size[0] // 6, im.size[1] // 6)).save(HERE / f"_preview_{tag}.png")
    print(f"  ✓ {tag}: {out_tif.name} + {out_pdf.name}")


if __name__ == "__main__":
    print(f"Panels: {PANELS}")
    for tag, layout in LAYOUTS.items():
        build(tag, layout)
    print("Done.")
