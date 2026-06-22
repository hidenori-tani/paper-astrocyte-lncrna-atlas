"""Tests for fig4_genetic_anchor.py"""
import sys
import os

# fig4_genetic_anchor.py lives in code/09_genetic_anchor/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fig4_genetic_anchor import build_fig4_dataframe


MASTER_TSV = "results/M7_genetic_anchor/genetic_anchor_master.tsv"


def test_build_fig4_dataframe_longform():
    df = build_fig4_dataframe(MASTER_TSV)
    assert len(df) > 0
    for col in ("lncRNA", "disorder", "gwas_overlap"):
        assert col in df.columns


def test_build_fig4_dataframe_has_four_disorders():
    df = build_fig4_dataframe(MASTER_TSV)
    disorders = set(df["disorder"].unique())
    assert {"AD", "ALS", "MS", "MDD"}.issubset(disorders)


def test_build_fig4_dataframe_eqtl_level_present():
    df = build_fig4_dataframe(MASTER_TSV)
    assert "eqtl_level" in df.columns
    valid_levels = {"lncRNA", "host", "none"}
    assert set(df["eqtl_level"].unique()).issubset(valid_levels)


def test_build_fig4_dataframe_has_no_concordance_column():
    """Honest downgrade: the figure encodes positional overlap + eQTL only."""
    df = build_fig4_dataframe(MASTER_TSV)
    assert "concordant" not in df.columns
