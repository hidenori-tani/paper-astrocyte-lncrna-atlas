# Methods

## Single-nucleus RNA sequencing data acquisition

Publicly available human cortical single-nucleus RNA sequencing datasets were obtained for four neurological disorders (Supplementary Table 1):

- **Alzheimer's disease (AD)**: Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD) middle temporal gyrus (MTG) astrocyte subset [19, 20], obtained via the CZ CELLxGENE Discover platform [21]. The astrocyte-specific h5ad file contains 70,009 cortical astrocyte nuclei from 88 donors annotated for cognitive status (dementia vs no dementia), Braak stage, ADNC score, APOE4 status, and astrocyte supertype (Astro_1 through Astro_6-SEAAD).
- **Amyotrophic lateral sclerosis (ALS)**: Frontal cortex single-nucleus RNA sequencing from C9orf72-ALS, C9-ALS/FTD, and age-matched control donors [22], obtained from CELLxGENE (collection ID aee9c366-f2fb-470b-8937-577d5d87d3fc). The dataset comprises 160,658 cells across 13 donors. The astrocyte subset (n = 11,618 cells: 8,760 ALS, 2,858 control) was extracted via cell type label.
- **Multiple sclerosis (MS)**: Cortical and white matter single-nucleus RNA sequencing from progressive MS donors and controls (Fagiani et al., 2025 [23]; GSE277430), obtained from NCBI GEO. The processed normalized count matrix (sparse dgCMatrix in R RDS format) was converted to MatrixMarket format using R/Matrix and loaded into AnnData. Cell type annotation provided by the original authors (`expertAnno.l1`) was used to extract astrocytes (AST class; n = 20,089). Differential expression compared chronic active demyelinated cortex (CX_Demye, n = 8,624) versus control cortex (CX_Ctrl, n = 5,776).
- **Major depressive disorder (MDD)**: Amygdala single-nucleus RNA sequencing from 6 MDD patients and 6 controls (GEO: GSE262854), obtained from NCBI GEO as 10x Cell Ranger output (filtered_feature_bc_matrix). The public release pools cells by condition, yielding 16,665 cells (8,552 MDD; 8,113 control). After Scanpy quality control (minimum 200 genes per cell, MT% < 20%) and Leiden clustering, astrocytes (n = 2,065: 1,071 MDD, 994 control) were identified by AQP4/GFAP/SLC1A2/ALDH1L1/S100B/GJA1 marker scoring.

## Quality control and lncRNA filtering

Processing was performed in Python 3.12 with Scanpy 1.12 [24], anndata [25], and ViennaRNA 2.7 [18]. SEA-AD and CELLxGENE data were used as preprocessed (already quality-control filtered, scVI-integrated, and cell-type-annotated by the original authors). For MDD and MS post-extraction, additional quality control removed cells with fewer than 200 genes detected or more than 20% mitochondrial transcripts.

For lncRNA-specific analysis, two filtering strategies were applied depending on annotation availability:
1. For datasets with explicit `feature_type` annotation (e.g., SEA-AD using GENCODE biotypes), genes with `feature_type == "lncRNA"` were retained (15,492 in SEA-AD; 14,873 in ALS).
2. For datasets without explicit lncRNA biotype annotation, filtering used the HGNC "RNA, long non-coding" locus group (n = 6,806 entries, retrieved 2026-05-01 from genenames.org REST API). Application of this HGNC filter to the MS and MDD datasets yielded 2,978 and 3,840 expressed lncRNA features, respectively.

## Differential expression analysis

Two complementary differential expression analyses were performed:

**Cell-level Wilcoxon rank-sum test**: Applied via Scanpy's `tl.rank_genes_groups` with `method="wilcoxon"`, contrasting disease versus control astrocytes. Multiple testing correction used Benjamini–Hochberg false discovery rate (FDR). This analysis maximizes statistical power but treats each cell as independent, potentially inflating significance for donor-level effects.

**Donor-level pseudobulk DESeq2**: For datasets with sufficient donor metadata (AD: 88 donors; MS: 16 samples), counts were aggregated per donor × condition group by summation, then analyzed by DESeq2 [26] using pyDESeq2 [27]. Genes detected in fewer than 3 samples were excluded. This analysis treats donors as the biological replicate, providing more conservative statistical inference than cell-level testing.

For ALS (13 donors) and MDD (2 pooled samples), donor-level pseudobulk was attempted but yielded limited power; results from cell-level Wilcoxon are reported with this limitation explicitly noted.

## Cross-disorder integration and pan-neuroinflammation core identification

Differential expression was computed independently within each disorder cohort, and pan-neuroinflammation candidates were identified by post-hoc intersection of significantly altered lncRNAs across cohorts; no joint cross-cohort batch-correction or embedding (e.g., Harmony, scVI cross-dataset) was performed, as the question addressed here is cross-disorder consistency of per-cohort signals rather than the construction of a unified embedding.

Differential expression results from each disorder were merged using Ensembl gene IDs (for AD and ALS, where Ensembl IDs were natively annotated) and HGNC gene symbols (for MS and MDD). Significance thresholds for inclusion in the pan-neuroinflammation core were FDR < 0.05 with |log₂ fold-change| > 0.25 in each dataset. Pan-neuroinflammation candidates were defined as lncRNAs consistently altered (same direction) in ≥ 3 of 4 disorders.

## Astrocyte subtype analysis

The SEA-AD astrocyte taxonomy [19, 20] defines six astrocyte supertypes including Astro_6-SEAAD, the disease-associated astrocyte (DAA) subtype. lncRNA expression in Astro_6-SEAAD versus all other astrocyte supertypes was compared via Scanpy `rank_genes_groups` with the `is_DAA` grouping. DAA proportion per donor was computed as (Astro_6-SEAAD cells) / (total astrocyte cells per donor), and compared between dementia and normal donors using a one-sided Mann–Whitney test.

## Functional enrichment analysis

For each pan-neuroinflammation core lncRNA, its sense gene partner was identified (for antisense lncRNAs, by stripping the standard suffixes -AS1/-AS2/-AS3/-AS4; for divergent transcripts, by stripping -DT). The resulting set of sense genes (n = 14 unique) was submitted to g:Profiler [28] via REST API, querying GO Biological Process, GO Molecular Function, GO Cellular Component, KEGG, Reactome, WikiPathways, miRTarBase, TRANSFAC, HPA, and CORUM databases. Significance was assessed at the FDR < 0.05 level using the g:SCS multiple testing correction.

## F5 multimodal analytical framework

### Training data curation

Training labels were derived from the AD differential expression analyses described above:

- **DAA-specific class** (n = 100): Top 100 lncRNAs by negative log₂ fold-change in the Astro_6-SEAAD-vs-other differential expression, FDR < 0.05.
- **Global-down class** (n = 100): Top 100 lncRNAs by negative log₂ fold-change in the AD donor-level pseudobulk dementia-vs-normal differential expression (FDR < 0.01), excluding any overlap with the DAA-specific class.
- **Pan-neuroinflammation up class** (n = 50): Top 50 lncRNAs by positive log₂ fold-change in the AD pseudobulk differential expression.
- **Negative controls** (n = 250): Random sample (random_state = 42) from lncRNAs with FDR > 0.5 in the AD pseudobulk differential expression, excluding any overlap with the above three classes.

For each lncRNA, the canonical transcript cDNA sequence was retrieved from Ensembl REST [29] via the `/lookup/id` and `/sequence/id` batch endpoints. Sequences were truncated to 1,022 nucleotides for compatibility with RNA-FM's 1,024-token context window (after addition of [CLS] and [SEP] tokens).

### Feature extraction

Three feature modalities were computed per lncRNA:

1. **Sequence embedding**: Mean-pooled token-level representations from RNA-FM [17] (640 dimensions), via the `multimolecule/rnafm` checkpoint on Hugging Face Hub (https://huggingface.co/multimolecule/rnafm), distributed under the original RNA-FM MIT license. Mean-pooling was chosen over [CLS]-token extraction because RNA-FM's masked-language-modeling pretraining objective does not heavily train a [CLS] aggregator. Inference used PyTorch [30] with Apple Metal Performance Shaders (MPS) acceleration on Apple M1 hardware.

2. **Secondary structure features**: Computed via ViennaRNA RNAfold [18], yielding minimum free energy (MFE), MFE per nucleotide (length-normalized), paired-base ratio (proportion of nucleotides in `(` or `)` pairing notation), and structure length.

3. **Sequence-derived turnover proxy features**: GC content (proportion of G + C nucleotides) and log-transformed transcript length, motivated by the established correlation of these features with mammalian RNA half-life [31].

For ablation analyses, additional 3-mer frequency features (64 dimensions) were also computed.

### Classification and evaluation

Gradient Boosting Classifier and Logistic Regression models from scikit-learn [32] were trained with five-fold stratified cross-validation, using scikit-learn default hyperparameters. The purpose of this analysis was to compare relative modality effectiveness across feature sets, not to maximize absolute predictive performance; hyperparameter tuning was therefore deliberately omitted to keep modality comparisons on equal footing. Features were standardized via StandardScaler in a sklearn Pipeline. Cross-validation folds were generated with `random_state = 42` for reproducibility. Performance was assessed by receiver operating characteristic area under the curve (ROC AUC) for binary tasks and accuracy for multi-class tasks.

Three classification tasks were evaluated:
- **Task 1**: Pan-neuroinflammation (DAA-specific + Global-down + Pan-UP, n = 250) vs Negative (n = 250).
- **Task 2**: Four-class classification (DAA / Global / UP / Negative).
- **Task 3**: DAA-specific (n = 100) vs other pan-neuroinflammation (n = 150) within the pan-neuroinflammation subset.

For each task, ablation across modality combinations (sequence-only, structure-only, turnover-only, and pairwise/full combinations) was performed to assess modality-specific contributions.

### Cross-modal attention F5 (M6 ablation)

To test whether learned cross-modal fusion improves over feature concatenation, a deep fine-tuned variant of F5 was additionally implemented in PyTorch. The architecture consisted of: (i) the RNA-FM model (multimolecule/rnafm) with selective unfreezing of the last two transformer encoder layers (~6M trainable parameters of the 99M total), (ii) an auxiliary feature projection layer mapping the six structure+turnover features to the 640-dimensional sequence embedding space, (iii) an 8-head multi-head cross-attention module with the auxiliary projection as query and RNA-FM token representations (with attention masking) as key/value, (iv) layer normalization with residual connection, and (v) a two-layer multi-layer perceptron (MLP) classification head with ReLU activation and dropout 0.3. Models were trained with AdamW (learning rate 1 × 10⁻⁴) for three epochs, batch size 4, with cross-entropy loss. Five-fold stratified cross-validation was performed identically to the classical pipeline. This experiment was executed on the Google Colab Free tier (NVIDIA T4 GPU, 16 GB VRAM) using the multimolecule library (https://huggingface.co/multimolecule/rnafm).

## Genetic annotation analysis

Pan-neuroinflammation core lncRNA and host-gene GRCh38 genomic coordinates were resolved via the mygene.info REST API; two loci that lacked genomic position information in mygene.info were confirmed via the Ensembl REST API [29].

Disorder risk loci were obtained from the NHGRI-EBI GWAS Catalog ontology-annotated full associations (releases/latest/), accessed on 2026-06-01 (GRCh38). Because `releases/latest/` is a moving pointer and is not immutable, the exact locus sets used here and their SHA256 checksums are deposited (gwas_loci_source.json) for reproducibility. For each disorder, genome-wide-significant lead variants (P < 5 × 10⁻⁸) were aggregated across **all** curated GWAS Catalog studies mapped to that trait's disease ontology term (MONDO_0004975, Alzheimer's disease; MONDO_0004976, amyotrophic lateral sclerosis; MONDO_0005301, multiple sclerosis; MONDO_0002009, major depressive disorder), rather than restricting to any single primary study. Bellenguez et al. [50], van Rheenen et al. [51], the International Multiple Sclerosis Genetics Consortium [52], and Howard et al. [53] are cited as the landmark GWAS for each disorder respectively, but the locus sets used here are the full ontology-aggregated catalog associations (862 AD, 32 ALS, 180 MS, and 583 MDD merged loci). Lead variants were merged into loci within a 500-kb window (GRCh38 coordinates). A core lncRNA was scored as overlapping when its gene body, extended by ±100 kb, intersected a merged genome-wide-significant GWAS risk-locus interval; because the aggregated locus sets are large, this overlap test is intentionally permissive rather than narrow. Enrichment of the core set near risk loci was tested by permutation (1,000 iterations) against a set of length-matched random genomic intervals, yielding an empirical P value per disorder.

Brain *cis*-eQTLs were annotated from GTEx v8 [54] across 13 brain tissues using versioned GENCODE identifiers. eQTLs for the lncRNA transcript itself were recorded separately from host-gene eQTLs; this annotation is descriptive (presence and level only), and we make no claim about whether any eVariant coincides with a GWAS signal. Formal colocalization was not performed: the public GTEx interface returns only significant variant–gene pairs rather than the full *cis*-window summary statistics that a formal analysis requires, so we report positional GWAS overlap and eQTL annotation only. For the MDD locus context, the curated GWAS Catalog associations include the Million Veteran Program major-depression meta-analysis [37].

## Independent-cohort replication

An independent Alzheimer's disease single-nucleus RNA-seq cohort (Grubman et al. [55]; GEO accession GSE138852; entorhinal cortex; 6 AD and 6 control individuals, pooled into 3 AD and 3 control batches in the public release) was used for replication. Astrocytes were selected using the dataset's cell-type annotation, yielding 2,171 astrocytes (472 AD and 1,699 control).

Differential expression of lncRNAs (AD versus control astrocytes) was computed both at the cell level (Wilcoxon rank-sum test on log-normalised counts, Benjamini–Hochberg FDR) and by donor-pair batch pseudobulk (DESeq2 [26] via pyDESeq2 [27]; 3 AD versus 3 control batches—this is a batch-level analysis, not a 6-vs-6 donor-level analysis, because the public release is batch-pooled). Cell-level Wilcoxon p-values treat individual nuclei as independent and therefore do not account for the non-independence of nuclei within a pooled batch (pseudoreplication); accordingly, the batch pseudobulk analysis and the across-gene directional binomial test are the primary statistical summaries, and cell-level FDR counts are reported only as supporting detail.

Replication of the AD pan-neuroinflammation core was assessed as consistency of effect direction with discovery (all core lncRNAs predicted to be down-regulated) and a two-sided binomial test against 0.5. Of the 25 pan-neuroinflammation core lncRNAs, 16 were present in the cohort's gene matrix; the remaining 9 were absent from the cohort's feature set. Two of the 16 present lncRNAs—TTTY10 and TTTY14—were excluded from the directional test because they reside on chromosome Y (the exclusion set is derived programmatically as chromosome == Y in the core-locus table) and are known to show sex-biased expression, paralleling the discovery atlas's exclusion of XIST as a sex-chromosome artifact; this leaves 14 tested (the 2 excluded rows are retained in Supplementary Table 8 with excluded_sex_chromosome=True for transparency). The binomial test against 0.5 assesses directional consistency of this core set—which shares a coordinated reactive-state down-regulation axis—rather than 14 statistically independent discoveries; it is therefore a test of consistent direction across co-regulated genes, not independent per-gene replication.

## Computational environment

All analyses were performed on Apple M1 (8 GB RAM) running macOS 26.4 with Python 3.12.13 in an isolated virtual environment. Key package versions: scanpy 1.12.1, anndata 0.12.11, scikit-learn ≥ 1.5, PyTorch 2.11, transformers ≥ 4.40, multimolecule (latest), ViennaRNA 2.7, pyDESeq2 ≥ 0.4. R 4.5.0 was used for the multiple sclerosis (MS) RDS-to-MatrixMarket conversion. Data availability, code availability, and supplementary materials are detailed in the Statements and Declarations section.

## Use of large language models

Large language model (LLM)–based tools (OpenAI ChatGPT and Anthropic Claude) were used during manuscript preparation solely for AI-assisted copy editing—improvement of grammar, clarity, and stylistic consistency of human-written text. LLMs were not used for study design, data analysis, generation of original scientific content, or formulation of conclusions. The author takes full responsibility for all content of the manuscript and confirms that the final text reflects original human-authored work.
