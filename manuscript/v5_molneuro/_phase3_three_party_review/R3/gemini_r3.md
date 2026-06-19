Excellent. This manuscript is in strong shape and the level of detail is impressive for a single-author computational study. The focus on visual integration and consistency is a critical final step. Here is the evaluation based on your requested focus for Round 3.

---

### **1. Per-figure Caption Quality**

The captions are generally of high quality—well-written, detailed, and largely self-contained.

*   **Figure 1:** Excellent. The caption clearly explains each panel's content, including cohort sizes and the statistical test used for panel (b). The explanation of the y-axis in (c) and the MDD limitation in (e) are crucial details that make it self-contained.
*   **Figure 2:** Very good. It effectively summarizes the g:Profiler results with P-values and gene counts, defines the network in (b), and explains the conceptual schematic in (c). A reader can grasp the core finding (lncRNAs partner with motility genes) from this caption alone.
*   **Figure 3:** Excellent. This is a model caption. It provides the key statistical result for panel (a) directly, clearly defines the DAA-specific and globally-suppressed classes for panel (b), and highlights the key DE results with log₂FC and FDR values for panel (c).
*   **Figure 4:** Excellent. The caption clearly describes the F5 architecture, the training data composition, and the key ablation results, including AUC values with standard deviations. It correctly frames the Task 1 vs. Task 3 finding and the negative result from the deep learning experiment.

### **2. Statistical Annotation Consistency**

The manuscript demonstrates outstanding consistency between statistical values reported in the main text, figure captions, and cited supplementary tables.

*   **DAA expansion (Fig 3a):** The values (mean 6.95% vs 3.92%, 1.78-fold) and test (Mann–Whitney one-sided) are identical in the body text and caption.
*   **DAA-specific lncRNAs (Fig 3c):** Log₂FC and FDR values for RMST (−0.86, 3.1 × 10⁻⁴⁶) and LINC01515 (−1.09, 1.6 × 10⁻²³) are identical in the body text and caption.
*   **LIFR-AS1 donor-level FDR (SF4):** The value (FDR = 5.9 × 10⁻³) is consistent between the Results section text for the main findings and the section on pseudobulk analysis.
*   **F5 AUC values (Fig 4c,d):** All AUC values and standard deviations (e.g., Task 1 RNA-FM AUC = 0.593 ± 0.070; Task 3 Turnover AUC = 0.637 ± 0.080) are perfectly consistent between the main text and the caption.

**Conclusion:** No inconsistencies were found. This reflects meticulous preparation.

### **3. In-text Supplementary Citation Completeness**

All supplementary items are correctly cited in the main text.

*   **Supplementary Figures:** SF1, SF2, SF3, SF4, and SF5 are all cited in the Results section.
*   **Supplementary Tables:** ST1, ST2, ST3, ST4, ST5, and ST6 are all cited in the Methods or Results sections as appropriate.

**Conclusion:** All supplementary materials are fully integrated and cited.

### **4. Cover Letter and Abstract Polish**

This is a key area for final polish to ensure the narrative is compelling and addresses the known (from the *GLIA* rejection) sensitivities.

**A. Cover Letter Polish**

Here is a proposed cover letter draft that tightly aligns the narrative with the manuscript's strengths and preemptively frames potential reviewer concerns.

***

**[DRAFT COVER LETTER]**

**Dr. Hidenori Tani**
Department of Molecular Biology
Yokohama University of Pharmacy
[Date]

**Dr. [Editor-in-Chief Name]**
Editor-in-Chief, *Molecular Neurobiology*

**Subject: Submission of "Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder"**

Dear Dr. [Editor-in-Chief Name],

I am pleased to submit the enclosed manuscript for consideration as an original research article in *Molecular Neurobiology*. This work presents the first cross-disorder atlas of human cortical astrocyte long non-coding RNAs (lncRNAs), integrating single-nucleus RNA sequencing from 97,692 astrocytes across 136 donors spanning Alzheimer’s disease, ALS, multiple sclerosis, and major depressive disorder.

Reactive astrocyte transitions are a shared pathological hallmark of neuroinflammatory disease, yet their non-coding regulators remain poorly defined at a systems level. Our comprehensive computational analysis addresses this gap, identifying a core panel of 30 "pan-neuroinflammation" lncRNAs concordantly dysregulated across these distinct disorders.

The key advances of this study are:
1.  **Identification of a robust, cross-disorder lncRNA signature**, anchored by two lncRNAs (LIFR-AS1 and ARHGAP5-AS1) significantly suppressed in all four conditions.
2.  **Partitioning this signature into two functionally distinct regimes**: a "DAA-specific" class (e.g., RMST, MEF2C-AS1) that marks the pathological disease-associated astrocyte state, and a "globally-suppressed" class that reflects pan-disease stress.
3.  **Revealing a unifying molecular logic**: the vast majority of down-regulated pan-neuroinflammation lncRNAs are antisense or divergent partners of genes regulating astrocyte-neuron contact and motility, providing a testable hypothesis for their role in the morphological retraction of reactive astrocytes.
4.  **Demonstrating task-specific modality effectiveness in lncRNA functional prediction**: a novel finding from our multimodal analytical framework (F5) where sequence-based features best predict lncRNA *identity*, while sequence-derived turnover proxies (GC content, length) better predict *functional state transitions* (DAA-specific vs. globally-suppressed, AUC 0.64 vs 0.44).

While this study is computational, it is designed as a rigorous, hypothesis-generating resource to guide mechanistic work. We transparently discuss limitations, such as the sample sizes in the public MDD and ALS datasets, yet highlight the strength of the concordance found *despite* these constraints. We also frame our machine learning analysis not as an attempt to build a state-of-the-art classifier, but as a scientific tool to probe which molecular features encode distinct types of biological information—a question of broad interest to the non-coding RNA field.

Given its focus on the molecular underpinnings of astrocyte pathobiology and its broad relevance across neurological disease, we believe this manuscript is an excellent fit for the readership of *Molecular Neurobiology*.

Thank you for your time and consideration.

Sincerely,

**Dr. Hidenori Tani**
Corresponding Author
Yokohama University of Pharmacy
hidenori.tani@yok.hamayaku.ac.jp

***

**B. Abstract Polish**

The abstract is strong but could be improved by front-loading the main finding.

*   **Current State:** The take-home message is in the final sentence. The abstract follows a traditional Background-Methods-Results structure.
*   **Recommendation:** Revise the first two sentences to state the main advance immediately, which is more impactful for a journal abstract.

**Proposed Revision (changes in bold):**

"**This study establishes a cross-disorder atlas of cortical astrocyte long non-coding RNAs (lncRNAs), identifying a 30-lncRNA pan-neuroinflammation core and two distinct functional classes of reactive astrocyte regulators across Alzheimer's disease (AD), amyotrophic lateral sclerosis (ALS), multiple sclerosis (MS), and major depressive disorder (MDD).** While reactive astrocyte transitions are central to these pathologies, their non-coding regulators remain poorly defined at a cross-disease scale. To address this, publicly available human cortical single-nucleus RNA sequencing from 136 donors was integrated, yielding 97,692 astrocytes..."

This change immediately tells the reader what was done and found, fulfilling the "one-sentence take-home" goal. The rest of the abstract can remain as is.

### **5. Final Cosmetic Items**

The manuscript is exceptionally clean. Only a few minor points were noted.

1.  **Typo in Methods:** In the "Computational environment" section, "macOS 26.4" is an unlikely version number. This should be verified and corrected (e.g., "macOS 14.4 Sonoma").
2.  **Redundancy/Clarity in Discussion:** The phrase "...rather than re-discovering the morphological phenomenon itself" is slightly awkward. A cleaner alternative could be: "...proposes a candidate molecular mechanism for the widely observed morphological process retraction in reactive astrocytes [6, 45]."
3.  **Future Publication Dates:** References [23, 36, 44, 47, 48, 49] cite works from 2025 and 2026. For submission, it is best to format these consistently, either by replacing with a preprint DOI if available or marking them as "(in press)" if accepted. For example, change "Fagiani et al. (2025)" to "Fagiani et al. (in press)" or provide the bioRxiv/medRxiv DOI if it's a preprint. The same applies to the author's own forthcoming work. (This is a journal-specific formatting issue but good to flag).
4.  **Dangling Phrase in Abstract:** The phrase "...23 samples including 12 chronic active demyelinated lesions..." is a dangling modifier in the list. It could be slightly rephrased for parallelism, e.g., "...MS (23 samples from chronic active lesions and controls)...". However, the current phrasing is understandable and this is a minor point.

---
**Final Verdict:** This manuscript is ready for submission to *Molecular Neurobiology*. The scientific narrative is clear, the figures are well-integrated and internally consistent, and the author has done an excellent job of framing the contributions and limitations. The suggested polishes are minor and intended to maximize impact and clarity.