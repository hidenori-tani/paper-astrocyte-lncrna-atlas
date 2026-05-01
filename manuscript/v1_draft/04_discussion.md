# Manuscript v1 — Discussion

**Status**: Draft v1.0 (2026-05-01) — preliminary
**Target length**: ~1000 words

---

## Discussion

### Paragraph 1 — Summary of advance

We present, to our knowledge, the first cross-disorder atlas of human cortical astrocyte long non-coding RNAs (lncRNAs), spanning Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder. By integrating snRNA-seq from 97,692 astrocytes across 136 donors, we identify a pan-neuroinflammation core panel of 30+ lncRNAs concordantly dysregulated across disorders. Two functional regimes emerge from the data: a *disease-associated astrocyte (DAA)–specific class* of reactive transition markers, and a *globally-suppressed class* reflecting pan-disease astrocyte stress. Functional analysis reveals that pan-NI lncRNAs preferentially target astrocyte-neuron contact and motility regulators, providing a unifying interpretation of their loss in disease cortex. Through a multimodal AI framework, we demonstrate that distinct biological regimes are best captured by different feature modalities—a finding with implications for systematic lncRNA functional prediction beyond reactive astrocyte biology.

### Paragraph 2 — Two molecular regimes: identity vs state transitions

Our division of the pan-NI core into DAA-specific and globally-suppressed classes provides interpretive structure to the systems-level lncRNA dysregulation observed in neurological disease. The DAA-specific class includes RMST, a previously characterized neural lncRNA implicated in midbrain development [REF: Ng 2013], and MEF2C-AS1, the antisense partner of MEF2C—a transcription factor strongly implicated in major depressive disorder by GWAS [REF: Levey 2021]—suggesting a coherent functional logic in which DAA-specific lncRNAs partner with neuronal-fate or psychiatric-genetic-risk regulators. The globally-suppressed class is anchored by LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose downstream JAK-STAT3 signaling is a master regulator of reactive astrocyte transitions [REF: Anderson 2016; Liddelow 2017]. Why LIFR-AS1 is broadly suppressed across reactive astrocytes—rather than selectively in DAA—remains an open question, but is consistent with a model in which the LIFR-AS1 / LIFR axis is broadly remodeled across reactive states, while RMST and MEF2C-AS1 specifically mark the DAA transition. The biological logic of this division warrants future mechanistic investigation, particularly via knockdown experiments in iPSC-derived astrocyte models.

### Paragraph 3 — Antisense-host gene partnerships and the case for turnover

A striking feature of the pan-NI core panel is the dominance of antisense and divergent transcripts: 14 of 15 strong pan-NI core down-regulated lncRNAs originate from antisense or divergent loci of nearby protein-coding genes. This locus structure constrains potential mechanisms: antisense and divergent lncRNAs may regulate sense gene expression at the transcriptional level (via chromatin or transcription factor recruitment) [REF: Engreitz 2016] or at the post-transcriptional level (via sense-antisense RNA interactions or competition for shared regulatory factors) [REF: Faghihi 2008]. Strikingly, the host genes encode predominantly cell motility, locomotion, and intercellular junction regulators (g:Profiler enrichment, Result 2). Together, these observations suggest that **loss of pan-NI antisense/divergent lncRNAs in reactive astrocytes contributes to dysregulation of homeostatic neuronal-contact machinery**—an interpretation consistent with the morphological process retraction widely observed in reactive astrocytes [REF: Sofroniew 2009; Escartin 2021].

This locus structure also motivates our integration of turnover-related features into the F5 multimodal framework. Because antisense and divergent lncRNAs frequently exhibit RNA stability that is coupled to their sense-gene partner—through shared regulatory factors, RNA-binding proteins, or chromatin context—turnover dynamics may carry predictive signal that is orthogonal to primary sequence representations. Our experimental observation that turnover proxies (GC content and length) achieved AUC = 0.64 for distinguishing DAA-specific from globally-suppressed lncRNAs, while RNA-FM sequence embeddings achieved only AUC = 0.44 on the same task, supports this interpretation: turnover-coupled features capture state transition information that sequence representations alone do not.

### Paragraph 4 — Task-specific modality effectiveness as a paradigm

The task-specific modality effectiveness we observe—sequence representations excel at lncRNA *identity* prediction, while turnover-related features excel at *functional state transition* prediction—has implications beyond our specific dataset. Most prior lncRNA functional prediction frameworks have relied predominantly on sequence-based representations [REF: Patel 2024; Zhou 2024 LncADeep]. While such representations are powerful for identity-level questions (e.g., is this lncRNA tissue-specific? cancer-associated?), they may systematically miss state-transition questions that require dynamic or regulatory information. We propose that future lncRNA AI frameworks should consider modality-conditional architectures—including direct turnover measurement via SLAM-seq, TT-seq, or related metabolic labeling [REF: Herzog 2017; Schwalb 2016]—to fully capture the functional repertoire of non-coding RNA biology.

The current study uses sequence-derived turnover proxies (GC content, log-length), which are imperfect surrogates for direct half-life measurement. Direct measurement of turnover dynamics in cell-sorted human or mouse astrocytes via metabolic labeling is the natural next step, and we anticipate that integrating real turnover measurements will substantially improve F5 model performance, particularly for DAA-specific prediction. Ortholog-mapped mouse SLAM-seq or TT-seq data, where available, will additionally enable cross-species validation of the F5 framework.

### Paragraph 5 — Limitations and future directions

Several limitations of the present study should be acknowledged. First, the MDD component of our integration is constrained by sample size (12 patients pooled in two condition-level matrices in the public release), limiting statistical power for the cross-disorder analysis at the MDD level. Future incorporation of dbGaP-controlled PsychENCODE datasets [REF] is planned to address this. Second, the ALS analysis rests on a single C9-ALS cohort (Gittings et al. 2023 [REF]); integration with additional ALS datasets (Limone et al., Pineda et al. [REF]) will strengthen the ALS arm of the atlas. Third, our F5 framework currently uses RNA-FM as a frozen feature extractor and concatenates modalities at the feature level; future work will implement learned cross-modal fusion (e.g., cross-attention between sequence and turnover modalities) and end-to-end fine-tuning of RNA-FM, both of which require GPU resources beyond the present scope. Fourth, our turnover features are sequence-derived proxies; direct turnover measurement remains the priority for full F5 deployment. Finally, our cross-species validation in mouse models—a critical step for translational interpretation—is deferred to future work, contingent on identifying suitable mouse cell-sorted astrocyte SLAM-seq or TT-seq datasets, or on generating such data in a collaborative wet-lab setting.

### Paragraph 6 — Conclusion

Our work establishes a cross-disorder reference atlas of human cortical astrocyte lncRNAs and identifies LIFR-AS1, ARHGAP5-AS1, RMST, LINC01515, and MEF2C-AS1 as candidate pan-neuroinflammation reactive transition regulators. The two-regime functional structure—DAA-specific markers versus globally-suppressed lncRNAs—provides a framework for systematic mechanistic and therapeutic investigation. The F5 multimodal AI framework empirically validates dynamic-aware feature integration as a paradigm for lncRNA functional prediction, particularly for state-transition tasks where sequence representations are insufficient. We anticipate that this resource will inform mechanistic studies of reactive astrocyte transitions, motivate computational frameworks integrating turnover dynamics with sequence representation in non-coding RNA biology, and ultimately support the development of lncRNA-targeted therapies for neurological disease.

---

## Notes

- Word count: ~1,000 words (within target)
- Tone: humble, evidence-led, honest about limitations
- "To our knowledge" used once with care (Schröder PRDM16-DT addresses single lncRNA, not cross-disorder atlas)
- Self-citations to add: Tani BRIC-seq (lncRNA dynamics methodology), IDI2-AS1 (lncRNA expertise), AI×lncRNA review JB 2026
- The "Limitations" paragraph should not be skipped; reviewers expect it
- "Conclusion" paragraph deliberately avoids hype phrases ("paradigm shift", "revolutionary", etc.)
