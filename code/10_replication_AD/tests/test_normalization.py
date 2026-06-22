"""Tests for cell-level normalization in astro_lncrna_de._cell_level_wilcoxon.

SF-2 (adversarial cycle 1; previously aliased "SF-4" due to numbering drift):
the replication cell-level DE must normalize each
cell by the FULL-transcriptome library size (standard total-count CP10K),
computed from the full matrix BEFORE subsetting to lncRNAs — NOT by the
lncRNA-subset library size, which is non-standard and differs from the
discovery pipeline.

TDD: these tests are written to fail against the old (lncRNA-subset) behaviour
and pass once normalization is switched to full-library size.
"""
import numpy as np
import pandas as pd

from astro_lncrna_de import _cell_level_wilcoxon


def _make_batches(ad_cells, ct_cells):
    idx = list(ad_cells) + list(ct_cells)
    vals = ["AD1_AD2"] * len(ad_cells) + ["Ct1_Ct2"] * len(ct_cells)
    return pd.Series(vals, index=idx)


def test_full_library_normalization_differs_from_subset():
    """When non-lncRNA counts differ between conditions, full-library
    normalization must give a different log2FC than lncRNA-subset
    normalization for at least one gene.

    Construct a case where the lncRNA-subset counts are IDENTICAL across all
    cells (so subset-normalization would yield log2FC == 0), but the full
    library sizes differ systematically between AD and control. Full-library
    normalization must then produce a non-zero log2FC.
    """
    cells = ["c1", "c2", "c3", "c4"]
    # lncRNA-subset counts: a single lncRNA gene, identical raw count in every cell
    lnc_counts = pd.DataFrame({"LIFR-AS1": [5, 5, 5, 5]}, index=cells)

    # Full per-cell library sizes differ between AD (small) and control (large).
    # AD cells: total 100 ; control cells: total 1000.
    full_lib = pd.Series([100.0, 100.0, 1000.0, 1000.0], index=cells)

    batch_s = _make_batches(ad_cells=["c1", "c2"], ct_cells=["c3", "c4"])

    res = _cell_level_wilcoxon(lnc_counts, batch_s, full_lib_sizes=full_lib)
    log2fc = float(res.loc[res["gene"] == "LIFR-AS1", "log2FC_cell"].iloc[0])

    # With identical raw lncRNA counts but smaller AD library size, CP10K is
    # HIGHER in AD → log2FC should be POSITIVE (up in AD), and clearly non-zero.
    # Subset-normalization (the OLD behaviour) would give exactly 0 here.
    assert abs(log2fc) > 0.1, (
        f"Expected non-zero log2FC from full-library normalization, got {log2fc}"
    )
    assert log2fc > 0, (
        f"AD has smaller library size, so CP10K up in AD → positive log2FC; got {log2fc}"
    )


def test_full_library_sign_matches_cp10k_direction():
    """Sanity: with equal library sizes, full-library normalization reduces to
    a direct comparison of raw lncRNA counts (down in AD => negative log2FC)."""
    cells = ["c1", "c2", "c3", "c4"]
    # AD cells have LOWER raw lncRNA counts than control
    lnc_counts = pd.DataFrame({"LIFR-AS1": [1, 1, 10, 10]}, index=cells)
    full_lib = pd.Series([1000.0, 1000.0, 1000.0, 1000.0], index=cells)
    batch_s = _make_batches(ad_cells=["c1", "c2"], ct_cells=["c3", "c4"])

    res = _cell_level_wilcoxon(lnc_counts, batch_s, full_lib_sizes=full_lib)
    log2fc = float(res.loc[res["gene"] == "LIFR-AS1", "log2FC_cell"].iloc[0])
    assert log2fc < 0, f"Lower lncRNA counts in AD should give negative log2FC; got {log2fc}"
