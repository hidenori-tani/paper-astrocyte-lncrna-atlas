# Response to Reviewers — BRAINRES-D-26-01221

**Manuscript:** Astrocyte long non-coding RNA atlas across Alzheimer's disease, amyotrophic lateral sclerosis, multiple sclerosis, and major depressive disorder
**Revised title:** A replicated astrocyte long non-coding RNA signature of Alzheimer's disease is inverted in amyotrophic lateral sclerosis
**Author:** Hidenori Tani
**Associate Editor:** Cesar V. Borlongan, Ph.D.

I am grateful to the Associate Editor and to the three reviewers. The comments identified two problems that turned out to be decisive, and acting on them changed the conclusions of the paper rather than only its presentation. Every point is answered individually below.

Two structural consequences should be stated first, because they explain why so much of the manuscript is new.

**The reviewers' statistical objection was correct, and the previous main claim does not survive it.** All three reviewers required donor-level inference. When the analysis is rebuilt that way, the 25-lncRNA "pan-neuroinflammation core" does not hold up as a cross-disorder claim. The reason is the selection effect that Reviewer #3 suspected: the panel was defined by intersecting cell-level statistics computed in the same four cohorts in which its agreement was then reported, so directional consistency was partly built into the selection. Tested out of sample, the old panel is not significant in either of the new independent cohorts (64.0%, P = 0.22 in independent ALS; 45.5%, P = 0.93 in independent MS). The claim is withdrawn.

**The independent cohorts that Reviewers #2 and #3 required produced an unanticipated result, which is now a principal finding.** The signature replicates in independent Alzheimer's disease data but is reproducibly *inverted* in amyotrophic lateral sclerosis, in both the C9orf72 cohort and a newly added cohort that is not restricted to C9orf72 carriers. The paper now reports an independently replicated Alzheimer's disease astrocyte signature that is disorder-specific rather than pan-neuroinflammatory.

No wet-laboratory experiments were performed. Where a reviewer's remedy required them, the alternative that the reviewer also offered was taken, and this is stated explicitly at each point.

---

## Editor's comments

**Editor Point 1:** "Because of the number or seriousness of some of these issues, I urge you to consider whether or not you are able to undertake the necessary changes."

**Response:** All requested changes have been undertaken. The signature is now defined in one cohort, with donors as the unit of inference and with sex, age at death and assay chemistry adjusted for, and every cross-disorder test is out of sample against an empirical null. Two independent validation cohorts have been added. The title, Abstract, Introduction, Methods, Results, Discussion, all five main figures and all supplementary tables have been rewritten. Three specific claims of the previous version are withdrawn and identified as such in the text.

**Editor Point 2:** "Please do not highlight the changes made in the text of your revised manuscript with a different color text, italics, etc."

**Response:** The revised manuscript contains no colour, italic or other change marking. All changes are described in this letter only, and the built file has been checked mechanically to confirm that no run carries a non-default colour and that no italic run was introduced.

**Editor Point 3:** "We ask that you please upload each figure as a separate file... Please submit figures as EPS, PDF, PowerPoint, TIFF, or Word. We prefer not to receive JPEG figure files."

**Response:** The five main figures are uploaded as five separate PDF files. No JPEG file is included in the submission.

**Editor Point 4:** "please include the following accession numbers and identifiers in the method section."

**Response:** The Methods now name every dataset with its repository accession or CELLxGENE dataset identifier, and Supplementary Table 1 lists these together with cell and donor counts and the SHA-256 checksum of each downloaded file. Software is named with versions in the Computational environment section.

---

## Reviewer #1

**Reviewer #1 Point 1:** "The layout of the paper is confusing, mostly due to Section 2.7: F5 multimodal analytical framework... the whole Section 2.7 should be moved to the supplements... Standing at 2 pages or 67 lines of length (208-275), this methodological section is by far the longest but only clutters the rest of the paper."

**Response:** Section 2.7 and all four of its subsections have been moved in their entirety to the Supplementary Information (Supplementary Methods S1). The main-text Methods now contain no F5 methodology, and the Results refer to it in a single sentence identifying it as exploratory and not bearing on the conclusions.

**Reviewer #1 Point 2:** "Was the expression of each of the 4 cohorts adjusted by confounding factors such as sex or age? What about unknown factors that usually come out in large human datasets, such as sequencing batch, among others?... This step, the DEA, should be described in thorough detail and the resulting tables for each cohort should be made available in the supplements."

**Response:** The reviewer is correct that the submitted analysis adjusted for nothing. Differential expression is now computed on donor-level pseudobulk counts under the design sex + age at death + assay chemistry + condition. Assay chemistry is included because the SEA-AD astrocyte data combine two 10x chemistries, which is exactly the kind of technical factor the reviewer raises.

Rather than assert that adjustment does not matter, the same contrast is reported under four designs of increasing adjustment (Fig. 1b; Supplementary Table 2): 1,196 down-regulated lncRNAs with condition alone, 1,122 adding sex, 1,063 adding age, and 1,038 with the full design. Adjustment removes about 13% of the signal and does not abolish it, and the fully adjusted result is used throughout.

The Methods now describe aggregation, low-count filtering, the design formula, the contrast and multiple-testing correction in full. Complete differential-expression tables for every cohort are provided as Supplementary Data (Supplementary_Data_DifferentialExpression.xlsx), one sheet per cohort, 324 to 11,207 rows each.

**Reviewer #1 Point 3:** "How much do results vary if thresholds are changed? For example changing the criteria (FDR < 0.05 and |L2FC| > 0.25?"

**Response:** The entire analysis was repeated across nine combinations of significance threshold (FDR < 0.01, 0.05, 0.10) and effect-size threshold (|log₂ fold-change| > 0, 0.25, 0.50), which vary the signature between 324 and 1,524 members (Fig. 5; Supplementary Table 7). The conclusions are unchanged throughout: the MS discovery cohort remains concordant at 90.8–97.7% (P < 0.0005 in all nine), and both ALS cohorts remain inverted at 26.3–36.3% (P = 1.0 in all nine).

**Reviewer #1 Point 4:** "Supp Table 4, wich genes were provided as background for the gene-ontology analyses?"

**Response:** No background was supplied, so g:Profiler used its default of all annotated human genes. Checking this at the reviewer's prompting showed that it invalidates the result. The analysis was repeated against a matched background consisting of the host genes of all 7,409 lncRNAs tested in the same differential-expression analysis (1,653 genes). Against the default background two terms are significant; **against the matched background no term survives correction** (Supplementary Table 5).

The host genes of antisense and divergent lncRNAs are not a random draw from the genome, so the previous comparison tested the properties of antisense loci rather than the properties of this signature. The enrichment for cell motility, locomotion and cell–cell junction is therefore withdrawn, along with the functional interpretation built on it, and the corresponding figure panel has been removed. Both backgrounds are reported side by side so that the reader can see the difference.

**Reviewer #1 Point 5:** "Can something similar be said of other documented lncRNAs that have been linked to neuro-inflammation? Do MEAT or MALAT1 have any proved links with genes encoding astrocyte-neuron contact?"

**Response:** MEG3 and MALAT1 were tested directly in every cohort (Supplementary Table 11). Neither belongs to this signature: in AD astrocytes MEG3 is unchanged (log₂ fold-change +0.06, FDR = 0.82) and MALAT1 is unchanged (−0.16, FDR = 0.42). NEAT1 was added as a third comparator and is significantly increased rather than decreased (+0.74, FDR = 0.013). This is now reported in the Results, with the observation that the signature is not a restatement of the previously described neuroinflammatory lncRNAs. Because the host-gene enrichment does not survive a matched background (Point 4), no claim is made about links to astrocyte–neuron contact genes for these or any other transcript.

**Reviewer #1 Point 6:** "Figure 3 shows medians but not means, right? I would report the spread instead of the mean because one can see that group 'demented' covers the range of 'normal' people."

**Response:** The reviewer's reading of the data was correct and had consequences beyond presentation. The figure now shows the full donor-level distribution — box, interquartile range, whiskers and every individual donor plotted — with no mean shown (Fig. 2a). Displayed this way the two groups overlap substantially, as the reviewer anticipated.

**Reviewer #1 Point 7:** "Figure 3d. It would be good to show error bars, as it may be that the data also backs the conclusion that Astro_6_SEAAD is upregulated."

**Response:** Adding donor-level dispersion showed that the previous claim was not supported. Tested at the level of donors, the proportion of Astro_6-SEAAD does not differ significantly between dementia and control (mean 6.95% versus 3.92%, median 2.44% versus 1.48%; Mann–Whitney P = 0.12, FDR = 0.47), and no astrocyte supertype differs at FDR < 0.05 (all FDR ≥ 0.47). The claim of disease-associated astrocyte expansion is therefore withdrawn, and Fig. 2a now shows every donor with the corrected P values printed above each pair.

**Reviewer #1 Point 8:** "Lines 525-530: This remark is very subjective, as DEA (Supp Table 2) results show that L2FC's for NCK1-DT could not even be estimated."

**Response:** The reviewer is correct: the log₂ fold-change for NCK1-DT was not estimable in the MDD arm, and the passage drew an interpretive conclusion from it regardless. The passage has been removed. NCK1-DT is not a member of the revised signature, and the MDD arm as a whole is now restricted to description (Reviewer #2 Point 3).

---

## Reviewer #2

**Reviewer #2 Point 1:** "the term 'cortical astrocyte lncRNA atlas' is not fully accurate... the MDD dataset is from amygdala, not cortex... The title, Abstract, and Discussion should either be corrected or the MDD component should be clearly described as non-cortical."

**Response:** The reviewer is correct, and the submitted manuscript was internally inconsistent: its Methods stated that the MDD data are amygdala while the opening sentence of that same section, the title and the Abstract described the study as cortical. The word "cortical" no longer appears in the title or Abstract, and the anatomical origin of every cohort is stated where that cohort is introduced and again wherever its results are reported.

**Reviewer #2 Point 2:** "The authors should add sensitivity analyses stratified by dataset, region, sex, age, and donor-level covariates wherever metadata permit."

**Response:** Sex, age at death and assay chemistry now enter the design directly rather than as a post-hoc stratification, and the effect of each is shown by reporting four nested designs (Fig. 1b; Supplementary Table 2). Results are reported per dataset and per region throughout rather than pooled, and every cohort's own differential-expression table is supplied. Threshold sensitivity is reported separately (Point 3 of Reviewer #1). Region cannot be fully separated from disease in these data, and this is now stated as a limitation rather than left implicit.

**Reviewer #2 Point 3:** "The MDD analysis should be downgraded to exploratory, or the pan-core should be recalculated excluding MDD and then tested secondarily in the pooled MDD dataset."

**Response:** Both remedies have been applied. The signature is defined without any use of the MDD data, and MDD is reported as description only, with the statement that condition-pooled data provide no biological replicates and therefore support no disease–control inference. The descriptive observation is given in one sentence (18 of 23 estimable members lower in MDD) and no inference is drawn from it.

**Reviewer #2 Point 4:** "The authors should either obtain donor-level data for ALS/MDD, use mixed-effect models where possible, or explicitly restrict the core claims to AD/MS with exploratory extension to ALS/MDD."

**Response:** Donor-level analysis is now the primary framework in every cohort where donors are resolvable, including the 13-donor C9orf72 cohort, and donor-level data were obtained for an additional ALS cohort (six ALS and six control donors). Cell-level statistics are retained only where labelled as supporting detail and support no claim. For MDD the pooled release admits no donor-level analysis, so the reviewer's third option applies there and is stated as such.

**Reviewer #2 Point 5:** "The authors should remap all datasets to a common GENCODE release and report how many of the 25 core lncRNAs are detectable, expressed, and testable in each dataset after uniform annotation."

**Response:** Four of the seven cohorts (AD discovery, both ALS cohorts and the independent MS cohort) are drawn from CZ CELLxGENE Discover and carry that platform's uniform GENCODE annotation, so lncRNAs are selected identically in all four by feature type. The two cohorts distributed outside that platform use the HGNC long non-coding locus group, and this difference is now stated rather than assumed away.

The counts the reviewer asks for are given in Supplementary Table 9, for both the replicated core and the full signature, separating the three states the reviewer distinguishes: annotated, expressed and testable. They are informative: of the 32 independently replicated members, 32 are testable in the MS discovery cohort and in both ALS cohorts, but **only 5 are testable in the independent MS cohort**. For the full signature the difference is one of depth rather than of annotation, and the raw testable counts alone would be misleading: 256 members are testable in the MS discovery cohort and 255 of them reach a mean normalised count of 1, whereas of the 276 testable in the independent MS cohort only 119 do. This is why the independent MS test is reported as inconclusive rather than negative.

**Reviewer #2 Point 6:** "Antisense proximity does not prove cis-regulation. The authors should provide lncRNA-host gene co-expression, donor-level correlation, chromatin/eQTL evidence, or at least clearly state that the host-gene analysis is a hypothesis-generating annotation rather than functional proof."

**Response:** The reviewer's caution proved to be more than a framing issue. As described under Reviewer #1 Point 4, once the background is matched to the class of loci being tested, the host-gene enrichment disappears entirely. The functional interpretation is withdrawn, host-gene relationships are now presented solely as positional annotation that may generate hypotheses, and the manuscript states explicitly that antisense proximity is not evidence of cis-regulation and that no claim of regulatory action is made.

**Reviewer #2 Point 7:** "the authors should avoid implying that RMST, LINC01515, LINC02328, and MEF2C-AS1 mark a conserved DAA state across all four disorders unless comparable subtype-level analyses are performed in the other disease cohorts."

**Response:** All such statements have been removed. The two-class partition into "DAA-specific" and "globally-suppressed" transcripts is withdrawn, since it rested on cell-level statistics in one taxonomy. Subtype analysis is now confined to the SEA-AD Alzheimer's disease taxonomy, is described as such, and is used only to separate composition from within-subtype expression (Reviewer #3 Point 7).

**Reviewer #2 Point 8:** "The authors should add independent validation cohorts for at least MS and ALS, or substantially reduce the cross-disorder generalization."

**Response:** Independent cohorts were added for both disorders, and the generalisation was reduced to what they support. For ALS: Takeuchi et al. (2025) *Brain*, primary motor cortex, six ALS and six control donors, not restricted to C9orf72 carriers. For MS: Jäkel et al. (2019) *Nature*, white matter, nine donors.

The outcome is reported as a principal finding. In ALS the signature is inverted in the independent cohort exactly as in the discovery cohort (35.0% concordance against a null of 53.8%; Spearman ρ = −0.15, P = 3 × 10⁻⁶), reproducing the discovery result (31.9%; ρ = −0.25, P = 2 × 10⁻¹⁶). In MS the independent test is inconclusive for the coverage and depth reasons given under Point 5, and this is stated plainly rather than presented as support.

**Reviewer #2 Point 9:** "The authors should remove sex-chromosome dosage-driven transcripts from the core signature before defining the final panel, or present two panels: one raw and one sex-adjusted."

**Response:** Both were done. Chromosomal location was resolved for every member through Ensembl; 19 members are X-linked and none are Y-linked. These were removed before the panel was fixed, giving the primary autosomal panel of 1,019 members, and the unfiltered 1,038-member panel is reported alongside it (Fig. 1c; Supplementary Table 3). Every analysis was run on both panels and they agree throughout — for example, MS discovery concordance is 94.7% and 94.5%, and independent ALS concordance is 34.9% and 35.0%. The inconsistent treatment of TTTY10 and TTTY14 that the reviewer identified no longer arises, because sex-chromosome handling is now applied once, before the panel exists, rather than differently at each stage.

**Reviewer #2 Point 10:** "The authors should treat this section as descriptive only and, if possible, perform proper colocalization or fine-mapped credible-set overlap using full summary statistics."

**Response:** The genetic section is now descriptive only and has been condensed to a single Supplementary Table with three sentences in the Results, as Reviewer #3 also requested. It no longer has a main figure. Formal colocalisation remains impossible with the public GTEx interface, which returns only significant variant–gene pairs rather than full cis-window summary statistics; this is stated, and no genetic claim is made anywhere in the manuscript.

**Reviewer #2 Point 11:** "The authors should not imply near-term biomarker potential without demonstrating detectability and disease specificity in clinically accessible biospecimens."

**Response:** All biomarker language has been removed from the Abstract, Results and Conclusion. The Discussion now states explicitly that the measurements are from post-mortem brain nuclei and that nothing in the study addresses detectability in cerebrospinal fluid, blood, extracellular vesicles or any clinically accessible specimen.

**Reviewer #2 Point 12:** "At minimum, top candidates such as LIFR-AS1, ARHGAP5-AS1, RMST, LINC01515, and MEF2C-AS1 should be validated using independent RNA-seq datasets, RNAscope, qRT-PCR in sorted astrocytes, or iPSC-derived astrocyte perturbation models."

**Response:** The first option the reviewer lists was taken, since no wet-laboratory work was possible for this study. Candidates are validated in independent RNA-sequencing datasets that contributed to no part of the signature's definition. Of the named transcripts, LIFR-AS1 is among the 32 members that replicate in the independent Alzheimer's disease cohort; ARHGAP5-AS1, RMST, LINC01515 and MEF2C-AS1 are not members of the revised signature at donor level and are no longer presented as candidates. The absence of wet-laboratory validation is now stated adjacent to the main claims, in the first paragraph of the Limitations, rather than only at the end.

**Reviewer #2 Point 13:** "The reported cross-validated AUCs of 0.44-0.64 are weak and not central to the study. This section risks distracting from the atlas and should remain strictly supplementary, with no implication that the model provides meaningful predictive biology."

**Response:** The framework is now entirely supplementary, in both its Methods and its results. Every statement implying predictive value has been removed, and the single remaining main-text sentence states that its performance does not support predictive use and that it bears on none of the conclusions.

**Reviewer #2 Point 14:** "the authors should provide a permanent archived release with DOI, exact input file checksums, processed AnnData/pseudobulk matrices where allowed, and executable notebooks or scripts reproducing all figures and tables."

**Response:** This has been done. The repository is public at https://github.com/hidenori-tani/paper-astrocyte-lncrna-atlas under an MIT licence, and a permanently archived release is deposited at Zenodo under https://doi.org/10.5281/zenodo.21824683, a concept identifier that resolves to the most recent archived version. SHA-256 checksums of every downloaded input file are recorded in Supplementary Table 1 and in a machine-readable provenance file deposited with the code, and complete per-gene differential-expression tables are provided for every cohort.

The aggregated count matrices that were supplied to DESeq2 are deposited alongside their sample tables: the discovery cohort (88 donors x 13,866 lncRNAs), the within-subtype analysis in the dominant homeostatic supertype (88 donors x 13,527), the independent Alzheimer's disease replication cohort (6 donor-pair pools x 324, that being the unit at which the source dataset is publicly released), and both independent validation cohorts (amyotrophic lateral sclerosis, 12 donors x 8,360; multiple sclerosis, 9 donors x 1,460). For the remaining cohorts the deposited acquisition scripts document the extraction from the public sources listed in Supplementary Table 1. These matrices are written by the same functions that compute the differential expression rather than re-derived for deposit, and re-running the scripts reproduces the deposited differential-expression tables byte for byte.

The scripts that produce every figure and supplementary table are included with their random seeds, together with the manuscript's own machine checks and the negative controls for those checks.

---

## Reviewer #3

**Reviewer #3 Point 1:** "the ALS arm cannot be interpreted as representative of ALS as a whole because it is restricted to C9orf72 expansion carriers... validating the proposed signature in independent sporadic and genetically diverse ALS cohorts."

**Response:** The reviewer's requirement has been met, and it changed the paper's conclusion. An independent ALS cohort not restricted to C9orf72 carriers has been added (primary motor cortex; six ALS and six control donors), and the genotype restriction of the original cohort is stated in the Abstract, Methods, Results and Discussion, with that cohort named the C9orf72 cohort throughout.

The result is that the signature is inverted in both ALS cohorts, so the inversion is not a property of the C9orf72 genotype. The cross-disorder generalisation the reviewer objected to has been withdrawn and replaced by the finding that the Alzheimer's disease signature does not extend to ALS.

**Reviewer #3 Point 2:** "Donor-level pseudobulk or mixed-effects models should constitute the primary analysis, including for the 13-donor C9orf72-associated ALS/FTD cohort; limited power does not justify substituting cells for biological replicates."

**Response:** Accepted without qualification. Donor-level pseudobulk is now the primary and only inferential analysis in every cohort where donors are resolvable, including the 13-donor C9orf72 cohort. Cell-level statistics are no longer used to support any claim.

**Reviewer #3 Point 3:** "The MDD dataset contains only one pooled matrix per condition and therefore cannot support inferential disease-control statistics."

**Response:** Accepted; see Reviewer #2 Point 3. MDD is now description only.

**Reviewer #3 Point 4:** "the binomial replication test treating correlated, preselected lncRNAs as independent"

**Response:** The binomial test has been removed from the manuscript. Directional agreement is now assessed against an empirical null built by drawing 10,000 size-matched sets from lncRNAs unrelated to the discovery contrast (FDR ≥ 0.5) and measuring their agreement in the cohort being tested. This accounts both for correlation among the selected transcripts and for any global directional bias in that cohort, and it is applied identically to the AD replication and to every cross-disorder test. Under this null the AD replication remains significant (78.0% against a null of 41.2%, P < 0.0001).

**Reviewer #3 Point 5:** "insufficient adjustment for demographic, anatomical and technical covariates"

**Response:** See Reviewer #1 Point 2 and Reviewer #2 Point 2. Sex, age at death and assay chemistry are in the design; region is reported per cohort and its confounding with disease is stated as a limitation.

**Reviewer #3 Point 6:** "inconsistent handling of sex-chromosome transcripts"

**Response:** See Reviewer #2 Point 9. Handling is now applied once, before the panel is defined, and both panels are reported.

**Reviewer #3 Point 7:** "inadequate separation of astrocyte-subtype composition from within-subtype expression changes"

**Response:** These are now separated explicitly and the answer is unambiguous. Subtype composition does not differ between donor groups for any of the six supertypes (all FDR ≥ 0.47; Fig. 2a). Repeating the covariate-adjusted donor-level analysis inside the dominant homeostatic supertype alone recovers 1,011 of 1,012 testable members in the same direction, of which 940 remain significant (Fig. 2b). The signature is therefore a within-subtype expression change, not a redistribution of astrocyte states.

**Reviewer #3 Point 8:** "the title refers broadly to ALS, although the ALS cohort is restricted to C9orf72-associated ALS/FTD... The abstract also presents the 25-lncRNA 'pan-neuroinflammation core' and its replication too definitively... These limitations and the exploratory nature of the findings should be made explicit."

**Response:** The title has been changed to "A replicated astrocyte long non-coding RNA signature of Alzheimer's disease is inverted in amyotrophic lateral sclerosis". The pan-neuroinflammation core claim is withdrawn from the Abstract and the manuscript. The Abstract now names the region of each cohort, states the C9orf72 restriction of the discovery ALS cohort, identifies the MDD arm as exploratory, describes the independent MS test as inconclusive rather than supportive, and closes on disorder specificity rather than a shared programme.

**Reviewer #3 Point 9:** "Figure 2 presents astrocyte process retraction and lncRNA-mediated regulation as an established mechanistic model, although neither morphology nor causality was experimentally assessed... Figure 2c is unnecessary in its current form."

**Response:** The panel has been removed, and so has the rest of that figure: since the enrichment it rested on does not survive a matched background (Reviewer #1 Point 4), the mechanistic model has no support and is withdrawn entirely rather than softened. No figure in the revised manuscript depicts a mechanism.

**Reviewer #3 Point 10:** "Figure 4 and Supplementary Table S7 could be condensed, since the GWAS/eQTL analysis is descriptive, shows no significant enrichment and provides no colocalization evidence."

**Response:** Condensed as requested. The genetic analysis no longer has a main figure and is reduced to one supplementary table and three sentences in the Results, described as descriptive annotation supporting no claim.

**Reviewer #3 Point 11:** "some should be revised to prioritize donor-level results over pseudoreplicated cell-level statistics."

**Response:** Every panel of all five main figures now displays donor-level results. No cell-level statistic appears in any main figure.

**Reviewer #3 Point 12:** "Only minor language editing would be required to reduce repetition and moderate several overly definitive statements."

**Response:** The manuscript has been rewritten rather than edited, which removed the repetition. Definitive statements have been moderated throughout, and the text was swept mechanically for overclaiming verbs (demonstrate, prove, establish, confirm) and for biomarker and mechanistic language before submission.
