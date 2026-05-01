"""
GEO Dataset Search for Astrocyte lncRNA Paper Project (M1 Task 2)

Search NCBI GEO (Gene Expression Omnibus) for scRNA-seq / snRNA-seq datasets
covering AD, ALS, MS, MDD - **without requiring 'astrocyte' in title**, since
broad disease atlases provide astrocyte data even when title doesn't mention it.

Uses NCBI E-utilities API via curl (consistent with pubmed_audit.py).
Outputs CSV with GSE IDs, titles, sample counts, etc.

Usage:
    python3 geo_dataset_search.py --output ../../results/M1/geo_search_raw/
"""
import argparse
import json
import re
import subprocess
import time
import urllib.parse
from pathlib import Path
import csv

EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"
TOOL = "astrocyte_lncrna_geo_search"

ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"

# GEO query strategy: title/abstract で疾患 × scRNA/snRNA を広く拾う
# astrocyte限定しない（疾患atlasに含まれる）
QUERIES = {
    "AD_human_scRNA": '("Alzheimer"[Title] OR "Alzheimer disease"[All Fields]) AND ("single-cell"[All Fields] OR "single-nucleus"[All Fields] OR "snRNA-seq"[All Fields] OR "scRNA-seq"[All Fields]) AND "Homo sapiens"[Organism]',
    "ALS_human_scRNA": '("amyotrophic lateral sclerosis"[All Fields] OR "ALS"[Title]) AND ("single-cell"[All Fields] OR "single-nucleus"[All Fields] OR "snRNA-seq"[All Fields] OR "scRNA-seq"[All Fields]) AND "Homo sapiens"[Organism]',
    "MS_human_scRNA": '("multiple sclerosis"[All Fields] OR "MS"[Title]) AND ("single-cell"[All Fields] OR "single-nucleus"[All Fields] OR "snRNA-seq"[All Fields] OR "scRNA-seq"[All Fields]) AND "Homo sapiens"[Organism] AND ("brain"[All Fields] OR "spinal"[All Fields] OR "white matter"[All Fields] OR "cortex"[All Fields])',
    "MDD_human_scRNA": '("major depressive disorder"[All Fields] OR "depression"[All Fields] OR "MDD"[Title]) AND ("single-cell"[All Fields] OR "single-nucleus"[All Fields] OR "snRNA-seq"[All Fields] OR "scRNA-seq"[All Fields]) AND "Homo sapiens"[Organism]',
    "mouse_astrocyte_dynamic": '("astrocyte"[All Fields] OR "glia"[All Fields]) AND ("SLAM-seq"[All Fields] OR "TT-seq"[All Fields] OR "Bru-seq"[All Fields] OR "metabolic labeling"[All Fields] OR "4sU"[All Fields] OR "TimeLapse-seq"[All Fields]) AND "Mus musculus"[Organism]',
    "mouse_astrocyte_neuroinflammation_scRNA": '("astrocyte"[Title] OR "reactive astrocyte"[All Fields]) AND ("single-cell"[All Fields] OR "single-nucleus"[All Fields]) AND ("neuroinflammation"[All Fields] OR "5xFAD"[All Fields] OR "SOD1"[All Fields] OR "EAE"[All Fields] OR "LPS"[All Fields]) AND "Mus musculus"[Organism]',
    "human_brain_atlas_scRNA": '("brain atlas"[All Fields] OR "cortex atlas"[All Fields]) AND ("single-cell"[All Fields] OR "single-nucleus"[All Fields]) AND "Homo sapiens"[Organism]',
}


def http_get(url: str, params: dict, retries: int = 3) -> str:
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


def esearch_geo(query: str, mindate="2019", maxdate="2026", retmax=200) -> tuple:
    """Search GEO DataSets and return UIDs."""
    params = {
        "db": "gds",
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


def esummary_geo(uids: list) -> dict:
    """Get summary info for GEO UIDs (in batches)."""
    if not uids:
        return {}
    summaries = {}
    batch_size = 100
    for i in range(0, len(uids), batch_size):
        batch = uids[i:i + batch_size]
        params = {
            "db": "gds",
            "id": ",".join(batch),
            "retmode": "json",
            "tool": TOOL,
            "email": EMAIL,
        }
        body = http_get(ESUMMARY_URL, params)
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            print(f"  JSON parse failed for batch {i}: {body[:200]}")
            continue
        result = data.get("result", {})
        for uid in batch:
            if uid in result:
                summaries[uid] = result[uid]
        time.sleep(0.4)
    return summaries


def parse_geo_summary(s: dict) -> dict:
    """Extract fields from GEO esummary record. Filter to GSE only."""
    accession = s.get("accession", "")
    entrytype = s.get("entrytype", "")
    return {
        "uid": s.get("uid", ""),
        "accession": accession,
        "entrytype": entrytype,
        "title": s.get("title", "").strip(),
        "summary": (s.get("summary", "") or "")[:500],
        "pdat": s.get("pdat", ""),
        "n_samples": s.get("n_samples", ""),
        "taxon": s.get("taxon", ""),
        "gpl": s.get("gpl", ""),
        "gse": s.get("gse", ""),
        "ftplink": s.get("ftplink", ""),
        "pubmedids": ";".join(str(p) for p in s.get("pubmedids", [])),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--mindate", default="2019")
    parser.add_argument("--maxdate", default="2026")
    parser.add_argument("--retmax", default=200, type=int)
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)

    summary_rows = []
    all_results = {}

    for name, query in QUERIES.items():
        print(f"\n[{name}]")
        print(f"  query: {query[:120]}...")
        uids, total = esearch_geo(query, args.mindate, args.maxdate, args.retmax)
        print(f"  total hits: {total}, retrieved UIDs: {len(uids)}")
        time.sleep(0.4)

        summaries = esummary_geo(uids)
        records = [parse_geo_summary(summaries[uid]) for uid in uids if uid in summaries]
        # GSEのみに絞る
        gse_records = [r for r in records if r["entrytype"] == "GSE"]
        all_results[name] = {"query": query, "total": total, "retrieved": len(records), "gse_count": len(gse_records), "records": records}

        csv_path = args.output / f"{name}.csv"
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["accession", "entrytype", "title", "pdat", "n_samples", "taxon", "summary", "pubmedids", "gpl", "ftplink"])
            w.writeheader()
            for r in records:
                w.writerow({k: r.get(k, "") for k in ["accession", "entrytype", "title", "pdat", "n_samples", "taxon", "summary", "pubmedids", "gpl", "ftplink"]})
        print(f"  saved: {csv_path} (GSE: {len(gse_records)})")

        summary_rows.append({"query_name": name, "total_hits": total, "retrieved": len(records), "gse_count": len(gse_records)})

    summary_path = args.output / "_summary.csv"
    with open(summary_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["query_name", "total_hits", "retrieved", "gse_count"])
        w.writeheader()
        w.writerows(summary_rows)
    print(f"\nSummary saved: {summary_path}")

    json_path = args.output / "_all_results.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(all_results, f, ensure_ascii=False, indent=2)
    print(f"Full JSON saved: {json_path}")


if __name__ == "__main__":
    main()
