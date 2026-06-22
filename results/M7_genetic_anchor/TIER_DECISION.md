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

## Notes

- `coloc_pp4` is NaN for all rows — formal colocalisation (PP4) is Task 7.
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
