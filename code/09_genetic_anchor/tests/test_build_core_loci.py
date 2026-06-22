from build_core_loci import assemble_core_table
import pandas as pd


def test_assemble_core_table_dedupes_and_tags_class():
    down3 = pd.DataFrame({"lncRNA": ["RMST", "LIFR-AS1"]})
    down_all = pd.DataFrame({"lncRNA": ["LIFR-AS1", "ARHGAP5-AS1"]})
    up_all = pd.DataFrame({"lncRNA": ["MIR4300HG"]})
    coords = {"RMST": ("12", 97424783, 97664406, "+", "ENSG_RMST"),
              "LIFR-AS1": ("5", 38502000, 38560000, "-", "ENSG_LIFRAS1"),
              "ARHGAP5-AS1": ("14", 32100000, 32140000, "+", "ENSG_AR"),
              "MIR4300HG": ("11", 0, 1, "+", "ENSG_MIR")}
    df = assemble_core_table(down3, down_all, up_all, coords)
    assert set(df["lncRNA"]) == {"RMST", "LIFR-AS1", "ARHGAP5-AS1", "MIR4300HG"}
    assert df.loc[df.lncRNA == "MIR4300HG", "direction"].iloc[0] == "up"
    assert df.loc[df.lncRNA == "RMST", "direction"].iloc[0] == "down"
    assert df["chr"].notna().all()
