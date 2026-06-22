"""
Tests for coloc_stretch.py — Task 7 STRETCH: Wakefield ABF colocalization.

Pure-function tests for coloc_abf and parse_gtex_variant.
These run without any network access.
"""

import math
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from coloc_stretch import coloc_abf, parse_gtex_variant


# ──────────────────────────────────────────────────────────────────────────────
# parse_gtex_variant
# ──────────────────────────────────────────────────────────────────────────────

def test_parse_gtex_variant_standard():
    chrom, pos = parse_gtex_variant("chr3_136938110_T_A_b38")
    assert chrom == "3"
    assert pos == 136938110


def test_parse_gtex_variant_chrX():
    chrom, pos = parse_gtex_variant("chrX_21362148_G_A_b38")
    assert chrom == "X"
    assert pos == 21362148


def test_parse_gtex_variant_snpid_fallback():
    """When variantId format does not match, raise ValueError."""
    try:
        parse_gtex_variant("rs12345")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass


# ──────────────────────────────────────────────────────────────────────────────
# coloc_abf — unit tests on constructed inputs
# ──────────────────────────────────────────────────────────────────────────────

def _make_peaked_at(n_snps, peak_idx, strong_z, weak_z=0.5, n_gwas=100_000, n_eqtl=175):
    """Build arrays where both signals peak at the same SNP (peak_idx)."""
    z_gwas = [weak_z] * n_snps
    z_eqtl = [weak_z] * n_snps
    z_gwas[peak_idx] = strong_z
    z_eqtl[peak_idx] = strong_z
    maf = [0.3] * n_snps
    return z_gwas, z_eqtl, maf


def _make_peaked_at_different(n_snps, peak_gwas, peak_eqtl, strong_z=8.0, weak_z=0.2):
    """Build arrays where GWAS peaks at peak_gwas, eQTL peaks at peak_eqtl."""
    z_gwas = [weak_z] * n_snps
    z_eqtl = [weak_z] * n_snps
    z_gwas[peak_gwas] = strong_z
    z_eqtl[peak_eqtl] = strong_z
    maf = [0.3] * n_snps
    return z_gwas, z_eqtl, maf


def test_same_peak_yields_high_pp4():
    """Both signals peaking at the same SNP → PP4 > 0.5."""
    n = 50
    z_gwas, z_eqtl, maf = _make_peaked_at(n, peak_idx=25, strong_z=8.0)
    result = coloc_abf(z_gwas, z_eqtl, maf, n_gwas=100_000, n_eqtl=175)
    assert result["pp4"] > 0.5, (
        f"Expected PP4 > 0.5 for same-peak signals, got {result['pp4']:.4f}"
    )


def test_different_peaks_pp3_gt_pp4():
    """Signals peaking at opposite ends → PP3 > PP4."""
    n = 50
    z_gwas, z_eqtl, maf = _make_peaked_at_different(n, peak_gwas=5, peak_eqtl=45, strong_z=8.0)
    result = coloc_abf(z_gwas, z_eqtl, maf, n_gwas=100_000, n_eqtl=175)
    assert result["pp3"] > result["pp4"], (
        f"Expected PP3 > PP4 for different-peak signals, "
        f"PP3={result['pp3']:.4f}, PP4={result['pp4']:.4f}"
    )


def test_pp_sum_to_one():
    """PP0 + PP1 + PP2 + PP3 + PP4 = 1 (within floating-point tolerance)."""
    n = 30
    z_gwas, z_eqtl, maf = _make_peaked_at(n, peak_idx=15, strong_z=5.0)
    result = coloc_abf(z_gwas, z_eqtl, maf, n_gwas=50_000, n_eqtl=175)
    total = result["pp0"] + result["pp1"] + result["pp2"] + result["pp3"] + result["pp4"]
    assert abs(total - 1.0) < 1e-9, f"PPs don't sum to 1: {total}"


def test_null_signal_high_pp0():
    """Both signals very weak → PP0 (no association) should dominate."""
    n = 40
    z_gwas = [0.1] * n
    z_eqtl = [0.1] * n
    maf = [0.3] * n
    result = coloc_abf(z_gwas, z_eqtl, maf, n_gwas=50_000, n_eqtl=175)
    assert result["pp0"] > 0.5, (
        f"Expected PP0 dominant for null signals, got {result['pp0']:.4f}"
    )


def test_empty_input_raises():
    """Empty input → ValueError."""
    try:
        coloc_abf([], [], [], n_gwas=100_000, n_eqtl=175)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass


def test_mismatched_lengths_raise():
    """Mismatched array lengths → ValueError."""
    try:
        coloc_abf([1.0, 2.0], [1.0], [0.3, 0.3], n_gwas=100_000, n_eqtl=175)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass


def test_returns_required_keys():
    """coloc_abf must return dict with pp0..pp4 and n_snps."""
    z_gwas, z_eqtl, maf = _make_peaked_at(20, 10, 5.0)
    result = coloc_abf(z_gwas, z_eqtl, maf, n_gwas=50_000, n_eqtl=175)
    for key in ("pp0", "pp1", "pp2", "pp3", "pp4", "n_snps"):
        assert key in result, f"Missing key '{key}' in result"
    assert result["n_snps"] == 20
