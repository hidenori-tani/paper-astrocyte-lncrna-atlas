# Convert GSE277430 Seurat RDS to AnnData h5ad
# Outputs:
#   - data/intermediate/MS_snRNAseq_brain.h5ad

suppressPackageStartupMessages({
  args <- commandArgs(trailingOnly = TRUE)
  rds_path <- if (length(args) >= 1) args[1] else "data/raw/GSE277430_MS_snRNAseq/GSE277430_normCount.rds.gz"
  out_path <- if (length(args) >= 2) args[2] else "data/intermediate/MS_snRNAseq_brain.h5ad"
})

cat("Loading RDS:", rds_path, "\n")
# Decompress to temp file first since readRDS(gzfile()) can fail on large files
tmp_rds <- tempfile(fileext = ".rds")
cat("Decompressing to temp:", tmp_rds, "\n")
con_in <- gzfile(rds_path, "rb")
con_out <- file(tmp_rds, "wb")
chunk_size <- 1e7
repeat {
  buf <- readBin(con_in, what = "raw", n = chunk_size)
  if (length(buf) == 0) break
  writeBin(buf, con_out)
}
close(con_in); close(con_out)
cat("Decompressed size:", file.size(tmp_rds), "bytes\n")
obj <- readRDS(tmp_rds)
cat("Object class:", class(obj), "\n")

# Inspect structure
if (is(obj, "Seurat")) {
  cat("Seurat detected.\n")
  cat("Cells:", ncol(obj), "Features:", nrow(obj), "\n")
  cat("Assays:", paste(names(obj@assays), collapse = ", "), "\n")
  cat("Default assay:", DefaultAssay(obj), "\n")
  cat("Metadata cols (first 30):\n")
  print(head(colnames(obj@meta.data), 30))

  # Check whether SeuratDisk available
  if (!requireNamespace("SeuratDisk", quietly = TRUE)) {
    cat("\nSeuratDisk not installed. Installing...\n")
    install.packages("remotes", repos = "https://cloud.r-project.org")
    remotes::install_github("mojaveazure/seurat-disk", upgrade = "never")
  }
  library(SeuratDisk)

  # Save as h5Seurat then convert
  h5s_path <- sub("\\.h5ad$", ".h5seurat", out_path)
  cat("Saving h5Seurat:", h5s_path, "\n")
  SaveH5Seurat(obj, filename = h5s_path, overwrite = TRUE)
  cat("Converting to h5ad:", out_path, "\n")
  Convert(h5s_path, dest = "h5ad", overwrite = TRUE)
  unlink(h5s_path)
  cat("Done.\n")
} else if (is(obj, "SingleCellExperiment") || is(obj, "dgCMatrix")) {
  cat("Object is", class(obj), "- need different handling.\n")
  saveRDS(list(class = class(obj), summary = capture.output(str(obj, max.level = 2))),
          file = sub("\\.h5ad$", "_inspect.rds", out_path))
} else if (is.list(obj)) {
  cat("List with", length(obj), "elements. Names:\n")
  print(names(obj))
  for (n in names(obj)) {
    cat("  $", n, ": ", class(obj[[n]])[1], " dim/length=", paste(dim(obj[[n]]) %||% length(obj[[n]]), collapse = "x"), "\n")
  }
} else {
  cat("Unknown class. str() output:\n")
  str(obj, max.level = 2)
}
