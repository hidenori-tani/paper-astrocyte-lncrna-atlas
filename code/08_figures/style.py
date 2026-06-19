"""
Common style for all manuscript figures.
Nature Communications-compatible: clean, colorblind-safe, 300 dpi.
"""
import matplotlib as mpl
import matplotlib.pyplot as plt

# Colorblind-safe palette (Wong 2011 Nat Methods)
WONG_PALETTE = [
    "#000000",  # black
    "#E69F00",  # orange
    "#56B4E9",  # sky blue
    "#009E73",  # bluish green
    "#F0E442",  # yellow
    "#0072B2",  # blue
    "#D55E00",  # vermillion
    "#CC79A7",  # reddish purple
]

# Disease colors (consistent across all figures)
DISEASE_COLORS = {
    "AD": "#0072B2",       # blue
    "ALS": "#D55E00",      # vermillion
    "MS": "#009E73",       # green
    "MDD": "#CC79A7",      # purple
    "Negative": "#999999", # gray
}

CLASS_COLORS = {
    "DAA_specific": "#D55E00",  # vermillion (red-orange)
    "Global_down": "#0072B2",   # blue
    "Pan_UP": "#009E73",        # green
    "negative": "#BBBBBB",      # gray
}

# Standard sizes (in inches)
SINGLE_COL = 3.5  # ~89 mm
DOUBLE_COL = 7.2  # ~183 mm

import os
DEFAULT_DPI = int(os.environ.get("FIG_DPI", "300"))


def apply_style():
    """Apply consistent matplotlib style for manuscript figures."""
    mpl.rcParams.update({
        "figure.dpi": 100,                    # display
        "savefig.dpi": DEFAULT_DPI,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.05,
        "savefig.format": "png",              # preview default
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
        "lines.linewidth": 1.0,
        "patch.linewidth": 0.5,
    })


def save_figure(fig, basename, formats=("png", "tif")):
    """Save figure in multiple formats. TIF is LZW-compressed for submission."""
    from pathlib import Path
    out_dir = Path(os.environ.get("FIG_OUT_DIR", "manuscript/v1_draft/figures"))
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    for fmt in formats:
        path = out_dir / f"{basename}.{fmt}"
        if fmt == "tif":
            fig.savefig(path, dpi=DEFAULT_DPI, format="tiff",
                        pil_kwargs={"compression": "tiff_lzw"})
        else:
            fig.savefig(path, dpi=DEFAULT_DPI)
        saved.append(str(path))
    return saved
