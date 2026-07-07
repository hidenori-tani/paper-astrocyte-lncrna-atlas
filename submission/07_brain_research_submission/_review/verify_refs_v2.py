#!/usr/bin/env python3
"""
One-by-one PubMed/NCBI verification of all 55 references.
Uses curl via subprocess (avoids macOS Python SSL cert issue).
Strategy:
  - If manuscript carries a PMID: fetch esummary, confirm title/author/year
  - Else if DOI present: search PubMed for DOI
  - Else: search by first-author + title words
Polite: ~3 req/sec (0.35s sleep between NCBI calls).
"""

import subprocess, json, time, re, sys

EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"
TOOL  = "lncrna_brain_ref_verify"
BASE  = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def curl_get(url, retries=3):
    for i in range(retries):
        try:
            r = subprocess.run(
                ["curl", "-sL", "--max-time", "20", url],
                capture_output=True, text=True, timeout=25
            )
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout
        except Exception:
            pass
        if i < retries - 1:
            time.sleep(2)
    return None

def esummary(pmid):
    url = (BASE + "esummary.fcgi?db=pubmed&id=" + str(pmid)
           + "&retmode=json&tool=" + TOOL + "&email=" + EMAIL)
    raw = curl_get(url)
    if not raw:
        return None
    try:
        d = json.loads(raw)
        result = d.get("result", {})
        uid = str(pmid)
        if uid in result:
            return result[uid]
    except Exception:
        pass
    return None

def esearch(term, retmax=5):
    import urllib.parse
    q = urllib.parse.quote(term)
    url = (BASE + "esearch.fcgi?db=pubmed&term=" + q
           + "&retmode=json&retmax=" + str(retmax)
           + "&tool=" + TOOL + "&email=" + EMAIL)
    raw = curl_get(url)
    if not raw:
        return []
    try:
        d = json.loads(raw)
        return d.get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def normalize(s):
    s = s.lower()
    s = re.sub(r"[^\w\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

STOPWORDS = {"a","an","the","of","in","and","or","for","to","by","with","its",
             "is","are","on","at","from","that","this","as","its","we","our"}

def title_match(ref_title, ncbi_title, threshold=0.55):
    r_words = set(normalize(ref_title).split()) - STOPWORDS
    n_words = set(normalize(ncbi_title).split()) - STOPWORDS
    if not r_words:
        return False
    return len(r_words & n_words) / len(r_words) >= threshold

def author_match(ref_first_author, ncbi_authors):
    parts = ref_first_author.split()
    if not parts:
        return True
    last = normalize(parts[0])
    for a in ncbi_authors:
        if last in normalize(a.get("name", "")):
            return True
    return False

def year_match(ref_year, ncbi_pubdate):
    return str(ref_year) in str(ncbi_pubdate)

# ────────────────────────────────────────────────────────────────────────────
# Reference table: (num, first_author, year, title, doi, note)
# PMIDs are NOT pre-seeded here — we derive them fresh from NCBI
# note: "bioRxiv" / "NeurIPS" / "JMLR" / "ICLR" / "consortium" / "in press" / None
# ────────────────────────────────────────────────────────────────────────────
refs = [
  (1,  "Khakh BS",      2015, "Diversity of astrocyte functions and phenotypes in neural circuits",
       "10.1038/nn.4043", None),
  (2,  "Liddelow SA",   2017, "Neurotoxic reactive astrocytes are induced by activated microglia",
       "10.1038/nature21029", None),
  (3,  "Mathys H",      2019, "Single-cell transcriptomic analysis of Alzheimer's disease",
       "10.1038/s41586-019-1195-2", None),
  (4,  "Schirmer L",    2019, "Neuronal vulnerability and multilineage diversity in multiple sclerosis",
       "10.1038/s41586-019-1404-z", None),
  (5,  "Nagy C",        2020, "Single-nucleus transcriptomics of the prefrontal cortex in major depressive disorder implicates oligodendrocyte precursor cells and excitatory neurons",
       "10.1038/s41593-020-0621-y", None),
  (6,  "Escartin C",    2021, "Reactive astrocyte nomenclature, definitions, and future directions",
       "10.1038/s41593-020-00783-4", None),
  (7,  "Habib N",       2020, "Disease-associated astrocytes in Alzheimer's disease and aging",
       "10.1038/s41593-020-0624-8", None),
  (8,  "Sadick JS",     2022, "Astrocytes and oligodendrocytes undergo subtype-specific transcriptional changes in Alzheimer's disease",
       "10.1016/j.neuron.2022.03.008", None),
  (9,  "Statello L",    2021, "Gene regulation by long non-coding RNAs and its biological functions",
       "10.1038/s41580-020-00315-9", None),
  (10, "Tani H",        2017, "Short-lived non-coding transcripts (SLiTs): Clues to regulatory long non-coding RNA",
       "10.5582/ddt.2017.01002", None),
  (11, "Schroder S",    2024, "PRDM16-DT is a novel lncRNA that regulates astrocyte function in Alzheimer's disease",
       "10.1007/s00401-024-02787-x", None),
  (12, "Irwin AB",      2023, "The lncRNA Neat1 is associated with astrocyte reactivity and memory deficits in a mouse model of Alzheimer's disease",
       "10.1101/2023.05.03.539260", "bioRxiv"),
  (13, "Zhang Q",       2022, "The LncRNA AK018453 regulates TRAP1/Smad signaling in IL-17-activated astrocytes: A potential role in EAE pathogenesis",
       "10.1002/glia.24239", None),
  (14, "Mathys H",      2023, "Single-cell atlas reveals correlates of high cognitive function, dementia, and resilience to Alzheimer's disease pathology",
       "10.1016/j.cell.2023.08.039", None),
  (15, "Maitra M",      2023, "Cell type specific transcriptomic differences in depression show similar patterns between males and females but implicate distinct cell types and genes",
       "10.1038/s41467-023-38530-5", None),
  (16, "Limone F",      2024, "Single-nucleus sequencing reveals enriched expression of genetic risk factors in extratelencephalic neurons sensitive to neurodegeneration in ALS",
       "10.1038/s43587-024-00640-0", None),
  (17, "Chen J",        2022, "Interpretable RNA Foundation Model from Unannotated Data",
       "10.1101/2022.08.06.503062", "bioRxiv"),
  (18, "Lorenz R",      2011, "ViennaRNA Package 2.0",
       "10.1186/1748-7188-6-26", None),
  (19, "Gabitto MI",    2024, "Integrated multimodal cell atlas of Alzheimer's disease",
       "10.1038/s41593-024-01774-5", None),
  (20, "Hawrylycz M",   2024, "SEA-AD is a multimodal cellular atlas and resource for Alzheimer's disease",
       "10.1038/s43587-024-00719-8", None),
  (21, "CZI Cell Science Program", 2025, "CZ CELLxGENE Discover: a single-cell data platform for scalable exploration, analysis and modeling of aggregated data",
       "10.1093/nar/gkae1142", "consortium"),
  (22, "Gittings LM",   2023, "Cryptic exon detection and transcriptomic changes revealed in single-nuclei RNA sequencing of C9ORF72 patients",
       "10.1007/s00401-023-02599-5", None),
  (23, "Fagiani F",     2025, "Spatially-restricted inflammation-induced senescent-like glia in multiple sclerosis and patient-derived neural organoids",
       "10.1038/s41467-025-63371-9", None),
  (24, "Wolf FA",       2018, "SCANPY: large-scale single-cell gene expression data analysis",
       "10.1186/s13059-017-1382-0", None),
  (25, "Virshup I",     2021, "anndata: Annotated data",
       "10.1101/2021.12.16.473007", "bioRxiv"),
  (26, "Love MI",       2014, "Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2",
       "10.1186/s13059-014-0550-8", None),
  (27, "Muzellec B",    2023, "PyDESeq2: a python package for bulk RNA-seq differential expression analysis",
       "10.1093/bioinformatics/btad547", None),
  (28, "Raudvere U",    2019, "g:Profiler: a web server for functional enrichment analysis and conversions of gene lists (2019 update)",
       "10.1093/nar/gkz369", None),
  (29, "Yates AD",      2020, "Ensembl 2020",
       "10.1093/nar/gkz966", None),
  (30, "Paszke A",      2019, "PyTorch: An imperative style, high-performance deep learning library",
       None, "NeurIPS (not PubMed)"),
  (31, "Sharova LV",    2009, "Database for mRNA half-life of 19 977 genes obtained by DNA microarray analysis of pluripotent and differentiating mouse embryonic stem cells",
       "10.1093/dnares/dsn030", None),
  (32, "Pedregosa F",   2011, "Scikit-learn: Machine Learning in Python",
       None, "JMLR (not PubMed)"),
  (33, "Britsch S",     2001, "The transcription factor Sox10 is a key regulator of peripheral glial development",
       "10.1101/gad.186601", None),
  (34, "Stolt CC",      2002, "Terminal differentiation of myelin-forming oligodendrocytes depends on the transcription factor Sox10",
       "10.1101/gad.215802", None),
  (35, "Ng SY",         2013, "The long noncoding RNA RMST interacts with SOX2 to regulate neurogenesis",
       "10.1016/j.molcel.2013.07.017", None),
  (36, "Tani H",        2025, "RMST: a long noncoding RNA involved in cancer and disease",
       "10.1093/jb/mvae083", None),
  (37, "Levey DF",      2021, "Bi-ancestral depression GWAS in the Million Veteran Program and meta-analysis in >1.2 million individuals highlight new therapeutic directions",
       "10.1038/s41593-021-00860-2", None),
  (38, "Anderson MA",   2016, "Astrocyte scar formation aids central nervous system axon regeneration",
       "10.1038/nature17623", None),
  (39, "Mosbach M",     2021, "On the stability of fine-tuning BERT: Misconceptions, explanations, and strong baselines",
       None, "ICLR/arXiv (not PubMed)"),
  (40, "Schwalb B",     2016, "TT-seq maps the human transient transcriptome",
       "10.1126/science.aad9841", None),
  (41, "Herzog VA",     2017, "Thiol-linked alkylation of RNA to assess expression dynamics",
       "10.1038/nmeth.4435", None),
  (42, "Engreitz JM",   2016, "Local regulation of gene expression by lncRNA promoters, transcription and splicing",
       "10.1038/nature20149", None),
  (43, "Faghihi MA",    2008, "Expression of a noncoding RNA is elevated in Alzheimer's disease and drives rapid feed-forward regulation of beta-secretase",
       "10.1038/nm1784", None),
  (44, "Tani H",        2025, "Biomolecules Interacting with Long Noncoding RNAs",
       "10.3390/biology14040442", None),
  (45, "Sofroniew MV",  2009, "Molecular dissection of reactive astrogliosis and glial scar formation",
       "10.1016/j.tins.2009.08.002", None),
  (46, "Tani H",        2012, "Genome-wide determination of RNA stability reveals hundreds of short-lived noncoding transcripts in mammals",
       "10.1101/gr.130559.111", None),
  (47, "Patel JC",      2026, "An explainable-AI framework reveals novel lncRNAs specific for breast cancer subtypes",
       None, "in press"),
  (48, "Zhou Y",        2026, "A novel deep learning-driven framework for improving lncRNA comprehensive annotation with LncADeep 2.0",
       None, "in press"),
  (49, "Tani H",        2025, "Metabolic labeling of RNA using ribonucleoside analogs enables the evaluation of RNA synthesis and degradation rates",
       "10.1007/s44211-024-00704-6", None),
  # The 6 "anchor" refs with explicit PMIDs from the task brief
  (50, "Bellenguez C",  2022, "New insights into the genetic etiology of Alzheimer's disease and related dementias",
       "10.1038/s41588-022-01024-z", None),
  (51, "van Rheenen W", 2021, "Common and rare variant association analyses in amyotrophic lateral sclerosis identify 15 risk loci with distinct genetic architectures and neuron-specific biology",
       "10.1038/s41588-021-00973-1", None),
  (52, "International Multiple Sclerosis Genetics Consortium", 2019,
       "Multiple sclerosis genomic map implicates peripheral immune cells and microglia in susceptibility",
       "10.1126/science.aav7188", "consortium"),
  (53, "Howard DM",     2019, "Genome-wide meta-analysis of depression identifies 102 independent variants and highlights the importance of the prefrontal brain regions",
       "10.1038/s41593-018-0326-7", None),
  (54, "GTEx Consortium", 2020, "The GTEx Consortium atlas of genetic regulatory effects across human tissues",
       "10.1126/science.aaz1776", "consortium"),
  (55, "Grubman A",     2019, "A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease reveals cell-type-specific gene expression regulation",
       "10.1038/s41593-019-0539-4", None),
]

# Expected PMIDs for the 6 "anchor" refs (from task brief) — used for final validation
ANCHOR_PMIDS = {50: "35379992", 51: "34873335", 52: "31604244",
                53: "30718901", 54: "32913098", 55: "31768052"}

NON_PUBMED_NOTES = {"bioRxiv", "NeurIPS (not PubMed)", "JMLR (not PubMed)",
                    "ICLR/arXiv (not PubMed)", "in press"}

# ────────────────────────────────────────────────────────────────────────────
results = []

def verify_one(num, first_author, year, title, doi, note):
    time.sleep(0.35)

    # Immediately categorise non-PubMed
    if note in NON_PUBMED_NOTES:
        print(f"[{num}] {first_author} {year} → NON_PUBMED ({note})")
        return (num, first_author, year, "NON_PUBMED", "", note)

    resolved_pmid = ""
    status = None
    out_note = ""

    # --- Step 1: search by DOI (most reliable) ---
    if doi and "10.1101/" not in doi:  # skip bioRxiv DOIs
        search_term = f"{doi}[doi]"
        ids = esearch(search_term, retmax=3)
        time.sleep(0.35)
        if ids:
            resolved_pmid = ids[0]

    # --- Step 2: if no hit from DOI, search by author+title ---
    if not resolved_pmid:
        last = first_author.split()[0]
        term2 = f"{last}[Author] AND {title[:60]}[Title]"
        ids2 = esearch(term2, retmax=5)
        time.sleep(0.35)
        if ids2:
            resolved_pmid = ids2[0]

    # --- Step 3: fallback title-only ---
    if not resolved_pmid:
        ids3 = esearch(title[:80], retmax=5)
        time.sleep(0.35)
        if ids3:
            resolved_pmid = ids3[0]

    if not resolved_pmid:
        if note == "consortium":
            status = "NON_PUBMED"
            out_note = "Consortium; no PubMed hit via DOI or title search"
        else:
            status = "NOT_FOUND"
            out_note = "No PubMed record found via DOI, author+title, or title search"
        print(f"[{num}] {first_author} {year} → {status}  {out_note[:80]}")
        return (num, first_author, year, status, resolved_pmid, out_note)

    # --- Step 4: fetch record and validate ---
    rec = esummary(resolved_pmid)
    time.sleep(0.35)

    if rec is None:
        status = "NOT_FOUND"
        out_note = f"esummary returned nothing for PMID {resolved_pmid}"
        print(f"[{num}] {first_author} {year} → {status}  {out_note}")
        return (num, first_author, year, status, resolved_pmid, out_note)

    ncbi_title   = rec.get("title", "")
    ncbi_authors = rec.get("authors", [])
    ncbi_pubdate = rec.get("pubdate", "")

    t_ok = title_match(title, ncbi_title)
    a_ok = author_match(first_author, ncbi_authors) or note == "consortium"
    y_ok = year_match(year, ncbi_pubdate)

    if t_ok and a_ok:
        status = "VERIFIED"
        if not y_ok:
            out_note = f"year in MS={year}; NCBI pubdate={ncbi_pubdate}"
        # For anchor refs, validate that the PMID matches expected
        if num in ANCHOR_PMIDS and resolved_pmid != ANCHOR_PMIDS[num]:
            out_note += f" NOTE: resolved PMID {resolved_pmid} differs from expected {ANCHOR_PMIDS[num]}"
    else:
        status = "MISMATCH"
        out_note = (f"NCBI title: '{ncbi_title[:70]}' | "
                    f"first author in NCBI: {ncbi_authors[0]['name'] if ncbi_authors else '?'} | "
                    f"title_match={t_ok} author_match={a_ok} year_match={y_ok}")

    print(f"[{num}] {first_author} {year} → {status}  PMID={resolved_pmid}  {out_note[:80]}")
    return (num, first_author, year, status, resolved_pmid, out_note)


for r in refs:
    result = verify_one(*r)
    results.append(result)

# ── Also explicitly verify the 6 anchor PMIDs ──────────────────────────────
print("\n--- Explicit anchor PMID checks ---")
anchor_results = {}
for num, expected_pmid in ANCHOR_PMIDS.items():
    rec = esummary(expected_pmid)
    time.sleep(0.35)
    if rec:
        t = rec.get("title","")[:80]
        a = rec.get("authors",[{}])[0].get("name","?")
        pd = rec.get("pubdate","")
        print(f"  [{num}] PMID {expected_pmid}: '{t}' | {a} | {pd}")
        anchor_results[num] = (expected_pmid, t, a, pd)
    else:
        print(f"  [{num}] PMID {expected_pmid}: NO RECORD")
        anchor_results[num] = (expected_pmid, "NO RECORD", "", "")

# ── Build output table ─────────────────────────────────────────────────────
counts = {}
for r in results:
    counts[r[3]] = counts.get(r[3], 0) + 1

lines = [
    "# Reference Verification Report",
    "",
    f"**Manuscript**: `manuscript/v7_genetic_anchor/09_references.md`  ",
    f"**Method**: NCBI E-utilities (DOI search → author+title → title-only; esummary validation)  ",
    f"**Date**: 2026-06-23  ",
    f"**Total refs**: {len(results)}  ",
    ("**VERIFIED**: {VERIFIED} | **MISMATCH**: {MISMATCH} | "
     "**NOT_FOUND**: {NOT_FOUND} | **NON_PUBMED**: {NON_PUBMED}").format(
        VERIFIED=counts.get('VERIFIED',0),
        MISMATCH=counts.get('MISMATCH',0),
        NOT_FOUND=counts.get('NOT_FOUND',0),
        NON_PUBMED=counts.get('NON_PUBMED',0)),
    "",
    "| ref# | First author + year | Status | Resolved PMID | Note |",
    "|-----:|---------------------|--------|---------------|------|",
]

for (num, fa, yr, status, pmid, note) in results:
    note_esc = note.replace("|", "\\|")
    lines.append(f"| [{num}] | {fa} {yr} | {status} | {pmid} | {note_esc} |")

lines += ["", "## Anchor PMID cross-check ([50]–[55])", ""]
for num in sorted(ANCHOR_PMIDS.keys()):
    ep, t, a, pd = anchor_results[num]
    # find matching result row
    row = next((r for r in results if r[0] == num), None)
    ms_title = refs[num-1][3] if num-1 < len(refs) else "?"
    match_flag = "OK" if t != "NO RECORD" and title_match(ms_title, t) else "FAIL"
    lines.append(f"- **[{num}]** expected PMID {ep}: `{t}` — {a} — {pd} → **{match_flag}**")

lines += ["", "## Action items", ""]

mismatches = [(r[0], r[1], r[2], r[4], r[5]) for r in results if r[3] == "MISMATCH"]
not_founds = [(r[0], r[1], r[2], r[4], r[5]) for r in results if r[3] == "NOT_FOUND"]

if mismatches:
    lines.append("### MISMATCH — PMID resolves to a DIFFERENT paper (critical)")
    for (n, fa, yr, pmid, note) in mismatches:
        lines.append(f"- **[{n}]** {fa} {yr}: {note}")
    lines.append("")

if not_founds:
    lines.append("### NOT_FOUND — no matching PubMed record")
    for (n, fa, yr, pmid, note) in not_founds:
        lines.append(f"- **[{n}]** {fa} {yr}: {note}")
    lines.append("")

if not mismatches and not not_founds:
    lines.append("No actionable issues — all refs VERIFIED or legitimately NON_PUBMED.")

output = "\n".join(lines) + "\n"

out_path = ("/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain/"
            "submission/07_brain_research_submission/_review/reference_verification.md")
with open(out_path, "w") as f:
    f.write(output)

print("\n=== FINAL SUMMARY ===")
print(f"Total: {len(results)}")
for k in ["VERIFIED","MISMATCH","NOT_FOUND","NON_PUBMED"]:
    print(f"  {k}: {counts.get(k,0)}")
if mismatches:
    print("\nMISMATCH (CRITICAL):")
    for (n,fa,yr,pmid,note) in mismatches:
        print(f"  [{n}] {fa} {yr}: {note[:100]}")
if not_founds:
    print("\nNOT_FOUND:")
    for (n,fa,yr,pmid,note) in not_founds:
        print(f"  [{n}] {fa} {yr}: {note[:100]}")
print(f"\nWritten: {out_path}")
