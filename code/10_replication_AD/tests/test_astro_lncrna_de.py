"""Tests for astro_lncrna_de.lncrna_filter.

TDD: written BEFORE implementation; must fail until
code/10_replication_AD/astro_lncrna_de.py exists and is correct.
"""
import pytest
from astro_lncrna_de import lncrna_filter

# --- helper ---

def _kept(gene_list, annotation_set=None):
    """Return set of genes kept by lncrna_filter."""
    return set(lncrna_filter(gene_list, annotation_set or set()))


# ------------------------------------------------------------------ #
# Basic antisense (-AS suffix) keeps / drops
# ------------------------------------------------------------------ #

def test_keeps_LIFR_AS1():
    """LIFR-AS1 is a core pan-NI lncRNA; must be kept."""
    assert "LIFR-AS1" in _kept(["LIFR-AS1", "AQP4", "GFAP"])


def test_keeps_MEF2C_AS1():
    """MEF2C-AS1 is in the AD pan-NI core; must be kept."""
    assert "MEF2C-AS1" in _kept(["MEF2C-AS1", "SLC1A2"])


def test_drops_GFAP():
    """GFAP is an astrocyte protein marker, not an lncRNA."""
    assert "GFAP" not in _kept(["GFAP", "AQP4", "LIFR-AS1"])


def test_drops_AQP4():
    """AQP4 encodes a protein channel; must be excluded."""
    assert "AQP4" not in _kept(["AQP4", "MEF2C-AS1"])


# ------------------------------------------------------------------ #
# LINC prefix
# ------------------------------------------------------------------ #

def test_keeps_LINC00174():
    assert "LINC00174" in _kept(["LINC00174", "GFAP"])


def test_keeps_LINC01515():
    assert "LINC01515" in _kept(["LINC01515", "AQP4"])


def test_drops_non_lncrna_with_linc_substring():
    """Genes that contain 'linc' as a substring but are not LINC-prefix lncRNAs
    (e.g. hypothetical NOTLINC1) should be dropped unless in annotation_set."""
    # This gene starts with 'NOT' so ^LINC pattern won't match
    assert "NOTLINC1" not in _kept(["NOTLINC1"])


# ------------------------------------------------------------------ #
# TTTY genes (Y-linked lncRNAs)
# ------------------------------------------------------------------ #

def test_keeps_TTTY10():
    assert "TTTY10" in _kept(["TTTY10", "NOC2L"])


def test_keeps_TTTY14():
    assert "TTTY14" in _kept(["TTTY14", "NOC2L"])


# ------------------------------------------------------------------ #
# SNHG / well-known lncRNAs
# ------------------------------------------------------------------ #

def test_keeps_NEAT1():
    assert "NEAT1" in _kept(["NEAT1", "GFAP"])


def test_keeps_MALAT1():
    assert "MALAT1" in _kept(["MALAT1", "AQP4"])


def test_keeps_SNHG1():
    assert "SNHG1" in _kept(["SNHG1", "GFAP"])


# ------------------------------------------------------------------ #
# annotation_set supplement: genes in annotation_set are always kept
# ------------------------------------------------------------------ #

def test_annotation_set_adds_genes_not_matching_pattern():
    """A gene that doesn't match pattern but IS in annotation_set must be kept."""
    # e.g. 'MYCGENE99' is nonsensical but if curated as lncRNA, keep it
    annotation = {"MYCGENE99"}
    assert "MYCGENE99" in _kept(["MYCGENE99", "AQP4"], annotation)


def test_annotation_set_does_not_affect_protein_gene_without_pattern():
    """A protein gene absent from annotation_set and pattern must still be dropped."""
    annotation = {"LIFR-AS1"}  # doesn't include GFAP
    assert "GFAP" not in _kept(["GFAP", "LIFR-AS1"], annotation)


# ------------------------------------------------------------------ #
# All 16 testable AD pan-NI core lncRNAs present in this cohort
# ------------------------------------------------------------------ #

CORE_16 = [
    "GNA14-AS1", "LIFR-AS1", "LINC00174", "LINC00511", "LINC00844",
    "LINC01515", "LINC01572", "MEF2C-AS1", "PAXBP1-AS1", "PKN2-AS1",
    "RAP2C-AS1", "RASSF8-AS1", "TTTY10", "TTTY14", "UFL1-AS1", "ZFHX4-AS1",
]


def test_all_16_core_lncrnas_are_kept():
    """Every one of the 16 testable AD pan-NI core lncRNAs must survive the filter."""
    protein_noise = ["GFAP", "AQP4", "SLC1A2", "NOC2L", "HES4"]
    gene_list = CORE_16 + protein_noise
    kept = _kept(gene_list)
    missing_from_filter = [g for g in CORE_16 if g not in kept]
    assert missing_from_filter == [], (
        f"Core lncRNAs dropped by filter: {missing_from_filter}"
    )


def test_protein_markers_dropped_from_mixed_list():
    """Protein markers AQP4/GFAP/SLC1A2 must not appear in output of lncrna_filter."""
    gene_list = CORE_16 + ["AQP4", "GFAP", "SLC1A2"]
    kept = _kept(gene_list)
    dropped_proteins = {"AQP4", "GFAP", "SLC1A2"} & kept
    assert dropped_proteins == set(), (
        f"Protein markers incorrectly kept: {dropped_proteins}"
    )


# ------------------------------------------------------------------ #
# Edge cases
# ------------------------------------------------------------------ #

def test_empty_input_returns_empty():
    assert lncrna_filter([], set()) == []


def test_returns_list():
    result = lncrna_filter(["LIFR-AS1", "AQP4"], set())
    assert isinstance(result, list)


def test_order_preserving():
    """Output list preserves input order for kept genes."""
    genes = ["LINC00174", "AQP4", "LIFR-AS1", "GFAP", "TTTY10"]
    kept = lncrna_filter(genes, set())
    # All kept genes appear in same relative order as input
    kept_set = set(kept)
    expected_order = [g for g in genes if g in kept_set]
    assert kept == expected_order
