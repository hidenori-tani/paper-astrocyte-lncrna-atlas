#!/usr/bin/env python3
"""Build three standalone Brain Research submission deliverables for v7:

  1. title_page.docx       — Elsevier-style separate title page
  2. abstract.docx         — standalone abstract (249 words) + keywords
  3. graphical_abstract.{pdf,png,tif} — v7 landscape graphical abstract
     (Elsevier ratio ~1328 w x 531 h; single image; 300 dpi)

Sources of truth:
  manuscript/v7_genetic_anchor/01_title_page.md   (title-page content)
  manuscript/v7_genetic_anchor/02_abstract.md     (249-word abstract)

All numbers are the v7-locked values (103,781 astrocytes; 25-lncRNA core;
13/14 AD replication, binomial P = 1.8e-3; 5/25 GWAS overlap; ~72% brain eQTL).
The genetic layer is framed as CONTEXT (no enrichment / no colocalization),
consistent with the honest-downgrade. F5 is NOT featured (it is demoted).
"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

HERE = Path(__file__).resolve().parent
V7 = HERE.parent.parent / "manuscript" / "v7_genetic_anchor"

# ---------------------------------------------------------------------------
# Shared inline markdown (**bold**) renderer for docx
# ---------------------------------------------------------------------------
_BOLD = re.compile(r"\*\*(.+?)\*\*")


def add_inline(p, text):
    pos = 0
    while pos < len(text):
        m = _BOLD.search(text, pos)
        if not m:
            if text[pos:]:
                p.add_run(text[pos:])
            break
        if m.start() > pos:
            p.add_run(text[pos:m.start()])
        r = p.add_run(m.group(1)); r.bold = True
        pos = m.end()


def _normal(doc, size=12):
    st = doc.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(size)


# ---------------------------------------------------------------------------
# 1. Title page
# ---------------------------------------------------------------------------
def build_title_page():
    md = (V7 / "01_title_page.md").read_text()
    # parse "## Section\n\nbody..." blocks
    blocks = re.split(r"^##\s+", md, flags=re.M)[1:]  # drop the leading "# Title Page"
    sections = {}
    order = []
    for b in blocks:
        head, _, body = b.partition("\n")
        head = head.strip()
        sections[head] = body.strip()
        order.append(head)

    doc = Document()
    _normal(doc, 12)

    # Title (large, bold, centered)
    title = sections.get("Title", "").replace("**", "").strip()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(title); r.bold = True; r.font.size = Pt(15)
    doc.add_paragraph()

    for head in order:
        if head == "Title":
            continue
        body = sections[head]
        hp = doc.add_paragraph()
        hr = hp.add_run(head); hr.bold = True; hr.font.size = Pt(12)
        hp.paragraph_format.space_before = Pt(8)
        for line in body.split("\n"):
            line = line.strip()
            if not line:
                continue
            bp = doc.add_paragraph()
            bp.paragraph_format.space_after = Pt(0)
            add_inline(bp, line)

    # Article metrics (accurate, verified 2026-06-23)
    mp = doc.add_paragraph()
    mr = mp.add_run("Article metrics"); mr.bold = True; mr.font.size = Pt(12)
    mp.paragraph_format.space_before = Pt(8)
    for line in [
        "Abstract: 249 words",
        "Main figures: 5 (Figures 1-5)",
        "References: 56",
        "Supplementary material: 5 figures (S1-S5), 8 tables (S1-S8), 1 note (Supplementary Note S1)",
        "Article type: Research Report",
    ]:
        bp = doc.add_paragraph(); bp.paragraph_format.space_after = Pt(0)
        bp.add_run(line)

    out = HERE / "title_page.docx"
    doc.save(out)
    return out


# ---------------------------------------------------------------------------
# 2. Abstract
# ---------------------------------------------------------------------------
def build_abstract():
    abs_md = (V7 / "02_abstract.md").read_text()
    abs_md = re.sub(r"^#.*\n", "", abs_md, count=1).strip()

    tp = (V7 / "01_title_page.md").read_text()
    kw = re.search(r"##\s+Keywords\s*\n\n(.+)", tp)
    keywords = kw.group(1).strip() if kw else ""

    doc = Document()
    _normal(doc, 12)

    h = doc.add_paragraph()
    hr = h.add_run("Abstract"); hr.bold = True; hr.font.size = Pt(13)

    ap = doc.add_paragraph(); ap.paragraph_format.line_spacing = 2.0
    add_inline(ap, abs_md)

    doc.add_paragraph()
    kp = doc.add_paragraph()
    kr = kp.add_run("Keywords: "); kr.bold = True
    kp.add_run(keywords)

    out = HERE / "abstract.docx"
    doc.save(out)
    n_words = len(abs_md.split())
    return out, n_words


# ---------------------------------------------------------------------------
# 3. Graphical abstract (Elsevier landscape, ~2.5 : 1)
# ---------------------------------------------------------------------------
# Canvas: 8.853 x 3.541 in @ 300 dpi -> 2656 x 1062 px (2x Elsevier minimum
# 1328 x 531, identical ratio). Coordinate space: x in [0, 2.5], y in [0, 1]
# so one x-unit equals one y-unit visually (square geometry).
FIG_W, FIG_H, DPI = 8.853, 3.541, 300
XMAX = 2.5

NAVY = "#1f3a5f"; TEAL = "#0d8c8a"; ORANGE = "#e07b00"
GREY_LIGHT = "#eceef1"; GREY_MID = "#9aa0a6"; GREY_DARK = "#5f6368"
INK = "#202124"; WHITE = "#ffffff"
DAA_COL = "#c9590f"; GLOBAL_COL = "#1668a6"; GREEN = "#2e7d52"
FONT = "DejaVu Sans"
BOX = "round,pad=0,rounding_size=0.02"


def _box(ax, x, y, w, h, color, ec="none", lw=0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=BOX,
                                facecolor=color, edgecolor=ec, linewidth=lw))


def _txt(ax, x, y, s, *, fs, color=INK, weight="normal", style="normal",
         ha="center", va="center"):
    ax.text(x, y, s, ha=ha, va=va, fontsize=fs, fontweight=weight,
            fontstyle=style, color=color, family=FONT)


def _arrow(ax, x0, y0, x1, y1, color=GREY_MID, lw=2.2, scale=18):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>",
                 mutation_scale=scale, color=color, linewidth=lw,
                 shrinkA=0, shrinkB=0))


def build_ga_figure():
    fig = plt.figure(figsize=(FIG_W, FIG_H), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, XMAX); ax.set_ylim(0, 1)
    ax.set_axis_off()

    # Title
    _txt(ax, XMAX / 2, 0.945,
         "Astrocyte lncRNA atlas across four neuroinflammatory disorders",
         fs=14.5, weight="bold")

    ymid = 0.52  # arrow centre-line for the pipeline

    # ---- Stage 1: four disorders (2x2 grid) ----
    disorders = [("AD", 0.205, 0.605), ("ALS", 0.435, 0.605),
                 ("MS", 0.205, 0.405), ("MDD", 0.435, 0.405)]
    cw, ch = 0.20, 0.165
    for lab, cx, cy in disorders:
        _box(ax, cx - cw / 2, cy - ch / 2, cw, ch, NAVY)
        _txt(ax, cx, cy, lab, fs=14, weight="bold", color=WHITE)
    _txt(ax, 0.32, 0.745, "Human cortex snRNA-seq", fs=9.5, color=GREY_DARK)

    _arrow(ax, 0.565, ymid, 0.645, ymid)

    # ---- Stage 2: integration ----
    _box(ax, 0.66, 0.395, 0.43, 0.25, TEAL)
    _txt(ax, 0.875, 0.555, "Integrated atlas", fs=12, weight="bold", color=WHITE)
    _txt(ax, 0.875, 0.455, "103,781\ncortical astrocytes", fs=10,
         style="italic", color=WHITE)

    _arrow(ax, 1.11, ymid, 1.19, ymid)

    # ---- Stage 3: 25-lncRNA core + two classes ----
    _box(ax, 1.19, 0.620, 0.64, 0.12, ORANGE)
    _txt(ax, 1.51, 0.680, "25-lncRNA pan-NI core ↓", fs=10.5,
         weight="bold", color=WHITE)
    _box(ax, 1.21, 0.395, 0.285, 0.17, DAA_COL)
    _txt(ax, 1.3525, 0.480, "DAA-\nspecific", fs=9.5, weight="bold", color=WHITE)
    _box(ax, 1.525, 0.395, 0.285, 0.17, GLOBAL_COL)
    _txt(ax, 1.6675, 0.480, "Globally-\nsuppressed", fs=9.5, weight="bold",
         color=WHITE)
    _txt(ax, 1.51, 0.345, "contact & motility regulators lost", fs=9,
         style="italic", color=GREY_DARK)

    _arrow(ax, 1.83, ymid, 1.91, ymid)

    # ---- Stage 4: two support axes ----
    _box(ax, 1.93, 0.560, 0.55, 0.155, GREEN)
    _txt(ax, 2.205, 0.6375, "AD replication", fs=10.5, weight="bold", color=WHITE)
    _txt(ax, 2.205, 0.585, "13/14 ↓  (P = 1.8×10⁻³)", fs=9.5,
         color=WHITE)
    _box(ax, 1.93, 0.380, 0.55, 0.155, NAVY)
    _txt(ax, 2.205, 0.4575, "Genetic context", fs=10.5, weight="bold", color=WHITE)
    _txt(ax, 2.205, 0.405, "5/25 GWAS  ·  ~72% eQTL", fs=9.5, color=WHITE)

    # ---- Bottom thesis strip ----
    _box(ax, 0.06, 0.045, XMAX - 0.12, 0.13, GREY_LIGHT, ec=GREY_MID, lw=1.2)
    _txt(ax, XMAX / 2, 0.142,
         "Coordinated loss of astrocyte contact & motility lncRNAs",
         fs=11, weight="bold", color=INK)
    _txt(ax, XMAX / 2, 0.083,
         "a shared signature of reactive astrocytes across AD, ALS, MS and MDD",
         fs=9.5, style="italic", color=GREY_DARK)

    return fig


def build_graphical_abstract():
    fig = build_ga_figure()
    pdf = HERE / "graphical_abstract.pdf"
    png = HERE / "graphical_abstract.png"
    tif = HERE / "graphical_abstract.tif"
    fig.savefig(str(pdf), format="pdf", pad_inches=0)
    fig.savefig(str(png), format="png", dpi=DPI, pad_inches=0)
    plt.close(fig)
    im = Image.open(str(png))
    if im.mode != "RGB":
        im = im.convert("RGB")
    im.save(str(tif), format="TIFF", compression="tiff_lzw", dpi=(DPI, DPI))
    return pdf, png, tif, im.size


if __name__ == "__main__":
    tp = build_title_page()
    print(f"[OK] {tp.name}")
    ab, n = build_abstract()
    print(f"[OK] {ab.name}  ({n} words)")
    pdf, png, tif, size = build_graphical_abstract()
    print(f"[OK] {pdf.name} / {png.name} / {tif.name}  ({size[0]} x {size[1]} px)")
