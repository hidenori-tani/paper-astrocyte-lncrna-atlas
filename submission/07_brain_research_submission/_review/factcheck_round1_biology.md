# Fact-check ROUND 1 — Biological accuracy vs cited literature

**Manuscript**: `manuscript/v7_genetic_anchor/` (branch `v7-genetic-anchor`)
**Scope**: biological/literature accuracy of disease-association claims, DAA framework, mechanistic
antisense statements, GWAS/eQTL biology, citation-claim matching.
**Method**: read all manuscript sections; fetched PubMed abstracts (NCBI E-utilities GET) for the
load-bearing citations. All 55 refs already confirmed to *exist* in `reference_verification.md`; this
review checks whether each reference *supports the claim attached to it*.
**Date**: 2026-06-23

---

## VERDICT

Biological claims are **largely sound** but have **6 issues** (1 must-fix, 3 should-fix, 2 nice-to-have).
The science is defensible and the causal/correlational hedging in Results and Discussion is generally
careful. The problems are concentrated in **citation-claim attribution**: two strong mechanistic/GWAS
statements are pinned to references whose content does not establish them, even though the underlying
biology is correct and better citations exist.

---

## MUST-FIX

### M1. LIFR / JAK–STAT3 reactive-astrogliosis claim is attributed to a reference that does not support it
- **Manuscript** (Results §"Two molecular regimes"; echoed in Discussion): *"The globally-suppressed
  class is anchored by LIFR-AS1, the antisense partner of leukemia inhibitory factor receptor, whose
  downstream JAK–STAT3 signaling drives reactive astrocyte transitions [38]."*
- **Problem**: Ref [38] is **Anderson et al. 2016, Nature 532:195–200, "Astrocyte scar formation aids
  central nervous system axon regeneration"** (PMID 27027288). Its abstract is about scar-forming
  astrocytes and axon regrowth after spinal cord injury; it does **not** mention LIFR, JAK, or STAT3,
  and does not establish that "JAK–STAT3 signaling driven by LIFR drives reactive astrocyte transitions."
  The mechanistic statement (LIF/LIFR → JAK–STAT3 as a canonical reactive-astrogliosis pathway) is
  biologically correct and well established, but it is mis-cited here.
- **Severity**: **must-fix** (citation-claim mismatch on a named-mechanism, named-pathway statement —
  a reviewer who pulls [38] will see the disconnect immediately).
- **Suggested correction**: Add/replace with a citation that actually documents JAK–STAT3 in reactive
  astrogliosis (e.g., a STAT3 conditional-knockout astrogliosis paper such as Herrmann 2008 /
  Wanner 2013, or a LIF→gp130→JAK/STAT astrocyte review). Keep [38] only if the sentence is reworded to
  the claim Anderson 2016 actually makes (astrocyte scar borders aiding axon regeneration — which the
  Discussion already does correctly at "[2, 38] ... formation of glial scar borders"). Note the
  Discussion version is fine; it is the **Results** sentence "whose downstream JAK–STAT3 signaling drives
  reactive astrocyte transitions [38]" that overreaches the cited source.

---

## SHOULD-FIX

### S1. "MEF2C ... strongly implicated in major depressive disorder by GWAS [37]" — wrong/insufficient reference
- **Manuscript** (Results and Discussion, twice): *"MEF2C-AS1, the antisense partner of MEF2C, a
  transcription factor strongly implicated in major depressive disorder by GWAS [37]."* and Discussion:
  *"MEF2C-AS1 likewise links the DAA program to a well-validated psychiatric GWAS locus [37]."*
- **Problem**: Ref [37] is **Levey et al. 2021, Nat Neurosci 24:954–963** (PMID 34045744), the MVP
  bi-ancestral depression GWAS. Its abstract highlights NEGR1, DRD2, and TRAF3 — it does **not name
  MEF2C**. So the specific claim "MEF2C strongly implicated in MDD by GWAS" is not established by the
  cited paper's headline findings. (MEF2C *is* genuinely a depression GWAS locus — the TMEM161B–MEF2C
  locus, lead SNP rs10514299, e.g. PGC/Wray 2018 and Muench 2018 PMID 30006604 — so the biology is
  correct, but the attribution to [37] is shaky and a reviewer may not find MEF2C among Levey 2021's
  reported genes.)
- **Severity**: **should-fix** (the claim is true; the citation is weak/unverifiable from the source).
- **Suggested correction**: Either cite a depression GWAS that explicitly reports the TMEM161B–MEF2C
  locus (PGC MDD / Wray 2018, or Howard 2019 [53] if MEF2C appears there), or soften to "implicated in
  depression-associated loci" with the MDD GWAS catalog source already used for the intersection [53].
  Best: confirm MEF2C is within the manuscript's own curated MDD locus set and cite [53].

### S2. MEF2C as an "established AD and MDD cross-disorder risk gene" — AD side under-cited
- **Manuscript** (Results §genetic, Discussion): *"MEF2C ... an established cross-disorder (AD and MDD)
  risk gene."* / *"an established AD and MDD cross-disorder risk gene."*
- **Problem**: MEF2C is indeed a bona fide **AD GWAS gene** (Lambert 2013 IGAP, PMID 24162737, named
  MEF2C among 11 new loci; reaffirmed by Bellenguez 2022 [50]). The manuscript states this strongly but
  does not attach the canonical AD-GWAS citation to the MEF2C-as-AD-risk-gene statement at the point of
  the claim. The AD assertion rests implicitly on the GWAS-catalog intersection [50], which is
  acceptable, but the strong wording "established ... risk gene" benefits from a direct citation.
- **Severity**: **should-fix** (biology correct; supporting citation should be explicit so the
  "established" qualifier is defensible).
- **Suggested correction**: Cite Bellenguez 2022 [50] (and/or Lambert 2013 if added) directly where
  MEF2C is called an established AD risk gene.

### S3. Sox-10 enrichment framed via peripheral-glia / oligodendrocyte references in an astrocyte paper
- **Manuscript** (Results §functional enrichment; Fig 2 legend): *"Transcription factor binding analysis
  identified Sox-10 motif enrichment (P = 3.2 × 10⁻²), consistent with established roles of Sox-10 in
  glial fate specification and reprogramming [33, 34]."*
- **Problem**: Refs [33] Britsch 2001 (PMID 11156606, Sox10 in **peripheral** glial development) and
  [34] Stolt 2002 (PMID 11799060, Sox10 in **myelin-forming oligodendrocytes**, explicitly noting Sox10
  is "restricted in the CNS to myelin-forming oligodendroglia"). Neither is about **astrocytes**. The
  motif enrichment is a TRANSFAC/g:Profiler result on host genes, so the finding stands, but the
  supporting citations describe Sox10 in Schwann cells/oligodendrocytes — not astrocyte fate. A
  neuro/glia reviewer will note that Sox10 is canonically an oligodendrocyte-lineage (not astrocyte)
  factor, which slightly undercuts the "consistent with ... glial fate" framing in an astrocyte-centric
  paper.
- **Severity**: **should-fix** (the citations are real and topically about Sox10/glia, but the leap to
  astrocyte relevance is not supported by [33,34]; risk of reviewer pushback on biological coherence).
- **Suggested correction**: Either (a) explicitly acknowledge that Sox10 is an oligodendrocyte-lineage
  factor and present the motif enrichment as a hypothesis-generating observation (possible
  lineage/reprogramming signal) rather than "consistent with established roles," or (b) temper to "a
  glial-lineage transcription factor" and avoid implying an astrocyte-specific Sox10 role. Consider
  flagging that motif enrichment ≠ active TF in astrocytes.

---

## NICE-TO-HAVE

### N1. Abstract abbreviates the DAA-specific / globally-suppressed class membership inconsistently with Results
- **Abstract**: DAA class = "(RMST, LINC01515, MEF2C-AS1)"; globally-suppressed = "(LIFR-AS1,
  ARHGAP5-AS1)".
- **Results/Fig 3**: DAA class = "RMST, LINC01515, LINC02328, MEF2C-AS1, ZFHX4-AS1, UFL1-AS1";
  globally-suppressed = "LIFR-AS1, ARHGAP5-AS1, PTPRG-AS1, RAP2C-AS1".
- **Problem**: Not a biological error — the abstract gives a representative subset. But ZFHX4-AS1 is
  assigned to the **DAA-specific class** in Results/Fig 3, while in the genetic section ZFHX4-AS1 is one
  of the five GWAS-overlap members (MDD). That is internally consistent (a DAA marker can also sit in a
  risk locus), but readers tracking the class lists across sections may be momentarily confused by the
  abbreviation. Severity: **nice-to-have** — consider "(including RMST, LINC01515, MEF2C-AS1)" in the
  abstract to signal the list is partial.

### N2. Habib 2020 DAA provenance (mouse-first) — wording is defensible but worth a guard
- **Manuscript**: introduces DAA as "a conserved reactive subtype expanding across neurodegenerative
  disorders [7, 8]" and "independently confirming previous reports of DAA expansion in AD pathology [7]."
- **Check**: Ref [7] Habib 2020 (PMID 32341542) identified DAA in an **AD mouse model**, then found
  "similar astrocytes ... in aged wild-type mice and in aging human brains." The manuscript's use is
  **correct** (DAA expansion in AD; the human-brain link is in Habib's own abstract), and the Astro_6-SEAAD
  human supertype [19] is the human anchor. The DAA framework and SEA-AD Astro_6 usage are **not
  misappropriated**. One guard: Habib's primary DAA discovery is mouse; "previous reports of DAA
  expansion in AD pathology [7]" is true but mixes the mouse-model origin with the human SEA-AD finding.
  Severity: **nice-to-have** — optionally note DAA was first defined in mouse and that Astro_6-SEAAD is
  the human transcriptomic counterpart (the Discussion already says the DAA-specific class was
  "operationally defined within the SEA-AD AD cohort," which covers this).

---

## Claims checked and found SOUND (no action)

- **RMST–SOX2 / neurogenesis** [35] Ng 2013 (PMID 23932716): manuscript says RMST "interacts with SOX2
  to regulate neurogenesis" / "SOX2-mediated neural cell fate regulation in midbrain development." Ng 2013
  abstract confirms RMST physically interacts with SOX2 and is required for SOX2 binding to neurogenic
  TF promoters. **Accurate.** (Minor: Ng 2013 is general neurogenesis/neural stem cell fate, not
  specifically "midbrain" — the "midbrain development" descriptor is softer in the source; the RMST
  review [36] Tani 2025 covers broader roles. Not a problem, but "midbrain" is a slight specificity the
  primary source does not emphasize.)
- **RMST review** [36] Tani 2025 (PMID 39673327): "roles across cancer and disease comprehensively
  reviewed" — accurate; review covers neurogenesis, cancer (tumour suppressor), neurological/CV/
  Hirschsprung disease. **Accurate.**
- **PRDM16-DT in AD astrocytes** [11] Schröder 2024 (PMID 39207536): manuscript says "PRDM16-DT in
  AD-associated astrocyte function." Abstract confirms PRDM16-DT is astrocyte-enriched, downregulated in
  AD, regulates astrocyte homeostasis via REST/PRC2. **Accurate.**
- **NEAT1 in astrocyte reactivity/memory deficits (preprint)** [12] Irwin 2023 bioRxiv: correctly
  flagged as a preprint in the text. **Accurate framing.**
- **AK018453 in EAE astrocyte regulation** [13] Zhang 2022 (PMID 35778934): abstract confirms IL-17-induced
  AK018453 regulates astrocytosis/EAE via TRAP1/Smad. **Accurate.**
- **BACE1-AS / antisense post-transcriptional regulation in AD** [43] Faghihi 2008 (PMID 18587408):
  cited for sense–antisense post-transcriptional regulation — abstract confirms BACE1-AS regulates BACE1
  mRNA stability. **Accurate.**
- **Local cis regulation by lncRNA loci** [42] Engreitz 2016 (PMID 27783602): cited for transcriptional
  regulation of neighbouring genes by lncRNA loci. Abstract supports cis effects of lncRNA loci (with the
  nuance that effects often do not require the transcript itself — the manuscript's hedged "may regulate
  ... at the transcriptional level" is consistent and appropriately cautious). **Accurate.**
- **SLiTs / BRIC-seq turnover** [10] Tani 2017 (PMID 28190799), [46] Tani 2012 (PMID 22369889): cited for
  short-lived noncoding transcripts and genome-wide stability. Abstracts confirm. **Accurate.**
- **ALS additional-cohort citation** [16] Limone 2024 (PMID 38907103): cited as a future-expansion ALS
  dataset; abstract confirms it is a single-nucleus ALS cortex study. **Accurate.**
- **GWAS/eQTL interpretation language**: the manuscript is **commendably careful** — it explicitly states
  the panel is NOT globally enriched for GWAS loci (permutation P 0.79/1.0/1.0/0.30), claims NO
  colocalization (PP4 < 0.05), distinguishes host-gene vs lncRNA-level eQTL (esp. the explicit MEF2C-AS1
  caveat that the eQTL is at the host gene MEF2C, not the lncRNA), and frames overlaps as "genetic
  context" not "germline risk." eQTL/colocalization caveats are biologically correct (an eQTL shows
  genetic regulation of expression; colocalization is required to argue shared causal variant — both
  correctly stated). **No overreach.**
- **Antisense "loss of contact/motility" mechanism**: consistently hedged ("plausibly contributes,"
  "suggesting," "testable regulatory hypothesis," "candidate molecular mechanism"). Correlation-vs-
  causation language is appropriate; the g:Profiler enrichment is descriptive and the functional leap is
  explicitly framed as a hypothesis. **Defensible.**

---

## Missing-citation note (minor)
- The canonical **STAT3/JAK reactive-astrogliosis** literature (Herrmann 2008; Wanner 2013; Anderson/
  Sofroniew reviews) is the obvious seminal support for the LIFR→JAK–STAT3 sentence in M1 and is
  currently absent. Adding one resolves M1.
- The MEF2C **AD GWAS** seminal citation (Lambert 2013 IGAP) is absent; the claim leans on the catalog
  intersection [50] only (S2).

---

## Summary table

| ID | Claim | Issue | Severity |
|----|-------|-------|----------|
| M1 | LIFR-AS1 → JAK–STAT3 "drives reactive astrocyte transitions [38]" | Ref [38] Anderson 2016 is about scar formation/axon regen; does not mention LIFR/JAK/STAT3 | must-fix |
| S1 | MEF2C "strongly implicated in MDD by GWAS [37]" | Ref [37] Levey 2021 does not name MEF2C (NEGR1/DRD2/TRAF3); claim true but mis-cited | should-fix |
| S2 | MEF2C "established AD and MDD cross-disorder risk gene" | AD-GWAS side not directly cited (true via Lambert 2013/Bellenguez 2022) | should-fix |
| S3 | Sox-10 motif "consistent with established roles in glial fate [33,34]" | [33,34] are peripheral-glia/oligodendrocyte Sox10, not astrocyte | should-fix |
| N1 | Abstract DAA/global class lists | Abbreviated vs full lists in Results; ZFHX4-AS1 cross-references | nice-to-have |
| N2 | DAA "expansion in AD [7]" | Habib 2020 DAA is mouse-first (+aging human); wording mixes origins | nice-to-have |

**Overall: biological claims have 6 issues (1 must-fix, 3 should-fix, 2 nice-to-have); the underlying
science is sound and the statistical-genetics hedging is exemplary. The fixes are predominantly
citation-attribution corrections, not changes to the biological conclusions.**
