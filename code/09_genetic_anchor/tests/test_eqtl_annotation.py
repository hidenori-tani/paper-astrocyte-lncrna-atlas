"""Tests for eqtl_annotation.py — Task 5: brain-eQTL annotation + GWAS-SNP concordance."""

from eqtl_annotation import snp_concordant


def test_snp_concordant_exact_match():
    assert snp_concordant(evariant=("5", 38_500_100), gwas_snps=[("5", 38_500_100)], window=0) is True


def test_snp_concordant_within_ld_window():
    assert snp_concordant(("5", 38_500_100), [("5", 38_550_000)], window=100_000) is True


def test_snp_concordant_false_far():
    assert snp_concordant(("5", 38_500_100), [("5", 40_000_000)], window=100_000) is False


def test_snp_concordant_normalizes_chr_23_to_X():
    assert snp_concordant(("X", 100_000), [("23", 100_000)], window=0) is True
