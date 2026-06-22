"""Tests for replication_test.replication_rate.

TDD: written BEFORE implementation.
"""
import math
import pytest
import pandas as pd
from replication_test import replication_rate, _build_per_gene_table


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


# ---------------------------------------------------------------------------
# M4 sex-chromosome exclusion tests
# ---------------------------------------------------------------------------

def test_sex_chrom_exclusion_reduces_n_tested():
    """Simulated scenario mirroring M4 fix: TTTY10 and TTTY14 (concordant) excluded.

    Set-up: 16 genes present; 15 concordant (including TTTY10 and TTTY14).
    After excluding TTTY10/14 from core_genes: 14 genes, 13 concordant.
    """
    import pandas as pd
    from scipy.stats import binomtest

    # Build 16-gene synthetic replication frame:
    # TTTY10 and TTTY14 are concordant (lfc < 0); all others concordant except LINC00844
    genes_16 = [
        "GNA14-AS1", "LIFR-AS1", "LINC00174", "LINC00511", "LINC00844",
        "LINC01515", "LINC01572", "MEF2C-AS1", "PAXBP1-AS1", "PKN2-AS1",
        "RAP2C-AS1", "RASSF8-AS1", "UFL1-AS1", "ZFHX4-AS1", "TTTY10", "TTTY14",
    ]
    lfc_16 = {g: -0.5 for g in genes_16}
    lfc_16["LINC00844"] = 0.5   # discordant
    # TTTY10 and TTTY14 remain concordant (lfc < 0) in this synthetic frame

    df = pd.DataFrame({
        "gene":   genes_16,
        "log2FC": [lfc_16[g] for g in genes_16],
        "p":      [0.01] * 16,
        "fdr":    [0.04] * 16,
    })

    # All 16 genes in core_genes: expect n_tested=16, n_concordant=15
    result_full = replication_rate(
        discovery_dir="down",
        repl_df=df,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=genes_16,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result_full["n_tested"] == 16
    assert result_full["n_concordant_direction"] == 15

    # After M4 exclusion: remove TTTY10/14 from core_genes passed to replication_rate
    # n_tested=14, n_concordant=13, LINC00844 still the sole discordant
    y_linked = {"TTTY10", "TTTY14"}
    core_after_excl = [g for g in genes_16 if g not in y_linked]
    result_excl = replication_rate(
        discovery_dir="down",
        repl_df=df,
        gene_col="gene",
        lfc_col="log2FC",
        p_col="p",
        core_genes=core_after_excl,
        fdr_col="fdr",
        fdr_thresh=0.05,
    )
    assert result_excl["n_tested"] == 14, (
        f"Expected 14 after excluding TTTY10/14, got {result_excl['n_tested']}"
    )
    assert result_excl["n_concordant_direction"] == 13, (
        f"Expected 13 concordant (LINC00844 still discordant), "
        f"got {result_excl['n_concordant_direction']}"
    )
    # Binomial p for 13/14 vs p=0.5 (two-sided) should be less than 0.01
    expected_p = binomtest(13, 14, 0.5, alternative="two-sided").pvalue
    assert abs(result_excl["binomial_p"] - expected_p) < 1e-9
    assert result_excl["binomial_p"] < 0.01, (
        f"Expected binomial_p < 0.01 for 13/14, got {result_excl['binomial_p']:.6f}"
    )


# ---------------------------------------------------------------------------
# SF-4: per-gene supplementary table carries fdr_cell / fdr_pseudobulk so the
# Fig 5 "9 FDR survivors" claim is substantiated in the deposited table.
# ---------------------------------------------------------------------------

def _repl_frame_with_fdr():
    """Minimal replication frame containing the FDR columns the table must surface."""
    return pd.DataFrame({
        "gene":              ["GENE_A", "GENE_B", "TTTY10"],
        "log2FC_cell":       [-0.5,     -0.2,      -0.3],
        "p_cell":            [0.001,     0.04,      0.002],
        "fdr_cell":          [0.01,      0.20,      0.03],
        "log2FC_pseudobulk": [-1.0,     -0.1,       0.05],
        "p_pseudobulk":      [0.02,      0.60,      0.95],
        "fdr_pseudobulk":    [0.04,      0.80,      0.98],
    })


def test_per_gene_table_has_fdr_columns():
    df = _build_per_gene_table(["GENE_A", "GENE_B"], _repl_frame_with_fdr())
    assert "fdr_cell" in df.columns
    assert "fdr_pseudobulk" in df.columns


def test_per_gene_table_fdr_values_match_input():
    df = _build_per_gene_table(["GENE_A", "GENE_B"], _repl_frame_with_fdr())
    row_a = df[df["gene"] == "GENE_A"].iloc[0]
    assert abs(float(row_a["fdr_cell"]) - 0.01) < 1e-9
    assert abs(float(row_a["fdr_pseudobulk"]) - 0.04) < 1e-9


def test_per_gene_table_fdr_survivor_count_reproducible():
    """A reader can recompute the FDR-survivor count from the deposited columns."""
    df = _build_per_gene_table(["GENE_A", "GENE_B"], _repl_frame_with_fdr())
    # concordant (down) AND fdr_cell < 0.05 → only GENE_A here
    survivors = df[(df["concordant_cell"]) & (df["fdr_cell"] < 0.05)]
    assert len(survivors) == 1
    assert survivors.iloc[0]["gene"] == "GENE_A"


def test_per_gene_table_excluded_sex_chrom_still_carries_fdr():
    """Excluded rows are retained transparently and also carry the FDR columns."""
    df = _build_per_gene_table(
        ["GENE_A"], _repl_frame_with_fdr(), excluded_sex_chrom={"TTTY10"}
    )
    tt = df[df["gene"] == "TTTY10"].iloc[0]
    assert tt["excluded_sex_chromosome"] == True  # noqa: E712
    assert abs(float(tt["fdr_cell"]) - 0.03) < 1e-9
