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

All datasets analysed in this study are publicly available through their original sources, and Supplementary Table 1 lists every one with its identifier, cell and donor counts and the SHA-256 checksum of the downloaded file. Alzheimer's disease discovery: Seattle Alzheimer's Disease Brain Cell Atlas middle temporal gyrus astrocyte subset, CZ CELLxGENE Discover dataset 53f96bc7-3f23-444c-aa4f-4c69d62906bd. Alzheimer's disease replication: GEO GSE138852. Amyotrophic lateral sclerosis discovery: CELLxGENE collection aee9c366-f2fb-470b-8937-577d5d87d3fc. Amyotrophic lateral sclerosis replication: CELLxGENE dataset e2a00644-0a48-4815-ae87-d562045114f5. Multiple sclerosis discovery: GEO GSE277430. Multiple sclerosis replication: CELLxGENE dataset dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503. Major depressive disorder: GEO GSE262854. Disorder risk loci were obtained from the NHGRI-EBI GWAS Catalog ontology-annotated associations accessed on 2026-06-01 (GRCh38); because that release pointer is not immutable, the exact locus sets and their checksums are deposited with the analysis code. Brain cis-eQTL annotations were obtained from GTEx v8.

Complete differential-expression tables for every cohort are provided as Supplementary Data, one sheet per cohort. All other processed analytic output is provided as Supplementary Tables 1-11.

## Code Availability

All analysis code is publicly available at https://github.com/hidenori-tani/paper-astrocyte-lncrna-atlas under an MIT licence. The repository contains the scripts for data acquisition, quality control, donor-level covariate-adjusted differential expression, separation of subtype composition from within-subtype expression, chromosome annotation and panel definition, independent-cohort differential expression, out-of-sample resampling tests, the reviewer-requested sensitivity and background analyses, and the builders that reproduce every figure and supplementary table, together with the manuscript's own machine checks and their negative controls. Random seeds and the SHA-256 checksum of every input file are recorded with the results, and the aggregated count matrices supplied to DESeq2 are deposited with their sample tables for the discovery cohort, the within-subtype analysis, the replication cohort and both independent validation cohorts. An archived release of the repository is deposited at Zenodo under https://doi.org/10.5281/zenodo.21824683, which resolves to the most recent archived version.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the author used large language model (LLM)-based tools (OpenAI ChatGPT and Anthropic Claude) for language assistance (improving grammar, clarity, and stylistic consistency) and coding support (code debugging and refactoring). All use was under the author's direct oversight and responsibility. The author reviewed and edited all AI-assisted content and takes full responsibility for the content of the publication. LLM tools were not used for study design, data analysis, generation of original scientific content, interpretation of results, or formulation of conclusions.
