# Statements and Declarations

## Funding

No funds, grants, or other support were received during the preparation of this manuscript.

## Competing Interests

The author has no relevant financial or non-financial interests to disclose.

## Author Contributions

H.T. conceived the study, designed the analyses, performed all computational work, interpreted the results, and wrote the manuscript.

## Ethics Approval

This study did not involve any new human or animal subjects. All single-nucleus RNA sequencing datasets analysed in this work are publicly available, de-identified human cortical tissue datasets generated and released by the original consortia under their own ethics approvals. No additional institutional review board (IRB) approval was required.

## Consent to Participate

Not applicable. The original studies obtained informed consent from participants or appropriate next of kin; the public releases of these datasets contain only de-identified data.

## Consent to Publish

Not applicable. No individually identifiable participant data are included in this manuscript.

## Data Availability

All single-nucleus RNA sequencing datasets analysed in this study are publicly available through their original sources. Specifically: the Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD) middle temporal gyrus astrocyte subset is available via the Chan Zuckerberg Initiative CELLxGENE Discover platform (https://cellxgene.cziscience.com); the C9orf72-amyotrophic lateral sclerosis (ALS) dataset is available via CELLxGENE (collection ID aee9c366-f2fb-470b-8937-577d5d87d3fc); the multiple sclerosis (MS) dataset is available via the National Center for Biotechnology Information Gene Expression Omnibus (GEO) accession GSE277430; and the major depressive disorder (MDD) dataset is available via GEO accession GSE262854. The independent Alzheimer's disease replication cohort (Grubman et al. 2019, entorhinal cortex) is available via GEO accession GSE138852. The disorder GWAS risk loci were obtained from the NHGRI-EBI GWAS Catalog ontology-annotated full associations (releases/latest/), accessed on 2026-06-01 (GRCh38), by aggregating genome-wide-significant lead variants across all curated associations mapped to each disorder's disease ontology term (AD, ALS, MS, MDD), with Bellenguez et al. [50], van Rheenen et al. [51], the International Multiple Sclerosis Genetics Consortium [52], and Howard et al. [53] cited as the landmark GWAS for each disorder; because `releases/latest/` is not immutable, the exact locus sets and their SHA256 checksums are deposited (gwas_loci_source.json) for reproducibility. Brain cis-eQTL annotations were obtained from GTEx v8. Processed analytic output—including the pan-neuroinflammation long non-coding RNA core panel, the independent-cohort replication results, the genetic-anchor (GWAS overlap and brain cis-eQTL) annotations, and the exploratory F5 ablation results—is provided as Supplementary Tables 1–8 and Supplementary Note S1.

## Code Availability

All custom analysis code is publicly available at https://github.com/hidenori-tani/paper-astrocyte-lncrna-atlas under an MIT licence. The repository includes the data ingestion, quality control, cross-disorder integration, functional enrichment, F5 multimodal classifier, cross-modal attention variant, reference verification, and figure-builder scripts used in this study.
