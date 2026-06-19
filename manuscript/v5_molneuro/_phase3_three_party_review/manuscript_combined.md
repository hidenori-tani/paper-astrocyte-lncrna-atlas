# Title Page

## Title

**Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder**

## Running title

Astrocyte lncRNA atlas across four disorders

## Author

**Hidenori Tani, Ph.D.**

Department of Molecular Biology, School of Pharmaceutical Sciences, Yokohama University of Pharmacy, 601 Matano-cho, Totsuka-ku, Yokohama, Kanagawa 245-0066, Japan

ORCID: 0000-0001-6390-4136

## Corresponding author

Hidenori Tani, Ph.D.
Yokohama University of Pharmacy
601 Matano-cho, Totsuka-ku, Yokohama, Kanagawa 245-0066, Japan
Tel: +81-45-859-1300
Email: hidenori.tani@yok.hamayaku.ac.jp

## Acknowledgments

The author thanks the original consortia and investigators of the Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD), the Allen Institute for Brain Science, the contributors to the National Center for Biotechnology Information Gene Expression Omnibus and the Chan Zuckerberg Initiative CELLxGENE Discover platform, and the authors of the original ALS, MS, and MDD single-nucleus RNA sequencing studies whose publicly released datasets made this cross-disorder atlas possible.

## Funding

No funds, grants, or other support were received during the preparation of this manuscript.

## Author Contributions

H.T. conceived the study, designed the analyses, performed all computational work, interpreted the results, and wrote the manuscript.

## Keywords

Long non-coding RNA; Reactive astrocyte; Disease-associated astrocyte; Neuroinflammation; Single-nucleus RNA sequencing; Cross-disorder atlas


---

# Abstract

Reactive astrocyte transitions are increasingly recognized as central effectors of neurological disease pathology across Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS), multiple sclerosis (MS), and major depressive disorder (MDD), but the non-coding regulators of these transitions remain poorly defined at cross-disease scale. To address this, publicly available human cortical single-nucleus RNA sequencing from AD (SEA-AD, 88 donors), C9orf72-associated ALS (13 donors), MS (23 samples including 12 chronic active demyelinated lesions), and MDD (12 patients) were integrated, yielding 97,692 astrocytes after quality control. Differential expression analysis identified 30 pan-neuroinflammation long non-coding RNAs (lncRNAs) concordantly dysregulated across at least three of the four disorders, including two reaching significance in all four (ARHGAP5-AS1 and LIFR-AS1). Two functionally distinct classes emerged: a disease-associated astrocyte (DAA)–specific class (RMST, LINC01515, MEF2C-AS1) marking reactive state transitions, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1) reflecting pan-disease astrocyte stress. Fourteen of the fifteen most strongly down-regulated lncRNAs originate from antisense or divergent loci of genes encoding astrocyte–neuron contact and motility regulators, suggesting that the retraction of homeostatic processes in reactive astrocytes may be driven in part by the coordinated loss of these antisense and divergent lncRNAs. A multimodal analytical framework integrating pretrained RNA language model embeddings, RNA secondary structure features, and sequence-derived turnover proxies revealed task-specific modality effectiveness: turnover proxies discriminated DAA-specific from globally-suppressed lncRNAs (AUC 0.64), substantially outperforming sequence embeddings (AUC 0.44) on the same task. This cross-disorder reference atlas of cortical astrocyte lncRNAs supports an emerging view of reactive astrocyte transitions as a shared molecular substrate across neuroinflammatory disease and provides a prioritized resource for mechanistic dissection and biomarker investigation.


---

# Introduction

Reactive astrocyte transitions are increasingly recognized as central effectors of neurological disease pathology rather than passive responders [1, 2]. Across neurodegenerative disorders such as Alzheimer's disease (AD) and amyotrophic lateral sclerosis (ALS), demyelinating disorders such as multiple sclerosis (MS), and psychiatric disorders such as major depressive disorder (MDD), astrocytes adopt distinct reactive subtypes characterized by altered gene expression, morphology, and contact with neurons [3-6]. Single-nucleus RNA sequencing has revealed that disease-associated astrocyte (DAA) populations expand in disease cortex and exhibit conserved features of senescence-like and inflammation-responsive programs [7, 8]. Yet the regulatory machinery that drives these transitions, particularly at the level of non-coding regulation, remains poorly defined at cross-disease scale.

Long non-coding RNAs (lncRNAs) are increasingly implicated in fine-tuning cell state transitions, including in glial responses [9]. A particular subclass, short-lived non-coding transcripts (SLiTs), is defined by rapid turnover dynamics and proposed to harbor regulatory function distinct from stable lncRNA species [10]. Recent studies have begun to identify individual astrocyte-expressed lncRNAs in neurological disease contexts—including PRDM16-DT in AD-associated astrocyte function [11], NEAT1 in astrocyte reactivity and memory deficits in a mouse model of Alzheimer's disease (preprint [12]), and AK018453 in experimental autoimmune encephalomyelitis astrocyte regulation [13]. These reports characterize one lncRNA in one disease in mechanistic depth, leaving open a basic question: **do shared lncRNA signatures define reactive astrocyte transitions across distinct neurological disorders, and can such pan-disease signatures be functionally interpreted and predicted at scale?** Two methodological constraints have made this question difficult to address: (i) astrocyte-focused single-nucleus RNA sequencing atlases for the major neurological disorder classes have only recently become publicly available [4, 14-16], and (ii) computational frameworks for systematic lncRNA functional prediction have remained predominantly sequence-centric, omitting features such as RNA secondary structure and turnover dynamics that are central to non-coding regulation.

To address this gap, a cross-disorder atlas of human cortical astrocyte lncRNAs was constructed by integrating publicly available single-nucleus RNA sequencing from AD, ALS, MS, and MDD, comprising 97,692 astrocytes from 136 donors. Pan-neuroinflammation lncRNA dysregulation patterns concordant across disorders were identified, partitioned into mechanistically distinct functional regimes (DAA-specific reactive transition markers versus globally-suppressed disease lncRNAs), and analyzed for host gene functions by gene-set enrichment. A multimodal analytical framework, F5, was then developed, integrating pretrained sequence embeddings from RNA-FM [17], RNA secondary structure features from ViennaRNA [18], and sequence-derived turnover proxies. Through systematic ablation, distinct biological regimes—lncRNA identity versus functional state transitions—were tested for whether they are best captured by different feature modalities, with the broader aim of motivating dynamic-aware approaches to non-coding RNA functional prediction.

This analysis identifies 30 pan-neuroinflammation lncRNAs concordantly dysregulated across all four disorders, organized into two functionally separable classes: a DAA-specific class (RMST, LINC01515, LINC02328, MEF2C-AS1) that distinguishes reactive astrocyte populations within disease cortex, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1) that reflects pan-disease astrocyte stress. Pan-neuroinflammation core lncRNAs predominantly arise from antisense and divergent loci of protein-coding genes regulating cell motility, locomotion, and intercellular junction—suggesting that loss of these regulators contributes to the well-documented retraction of homeostatic astrocyte–neuron contacts in disease. Within the F5 multimodal framework, RNA-FM embeddings best identify pan-neuroinflammation lncRNAs versus random controls (AUC 0.59), whereas sequence-derived turnover proxies alone outperform sequence embeddings for distinguishing DAA-specific from globally-suppressed reactive markers (AUC 0.64 vs 0.44), revealing **task-specific modality effectiveness** as a previously unappreciated property of lncRNA functional prediction.


---

# Methods

## Single-nucleus RNA sequencing data acquisition

Publicly available human cortical single-nucleus RNA sequencing datasets were obtained for four neurological disorders (Supplementary Table 1):

- **Alzheimer's disease (AD)**: Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD) middle temporal gyrus (MTG) astrocyte subset [19, 20], obtained via the CZ CELLxGENE Discover platform [21]. The astrocyte-specific h5ad file contains 70,009 cortical astrocyte nuclei from 88 donors annotated for cognitive status (dementia vs no dementia), Braak stage, ADNC score, APOE4 status, and astrocyte supertype (Astro_1 through Astro_6-SEAAD).
- **Amyotrophic lateral sclerosis (ALS)**: Frontal cortex single-nucleus RNA sequencing from C9orf72-ALS, C9-ALS/FTD, and age-matched control donors [22], obtained from CELLxGENE (collection ID aee9c366-f2fb-470b-8937-577d5d87d3fc). The dataset comprises 160,658 cells across 13 donors. The astrocyte subset (n = 11,618 cells: 8,760 ALS, 2,858 control) was extracted via cell type label.
- **Multiple sclerosis (MS)**: Cortical and white matter single-nucleus RNA sequencing from progressive MS donors and controls (Fagiani et al., 2025; GSE277430), obtained from NCBI GEO. The processed normalized count matrix (sparse dgCMatrix in R RDS format) was converted to MatrixMarket format using R/Matrix and loaded into AnnData. Cell type annotation provided by the original authors (`expertAnno.l1`) was used to extract astrocytes (AST class; n = 20,089). Differential expression compared chronic active demyelinated cortex (CX_Demye, n = 8,624) versus control cortex (CX_Ctrl, n = 5,776).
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

For ALS (15 effective donors) and MDD (2 pooled samples), donor-level pseudobulk was attempted but yielded limited power; results from cell-level Wilcoxon are reported with this limitation explicitly noted.

## Cross-disorder integration and pan-neuroinflammation core identification

Differential expression was computed independently within each disorder cohort, and pan-neuroinflammation candidates were identified by post-hoc intersection of significantly altered lncRNAs across cohorts; no joint cross-cohort batch-correction or embedding (e.g., Harmony, scVI cross-dataset) was performed, as the question addressed here is cross-disorder concordance of per-cohort signals rather than the construction of a unified embedding.

Differential expression results from each disorder were merged using Ensembl gene IDs (for AD and ALS, where Ensembl IDs were natively annotated) and HGNC gene symbols (for MS and MDD). Significance thresholds for inclusion in the pan-neuroinflammation core were FDR < 0.05 with |log₂ fold-change| > 0.25 in each dataset. Pan-neuroinflammation candidates were defined as lncRNAs concordantly altered (same direction) in ≥ 3 of 4 disorders.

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

## Computational environment

All analyses were performed on Apple M1 (8 GB RAM) running macOS 26.4 with Python 3.12.13 in an isolated virtual environment. Key package versions: scanpy 1.12.1, anndata 0.12.11, scikit-learn ≥ 1.5, PyTorch 2.11, transformers ≥ 4.40, multimolecule (latest), ViennaRNA 2.7, pyDESeq2 ≥ 0.4. R 4.5.0 was used for the multiple sclerosis (MS) RDS-to-MatrixMarket conversion. Data availability, code availability, and supplementary materials are detailed in the Statements and Declarations section.

## Use of large language models

Large language model (LLM)–based tools (OpenAI ChatGPT and Anthropic Claude) were used during manuscript preparation solely for AI-assisted copy editing—improvement of grammar, clarity, and stylistic consistency of human-written text. LLMs were not used for study design, data analysis, generation of original scientific content, or formulation of conclusions. The author takes full responsibility for all content of the manuscript and confirms that the final text reflects original human-authored work.


---

# Results

## A cross-disorder atlas of human cortical astrocyte lncRNAs

To define shared and disease-specific lncRNA signatures of reactive astrocyte transitions, publicly available human cortical single-nucleus RNA sequencing was integrated from four neurological disorders: Alzheimer's disease (AD; SEA-AD MTG cohort, n = 88 donors), C9orf72-associated amyotrophic lateral sclerosis (ALS; Gittings et al., 2023, n = 13 donors), multiple sclerosis (MS; Fagiani et al., 2025, n = 23 samples including 12 chronic active demyelinated lesions), and major depressive disorder (MDD; GSE262854 amygdala, n = 12 patients pooled in the public release). After cell-type filtering and quality control, this yielded 97,692 cortical astrocytes (Figure 1a; Supplementary Table 1; per-cohort breakdown in Supplementary Figure 1a).

Differential expression analysis was performed at the cellular level (Wilcoxon rank-sum test) and, for AD and MS where donor metadata permitted, donor-level pseudobulk analysis with DESeq2 [26]. Restricting to high-confidence lncRNAs (GENCODE biotype for AD/ALS where native annotation was available; HGNC "RNA, long non-coding" locus group for MS/MDD; Methods)—yielding 15,492 (AD), 14,873 (ALS), 2,978 (MS), and 3,840 (MDD) tested features—924 (AD), 518 (ALS), 376 (MS), and 36 (MDD) lncRNAs were identified as differentially expressed in disease cortex versus healthy control (Figure 1b, FDR < 0.05). The ratio of down-regulated to up-regulated lncRNAs varied systematically across disorders—3.16 (AD), 7.36 (ALS), and 14.39 (MS demyelinated lesions; Figure 1c)—with the most severe loss of homeostatic lncRNA expression observed in chronic active MS lesions.

Cross-disorder integration identified a **30-lncRNA pan-neuroinflammation core** (Figure 1d, Supplementary Table 2; full per-disorder log₂FC values in Supplementary Figure 2). Two members of this panel—**ARHGAP5-AS1** and **LIFR-AS1**—were significantly down-regulated across all four disorders (FDR < 0.05 and |log₂FC| > 0.25 in each), while the remaining 28 were concordantly down-regulated in three of four disorders, including RMST, LINC01515, LINC02328, LINC00174, MEF2C-AS1, FZD4-DT, ZFHX4-AS1, and PTPRG-AS1. A single lncRNA, **MIR4300HG**, was concordantly up-regulated across AD, ALS, and MS (MS adjusted P = 7.8 × 10⁻¹²⁸; not testable in MDD due to sample-size limitations; Figure 1e). Donor-level pseudobulk DESeq2 independently confirmed the pan-neuroinflammation signal in AD (1,629 lncRNAs at donor-level FDR < 0.05) and in MS, where LIFR-AS1 was confirmed at donor level (FDR = 5.9 × 10⁻³). The pan-neuroinflammation core is therefore robust to cell-level versus donor-level statistical inference.

A striking structural feature emerged: **14 of the 15 strongest pan-neuroinflammation core down-regulated lncRNAs originate from antisense or divergent transcript loci of nearby protein-coding genes** (Supplementary Table 3). This observation motivated the functional analyses of host gene partners (Result 2) and the dynamic-aware multimodal AI of Result 5.

## Pan-neuroinflammation lncRNAs target astrocyte–neuron contact and motility regulators

It was hypothesized that the antisense/divergent locus structure of the pan-neuroinflammation core would constrain potential lncRNA functions to regulation of nearby protein-coding genes. The 14 unique sense gene partners (ARHGAP5, UFL1, NCK1, RAP2C, GNA14, ZFHX4, ZFPM2, PKN2, PAXBP1, MEF2C, RASSF8, LIFR, FZD4, PTPRG) were extracted and tested for functional enrichment with g:Profiler [28].

The host-gene set was significantly enriched for processes governing cell motility and intercellular contact (Figure 2a; Supplementary Table 4): regulation of cell motility (P = 1.9 × 10⁻³, 7/14 genes), regulation of locomotion (P = 2.5 × 10⁻³, 7/14), positive regulation of cell population proliferation (P = 1.1 × 10⁻³, 7/14), and cell–cell junction (P = 2.1 × 10⁻², 4/14). Transcription factor binding analysis identified Sox-10 motif enrichment (P = 3.2 × 10⁻²), consistent with established roles of Sox-10 in glial fate specification and reprogramming [33, 34]. Together these enrichments support a unifying interpretation: **pan-neuroinflammation lncRNAs preferentially partner with genes encoding astrocyte–neuron contact and homeostatic positioning machinery**, and their loss in reactive astrocytes plausibly contributes to the breakdown of astrocyte–neuron interactions characteristic of neurological disease.

## Two molecular regimes of pan-neuroinflammation lncRNA dysregulation

Disease-associated astrocyte (DAA) populations have been described as a conserved reactive subtype expanding across neurodegenerative disorders [7, 8]. To dissect whether the pan-neuroinflammation core preferentially marks DAA versus other astrocyte states, the SEA-AD reference taxonomy [19] was leveraged, which assigns six astrocyte supertypes including a disease-associated subtype (Astro_6-SEAAD; n = 3,279 cells, 4.7% of cortical astrocytes).

Two findings emerged. First, the proportion of Astro_6-SEAAD cells was higher in dementia donors than in cognitively normal donors (mean 6.95% vs 3.92%, 1.78-fold expansion; Figure 3a; full per-donor distribution in Supplementary Figure 3; one-sided Mann–Whitney on donor-level proportions), independently confirming previous reports of DAA expansion in AD pathology [7]. Second, differential expression of pan-neuroinflammation core lncRNAs between Astro_6-SEAAD and all other supertypes within the same dataset stratified the panel into two functionally distinct classes (Figure 3b, c):

- **DAA-specific class**: lncRNAs significantly more depleted in Astro_6-SEAAD than in other astrocyte supertypes—including **RMST** (log₂FC = −0.86, FDR = 3.1 × 10⁻⁴⁶), **LINC01515** (log₂FC = −1.09, FDR = 1.6 × 10⁻²³), **LINC02328**, **MEF2C-AS1**, **ZFHX4-AS1**, and **UFL1-AS1**.
- **Globally-suppressed class**: lncRNAs down-regulated in disease cortex but not selectively depleted in DAA—including **LIFR-AS1**, **ARHGAP5-AS1**, **PTPRG-AS1**, and **RAP2C-AS1**.

The biological logic of this division is interpretable. The DAA-specific class includes RMST—a previously characterized neural lncRNA implicated in midbrain development [35], whose roles across cancer and disease have been comprehensively reviewed [36]—and MEF2C-AS1, the antisense partner of MEF2C, a transcription factor strongly implicated in major depressive disorder by GWAS [37]. The globally-suppressed class is anchored by LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose downstream JAK–STAT3 signaling drives reactive astrocyte transitions [38]. Notably, MIR4300HG (the sole pan-neuroinflammation core up-regulated lncRNA) was paradoxically *lower* in Astro_6-SEAAD than in other supertypes (Figure 3d), indicating that its disease-wide elevation is driven by up-regulation in non-DAA, homeostatic-like astrocyte populations rather than within the DAA subtype itself.

## Donor-level pseudobulk analysis confirms cross-disorder atlas robustness

To confirm that the atlas is robust to methodological choices, donor-level pseudobulk DESeq2 [26] was performed on the AD and MS datasets, which possess sufficient donor metadata (88 and 16 samples, respectively).

Donor-level analysis of AD identified 1,629 differentially expressed lncRNAs (FDR < 0.05), with strong concordance with the cell-level results: top hits included **MIR23AHG** and **MIR100HG** (microRNA host genes implicated in AD pathology), **TLE1-DT** (Wnt signaling antisense), **LRRC7-AS1** (postsynaptic-density antisense), and **NRSN2-AS1** (neurensin-2 antisense), all consistent with the cell-level findings (Supplementary Figure 4a). For MS, donor-level analysis yielded 44 lncRNAs at FDR < 0.05; critically, LIFR-AS1—the strongest pan-neuroinflammation core down-regulated candidate—was independently confirmed at donor level (log₂FC = −1.37, FDR = 5.9 × 10⁻³; Supplementary Figure 4b), as was LINC01378 (up-regulated, log₂FC = +2.27, FDR = 5.7 × 10⁻¹⁰).

ALS and MDD pseudobulk analyses were limited by donor count (15 effective donors and 2 pooled samples, respectively), so the ALS and MDD components of the atlas rest on cell-level inference (Wilcoxon) rather than donor-level testing. Future expansion with additional ALS cohorts [16] and dbGaP-controlled MDD datasets (PsychENCODE) is planned to address this limitation.

## A dynamic-aware multimodal analytical framework reveals task-specific modality effectiveness

To probe the molecular determinants of the two functional regimes (DAA-specific vs globally-suppressed), a multimodal analytical framework, F5, was developed, integrating three feature modalities for each lncRNA transcript: (i) sequence representations from the RNA foundation model RNA-FM [17] (640-dimensional mean-pooled embeddings, multimolecule mirror), (ii) RNA secondary structure features from ViennaRNA RNAfold [18] (minimum free energy, paired-base ratio, normalized energy), and (iii) sequence-derived turnover proxy features (GC content, log-transformed transcript length) (Figure 4a).

500 lncRNAs were curated for training: 100 DAA-specific (top hits from AD Astro_6-SEAAD-vs-other differential expression), 100 globally-suppressed (top AD pseudobulk pan-disease down-regulated, non-overlapping with the DAA-specific class), 50 pan-neuroinflammation up-regulated (top AD pseudobulk up-regulated), and 250 negative controls (lncRNAs not significantly altered in AD pseudobulk; Figure 4b). Sequences were retrieved from Ensembl REST and truncated to 1,022 nucleotides for RNA-FM compatibility. Gradient Boosting and Logistic Regression classifiers were trained under five-fold stratified cross-validation, with systematic ablation across modality combinations (Methods).

The ablation revealed two complementary findings (Figure 4c; Supplementary Table 5).

For **Task 1 (Pan-neuroinflammation vs negative, n = 500)**, RNA-FM sequence embeddings provided the strongest signal (AUC = 0.593 ± 0.070, GradientBoosting), exceeding both structure features (AUC = 0.530) and turnover proxies (AUC = 0.481). Sequence representations therefore appear to capture lncRNA *identity*—the categorical question of which lncRNAs are dysregulated in neurological disease. The Task 1 feature-importance structure across all modalities is summarised in Supplementary Figure 5 and Supplementary Table 6.

For **Task 3 (DAA-specific vs globally-suppressed pan-neuroinflammation, n = 250)**, the modality hierarchy reversed: turnover proxy features alone (just GC content and log-length) achieved AUC = 0.637 ± 0.080, substantially outperforming RNA-FM embeddings (AUC = 0.444 ± 0.071, below chance) and the simple-concatenation F5 Full model (AUC = 0.519). The Task 3 modality-hierarchy reversal corresponds to a ~2.5 standard-deviation separation between the turnover and RNA-FM AUC distributions across the five CV folds (mean difference 0.193, pooled SD 0.075), consistent with a real modality effect rather than fold-level noise. Turnover-related features therefore appear to capture *state transition* information—the regulatory question of which lncRNAs mark the DAA versus non-DAA reactive state.

Together, these results identify **task-specific modality effectiveness** as a property of lncRNA functional prediction: sequence captures categorical identity, while turnover-related features capture functional state transitions (Figure 4c).

To test whether more sophisticated learned fusion improves over simple feature concatenation, an end-to-end fine-tuned variant of F5 was additionally evaluated, in which a cross-modal attention module fuses RNA-FM token representations (key/value) with auxiliary structure+turnover features (query), with selective unfreezing of the last two RNA-FM transformer layers (Methods). Despite the architectural sophistication, this model achieved AUC = 0.479 ± 0.074 in five-fold cross-validation on Task 1—**substantially below the simple feature-concatenation baseline (AUC = 0.598; Figure 4d)**. Fold-level AUC ranged from 0.408 to 0.620, indicating high variance consistent with overfitting on the n = 500 training set. This is attributable to the established overfitting risk of fine-tuning large pretrained transformers on small datasets [39], and supports the conclusion that **simple multimodal approaches are preferable at the n ≈ 500 scale typical of single-disease lncRNA atlas studies**. Larger training corpora (n ≥ 5,000) with controlled cohort balance are likely required for learned cross-modal fusion to provide predictive benefit.

One important caveat is that the turnover features used here are sequence-derived proxies (GC content and length), not direct measurements of RNA half-life. Direct turnover measurement via SLAM-seq, TT-seq, or related metabolic labeling [40, 41] in cell-sorted astrocytes is expected to substantially improve the predictive signal of the turnover modality, as discussed below.


---

# Discussion

## Summary of advance

This study presents a cross-disorder reference atlas of human cortical astrocyte long non-coding RNAs (lncRNAs), spanning Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder. By integrating single-nucleus RNA sequencing from 97,692 astrocytes across 136 donors, a pan-neuroinflammation core panel of 30 lncRNAs concordantly dysregulated across at least three of the four disorders—of which two (ARHGAP5-AS1 and LIFR-AS1) reach significance in all four—is identified. Two functional regimes emerge from the data: a *disease-associated astrocyte (DAA)–specific class* of reactive transition markers, and a *globally-suppressed class* reflecting pan-disease astrocyte stress. Gene-set analysis indicates that pan-neuroinflammation lncRNAs preferentially partner with astrocyte–neuron contact and motility regulators, providing a unifying interpretation of their loss in disease cortex. Within a multimodal analytical framework, distinct biological regimes are best captured by different feature modalities—a finding with implications for systematic lncRNA functional prediction beyond reactive astrocyte biology.

## Two molecular regimes: identity versus state transitions

The partition of the pan-neuroinflammation core into DAA-specific and globally-suppressed classes adds interpretive structure to the systems-level lncRNA dysregulation observed in neurological disease. It should be emphasised that the DAA-specific class was operationally defined within the SEA-AD AD cohort, where the Astro_6-SEAAD supertype provides a validated DAA reference [7, 19]. Whether this exact molecular signature also marks a DAA-equivalent state in ALS, MS, or MDD remains to be tested with cohort-matched astrocyte taxonomies. The DAA-specific class includes RMST—a previously characterized neural lncRNA implicated in midbrain development [35], whose roles across cancer and disease have been comprehensively reviewed [36]—and MEF2C-AS1, the antisense partner of MEF2C, a transcription factor strongly implicated in major depressive disorder by GWAS [37]. This pattern suggests a coherent functional logic in which DAA-specific lncRNAs partner with regulators of neuronal fate or psychiatric genetic risk. The globally-suppressed class is anchored by LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose downstream signaling has been implicated in reactive astrocyte transitions and the formation of glial scar borders [2, 38]. Why LIFR-AS1 is broadly suppressed across reactive astrocytes—rather than selectively in DAA—remains an open question, but is consistent with a model in which the LIFR-AS1/LIFR axis is broadly remodeled across reactive states, while RMST and MEF2C-AS1 specifically mark the DAA transition. This division motivates future mechanistic work, particularly knockdown experiments in iPSC-derived astrocyte models.

## Antisense–host gene partnerships and the case for turnover

A striking feature of the pan-neuroinflammation core panel is the dominance of antisense and divergent transcripts: 14 of the 15 strongest pan-neuroinflammation core down-regulated lncRNAs originate from antisense or divergent loci of nearby protein-coding genes. This locus structure constrains the candidate mechanisms: antisense and divergent lncRNAs may regulate sense gene expression at the transcriptional level (via chromatin or transcription factor recruitment) [42] or post-transcriptionally (via sense–antisense interactions or competition for shared regulatory factors) [43, 44]. The sense partners encode predominantly cell motility, locomotion, and intercellular junction regulators (g:Profiler enrichment, Result 2). Together, these observations suggest a **testable regulatory hypothesis: the loss of pan-neuroinflammation antisense and divergent lncRNAs in reactive astrocytes may contribute to dysregulation of the homeostatic neuronal-contact machinery**. This proposes a candidate molecular mechanism underlying the morphological process retraction that has been widely observed in reactive astrocytes [6, 45], rather than re-discovering the morphological phenomenon itself.

This locus structure also motivates the integration of turnover-related features into the F5 multimodal framework. Antisense and divergent lncRNAs frequently exhibit RNA stability that is coupled to their sense-gene partner—through shared regulatory factors, RNA-binding proteins, or chromatin context—so turnover dynamics may carry predictive signal that is orthogonal to primary sequence. Genome-wide measurement of mammalian lncRNA stability via metabolic labeling (BRIC-seq) has previously revealed hundreds of short-lived noncoding transcripts with regulatory potential [10, 46], establishing a precedent for treating turnover as a functionally informative feature. The observation here that simple turnover proxies (GC content and length) achieved AUC = 0.64 for distinguishing DAA-specific from globally-suppressed lncRNAs—while RNA-FM sequence embeddings achieved only AUC = 0.44 on the same task—supports this interpretation: turnover-coupled features capture state-transition information that primary sequence alone does not.

## Task-specific modality effectiveness and a useful negative result

It should be noted that the goal of the F5 analysis was not to build a state-of-the-art lncRNA classifier with maximal predictive power—a task addressed by dedicated frameworks such as LncADeep 2.0 [48]—but rather to use a controlled classification task on a real biological dataset to probe the relative predictive value of different feature modalities. The task-specific modality effectiveness observed here—sequence representations excel at lncRNA *identity* prediction, whereas turnover-related features excel at *functional state transition* prediction—has implications beyond this specific dataset. The Task 3 AUC of 0.64 from turnover proxies alone—while modest in absolute terms—is comparable to performance metrics reported by recent sequence-based lncRNA functional predictors on small (n ≲ 500) labeled panels [47, 48], and is notable for arising from only two features (GC content and log-length) rather than 640-dimensional pretrained embeddings. Most prior lncRNA functional prediction frameworks rely predominantly on sequence-based representations [47, 48]. Such representations are powerful for identity-level questions (e.g., whether a given lncRNA is tissue-specific or cancer-associated), yet may systematically miss state-transition questions that require dynamic or regulatory information. Future lncRNA artificial intelligence frameworks should therefore consider modality-conditional architectures, ideally informed by direct turnover measurement via SLAM-seq, TT-seq, or related metabolic labeling [40, 41, 49].

A useful negative result emerged from the cross-modal attention experiments. Despite endowing the F5 architecture with substantially greater representational capacity—including selectively unfrozen RNA-FM transformer layers and a learned attention-based fusion module—end-to-end fine-tuning yielded AUC = 0.479, well below the simple feature-concatenation baseline (AUC = 0.598). Fold-level AUC ranged from 0.408 to 0.620, consistent with overfitting on the n = 500 training set [39]. This reinforces a practical recommendation: **at the scale of single-disease lncRNA atlases (hundreds of labeled examples per class), simple multimodal approaches with classical machine learning are preferable to fine-tuned deep architectures**. The benefits of learned cross-modal fusion likely require training corpora at least an order of magnitude larger, achievable in principle through systematic integration of multiple atlas-scale studies or weakly-supervised pretraining on large-scale lncRNA expression compendia.

## Translational and mechanistic implications

The cross-disorder atlas presented here has three categories of implication for follow-up investigation.

*Candidate molecular handles.* The DAA-specific class (RMST, LINC01515, LINC02328, MEF2C-AS1, ZFHX4-AS1, UFL1-AS1) defines lncRNAs whose dysregulation marks the disease-associated astrocyte transition itself rather than generic astrocyte stress. This class therefore provides candidate molecular handles for the experimental study of pathological astrocyte conversion across multiple neurological disorders. RMST is of particular interest given its established role in SOX2-mediated neural cell fate regulation in midbrain development [35] and its emerging relevance across cancer and neurological disease [36]. While the RMST-SOX2 axis was originally characterized in neurogenesis, we hypothesize that this regulatory module may be re-purposed in adult reactive astrocytes to control state transitions; testing this hypothesis—particularly through knockdown studies in iPSC-derived astrocyte models—is a priority for future work. MEF2C-AS1 likewise links the DAA program to a well-validated psychiatric GWAS locus [37], providing a direct entry point into MDD-relevant mechanistic exploration.

*Candidate biomarkers.* The globally-suppressed class (LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1, RAP2C-AS1) reflects pan-disease astrocyte stress that is broadly recapitulated across AD, ALS, MS, and MDD. This pattern is consistent with what would be expected of a biomarker of cumulative reactive astrocyte burden. LIFR-AS1 in particular, given its donor-level confirmation in MS pseudobulk analysis (FDR = 5.9 × 10⁻³) and the established involvement of LIFR-coupled signaling in reactive astrocyte biology [2, 38], merits prospective evaluation in cerebrospinal fluid, brain biopsy, or post-mortem cohorts as a candidate reactive astrocyte biomarker. The development of robust assays for measuring lncRNAs in clinically accessible biofluids remains an active area of investigation, and the present atlas provides a prioritized substrate for such efforts.

*Cross-disorder mechanism unification.* The convergence of four mechanistically distinct disorders (AD, ALS, MS, MDD) on shared astrocyte lncRNA programs supports an emerging unifying view that reactive astrocyte transitions represent a final common pathway across neuroinflammatory disease. This view has implications for experimental design: pan-disease astrocyte lncRNA regulators could in principle be evaluated for cross-disorder relevance in shared in vitro and animal-model systems, in contrast to disorder-specific approaches. While the present atlas is computational and requires mechanistic validation, it provides a hypothesis-generating resource at the intersection of lncRNA biology and astrocyte biology.

## Limitations

Several limitations of the present study should be acknowledged. First, the MDD component is constrained by sample size (12 patients pooled into two condition-level matrices in the public release), which limits statistical power at the MDD level; incorporation of dbGaP-controlled PsychENCODE datasets is planned. Second, the ALS analysis rests on a single C9-ALS cohort [22], so integration with additional ALS datasets [16] will strengthen the ALS arm of the atlas. Third, the deep fine-tuning variant of F5 did not improve on the simple-concatenation baseline at n = 500, and learned cross-modal fusion remains a target for larger training corpora. Fourth, the turnover features used here are sequence-derived proxies; direct turnover measurement via SLAM-seq [41] or TT-seq [40] in cell-sorted astrocytes is the priority for full F5 deployment. Fifth, the present atlas is entirely computational and based on publicly available data, and the candidate molecular handles and biomarkers identified here require mechanistic validation in iPSC-derived astrocyte models and prospective clinical cohorts before translational deployment. Sixth, cross-species validation in mouse models is deferred to future work, contingent on identifying suitable mouse cell-sorted astrocyte SLAM-seq or TT-seq data, or generating such data in a collaborative wet-lab setting. Seventh, the atlas integrates data from different cortical brain regions (middle temporal gyrus for AD; frontal cortex for ALS; mixed cortical/white-matter sampling for MS; amygdala for MDD); while these regions are among the most affected in each disorder, anatomical heterogeneity is a potential confounder. The recovery of a concordant cross-disorder lncRNA signal *despite* this heterogeneity strengthens its interpretation as a pan-disease signature, but region-specific astrocyte lncRNA programs are likely also present and are not resolved here. The present framework complements—rather than replaces—existing sequence-based lncRNA functional prediction approaches [47, 48] by demonstrating that distinct biological regimes benefit from distinct feature modalities.

## Conclusion

This work establishes a cross-disorder reference atlas of human cortical astrocyte lncRNAs and identifies LIFR-AS1, ARHGAP5-AS1, RMST, LINC01515, and MEF2C-AS1 as candidate pan-neuroinflammation reactive transition regulators. The two-regime functional structure—DAA-specific markers versus globally-suppressed lncRNAs—provides an interpretable framework for mechanistic investigation. Within the F5 multimodal framework, distinct biological regimes are best captured by different feature modalities, with turnover-related features carrying particular signal for state-transition prediction. The convergence of AD, ALS, MS, and MDD on shared astrocyte lncRNA programs supports an emerging unifying view of reactive astrocyte transitions as a common substrate across neuroinflammatory disease, and provides a prioritized list of candidates for mechanistic and translational follow-up.


---

# References

1. Khakh BS, Sofroniew MV (2015) Diversity of astrocyte functions and phenotypes in neural circuits. Nat Neurosci 18:942–952. https://doi.org/10.1038/nn.4043

2. Liddelow SA, Guttenplan KA, Clarke LE, Bennett FC, Bohlen CJ, Schirmer L, Bennett ML, Münch AE, Chung WS, Peterson TC, et al (2017) Neurotoxic reactive astrocytes are induced by activated microglia. Nature 541:481–487. https://doi.org/10.1038/nature21029

3. Mathys H, Davila-Velderrain J, Peng Z, Gao F, Mohammadi S, Young JZ, Menon M, He L, Abdurrob F, Jiang X, et al (2019) Single-cell transcriptomic analysis of Alzheimer's disease. Nature 570:332–337. https://doi.org/10.1038/s41586-019-1195-2

4. Schirmer L, Velmeshev D, Holmqvist S, Kaufmann M, Werneburg S, Jung D, Vistnes S, Stockley JH, Young A, Steindel M, et al (2019) Neuronal vulnerability and multilineage diversity in multiple sclerosis. Nature 573:75–82. https://doi.org/10.1038/s41586-019-1404-z

5. Nagy C, Maitra M, Tanti A, Suderman M, Théroux JF, Davoli MA, Perlman K, Yerko V, Wang YC, Tripathy SJ, et al (2020) Single-nucleus transcriptomics of the prefrontal cortex in major depressive disorder implicates oligodendrocyte precursor cells and excitatory neurons. Nat Neurosci 23:771–781. https://doi.org/10.1038/s41593-020-0621-y

6. Escartin C, Galea E, Lakatos A, O'Callaghan JP, Petzold GC, Serrano-Pozo A, Steinhäuser C, Volterra A, Carmignoto G, Agarwal A, et al (2021) Reactive astrocyte nomenclature, definitions, and future directions. Nat Neurosci 24:312–325. https://doi.org/10.1038/s41593-020-00783-4

7. Habib N, McCabe C, Medina S, Varshavsky M, Kitsberg D, Dvir-Szternfeld R, Green G, Dionne D, Nguyen L, Marshall JL, et al (2020) Disease-associated astrocytes in Alzheimer's disease and aging. Nat Neurosci 23:701–706. https://doi.org/10.1038/s41593-020-0624-8

8. Sadick JS, O'Dea MR, Hasel P, Dykstra T, Faustin A, Liddelow SA (2022) Astrocytes and oligodendrocytes undergo subtype-specific transcriptional changes in Alzheimer's disease. Neuron 110:1788–1805. https://doi.org/10.1016/j.neuron.2022.03.008

9. Statello L, Guo CJ, Chen LL, Huarte M (2021) Gene regulation by long non-coding RNAs and its biological functions. Nat Rev Mol Cell Biol 22:96–118. https://doi.org/10.1038/s41580-020-00315-9

10. Tani H (2017) Short-lived non-coding transcripts (SLiTs): Clues to regulatory long non-coding RNA. Drug Discov Ther 11:1–8. https://doi.org/10.5582/ddt.2017.01002

11. Schröder S, Fuchs U, Gisa V, Pena T, Krüger DM, Hempfling A, Greiff J, Kerimoglu C, Halder R, Salinas G, Schütz AL, Sananbenesi F, Bonn S, Fischer A (2024) PRDM16-DT is a novel lncRNA that regulates astrocyte function in Alzheimer's disease. Acta Neuropathol 148:36. https://doi.org/10.1007/s00401-024-02787-x

12. Irwin AB, Martin-Hernandez D, Tobler R, Spencer J, Kostic A, Sjoberg M, Bedi V, Sinha A, Cuadros MA, Sutton CS, Kennedy AJ (2023) The lncRNA Neat1 is associated with astrocyte reactivity and memory deficits in a mouse model of Alzheimer's disease. bioRxiv. https://doi.org/10.1101/2023.05.03.539260

13. Zhang Q, Wang J, Zhang H, Wang K, Liu Q (2022) The LncRNA AK018453 regulates TRAP1/Smad signaling in IL-17-activated astrocytes: A potential role in EAE pathogenesis. Glia 70:2017–2034. https://doi.org/10.1002/glia.24239

14. Mathys H, Peng Z, Boix CA, Victor MB, Leary N, Babu S, Abdelhady G, Jiang X, Ng AP, Ghafari K, et al (2023) Single-cell atlas reveals correlates of high cognitive function, dementia, and resilience to Alzheimer's disease pathology. Cell 186:4365–4385. https://doi.org/10.1016/j.cell.2023.08.039

15. Maitra M, Mitsuhashi H, Rahimian R, Chawla A, Yang J, Fiori LM, Davoli MA, Perlman K, Aouabed Z, Mash DC, et al (2023) Cell type specific transcriptomic differences in depression show similar patterns between males and females but implicate distinct cell types and genes. Nat Commun 14:2912. https://doi.org/10.1038/s41467-023-38530-5

16. Limone F, Mordes DA, Couto A, Joseph BJ, Mitchell JM, Therrien M, Ghosh SD, Meyer D, Zhang Y, Goldman M, et al (2024) Single-nucleus sequencing reveals enriched expression of genetic risk factors in extratelencephalic neurons sensitive to neurodegeneration in ALS. Nat Aging 4:984–997. https://doi.org/10.1038/s43587-024-00640-0

17. Chen J, Hu Z, Sun S, Tan Q, Wang Y, Yu Q, Zong L, Hong L, Xiao J, Shen T, King I, Li Y (2022) Interpretable RNA Foundation Model from Unannotated Data. bioRxiv. https://doi.org/10.1101/2022.08.06.503062

18. Lorenz R, Bernhart SH, Höner Zu Siederdissen C, Tafer H, Flamm C, Stadler PF, Hofacker IL (2011) ViennaRNA Package 2.0. Algorithms Mol Biol 6:26. https://doi.org/10.1186/1748-7188-6-26

19. Gabitto MI, Travaglini KJ, Rachleff VM, Kaplan ES, Long B, Ariza J, Ding Y, Mahoney JT, Dee N, Goldy J, et al (2024) Integrated multimodal cell atlas of Alzheimer's disease. Nat Neurosci 27:2366–2383. https://doi.org/10.1038/s41593-024-01774-5

20. Hawrylycz M, Martone ME, Ascoli GA, Bjaalie JG, Dong HW, Ghosh SS, Gillis J, Hertzano R, Haynor DR, Hof PR, et al (2024) SEA-AD is a multimodal cellular atlas and resource for Alzheimer's disease. Nat Aging 4:1356–1361. https://doi.org/10.1038/s43587-024-00719-8

21. CZI Cell Science Program, Abdulla S, Aevermann B, Assis P, Badajoz S, Bell SM, Bezzi E, Cakir B, Chaffer J, Chambers S, et al (2025) CZ CELLxGENE Discover: a single-cell data platform for scalable exploration, analysis and modeling of aggregated data. Nucleic Acids Res 53:D886–D900. https://doi.org/10.1093/nar/gkae1142

22. Gittings LM, Alsop EB, Antone J, Singer M, Whitsett TG, Sattler R, Van Keuren-Jensen K (2023) Cryptic exon detection and transcriptomic changes revealed in single-nuclei RNA sequencing of C9ORF72 patients. Acta Neuropathol 146:437–452. https://doi.org/10.1007/s00401-023-02599-5

23. Fagiani F, Pedrini E, Taverna S, Brambilla E, Murtaj V, Podini P, Scalabrino G, Quattrini A, Comi G, Furlan R, Martino G, Volpe G, Filippi M, Absinta M (2025) Spatially-restricted inflammation-induced senescent-like glia in multiple sclerosis and patient-derived neural organoids. Nat Commun 16:1–22. https://doi.org/10.1038/s41467-025-63371-9

24. Wolf FA, Angerer P, Theis FJ (2018) SCANPY: large-scale single-cell gene expression data analysis. Genome Biol 19:15. https://doi.org/10.1186/s13059-017-1382-0

25. Virshup I, Rybakov S, Theis FJ, Angerer P, Wolf FA (2021) anndata: Annotated data. bioRxiv. https://doi.org/10.1101/2021.12.16.473007

26. Love MI, Huber W, Anders S (2014) Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. Genome Biol 15:550. https://doi.org/10.1186/s13059-014-0550-8

27. Muzellec B, Telenczuk M, Cabeli V, Andreux M (2023) PyDESeq2: a python package for bulk RNA-seq differential expression analysis. Bioinformatics 39:btad547. https://doi.org/10.1093/bioinformatics/btad547

28. Raudvere U, Kolberg L, Kuzmin I, Arak T, Adler P, Peterson H, Vilo J (2019) g:Profiler: a web server for functional enrichment analysis and conversions of gene lists (2019 update). Nucleic Acids Res 47:W191–W198. https://doi.org/10.1093/nar/gkz369

29. Yates AD, Achuthan P, Akanni W, Allen J, Allen J, Alvarez-Jarreta J, Amode MR, Armean IM, Azov AG, Bennett R, et al (2020) Ensembl 2020. Nucleic Acids Res 48:D682–D688. https://doi.org/10.1093/nar/gkz966

30. Paszke A, Gross S, Massa F, Lerer A, Bradbury J, Chanan G, Killeen T, Lin Z, Gimelshein N, Antiga L, et al (2019) PyTorch: An imperative style, high-performance deep learning library. In: Advances in Neural Information Processing Systems (NeurIPS). Vol 32

31. Sharova LV, Sharov AA, Nedorezov T, Piao Y, Shaik N, Ko MS (2009) Database for mRNA half-life of 19 977 genes obtained by DNA microarray analysis of pluripotent and differentiating mouse embryonic stem cells. DNA Res 16:45–58. https://doi.org/10.1093/dnares/dsn030

32. Pedregosa F, Varoquaux G, Gramfort A, Michel V, Thirion B, Grisel O, Blondel M, Prettenhofer P, Weiss R, Dubourg V, et al (2011) Scikit-learn: Machine Learning in Python. J Mach Learn Res 12:2825–2830

33. Britsch S, Goerich DE, Riethmacher D, Peirano RI, Rossner M, Nave KA, Birchmeier C, Wegner M (2001) The transcription factor Sox10 is a key regulator of peripheral glial development. Genes Dev 15:66–78. https://doi.org/10.1101/gad.186601

34. Stolt CC, Rehberg S, Ader M, Lommes P, Riethmacher D, Schachner M, Bartsch U, Wegner M (2002) Terminal differentiation of myelin-forming oligodendrocytes depends on the transcription factor Sox10. Genes Dev 16:165–170. https://doi.org/10.1101/gad.215802

35. Ng SY, Bogu GK, Soh BS, Stanton LW (2013) The long noncoding RNA RMST interacts with SOX2 to regulate neurogenesis. Mol Cell 51:349–359. https://doi.org/10.1016/j.molcel.2013.07.017

36. Tani H (2025a) RMST: a long noncoding RNA involved in cancer and disease. J Biochem 177:73–78. https://doi.org/10.1093/jb/mvae083

37. Levey DF, Stein MB, Wendt FR, Pathak GA, Zhou H, Aslan M, Quaden R, Harrington KM, Nuñez YZ, Overstreet C, et al (2021) Bi-ancestral depression GWAS in the Million Veteran Program and meta-analysis in >1.2 million individuals highlight new therapeutic directions. Nat Neurosci 24:954–963. https://doi.org/10.1038/s41593-021-00860-2

38. Anderson MA, Burda JE, Ren Y, Ao Y, O'Shea TM, Kawaguchi R, Coppola G, Khakh BS, Deming TJ, Sofroniew MV (2016) Astrocyte scar formation aids central nervous system axon regeneration. Nature 532:195–200. https://doi.org/10.1038/nature17623

39. Mosbach M, Andriushchenko M, Klakow D (2021) On the stability of fine-tuning BERT: Misconceptions, explanations, and strong baselines. In: International Conference on Learning Representations (ICLR). arXiv:2006.04884

40. Schwalb B, Michel M, Zacher B, Frühauf K, Demel C, Tresch A, Gagneur J, Cramer P (2016) TT-seq maps the human transient transcriptome. Science 352:1225–1228. https://doi.org/10.1126/science.aad9841

41. Herzog VA, Reichholf B, Neumann T, Rescheneder P, Bhat P, Burkard TR, Wlotzka W, von Haeseler A, Zuber J, Ameres SL (2017) Thiol-linked alkylation of RNA to assess expression dynamics. Nat Methods 14:1198–1204. https://doi.org/10.1038/nmeth.4435

42. Engreitz JM, Haines JE, Perez EM, Munson G, Chen J, Kane M, McDonel PE, Guttman M, Lander ES (2016) Local regulation of gene expression by lncRNA promoters, transcription and splicing. Nature 539:452–455. https://doi.org/10.1038/nature20149

43. Faghihi MA, Modarresi F, Khalil AM, Wood DE, Sahagan BG, Morgan TE, Finch CE, St Laurent G 3rd, Kenny PJ, Wahlestedt C (2008) Expression of a noncoding RNA is elevated in Alzheimer's disease and drives rapid feed-forward regulation of beta-secretase. Nat Med 14:723–730. https://doi.org/10.1038/nm1784

44. Tani H (2025b) Biomolecules Interacting with Long Noncoding RNAs. Biology (Basel) 14:1–24. https://doi.org/10.3390/biology14040442

45. Sofroniew MV (2009) Molecular dissection of reactive astrogliosis and glial scar formation. Trends Neurosci 32:638–647. https://doi.org/10.1016/j.tins.2009.08.002

46. Tani H, Mizutani R, Salam KA, Tano K, Ijiri K, Wakamatsu A, Isogai T, Suzuki Y, Akimitsu N (2012) Genome-wide determination of RNA stability reveals hundreds of short-lived noncoding transcripts in mammals. Genome Res 22:947–956. https://doi.org/10.1101/gr.130559.111

47. Patel JC, Veerappa A, Guda C (2026) An explainable-AI framework reveals novel lncRNAs specific for breast cancer subtypes. Front Bioinform. (in press)

48. Zhou Y, Cui J, Yin H, Liu S, Bing F, Cao R, Wei H, Cao Z (2026) A novel deep learning-driven framework for improving lncRNA comprehensive annotation with LncADeep 2.0. Bioinformatics. (in press)

49. Tani H (2025c) Metabolic labeling of RNA using ribonucleoside analogs enables the evaluation of RNA synthesis and degradation rates. Anal Sci 41:345–351. https://doi.org/10.1007/s44211-024-00704-6

---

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

All single-nucleus RNA sequencing datasets analysed in this study are publicly available through their original sources. Specifically: the Seattle Alzheimer's Disease Brain Cell Atlas (SEA-AD) middle temporal gyrus astrocyte subset is available via the Chan Zuckerberg Initiative CELLxGENE Discover platform (https://cellxgene.cziscience.com); the C9orf72-amyotrophic lateral sclerosis (ALS) dataset is available via CELLxGENE (collection ID aee9c366-f2fb-470b-8937-577d5d87d3fc); the multiple sclerosis (MS) dataset is available via the National Center for Biotechnology Information Gene Expression Omnibus (GEO) accession GSE277430; and the major depressive disorder (MDD) dataset is available via GEO accession GSE262854. Processed analytic output—including the pan-neuroinflammation long non-coding RNA core panel and the F5 ablation results—is provided as Supplementary Tables 1–6.

## Code Availability

All custom analysis code is available at https://github.com/hidenoritani/astrocyte-lncrna-atlas (repository to be made public upon acceptance; an anonymous reviewer-access link is available from the corresponding author upon editorial request).


---

# Figure Captions

**Fig. 1** Cross-disorder atlas of human cortical astrocyte long non-coding RNAs

(a) Schematic of the four-disorder single-nucleus RNA sequencing integration. Cohort sizes: Alzheimer's disease (AD; SEA-AD MTG, 88 donors), C9orf72-associated amyotrophic lateral sclerosis (ALS; Gittings et al., 13 donors), multiple sclerosis (MS; Fagiani et al., 23 samples including 12 chronic active demyelinated lesions), and major depressive disorder (MDD; GSE262854 amygdala, 12 patients pooled in the public release). After cell-type filtering and quality control, 97,692 cortical astrocyte nuclei were retained in total. (b) Numbers of significant differentially expressed long non-coding RNAs (lncRNAs) per disorder (cell-level Wilcoxon rank-sum test, false discovery rate < 0.05), stacked by direction of change (up-regulated vs down-regulated in disease versus control). (c) Ratio of down-regulated to up-regulated lncRNAs per disorder, plotted on a linear axis to reflect the increasing severity of homeostatic lncRNA loss across the spectrum (AD 3.16, ALS 7.36, MS demyelinated 14.39, MDD 11.0). (d) Heatmap of the pan-neuroinflammation core panel: 30 lncRNAs concordantly dysregulated across at least three of the four disorders. Rows are ranked by concordance score; columns correspond to disorders. Colour scale represents log₂ fold-change (disease versus control). (e) Forest plot for the single concordantly up-regulated pan-neuroinflammation lncRNA, MIR4300HG, with per-disorder effect sizes and confidence intervals where statistical power permitted. MDD effect was not testable due to sample-size limitations of the public release

**Fig. 2** Pan-neuroinflammation lncRNAs partner with astrocyte–neuron contact and motility regulators

(a) Functional enrichment of the 14 unique sense-gene partners of pan-neuroinflammation core antisense and divergent lncRNAs, analysed using g:Profiler (g:SCS multiple testing correction). Enriched terms include regulation of cell motility (P = 1.9 × 10⁻³, 7 of 14 genes), regulation of locomotion (P = 2.5 × 10⁻³, 7 of 14), positive regulation of cell population proliferation (P = 1.1 × 10⁻³, 7 of 14), and cell–cell junction (P = 2.1 × 10⁻², 4 of 14). Sox-10 transcription factor binding motif enrichment was also detected (P = 3.2 × 10⁻²). Dot size represents gene count; colour denotes source database (GO Biological Process, GO Cellular Component, transcription factor, microRNA target). (b) Network representation of the pan-neuroinflammation antisense lncRNA–sense gene partnerships. The 14 sense-gene partners include ARHGAP5, UFL1, NCK1, RAP2C, GNA14, ZFHX4, ZFPM2, PKN2, PAXBP1, MEF2C, RASSF8, LIFR, FZD4, and PTPRG, which are enriched for cell motility and intercellular contact regulators. (c) Conceptual schematic interpreting the locus structure: loss of antisense lncRNA expression in reactive astrocytes may dysregulate the sense-gene homeostatic contact machinery, contributing to the morphological process retraction characteristic of reactive astrocytes across neurological disorders

**Fig. 3** Two molecular regimes of pan-neuroinflammation lncRNA dysregulation: disease-associated astrocyte (DAA)–specific markers versus globally-suppressed lncRNAs

(a) Proportion of Astro_6-SEAAD (disease-associated astrocyte; DAA) cells per donor in dementia (n = 42 donors) versus cognitively normal donors (n = 46 donors), within the SEA-AD reference taxonomy. DAA expansion: mean 6.95% versus 3.92%, 1.78-fold increase; Mann–Whitney one-sided test. (b) Heatmap of the pan-neuroinflammation core lncRNA expression across the six SEA-AD astrocyte supertypes. The DAA-specific class (RMST, LINC01515, LINC02328, MEF2C-AS1, ZFHX4-AS1, UFL1-AS1) is preferentially depleted in Astro_6-SEAAD compared with other supertypes; the globally-suppressed class (LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1, RAP2C-AS1) shows uniform low expression across supertypes. Z-scored expression values. (c) Volcano plot of lncRNA differential expression between Astro_6-SEAAD and all other astrocyte supertypes. Selected DAA-specific class lncRNAs (RMST log₂FC = −0.86, FDR = 3.1 × 10⁻⁴⁶; LINC01515 log₂FC = −1.09, FDR = 1.6 × 10⁻²³; MEF2C-AS1) are highlighted in red; globally-suppressed class lncRNAs (LIFR-AS1, ARHGAP5-AS1) in blue. (d) MIR4300HG expression by astrocyte supertype, demonstrating that the disease-wide up-regulation is driven by non-DAA homeostatic-like populations rather than within the DAA subtype, where MIR4300HG is paradoxically lowest

**Fig. 4** F5 multimodal analytical framework reveals task-specific predictive value of feature modalities for lncRNA classification

(a) Architecture of the F5 multimodal framework integrating three feature modalities per lncRNA: pretrained RNA-FM sequence embeddings (640 dimensions, mean-pooled token representations), RNA secondary structure features derived from ViennaRNA RNAfold (minimum free energy, normalised energy, paired-base ratio, length), and sequence-derived turnover proxy features (GC content, log-transformed transcript length). Outputs feed a Gradient Boosting classifier under stratified five-fold cross-validation. (b) Training data composition (n = 500 lncRNAs): 100 DAA-specific class lncRNAs, 100 globally-suppressed class lncRNAs, 50 pan-neuroinflammation up-regulated lncRNAs, and 250 randomly-sampled negative controls. (c) Ablation results across modality combinations. For Task 1 (pan-neuroinflammation versus negative, n = 500), RNA-FM sequence embeddings yielded the strongest signal (area under the curve [AUC] = 0.593 ± 0.070). For Task 3 (DAA-specific versus globally-suppressed within pan-neuroinflammation, n = 250), the modality hierarchy reversed: turnover proxy features alone achieved AUC = 0.637 ± 0.080, outperforming RNA-FM (AUC = 0.444) and simple-concatenation full model (AUC = 0.519). (d) Comparison of simple feature-concatenation baseline (AUC = 0.598) versus end-to-end fine-tuned cross-modal attention F5 variant (AUC = 0.479) on Task 1. The simple baseline substantially outperforms the deep variant at n = 500, consistent with overfitting of large pretrained transformers on small datasets. Error bars represent standard deviation across five cross-validation folds
