"""Build Supplementary Tables ST1–ST8 as a single multi-sheet XLSX for the v7 Brain Research submission.

ST1–ST6 are carried over from the Glia resubmission builder.
ST7 — Genetic annotation (results/M7_genetic_anchor/genetic_anchor_master.tsv)
ST8 — Independent-cohort replication   (results/M7_replication/Supplementary_replication_table.tsv)

Output: submission/07_brain_research_submission/Supplementary_Tables.xlsx
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
M1   = ROOT / "results" / "M1"
M7G  = ROOT / "results" / "M7_genetic_anchor"
M7R  = ROOT / "results" / "M7_replication"
OUT  = ROOT / "submission" / "07_brain_research_submission" / "Supplementary_Tables.xlsx"

SHEET_NAMES = {
    1: "ST1 Dataset summary",
    2: "ST2 Pan-NI core panel",
    3: "ST3 Locus structure",
    4: "ST4 GO enrichment",
    5: "ST5 F5 ablation",
    6: "ST6 Feature importance top50",
    7: "ST7 Genetic annotation",
    8: "ST8 Cohort-2 replication",
}


# ── ST1 ─────────────────────────────────────────────────────────────────────

def st1_dataset_summary() -> pd.DataFrame:
    header = [
        "Disorder",
        "Cohort / Source",
        "Tissue",
        "Donors / Samples",
        "Astrocyte nuclei retained",
        "Disease vs control split",
        "Accession",
        "Primary statistical inference",
    ]
    data = [
        [
            "Alzheimer's disease (AD)",
            "Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD); Gabitto et al., 2024",
            "Middle temporal gyrus (MTG)",
            "88 donors",
            "70,009",
            "Dementia (n=42) vs no dementia (n=46)",
            "CZ CELLxGENE Discover (SEA-AD MTG astrocyte subset)",
            "Cell-level Wilcoxon + donor-level pseudobulk DESeq2",
        ],
        [
            "Amyotrophic lateral sclerosis (ALS)",
            "Gittings et al., 2023 (C9orf72-ALS / C9-ALS/FTD)",
            "Frontal cortex",
            "13 donors",
            "11,618 (8,760 ALS / 2,858 control)",
            "ALS / ALS-FTD vs age-matched control",
            "CELLxGENE collection aee9c366-f2fb-470b-8937-577d5d87d3fc",
            "Cell-level Wilcoxon (donor n insufficient for pseudobulk)",
        ],
        [
            "Multiple sclerosis (MS)",
            "Fagiani et al., 2025 (progressive MS)",
            "Cortex / white matter",
            "23 samples (16 paired)",
            "20,089",
            "Chronic active demyelinated cortex (n=8,624) vs control cortex (n=5,776)",
            "NCBI GEO GSE277430",
            "Cell-level Wilcoxon + donor-level pseudobulk DESeq2",
        ],
        [
            "Major depressive disorder (MDD)",
            "GSE262854 (amygdala)",
            "Amygdala",
            "12 patients (pooled in public release)",
            "2,065 (1,071 MDD / 994 control)",
            "MDD vs control (pooled)",
            "NCBI GEO GSE262854",
            "Cell-level Wilcoxon (2 pooled samples; pseudobulk underpowered)",
        ],
    ]
    return pd.DataFrame(data, columns=header)


# ── ST2 ─────────────────────────────────────────────────────────────────────

def st2_pan_ni_core() -> pd.DataFrame:
    down = pd.read_csv(M1 / "4disease_DOWN_in_3plus.csv")
    up3  = pd.read_csv(M1 / "3disease_UP_in_all.csv")
    down = down.copy()
    down.insert(1, "Direction", "Down-regulated in disease")
    up3  = up3.copy()
    up3.insert(1, "Direction", "Up-regulated in disease")
    common_cols = [
        "gene_symbol", "Direction", "ensembl_id",
        "log2FC_AD", "padj_AD",
        "log2FC_ALS", "padj_ALS",
        "log2FC_MS", "padj_MS",
    ]
    if "log2FC_MDD" in down.columns:
        common_cols.extend(["log2FC_MDD", "padj_MDD"])
    extra = [c for c in ["n_down", "n_up", "n_sig", "mean_log2FC"]
             if c in down.columns or c in up3.columns]
    common_cols.extend(e for e in extra if e not in common_cols)
    for c in common_cols:
        if c not in down.columns:
            down[c] = pd.NA
        if c not in up3.columns:
            up3[c] = pd.NA
    panel = pd.concat([down[common_cols], up3[common_cols]], ignore_index=True)
    panel = panel.dropna(subset=["gene_symbol"]).reset_index(drop=True)
    panel = panel.rename(columns={
        "gene_symbol": "Gene symbol",
        "ensembl_id":  "Ensembl ID",
        "log2FC_AD":   "log2FC (AD)",  "padj_AD":  "FDR (AD)",
        "log2FC_ALS":  "log2FC (ALS)", "padj_ALS": "FDR (ALS)",
        "log2FC_MS":   "log2FC (MS demyelinated)", "padj_MS": "FDR (MS demyelinated)",
        "log2FC_MDD":  "log2FC (MDD)", "padj_MDD": "FDR (MDD)",
        "n_down":      "N disorders down",
        "n_up":        "N disorders up",
        "n_sig":       "N disorders significant",
        "mean_log2FC": "Mean log2FC",
    })
    return panel


# ── ST3 ─────────────────────────────────────────────────────────────────────

def st3_locus_structure(st2: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for sym in st2["Gene symbol"].dropna().astype(str):
        sense    = None
        category = "Intergenic / other"
        for suf in ["-AS1", "-AS2", "-AS3", "-AS4", "-OT1"]:
            if sym.endswith(suf):
                sense    = sym[: -len(suf)]
                category = f"Antisense ({suf})"
                break
        if sense is None and sym.endswith("-DT"):
            sense    = sym[:-3]
            category = "Divergent (-DT)"
        if sense is None and sym.endswith("HG"):
            category = "Host gene (MIR host)"
        rows.append({
            "lncRNA (pan-NI core)":          sym,
            "Locus class":                   category,
            "Inferred sense / partner gene": sense if sense else "—",
        })
    df = pd.DataFrame(rows)
    counts = df["Locus class"].value_counts().to_dict()
    summary_lines = [("Total pan-NI core lncRNAs", len(df))]
    summary_lines += list(counts.items())
    summary_df  = pd.DataFrame(summary_lines, columns=["Locus class summary", "Count"])
    spacer      = pd.DataFrame({col: ["", ""] for col in df.columns})
    block_summary = pd.DataFrame({
        df.columns[0]: list(summary_df["Locus class summary"]) + [""],
        df.columns[1]: list(summary_df["Count"].astype(str)) + [""],
        df.columns[2]: [""] * (len(summary_df) + 1),
    })
    return pd.concat([df, spacer, block_summary], ignore_index=True)


# ── ST4 ─────────────────────────────────────────────────────────────────────

def st4_enrichment() -> pd.DataFrame:
    enr = pd.read_csv(M1 / "pan_NI_sense_genes_enrichment.csv")
    enr = enr.rename(columns={
        "source":               "Source database",
        "term_id":              "Term ID",
        "term_name":            "Term name",
        "p_value":              "Adjusted P (g:SCS)",
        "intersection_size":    "Genes in intersection",
        "term_size":            "Term size",
        "query_size":           "Query size",
        "effective_domain_size": "Effective domain size",
    })
    return enr.sort_values("Adjusted P (g:SCS)").reset_index(drop=True)


# ── ST5 ─────────────────────────────────────────────────────────────────────

def st5_f5_ablation() -> pd.DataFrame:
    t1 = pd.read_csv(M1 / "F5_expanded_task1_ablation.csv")
    t1.insert(0, "Task", "Task 1: Pan-NI vs Negative (n=500)")
    t2 = pd.read_csv(M1 / "F5_expanded_task2_multiclass.csv")
    t2.insert(0, "Task", "Task 2: Four-class (n=500)")
    t3 = pd.read_csv(M1 / "F5_expanded_task3_DAA.csv")
    t3.insert(0, "Task", "Task 3: DAA-specific vs other pan-NI (n=250)")
    for df in (t1, t2, t3):
        for col in ("auc_mean", "auc_std", "acc_mean", "acc_std"):
            if col not in df.columns:
                df[col] = pd.NA
    cols     = ["Task", "modality", "n_features", "auc_mean", "auc_std", "acc_mean", "acc_std"]
    combined = pd.concat([t1[cols], t2[cols], t3[cols]], ignore_index=True)
    m6_path  = M1 / "M6_colab_result.json"
    if m6_path.exists():
        m6    = json.loads(m6_path.read_text())
        m6_row = pd.DataFrame([{
            "Task":     "Task 1: Pan-NI vs Negative (M6 cross-modal attention)",
            "modality": "Cross-modal attention (RNA-FM fine-tuned + structure + turnover)",
            "n_features": 640 + 6,
            "auc_mean": m6.get("mean_auc"),
            "auc_std":  m6.get("std_auc"),
            "acc_mean": pd.NA,
            "acc_std":  pd.NA,
        }])
        combined = pd.concat([combined, m6_row], ignore_index=True)
    combined = combined.rename(columns={
        "modality":   "Feature modality",
        "n_features": "Number of features",
        "auc_mean":   "Mean ROC AUC (5-fold)",
        "auc_std":    "Std AUC",
        "acc_mean":   "Mean accuracy",
        "acc_std":    "Std accuracy",
    })
    return combined


# ── ST6 ─────────────────────────────────────────────────────────────────────

def st6_feature_importance() -> pd.DataFrame:
    fi = pd.read_csv(M1 / "F5_expanded_feature_importance.csv")
    fi = fi.sort_values("importance", ascending=False).head(50).reset_index(drop=True)
    fi.insert(0, "Rank", fi.index + 1)

    def tag(name: str) -> str:
        name = str(name)
        if name.startswith("RNAFM_"):
            return "RNA-FM (sequence)"
        if (name.startswith("kmer_") or name.startswith("k_")
                or (len(name) == 3 and set(name) <= set("ACGUT"))):
            return "k-mer (sequence)"
        if name in {"mfe", "mfe_per_nt", "paired_ratio", "length",
                    "structure_length", "normalized_energy"}:
            return "Structure"
        if name in {"gc_content", "log_length", "GC", "transcript_length"}:
            return "Turnover proxy"
        return "Other"

    fi.insert(2, "Modality", fi["feature"].map(tag))
    fi = fi.rename(columns={
        "feature":    "Feature",
        "importance": "Gradient Boosting importance",
    })
    return fi


# ── ST7 ─────────────────────────────────────────────────────────────────────

def st7_genetic_anchor() -> pd.DataFrame:
    """Genetic annotation for pan-NI core lncRNAs (honest downgrade).

    Positional GWAS overlap (±100 kb) and DESCRIPTIVE brain cis-eQTL level only.
    The unsound eVariant–GWAS matching and approximate posterior-probability columns were
    removed (the host-gene-body proxy manufactured spurious matches, and the public GTEx
    interface returns only significant variant–gene pairs, not the full cis-window summary
    statistics a formal analysis requires). No such genetic matching is claimed.
    """
    df = pd.read_csv(M7G / "genetic_anchor_master.tsv", sep="\t")

    # Positional overlap + descriptive eQTL columns only
    keep = [
        "lncRNA", "chr", "gwas_overlap", "overlap_disorders",
        "eqtl_present", "eqtl_level",
    ]
    keep = [c for c in keep if c in df.columns]
    df = df[keep].copy()

    df = df.rename(columns={
        "lncRNA":            "lncRNA",
        "chr":               "Locus (chromosome)",
        "gwas_overlap":      "GWAS locus overlap (±100 kb)",
        "overlap_disorders": "Overlapping disorders",
        "eqtl_present":      "Brain eQTL present",
        "eqtl_level":        "Brain eQTL level",
    })

    # Prepend a note row (positional overlap + descriptive eQTL only)
    note = (
        "NOTE: Positional GWAS overlap (±100 kb) and descriptive brain cis-eQTL level only. "
        "GWAS-locus enrichment was tested by permutation against length-matched random genomic "
        "intervals and was non-significant for every disorder (all permutation P > 0.05; "
        "AD P = 0.79, ALS P = 1.0, MS P = 1.0, MDD P = 0.30). Formal colocalization was not performed "
        "(the public GTEx interface returns only significant variant–gene pairs, not "
        "the full cis-window summary statistics required), and no eVariant–GWAS matching is "
        "claimed. The genetic layer provides genetic context for individual members, not "
        "germline-risk evidence across the panel."
    )
    note_row = pd.DataFrame({col: [""] for col in df.columns})
    note_row.iloc[0, 0] = note
    return pd.concat([note_row, df], ignore_index=True)


# ── ST8 ─────────────────────────────────────────────────────────────────────

def st8_replication() -> pd.DataFrame:
    """Independent-cohort replication results (Grubman 2019, GSE138852).

    Note: 16 of 25 pan-NI core lncRNAs were present; 2 Y-linked sex-chromosome lncRNAs
    (TTTY10, TTTY14; derived as chromosome == Y in the core-locus table) were excluded
    for consistency with the discovery atlas's XIST exclusion, leaving 14 tested; 13/14
    moved in the same direction as discovery (binomial P = 1.8e-3).
    Pseudobulk is a donor-pair batch analysis (3 AD vs 3 control batches; batch-pooled
    public release). Excluded rows are retained with excluded_sex_chromosome=True.
    """
    df = pd.read_csv(M7R / "Supplementary_replication_table.tsv", sep="\t")

    df = df.rename(columns={
        "gene":              "lncRNA",
        "discovery_dir":     "Discovery direction",
        "log2FC_cell":       "log2FC (cell-level, cohort 2)",
        "p_cell":            "P (cell-level)",
        "fdr_cell":          "FDR (cell-level)",
        "log2FC_pseudobulk": "log2FC (batch pseudobulk, cohort 2)",
        "p_pseudobulk":      "P (batch pseudobulk)",
        "fdr_pseudobulk":    "FDR (batch pseudobulk)",
        "concordant_cell":   "Same direction as discovery (cell-level)",
    })

    # Prepend a note row
    note = (
        "NOTE: Independent-cohort replication in Grubman 2019 AD snRNA-seq data (NCBI GEO GSE138852). "
        "16 of 25 pan-NI core lncRNAs were present in this cohort; "
        "2 Y-linked sex-chromosome lncRNAs (TTTY10, TTTY14; derived as chromosome == Y in the core-locus "
        "table) were excluded for consistency "
        "with the discovery atlas's exclusion of XIST (sex-chromosome artifact with known sex-biased expression), "
        "leaving 14 tested. "
        "13 of 14 tested lncRNAs moved in the same direction as discovery "
        "(binomial P = 1.8e-3, two-sided; H0: probability of same direction = 0.5); "
        "of the 14 tested, 9 survive Benjamini-Hochberg FDR < 0.05 at the cell level "
        "(recomputable from the FDR (cell-level) column over concordant tested genes), "
        "and 1 (GNA14-AS1) survives at the batch pseudobulk level. "
        "Pseudobulk is a donor-pair batch analysis (3 AD vs 3 control batches; the public release is batch-pooled). "
        "Rows with excluded_sex_chromosome=True are retained for transparency but were not counted in the test."
    )
    note_row = pd.DataFrame({col: [""] for col in df.columns})
    note_row.iloc[0, 0] = note
    return pd.concat([note_row, df], ignore_index=True)


# ── MAIN ─────────────────────────────────────────────────────────────────────

def main() -> None:
    print("Building ST1–ST8 …")
    st1 = st1_dataset_summary()
    st2 = st2_pan_ni_core()
    st3 = st3_locus_structure(st2)
    st4 = st4_enrichment()
    st5 = st5_f5_ablation()
    st6 = st6_feature_importance()
    st7 = st7_genetic_anchor()
    st8 = st8_replication()

    tables = {1: st1, 2: st2, 3: st3, 4: st4, 5: st5, 6: st6, 7: st7, 8: st8}

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(OUT, engine="openpyxl") as writer:
        for i, df in tables.items():
            df.to_excel(writer, sheet_name=SHEET_NAMES[i], index=False)
            print(f"  {SHEET_NAMES[i]:<40s}  {len(df)} data rows")

    # ── Verify ──────────────────────────────────────────────────────────────
    import openpyxl
    wb = openpyxl.load_workbook(OUT)
    print(f"\nVerification — {OUT.name}")
    print(f"  Sheet count : {len(wb.sheetnames)}")
    for name in wb.sheetnames:
        ws   = wb[name]
        rows = ws.max_row - 1          # subtract header row
        print(f"  {name:<40s}  {rows} data rows (excl. header)")

    print(f"\nOutput : {OUT}")


if __name__ == "__main__":
    main()
