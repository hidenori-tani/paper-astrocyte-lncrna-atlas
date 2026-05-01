# Manuscript v2 — Discussion (Stage 1 polish)

**Status**: Draft v2.0 (Stage 1 Claude polish, 2026-05-02)
**Word count**: ~970 words (target ~1,000)

---

## Discussion

### Paragraph 1 — Summary of advance

We present a cross-disorder reference atlas of human cortical astrocyte long non-coding RNAs (lncRNAs), spanning Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder. By integrating snRNA-seq from 97,692 astrocytes across 136 donors, we identify a pan-neuroinflammation core panel of 30 lncRNAs concordantly dysregulated across disorders. Two functional regimes emerge from the data: a *disease-associated astrocyte (DAA)–specific class* of reactive transition markers, and a *globally-suppressed class* reflecting pan-disease astrocyte stress. Gene-set analysis indicates that pan-neuroinflammation lncRNAs preferentially partner with astrocyte–neuron contact and motility regulators, providing a unifying interpretation of their loss in disease cortex. Within a multimodal AI framework, we show that distinct biological regimes are best captured by different feature modalities—a finding with implications for systematic lncRNA functional prediction beyond reactive astrocyte biology.

### Paragraph 2 — Two molecular regimes: identity versus state transitions

Our partition of the pan-NI core into DAA-specific and globally-suppressed classes adds interpretive structure to the systems-level lncRNA dysregulation observed in neurological disease. The DAA-specific class includes RMST—a previously characterized neural lncRNA implicated in midbrain development [Ng 2013 Mol Cell, PMID:23932716], whose roles across cancer and disease have been comprehensively reviewed [Tani 2025 J Biochem, PMID:39673327]—and MEF2C-AS1, the antisense partner of MEF2C, a transcription factor strongly implicated in major depressive disorder by GWAS [Levey 2021 Nat Neurosci, PMID:34045744]. This pattern suggests a coherent functional logic in which DAA-specific lncRNAs partner with regulators of neuronal fate or psychiatric genetic risk. The globally-suppressed class is anchored by LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose downstream JAK–STAT3 signaling is a master regulator of reactive astrocyte transitions [Anderson 2016 Nature, PMID:27027288; Liddelow 2017 Nature, PMID:28099414]. Why LIFR-AS1 is broadly suppressed across reactive astrocytes—rather than selectively in DAA—remains an open question, but is consistent with a model in which the LIFR-AS1 / LIFR axis is broadly remodeled across reactive states, while RMST and MEF2C-AS1 specifically mark the DAA transition. This division motivates future mechanistic work, particularly knockdown experiments in iPSC-derived astrocyte models.

### Paragraph 3 — Antisense–host gene partnerships and the case for turnover

A striking feature of the pan-NI core panel is the dominance of antisense and divergent transcripts: 14 of the 15 strongest pan-NI core down-regulated lncRNAs originate from antisense or divergent loci of nearby protein-coding genes. This locus structure constrains the candidate mechanisms: antisense and divergent lncRNAs may regulate sense gene expression at the transcriptional level (via chromatin or transcription factor recruitment) [Engreitz 2016 Nature, PMID:27783602] or post-transcriptionally (via sense–antisense interactions or competition for shared regulatory factors) [Faghihi 2008 Nat Med, PMID:18587408; Tani 2025 Biology, PMID:40282307]. The sense partners encode predominantly cell motility, locomotion, and intercellular junction regulators (g:Profiler enrichment, Result 2). Together, these observations suggest that **loss of pan-NI antisense and divergent lncRNAs in reactive astrocytes contributes to dysregulation of the homeostatic neuronal-contact machinery**—an interpretation consistent with the morphological process retraction widely observed in reactive astrocytes [Sofroniew 2009 Trends Neurosci, PMID:19782411; Escartin 2021 Nat Neurosci, PMID:33589835].

This locus structure also motivates the integration of turnover-related features into the F5 multimodal framework. Antisense and divergent lncRNAs frequently exhibit RNA stability that is coupled to their sense-gene partner—through shared regulatory factors, RNA-binding proteins, or chromatin context—so turnover dynamics may carry predictive signal that is orthogonal to primary sequence. Genome-wide measurement of mammalian lncRNA stability via metabolic labeling (BRIC-seq) has previously revealed hundreds of short-lived noncoding transcripts with regulatory potential [Tani 2012 Genome Res, PMID:22369889; Tani 2017 Drug Discov Ther, PMID:28190799], establishing a precedent for treating turnover as a functionally informative feature. Our observation that simple turnover proxies (GC content and length) achieved AUC = 0.64 for distinguishing DAA-specific from globally-suppressed lncRNAs—while RNA-FM sequence embeddings achieved only AUC = 0.44 on the same task—supports this interpretation: turnover-coupled features capture state-transition information that primary sequence alone does not.

### Paragraph 4 — Task-specific modality effectiveness and a useful negative result

The task-specific modality effectiveness we observe—sequence representations excel at lncRNA *identity* prediction, whereas turnover-related features excel at *functional state transition* prediction—has implications beyond our specific dataset. Most prior lncRNA functional prediction frameworks rely predominantly on sequence-based representations [Patel 2026 Front Bioinform, PMID:41884707; Zhou 2026 Bioinformatics, PMID:41923359]. Such representations are powerful for identity-level questions (e.g., whether a given lncRNA is tissue-specific or cancer-associated), yet may systematically miss state-transition questions that require dynamic or regulatory information. We therefore advocate that future lncRNA AI frameworks consider modality-conditional architectures, ideally informed by direct turnover measurement via SLAM-seq, TT-seq, or related metabolic labeling [Herzog 2017 Nat Methods, PMID:28945705; Schwalb 2016 Science, PMID:27257258; reviewed in Tani 2025 Anal Sci, PMID:39699752].

A useful negative result emerged from our cross-modal attention experiments. Despite endowing the F5 architecture with substantially greater representational capacity—including selectively unfrozen RNA-FM transformer layers and a learned attention-based fusion module—end-to-end fine-tuning yielded AUC = 0.479, well below the simple feature-concatenation baseline (AUC = 0.598). Fold-level AUC ranged from 0.408 to 0.620, consistent with overfitting on the n = 500 training set [Mosbach 2021 ICLR, arXiv:2006.04884]. This reinforces a practical recommendation: **at the scale of single-disease lncRNA atlases (hundreds of labeled examples per class), simple multimodal approaches with classical machine learning are preferable to fine-tuned deep architectures**. The benefits of learned cross-modal fusion likely require training corpora at least an order of magnitude larger, achievable in principle through systematic integration of multiple atlas-scale studies or weakly-supervised pretraining on large-scale lncRNA expression compendia.

### Paragraph 5 — Limitations

Several limitations of the present study should be acknowledged. First, the MDD component is constrained by sample size (12 patients pooled into two condition-level matrices in the public release), which limits statistical power at the MDD level; incorporation of dbGaP-controlled PsychENCODE datasets is planned. Second, the ALS analysis rests on a single C9-ALS cohort [Gittings 2023 Acta Neuropathol, PMID:37466726], so integration with additional ALS datasets (e.g., Limone 2024 Nat Aging, PMID:38907103) will strengthen the ALS arm of the atlas. Third, the deep fine-tuning variant of F5 did not improve on the simple-concatenation baseline at n = 500, so learned cross-modal fusion remains a target for larger training corpora. Fourth, the turnover features used here are sequence-derived proxies; direct turnover measurement via SLAM-seq or TT-seq in cell-sorted astrocytes is the priority for full F5 deployment. Finally, cross-species validation in mouse models—a critical step for translational interpretation—is deferred to future work, contingent on identifying suitable mouse cell-sorted astrocyte SLAM-seq or TT-seq data, or generating such data in a collaborative wet-lab setting.

### Paragraph 6 — Conclusion

We establish a cross-disorder reference atlas of human cortical astrocyte lncRNAs and identify LIFR-AS1, ARHGAP5-AS1, RMST, LINC01515, and MEF2C-AS1 as candidate pan-neuroinflammation reactive transition regulators. The two-regime functional structure—DAA-specific markers versus globally-suppressed lncRNAs—provides a framework for mechanistic and therapeutic investigation. Within the F5 multimodal AI framework, distinct biological regimes are best captured by different feature modalities, with turnover-related features carrying particular signal for state-transition prediction. This resource is intended to inform mechanistic studies of reactive astrocyte transitions and to encourage computational frameworks that integrate turnover dynamics with sequence representation in non-coding RNA biology.

---

## Stage 1 Editorial review notes

### Issues fixed
1. **"to our knowledge, the first..."**: removed "first" claim; opened with neutral "We present..."
2. **"30+ lncRNAs"**: replaced with concrete "30 lncRNAs"
3. **"Functional analysis reveals"** (¶1): replaced with "Gene-set analysis indicates"
4. **"as a paradigm" (¶4 and ¶6)**: removed both instances. Substituted "modality-conditional architectures" / "different feature modalities"
5. **"particularly informative negative result"**: changed to "A useful negative result emerged" — more confident, less defensive
6. **"empirically validates dynamic-aware feature integration as a paradigm"**: removed; replaced with "distinct biological regimes are best captured by different feature modalities"
7. **"ultimately support the development of lncRNA-targeted therapies"**: removed over-claim; replaced with "intended to inform mechanistic studies... and to encourage computational frameworks"
8. **Long sentences**: ¶2 and ¶3 split for readability
9. **"Strikingly, the host genes encode"**: removed "Strikingly," (mild hype); replaced with "The sense partners encode"
10. **Several "particularly" words removed** for less hedging tone
11. **"may carry predictive signal that is orthogonal"** kept: technically informative, not hype

### Issues NOT fixed (intentional)
- "well below the simple feature-concatenation baseline" kept — accurate and necessary
- "useful negative result" kept — positive framing of the M6 finding
- "iPSC-derived astrocyte models" mention kept — points to next mechanistic work
- "wet-lab setting" mention kept — explicit acknowledgment of collaboration need
- Self-citations [Tani 2025 J Biochem RMST] etc. kept where placed — directly relevant

### Tone audit summary
- ✅ "first" → removed
- ✅ "paradigm" → removed (both instances)
- ✅ "groundbreaking", "revolutionary", "novel insights" → none present
- ✅ "to our knowledge" → removed (was hedging)
- ✅ Limitation paragraph kept and visible

### Stage 2 reviewer (Gemini) recommended focus
- Independent check: is "30 lncRNAs" the right count given strict vs relaxed concordance criteria?
- Probe whether ¶4 conclusions over-generalize from n=500
- Consider whether "useful negative result" framing is too informal for Nat Comm
