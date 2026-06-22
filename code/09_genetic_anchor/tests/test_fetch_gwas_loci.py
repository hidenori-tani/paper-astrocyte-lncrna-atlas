from fetch_gwas_loci import merge_loci

def test_merge_loci_collapses_within_window():
    snps = [("1", 1_000_000, "rsA", 1e-9), ("1", 1_300_000, "rsB", 2e-10),
            ("1", 5_000_000, "rsC", 3e-9)]
    loci = merge_loci(snps, window=500_000)   # first two merge
    assert len(loci) == 2
    assert loci[0]["chr"] == "1" and loci[0]["start"] <= 1_000_000 <= loci[0]["end"]

def test_merge_loci_filters_subthreshold():
    snps = [("2", 10, "rsX", 1e-7)]           # > 5e-8 → dropped
    assert merge_loci(snps, window=500_000, pmax=5e-8) == []
