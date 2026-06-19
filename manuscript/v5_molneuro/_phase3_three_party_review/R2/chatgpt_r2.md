### Review: Technical Accuracy and Computational Rigor

**1. Technical / Statistical Inaccuracies:**

- **Scanpy / DESeq2 / pyDESeq2 / Harmony Usage:**
  - The manuscript accurately describes the use of Scanpy for quality control and differential expression analysis. However, it should clarify if Harmony was used for batch correction across datasets, as this is a common practice in single-cell RNA-seq analyses.
  - The use of DESeq2 and pyDESeq2 for donor-level pseudobulk analysis is appropriate, but the manuscript should specify if any normalization methods were applied prior to DESeq2 analysis.

- **Wilcoxon vs Pseudobulk Choices:**
  - The choice of Wilcoxon rank-sum test for cell-level analysis and DESeq2 for donor-level analysis is justified. However, the manuscript should discuss the potential impact of treating each cell as an independent observation in the Wilcoxon test, which may inflate significance.

- **RNA-FM Embedding Pooling:**
  - The manuscript describes mean-pooling of RNA-FM embeddings, which is a standard approach. However, it should mention if any alternative pooling strategies (e.g., max-pooling) were considered and why mean-pooling was chosen.

- **ViennaRNA RNAfold Features:**
  - The use of ViennaRNA for secondary structure prediction is appropriate, but the manuscript should clarify if any specific parameters were set for RNAfold, as default settings may not always be optimal for all datasets.

- **5-Fold CV Setup:**
  - The manuscript describes a 5-fold cross-validation setup, which is standard. It should ensure that the folds are stratified by class to maintain class balance across folds.

- **GradientBoosting / LogReg Model Selection:**
  - The manuscript appropriately uses Gradient Boosting and Logistic Regression for classification tasks. It should clarify if hyperparameter tuning was performed for these models and, if so, how it was conducted.

**2. Statistical Claims:**

- The manuscript correctly states statistical claims regarding cell counts, donor counts, and FDR thresholds. However, it should provide more detail on how the FDR threshold of 0.05 was chosen and whether any sensitivity analyses were conducted with different thresholds.
- The AUC values are reported with standard deviations, which is appropriate. However, the manuscript should discuss the potential impact of overlapping standard deviations on the interpretation of AUC differences.

**3. Cross-Disorder Integration Justification:**

- The manuscript justifies cross-disorder integration by focusing on shared lncRNA signatures. However, it should discuss the potential limitations of integrating datasets from different platforms and with different cell counts, as these factors may introduce biases.

**4. F5 Framework's "Task-Specific Modality Effectiveness" Claim:**

- The claim of "task-specific modality effectiveness" is supported by the ablation results, but the manuscript should be cautious about over-interpreting small AUC differences, especially given the overlap in standard deviations. It should emphasize that these findings are preliminary and require further validation.

**5. Self-Citation Count and Recommendation:**

- The manuscript cites four references from the Tani lab (Tani 2017, Tani 2025a, Tani 2025b, Tani 2012). This is not disproportionate given the context, as these references are relevant to the study's focus on lncRNA biology and RNA turnover.

**6. Specific Revisions with Rationale:**

- **Clarify Harmony Usage:** If Harmony or any other batch correction method was used, specify this in the methods section to address potential batch effects across datasets.
- **Discuss Wilcoxon Limitations:** Add a discussion on the limitations of treating cells as independent observations in the Wilcoxon test and how this may affect significance.
- **Detail Hyperparameter Tuning:** Provide details on any hyperparameter tuning performed for the Gradient Boosting and Logistic Regression models.
- **Sensitivity Analysis for FDR:** Discuss whether sensitivity analyses with different FDR thresholds were conducted and how they affect the results.
- **Address AUC Overlap:** Acknowledge the overlap in AUC standard deviations and discuss the implications for interpreting modality effectiveness.

**Missing Key References:**

- Consider adding references on cross-disorder integration challenges in single-cell RNA-seq, such as PMID: 31942077, which discusses batch effects and integration strategies.

Overall, the manuscript demonstrates technical accuracy and computational rigor, but it would benefit from additional clarifications and discussions on certain methodological choices and statistical interpretations.