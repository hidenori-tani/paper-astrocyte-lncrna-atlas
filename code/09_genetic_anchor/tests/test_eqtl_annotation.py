"""Tests for eqtl_annotation.py — Task 5: brain-eQTL annotation + GWAS-SNP concordance."""

import csv
from pathlib import Path

from eqtl_annotation import snp_concordant, EQTL_TSV, EQTL_CONCORDANCE_TSV


def test_snp_concordant_exact_match():
    assert snp_concordant(evariant=("5", 38_500_100), gwas_snps=[("5", 38_500_100)], window=0) is True


def test_snp_concordant_within_ld_window():
    assert snp_concordant(("5", 38_500_100), [("5", 38_550_000)], window=100_000) is True


def test_snp_concordant_false_far():
    assert snp_concordant(("5", 38_500_100), [("5", 40_000_000)], window=100_000) is False


def test_snp_concordant_normalizes_chr_23_to_X():
    assert snp_concordant(("X", 100_000), [("23", 100_000)], window=0) is True


# ── SF-3: active eqtl_annotation.tsv carries NO concordance columns ──────────

def _read_header(path):
    with open(path, newline="") as fh:
        return next(csv.reader(fh, delimiter="\t"))


def test_active_eqtl_tsv_has_no_concordance_columns():
    """The deposited active eqtl_annotation.tsv must be descriptive-only:
    gene/host_gene/kind/eqtl_present/eqtl_level/tissues/n_eqtl, no concordant_* columns."""
    if not Path(EQTL_TSV).exists():
        return  # nothing deposited yet (e.g. fresh checkout) — skip
    header = _read_header(EQTL_TSV)
    assert header == [
        "gene", "host_gene", "kind", "eqtl_present", "eqtl_level", "tissues", "n_eqtl"
    ]
    assert not any(c.startswith("concordant_") for c in header)


def test_exploratory_concordance_tsv_holds_the_flags():
    """The eVariant–GWAS concordance flags live in _exploratory_not_used/, out of the
    active results, and carry the concordant_* columns for the priority lncRNAs."""
    if not Path(EQTL_CONCORDANCE_TSV).exists():
        return  # skip if not generated in this environment
    assert "_exploratory_not_used" in str(EQTL_CONCORDANCE_TSV)
    header = _read_header(EQTL_CONCORDANCE_TSV)
    for dis in ("AD", "ALS", "MS", "MDD"):
        assert f"concordant_{dis}" in header
