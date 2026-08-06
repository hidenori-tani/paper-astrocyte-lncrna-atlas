# Results

## Donor-level, covariate-adjusted differential expression in Alzheimer's disease astrocytes

Publicly available human single-nucleus RNA sequencing was analysed from four disorders, each with its own anatomical origin: Alzheimer's disease (AD; SEA-AD middle temporal gyrus, 70,009 astrocyte nuclei from 88 donors, 42 with dementia and 46 cognitively normal), C9orf72-associated amyotrophic lateral sclerosis and ALS/frontotemporal dementia (ALS; frontal cortex, 13 donors), multiple sclerosis (MS; cortex and white matter), and major depressive disorder (MDD; amygdala). The MDD arm is amygdalar rather than cortical, and the public MDD release pools nuclei by condition rather than by individual; the MDD data therefore cannot support disease–control inference at the level of individuals and are reported here as exploratory description only (see below). Dataset provenance, including the CELLxGENE dataset identifiers and SHA-256 checksums of every downloaded file, is given in Supplementary Table 1.

Nuclei drawn from the same donor are not independent observations. All inference reported here therefore treats the donor as the unit of replication: counts were aggregated per donor and analysed with DESeq2, and cell-level statistics are reported only where explicitly labelled as supporting detail. The differential-expression design also adjusts for donor sex, age at death and assay chemistry, the last of which is a technical covariate because the SEA-AD astrocyte data combine two 10x chemistries.

Covariate adjustment reduced but did not remove the signal. Testing 7,409 lncRNAs, an unadjusted donor-level design returned 1,196 down-regulated lncRNAs at FDR < 0.05; adding sex returned 1,122, adding age returned 1,063, and the full design adjusting for sex, age and assay chemistry returned 1,038 (Supplementary Table 2). The full-adjusted result is used throughout.

Following the reviewers' request that sex-chromosome transcripts be resolved before the panel is fixed, every member was assigned a chromosome from Ensembl. Nineteen members are X-linked and none are Y-linked. These 19 were removed before the panel was defined, giving a primary signature of **1,019 autosomal down-regulated lncRNAs** (Panel B). The unfiltered 1,038-member panel (Panel A) is reported alongside it in Supplementary Table 3; every result below was computed for both panels and the two agree throughout, so only Panel B is described in the text.

## The signature reflects expression change within astrocyte subtypes, not a shift in subtype composition

A change in the proportions of astrocyte subtypes can produce apparent expression differences without any transcript changing within a cell. These two possibilities were separated directly.

Astrocyte subtype composition did not differ between groups. Using the SEA-AD taxonomy and donor-level proportions, none of the six astrocyte supertypes differed significantly between donors with and without dementia (Mann–Whitney, all FDR ≥ 0.47; Figure 2a; Supplementary Table 4). This includes the disease-associated supertype Astro_6-SEAAD, whose proportion was higher on average in dementia donors (mean 6.95% versus 3.92%) but whose donor-level distributions overlap substantially (median 2.44% versus 1.48%; P = 0.12, FDR = 0.47). An expansion of this subtype is therefore not supported at the level of individuals in this cohort, and the corresponding claim made in the previous version of this manuscript is withdrawn.

The expression change, by contrast, is present within a single subtype. Repeating the covariate-adjusted donor-level analysis using only Astro_2 nuclei — the dominant homeostatic supertype, comprising 63% of astrocytes — recovered the signature almost completely: of 1,012 signature members testable within Astro_2, **1,011 (99.9%) remained down-regulated in the same direction**, and 940 remained significant at FDR < 0.05 in this restricted analysis alone (Figure 2b). The signature therefore reflects a within-subtype expression change rather than a redistribution of astrocyte states.

## Independent replication in a second Alzheimer's disease cohort

The signature was tested in an independent AD cohort that contributed to no part of its definition: entorhinal-cortex single-nucleus RNA sequencing from six AD and six control individuals, released as three condition-matched pooled batches.

Because the members of the signature are co-regulated rather than independent, and because they were pre-selected on the discovery contrast, a binomial test against 0.5 is not an appropriate null. The test used here instead builds an empirical null by repeatedly drawing size-matched sets from lncRNAs that were unrelated to the discovery contrast (FDR ≥ 0.5 in AD) and measuring their directional agreement in the replication cohort. This accounts for both the correlation among selected transcripts and any global directional bias of the replication dataset.

Forty-one signature members were testable in this cohort. **Thirty-two of the 41 (78.0%) were down-regulated in the same direction**, against an empirical null of 41.2% for size-matched unrelated lncRNAs (resampling P < 0.0001; Figure 3). The AD signature therefore replicates in an independent cohort and cortical region. Coverage is the principal limitation of this test: this older, shallower dataset could test only 41 of the 1,019 members.

## Host-gene annotation does not survive a matched background

Many members of the signature are antisense or divergent transcripts, which invites the inference that they act on their neighbouring protein-coding genes. This inference was tested rather than assumed.

The host genes of the independently replicated members were submitted to over-representation analysis. Against the default background of all annotated human genes — the background used in the previous version of this manuscript — two terms reached significance. Against a matched background consisting of the host genes of all 7,409 lncRNAs tested in the same differential-expression analysis (1,653 host genes), **no term survived multiple-testing correction** (Supplementary Table 5).

The enrichment for cell motility, locomotion and cell–cell junction terms reported previously was therefore an artefact of an inappropriate background: the host genes of antisense and divergent lncRNAs are not a random draw from the genome, and comparing them to the whole genome tests the properties of antisense loci rather than the properties of this signature. The functional interpretation built on that enrichment is withdrawn, and host-gene relationships are now reported only as positional annotation that may generate hypotheses (Supplementary Table 6). Antisense proximity is not evidence of cis-regulation, and no claim of regulatory action on host genes is made.

## Testing the signature outside Alzheimer's disease

The signature was then tested in the other disorders, in every case out of sample, using the same resampling null.

**Multiple sclerosis.** In the MS discovery cohort the signature was strongly concordant: 94.5% of testable members were down-regulated in the same direction against a null of 55.2% (resampling P < 0.0001; effect-size correlation with the AD estimates Spearman ρ = +0.29, P = 2 × 10⁻⁶; Figure 4a). In an independent MS cohort, however, the test was **inconclusive rather than negative**: 63.8% concordance against a null of 62.5% (P = 0.36). The reason is sequencing depth rather than disagreement, and it is not captured by the number of members present. Comparable numbers are present in the two cohorts — 256 of the 1,019 in the discovery data and 276 in the independent data — but they are not comparably measured: 255 of the 256 reach a mean normalised count of 1 in the discovery cohort, against 119 of the 276 here, and the median count of the signature falls from 18.9 to 0.80. That cohort was generated to study oligodendrocyte heterogeneity rather than astrocytes, and yielded only 1,242 astrocytes across nine donors; of the 32 independently replicated members, five were testable in it at all. This cohort also samples white matter rather than cortex. No conclusion about MS should be drawn from it in either direction; an adequately powered independent MS astrocyte cohort remains needed.

**Amyotrophic lateral sclerosis.** In ALS the result was directionally opposite, and it reproduced. In the C9orf72 discovery cohort only 31.9% of members were down-regulated, against a null of 50.6%, with the effect sizes anti-correlated with the AD estimates (ρ = −0.25, P = 2 × 10⁻¹⁶). In an independent ALS cohort — primary motor cortex, six ALS and six control donors, not restricted to C9orf72 carriers — the same inversion was observed: 35.0% concordance against a null of 53.8%, ρ = −0.15, P = 3 × 10⁻⁶ (Figure 4b, c). Transcripts down-regulated in AD astrocytes therefore tend to be up-regulated in ALS astrocytes, in two cohorts that differ in cortical region, genotype and laboratory of origin.

## The inversion is not explained by normalisation or detection

Three controls were applied to the ALS inversion.

First, a global normalisation shift would move all transcripts in the same direction, and so would displace the AD-down and the AD-up sets identically. It does not. Taking every lncRNA significantly changed in Alzheimer's disease — 1,038 down and 490 up — the two sets move oppositely in both ALS cohorts, with the down set 26.0 and 31.1 percentage points less likely to be down-regulated than the up set (Figure 4b). In the concordant MS discovery cohort the same contrast has the opposite sign (+83.1 points), and in the uninformative independent MS cohort it is far smaller (+7.9 points), as expected if that cohort carries little signal.

Second, the effect is not a function of expression level: within each ALS cohort the correlation between mean expression and fold-change is negligible (Spearman ρ = +0.07 and +0.03).

Third, the result does not depend on the thresholds used to define the signature. Across nine combinations of significance threshold (FDR < 0.01, 0.05, 0.10) and effect-size threshold (|log₂ fold-change| > 0, 0.25, 0.50), giving signatures of 324 to 1,524 members, the MS discovery cohort remained concordant at 90.8–97.7% (P < 0.0005 throughout) and both ALS cohorts remained inverted at 26.3–36.3% (P = 1.0 throughout; Supplementary Table 7).

## Exploratory analyses

**Major depressive disorder.** Because the public MDD release provides one pooled matrix per condition, no donor-level test is possible. Descriptively, 18 of the 23 independently replicated members with an estimable value in that dataset were lower in MDD; this is reported for completeness and supports no inference.

**Previously characterised neuroinflammatory lncRNAs.** Two lncRNAs commonly discussed in neuroinflammation were examined directly. Neither is part of this signature: MEG3 was unchanged in AD astrocytes (log₂ fold-change +0.06, FDR = 0.82) and MALAT1 was likewise unchanged (−0.16, FDR = 0.42). NEAT1 was significantly increased rather than decreased (+0.74, FDR = 0.013). The signature described here is therefore not a restatement of the previously reported neuroinflammatory lncRNAs.

**Genetic annotation.** Positional overlap with disorder GWAS loci and brain cis-eQTL annotation are reported as descriptive annotation only in Supplementary Table 8. The panel is not enriched for GWAS risk loci, formal colocalisation was not performed, and no genetic claim is made.

**Multimodal classification.** An exploratory analysis combining sequence, structure and turnover-proxy features is reported in Supplementary Note S1. Its cross-validated performance (AUC 0.44–0.64) does not support predictive use, and it bears on none of the conclusions above.
