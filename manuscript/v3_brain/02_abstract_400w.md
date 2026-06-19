# Abstract

**Background**

Reactive astrocyte state transitions are increasingly recognized as central effectors of disease pathology across Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS), multiple sclerosis (MS), and major depressive disorder (MDD). Although single-nucleus RNA sequencing has begun to characterize disease-associated astrocyte (DAA) subtypes within individual disorders, the non-coding regulators of reactive transitions remain poorly defined at cross-disease scale, leaving open whether shared long non-coding RNA (lncRNA) programs define reactive astrocyte conversion across these disorders, and whether such pan-disease signatures could prioritize candidate therapeutic targets and biomarkers.

**Methods**

We integrated publicly available human cortical single-nucleus RNA sequencing from AD (SEA-AD, 88 donors), C9orf72-associated ALS (13 donors), MS (23 samples including 12 chronic active demyelinated lesions), and MDD (12 patients), yielding 97,692 astrocytes after quality control. Differential expression analysis was performed at cellular level (Wilcoxon rank-sum) and donor level (DESeq2 pseudobulk). Cross-disorder concordance was assessed at FDR < 0.05 with |log2 fold-change| > 0.25. Astrocyte subtype analysis used the SEA-AD reference taxonomy; functional enrichment used g:Profiler. We additionally developed a multimodal analytical framework integrating pretrained RNA language model embeddings, RNA secondary structure features, and sequence-derived turnover proxies for candidate prioritization.

**Results**

We identify 30 pan-neuroinflammation lncRNAs concordantly dysregulated across all four disorders. Two functionally distinct classes emerge with direct clinical relevance: a DAA-specific class (RMST, LINC01515, MEF2C-AS1) marking reactive state transitions and offering candidate therapeutic targets for blunting pathological astrocyte conversion, and a globally-suppressed class (LIFR-AS1, ARHGAP5-AS1) reflecting pan-disease astrocyte stress and offering candidate biomarkers. Fourteen of the fifteen most strongly down-regulated lncRNAs originate from antisense or divergent loci of genes encoding astrocyte-neuron contact and motility regulators, providing a molecular interpretation of homeostatic process retraction in reactive astrocytes. Sequence-derived turnover proxies discriminate DAA-specific from globally-suppressed lncRNAs (AUC 0.64), supporting empirical prioritization of candidates for downstream investigation.

**Conclusions**

This work establishes a cross-disorder reference atlas of human cortical astrocyte lncRNAs spanning four major neurological disorders and provides a prioritized list of candidate therapeutic targets and biomarkers for translational follow-up. The convergence of AD, ALS, MS, and MDD on shared astrocyte lncRNA programs supports an emerging unifying view of neuroinflammation across neurological disease.
