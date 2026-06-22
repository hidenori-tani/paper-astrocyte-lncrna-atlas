# Tier Decision — Pan-NI Genetic Anchor Analysis

## Achieved Tier: **2**

**Rationale:** 2 core lncRNA(s) overlap a GWAS locus and have concordant eQTL evidence: MEF2C-AS1, NCK1-DT.

**Permitted claim (exact wording):**
> a subset of core lncRNAs reside in established disease GWAS loci, providing genetic context; the panel is not globally enriched for GWAS risk loci

## Evidence drivers

The following core lncRNAs drive the Tier decision,
listed with their overlapping disorder(s) and evidence level:

- **LINC01572** (AD,MDD): GWAS overlap only, no eQTL
- **MEF2C-AS1** (AD,MDD): host-level eQTL concordant
- **NCK1-DT** (MDD): lncRNA-level eQTL concordant
- **PAXBP1-AS1** (AD): eQTL present (lncRNA-level, not concordant)
- **ZFHX4-AS1** (MDD): eQTL present (lncRNA-level, not concordant)

## Task 7 STRETCH — Wakefield ABF Colocalization Results

Approximate coloc (Giambartolomei et al. 2014 / Wakefield ABF) was attempted for
the 2 priority concordant hits vs. MDD GWAS (GCST009979, Levey 2021).

| Locus | Level | n_shared_SNPs | PP3 | PP4 | Feasible |
|-------|-------|--------------|-----|-----|---------|
| NCK1-DT | lncRNA | 232 | 0.7884 | **0.0154** | True |
| MEF2C | host | 25 | 0.0018 | **0.0031** | True |

**Neither locus reaches PP4 > 0.5. Tier stays at 2.**

Data-assembly limitation: The GTEx public API (`singleTissueEqtl`) returns only
nominally significant eQTL pairs, not all cis-variants. Formal coloc requires a
complete cis-scan (available in GTEx v8 bulk FTP download, ~30 GB, not fetched
here). Therefore these PP4 values should be treated as approximate signal checks
rather than definitive colocalization calls. Full coloc would require downloading
`Brain_Cerebellar_Hemisphere.v8.signif_variant_gene_pairs.txt.gz` and running
coloc.abf on the complete cis-window.

NCK1-DT × MDD: PP3=0.79 >> PP4=0.015 suggests that, among the shared nominally
significant eQTL SNPs, the GWAS and eQTL signals appear to peak at different
variants — consistent with distinct causal variants OR confounding from the
restricted (significant-only) eQTL set.

MEF2C × MDD: Only 25 shared SNPs; PP4 and PP3 both near-zero — uninformative.

## Notes

- `enrichment_sig` = False: permutation enrichment tests (Task 4) found
  no significant global enrichment (p > 0.05 for all four disorders).
- Concordance definition (corrected from Task 5): an eVariant is concordant
  with a GWAS locus if its position falls within
  `[locus.start - 100 kb, locus.end + 100 kb]` — i.e. inside the locus body
  OR within 100 kb of either boundary.
  Task 5 incorrectly measured distance only to the two locus endpoints, so
  variants inside wide loci (e.g. MEF2C eVariant inside chr5:88499708-88927603)
  were wrongly flagged discordant.
- `host_eqtl_concordant` uses the host gene body overlap as a proxy for the
  eVariant position (raw positions not stored in eqtl_annotation.tsv).
