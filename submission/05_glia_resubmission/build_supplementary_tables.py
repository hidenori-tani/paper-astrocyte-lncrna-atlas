"""Build Supplementary Tables 1-6 as a multi-sheet XLSX for the Glia resubmission.

Sources:
- ST1: dataset summary compiled from methods text
- ST2: 4disease_DOWN_in_3plus.csv + 3disease_UP_in_all.csv (MIR4300HG)
- ST3: ST2 minus suffix-stripped sense gene mapping
- ST4: pan_NI_sense_genes_enrichment.csv
- ST5: F5_expanded_task1_ablation.csv + task2 + task3 + M6 cross-modal attention
- ST6: F5_expanded_feature_importance.csv (top 50)
"""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
M1 = ROOT / "results" / "M1"
OUT_DIR = Path(__file__).resolve().parent
# Glia editorial (2026-05-21) requires each Supplementary Table as a separate file.
OUT_FILES = {
    i: OUT_DIR / f"Supplementary_Table_{i}.xlsx" for i in range(1, 7)
}
SHEET_NAMES = {
    1: "ST1_Dataset_summary",
    2: "ST2_PanNI_core_panel",
    3: "ST3_Locus_structure",
    4: "ST4_GO_enrichment",
    5: "ST5_F5_ablation",
    6: "ST6_Feature_importance_top50",
}


def st1_dataset_summary() -> pd.DataFrame:
    rows = [
        {
            "Supplementary Table 1": "Single-nucleus RNA-seq cohort summary across the four-disorder atlas",
        },
        {"Supplementary Table 1": ""},
    ]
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
    df = pd.DataFrame(data, columns=header)
    return df


def st2_pan_ni_core() -> pd.DataFrame:
    """Pan-neuroinflammation core panel: down-in-≥3 + MIR4300HG (up-in-3)."""
    down = pd.read_csv(M1 / "4disease_DOWN_in_3plus.csv")
    up3 = pd.read_csv(M1 / "3disease_UP_in_all.csv")
    # Tag direction
    down = down.copy()
    down.insert(1, "Direction", "Down-regulated in disease")
    up3 = up3.copy()
    up3.insert(1, "Direction", "Up-regulated in disease")
    # Align columns: down has _MDD; up3 may not.
    common_cols = [
        "gene_symbol",
        "Direction",
        "ensembl_id",
        "log2FC_AD",
        "padj_AD",
        "log2FC_ALS",
        "padj_ALS",
        "log2FC_MS",
        "padj_MS",
    ]
    if "log2FC_MDD" in down.columns:
        common_cols.extend(["log2FC_MDD", "padj_MDD"])
    extra = [c for c in ["n_down", "n_up", "n_sig", "mean_log2FC"] if c in down.columns or c in up3.columns]
    for c in extra:
        if c not in common_cols:
            common_cols.append(c)
    # Ensure both frames have the columns; missing -> NaN
    for c in common_cols:
        if c not in down.columns:
            down[c] = pd.NA
        if c not in up3.columns:
            up3[c] = pd.NA
    panel = pd.concat([down[common_cols], up3[common_cols]], ignore_index=True)
    # Drop empty rows (e.g., the all-blank row in 4disease_UP_in_all)
    panel = panel.dropna(subset=["gene_symbol"]).reset_index(drop=True)
    panel = panel.rename(
        columns={
            "gene_symbol": "Gene symbol",
            "ensembl_id": "Ensembl ID",
            "log2FC_AD": "log2FC (AD)",
            "padj_AD": "FDR (AD)",
            "log2FC_ALS": "log2FC (ALS)",
            "padj_ALS": "FDR (ALS)",
            "log2FC_MS": "log2FC (MS demyelinated)",
            "padj_MS": "FDR (MS demyelinated)",
            "log2FC_MDD": "log2FC (MDD)",
            "padj_MDD": "FDR (MDD)",
            "n_down": "N disorders down",
            "n_up": "N disorders up",
            "n_sig": "N disorders significant",
            "mean_log2FC": "Mean log2FC",
        }
    )
    return panel


def st3_locus_structure(st2: pd.DataFrame) -> pd.DataFrame:
    """Classify each pan-NI core lncRNA by antisense / divergent / intergenic locus structure."""
    rows = []
    for sym in st2["Gene symbol"].dropna().astype(str):
        sense = None
        category = "Intergenic / other"
        for suf in ["-AS1", "-AS2", "-AS3", "-AS4", "-OT1"]:
            if sym.endswith(suf):
                sense = sym[: -len(suf)]
                category = f"Antisense ({suf})"
                break
        if sense is None and sym.endswith("-DT"):
            sense = sym[:-3]
            category = "Divergent (-DT)"
        if sense is None and sym.endswith("HG"):
            category = "Host gene (MIR host)"
            sense = None
        rows.append(
            {
                "lncRNA (pan-NI core)": sym,
                "Locus class": category,
                "Inferred sense / partner gene": sense if sense else "—",
            }
        )
    df = pd.DataFrame(rows)
    # Summary at top
    counts = df["Locus class"].value_counts().to_dict()
    summary_lines = [
        ("Total pan-NI core lncRNAs", len(df)),
    ]
    for k, v in counts.items():
        summary_lines.append((k, v))
    summary_df = pd.DataFrame(summary_lines, columns=["Locus class summary", "Count"])
    # Append as a 2-block layout via blank rows
    spacer = pd.DataFrame({col: ["" for _ in range(2)] for col in df.columns})
    block_summary = pd.DataFrame(
        {
            df.columns[0]: list(summary_df["Locus class summary"]) + [""],
            df.columns[1]: list(summary_df["Count"].astype(str)) + [""],
            df.columns[2]: ["" for _ in range(len(summary_df) + 1)],
        }
    )
    return pd.concat([df, spacer, block_summary], ignore_index=True)


def st4_enrichment() -> pd.DataFrame:
    enr = pd.read_csv(M1 / "pan_NI_sense_genes_enrichment.csv")
    enr = enr.rename(
        columns={
            "source": "Source database",
            "term_id": "Term ID",
            "term_name": "Term name",
            "p_value": "Adjusted P (g:SCS)",
            "intersection_size": "Genes in intersection",
            "term_size": "Term size",
            "query_size": "Query size",
            "effective_domain_size": "Effective domain size",
        }
    )
    enr = enr.sort_values("Adjusted P (g:SCS)").reset_index(drop=True)
    return enr


def st5_f5_ablation() -> pd.DataFrame:
    t1 = pd.read_csv(M1 / "F5_expanded_task1_ablation.csv")
    t1.insert(0, "Task", "Task 1: Pan-NI vs Negative (n=500)")
    t2 = pd.read_csv(M1 / "F5_expanded_task2_multiclass.csv")
    t2.insert(0, "Task", "Task 2: Four-class (n=500)")
    t3 = pd.read_csv(M1 / "F5_expanded_task3_DAA.csv")
    t3.insert(0, "Task", "Task 3: DAA-specific vs other pan-NI (n=250)")

    # Normalize columns across tasks
    for df in (t1, t2, t3):
        if "auc_mean" not in df.columns:
            df["auc_mean"] = pd.NA
        if "auc_std" not in df.columns:
            df["auc_std"] = pd.NA
        if "acc_mean" not in df.columns:
            df["acc_mean"] = pd.NA
        if "acc_std" not in df.columns:
            df["acc_std"] = pd.NA

    cols = ["Task", "modality", "n_features", "auc_mean", "auc_std", "acc_mean", "acc_std"]
    combined = pd.concat(
        [t1[cols], t2[cols], t3[cols]], ignore_index=True
    )

    # Append M6 cross-modal attention result as the last row
    m6_path = M1 / "M6_colab_result.json"
    if m6_path.exists():
        m6 = json.loads(m6_path.read_text())
        m6_row = pd.DataFrame(
            [
                {
                    "Task": "Task 1: Pan-NI vs Negative (M6 cross-modal attention)",
                    "modality": "Cross-modal attention (RNA-FM fine-tuned + structure + turnover)",
                    "n_features": 640 + 6,
                    "auc_mean": m6.get("mean_auc"),
                    "auc_std": m6.get("std_auc"),
                    "acc_mean": pd.NA,
                    "acc_std": pd.NA,
                }
            ]
        )
        combined = pd.concat([combined, m6_row], ignore_index=True)

    combined = combined.rename(
        columns={
            "modality": "Feature modality",
            "n_features": "Number of features",
            "auc_mean": "Mean ROC AUC (5-fold)",
            "auc_std": "Std AUC",
            "acc_mean": "Mean accuracy",
            "acc_std": "Std accuracy",
        }
    )
    return combined


def st6_feature_importance() -> pd.DataFrame:
    """Top 50 features ranked by Gradient Boosting feature importance (Task 1)."""
    fi = pd.read_csv(M1 / "F5_expanded_feature_importance.csv")
    fi = fi.sort_values("importance", ascending=False).head(50).reset_index(drop=True)
    fi.insert(0, "Rank", fi.index + 1)
    # Tag modality by feature name prefix
    def tag(name: str) -> str:
        name = str(name)
        if name.startswith("RNAFM_"):
            return "RNA-FM (sequence)"
        if name.startswith("kmer_") or name.startswith("k_") or len(name) == 3 and set(name) <= set("ACGUT"):
            return "k-mer (sequence)"
        if name in {"mfe", "mfe_per_nt", "paired_ratio", "length", "structure_length", "normalized_energy"}:
            return "Structure"
        if name in {"gc_content", "log_length", "GC", "transcript_length"}:
            return "Turnover proxy"
        return "Other"

    fi.insert(2, "Modality", fi["feature"].map(tag))
    fi = fi.rename(columns={"feature": "Feature", "importance": "Gradient Boosting importance"})
    return fi


def main() -> None:
    st1 = st1_dataset_summary()
    st2 = st2_pan_ni_core()
    st3 = st3_locus_structure(st2)
    st4 = st4_enrichment()
    st5 = st5_f5_ablation()
    st6 = st6_feature_importance()

    tables = {1: st1, 2: st2, 3: st3, 4: st4, 5: st5, 6: st6}
    for i, df in tables.items():
        out = OUT_FILES[i]
        with pd.ExcelWriter(out, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name=SHEET_NAMES[i], index=False)
        print(f"Wrote {out.name}  ({len(df)} rows)")


if __name__ == "__main__":
    main()
