# Convert dgCMatrix RDS to Matrix Market format for Python loading
# Output:
#   - data/intermediate/GSE277430_MS/matrix.mtx.gz (sparse matrix)
#   - data/intermediate/GSE277430_MS/genes.tsv (rownames)
#   - data/intermediate/GSE277430_MS/barcodes.tsv (colnames)

suppressPackageStartupMessages({
  library(Matrix)
})

rds_path <- "data/raw/GSE277430_MS_snRNAseq/GSE277430_normCount.rds.gz"
out_dir <- "data/intermediate/GSE277430_MS"
dir.create(out_dir, recursive = TRUE, showWarnings = FALSE)

cat("Decompressing RDS...\n")
tmp_rds <- tempfile(fileext = ".rds")
con_in <- gzfile(rds_path, "rb")
con_out <- file(tmp_rds, "wb")
repeat {
  buf <- readBin(con_in, what = "raw", n = 1e7)
  if (length(buf) == 0) break
  writeBin(buf, con_out)
}
close(con_in); close(con_out)

cat("Loading RDS...\n")
mat <- readRDS(tmp_rds)
unlink(tmp_rds)
cat("Class:", class(mat), "Dim:", paste(dim(mat), collapse = " x "), "\n")
cat("Sample row names:", paste(head(rownames(mat), 5), collapse = ", "), "\n")
cat("Sample col names:", paste(head(colnames(mat), 5), collapse = ", "), "\n")

cat("Writing matrix.mtx...\n")
writeMM(mat, file.path(out_dir, "matrix.mtx"))
cat("Writing genes/barcodes...\n")
writeLines(rownames(mat), file.path(out_dir, "genes.tsv"))
writeLines(colnames(mat), file.path(out_dir, "barcodes.tsv"))

cat("Compressing matrix.mtx...\n")
system(paste("gzip -f", shQuote(file.path(out_dir, "matrix.mtx"))))

cat("Done. Files in:", out_dir, "\n")
