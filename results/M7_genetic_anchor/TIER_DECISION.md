# Tier Decision — Pan-NI Genetic Annotation (downgraded)

## Achieved Tier: **2**

**Rationale:** 5 core lncRNA(s) positionally overlap a disorder GWAS locus (±100 kb): LINC01572, MEF2C-AS1, NCK1-DT, PAXBP1-AS1, ZFHX4-AS1. Panel-level permutation enrichment is not significant. Reported as genetic context only (no colocalization claimed).

**Permitted claim (exact wording):**
> a subset of core lncRNAs reside in established disease GWAS loci, providing genetic context; the panel is not globally enriched for GWAS risk loci

## Evidence drivers (positional GWAS overlap)

Core lncRNAs that positionally overlap a disorder GWAS locus (±100 kb),
with their descriptive brain-eQTL level:

- **LINC01572** (AD,MDD): positional GWAS overlap; no brain eQTL
- **MEF2C-AS1** (AD,MDD): positional GWAS overlap; brain eQTL present (host-level)
- **NCK1-DT** (MDD): positional GWAS overlap; brain eQTL present (lncRNA-level)
- **PAXBP1-AS1** (AD): positional GWAS overlap; brain eQTL present (lncRNA-level)
- **ZFHX4-AS1** (MDD): positional GWAS overlap; brain eQTL present (lncRNA-level)

## Enrichment (permutation, computed from enrichment_stats.json)

enrichment_sig (any disorder p < 0.05) = **False**
  - AD: enrichment p = 0.7872
  - ALS: enrichment p = 1.0000
  - MS: enrichment p = 1.0000
  - MDD: enrichment p = 0.3007

## Notes

- This table reports POSITIONAL GWAS overlap and DESCRIPTIVE eQTL level only.
- eVariant–GWAS concordance and colocalization (PP4) are NOT reported: the
  former host-gene-body proxy manufactured concordance, and the approximate
  coloc (coloc_stretch.py) is not a valid colocalization. The manuscript makes
  neither claim.
- Overlap window: GWAS locus ±100 kb (permissive given the large merged-locus
  sets: 862 AD / 583 MDD / 180 MS / 32 ALS).
