"""Rebuild Supplementary Tables ST1-6 for *Gene* from results/M1 outputs.

Output: ./SupplementaryTables.xlsx  (sheets ST1..ST6)

⚠️ Data-consistency notes (surfaced to author — see README):
  - ST2: results/M1 holds 25 down-concordant core lncRNAs (fig1d uses "top 25 by
    concordance"); the manuscript states a 30-member core. The full 30-member list
    is NOT in results/M1. ST2 therefore lists the 25 available members.
  - ST1: per-cohort astrocyte counts sum to 98,092; the manuscript reports 97,692
    total after final QC (400-cell difference; pre-existing, also in the figures).
"""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font

HERE = Path(__file__).parent
RES = HERE.parent.parent.parent / "results/M1"
OUT = HERE / "SupplementaryTables.xlsx"

wb = Workbook()
wb.remove(wb.active)


def add_sheet(name, title, header, rows, note=None):
    ws = wb.create_sheet(name)
    ws.append([title]); ws["A1"].font = Font(bold=True, size=12)
    if note:
        ws.append([note]); ws[f"A2"].font = Font(italic=True, color="B00000")
    ws.append([])
    ws.append(header)
    for c in ws[ws.max_row]:
        c.font = Font(bold=True)
    for r in rows:
        ws.append(list(r))
    return ws


# ---- ST1: Cohort metadata ----
st1_rows = [
    ["Alzheimer's disease (AD)", "SEA-AD middle temporal gyrus (CELLxGENE Discover)", "SEA-AD / Allen Institute", "88 donors", 70009, 924, 148, 468],
    ["Amyotrophic lateral sclerosis (ALS)", "C9orf72-ALS frontal cortex, Gittings et al. 2023 (CELLxGENE)", "Gittings 2023", "13 donors", 11618, 518, 53, 390],
    ["Multiple sclerosis (MS)", "Chronic active lesions, Fagiani et al. 2025 (GEO)", "GSE277430", "23 samples (12 demyelinated)", 14400, 376, 23, 331],
    ["Major depressive disorder (MDD)", "Amygdala (GEO; condition-pooled public release)", "GSE262854", "12 patients (6 vs 6, pooled)", 2065, 36, 2, 22],
]
add_sheet(
    "ST1", "Supplementary Table 1. Single-nucleus RNA-seq cohorts and per-disorder differential expression summary.",
    ["Disorder", "Dataset / source", "Accession", "Donors / samples", "Astrocytes (QC-passed)", "Significant lncRNAs (FDR<0.05)", "UP", "DOWN"],
    st1_rows,
    note="Note: astrocyte counts above sum to 98,092; the manuscript reports 97,692 after final QC (see README). ALS donor count per manuscript legend (intermediate summary listed 15).",
)

# ---- ST2: Pan-NI core lncRNAs (available 25) ----
core = pd.read_csv(RES / "4disease_DOWN_in_3plus.csv")
core = core.sort_values("combined_down", ascending=False)
st2_rows = [
    [r.gene_symbol, r.ensembl_id, round(r.log2FC_AD, 3), round(r.log2FC_ALS, 3),
     round(r.log2FC_MS, 3), (round(r.log2FC_MDD, 3) if pd.notna(r.log2FC_MDD) else "NA"),
     int(r.n_down), round(r.mean_log2FC, 3)]
    for r in core.itertuples()
]
add_sheet(
    "ST2", "Supplementary Table 2. Pan-neuroinflammation core lncRNAs concordantly down-regulated across disorders.",
    ["lncRNA", "Ensembl ID", "log2FC AD", "log2FC ALS", "log2FC MS", "log2FC MDD", "n disorders down", "mean log2FC"],
    st2_rows,
    note="⚠️ 25 down-concordant members are available in results/M1 (top 25 by concordance); the manuscript states a 30-member core. The full 30-member list is not present in results/M1 and must be supplied from the final analysis output before submission.",
)

# ---- ST3: 14 sense-gene partners of antisense/divergent pan-NI lncRNAs ----
partner = {"ARHGAP5": "ARHGAP5-AS1", "UFL1": "UFL1-AS1", "NCK1": "NCK1-DT", "RAP2C": "RAP2C-AS1",
           "GNA14": "GNA14-AS1", "ZFHX4": "ZFHX4-AS1", "ZFPM2": "ZFPM2-AS1", "PKN2": "PKN2-AS1",
           "PAXBP1": "PAXBP1-AS1", "MEF2C": "MEF2C-AS1", "RASSF8": "RASSF8-AS1", "LIFR": "LIFR-AS1",
           "FZD4": "FZD4-DT", "PTPRG": "PTPRG-AS1"}
sense = [l.strip() for l in open(RES / "pan_NI_sense_genes.txt") if l.strip()]
st3_rows = [[g, partner.get(g, "(antisense/divergent)"), "antisense/divergent"] for g in sense]
add_sheet(
    "ST3", "Supplementary Table 3. Sense-gene partners of pan-neuroinflammation antisense and divergent lncRNAs.",
    ["Sense gene (protein-coding)", "Partner lncRNA", "Locus relationship"],
    st3_rows,
)

# ---- ST4: g:Profiler enrichment of sense genes ----
enr = pd.read_csv(RES / "pan_NI_sense_genes_enrichment.csv").sort_values("p_value")
st4_rows = [
    [r.source, r.term_id, r.term_name, f"{r.p_value:.2e}", int(r.intersection_size), int(r.term_size)]
    for r in enr.itertuples()
]
add_sheet(
    "ST4", "Supplementary Table 4. Functional enrichment (g:Profiler, g:SCS correction) of the 14 sense-gene partners.",
    ["Source", "Term ID", "Term name", "Adjusted P", "Genes in term (of 14)", "Term size"],
    st4_rows,
)

# ---- ST5: F5 ablation (Task 1 + Task 3) ----
t1 = pd.read_csv(RES / "F5_expanded_task1_ablation.csv").sort_values("auc_mean", ascending=False)
t3 = pd.read_csv(RES / "F5_expanded_task3_DAA.csv").sort_values("auc_mean", ascending=False)
st5_rows = [["Task 1: Pan-NI vs negative (n=500)", "", "", ""]]
st5_rows += [[r.modality, int(r.n_features), round(r.auc_mean, 3), round(r.auc_std, 3)] for r in t1.itertuples()]
st5_rows += [["", "", "", ""], ["Task 3: DAA-specific vs globally-suppressed (n=250)", "", "", ""]]
st5_rows += [[r.modality, int(r.n_features), round(r.auc_mean, 3), round(r.auc_std, 3)] for r in t3.itertuples()]
add_sheet(
    "ST5", "Supplementary Table 5. F5 multimodal ablation results (5-fold cross-validated AUC, GradientBoosting).",
    ["Modality", "n features", "AUC (mean)", "AUC (SD)"],
    st5_rows,
)

# ---- ST6: Task 1 feature importance (top 30 of 646) ----
fi = pd.read_csv(RES / "F5_expanded_feature_importance.csv").nlargest(30, "importance")
st6_rows = [[r.feature, round(r.importance, 5)] for r in fi.itertuples()]
add_sheet(
    "ST6", "Supplementary Table 6. Top 30 feature importances for the F5 full model (Task 1).",
    ["Feature", "GradientBoosting importance"],
    st6_rows,
)

wb.save(OUT)
print(f"Wrote {OUT}  (sheets: {wb.sheetnames})")
