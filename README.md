# A replicated astrocyte lncRNA signature of Alzheimer's disease is inverted in ALS

Analysis code and processed results for a donor-level study of astrocyte long non-coding
RNAs (lncRNAs) across Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS),
multiple sclerosis (MS) and major depressive disorder (MDD).

**Author:** Hidenori Tani, Department of Health Pharmacy, Yokohama University of Pharmacy
**ORCID:** [0000-0001-6390-4136](https://orcid.org/0000-0001-6390-4136)
**Status:** under revision at *Brain Research* (BRAINRES-D-26-01221)
**Licence:** MIT (see `LICENSE`)

## What this study does

A signature is defined in **one** disorder and tested **out of sample** everywhere else.
Nuclei from the same donor are not independent, so donors are the unit of inference
throughout, and the discovery design adjusts for sex, age at death and assay chemistry.

1. **Discovery (AD).** Donor-level pseudobulk DESeq2 on 70,009 SEA-AD astrocytes from
   88 donors gives 1,019 down-regulated autosomal lncRNAs after sex-chromosome
   transcripts are removed.
2. **Not composition.** Astrocyte subtype proportions do not differ between donor groups
   (all FDR ≥ 0.47), and 1,011 of 1,012 testable members remain down-regulated inside the
   dominant homeostatic subtype alone.
3. **Independent AD replication.** 32 of 41 testable members concordant against a
   resampling null of 41.2% (P < 0.0001).
4. **Outside AD.** Concordant in the MS discovery cohort (P < 0.0001); **inconclusive**
   in an independent MS cohort where only 5 of 32 core members are testable;
   **inverted** in ALS in both a C9orf72 cohort (Spearman ρ = −0.25) and an independent
   motor-cortex cohort not restricted to C9orf72 carriers (ρ = −0.15).

The inversion survives controls for global normalisation, expression level and threshold
choice. These astrocyte lncRNA changes are disorder-specific, not pan-neuroinflammatory.

> **Note on the previous version.** An earlier version of this work reported a
> 25-lncRNA "pan-neuroinflammation core" across four disorders. That panel was selected
> by intersecting cell-level statistics computed in the same cohorts in which its
> agreement was then reported, so its consistency was partly built into the selection.
> Tested out of sample it is not significant in either independent cohort, and the claim
> is withdrawn. Two further claims of that version — expansion of the disease-associated
> astrocyte subtype, and functional enrichment of host genes — also do not survive
> donor-level testing and a matched enrichment background, and are likewise withdrawn.

## Statistics

Because signature members are co-regulated and pre-selected on the discovery contrast, a
binomial test against 0.5 is not a valid null. Directional agreement is assessed against
an **empirical null**: 10,000 size-matched sets drawn from lncRNAs unrelated to the
discovery contrast (FDR ≥ 0.5), measured in the cohort under test. Seed 42 is recorded
with every result.

## Repository layout

```
code/
  01_data_ingestion/     public dataset acquisition
  02_qc/                 quality control, lncRNA filtering, pseudobulk
  03_cross_disease/      cross-cohort comparison
  04_enrichment/         host-gene over-representation
  05_F5_AI/  06_M6_colab/  exploratory multimodal model (supplementary only)
  07_reference_verification/  PubMed/CrossRef reference checks
  08_figures/            legacy figure builders
  09_genetic_anchor/  10_replication_AD/   genetic annotation, AD replication
  11_validation_cohorts/ independent ALS and MS cohorts, out-of-sample concordance
  12_covariate_adjusted/ covariate-adjusted DE, composition vs within-subtype, chromosomes
  13_revision_analyses/  threshold sensitivity, GO backgrounds, detectability
results/
  M1/  M7_*/             discovery and first-round results
  M8_validation/         out-of-sample concordance and validation-cohort DE
  M9_covariate_adjusted/ four nested designs, within-subtype, composition
  M10_replicated_core/   Panel A / Panel B, replicated core
  M11_revision/          reviewer-requested supporting analyses
  M12_deposit/           the count matrices actually handed to DESeq2, per cohort
manuscript/v8_revision_R1/   current manuscript source, figures, gates
```

## Data

All input data are public. Every downloaded file is recorded with its SHA-256 checksum in
`results/M8_validation/provenance.json` and in Supplementary Table 1.

| Role | Disorder | Region | Source | Identifier |
|---|---|---|---|---|
| discovery | AD | middle temporal gyrus | CELLxGENE | `53f96bc7-3f23-444c-aa4f-4c69d62906bd` |
| replication | AD | entorhinal cortex | GEO | `GSE138852` |
| out-of-sample | ALS (C9orf72) | frontal cortex | CELLxGENE | `aee9c366-f2fb-470b-8937-577d5d87d3fc` |
| out-of-sample | ALS | primary motor cortex | CELLxGENE | `e2a00644-0a48-4815-ae87-d562045114f5` |
| out-of-sample | MS | cortex, white matter | GEO | `GSE277430` |
| out-of-sample | MS | white matter | CELLxGENE | `dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503` |
| description only | MDD | amygdala | GEO | `GSE262854` |

Raw data are not redistributed here (`.gitignore` excludes `data/`); the scripts in
`code/01_data_ingestion/` and `code/11_validation_cohorts/` download them from the
sources above.

`results/M12_deposit/` holds the aggregated count matrices that were handed to DESeq2,
one per cohort, with the accompanying sample table. They are written by the same
functions that produce the differential expression, so they are the inputs that were
analysed rather than a re-derivation: re-running the scripts reproduces the committed
differential-expression tables byte for byte.

## Reproducing

```bash
pip install scanpy anndata pydeseq2 pandas numpy scipy statsmodels matplotlib openpyxl

python3 code/12_covariate_adjusted/ad_covariate_DE.py           # discovery signature
python3 code/12_covariate_adjusted/composition_vs_expression.py # composition vs expression
python3 code/12_covariate_adjusted/annotate_chromosomes.py      # Panel A / Panel B
python3 code/11_validation_cohorts/validation_pseudobulk_DE.py  # independent cohorts
python3 code/11_validation_cohorts/concordance_test.py          # out-of-sample tests
python3 code/13_revision_analyses/reviewer_point_analyses.py    # sensitivity, detectability
python3 code/13_revision_analyses/host_gene_enrichment.py       # both GO backgrounds
python3 manuscript/v8_revision_R1/figures/build_figures_v8.py   # Figures 1-5
python3 manuscript/v8_revision_R1/check_revision_gates.py       # manuscript gates
python3 manuscript/v8_revision_R1/check_revision_gates.py --self-test   # gates' own controls
```

## Citing

Please cite the paper once published. The archived release of this repository carries its
own DOI; use the concept DOI so that the citation resolves to the latest version.

## Related prior work by the author

- Tani 2012 *Genome Research* — BRIC-seq genome-wide RNA half-life
- Tani 2017 *Drug Discov Ther* — short-lived non-coding transcripts (SLiTs)
- Tani 2025 *J Biochem* — RMST across cancer and disease
- Tani 2025 *Biology (Basel)* — biomolecules interacting with lncRNAs
- Tani 2025 *Anal Sci* — metabolic labelling of RNA (SLAM-seq / TT-seq / BRIC-seq)
