"""
Follow-up verification for references that returned 0 hits in first pass.
Uses refined queries based on known facts about the papers.
"""
import json
import subprocess
import time
import urllib.parse
from pathlib import Path

EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"
TOOL = "manuscript_ref_verification_v2"
ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"


# Refined queries for previously NOT_FOUND references
FOLLOWUP_QUERIES = [
    {"id": "REF_003", "key": "Escartin 2021 Nat Neurosci",
     "queries": [
         "Escartin reactive astrocyte nomenclature 2021",
         "Escartin reactive astrocyte definitions Nature Neuroscience",
     ]},
    {"id": "REF_007", "key": "Schirmer 2019 Nature",
     "queries": [
         "Schirmer Neuronal vulnerability multilineage multiple sclerosis",
         "Schirmer Rowitch multiple sclerosis Nature",
     ]},
    {"id": "REF_012", "key": "Maitra 2023",
     "queries": [
         "Maitra major depressive disorder cell-type 2023",
         "Maitra Nagy depression prefrontal cortex",
     ]},
    {"id": "REF_014", "key": "Gittings 2023 Acta Neuropathol",
     "queries": [
         "Gittings C9orf72 frontotemporal dementia ALS",
         "Gittings Acta Neuropathol cortical samples",
     ]},
    {"id": "REF_016", "key": "Chen 2017 Annu Rev Genet",
     "queries": [
         "Chen long noncoding RNA Annual Review Genetics 2017",
         "long non-coding RNA function review 2017",
     ]},
    {"id": "REF_020", "key": "Zhang 2022 Glia",
     "queries": [
         "Zhang AK018453 EAE",
         "lncRNA AK018453 IL-17 astrocyte EAE",
         "lncRNA TRAP1 IL-17 astrocyte EAE",
     ]},
    {"id": "REF_023", "key": "Ng 2013 EMBO J",
     "queries": [
         "Ng RMST midbrain dopaminergic differentiation 2013",
         "RMST nuclear long noncoding RNA stanchino EMBO",
     ]},
    {"id": "REF_025", "key": "Anderson 2016 Nature",
     "queries": [
         "Anderson astrocyte spinal cord regeneration STAT3 2016",
         "Anderson Sofroniew astrocyte glial scar Nature 2016",
     ]},
    {"id": "REF_029", "key": "Virshup 2024 anndata",
     "queries": [
         "Virshup anndata data matrix annotated",
         "anndata Python data structure single-cell",
     ]},
    {"id": "REF_033", "key": "Pedregosa 2011 scikit-learn",
     "queries": [
         "Pedregosa scikit-learn Machine Learning Python",
     ]},
    {"id": "REF_035", "key": "Raudvere 2019 g:Profiler",
     "queries": [
         "Raudvere gProfiler functional enrichment 2019",
         "g:Profiler 2019 Nucleic Acids Research",
     ]},
    {"id": "REF_037", "key": "Paszke 2019 PyTorch",
     "queries": [
         "Paszke PyTorch imperative high-performance",
     ]},
    {"id": "REF_038", "key": "Chen 2024 RNA-FM",
     "queries": [
         "RNA-FM RNA foundation model interpretable",
         "Chen RNA-FM ml4bio Nature Methods",
         "Chen RhoFold RNA structure prediction language model",
     ]},
    {"id": "REF_039", "key": "Mosbach 2021 fine-tuning",
     "queries": [
         "Mosbach BERT pretrained fine-tuning instabilities",
     ]},
    {"id": "REF_045", "key": "Yang 2003 mRNA half-life",
     "queries": [
         "Yang Lewis Lockhart mRNA half-life human cells 2003",
         "Yang Hammond mRNA decay rates human 2003",
     ]},
]


def http_get(url, params, retries=3):
    qs = urllib.parse.urlencode(params)
    full = f"{url}?{qs}"
    for attempt in range(retries):
        try:
            r = subprocess.run(
                ["curl", "-sS", "--max-time", "30", full],
                capture_output=True, text=True, check=True,
            )
            return r.stdout
        except subprocess.CalledProcessError:
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)


def search(query, retmax=5):
    params = {"db": "pubmed", "term": query, "retmode": "json", "retmax": retmax,
              "tool": TOOL, "email": EMAIL}
    body = http_get(ESEARCH_URL, params)
    try:
        d = json.loads(body)
    except json.JSONDecodeError:
        return [], 0
    return d.get("esearchresult", {}).get("idlist", []), int(d.get("esearchresult", {}).get("count", 0))


def summary(pmids):
    if not pmids:
        return {}
    params = {"db": "pubmed", "id": ",".join(pmids), "retmode": "json", "tool": TOOL, "email": EMAIL}
    body = http_get(ESUMMARY_URL, params)
    try:
        d = json.loads(body)
    except json.JSONDecodeError:
        return {}
    return d.get("result", {})


def parse(rec):
    a = rec.get("authors", [])
    names = [x.get("name", "") for x in a[:3]]
    if len(a) > 3:
        names.append("et al.")
    pubdate = rec.get("pubdate", "")
    year = ""
    for tok in pubdate.split():
        if tok.isdigit() and len(tok) == 4:
            year = tok
            break
    doi = next((x.get("value", "") for x in rec.get("articleids", []) if x.get("idtype") == "doi"), "")
    return {
        "pmid": rec.get("uid", ""),
        "title": rec.get("title", "").strip()[:120],
        "authors": "; ".join(names),
        "journal": rec.get("fulljournalname", "") or rec.get("source", ""),
        "year": year,
        "doi": doi,
    }


def main():
    print("Follow-up verification with refined queries\n")
    results = []
    for ref in FOLLOWUP_QUERIES:
        print(f"\n[{ref['id']}] {ref['key']}")
        all_candidates = []
        for q in ref["queries"]:
            print(f"  Query: {q}")
            pmids, total = search(q)
            print(f"    -> {total} hits")
            time.sleep(0.4)
            if pmids:
                summaries = summary(pmids)
                for pmid in pmids:
                    rec = summaries.get(pmid)
                    if rec:
                        cand = parse(rec)
                        all_candidates.append({**cand, "query": q})
                        print(f"      PMID {cand['pmid']} ({cand['year']}) {cand['journal'][:40]}")
                        print(f"        {cand['title'][:90]}")
                        print(f"        Authors: {cand['authors']}")
                time.sleep(0.4)

        results.append({**ref, "candidates": all_candidates})

    out = Path("results/M1/references_verified_followup.json")
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nSaved: {out}")


if __name__ == "__main__":
    main()
