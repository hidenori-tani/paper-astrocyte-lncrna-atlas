"""
Verify each reference exists by searching PubMed via E-utilities API.

For each reference:
1. Build a PubMed query from search_terms
2. Search PubMed (esearch)
3. Get top 5 candidate articles (esummary)
4. Manual judgment will be needed for ambiguous matches

Output: references_verified.json with status + matching PMIDs
"""
import argparse
import json
import subprocess
import time
import urllib.parse
from pathlib import Path

EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"
TOOL = "manuscript_ref_verification"
ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"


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
        except subprocess.CalledProcessError as e:
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)


def esearch(query, retmax=10):
    """PubMed search."""
    params = {
        "db": "pubmed",
        "term": query,
        "retmode": "json",
        "retmax": retmax,
        "tool": TOOL,
        "email": EMAIL,
    }
    body = http_get(ESEARCH_URL, params)
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return [], 0
    result = data.get("esearchresult", {})
    return result.get("idlist", []), int(result.get("count", 0))


def esummary(pmids):
    if not pmids:
        return {}
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "json",
        "tool": TOOL,
        "email": EMAIL,
    }
    body = http_get(ESUMMARY_URL, params)
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        return {}
    return data.get("result", {})


def parse_record(rec):
    authors = rec.get("authors", [])
    author_names = [a.get("name", "") for a in authors[:3]]
    if len(authors) > 3:
        author_names.append("et al.")
    pubdate = rec.get("pubdate", "")
    year = ""
    if pubdate:
        # extract year from date string
        for tok in pubdate.split():
            if tok.isdigit() and len(tok) == 4:
                year = tok
                break
    doi = ""
    for aid in rec.get("articleids", []):
        if aid.get("idtype") == "doi":
            doi = aid.get("value", "")
            break
    return {
        "pmid": rec.get("uid", ""),
        "title": rec.get("title", "").strip(),
        "authors": "; ".join(author_names),
        "journal": rec.get("fulljournalname", "") or rec.get("source", ""),
        "year": year,
        "doi": doi,
    }


def build_query(ref):
    """Build PubMed query from search_terms."""
    terms = ref["search_terms"]
    # Year is typically at the end - extract for date filter
    year_term = None
    keyword_terms = []
    for t in terms:
        if t.isdigit() and len(t) == 4:
            year_term = t
        else:
            keyword_terms.append(t)
    # Build AND query with author/topic
    query = " AND ".join(f'"{t}"[All Fields]' if " " not in t else f"({t})" for t in keyword_terms)
    if year_term:
        query += f" AND {year_term}[Date - Publication]"
    return query


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="results/M1/references_to_verify.json", type=Path)
    parser.add_argument("--output", default="results/M1/references_verified.json", type=Path)
    parser.add_argument("--max_candidates", default=5, type=int)
    args = parser.parse_args()

    refs = json.loads(args.input.read_text(encoding="utf-8"))
    print(f"Verifying {len(refs)} references...")

    results = []
    for i, ref in enumerate(refs):
        print(f"\n[{i+1}/{len(refs)}] {ref['id']}: {ref['key']}")
        query = build_query(ref)
        print(f"  Query: {query}")

        pmids, total = esearch(query, retmax=args.max_candidates)
        print(f"  Hits: {total} (top {len(pmids)} retrieved)")
        time.sleep(0.4)

        candidates = []
        if pmids:
            summaries = esummary(pmids)
            for pmid in pmids:
                rec = summaries.get(pmid)
                if rec:
                    candidates.append(parse_record(rec))
        time.sleep(0.4)

        # Show top 3 candidates for manual judgment
        for c in candidates[:3]:
            print(f"  - PMID {c['pmid']} ({c['year']}) {c['journal'][:50]}")
            print(f"    {c['title'][:100]}")
            print(f"    Authors: {c['authors']}")

        results.append({
            **ref,
            "query": query,
            "pubmed_total": total,
            "candidates": candidates,
            "verification_status": "PENDING_MANUAL_JUDGMENT" if candidates else "NOT_FOUND",
        })

    args.output.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nResults saved: {args.output}")
    print(f"Found candidates: {sum(1 for r in results if r['candidates'])}/{len(results)}")
    print(f"Not found: {sum(1 for r in results if not r['candidates'])}")


if __name__ == "__main__":
    main()
