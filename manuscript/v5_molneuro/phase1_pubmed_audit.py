"""Phase 1: Rigorous PubMed/CrossRef existence verification for all 49 references.

For each reference:
1. Try PubMed ESearch (author + year + journal)
2. Get title via ESummary; compare to manuscript title (token overlap ≥ 0.5 = match)
3. Extract DOI; cross-check with DOI already in manuscript
4. For non-PubMed (preprints/proceedings), try CrossRef
5. Flag: ✅ match | ⚠️ low overlap | ❌ no PubMed (alternate source) | ✗ unverified

Outputs:
- _phase1_pubmed_audit/audit_report.md  (full per-ref verdict)
- _phase1_pubmed_audit/audit_log.json   (machine-readable)
"""
import re
import json
import time
import subprocess
import urllib.parse
from pathlib import Path

SRC = Path(__file__).parent
REF_FILE = SRC / "09_references_molneuro_doi.md"
OUT_DIR = SRC / "_phase1_pubmed_audit"
OUT_DIR.mkdir(exist_ok=True)
REPORT = OUT_DIR / "audit_report.md"
LOG = OUT_DIR / "audit_log.json"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
CROSSREF = "https://api.crossref.org/works"


def curl_json(url, timeout=20):
    r = subprocess.run(
        ["curl", "-sL", "--max-time", str(timeout), "-A", "MolNeurobiol-audit/1.0 (mailto:hidenori.tani@yok.hamayaku.ac.jp)", url],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        return None, f"curl rc={r.returncode}"
    try:
        return json.loads(r.stdout), None
    except Exception as e:
        return None, f"json: {e}"


def parse_ref_line(line):
    """Parse '1. Authors (YEAR) Title. Journal vol:pages. https://doi.org/...'"""
    # Try with DOI/URL at end
    m = re.match(
        r"^(\d+)\.\s+(.+?)\s+\((\d{4}[a-z]?)\)\s+(.+?)\.\s+(.+?)(?:\.\s*(https?://\S+))?\s*$",
        line
    )
    if not m:
        return None
    title = m.group(4)
    journal_etc = m.group(5)
    doi_url = m.group(6)
    return {
        "num": int(m.group(1)),
        "authors": m.group(2),
        "year": m.group(3),
        "title": title,
        "journal_etc": journal_etc,
        "doi_url": doi_url,
        "doi": doi_url.replace("https://doi.org/", "") if doi_url else None,
    }


def first_author_last(authors_str):
    return authors_str.split()[0]


def title_overlap(t1, t2):
    stop = {"the", "of", "a", "an", "and", "or", "in", "on", "for", "to", "is", "by", "with", "via", "from", "at", "as", "that"}
    def toks(s):
        s = re.sub(r"[^a-zA-Z0-9\s\-]", " ", s.lower())
        return set(w for w in s.split() if len(w) > 2 and w not in stop)
    a, b = toks(t1), toks(t2)
    if not a or not b:
        return 0.0
    return len(a & b) / max(len(a), len(b))


def pubmed_verify(author_last, year, journal_hint, title_hint, expected_doi=None):
    jw = journal_hint.split(":")[0].strip()
    jw = re.sub(r"\s+\d.*$", "", jw).strip()
    query = f"{author_last}[Author] AND {year}[PDAT] AND ({jw}[Journal])"
    url = f"{EUTILS}/esearch.fcgi?db=pubmed&term={urllib.parse.quote(query)}&retmax=5&retmode=json"
    data, err = curl_json(url)
    if err or not data:
        return {"status": "esearch_err", "msg": err or "no data"}
    pmids = data.get("esearchresult", {}).get("idlist", [])
    if not pmids:
        # try DOI-based search if expected_doi present
        if expected_doi:
            url_doi = f"{EUTILS}/esearch.fcgi?db=pubmed&term={urllib.parse.quote(expected_doi)}[doi]&retmode=json"
            data, err = curl_json(url_doi)
            if data:
                pmids = data.get("esearchresult", {}).get("idlist", [])
        if not pmids:
            return {"status": "no_pmid", "query": query[:120], "expected_doi": expected_doi}
    # Fetch summaries
    url2 = f"{EUTILS}/esummary.fcgi?db=pubmed&id={','.join(pmids)}&retmode=json"
    data2, err = curl_json(url2)
    if err or not data2:
        return {"status": "esummary_err", "msg": err}
    result = data2.get("result", {})
    candidates = []
    for pmid in pmids:
        item = result.get(pmid, {})
        title = item.get("title", "")
        doi = next((a.get("value") for a in item.get("articleids", []) if a.get("idtype") == "doi"), None)
        score = title_overlap(title_hint, title)
        candidates.append({"pmid": pmid, "title": title, "doi": doi, "overlap": score})
    candidates.sort(key=lambda c: c["overlap"], reverse=True)
    best = candidates[0] if candidates else None
    return {
        "status": "ok",
        "candidates": candidates[:3],
        "best": best,
    }


def crossref_verify(author_last, year, title_hint, expected_doi=None):
    if expected_doi:
        url = f"{CROSSREF}/{urllib.parse.quote(expected_doi)}"
        data, err = curl_json(url)
        if data and "message" in data:
            msg = data["message"]
            title = (msg.get("title") or [""])[0]
            score = title_overlap(title_hint, title)
            return {
                "status": "ok",
                "best": {"doi": expected_doi, "title": title, "overlap": score, "type": msg.get("type", "?")},
            }
    # title+author search
    q = f"{author_last} {year} {title_hint[:50]}"
    url = f"{CROSSREF}?query={urllib.parse.quote(q)}&rows=3"
    data, err = curl_json(url)
    if err or not data:
        return {"status": "crossref_err", "msg": err}
    items = data.get("message", {}).get("items", [])
    candidates = []
    for it in items:
        title = (it.get("title") or [""])[0]
        doi = it.get("DOI", "")
        score = title_overlap(title_hint, title)
        candidates.append({"doi": doi, "title": title, "overlap": score, "type": it.get("type", "?")})
    candidates.sort(key=lambda c: c["overlap"], reverse=True)
    best = candidates[0] if candidates else None
    return {"status": "ok", "candidates": candidates[:3], "best": best}


# Main
lines = REF_FILE.read_text().splitlines()
audit_log = []
report = ["# Phase 1: PubMed/CrossRef Verification Audit", ""]
report.append(f"**Date:** 2026-05-25")
report.append(f"**Manuscript reference file:** `{REF_FILE.name}`")
report.append("")
report.append("Each entry below was independently verified against PubMed (NCBI eutils) and/or CrossRef. "
              "A reference is considered **VERIFIED** when the best-matching record has title overlap ≥ 0.5 "
              "with the manuscript title and (if a DOI was already cited) the DOI matches. "
              "Per memory `feedback_gemini_pmid_hallucination_2026_05_24.md` (Gemini PMID hallucination event), "
              "no reference is treated as existent without an explicit eutils/CrossRef response.")
report.append("")

n_verified = n_low_overlap = n_doi_mismatch = n_not_found = n_skipped = 0

for i, ln in enumerate(lines):
    if not ln.strip() or ln.startswith("#"):
        continue
    p = parse_ref_line(ln)
    if not p:
        report.append(f"## ⚠️ Unparseable line: `{ln[:100]}`")
        continue
    print(f"[{p['num']:2d}/49] {first_author_last(p['authors'])} {p['year']} ...", flush=True)
    author_last = first_author_last(p["authors"])
    year = p["year"].rstrip("abcdefghij")

    is_preprint_or_conf = any(kw in p["journal_etc"].lower() for kw in [
        "arxiv", "iclr", "icml", "neurips", "(in press)"
    ])
    is_bioRxiv = "biorxiv" in p["journal_etc"].lower() or (p.get("doi") and "10.1101" in (p.get("doi") or ""))

    verdict = {"num": p["num"], "ref_first_author": author_last, "year": p["year"], "title_hint": p["title"][:100]}

    if is_preprint_or_conf or is_bioRxiv:
        # Use CrossRef
        result = crossref_verify(author_last, year, p["title"], expected_doi=p.get("doi"))
        verdict["source"] = "CrossRef"
        verdict["query_result"] = result
        if result.get("status") == "ok" and result.get("best"):
            b = result["best"]
            ok = b.get("overlap", 0) >= 0.5
            if ok:
                report.append(f"## ✅ [{p['num']}] {author_last} {p['year']} — VERIFIED (CrossRef)")
                report.append(f"- Manuscript title: {p['title'][:120]}")
                report.append(f"- CrossRef title:   {b['title'][:120]}")
                report.append(f"- DOI:              {b['doi']}  (overlap {b['overlap']:.2f}, type {b.get('type')})")
                report.append("")
                n_verified += 1
            else:
                report.append(f"## ⚠️ [{p['num']}] {author_last} {p['year']} — LOW OVERLAP (CrossRef, score {b['overlap']:.2f})")
                report.append(f"- Manuscript: {p['title'][:120]}")
                report.append(f"- Found:      {b['title'][:120]}")
                report.append(f"- DOI:        {b.get('doi')}  type {b.get('type')}")
                report.append("- **ACTION:** Manual review needed")
                report.append("")
                n_low_overlap += 1
        else:
            report.append(f"## ❌ [{p['num']}] {author_last} {p['year']} — NOT FOUND (CrossRef)")
            report.append(f"- Manuscript title: {p['title'][:120]}")
            report.append(f"- Journal/source:   {p['journal_etc']}")
            report.append(f"- **ACTION:** Confirm citation accuracy manually")
            report.append("")
            n_not_found += 1
    else:
        # Use PubMed
        result = pubmed_verify(author_last, year, p["journal_etc"], p["title"], expected_doi=p.get("doi"))
        verdict["source"] = "PubMed"
        verdict["query_result"] = result
        if result.get("status") == "ok" and result.get("best") and result["best"].get("overlap", 0) >= 0.5:
            b = result["best"]
            doi_match = (not p.get("doi")) or (b.get("doi") and b["doi"].lower() == p["doi"].lower())
            if doi_match:
                report.append(f"## ✅ [{p['num']}] {author_last} {p['year']} — VERIFIED (PubMed)")
                report.append(f"- Manuscript title: {p['title'][:120]}")
                report.append(f"- PubMed title:     {b['title'][:120]}")
                report.append(f"- PMID:             {b['pmid']}  (overlap {b['overlap']:.2f})")
                report.append(f"- DOI in manuscript: {p.get('doi') or '(none)'}")
                report.append(f"- DOI in PubMed:    {b.get('doi') or '(none)'}")
                if p.get("doi") and b.get("doi"):
                    report.append(f"- DOI match:        ✅")
                report.append("")
                n_verified += 1
            else:
                report.append(f"## ⚠️ [{p['num']}] {author_last} {p['year']} — DOI MISMATCH")
                report.append(f"- Manuscript DOI: {p.get('doi')}")
                report.append(f"- PubMed DOI:     {b.get('doi')}  (PMID {b['pmid']})")
                report.append(f"- Title overlap:  {b['overlap']:.2f}")
                report.append(f"- **ACTION:** Verify which DOI is canonical (PubMed authoritative)")
                report.append("")
                n_doi_mismatch += 1
        elif result.get("status") == "ok" and result.get("best"):
            b = result["best"]
            report.append(f"## ⚠️ [{p['num']}] {author_last} {p['year']} — LOW OVERLAP (score {b['overlap']:.2f})")
            report.append(f"- Manuscript: {p['title'][:120]}")
            report.append(f"- Best PubMed match: {b['title'][:120]} (PMID {b['pmid']}, DOI {b.get('doi')})")
            for c in result["candidates"][1:]:
                report.append(f"  - Alt: {c['title'][:100]} (PMID {c['pmid']}, overlap {c['overlap']:.2f})")
            report.append("- **ACTION:** Manual review")
            report.append("")
            n_low_overlap += 1
        else:
            report.append(f"## ❌ [{p['num']}] {author_last} {p['year']} — NOT FOUND on PubMed")
            report.append(f"- Manuscript title: {p['title'][:120]}")
            report.append(f"- Query: `{result.get('query', 'N/A')[:120]}`")
            report.append(f"- Status: {result.get('status')} / {result.get('msg', '')}")
            report.append(f"- **ACTION:** Verify if work exists (may be book chapter, conference, or hallucinated)")
            report.append("")
            n_not_found += 1

    audit_log.append(verdict)
    time.sleep(0.34)  # NCBI rate

# Summary
report.insert(3, "")
report.insert(3, f"**Verdict counts:** ✅ verified {n_verified} | ⚠️ low overlap {n_low_overlap} | ⚠️ DOI mismatch {n_doi_mismatch} | ❌ not found {n_not_found}")
report.insert(3, "")

REPORT.write_text("\n".join(report))
LOG.write_text(json.dumps(audit_log, indent=2, ensure_ascii=False))
print()
print(f"=== Phase 1 audit done ===")
print(f"  ✅ Verified:      {n_verified}/49")
print(f"  ⚠️ Low overlap:   {n_low_overlap}")
print(f"  ⚠️ DOI mismatch:  {n_doi_mismatch}")
print(f"  ❌ Not found:     {n_not_found}")
print(f"Report: {REPORT}")
print(f"Log:    {LOG}")
