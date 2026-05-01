"""
Build MS AnnData from MatrixMarket + metadata.
Filter to astrocytes only.
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import scanpy as sc
from scipy.io import mmread
from scipy.sparse import csr_matrix

MTX_DIR = Path("data/intermediate/GSE277430_MS")
META_PATH = Path("data/raw/GSE277430_MS_snRNAseq/GSE277430_metadata.tsv.gz")
OUT_PATH = Path("data/intermediate/MS_astrocyte_subset.h5ad")
OUT_PATH.parent.mkdir(parents=True, exist_ok=True)

print("[1] Loading metadata...")
meta = pd.read_csv(META_PATH, sep="\t")
print(f"  shape: {meta.shape}")
print(f"  columns first 10: {list(meta.columns[:10])}")
print(f"  expertAnno.l1 counts: {dict(meta['expertAnno.l1'].value_counts())}")

# Filter to astrocytes
ast_meta = meta[meta["expertAnno.l1"] == "AST"].copy()
print(f"  Astrocytes: {len(ast_meta)}")

print("\n[2] Loading sparse matrix (this may take a few minutes)...")
import gzip
import io
mtx_path = MTX_DIR / "matrix.mtx.gz"
print(f"  Reading: {mtx_path}")
with gzip.open(mtx_path, "rb") as f:
    matrix = mmread(f).tocsc()
print(f"  Matrix shape: {matrix.shape}")

# Load barcodes & genes
barcodes = pd.read_csv(MTX_DIR / "barcodes.tsv", header=None)[0].tolist()
genes = pd.read_csv(MTX_DIR / "genes.tsv", header=None)[0].tolist()
print(f"  barcodes: {len(barcodes)}, genes: {len(genes)}")

# Find astrocyte indices
print("\n[3] Subsetting to astrocytes...")
barcode_to_idx = {b: i for i, b in enumerate(barcodes)}
ast_idx = []
ast_barcodes_kept = []
for bc in ast_meta["barcodes"]:
    if bc in barcode_to_idx:
        ast_idx.append(barcode_to_idx[bc])
        ast_barcodes_kept.append(bc)
ast_idx = np.array(ast_idx)
print(f"  matched astrocyte cells: {len(ast_idx)}")

# Subset: matrix is gene x cell -> we want cell x gene for AnnData
ast_matrix = matrix[:, ast_idx].T.tocsr()
print(f"  subset matrix shape: {ast_matrix.shape}")

# Build AnnData
ast_meta_kept = ast_meta.set_index("barcodes").loc[ast_barcodes_kept].reset_index()
import anndata as ad
adata = ad.AnnData(
    X=ast_matrix,
    obs=ast_meta_kept.set_index("barcodes"),
    var=pd.DataFrame(index=pd.Index(genes, name="gene_symbol")),
)
print(f"\n[4] AnnData built: {adata.shape}")
print(f"  By disease: {dict(adata.obs['disease'].value_counts())}")
print(f"  By pathology_class: {dict(adata.obs['pathology_class'].value_counts())}")

del matrix, ast_matrix
gc.collect()

print(f"\n[5] Writing h5ad: {OUT_PATH}")
adata.write(OUT_PATH, compression="gzip")
print(f"  size: {OUT_PATH.stat().st_size / 1e6:.0f} MB")
