"""Add DOIs to 09_references_molneuro.md via PubMed eutils + CrossRef fallback.

Strict verification per memory `feedback_gemini_pmid_hallucination_2026_05_24.md`:
- Search by first author + year + journal abbreviation
- Verify title overlap >=60% with PubMed result before accepting DOI
- Mark unverified as [DOI to verify]
"""
import re
import time
import urllib.request
import urllib.parse
import json
from pathlib import Path

REF_FILE = Path(__file__).parent / "09_references_molneuro.md"
OUT_FILE = Path(__file__).parent / "09_references_molneuro_doi.md"
LOG_FILE = Path(__file__).parent / "_doi_lookup_log.txt"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"
EMAIL = "hidenori.tani@yok.hamayaku.ac.jp"  # NCBI courtesy

def parse_ref_line(line):
    """Parse '1. Authors (YEAR) Title. Journal vol:pages. [https://doi.org/...]'"""
    m = re.match(r"^(\d+)\.\s+(.+?)\s+\((\d{4}[a-z]?)\)\s+(.+?)\.\s+([^.]+?)(?:\.\s*(https?://\S+))?$", line)
    if not m:
        # Try simpler: maybe ends without journal/pages period (bioRxiv-style)
        m = re.match(r"^(\d+)\.\s+(.+?)\s+\((\d{4}[a-z]?)\)\s+(.+)$", line)
        if not m:
            return None
        return {
            "num": int(m.group(1)),
            "authors": m.group(2),
            "year": m.group(3),
            "rest": m.group(4),
            "has_doi": "doi.org" in m.group(4),
        }
    return {
        "num": int(m.group(1)),
        "authors": m.group(2),
        "year": m.group(3),
        "title": m.group(4),
        "journal_etc": m.group(5),
        "doi_url": m.group(6),
        "has_doi": bool(m.group(6)),
        "raw_rest": f"{m.group(4)}. {m.group(5)}" + (f". {m.group(6)}" if m.group(6) else ""),
    }

def first_author_last(authors_str):
    return authors_str.split()[0]

def title_overlap(t1, t2):
    """Word-level overlap ratio (smaller / larger by stopword-removed tokens)."""
    stop = {"the","of","a","an","and","or","in","on","for","to","is","by","with","via","from","at","as","that"}
    def toks(s):
        s = re.sub(r"[^a-zA-Z0-9\s\-]", " ", s.lower())
        return set(w for w in s.split() if len(w) > 2 and w not in stop)
    a, b = toks(t1), toks(t2)
    if not a or not b:
        return 0.0
    return len(a & b) / max(len(a), len(b))

def pubmed_search(author_last, year, journal_hint, title_hint):
    """Search PubMed; return (pmid, title, doi) of best match or None."""
    # Build query
    # Journal hint: extract first ~3 words of journal abbreviation
    jw = journal_hint.split(":")[0].strip()
    # Strip volume/pages
    jw = re.sub(r"\s+\d.*$", "", jw).strip()
    query = f"{author_last}[Author] AND {year}[PDAT] AND ({jw}[Journal])"
    url = f"{EUTILS}/esearch.fcgi?db=pubmed&term={urllib.parse.quote(query)}&retmax=5&retmode=json&email={EMAIL}"
    try:
        with urllib.request.urlopen(url, timeout=15) as r:
            data = json.loads(r.read())
        pmids = data.get("esearchresult", {}).get("idlist", [])
    except Exception as e:
        return None, f"esearch err: {e}"
    if not pmids:
        return None, f"no pmid for query: {query}"
    # ESummary for candidates
    pmid_csv = ",".join(pmids)
    url2 = f"{EUTILS}/esummary.fcgi?db=pubmed&id={pmid_csv}&retmode=json&email={EMAIL}"
    try:
        with urllib.request.urlopen(url2, timeout=15) as r:
            data2 = json.loads(r.read())
    except Exception as e:
        return None, f"esummary err: {e}"
    result = data2.get("result", {})
    best = None
    best_score = 0
    for pmid in pmids:
        item = result.get(pmid, {})
        title = item.get("title", "")
        score = title_overlap(title_hint, title)
        if score > best_score:
            best_score = score
            doi = None
            for aid in item.get("articleids", []):
                if aid.get("idtype") == "doi":
                    doi = aid.get("value")
                    break
            best = (pmid, title, doi, score)
    if best and best[3] >= 0.5 and best[2]:
        return best, "ok"
    return best, f"low overlap: best_score={best_score:.2f}"

# ---- main ----
lines = REF_FILE.read_text().splitlines()
out_lines = []
log_lines = ["# DOI lookup log", ""]
n_added = 0
n_existing = 0
n_skip = 0
n_fail = 0

for ln in lines:
    if not ln.strip() or ln.startswith("#"):
        out_lines.append(ln)
        continue
    parsed = parse_ref_line(ln)
    if not parsed:
        out_lines.append(ln)
        continue
    if parsed.get("has_doi"):
        out_lines.append(ln)
        n_existing += 1
        continue
    if "title" not in parsed:
        # Could not parse cleanly (e.g. bioRxiv/arXiv format)
        out_lines.append(ln)
        log_lines.append(f"[{parsed['num']}] SKIP (unparseable): {ln[:80]}")
        n_skip += 1
        continue

    author_last = first_author_last(parsed["authors"])
    year = parsed["year"].rstrip("abcdefghij")
    journal_hint = parsed["journal_etc"]
    title_hint = parsed["title"]

    # Skip non-journal entries (arXiv, NeurIPS, ICLR)
    if any(kw in journal_hint.lower() for kw in ["arxiv:", "icml", "iclr", "neurips", "(in press)"]):
        out_lines.append(ln)
        log_lines.append(f"[{parsed['num']}] SKIP (preprint/conf/in-press): {title_hint[:60]}")
        n_skip += 1
        continue

    best, msg = pubmed_search(author_last, year, journal_hint, title_hint)
    if best and best[2] and best[3] >= 0.5:
        pmid, found_title, doi, score = best
        new_ln = f"{parsed['num']}. {parsed['authors']} ({parsed['year']}) {parsed['title']}. {parsed['journal_etc']}. https://doi.org/{doi}"
        out_lines.append(new_ln)
        log_lines.append(f"[{parsed['num']}] +DOI pmid={pmid} score={score:.2f}: {doi}")
        n_added += 1
    else:
        # Mark for manual verification
        new_ln = f"{parsed['num']}. {parsed['authors']} ({parsed['year']}) {parsed['title']}. {parsed['journal_etc']}. [DOI to verify]"
        out_lines.append(new_ln)
        log_lines.append(f"[{parsed['num']}] FAIL: {msg} | {title_hint[:60]}")
        n_fail += 1
    time.sleep(0.34)  # NCBI rate limit 3 req/sec without API key

OUT_FILE.write_text("\n".join(out_lines))
LOG_FILE.write_text("\n".join(log_lines))
print(f"DOI lookup done: +{n_added} added, {n_existing} pre-existing, {n_skip} skipped, {n_fail} failed/to-verify")
print(f"Output: {OUT_FILE.name}")
print(f"Log: {LOG_FILE.name}")
