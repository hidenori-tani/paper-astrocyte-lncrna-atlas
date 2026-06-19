# Discussion

## Summary of advance

We present a cross-disorder reference atlas of human cortical astrocyte long non-coding RNAs (lncRNAs), spanning Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder. By integrating single-nucleus RNA sequencing from 97,692 astrocytes across 136 donors, we identify a pan-neuroinflammation core panel of 30 lncRNAs concordantly dysregulated across all four disorders. Two functional regimes emerge from the data: a *disease-associated astrocyte (DAA)–specific class* of reactive transition markers, and a *globally-suppressed class* reflecting pan-disease astrocyte stress. Gene-set analysis indicates that pan-neuroinflammation lncRNAs preferentially partner with astrocyte–neuron contact and motility regulators, providing a unifying interpretation of their loss in disease cortex.

## Two molecular regimes: identity versus state transitions

Our partition of the pan-NI core into DAA-specific and globally-suppressed classes adds interpretive structure to the systems-level lncRNA dysregulation observed in neurological disease. The DAA-specific class includes RMST—a previously characterized neural lncRNA implicated in midbrain development [23], whose roles across cancer and disease have been comprehensively reviewed [S3]—and MEF2C-AS1, the antisense partner of MEF2C, a transcription factor strongly implicated in major depressive disorder by GWAS [24]. This pattern suggests a coherent functional logic in which DAA-specific lncRNAs partner with regulators of neuronal fate or psychiatric genetic risk. The globally-suppressed class is anchored by LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose downstream JAK–STAT3 signaling is a master regulator of reactive astrocyte transitions [25, 1]. Why LIFR-AS1 is broadly suppressed across reactive astrocytes—rather than selectively in DAA—remains an open question, but is consistent with a model in which the LIFR-AS1/LIFR axis is broadly remodeled across reactive states, while RMST and MEF2C-AS1 specifically mark the DAA transition. This division motivates future mechanistic work, particularly knockdown experiments in iPSC-derived astrocyte models.

## Antisense–host gene partnerships

A striking feature of the pan-NI core panel is the dominance of antisense and divergent transcripts: 14 of the 15 strongest pan-NI core down-regulated lncRNAs originate from antisense or divergent loci of nearby protein-coding genes. This locus structure constrains the candidate mechanisms: antisense and divergent lncRNAs may regulate sense gene expression at the transcriptional level (via chromatin or transcription factor recruitment) [21] or post-transcriptionally (via sense–antisense interactions or competition for shared regulatory factors) [22, S4]. The sense partners encode predominantly cell motility, locomotion, and intercellular junction regulators (g:Profiler enrichment, Result 2). Together, these observations suggest that loss of pan-NI antisense and divergent lncRNAs in reactive astrocytes contributes to dysregulation of the homeostatic neuronal-contact machinery—an interpretation consistent with the morphological process retraction widely observed in reactive astrocytes [4, 3].

This locus structure also motivates the integration of turnover-related features into the F5 multimodal framework. Antisense and divergent lncRNAs frequently exhibit RNA stability that is coupled to their sense-gene partner—through shared regulatory factors, RNA-binding proteins, or chromatin context—so turnover dynamics may carry predictive signal that is orthogonal to primary sequence. Genome-wide measurement of mammalian lncRNA stability via metabolic labeling (BRIC-seq) has previously revealed hundreds of short-lived noncoding transcripts with regulatory potential [S1, S2], establishing a precedent for treating turnover as a functionally informative feature. Our observation that simple turnover proxies (GC content and length) achieved AUC = 0.64 for distinguishing DAA-specific from globally-suppressed lncRNAs—while RNA-FM sequence embeddings achieved only AUC = 0.44 on the same task—supports this interpretation. Future work integrating direct turnover measurements [49] is expected to substantially improve predictive signal for state-transition tasks.

## Clinical implications

The cross-disorder atlas presented here has three categories of clinical implication that we believe are immediately actionable for translational follow-up.

*Candidate therapeutic targets.* The DAA-specific class (RMST, LINC01515, LINC02328, MEF2C-AS1, ZFHX4-AS1, UFL1-AS1) defines lncRNAs whose dysregulation marks the disease-associated astrocyte transition itself rather than generic astrocyte stress. This class therefore provides candidate molecular handles for blunting pathological astrocyte conversion across multiple neurological disorders simultaneously. RMST is of particular interest given its established role in SOX2-mediated neural cell fate regulation [23] and its emerging relevance across cancer and neurological disease [S3]; modulation of RMST or its SOX2 interaction in astrocytes represents a testable hypothesis for blunting DAA conversion. MEF2C-AS1 likewise links the DAA program to a well-validated psychiatric GWAS locus [24], providing a direct entry point into MDD-relevant therapeutic exploration.

*Candidate biomarkers.* The globally-suppressed class (LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1, RAP2C-AS1) reflects pan-disease astrocyte stress that is broadly recapitulated across AD, ALS, MS, and MDD. This pattern is consistent with what would be expected of a biomarker of cumulative reactive astrocyte burden. LIFR-AS1 in particular, given its donor-level confirmation in MS pseudobulk analysis (FDR = 5.9 × 10⁻³) and its mechanistic link to JAK-STAT3 reactive astrocyte signalling [25, 1], merits prospective evaluation in cerebrospinal fluid, brain biopsy, or post-mortem cohorts as a candidate reactive astrocyte biomarker. The development of robust assays for measuring lncRNAs in clinically accessible biofluids remains an active area of investigation, and the present atlas provides a prioritized substrate for such efforts.

*Cross-disorder mechanism unification.* The convergence of four mechanistically distinct disorders (AD, ALS, MS, MDD) on shared astrocyte lncRNA programs supports an emerging unifying view that reactive astrocyte transitions represent a final common pathway across neuroinflammatory disease. This view has implications for clinical trial design: therapies targeting pan-neuroinflammation lncRNA regulators could in principle be evaluated for cross-disorder benefit, in contrast to disorder-specific approaches. While the present atlas is computational and requires mechanistic and translational validation, it provides a hypothesis-generating resource at the intersection of lncRNA biology and clinical neurology.

## Limitations

Several limitations of the present study should be acknowledged. First, the MDD component is constrained by sample size (12 patients pooled into two condition-level matrices in the public release), which limits statistical power at the MDD level; incorporation of dbGaP-controlled PsychENCODE datasets is planned. Second, the ALS analysis rests on a single C9-ALS cohort [15], so integration with additional ALS datasets (e.g., Limone 2024 [11]) will strengthen the ALS arm of the atlas. Third, the deep fine-tuning variant of F5 did not improve on the simple-concatenation baseline at n = 500, and learned cross-modal fusion remains a target for larger training corpora. Fourth, the turnover features used here are sequence-derived proxies; direct turnover measurement via SLAM-seq [35] or TT-seq [36] in cell-sorted astrocytes is the priority for full F5 deployment. Fifth, the present atlas is entirely computational and based on publicly available data, and the candidate therapeutic targets and biomarkers identified here require mechanistic validation in iPSC-derived astrocyte models and prospective clinical cohorts before translational deployment. Sixth, cross-species validation in mouse models is deferred to future work, contingent on identifying suitable mouse cell-sorted astrocyte SLAM-seq or TT-seq data, or generating such data in a collaborative wet-lab setting. The present framework complements—rather than replaces—existing sequence-based lncRNA functional prediction approaches [38, 39] by demonstrating that distinct biological regimes benefit from distinct feature modalities.

## Conclusion

We establish a cross-disorder reference atlas of human cortical astrocyte lncRNAs and identify LIFR-AS1, ARHGAP5-AS1, RMST, LINC01515, and MEF2C-AS1 as candidate pan-neuroinflammation reactive transition regulators with direct relevance for therapeutic target prioritization and biomarker development. The two-regime functional structure—DAA-specific markers versus globally-suppressed lncRNAs—provides an interpretable framework for mechanistic and clinical investigation. The convergence of AD, ALS, MS, and MDD on shared astrocyte lncRNA programs supports an emerging unifying view of reactive astrocyte transitions as a common substrate across neuroinflammatory disorders, and provides a prioritized list of candidates for translational follow-up.

---

## Stage 1 → v3 Brain delta log

### Added (Brain pitch transformation)
1. **Clinical implications subsection** (~370 words・3 paragraphs): therapeutic targets / biomarkers / cross-disorder mechanism unification
2. **Limitation #5** explicitly added: computational study requiring mechanistic validation
3. Conclusion rewrite: "candidate pan-neuroinflammation reactive transition regulators with direct relevance for therapeutic target prioritization and biomarker development"

### Maintained from v2 polished
- All 5 paragraphs of biological discussion (regimes / antisense partnerships / task-specific modality)
- All limitations (1-4 from v2 + new #5, #6)
- No "first" / "paradigm" / hype words

### Subtle pitch retuning
- Section heading "Task-specific modality effectiveness and a useful negative result" → kept as biological observation, removed as standalone subsection title (folded into preceding paragraph) to avoid methodological foregrounding for Brain audience
- "task-specific modality effectiveness as a property of lncRNA functional prediction" → mentioned but not repeated 3× (was repeated in v2)

### References notation
- AMA-style numbered: [1], [11], [21], [22], [23], [24], [25], [35], [36], [S1], [S2], [S3], [S4]
- Final formatting (superscript) applied at DOCX build time
