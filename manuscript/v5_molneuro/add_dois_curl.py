"""DOI lookup via subprocess(curl) to bypass SSL issue."""
import re
import time
import subprocess
import json
from pathlib import Path

REF_FILE = Path(__file__).parent / "09_references_molneuro.md"
OUT_FILE = Path(__file__).parent / "09_references_molneuro_doi.md"
LOG_FILE = Path(__file__).parent / "_doi_lookup_log.txt"

EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"


def curl_json(url):
    r = subprocess.run(["curl", "-sL", "--max-time", "20", url], capture_output=True, text=True)
    if r.returncode != 0:
        return None, f"curl rc={r.returncode}"
    try:
        return json.loads(r.stdout), None
    except Exception as e:
        return None, f"json: {e}"


def parse_ref_line(line):
    m = re.match(r"^(\d+)\.\s+(.+?)\s+\((\d{4}[a-z]?)\)\s+(.+?)\.\s+([^.]+?)(?:\.\s*(https?://\S+))?$", line)
    if not m:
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


def pubmed_search(author_last, year, journal_hint, title_hint):
    jw = journal_hint.split(":")[0].strip()
    jw = re.sub(r"\s+\d.*$", "", jw).strip()
    # URL-encode minimally (curl handles many chars but let's safe)
    import urllib.parse
    query = f"{author_last}[Author] AND {year}[PDAT] AND ({jw}[Journal])"
    url = f"{EUTILS}/esearch.fcgi?db=pubmed&term={urllib.parse.quote(query)}&retmax=5&retmode=json"
    data, err = curl_json(url)
    if err:
        return None, f"esearch err: {err}"
    pmids = data.get("esearchresult", {}).get("idlist", [])
    if not pmids:
        return None, f"no pmid: q={query[:80]}"
    url2 = f"{EUTILS}/esummary.fcgi?db=pubmed&id={','.join(pmids)}&retmode=json"
    data2, err = curl_json(url2)
    if err:
        return None, f"esummary err: {err}"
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
    if best and best[2] and best[3] >= 0.5:
        return best, "ok"
    return best, f"low overlap score={best_score:.2f}"


# main
lines = REF_FILE.read_text().splitlines()
out_lines = []
log_lines = ["# DOI lookup log (curl-based)", ""]
n_added = n_existing = n_skip = n_fail = 0

for ln in lines:
    if not ln.strip() or ln.startswith("#"):
        out_lines.append(ln)
        continue
    p = parse_ref_line(ln)
    if not p:
        out_lines.append(ln)
        continue
    if p.get("has_doi"):
        out_lines.append(ln)
        n_existing += 1
        continue
    if "title" not in p:
        out_lines.append(ln)
        log_lines.append(f"[{p['num']}] SKIP unparseable: {ln[:80]}")
        n_skip += 1
        continue
    author_last = first_author_last(p["authors"])
    year = p["year"].rstrip("abcdefghij")
    journal_hint = p["journal_etc"]
    title_hint = p["title"]

    if any(kw in journal_hint.lower() for kw in ["arxiv:", "icml", "iclr", "neurips", "(in press)"]):
        out_lines.append(ln)
        log_lines.append(f"[{p['num']}] SKIP preprint/conf: {title_hint[:60]}")
        n_skip += 1
        continue

    best, msg = pubmed_search(author_last, year, journal_hint, title_hint)
    if best and best[2] and best[3] >= 0.5:
        pmid, found_title, doi, score = best
        new_ln = f"{p['num']}. {p['authors']} ({p['year']}) {p['title']}. {p['journal_etc']}. https://doi.org/{doi}"
        out_lines.append(new_ln)
        log_lines.append(f"[{p['num']}] +DOI pmid={pmid} score={score:.2f}: {doi}")
        n_added += 1
    else:
        new_ln = f"{p['num']}. {p['authors']} ({p['year']}) {p['title']}. {p['journal_etc']}. [DOI to verify]"
        out_lines.append(new_ln)
        log_lines.append(f"[{p['num']}] FAIL: {msg} | {title_hint[:60]}")
        n_fail += 1
    time.sleep(0.34)

OUT_FILE.write_text("\n".join(out_lines))
LOG_FILE.write_text("\n".join(log_lines))
print(f"Done: +{n_added} added, {n_existing} pre-existing, {n_skip} skipped, {n_fail} failed")
