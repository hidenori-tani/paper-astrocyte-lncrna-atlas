"""Tests for replication_test.replication_rate.

TDD: written BEFORE implementation.
"""
import math
import pytest
import pandas as pd
from replication_test import replication_rate


# ---------------------------------------------------------------------------
# Synthetic fixture: 5 genes; 4/5 match discovery direction (down = lfc < 0).
# Gene "GENE_E" is discordant (lfc > 0).
# ---------------------------------------------------------------------------

@pytest.fixture
def synthetic_de():
    """4 down-concordant + 1 discordant, mixed p-values."""
    return pd.DataFrame({
        "gene":     ["GENE_A", "GENE_B", "GENE_C", "GENE_D", "GENE_E"],
        "log2FC":   [-0.5,     -1.2,     -0.1,     -2.0,      0.8],
        "p":        [0.01,      0.001,    0.10,     0.03,      0.04],
        "fdr":      [0.04,      0.01,     0.30,     0.04,      0.15],
    })


CORE_GENES_4DOWN_1UP = ["GENE_A", "GENE_B", "GENE_C", "GENE_D", "GENE_E"]


def test_n_tested(synthetic_de):
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["n_tested"] == 5


def test_n_concordant_direction(synthetic_de):
    """4 genes have negative lfc → concordant with 'down'."""
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["n_concordant_direction"] == 4


def test_direction_concordance_rate(synthetic_de):
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert abs(result["direction_concordance_rate"] - 0.8) < 1e-9


def test_n_sig_concordant_nominal(synthetic_de):
    """Concordant (lfc<0) AND p<0.05: GENE_A(p=0.01), GENE_B(p=0.001), GENE_D(p=0.03) → 3."""
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["n_sig_concordant"] == 3


def test_n_sig_fdr_concordant(synthetic_de):
    """Concordant AND fdr<0.05: GENE_A(fdr=0.04), GENE_B(fdr=0.01), GENE_D(fdr=0.04) → 3."""
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["n_sig_fdr_concordant"] == 3


def test_binomial_p_computed(synthetic_de):
    """binomial_p must be a float in [0, 1]."""
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    p = result["binomial_p"]
    assert isinstance(p, float), f"binomial_p should be float, got {type(p)}"
    assert 0.0 <= p <= 1.0, f"binomial_p out of range: {p}"


def test_binomial_p_4_of_5_value(synthetic_de):
    """Two-sided binomial for 4/5 successes vs p=0.5.
    scipy.stats.binom_test(4, 5, 0.5) ≈ 0.375.
    We accept the result is >= 0 and consistent with scipy.
    """
    from scipy.stats import binomtest
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    expected_p = binomtest(4, 5, 0.5, alternative="two-sided").pvalue
    assert abs(result["binomial_p"] - expected_p) < 1e-9, (
        f"Expected binomial_p ≈ {expected_p:.6f}, got {result['binomial_p']:.6f}"
    )


def test_result_keys(synthetic_de):
    """Result dict must contain all required keys."""
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=CORE_GENES_4DOWN_1UP,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    required = {
        "n_tested", "n_concordant_direction", "n_sig_concordant",
        "n_sig_fdr_concordant", "direction_concordance_rate", "binomial_p",
    }
    assert required.issubset(set(result.keys())), (
        f"Missing keys: {required - set(result.keys())}"
    )


def test_all_concordant_gives_rate_1():
    """If all 3 genes are concordant-down, rate = 1.0."""
    df = pd.DataFrame({
        "gene":   ["A", "B", "C"],
        "log2FC": [-1.0, -0.5, -2.0],
        "p":      [0.10, 0.20, 0.50],
        "fdr":    [0.50, 0.60, 0.80],
    })
    result = replication_rate(
        discovery_dir="down",
        repl_df=df,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=["A", "B", "C"],
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["direction_concordance_rate"] == 1.0
    assert result["n_concordant_direction"] == 3


def test_none_concordant_gives_rate_0():
    """If all genes are discordant (lfc > 0), rate = 0.0."""
    df = pd.DataFrame({
        "gene":   ["A", "B"],
        "log2FC": [1.0, 2.0],
        "p":      [0.10, 0.20],
        "fdr":    [0.50, 0.60],
    })
    result = replication_rate(
        discovery_dir="down",
        repl_df=df,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=["A", "B"],
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["direction_concordance_rate"] == 0.0
    assert result["n_concordant_direction"] == 0


def test_missing_genes_not_counted(synthetic_de):
    """Genes in core_genes but absent from repl_df are NOT counted in n_tested."""
    result = replication_rate(
        discovery_dir="down",
        repl_df=synthetic_de,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=["GENE_A", "GENE_B", "NONEXISTENT_XYZ"],
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result["n_tested"] == 2
