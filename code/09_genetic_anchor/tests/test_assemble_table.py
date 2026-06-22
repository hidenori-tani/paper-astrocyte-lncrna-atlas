from assemble_table import decide_tier


def test_tier1_when_three_coloc_hits():
    rows = [{"lncRNA": x, "gwas_overlap": True, "coloc_pp4": 0.8} for x in "abc"]
    assert decide_tier(rows, enrichment_sig=True)["tier"] == 1


def test_tier2_when_overlap_and_host_eqtl():
    rows = [{"lncRNA": "a", "gwas_overlap": True, "coloc_pp4": 0.0, "eqtl_concordant": True}]
    assert decide_tier(rows, enrichment_sig=False)["tier"] == 2


def test_tier0_when_nothing():
    rows = [{"lncRNA": "a", "gwas_overlap": False, "coloc_pp4": 0.0, "eqtl_concordant": False}]
    assert decide_tier(rows, enrichment_sig=False)["tier"] == 0
