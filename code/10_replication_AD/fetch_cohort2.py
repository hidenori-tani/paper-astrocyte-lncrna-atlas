"""
fetch_cohort2.py — Download and validate the Grubman et al. 2019 (GSE138852)
AD snRNA-seq replication cohort (entorhinal cortex, 12 individuals).

Dataset:
  Grubman A et al. (2019) Nature Neuroscience 22:2087-2097.
  PMID: 31768052.  DOI: 10.1038/s41593-019-0539-4.
  GEO accession: GSE138852
  Brain region: entorhinal cortex
  Nuclei: 13,214 (post-QC)
  Subjects: 12 (6 AD, 6 control)
  Cell-type labels: oupSample.cellType (astro / oligo / neuron / mg / OPC / endo / unID / doublet)

NOTE: GSE138852 is Grubman et al. 2019 (entorhinal cortex, Nature Neuroscience),
NOT Mathys et al. 2019 (Nature 570:332-337; ROSMAP prefrontal cortex).

This cohort is INDEPENDENT of SEA-AD/Gabitto (discovery cohort).

Usage:
    python3 fetch_cohort2.py
"""

import gzip
import json
import os
import urllib.request

import pandas as pd

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA_DIR = os.path.join(REPO_ROOT, "data", "replication_AD")
RESULTS_DIR = os.path.join(REPO_ROOT, "results", "M7_replication")
CORE_LOCI_TSV = os.path.join(REPO_ROOT, "results", "M7_genetic_anchor", "core_loci.tsv")
META_JSON = os.path.join(RESULTS_DIR, "cohort2_meta.json")

# GEO supplementary files
GEO_BASE = (
    "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE138nnn/GSE138852/suppl/"
)
COUNTS_URL = GEO_BASE + "GSE138852_counts.csv.gz"
COVARIATES_URL = GEO_BASE + "GSE138852_covariates.csv.gz"

COUNTS_LOCAL = os.path.join(DATA_DIR, "GSE138852_counts.csv.gz")
COVARIATES_LOCAL = os.path.join(DATA_DIR, "GSE138852_covariates.csv.gz")

# Astrocyte markers required for validation
ASTROCYTE_MARKERS = {"AQP4", "GFAP", "SLC1A2"}
ASTROCYTE_LABEL = "astro"  # value in oupSample.cellType column


# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

class _MockAdataLike:
    """Minimal object wrapping a gene index so validate_cohort works on both
    real anndata objects and this lightweight wrapper."""
    def __init__(self, genes):
        self.var = pd.DataFrame(index=list(genes))
        self.n_vars = len(self.var)


def validate_cohort(adata_or_wrapper) -> None:
    """Raise ValueError if required astrocyte marker genes are absent from features.

    Parameters
    ----------
    adata_or_wrapper:
        Any object with a ``.var`` attribute whose index contains gene names
        (e.g. an anndata.AnnData or the internal _MockAdataLike wrapper).
    """
    features = set(adata_or_wrapper.var.index)
    missing = ASTROCYTE_MARKERS - features
    if missing:
        found = ASTROCYTE_MARKERS & features
        raise ValueError(
            f"astrocyte marker genes missing from cohort features: {sorted(missing)}. "
            f"Found: {sorted(found)}. "
            "Cannot confirm astrocyte identity without canonical markers."
        )


# ---------------------------------------------------------------------------
# Download helpers
# ---------------------------------------------------------------------------

def _download(url: str, dest: str) -> None:
    if os.path.exists(dest):
        print(f"  [cache] {os.path.basename(dest)} already exists, skipping download.")
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    print(f"  Downloading {os.path.basename(dest)} ...")
    # Use curl (system-level cert bundle handles NCBI FTP without SSL issues).
    import subprocess
    import shutil
    if not shutil.which("curl"):
        raise RuntimeError(
            "curl not found. Install curl or manually place the files at:\n"
            f"  {dest}\n"
            "via: curl -sL <url> -o <dest>"
        )
    result = subprocess.run(
        ["curl", "-sL", url, "-o", dest],
        capture_output=True,
    )
    if result.returncode != 0:
        raise RuntimeError(
            f"curl failed (exit {result.returncode}): {result.stderr.decode()}"
        )
    size_mb = os.path.getsize(dest) / 1e6
    print(f"  Done ({size_mb:.1f} MB)")


# ---------------------------------------------------------------------------
# Core logic
# ---------------------------------------------------------------------------

def load_core_lncrna_names() -> list:
    """Return gene names of the AD pan-NI core lncRNAs from core_loci.tsv."""
    df = pd.read_csv(CORE_LOCI_TSV, sep="\t")
    lncrna_df = df[df["kind"] == "lncRNA"]
    return list(lncrna_df["lncRNA"].values)


def load_counts_and_covariates(counts_path: str, covariates_path: str):
    """Load the GSE138852 processed matrix.

    Returns
    -------
    genes : list of str
        All gene/feature names (rows of the count matrix).
    cov_df : pd.DataFrame
        Cell-level metadata with columns including
        oupSample.cellType and oupSample.batchCond.
    """
    print("  Parsing covariates ...")
    cov_df = pd.read_csv(covariates_path, index_col=0)

    print("  Reading gene list from counts matrix ...")
    genes = []
    with gzip.open(counts_path, "rt") as fh:
        fh.readline()  # skip header (cell barcodes)
        for line in fh:
            gene = line.split(",")[0].strip('"')
            genes.append(gene)

    return genes, cov_df


def select_astrocytes(cov_df: pd.DataFrame):
    """Return a filtered DataFrame of astrocyte nuclei."""
    astro_mask = cov_df["oupSample.cellType"] == ASTROCYTE_LABEL
    return cov_df[astro_mask]


def extract_donors(cov_df: pd.DataFrame):
    """Extract donor/batch IDs and per-condition counts.

    The barcode suffix (e.g. 'AD5_AD6') encodes a pooled batch of 2 donors.
    We report batches as the donor unit for metadata (6 batches = 12 individuals).
    """
    cov_df = cov_df.copy()
    # Extract donor/batch suffix: barcode is 16 ACGT chars + '_' + batch-id
    # e.g. 'AAACCTGGTAGAAAGG_AD5_AD6' -> 'AD5_AD6'
    # str.split on Index preserves the original string index so assignment aligns.
    cov_df["batch"] = (
        cov_df.index.str.split("_").str[1:].str.join("_")
    )
    cov_df["condition"] = cov_df["oupSample.batchCond"]

    batches_ad = set(
        cov_df.loc[cov_df["condition"] == "AD", "batch"].dropna()
    )
    batches_ct = set(
        cov_df.loc[cov_df["condition"] == "ct", "batch"].dropna()
    )
    return batches_ad, batches_ct


def compute_lncrna_coverage(genes: list, core_lncrnas: list) -> dict:
    """Return coverage stats for the core lncRNAs in this cohort's feature set."""
    gene_set = set(genes)
    present = [g for g in core_lncrnas if g in gene_set]
    absent = [g for g in core_lncrnas if g not in gene_set]
    fraction = len(present) / len(core_lncrnas) if core_lncrnas else 0.0
    return {
        "n_core_lncrnas": len(core_lncrnas),
        "n_present": len(present),
        "n_absent": len(absent),
        "coverage_fraction": round(fraction, 4),
        "present": sorted(present),
        "absent": sorted(absent),
    }


def main() -> dict:
    """Download, validate, and characterise the replication cohort.

    Writes results/M7_replication/cohort2_meta.json and returns the dict.
    """
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(RESULTS_DIR, exist_ok=True)

    # 1. Download
    print("[1] Downloading GSE138852 files ...")
    _download(COUNTS_URL, COUNTS_LOCAL)
    _download(COVARIATES_URL, COVARIATES_LOCAL)

    # 2. Load
    print("[2] Loading data ...")
    genes, cov_df = load_counts_and_covariates(COUNTS_LOCAL, COVARIATES_LOCAL)

    # 3. Validate (astrocyte markers present)
    print("[3] Validating astrocyte markers ...")
    wrapper = _MockAdataLike(genes)
    validate_cohort(wrapper)
    print("  Validation PASSED — AQP4, GFAP, SLC1A2 present.")

    # 4. Select astrocytes
    print("[4] Selecting astrocyte nuclei ...")
    astro_df = select_astrocytes(cov_df)
    n_astrocytes = len(astro_df)
    print(f"  Astrocytes: {n_astrocytes}")

    # 5. Donor/batch stats
    print("[5] Extracting donor/batch info ...")
    batches_ad, batches_ct = extract_donors(cov_df)
    # Each batch = 2 pooled individuals; this counts pooled BATCHES, not donors
    # (the public Grubman GSE138852 release is batch-pooled).
    n_batches = len(batches_ad) + len(batches_ct)
    n_ad = len(batches_ad)
    n_ct = len(batches_ct)
    # Estimated individual count (each batch ~2 individuals)
    n_individuals_estimated = n_batches * 2

    # 6. Core lncRNA coverage
    print("[6] Computing core lncRNA coverage ...")
    core_lncrnas = load_core_lncrna_names()
    coverage = compute_lncrna_coverage(genes, core_lncrnas)
    print(
        f"  Core lncRNA coverage: {coverage['n_present']}/{coverage['n_core_lncrnas']} "
        f"({coverage['coverage_fraction']*100:.1f}%)"
    )

    # 7. Assemble metadata
    meta = {
        "source": {
            "accession": "GSE138852",
            "reference": "Grubman A et al. (2019) A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease reveals cell-type-specific gene expression regulation. Nature Neuroscience 22:2087-2097.",
            "pmid": 31768052,
            "doi": "10.1038/s41593-019-0539-4",
            "brain_region": "entorhinal cortex",
            "format": "processed cell x gene CSV (genes as rows)",
            "counts_file_mb": round(os.path.getsize(COUNTS_LOCAL) / 1e6, 1),
            "covariates_file_kb": round(os.path.getsize(COVARIATES_LOCAL) / 1e3, 1),
        },
        "n_total_cells": len(cov_df),
        "n_astrocytes": n_astrocytes,
        "n_batches": n_batches,
        "n_AD_batches": n_ad,
        "n_control_batches": n_ct,
        "n_individuals_estimated": n_individuals_estimated,
        "note_batches": (
            "The public Grubman GSE138852 release is batch-pooled: individuals were "
            "multiplexed as pairs, so this counts pooled BATCHES, not donors. "
            "6 batches correspond to ~12 individuals (6 AD, 6 control per Grubman et al. 2019)."
        ),
        "n_genes_features": len(genes),
        "astrocyte_markers_present": sorted(ASTROCYTE_MARKERS),
        "core_lncrna_coverage": coverage,
    }

    # 8. Write JSON
    with open(META_JSON, "w") as fh:
        json.dump(meta, fh, indent=2)
    print(f"\n[Done] Metadata written to: {META_JSON}")

    return meta


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    result = main()
    print("\n--- cohort2_meta.json summary ---")
    print(json.dumps(result, indent=2))
