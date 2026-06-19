#!/usr/bin/env python3
"""Build the Graphical Abstract for the Glia submission.

Primary output: PDF (vector, editorial standard)
Secondary outputs: PNG (preview), TIFF/LZW (raster fallback)
Canvas: 6 × 6 inches (Wiley GA standard square ratio, enlarged for clearance)

Design philosophy — overlap-proof:
    * `FancyBboxPatch` boxes use `pad=0` so the declared (x, y, w, h)
      matches the rendered extent exactly. Earlier versions used pad=0.015,
      which silently expanded every box outward by 0.015 in both directions
      and produced subtle visual collisions with adjacent text and arrows.
    * Every adjacent pair of elements (box ↔ text, box ↔ arrow, text ↔
      arrow tip) has ≥ 0.025 canvas-unit clearance (≥ 4.5 mm at 6 inches),
      well above any font's vertical extent at the sizes used here.
    * Each Y zone is occupied by a single semantic element class
      (text-only, box-only, arrow-only). No text shares a band with arrows.

Y zones (canvas-fraction, top → bottom):
    0.95–1.00   Title line 1
    0.91–0.94   Title line 2
    0.78–0.86   Four disorder boxes (h = 0.080)
    0.65–0.76   Convergence arrows (whitespace)
    0.49–0.63   Integration node (h = 0.140)
    0.41–0.47   Down arrow (whitespace)
    0.33–0.40   pan-NI lncRNAs chip (h = 0.075)
    0.27–0.32   Splitter arrows (whitespace)
    0.12–0.26   Class boxes (h = 0.140)
    0.08–0.11   Class subtitles
    0.00–0.07   Bottom callout (h = 0.075)
"""

from __future__ import annotations
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

ROOT = Path("/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain")
V4 = ROOT / "manuscript/v4_glia"
SUB = ROOT / "submission/04_glia_submission"

# Canvas — 6 × 6 inches at 300 dpi → 1800 × 1800 px
FIG_W = 6.0
FIG_H = 6.0
DPI = 300

# Colorblind-safe palette
NAVY = "#1f3a5f"
TEAL = "#0d8c8a"
ORANGE = "#e07b00"
GREY_LIGHT = "#e8eaed"
GREY_MID = "#9aa0a6"
GREY_DARK = "#5f6368"
INK = "#202124"
WHITE = "#ffffff"
DAA_COL = "#c9590f"
GLOBAL_COL = "#1668a6"

FONT = "DejaVu Sans"

# Box pad = 0 → declared (x, y, w, h) matches rendered extent exactly
BOX_STYLE = "round,pad=0,rounding_size=0.018"


# --------------------------------------------------------------------------
# Drawing primitives
# --------------------------------------------------------------------------


def rounded_box(ax, x, y, w, h, color, edgecolor="none", linewidth=0):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=BOX_STYLE,
        facecolor=color,
        edgecolor=edgecolor,
        linewidth=linewidth,
    )
    ax.add_patch(box)


def add_text(ax, x, y, text, *, fontsize, color=INK, weight="normal",
             style="normal", ha="center", va="center"):
    ax.text(
        x, y, text,
        ha=ha, va=va,
        fontsize=fontsize, fontweight=weight, fontstyle=style,
        color=color, family=FONT,
    )


def add_arrow(ax, x0, y0, x1, y1, color=GREY_MID, lw=1.4, scale=14):
    arrow = FancyArrowPatch(
        (x0, y0), (x1, y1),
        arrowstyle="-|>",
        mutation_scale=scale,
        color=color,
        linewidth=lw,
        shrinkA=0, shrinkB=0,
    )
    ax.add_patch(arrow)


# --------------------------------------------------------------------------
# Main composition
# --------------------------------------------------------------------------


def build_figure() -> plt.Figure:
    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()

    # ───────────────────────────────────────────────────────────────────
    # ZONE A (0.91–1.00) — Title
    # ───────────────────────────────────────────────────────────────────
    add_text(ax, 0.5, 0.970, "Astrocyte lncRNA atlas",
             fontsize=18, weight="bold", color=INK)
    add_text(ax, 0.5, 0.925, "across four neuroinflammatory disorders",
             fontsize=11.5, color=GREY_DARK)

    # Clearance below subtitle (0.925 − text half-height ≈ 0.917) vs
    # disorder box top (0.860): 0.057 — generous.

    # ───────────────────────────────────────────────────────────────────
    # ZONE B (0.78–0.86) — Four disorder boxes (h = 0.080)
    # ───────────────────────────────────────────────────────────────────
    disorders = ["AD", "ALS", "MS", "MDD"]
    h_d = 0.080
    w_d = 0.16
    gap = 0.025
    total_w = 4 * w_d + 3 * gap
    x0 = (1 - total_w) / 2
    y_d_bottom = 0.780
    y_d_top = y_d_bottom + h_d  # 0.860

    box_centers_x = []
    for i, lab in enumerate(disorders):
        bx = x0 + i * (w_d + gap)
        rounded_box(ax, bx, y_d_bottom, w_d, h_d, NAVY)
        add_text(ax, bx + w_d / 2, y_d_bottom + h_d / 2, lab,
                 fontsize=15, weight="bold", color=WHITE)
        box_centers_x.append(bx + w_d / 2)

    # ───────────────────────────────────────────────────────────────────
    # ZONE C (0.65–0.76) — Convergence arrows (PURE WHITESPACE)
    #   Arrow head at mutation_scale=12 has a vertical extent of ~ 0.020
    #   in canvas units, so the tip endpoint must sit ≥ 0.025 above the
    #   target box edge to leave a visible gap.
    #   Start: 0.755 (0.025 below box bottom 0.780)
    #   Tip:   0.685 (0.055 above integration top 0.630)
    # ───────────────────────────────────────────────────────────────────
    for cx in box_centers_x:
        add_arrow(ax, cx, 0.755, 0.5, 0.685,
                  color=GREY_MID, lw=1.4, scale=12)

    # ───────────────────────────────────────────────────────────────────
    # ZONE D (0.49–0.63) — Integration node (h = 0.140)
    # ───────────────────────────────────────────────────────────────────
    int_x, int_w = 0.06, 0.88
    int_y, int_h = 0.490, 0.140
    rounded_box(ax, int_x, int_y, int_w, int_h, TEAL)
    # Title in upper third of the box (well separated from subtitle)
    add_text(ax, 0.5, int_y + int_h * 0.72, "snRNA-seq integration",
             fontsize=14, weight="bold", color=WHITE)
    # Subtitle in lower third (consolidated single line, generous gap)
    add_text(ax, 0.5, int_y + int_h * 0.30,
             "97,692 cortical astrocytes  ·  136 donors",
             fontsize=11, style="italic", color=WHITE)
    # Centre gap between the two text lines = int_h * 0.42 = 0.0588
    # Half-height of 14pt at 6": ≈ 0.0136; half of 11pt: ≈ 0.0107
    # Vertical clearance between text edges = 0.0588 − 0.0136 − 0.0107 = 0.0345 ✓

    # ───────────────────────────────────────────────────────────────────
    # ZONE E (0.41–0.47) — Down arrow (PURE WHITESPACE)
    #   Start: 0.465 (0.025 below integration bottom 0.490)
    #   Tip:   0.430 (0.025 above chip top 0.405)
    #   Reduced mutation_scale to 14 to keep arrow head inside zone.
    # ───────────────────────────────────────────────────────────────────
    add_arrow(ax, 0.5, 0.465, 0.5, 0.430,
              color=GREY_MID, lw=1.6, scale=14)

    # ───────────────────────────────────────────────────────────────────
    # ZONE F (0.33–0.40) — pan-NI lncRNA chip (h = 0.075)
    # ───────────────────────────────────────────────────────────────────
    chip_x, chip_y, chip_w, chip_h = 0.06, 0.330, 0.88, 0.075
    rounded_box(ax, chip_x, chip_y, chip_w, chip_h, ORANGE)
    add_text(ax, 0.5, chip_y + chip_h / 2,
             "30 pan-neuroinflammation lncRNAs",
             fontsize=13, weight="bold", color=WHITE)

    # ───────────────────────────────────────────────────────────────────
    # ZONE G (0.27–0.32) — Splitter arrows (PURE WHITESPACE)
    #   Start: 0.305 (0.025 below chip bottom 0.330)
    #   Tip:   0.285 (0.025 above class box top 0.260)
    #   Reduced mutation_scale to 13 to keep head clear of class box.
    # ───────────────────────────────────────────────────────────────────
    add_arrow(ax, 0.38, 0.305, 0.25, 0.285,
              color=DAA_COL, lw=1.6, scale=13)
    add_arrow(ax, 0.62, 0.305, 0.75, 0.285,
              color=GLOBAL_COL, lw=1.6, scale=13)

    # ───────────────────────────────────────────────────────────────────
    # ZONE H (0.135–0.27) — Class boxes (h = 0.135) — TWO lines each
    # ───────────────────────────────────────────────────────────────────
    cls_y, cls_h = 0.135, 0.135
    daa_x, daa_w = 0.04, 0.44
    glb_x, glb_w = 0.52, 0.44

    rounded_box(ax, daa_x, cls_y, daa_w, cls_h, DAA_COL)
    add_text(ax, daa_x + daa_w / 2, cls_y + cls_h * 0.72,
             "DAA-specific class",
             fontsize=12, weight="bold", color=WHITE)
    add_text(ax, daa_x + daa_w / 2, cls_y + cls_h * 0.30,
             "RMST  ·  LINC01515  ·  MEF2C-AS1",
             fontsize=9.5, style="italic", color=WHITE)

    rounded_box(ax, glb_x, cls_y, glb_w, cls_h, GLOBAL_COL)
    add_text(ax, glb_x + glb_w / 2, cls_y + cls_h * 0.72,
             "Globally-suppressed class",
             fontsize=12, weight="bold", color=WHITE)
    add_text(ax, glb_x + glb_w / 2, cls_y + cls_h * 0.30,
             "LIFR-AS1  ·  ARHGAP5-AS1",
             fontsize=10.5, style="italic", color=WHITE)

    # ───────────────────────────────────────────────────────────────────
    # ZONE I (0.095–0.13) — Class subtitles
    #   Class box bottom = 0.135 → subtitle center at 0.110 → text top
    #   ≈ 0.121, leaving ~ 0.014 clearance to box bottom.
    # ───────────────────────────────────────────────────────────────────
    sub_y = 0.110
    add_text(ax, daa_x + daa_w / 2, sub_y,
             "Reactive state transition markers",
             fontsize=9, color=INK)
    add_text(ax, glb_x + glb_w / 2, sub_y,
             "Pan-disease astrocyte stress",
             fontsize=9, color=INK)

    # ───────────────────────────────────────────────────────────────────
    # ZONE J (0.005–0.085) — Bottom callout (h = 0.080)
    # Two lines fit comfortably with > 0.012 clearance to each box edge.
    # ───────────────────────────────────────────────────────────────────
    cb_x, cb_y, cb_w, cb_h = 0.04, 0.005, 0.92, 0.080
    callout = FancyBboxPatch(
        (cb_x, cb_y), cb_w, cb_h,
        boxstyle=BOX_STYLE,
        facecolor=GREY_LIGHT,
        edgecolor=GREY_MID,
        linewidth=1.0,
    )
    ax.add_patch(callout)
    add_text(ax, 0.5, cb_y + cb_h * 0.70,
             "Turnover proxies  >  sequence embeddings",
             fontsize=11, weight="bold", color=INK)
    add_text(ax, 0.5, cb_y + cb_h * 0.28,
             "AUC 0.64 (turnover)   vs   0.44 (RNA-FM)   for DAA-state prediction",
             fontsize=8.5, style="italic", color=GREY_DARK)

    return fig


def main():
    fig = build_figure()

    pdf_path = SUB / "graphical_abstract.pdf"
    fig.savefig(str(pdf_path), format="pdf", bbox_inches=None, pad_inches=0)

    png_path = SUB / "graphical_abstract.png"
    fig.savefig(str(png_path), dpi=DPI, format="png", bbox_inches=None, pad_inches=0)
    plt.close(fig)

    img = Image.open(str(png_path))
    if img.mode != "RGB":
        img = img.convert("RGB")
    tif_path = SUB / "graphical_abstract.tif"
    img.save(str(tif_path), format="TIFF", compression="tiff_lzw", dpi=(DPI, DPI))

    print(f"✅ PDF (primary):  {pdf_path} ({pdf_path.stat().st_size/1024:.1f} KB)")
    print(f"✅ PNG (preview):  {png_path} ({img.size[0]} × {img.size[1]} px, {png_path.stat().st_size/1024:.1f} KB)")
    print(f"✅ TIFF (raster):  {tif_path} ({img.size[0]} × {img.size[1]} px, {tif_path.stat().st_size/1024:.1f} KB)")


if __name__ == "__main__":
    main()
