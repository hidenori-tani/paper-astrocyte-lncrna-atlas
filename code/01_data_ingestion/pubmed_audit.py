"""
PubMed Literature Audit for Astrocyte lncRNA Paper Project (M1 Task 1)

Uses NCBI E-utilities API directly (no Biopython required).
Outputs CSV with PMIDs, titles, authors, journals, years for each query.

Usage:
    python3 pubmed_audit.py --output ../../results/M1/literature_audit_raw/
"""
import argparse
import json
import subprocess
import time
import urllib.parse
from pathlib import Path
import csv

EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"
TOOL = "astrocyte_lncrna_audit"

ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"

QUERIES = {
    "AD_astrocyte_scRNA": "(Alzheimer*[Title]) AND (astrocyte*[Title] OR glia[Title]) AND (single-cell[Title/Abstract] OR snRNA-seq[Title/Abstract] OR single-nucleus[Title/Abstract])",
    "ALS_astrocyte_scRNA": "(amyotrophic lateral sclerosis[Title] OR ALS[Title]) AND (astrocyte*[Title] OR glia[Title]) AND (single-cell[Title/Abstract] OR single-nucleus[Title/Abstract])",
    "MS_astrocyte_scRNA": "(multiple sclerosis[Title]) AND (astrocyte*[Title] OR glia[Title]) AND (single-cell[Title/Abstract] OR single-nucleus[Title/Abstract])",
    "MDD_astrocyte_scRNA": "(major depressive disorder[Title] OR depression[Title] OR MDD[Title]) AND (astrocyte*[Title] OR glia[Title]) AND (single-cell[Title/Abstract] OR single-nucleus[Title/Abstract])",
    "lncRNA_astrocyte": "(lncRNA[Title/Abstract] OR long non-coding RNA[Title/Abstract] OR long noncoding RNA[Title/Abstract]) AND (astrocyte*[Title/Abstract])",
    "lncRNA_turnover": "(lncRNA[Title/Abstract] OR long non-coding RNA[Title/Abstract]) AND (half-life[Title/Abstract] OR turnover[Title/Abstract] OR SLAM-seq[Title/Abstract] OR TT-seq[Title/Abstract] OR Bru-seq[Title/Abstract])",
    "AI_lncRNA_function": "(lncRNA[Title/Abstract] OR long non-coding RNA[Title/Abstract]) AND (deep learning[Title/Abstract] OR machine learning[Title/Abstract] OR transformer[Title/Abstract] OR neural network[Title/Abstract])",
    "lncRNA_neuroinflammation": "(lncRNA[Title/Abstract] OR long non-coding RNA[Title/Abstract]) AND (neuroinflammation[Title/Abstract] OR neuroinflammatory[Title/Abstract])",
    "reactive_astrocyte_scRNA": "(reactive astrocyte*[Title/Abstract] OR disease-associated astrocyte*[Title/Abstract] OR DAA[Title/Abstract]) AND (single-cell[Title/Abstract] OR single-nucleus[Title/Abstract])",
    "astrocyte_lncRNA_disease": "(astrocyte*[Title/Abstract]) AND (lncRNA[Title/Abstract] OR long non-coding RNA[Title/Abstract]) AND (Alzheimer[Title/Abstract] OR ALS[Title/Abstract] OR multiple sclerosis[Title/Abstract] OR depression[Title/Abstract])",
}


def http_get(url: str, params: dict, retries: int = 3) -> str:
    """GET via curl (avoids Python SSL issues in some environments)."""
    qs = urllib.parse.urlencode(params)
    full = f"{url}?{qs}"
    for attempt in range(retries):
        try:
            result = subprocess.run(
                ["curl", "-sS", "--max-time", "30", full],
                capture_output=True, text=True, check=True,
            )
            return result.stdout
        except subprocess.CalledProcessError as e:
            if attempt == retries - 1:
                raise
            print(f"  retry {attempt + 1} after curl error: {e.stderr[:200]}")
            time.sleep(2 ** attempt)


def esearch(query: str, mindate: str = "2021", maxdate: str = "2026", retmax: int = 200) -> list:
    """Search PubMed and return list of PMIDs."""
    params = {
        "db": "pubmed",
        "term": query,
        "retmode": "json",
        "retmax": retmax,
        "mindate": mindate,
        "maxdate": maxdate,
        "datetype": "pdat",
        "tool": TOOL,
        "email": EMAIL,
    }
    body = http_get(ESEARCH_URL, params)
    data = json.loads(body)
    result = data.get("esearchresult", {})
    return result.get("idlist", []), int(result.get("count", 0))


def esummary(pmids: list) -> dict:
    """Get summary info for PMIDs (in batches of 200)."""
    if not pmids:
        return {}
    summaries = {}
    batch_size = 200
    for i in range(0, len(pmids), batch_size):
        batch = pmids[i:i + batch_size]
        params = {
            "db": "pubmed",
            "id": ",".join(batch),
            "retmode": "json",
            "tool": TOOL,
            "email": EMAIL,
        }
        body = http_get(ESUMMARY_URL, params)
        data = json.loads(body)
        result = data.get("result", {})
        for pmid in batch:
            if pmid in result:
                summaries[pmid] = result[pmid]
        time.sleep(0.4)  # NCBI rate limit (3 req/sec without API key)
    return summaries


def parse_summary(s: dict) -> dict:
    """Extract relevant fields from esummary record."""
    authors = s.get("authors", [])
    author_names = [a.get("name", "") for a in authors[:3]]
    if len(authors) > 3:
        author_names.append("et al.")
    return {
        "pmid": s.get("uid", ""),
        "title": s.get("title", "").strip(),
        "authors": "; ".join(author_names),
        "journal": s.get("fulljournalname", "") or s.get("source", ""),
        "pubdate": s.get("pubdate", ""),
        "doi": next((id_["value"] for id_ in s.get("articleids", []) if id_.get("idtype") == "doi"), ""),
        "pmcid": next((id_["value"] for id_ in s.get("articleids", []) if id_.get("idtype") == "pmc"), ""),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--mindate", default="2021")
    parser.add_argument("--maxdate", default="2026")
    parser.add_argument("--retmax", default=200, type=int)
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)

    summary_rows = []
    all_results = {}

    for name, query in QUERIES.items():
        print(f"\n[{name}]")
        print(f"  query: {query[:100]}...")
        pmids, total = esearch(query, args.mindate, args.maxdate, args.retmax)
        print(f"  total hits: {total}, retrieved: {len(pmids)}")
        time.sleep(0.4)

        summaries = esummary(pmids)
        records = [parse_summary(summaries[pmid]) for pmid in pmids if pmid in summaries]
        all_results[name] = {"query": query, "total": total, "retrieved": len(records), "records": records}

        # Per-query CSV
        csv_path = args.output / f"{name}.csv"
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["pmid", "title", "authors", "journal", "pubdate", "doi", "pmcid"])
            w.writeheader()
            w.writerows(records)
        print(f"  saved: {csv_path}")

        summary_rows.append({"query_name": name, "total_hits": total, "retrieved": len(records)})

    # Top-level summary
    summary_path = args.output / "_summary.csv"
    with open(summary_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["query_name", "total_hits", "retrieved"])
        w.writeheader()
        w.writerows(summary_rows)
    print(f"\nSummary saved: {summary_path}")

    # Full JSON dump
    json_path = args.output / "_all_results.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)
    print(f"Full JSON saved: {json_path}")


if __name__ == "__main__":
    main()
