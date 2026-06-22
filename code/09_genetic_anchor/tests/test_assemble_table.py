"""Tests for assemble_table.py (honest downgrade: positional overlap + descriptive eQTL).

The Tier logic no longer consults coloc PP4 or eVariant concordance (both removed):
Tier-2 = any positional GWAS overlap; Tier-0 = none. enrichment_sig is computed from
enrichment_stats.json, not hard-coded.
"""
from assemble_table import decide_tier, read_enrichment_sig


def test_tier2_when_positional_overlap():
    rows = [{"lncRNA": x, "gwas_overlap": True} for x in "abc"]
    out = decide_tier(rows, enrichment_sig=False)
    assert out["tier"] == 2
    assert "not globally enriched" in out["permitted_claim"]


def test_tier2_single_overlap():
    rows = [
        {"lncRNA": "a", "gwas_overlap": True},
        {"lncRNA": "b", "gwas_overlap": False},
    ]
    assert decide_tier(rows, enrichment_sig=False)["tier"] == 2


def test_tier0_when_no_overlap():
    rows = [{"lncRNA": "a", "gwas_overlap": False}]
    assert decide_tier(rows, enrichment_sig=False)["tier"] == 0


def test_claim_has_no_coloc_or_concordance():
    rows = [{"lncRNA": "a", "gwas_overlap": True}]
    claim = decide_tier(rows, enrichment_sig=False)["permitted_claim"].lower()
    assert "coloc" not in claim
    assert "concordan" not in claim


def test_enrichment_sig_computed_from_deposited_json():
    """Deposited enrichment_stats.json has all disorders p >= 0.05 → not significant."""
    sig, per = read_enrichment_sig()
    assert sig is False
    assert set(per.keys()) == {"AD", "ALS", "MS", "MDD"}
    assert all(p >= 0.05 for p in per.values())
