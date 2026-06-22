from overlap_enrichment import locus_overlaps, enrichment_pvalue, norm_chr


def test_norm_chr_maps_23_to_X():
    assert norm_chr("23") == "X"
    assert norm_chr("chr5") == "5"
    assert norm_chr("24") == "Y"


def test_locus_overlaps_true_when_inside_window():
    gene = {"chr": "5", "start": 38_502_000, "end": 38_560_000}
    loci = [{"chr": "5", "start": 38_400_000, "end": 38_600_000}]
    assert locus_overlaps(gene, loci, flank=100_000) is True


def test_locus_overlaps_handles_chr_notation_mismatch():
    gene = {"chr": "X", "start": 100_000, "end": 200_000}
    loci = [{"chr": "23", "start": 150_000, "end": 160_000}]  # X encoded as 23
    assert locus_overlaps(gene, loci, flank=0) is True


def test_locus_overlaps_false_other_chrom():
    gene = {"chr": "5", "start": 100, "end": 200}
    loci = [{"chr": "7", "start": 100, "end": 200}]
    assert locus_overlaps(gene, loci, flank=0) is False


def test_enrichment_pvalue_in_unit_interval():
    p = enrichment_pvalue(core_hits=3, core_n=4,
                          background_hit_fracs=[0.1]*999 + [0.9], n_perm=1000)
    assert 0.0 <= p <= 1.0
