"""Supplementary tables for the revised manuscript (R1)."""
import json, hashlib
from pathlib import Path
import pandas as pd, numpy as np

R = Path("results"); OUT = Path("manuscript/v8_revision_R1/supplementary"); OUT.mkdir(parents=True, exist_ok=True)

def sha(p, buf=1 << 20):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(buf), b""): h.update(c)
    return h.hexdigest()

# ---- ST1 provenance -------------------------------------------------------
files = {
 "AD discovery (SEA-AD MTG astrocytes)": "data/raw/SEA-AD_astrocyte_MTG/seaad_astrocyte_MTG.h5ad",
 "ALS independent (Takeuchi 2025, motor cortex)": "data/raw/validation_ALS_Takeuchi2025/takeuchi2025_als_motorcortex.h5ad",
 "MS independent (Jakel 2019, white matter)": "data/raw/validation_MS_Jakel2019/jakel2019_ms_wm.h5ad",
}
rows = [dict(cohort="AD discovery", role="signature definition", region="middle temporal gyrus",
             source="CZ CELLxGENE Discover", identifier="53f96bc7-3f23-444c-aa4f-4c69d62906bd",
             n_cells=70009, n_donors=88, unit_of_inference="donor"),
        dict(cohort="AD independent", role="replication", region="entorhinal cortex",
             source="NCBI GEO", identifier="GSE138852", n_cells=2171, n_donors=12,
             unit_of_inference="condition-pooled batch (3 vs 3)"),
        dict(cohort="ALS discovery", role="out-of-sample test", region="frontal cortex (C9orf72 carriers)",
             source="CZ CELLxGENE Discover", identifier="aee9c366-f2fb-470b-8937-577d5d87d3fc",
             n_cells=11618, n_donors=13, unit_of_inference="donor"),
        dict(cohort="ALS independent", role="out-of-sample test", region="primary motor cortex",
             source="CZ CELLxGENE Discover", identifier="e2a00644-0a48-4815-ae87-d562045114f5",
             n_cells=5042, n_donors=12, unit_of_inference="donor"),
        dict(cohort="MS discovery", role="out-of-sample test", region="cortex (chronic active lesions)",
             source="NCBI GEO", identifier="GSE277430", n_cells=20089, n_donors=16,
             unit_of_inference="sample"),
        dict(cohort="MS independent", role="out-of-sample test", region="white matter",
             source="CZ CELLxGENE Discover", identifier="dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503",
             n_cells=1242, n_donors=9, unit_of_inference="donor"),
        dict(cohort="MDD", role="description only", region="amygdala",
             source="NCBI GEO", identifier="GSE262854", n_cells=2065, n_donors=12,
             unit_of_inference="condition-pooled (no inference possible)")]
st1 = pd.DataFrame(rows)
ck = []
for lab, p in files.items():
    if Path(p).exists():
        ck.append(dict(file=p, sha256=sha(p), bytes=Path(p).stat().st_size, description=lab))
st1_ck = pd.DataFrame(ck)

# ---- other tables ---------------------------------------------------------
adj = {k: pd.read_csv(R/f"M9_covariate_adjusted/AD_pseudobulk_{k}.csv") for k in
       ("unadjusted", "sex_adjusted", "sex_age_adjusted", "full_adjusted")}
st2 = pd.DataFrame([dict(design=k, n_tested=len(d), n_FDR_lt_0p05=int((d.padj < 0.05).sum()),
                         n_down=int(((d.padj < 0.05) & (d.log2FoldChange < 0)).sum()))
                    for k, d in adj.items()])
panelA = pd.read_csv(R/"M10_replicated_core/AD_signature_panelA_raw.csv")
panelB = pd.read_csv(R/"M10_replicated_core/AD_signature_panelB_autosomal.csv")
keep = ["gene_symbol","ensembl_id","chromosome","sex_chromosome","baseMean","log2FoldChange","lfcSE","padj"]
st3 = panelA[[c for c in keep if c in panelA.columns]]
st4 = pd.read_csv(R/"M9_covariate_adjusted/AD_supertype_composition_test.csv")
def read_or_empty(path):
    try:
        return pd.read_csv(path)
    except Exception:
        return pd.DataFrame()
st5a = read_or_empty(R/"M11_revision/R1p4_GO_default_background.csv")
st5b = read_or_empty(R/"M11_revision/R1p4_GO_custom_background.csv")
gs = json.load(open(R/"M11_revision/R1p4_GO_summary.json"))
parts = []
if len(st5a): parts.append(st5a.assign(background="default (all annotated human genes)"))
if len(st5b): parts.append(st5b.assign(background="matched (host genes of all tested lncRNAs)"))
st5 = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame()
st5 = pd.concat([st5, pd.DataFrame([{
    "source": "SUMMARY", "name":
    f"{gs['n_terms_default_background']} term(s) significant against the default background; "
    f"{gs['n_terms_custom_background']} against the matched background of "
    f"{gs['n_background_hosts']} host genes of all tested lncRNAs",
    "background": "note"}])], ignore_index=True)
core = pd.read_csv(R/"M10_replicated_core/replicated_core_panelB.csv")
st6 = core[[c for c in ["gene_symbol","ensembl_id","chromosome","log2FoldChange","padj","within","grub"] if c in core.columns]] \
        .rename(columns={"within":"log2FC_within_Astro_2","grub":"log2FC_independent_AD"})
st7 = pd.read_csv(R/"M11_revision/R1p3_threshold_sensitivity.csv")
st9 = pd.read_csv(R/"M11_revision/R2p5_detectability.csv")
conc = json.load(open(R/"M8_validation/concordance_report_covariate_adjusted.json"))
st10 = pd.DataFrame([dict(cohort=k, kind=v["kind"],
                          n_tested=v["anchor"].get("n_tested"), n_down=v["anchor"].get("n_down"),
                          pct_down=100*v["anchor"].get("frac_down", np.nan),
                          empirical_null_pct=100*v["anchor"].get("null_frac_down", np.nan),
                          p_empirical=v["anchor"].get("p_empirical"),
                          spearman_rho=v["spearman_vs_AD_l2fc"]["rho"],
                          spearman_p=v["spearman_vs_AD_l2fc"]["p"])
                     for k, v in conc["cohorts"].items()])
st11 = pd.read_csv(R/"M11_revision/R1p5_MEG3_MALAT1.csv")

with pd.ExcelWriter(OUT/"Supplementary_Tables.xlsx", engine="openpyxl") as w:
    st1.to_excel(w, "ST1_cohorts", index=False)
    st1_ck.to_excel(w, "ST1b_checksums", index=False)
    st2.to_excel(w, "ST2_covariate_adjustment", index=False)
    st3.to_excel(w, "ST3_signature_panelA_panelB", index=False)
    st4.to_excel(w, "ST4_subtype_composition", index=False)
    st5.to_excel(w, "ST5_GO_both_backgrounds", index=False)
    st6.to_excel(w, "ST6_replicated_core", index=False)
    st7.to_excel(w, "ST7_threshold_sensitivity", index=False)
    st9.to_excel(w, "ST9_detectability", index=False)
    st10.to_excel(w, "ST10_out_of_sample_tests", index=False)
    st11.to_excel(w, "ST11_MEG3_MALAT1", index=False)
print("Supplementary_Tables.xlsx written")

# ---- full per-cohort DE tables (Reviewer #1: "made available in the supplements") ----
DE = {"AD_discovery_full_adjusted": R/"M9_covariate_adjusted/AD_pseudobulk_full_adjusted.csv",
      "AD_discovery_unadjusted":    R/"M9_covariate_adjusted/AD_pseudobulk_unadjusted.csv",
      "AD_within_Astro_2":          R/"M9_covariate_adjusted/AD_pseudobulk_within_Astro_2_full_adjusted.csv",
      "AD_independent_GSE138852":   R/"M7_replication/cohort2_astro_lncRNA_DE.csv",
      "ALS_discovery_C9orf72":      R/"M1/ALS_vs_normal_pseudobulk_DE.csv",
      "ALS_independent_Takeuchi":   R/"M8_validation/ALS_Takeuchi2025_astrocyte_lncRNA_pseudobulk_DE.csv",
      "MS_discovery_Fagiani":       R/"M1/MS_demye_vs_ctrl_pseudobulk_DE.csv",
      "MS_independent_Jakel":       R/"M8_validation/MS_Jakel2019_astrocyte_lncRNA_pseudobulk_DE.csv",
      "MDD_description_only":       R/"M1/MDD_POC_lncRNA_DE_MDD_vs_ctrl.csv"}
with pd.ExcelWriter(OUT/"Supplementary_Data_DifferentialExpression.xlsx", engine="openpyxl") as w:
    for name, p in DE.items():
        if Path(p).exists():
            d = pd.read_csv(p)
            d.to_excel(w, name[:31], index=False)
            print(f"  {name:<32} {len(d):>6} rows")
print("Supplementary_Data_DifferentialExpression.xlsx written")
