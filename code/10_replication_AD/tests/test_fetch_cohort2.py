"""Tests for fetch_cohort2.validate_cohort."""
import pandas as pd
import pytest
from fetch_cohort2 import validate_cohort


def _make_adata(genes):
    """Return a minimal mock object with a .var index of gene names."""
    class MockAdata:
        def __init__(self, genes):
            self.var = pd.DataFrame(index=genes)
            self.n_vars = len(genes)
    return MockAdata(genes)


# --- passing cases ---

def test_validate_passes_with_all_three_markers():
    adata = _make_adata(["AQP4", "GFAP", "SLC1A2", "MALAT1", "NEAT1"])
    validate_cohort(adata)  # must not raise


def test_validate_passes_with_extra_genes():
    genes = ["GENE_A", "AQP4", "GFAP", "SLC1A2"] + [f"LNCRNA{i}" for i in range(20)]
    adata = _make_adata(genes)
    validate_cohort(adata)  # must not raise


# --- failing cases ---

def test_validate_raises_when_no_markers():
    adata = _make_adata(["GENE_A", "GENE_B", "MALAT1"])
    with pytest.raises(ValueError, match="astrocyte marker"):
        validate_cohort(adata)


def test_validate_raises_when_only_one_marker():
    adata = _make_adata(["AQP4", "GENE_B", "GENE_C"])
    with pytest.raises(ValueError, match="astrocyte marker"):
        validate_cohort(adata)


def test_validate_raises_when_only_two_markers():
    adata = _make_adata(["AQP4", "GFAP", "GENE_C"])
    with pytest.raises(ValueError, match="astrocyte marker"):
        validate_cohort(adata)


def test_validate_raises_on_empty_features():
    adata = _make_adata([])
    with pytest.raises(ValueError, match="astrocyte marker"):
        validate_cohort(adata)
