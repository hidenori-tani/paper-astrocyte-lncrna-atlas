"""test_fig5.py — smoke tests for fig5_replication.build_fig5_dataframe().

conftest.py in this directory adds code/10_replication_AD/ to sys.path,
so fig5_replication is importable.
"""
import os
import pytest
import pandas as pd

# Path to the TSV used by the real pipeline
REPO_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
TABLE_TSV = os.path.join(
    REPO_ROOT, "results", "M7_replication", "Supplementary_replication_table.tsv"
)


def test_table_file_exists():
    """Pre-condition: the input TSV must be present in the repo."""
    assert os.path.isfile(TABLE_TSV), f"Missing input: {TABLE_TSV}"


def test_build_fig5_dataframe_returns_nonempty():
    from fig5_replication import build_fig5_dataframe

    df = build_fig5_dataframe(TABLE_TSV)
    assert isinstance(df, pd.DataFrame), "Return type must be pd.DataFrame"
    assert len(df) > 0, "DataFrame must be non-empty"


def test_build_fig5_dataframe_has_required_columns():
    from fig5_replication import build_fig5_dataframe

    df = build_fig5_dataframe(TABLE_TSV)
    # Must contain a gene/name column and a cohort log2FC column
    required = {"gene", "log2FC_cell"}
    missing = required - set(df.columns)
    assert not missing, f"Missing required columns: {missing}"


def test_build_fig5_dataframe_row_count():
    """Should return exactly 16 testable core lncRNAs."""
    from fig5_replication import build_fig5_dataframe

    df = build_fig5_dataframe(TABLE_TSV)
    assert len(df) == 16, f"Expected 16 rows, got {len(df)}"


def test_build_fig5_dataframe_concordance_column():
    """Must have a concordant_cell boolean column."""
    from fig5_replication import build_fig5_dataframe

    df = build_fig5_dataframe(TABLE_TSV)
    assert "concordant_cell" in df.columns, "Missing column: concordant_cell"
    # Exactly 15 concordant
    assert df["concordant_cell"].sum() == 15, (
        f"Expected 15 concordant, got {df['concordant_cell'].sum()}"
    )


def test_build_fig5_dataframe_discordant_gene():
    """LINC00844 must be the single discordant entry."""
    from fig5_replication import build_fig5_dataframe

    df = build_fig5_dataframe(TABLE_TSV)
    discordant = df[~df["concordant_cell"]]
    assert len(discordant) == 1, f"Expected 1 discordant gene, got {len(discordant)}"
    assert discordant.iloc[0]["gene"] == "LINC00844", (
        f"Discordant gene should be LINC00844, got {discordant.iloc[0]['gene']}"
    )


def test_build_fig5_dataframe_log2fc_dtype():
    """log2FC_cell must be numeric."""
    from fig5_replication import build_fig5_dataframe

    df = build_fig5_dataframe(TABLE_TSV)
    assert pd.api.types.is_numeric_dtype(df["log2FC_cell"]), (
        "log2FC_cell must be numeric"
    )
