# Exploratory outputs — NOT used in the manuscript

The files in this directory are **exploratory analyses that are NOT used in the
Brain Research manuscript, figures, or supplementary tables**. They are retained
only as provenance of what was attempted. The manuscript makes **no
colocalization claim and no eVariant–GWAS concordance claim**; nothing here is
ingested by `assemble_table.py`, `genetic_anchor_master.tsv`, the figures, or the
supplementary tables.

## Contents

- **`coloc_pp4.tsv`** — approximate Wakefield-ABF "colocalization" output from
  `code/09_genetic_anchor/coloc_stretch.py`. This is **not a valid
  colocalization**: the implementation scales priors by the number of SNPs, does
  not properly exclude the shared-SNP configuration in H3, and approximates the
  standard error as 1/√N; moreover the GTEx public API returns only nominally
  significant variant–gene pairs, not the full cis-window summary statistics that
  colocalization requires. The v7 honest downgrade removed all PP4 numbers from
  the manuscript. The manuscript states only that "colocalization was not
  performed."

- **`eqtl_concordance.tsv`** — per-priority-lncRNA eVariant-vs-GWAS-locus
  "concordance" flags (LD-proxy positional test), computed by
  `code/09_genetic_anchor/eqtl_annotation.py`. These columns were dropped from the
  active `eqtl_annotation.tsv` in the v7 honest downgrade because the manuscript
  makes no claim that any eVariant coincides with a GWAS signal. The active eQTL
  annotation reports presence and level only (gene, kind, eqtl_present,
  eqtl_level, tissues, n_eqtl).
