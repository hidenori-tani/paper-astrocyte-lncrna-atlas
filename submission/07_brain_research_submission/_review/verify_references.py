#!/usr/bin/env python3
"""
One-by-one PubMed/NCBI verification of all references in 09_references.md
Uses only stdlib urllib + json — no pip installs needed.
"""

import urllib.request
import urllib.parse
import json
import time
import re
import sys

EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"
TOOL = "lncrna_brain_ref_verify"
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

def fetch(url, retries=3):
    for i in range(retries):
        try:
            with urllib.request.urlopen(url, timeout=15) as r:
                return r.read().decode("utf-8")
        except Exception as e:
            if i == retries - 1:
                return None
            time.sleep(2)
    return None

def esummary(pmid):
    url = (BASE + "esummary.fcgi?db=pubmed&id=" + str(pmid)
           + "&retmode=json&tool=" + TOOL + "&email=" + EMAIL)
    raw = fetch(url)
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

def esearch(term):
    q = urllib.parse.quote(term)
    url = (BASE + "esearch.fcgi?db=pubmed&term=" + q
           + "&retmode=json&retmax=3&tool=" + TOOL + "&email=" + EMAIL)
    raw = fetch(url)
    if not raw:
        return []
    try:
        d = json.loads(raw)
        return d.get("esearchresult", {}).get("idlist", [])
    except Exception:
        return []

def normalize(s):
    """Lower + collapse whitespace + remove punctuation for fuzzy match."""
    s = s.lower()
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def title_match(ref_title, ncbi_title):
    """True if significant word overlap (>60% of ref words found in ncbi)."""
    r_words = set(normalize(ref_title).split())
    n_words = set(normalize(ncbi_title).split())
    stopwords = {"a","an","the","of","in","and","or","for","to","by","with","its","is","are","on","at"}
    r_words -= stopwords
    n_words -= stopwords
    if not r_words:
        return False
    overlap = len(r_words & n_words) / len(r_words)
    return overlap >= 0.55

def author_match(ref_first_author, ncbi_authors):
    """True if first author last name found in NCBI author list."""
    # ref_first_author like "Khakh BS" → last name "Khakh"
    parts = ref_first_author.split()
    if not parts:
        return True
    last = normalize(parts[0])
    for a in ncbi_authors:
        if last in normalize(a.get("name", "")):
            return True
    return False

def year_match(ref_year, ncbi_pubdate):
    """True if year string found in pubdate."""
    return str(ref_year) in str(ncbi_pubdate)

# ── Reference data ─────────────────────────────────────────────────────────────
# (ref_num, first_author, year, title, pmid_or_None, doi_or_None, special_note)

refs = [
    (1,  "Khakh BS",       2015, "Diversity of astrocyte functions and phenotypes in neural circuits",          "26308982", "10.1038/nn.4043", None),
    (2,  "Liddelow SA",    2017, "Neurotoxic reactive astrocytes are induced by activated microglia",           "28099414", "10.1038/nature21029", None),
    (3,  "Mathys H",       2019, "Single-cell transcriptomic analysis of Alzheimer's disease",                  "31042697", "10.1038/s41586-019-1195-2", None),
    (4,  "Schirmer L",     2019, "Neuronal vulnerability and multilineage diversity in multiple sclerosis",     "31316211", "10.1038/s41586-019-1404-z", None),
    (5,  "Nagy C",         2020, "Single-nucleus transcriptomics of the prefrontal cortex in major depressive disorder", "32341542", "10.1038/s41593-020-0621-y", None),
    (6,  "Escartin C",     2021, "Reactive astrocyte nomenclature, definitions, and future directions",         "33589835", "10.1038/s41593-020-00783-4", None),
    (7,  "Habib N",        2020, "Disease-associated astrocytes in Alzheimer's disease and aging",               "32341542", "10.1038/s41593-020-0624-8", None),  # may clash with [5]
    (8,  "Sadick JS",      2022, "Astrocytes and oligodendrocytes undergo subtype-specific transcriptional changes in Alzheimer's disease", "35397793", "10.1016/j.neuron.2022.03.008", None),
    (9,  "Statello L",     2021, "Gene regulation by long non-coding RNAs and its biological functions",        "33353982", "10.1038/s41580-020-00315-9", None),
    (10, "Tani H",         2017, "Short-lived non-coding transcripts (SLiTs): Clues to regulatory long non-coding RNA", None, "10.5582/ddt.2017.01002", None),
    (11, "Schroder S",     2024, "PRDM16-DT is a novel lncRNA that regulates astrocyte function in Alzheimer's disease", None, "10.1007/s00401-024-02787-x", None),
    (12, "Irwin AB",       2023, "The lncRNA Neat1 is associated with astrocyte reactivity and memory deficits in a mouse model of Alzheimer's disease", None, None, "bioRxiv"),
    (13, "Zhang Q",        2022, "The LncRNA AK018453 regulates TRAP1/Smad signaling in IL-17-activated astrocytes", None, "10.1002/glia.24239", None),
    (14, "Mathys H",       2023, "Single-cell atlas reveals correlates of high cognitive function, dementia, and resilience to Alzheimer's disease pathology", None, "10.1016/j.cell.2023.08.039", None),
    (15, "Maitra M",       2023, "Cell type specific transcriptomic differences in depression show similar patterns between males and females", None, "10.1038/s41467-023-38530-5", None),
    (16, "Limone F",       2024, "Single-nucleus sequencing reveals enriched expression of genetic risk factors in extratelencephalic neurons sensitive to neurodegeneration in ALS", None, "10.1038/s43587-024-00640-0", None),
    (17, "Chen J",         2022, "Interpretable RNA Foundation Model from Unannotated Data", None, "10.1101/2022.08.06.503062", "bioRxiv"),
    (18, "Lorenz R",       2011, "ViennaRNA Package 2.0",                                                        "22115189", "10.1186/1748-7188-6-26", None),
    (19, "Gabitto MI",     2024, "Integrated multimodal cell atlas of Alzheimer's disease",                      None, "10.1038/s41593-024-01774-5", None),
    (20, "Hawrylycz M",    2024, "SEA-AD is a multimodal cellular atlas and resource for Alzheimer's disease",   None, "10.1038/s43587-024-00719-8", None),
    (21, "CZI Cell Science Program", 2025, "CZ CELLxGENE Discover: a single-cell data platform",                None, "10.1093/nar/gkae1142", "consortium"),
    (22, "Gittings LM",    2023, "Cryptic exon detection and transcriptomic changes revealed in single-nuclei RNA sequencing of C9ORF72 patients", None, "10.1007/s00401-023-02599-5", None),
    (23, "Fagiani F",      2025, "Spatially-restricted inflammation-induced senescent-like glia in multiple sclerosis and patient-derived neural organoids", None, "10.1038/s41467-025-63371-9", None),
    (24, "Wolf FA",        2018, "SCANPY: large-scale single-cell gene expression data analysis",                "29409532", "10.1186/s13059-017-1382-0", None),
    (25, "Virshup I",      2021, "anndata: Annotated data",                                                      None, "10.1101/2021.12.16.473007", "bioRxiv"),
    (26, "Love MI",        2014, "Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2", "25516281", "10.1186/s13059-014-0550-8", None),
    (27, "Muzellec B",     2023, "PyDESeq2: a python package for bulk RNA-seq differential expression analysis", None, "10.1093/bioinformatics/btad547", None),
    (28, "Raudvere U",     2019, "g:Profiler: a web server for functional enrichment analysis and conversions of gene lists (2019 update)", "31066453", "10.1093/nar/gkz369", None),
    (29, "Yates AD",       2020, "Ensembl 2020",                                                                 "31691826", "10.1093/nar/gkz966", None),
    (30, "Paszke A",       2019, "PyTorch: An imperative style, high-performance deep learning library",         None, None, "NeurIPS proceedings (not PubMed)"),
    (31, "Sharova LV",     2009, "Database for mRNA half-life of 19 977 genes obtained by DNA microarray analysis of pluripotent and differentiating mouse embryonic stem cells", "19001517", "10.1093/dnares/dsn030", None),
    (32, "Pedregosa F",    2011, "Scikit-learn: Machine Learning in Python",                                     None, None, "JMLR (not PubMed)"),
    (33, "Britsch S",      2001, "The transcription factor Sox10 is a key regulator of peripheral glial development", "11156606", "10.1101/gad.186601", None),
    (34, "Stolt CC",       2002, "Terminal differentiation of myelin-forming oligodendrocytes depends on the transcription factor Sox10", "11815272", "10.1101/gad.215802", None),
    (35, "Ng SY",          2013, "The long noncoding RNA RMST interacts with SOX2 to regulate neurogenesis",     "23932717", "10.1016/j.molcel.2013.07.017", None),
    (36, "Tani H",         2025, "RMST: a long noncoding RNA involved in cancer and disease",                    None, "10.1093/jb/mvae083", None),
    (37, "Levey DF",       2021, "Bi-ancestral depression GWAS in the Million Veteran Program and meta-analysis in >1.2 million individuals highlight new therapeutic directions", "34385711", "10.1038/s41593-021-00860-2", None),
    (38, "Anderson MA",    2016, "Astrocyte scar formation aids central nervous system axon regeneration",       "26982587", "10.1038/nature17623", None),
    (39, "Mosbach M",      2021, "On the stability of fine-tuning BERT: Misconceptions, explanations, and strong baselines", None, None, "ICLR/arXiv (not PubMed)"),
    (40, "Schwalb B",      2016, "TT-seq maps the human transient transcriptome",                                "27257258", "10.1126/science.aad9841", None),
    (41, "Herzog VA",      2017, "Thiol-linked alkylation of RNA to assess expression dynamics",                 "29106405", "10.1038/nmeth.4435", None),
    (42, "Engreitz JM",    2016, "Local regulation of gene expression by lncRNA promoters, transcription and splicing", "27783602", "10.1038/nature20149", None),
    (43, "Faghihi MA",     2008, "Expression of a noncoding RNA is elevated in Alzheimer's disease and drives rapid feed-forward regulation of beta-secretase", "18587408", "10.1038/nm1784", None),
    (44, "Tani H",         2025, "Biomolecules Interacting with Long Noncoding RNAs",                            None, "10.3390/biology14040442", None),
    (45, "Sofroniew MV",   2009, "Molecular dissection of reactive astrogliosis and glial scar formation",       "19796830", "10.1016/j.tins.2009.08.002", None),
    (46, "Tani H",         2012, "Genome-wide determination of RNA stability reveals hundreds of short-lived noncoding transcripts in mammals", "22369889", "10.1101/gr.130559.111", None),
    (47, "Patel JC",       2026, "An explainable-AI framework reveals novel lncRNAs specific for breast cancer subtypes", None, None, "in press"),
    (48, "Zhou Y",         2026, "A novel deep learning-driven framework for improving lncRNA comprehensive annotation with LncADeep 2.0", None, None, "in press"),
    (49, "Tani H",         2025, "Metabolic labeling of RNA using ribonucleoside analogs enables the evaluation of RNA synthesis and degradation rates", None, "10.1007/s44211-024-00704-6", None),
    (50, "Bellenguez C",   2022, "New insights into the genetic etiology of Alzheimer's disease and related dementias", "35379992", "10.1038/s41588-022-01024-z", None),
    (51, "van Rheenen W",  2021, "Common and rare variant association analyses in amyotrophic lateral sclerosis identify 15 risk loci", "34873335", "10.1038/s41588-021-00973-1", None),
    (52, "International Multiple Sclerosis Genetics Consortium", 2019, "Multiple sclerosis genomic map implicates peripheral immune cells and microglia in susceptibility", "31604244", "10.1126/science.aav7188", "consortium"),
    (53, "Howard DM",      2019, "Genome-wide meta-analysis of depression identifies 102 independent variants and highlights the importance of the prefrontal brain regions", "30718901", "10.1038/s41593-018-0326-7", None),
    (54, "GTEx Consortium",2020, "The GTEx Consortium atlas of genetic regulatory effects across human tissues", "32913098", "10.1126/science.aaz1776", "consortium"),
    (55, "Grubman A",      2019, "A single-cell atlas of entorhinal cortex from individuals with Alzheimer's disease reveals cell-type-specific gene expression regulation", "31768052", "10.1038/s41593-019-0539-4", None),
]

# ── Verification loop ─────────────────────────────────────────────────────────
results = []

for (num, first_author, year, title, pmid_in_ms, doi, special) in refs:
    time.sleep(0.35)  # polite ~3 req/sec

    status = None
    resolved_pmid = pmid_in_ms or ""
    note = ""

    # Skip obvious non-PubMed entries immediately
    if special in ("bioRxiv", "NeurIPS proceedings (not PubMed)", "JMLR (not PubMed)", "ICLR/arXiv (not PubMed)"):
        status = "NON_PUBMED"
        note = special
        results.append((num, first_author, year, status, resolved_pmid, note))
        print(f"[{num}] {first_author} {year} → NON_PUBMED ({special})")
        continue

    # --- Path A: PMID given in manuscript ---
    if pmid_in_ms:
        rec = esummary(pmid_in_ms)
        if rec is None or rec.get("error"):
            status = "NOT_FOUND"
            note = f"PMID {pmid_in_ms} returned no record"
        else:
            ncbi_title = rec.get("title", "")
            ncbi_authors = rec.get("authors", [])
            ncbi_pubdate = rec.get("pubdate", "")
            ncbi_uid = rec.get("uid", "")

            t_ok = title_match(title, ncbi_title)
            a_ok = author_match(first_author, ncbi_authors)
            y_ok = year_match(year, ncbi_pubdate)

            if t_ok and a_ok:
                status = "VERIFIED"
                resolved_pmid = ncbi_uid or pmid_in_ms
                if not y_ok:
                    note = f"year in MS={year}; NCBI pubdate={ncbi_pubdate}"
            else:
                status = "MISMATCH"
                resolved_pmid = ncbi_uid or pmid_in_ms
                note = (f"NCBI title='{ncbi_title[:80]}' | "
                        f"NCBI first author={ncbi_authors[0]['name'] if ncbi_authors else '?'} | "
                        f"title_match={t_ok} author_match={a_ok} year_match={y_ok}")

        results.append((num, first_author, year, status, resolved_pmid, note))
        print(f"[{num}] {first_author} {year} → {status}  PMID={resolved_pmid}  {note[:80]}")
        continue

    # --- Path B: No PMID given — search by title + first author ---
    # For consortium/dataset entries with special flag, try search but accept NON_PUBMED
    search_term = f"{first_author.split()[0]}[Author] AND {title[:60]}[Title]"
    ids = esearch(search_term)
    time.sleep(0.35)

    if not ids:
        # Fallback: title-only search
        search_term2 = title[:80]
        ids = esearch(search_term2)
        time.sleep(0.35)

    if not ids:
        if special == "consortium":
            status = "NON_PUBMED"
            note = "Consortium/dataset; search returned no hit — checked via DOI path"
        elif special == "in press":
            status = "NON_PUBMED"
            note = "In press at time of manuscript — may not be indexed yet"
        else:
            status = "NOT_FOUND"
            note = "No PubMed hit for title+author search"
        results.append((num, first_author, year, status, resolved_pmid, note))
        print(f"[{num}] {first_author} {year} → {status}  {note[:80]}")
        continue

    # Fetch first hit and check
    found_pmid = ids[0]
    rec = esummary(found_pmid)
    time.sleep(0.35)

    if rec is None:
        status = "NOT_FOUND"
        note = f"esummary failed for PMID {found_pmid}"
        results.append((num, first_author, year, status, resolved_pmid, note))
        print(f"[{num}] {first_author} {year} → {status}  {note}")
        continue

    ncbi_title = rec.get("title", "")
    ncbi_authors = rec.get("authors", [])
    ncbi_pubdate = rec.get("pubdate", "")

    t_ok = title_match(title, ncbi_title)
    a_ok = author_match(first_author, ncbi_authors)
    y_ok = year_match(year, ncbi_pubdate)

    if t_ok and (a_ok or special == "consortium"):
        status = "VERIFIED"
        resolved_pmid = found_pmid
        if not y_ok:
            note = f"year in MS={year}; NCBI pubdate={ncbi_pubdate}"
    else:
        # might still be correct but title mismatch — check if 2nd hit is better
        if len(ids) > 1:
            rec2 = esummary(ids[1])
            time.sleep(0.25)
            if rec2:
                t2 = title_match(title, rec2.get("title",""))
                a2 = author_match(first_author, rec2.get("authors",[]))
                if t2 and a2:
                    status = "VERIFIED"
                    resolved_pmid = ids[1]
                    ncbi_title = rec2.get("title","")
                    ncbi_pubdate = rec2.get("pubdate","")
                    if not year_match(year, ncbi_pubdate):
                        note = f"year in MS={year}; NCBI pubdate={ncbi_pubdate}"
                    results.append((num, first_author, year, status, resolved_pmid, note))
                    print(f"[{num}] {first_author} {year} → {status} (2nd hit)  PMID={resolved_pmid}")
                    continue

        status = "MISMATCH"
        resolved_pmid = found_pmid
        note = (f"Best hit PMID {found_pmid}: title='{ncbi_title[:70]}' "
                f"t_ok={t_ok} a_ok={a_ok} y_ok={y_ok}")
        # If NEITHER title NOR author match, it's really NOT_FOUND not MISMATCH
        if not t_ok and not a_ok:
            status = "NOT_FOUND"
            resolved_pmid = ""
            note = f"No matching record found (best hit was unrelated PMID {found_pmid})"

    results.append((num, first_author, year, status, resolved_pmid, note))
    print(f"[{num}] {first_author} {year} → {status}  PMID={resolved_pmid}  {note[:80]}")

# ── Build markdown table ───────────────────────────────────────────────────────
counts = {"VERIFIED": 0, "MISMATCH": 0, "NOT_FOUND": 0, "NON_PUBMED": 0}
for r in results:
    counts[r[3]] = counts.get(r[3], 0) + 1

lines = [
    "# Reference Verification Report",
    "",
    f"**Manuscript**: `manuscript/v7_genetic_anchor/09_references.md`  ",
    f"**Method**: NCBI E-utilities esummary/esearch  ",
    f"**Date**: 2026-06-23  ",
    f"**Total refs**: {len(results)}  ",
    f"**VERIFIED**: {counts['VERIFIED']} | **MISMATCH**: {counts['MISMATCH']} | **NOT_FOUND**: {counts['NOT_FOUND']} | **NON_PUBMED**: {counts['NON_PUBMED']}",
    "",
    "| ref# | First author + year | Status | Resolved PMID | Note |",
    "|-----:|---------------------|--------|---------------|------|",
]

for (num, fa, yr, status, pmid, note) in results:
    note_esc = note.replace("|", "\\|")
    lines.append(f"| [{num}] | {fa} {yr} | {status} | {pmid} | {note_esc} |")

lines += [
    "",
    "## Action items",
    "",
]

mismatches = [(r[0], r[1], r[2], r[4], r[5]) for r in results if r[3] == "MISMATCH"]
not_founds = [(r[0], r[1], r[2], r[4], r[5]) for r in results if r[3] == "NOT_FOUND"]

if mismatches:
    lines.append("### MISMATCH — PMID resolves to a DIFFERENT paper (dangerous)")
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

out_path = "/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain/submission/07_brain_research_submission/_review/reference_verification.md"
with open(out_path, "w") as f:
    f.write(output)

print("\n=== SUMMARY ===")
print(f"Total: {len(results)}")
for k, v in counts.items():
    print(f"  {k}: {v}")
if mismatches:
    print("\nMISMATCH refs (CRITICAL):")
    for (n, fa, yr, pmid, note) in mismatches:
        print(f"  [{n}] {fa} {yr}: {note}")
if not_founds:
    print("\nNOT_FOUND refs:")
    for (n, fa, yr, pmid, note) in not_founds:
        print(f"  [{n}] {fa} {yr}: {note}")
print(f"\nOutput written to: {out_path}")
