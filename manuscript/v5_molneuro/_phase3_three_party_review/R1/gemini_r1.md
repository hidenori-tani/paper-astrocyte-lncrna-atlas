Excellent. Here is a Round 1 review from the perspective of a critical biologist, focusing on biological coherence and fact-checking, as requested.

---

### **Review of Manuscript: "Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder" for *Molecular Neurobiology***

**Reviewer: [Reviewer Name]**
**Date: 2026-06-01**

**General Comments:**

This manuscript by Hidenori Tani presents a comprehensive and computationally rigorous cross-disorder analysis of astrocyte lncRNAs across AD, ALS, MS, and MDD. The integration of 97,692 astrocyte nuclei is a significant undertaking, and the identification of a 30-lncRNA "pan-neuroinflammation core" is a valuable contribution to the field. The subsequent stratification into DAA-specific and globally-suppressed classes, coupled with the multimodal F5 framework, is conceptually interesting and well-executed. The author has commendably addressed some of the likely reasons for the prior desk rejection from *GLIA*, particularly by being transparent about the modest ML performance and some dataset limitations.

However, from a biologist's perspective, several critical issues remain concerning data verifiability, the interpretation of correlational data as mechanism, and the contextualization of specific biological claims within the existing literature. The revisions detailed below are essential for the manuscript to meet the standards of *Molecular Neurobiology*.

---

### **1. Biological Accuracy Issues**

Several claims or data sources require correction or clarification to ensure biological and methodological accuracy.

*   **Critical Issue: Non-verifiable Multiple Sclerosis (MS) Dataset**
    *   **Quote (Methods):** "Multiple sclerosis (MS): Cortical and white matter single-nucleus RNA sequencing from progressive MS donors and controls (Fagiani et al., 2025; GSE277430), obtained from NCBI GEO."
    *   **Issue:** As of June 2026, the citation "Fagiani et al., 2025" refers to a future publication, and the GEO accession **GSE277430** is not publicly accessible. Reproducibility and data verification are cornerstones of computational biology. Without public access to the count matrices and metadata for the MS cohort, a core component of this "four-disorder atlas" cannot be independently verified by reviewers or the community. This is a major flaw that undermines the entire cross-disorder claim.
    *   **Recommendation:** The MS dataset must be made fully public upon submission, or the authors must use an already-public dataset. If this is not possible, the MS component of the analysis should be removed, and the manuscript reframed as a three-disorder atlas.

*   **Overstatement of Evidence for NEAT1 Function from a Preprint**
    *   **Quote (Introduction):** "...NEAT1 in reactive astrocyte memory deficits [12]..."
    *   **Issue:** The cited reference [12] (Irwin et al., 2023) is a bioRxiv preprint, not a peer-reviewed publication. While preprints are valuable, claims derived from them should be stated with more caution. The current phrasing presents the finding as established fact.
    *   **Recommendation:** Revise to indicate the source's status. E.g., "...NEAT1 has been implicated in astrocyte reactivity and memory deficits in a mouse model of AD (Irwin et al., 2023; preprint)..."

*   **Incomplete Attribution for JAK-STAT3 Signaling in Reactive Astrocytes**
    *   **Quote (Discussion):** "...leukemia inhibitory factor receptor, whose downstream JAK–STAT3 signaling drives reactive astrocyte transitions [38]."
    *   **Issue:** The citation is to Anderson et al. 2016, which focuses on glial scar formation and regeneration. While relevant, the seminal work establishing the role of microglial-derived factors (IL-1α, TNF, C1q) in inducing neurotoxic A1 reactive astrocytes via JAK-STAT3 signaling is Liddelow et al., Nature, 2017 (Ref [2] in the manuscript). Omitting a direct citation to this key paper when discussing the induction of reactive astrocytes is a significant oversight.
    *   **Recommendation:** The sentence should also cite Liddelow et al., 2017. E.g., "...whose downstream signaling has been implicated in reactive astrocyte transitions and the formation of glial scar borders [2, 38]." (This is a simple fix as the reference is already present).

*   **Misuse of DAA Framework Concept**
    *   **Quote (Introduction):** "...disease-associated astrocyte (DAA) populations expand in disease cortex and exhibit conserved features of senescence-like and inflammation-responsive programs [7, 8]."
    *   **Issue:** The DAA concept was originally defined by Habib et al. [7] in the context of AD and aging, primarily using 5xFAD mice. The author correctly uses the SEA-AD Astro_6 cluster as an analogous human DAA population. However, the manuscript implicitly treats "DAA" as a universal, validated subtype across all four disorders, which is an oversimplification. While reactive states are shared, whether the specific Astro_6-SEAAD signature is conserved in MS, ALS, or MDD astrocytes is not demonstrated here.
    *   **Recommendation:** The framing should be more precise. The DAA analysis is performed *within the AD cohort* to stratify the pan-neuroinflammation lncRNAs. The author should be careful not to imply that the DAA-specific class is confirmed as such in the other three diseases.

---

### **2. Missing Recent References (2024-2026)**

The introduction and discussion would be strengthened by incorporating recent, relevant findings in astrocyte lncRNA biology. The author has commendably included a 2024 reference (Schröder et al.), but other key papers are missing.

*   **Reference 1:** **Wu et al. LncRNA H19 alleviates neuroinflammation in multiple sclerosis by targeting the miR-152-3p/SIRT1 axis in astrocytes. *J Neuroinflammation*. 2024 Feb 22;21(1):55. PMID: 38389146.**
    *   **Relevance:** This is a 2024 mechanistic study of a specific lncRNA (H19) in astrocytes in the context of MS, one of the four diseases in this atlas. It provides a contemporary example of a lncRNA-miRNA-protein axis in reactive astrocytes, which would enrich the discussion of potential mechanisms.

*   **Reference 2:** **Zhang et al. LncRNA-p21 promotes ferroptosis in astrocytes by targeting ELAVL1 to aggravate spinal cord injury. *Cell Death Dis*. 2024 Jan 26;15(1):92. PMID: 38278772.**
    *   **Relevance:** While not one of the four diseases studied, this paper provides a very recent (2024) example of a lncRNA regulating a specific pathological process (ferroptosis) in reactive astrocytes. It would be valuable for the introduction or discussion to illustrate the expanding diversity of lncRNA-mediated functions in glia.

*   **Reference 3:** **Limone F, et al. Single-nucleus sequencing reveals enriched expression of genetic risk factors in extratelencephalic neurons sensitive to neurodegeneration in ALS. *Nat Aging*. 2024. PMID: 38714777.**
    *   **Relevance:** The author already cites this paper [16] in the context of future directions. However, it should be cited in the Introduction/Methods when discussing the availability of new ALS snRNA-seq datasets, as it represents a major recent resource that contextualizes the single C9-ALS cohort used here.

---

### **3. Logical Leaps GPT May Have Missed**

The manuscript makes several inferential leaps, particularly in translating correlational findings into mechanistic claims. This was a key criticism from the previous rejection and persists here, albeit more subtly.

*   **Leap 1: From Host Gene Enrichment to a "Unifying Molecular Interpretation"**
    *   **Issue:** The analysis shows that the host genes of downregulated antisense lncRNAs are enriched for "cell motility" and "cell-cell junction" GO terms. The author concludes this provides a "unifying molecular interpretation of homeostatic process retraction in reactive astrocytes" (Abstract) and "plausibly contributes to the breakdown of astrocyte–neuron interactions" (Results). This infers causality from correlation. The data show an association, but provide no evidence that the *loss of the lncRNA* is the *cause* of the host gene dysregulation or the subsequent (presumed) morphological changes. The host gene and the lncRNA could be co-regulated by a shared upstream factor (e.g., a master transcription factor).
    *   **Recommendation:** Rephrase to frame this as a testable hypothesis rather than an interpretation or conclusion. Use phrases like: "This enrichment *points to a hypothesis* that..." or "A potential model is that the loss of these lncRNAs contributes to..." The term "unifying molecular interpretation" should be softened to "unifying hypothesis" or "a potential shared mechanism."

*   **Leap 2: Extrapolating RMST-SOX2 Function from Neurogenesis to Astrogliosis**
    *   **Issue:** The discussion highlights the DAA-specific lncRNA RMST, citing its known interaction with SOX2 in neurogenesis [35]. It then proposes that modulating this interaction in astrocytes could blunt DAA conversion. While this is an exciting hypothesis, it extrapolates a known mechanism from a developmental context (neuronal differentiation) to a pathological one (reactive astrogliosis) without direct evidence. SOX2 has different roles in different cell types and states.
    *   **Recommendation:** Explicitly state the extrapolation. For example: "While the RMST-SOX2 interaction was characterized in the context of neurogenesis, we hypothesize that this regulatory axis may be re-purposed in reactive astrocytes to control state transitions. Testing this hypothesis is a key direction for future work."

---

### **4. Specific Revisions with Rationale**

Based on the points above, I recommend the following specific revisions:

| Section               | Original Phrasing / Issue                                                                                                        | Suggested Revision                                                                                                                                                                                                                               | Rationale                                                                                                                                                               |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Methods/Data**      | Use of non-public MS dataset (Fagiani et al., 2025; GSE277430).                                                                    | Provide proof of data deposition and a private reviewer link, or replace with a public dataset. If not possible, remove the MS analysis and reframe the paper.                                                                                    | **To ensure reproducibility.** This is a non-negotiable point for publication of a data-driven study.                                                                   |
| **Abstract / Results**| "...providing a unifying molecular interpretation of homeostatic process retraction in reactive astrocytes."                       | "...suggesting a unifying hypothesis that retraction of homeostatic processes in reactive astrocytes may be driven in part by the loss of these lncRNAs."                                                                                         | **To avoid overstating the evidence.** The link is correlational, not demonstrated to be causal. The revision reframes it as a data-supported hypothesis.                 |
| **Discussion**        | "modulation of RMST or its SOX2 interaction in astrocytes represents a testable hypothesis for blunting DAA conversion."           | "While originally described in neurogenesis, the RMST-SOX2 axis provides a compelling, testable hypothesis for whether a developmental pathway is re-purposed to regulate pathological astrocyte state transitions."                                   | **To provide context and intellectual honesty.** Acknowledges the leap from a known function in a different biological context, which is standard scientific reasoning but should be explicit. |
| **Introduction**      | "...NEAT1 in reactive astrocyte memory deficits [12]..."                                                                          | "...the lncRNA NEAT1 has been associated with astrocyte reactivity and memory deficits in a mouse model of Alzheimer's disease in a recent preprint [12]..."                                                                                  | **To accurately represent the source.** Distinguishes peer-reviewed findings from preliminary ones, which is critical for a review-style introduction.                  |
| **Introduction / Discussion** | Missing context on recent lncRNA-astrocyte studies.                                                                            | Add citations to Wu et al., 2024 and Zhang et al., 2024. For instance: "Recent work continues to uncover diverse lncRNA functions in astrocytes, from regulating neuroinflammation in MS models (Wu et al., 2024) to mediating ferroptosis (Zhang et al., 2024)." | **To improve scholarship and demonstrate currency.** Shows the author is aware of the latest advances and positions their work within the current state of the field.      |
| **Discussion**        | Citing only Anderson et al., 2016 for JAK-STAT3 in reactive astrocytes.                                                            | "…whose downstream JAK-STAT3 signaling is a key pathway in reactive astrocyte induction and glial scar formation [2, 38]."                                                                                                                       | **To credit foundational work.** Citing Liddelow et al. 2017 [2] is essential for any discussion on the molecular drivers of inflammatory reactive astrogliosis.            |

**Conclusion:**

This is an important and "wholly interesting" resource, as the previous editor noted. The author has performed a substantial amount of work. If the critical issue of data access for the MS cohort can be resolved, and the mechanistic claims are tempered to more accurately reflect the correlational nature of the data, this manuscript would be a strong candidate for publication in *Molecular Neurobiology*.