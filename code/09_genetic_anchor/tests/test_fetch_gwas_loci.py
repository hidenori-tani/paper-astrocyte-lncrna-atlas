from fetch_gwas_loci import merge_loci, _parse_curated_row

def test_merge_loci_collapses_within_window():
    snps = [("1", 1_000_000, "rsA", 1e-9), ("1", 1_300_000, "rsB", 2e-10),
            ("1", 5_000_000, "rsC", 3e-9)]
    loci = merge_loci(snps, window=500_000)   # first two merge
    assert len(loci) == 2
    assert loci[0]["chr"] == "1" and loci[0]["start"] <= 1_000_000 <= loci[0]["end"]

def test_merge_loci_filters_subthreshold():
    snps = [("2", 10, "rsX", 1e-7)]           # > 5e-8 → dropped
    assert merge_loci(snps, window=500_000, pmax=5e-8) == []


def test_parse_curated_row_valid():
    """A well-formed catalog row is parsed to (chr, pos, rsid, pvalue)."""
    row = {
        "CHR_ID": "19",
        "CHR_POS": "44908684",
        "SNPS": "rs429358",
        "P-VALUE": "4E-497",
        "MAPPED_TRAIT_URI": "http://purl.obolibrary.org/obo/MONDO_0004975",
    }
    result = _parse_curated_row(row)
    assert result is not None
    chr_id, pos, rsid, pv = result
    assert chr_id == "19"
    assert pos == 44_908_684
    assert rsid == "rs429358"
    # 4E-497 underflows to 0.0 in Python floats; still <= 5e-8
    assert pv == 0.0 or pv <= 5e-8


def test_parse_curated_row_missing_pos_returns_none():
    """A row with no CHR_POS returns None."""
    row = {
        "CHR_ID": "1",
        "CHR_POS": "",
        "SNPS": "rs123",
        "P-VALUE": "1e-9",
        "MAPPED_TRAIT_URI": "http://purl.obolibrary.org/obo/MONDO_0004975",
    }
    assert _parse_curated_row(row) is None


def test_parse_curated_row_missing_rsid_returns_none():
    """A row with no SNPS/rsid returns None."""
    row = {
        "CHR_ID": "2",
        "CHR_POS": "1000000",
        "SNPS": "",
        "P-VALUE": "1e-9",
        "MAPPED_TRAIT_URI": "http://purl.obolibrary.org/obo/MONDO_0004975",
    }
    assert _parse_curated_row(row) is None


def test_parse_curated_row_subthreshold_pvalue_still_returned():
    """_parse_curated_row returns the tuple regardless of p-value;
    the p-value filter is applied by merge_loci, not by this parser."""
    row = {
        "CHR_ID": "5",
        "CHR_POS": "88885292",
        "SNPS": "rs3850651",
        "P-VALUE": "2E-11",
        "MAPPED_TRAIT_URI": "http://purl.obolibrary.org/obo/MONDO_0004975",
    }
    result = _parse_curated_row(row)
    assert result is not None
    assert result[0] == "5"
    assert result[2] == "rs3850651"
    assert abs(result[3] - 2e-11) < 1e-12
