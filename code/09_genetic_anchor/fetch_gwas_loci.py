"""
fetch_gwas_loci.py
==================
Fetch genome-wide-significant GWAS loci (p <= 5e-8) for four neurological/
psychiatric disorders from the GWAS Catalog Summary Statistics API (GRCh38).

Disorder EFO IDs
  AD  : EFO_0000249
  ALS : EFO_0000253
  MS  : EFO_0003885
  MDD : EFO_0003761

Usage (as script):
  python3 code/09_genetic_anchor/fetch_gwas_loci.py

Outputs:
  results/M7_genetic_anchor/gwas_loci_{AD,ALS,MS,MDD}.tsv
  Columns: chr, start, end, lead_rsid, min_p
"""

import os
import csv
import json
import time
import ssl
import urllib.request
import urllib.error
import urllib.parse
import io

# macOS Python 3.x does not use the system keychain by default.
# certifi ships its own CA bundle; use it when available.
try:
    import certifi as _certifi
    _SSL_CONTEXT = ssl.create_default_context(cafile=_certifi.where())
except ImportError:
    # certifi unavailable — use Python's default (may fail on macOS without
    # running "Install Certificates.command"; user should install certifi).
    _SSL_CONTEXT = ssl.create_default_context()

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

PMAX = 5e-8
WINDOW = 500_000

EFO_MAP = {
    "AD":  "EFO_0000249",
    "ALS": "EFO_0000253",
    "MS":  "EFO_0003885",
    "MDD": "EFO_0003761",
}

SUMSTATS_BASE = "https://www.ebi.ac.uk/gwas/summary-statistics/api/traits"
GWAS_TSV_URL  = ("https://www.ebi.ac.uk/gwas/api/search/downloads/alternative"
                 "?q=traitName%3A{trait_name}&pvalfilter=5e-8&datefilter="
                 "&stagefilter=gwas&genomicfilter=&traitfilter%5B%5D={efo_id}"
                 "&genotypingfilter%5B%5D=&ethnicsfilter%5B%5D=")

TIMEOUT = 60  # seconds per HTTP request

# ---------------------------------------------------------------------------
# Core logic: merge_loci
# ---------------------------------------------------------------------------

def merge_loci(snps, window=WINDOW, pmax=PMAX):
    """
    Parameters
    ----------
    snps : list of (chr_str, pos_int, rsid_str, pvalue_float)
    window : int  -- bp radius; SNPs within `window` bp on same chr are merged
    pmax   : float -- inclusive p-value cutoff; SNPs with p > pmax are dropped

    Returns
    -------
    list of dicts with keys: chr, start, end, lead_rsid, min_p
    """
    # 1. Filter sub-threshold SNPs
    filtered = [(c, p, r, pv) for c, p, r, pv in snps if pv <= pmax]
    if not filtered:
        return []

    # 2. Sort by (chr, pos) -- natural sort chr as string keeps X/Y correct
    def chr_sort_key(item):
        c = item[0]
        try:
            return (0, int(c), item[1])
        except ValueError:
            return (1, c, item[1])

    filtered.sort(key=chr_sort_key)

    # 3. Greedy merge: extend current locus while next SNP is within window
    loci = []
    cur_chr, cur_start, cur_end, lead_rsid, min_p = (
        filtered[0][0], filtered[0][1], filtered[0][1],
        filtered[0][2], filtered[0][3]
    )

    for c, pos, rsid, pv in filtered[1:]:
        if c == cur_chr and pos <= cur_end + window:
            # extend / merge
            cur_end = max(cur_end, pos)
            if pv < min_p:
                min_p = pv
                lead_rsid = rsid
        else:
            # flush current locus
            loci.append({
                "chr": cur_chr,
                "start": cur_start,
                "end": cur_end,
                "lead_rsid": lead_rsid,
                "min_p": min_p,
            })
            cur_chr, cur_start, cur_end, lead_rsid, min_p = c, pos, pos, rsid, pv

    # flush last locus
    loci.append({
        "chr": cur_chr,
        "start": cur_start,
        "end": cur_end,
        "lead_rsid": lead_rsid,
        "min_p": min_p,
    })

    return loci


# ---------------------------------------------------------------------------
# HTTP helper
# ---------------------------------------------------------------------------

def _get_json(url, retries=3, backoff=5):
    """GET url, return parsed JSON dict. Raises on unrecoverable error."""
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=TIMEOUT, context=_SSL_CONTEXT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
            if attempt < retries - 1:
                time.sleep(backoff * (attempt + 1))
            else:
                raise
        except Exception as e:
            if attempt < retries - 1:
                time.sleep(backoff * (attempt + 1))
            else:
                raise


# ---------------------------------------------------------------------------
# TSV fallback
# ---------------------------------------------------------------------------

def fetch_trait_loci_tsv(efo_id):
    """
    Fallback: download GWAS Catalog full-text association TSV for `efo_id`,
    parse CHR_ID, CHR_POS, SNPS, P-VALUE columns, and call merge_loci.
    Returns list of locus dicts (may be empty).
    """
    # GWAS Catalog alternative download endpoint
    url = (
        "https://www.ebi.ac.uk/gwas/api/search/downloads/alternative"
        f"?q=shortForm:{efo_id}&pvalfilter=5e-8"
    )
    print(f"  [TSV fallback] GET {url}")
    try:
        req = urllib.request.Request(url, headers={"Accept": "text/tab-separated-values"})
        with urllib.request.urlopen(req, timeout=TIMEOUT, context=_SSL_CONTEXT) as resp:
            raw = resp.read().decode("utf-8")
    except Exception as e:
        print(f"  [TSV fallback] download failed: {e}")
        return []

    snps = []
    reader = csv.DictReader(io.StringIO(raw), delimiter="\t")
    for row in reader:
        try:
            pv = float(row.get("P-VALUE", "1"))
            if pv > PMAX:
                continue
            chr_id = str(row.get("CHR_ID", "")).strip()
            pos = int(row.get("CHR_POS", "0"))
            rsid = str(row.get("SNPS", "")).strip()
            if chr_id and pos and rsid:
                snps.append((chr_id, pos, rsid, pv))
        except (ValueError, TypeError):
            continue

    return merge_loci(snps)


# ---------------------------------------------------------------------------
# Primary SumStats API fetcher
# ---------------------------------------------------------------------------

def fetch_trait_loci(efo_id):
    """
    Page the GWAS Summary Statistics API for `efo_id` with p_upper=5e-8.
    Falls back to TSV download if 0 loci are returned.

    Returns (loci_list, route_str).
    """
    url = f"{SUMSTATS_BASE}/{efo_id}/associations?p_upper=5e-8&size=500"
    snps = []
    page = 0

    while url:
        page += 1
        try:
            data = _get_json(url)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"  SumStats 404 for {efo_id}, using TSV fallback.")
                return fetch_trait_loci_tsv(efo_id), "tsv"
            raise

        associations = (data.get("_embedded") or {}).get("associations") or {}
        # dict-of-dicts: keys "0","1",...
        if isinstance(associations, dict):
            items = associations.values()
        else:
            items = associations  # defensive

        for assoc in items:
            try:
                c = str(assoc["chromosome"])
                pos = int(assoc["base_pair_location"])
                rsid = str(assoc.get("variant_id") or "")
                pv = float(assoc["p_value"])
                snps.append((c, pos, rsid, pv))
            except (KeyError, TypeError, ValueError):
                continue

        # Follow pagination
        next_link = (data.get("_links") or {}).get("next") or {}
        next_href = next_link.get("href")
        if next_href and next_href != url:
            url = next_href
        else:
            url = None

    loci = merge_loci(snps)

    if not loci:
        print(f"  SumStats returned 0 loci for {efo_id}, using TSV fallback.")
        loci = fetch_trait_loci_tsv(efo_id)
        return loci, "tsv"

    return loci, "sumstats"


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    out_dir = os.path.join(
        os.path.dirname(__file__), "..", "..", "results", "M7_genetic_anchor"
    )
    os.makedirs(out_dir, exist_ok=True)

    for disorder, efo_id in EFO_MAP.items():
        print(f"\n=== {disorder} ({efo_id}) ===")
        loci, route = fetch_trait_loci(efo_id)

        out_path = os.path.join(out_dir, f"gwas_loci_{disorder}.tsv")
        with open(out_path, "w", newline="") as fh:
            writer = csv.DictWriter(
                fh,
                fieldnames=["chr", "start", "end", "lead_rsid", "min_p"],
                delimiter="\t",
            )
            writer.writeheader()
            writer.writerows(loci)

        print(f"  {disorder}: {len(loci)} loci [{route}] -> {out_path}")
        if loci:
            ex = loci[0]
            print(f"  Example: chr{ex['chr']}:{ex['start']}-{ex['end']}  "
                  f"{ex['lead_rsid']}  p={ex['min_p']:.2e}")


if __name__ == "__main__":
    main()
