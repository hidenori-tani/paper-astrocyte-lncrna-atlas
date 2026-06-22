"""
fetch_gwas_loci.py
==================
Fetch genome-wide-significant GWAS loci (p <= 5e-8) for four neurological/
psychiatric disorders from the GWAS Catalog curated associations (GRCh38).

PRIMARY route (fetch_trait_loci_curated):
  Downloads the full ontology-annotated associations file from EBI FTP:
    https://ftp.ebi.ac.uk/pub/databases/gwas/releases/latest/
        gwas-catalog-associations_ontology-annotated-full.zip
  Filters rows by MONDO ID (column MAPPED_TRAIT_URI), p <= 5e-8,
  then calls merge_loci (window=500 kb).

  Genome build: GRCh38 (verified: rs429358/APOE → chr19:44,908,684).
  MONDO IDs used (more complete coverage than EFO IDs in this file):
    AD  MONDO_0004975  (Alzheimer disease)
    ALS MONDO_0004976  (amyotrophic lateral sclerosis)
    MS  MONDO_0005301  (multiple sclerosis)
    MDD MONDO_0002009  (major depressive disorder)

FALLBACK routes (kept for reference, not used by default):
  fetch_trait_loci_tsv  — GWAS Catalog alternative search endpoint (EFO ID)
  fetch_trait_loci      — GWAS Summary Statistics API + TSV fallback

Disorder EFO IDs (kept for reference / fallback):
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

import io
import os
import csv
import sys
import json
import time
import ssl
import hashlib
import zipfile
import urllib.request
import urllib.error
import urllib.parse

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

# MONDO IDs used in the curated catalog (more complete than EFO for these traits)
MONDO_MAP = {
    "AD":  "MONDO_0004975",
    "ALS": "MONDO_0004976",
    "MS":  "MONDO_0005301",
    "MDD": "MONDO_0002009",
}

# Primary curated bulk download.
# NOTE: the `releases/latest/` path is a MOVING pointer and is NOT immutable. At the time
# the loci on disk were fetched it resolved to the EBI GWAS Catalog release dated below
# (verified: rs429358/APOE → chr19:44,908,684, GRCh38). Because `latest` can change, this
# code does NOT claim a pinned/immutable release. Instead, build_source_provenance() records
# the endpoint used, the access date, the per-disorder locus counts, and a SHA256 checksum
# of each gwas_loci_{disorder}.tsv (computed from the files already on disk) into
# results/.../gwas_loci_source.json. For exact reproduction, use the dated archive plus the
# checksums in that JSON rather than re-resolving `latest`.
GWAS_CATALOG_RELEASE = "2026-06-01"  # access date: the date `releases/latest/` was fetched
GWAS_CATALOG_BULK_ZIP = (
    "https://ftp.ebi.ac.uk/pub/databases/gwas/releases/latest/"
    "gwas-catalog-associations_ontology-annotated-full.zip"
)
GWAS_CATALOG_TSV_NAME = "gwas-catalog-download-associations-alt-full.tsv"

SUMSTATS_BASE = "https://www.ebi.ac.uk/gwas/summary-statistics/api/traits"

TIMEOUT = 120  # seconds per HTTP request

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

def _parse_curated_row(row: dict):
    """Parse one row from the GWAS Catalog ontology-annotated TSV.

    Parameters
    ----------
    row : dict  -- DictReader row with keys including CHR_ID, CHR_POS, SNPS, P-VALUE,
                   MAPPED_TRAIT_URI.

    Returns
    -------
    (chr_str, pos_int, rsid_str, pvalue_float) if the row is parseable
    and has valid genomic coordinates and a non-missing rsid; otherwise None.

    Notes
    -----
    P-values like '4E-497' underflow to 0.0 in Python floats; these are treated
    as effectively 0 (p < 5e-8 is trivially satisfied) and are accepted.
    """
    try:
        pv = float(row.get("P-VALUE", "1"))
    except (ValueError, TypeError):
        return None
    chr_id = str(row.get("CHR_ID", "")).strip()
    pos_str = str(row.get("CHR_POS", "")).strip()
    rsid = str(row.get("SNPS", "")).strip()
    if not chr_id or not pos_str or not rsid:
        return None
    try:
        pos = int(pos_str)
    except ValueError:
        return None
    if pos <= 0:
        return None
    return (chr_id, pos, rsid, pv)


# ---------------------------------------------------------------------------
# PRIMARY: curated bulk download
# ---------------------------------------------------------------------------

def fetch_trait_loci_curated(mondo_id: str, efo_id: str | None = None):
    """Download the GWAS Catalog full ontology-annotated associations file
    and extract all GWS associations (p <= 5e-8) for the given MONDO ID.

    The bulk file is ~65 MB compressed (released 2026-06-01). Genome build
    is GRCh38 (verified: rs429358/APOE → chr19:44,908,684).

    Parameters
    ----------
    mondo_id : str  e.g. "MONDO_0004975"
    efo_id   : str  e.g. "EFO_0000249" (used to broaden match if provided,
                    but MONDO IDs cover the vast majority of rows for these
                    four neurological/psychiatric traits in the 2026 release)

    Returns
    -------
    (loci_list, route_str)  -- loci_list is a list of dicts {chr,start,end,
                               lead_rsid,min_p}; route_str is "curated_bulk".
    """
    url = GWAS_CATALOG_BULK_ZIP
    print(f"  [curated] Downloading {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=300, context=_SSL_CONTEXT) as resp:
        raw_bytes = resp.read()
    print(f"  [curated] Downloaded {len(raw_bytes):,} bytes, parsing...")

    snps = []
    with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
        tsv_name = GWAS_CATALOG_TSV_NAME
        with zf.open(tsv_name) as fh:
            reader = csv.DictReader(
                io.TextIOWrapper(fh, encoding="utf-8", errors="replace"),
                delimiter="\t",
            )
            for row in reader:
                uri = row.get("MAPPED_TRAIT_URI", "")
                # Match MONDO ID (primary) or EFO ID (secondary broadening)
                if mondo_id not in uri:
                    if efo_id is None or efo_id not in uri:
                        continue
                parsed = _parse_curated_row(row)
                if parsed is None:
                    continue
                chr_id, pos, rsid, pv = parsed
                if pv <= PMAX:
                    snps.append((chr_id, pos, rsid, pv))

    print(f"  [curated] {len(snps):,} raw SNPs (p<=5e-8) for {mondo_id}")
    loci = merge_loci(snps)
    return loci, "curated_bulk"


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
# Source provenance (built from files ON DISK — no network)
# ---------------------------------------------------------------------------

def _tsv_n_loci(path) -> int:
    """Count data rows (exclude the single header line) of a gwas_loci TSV."""
    with open(path, "r", encoding="utf-8") as fh:
        n = sum(1 for _ in fh)
    return max(0, n - 1)  # subtract header


def _sha256_file(path) -> str:
    """Return the hex SHA256 of a file's bytes."""
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_source_provenance(out_dir) -> dict:
    """Build the GWAS-loci source-provenance metadata from the files ALREADY on disk.

    This does NOT re-download anything. It records the truthful provenance of the
    gwas_loci_{AD,ALS,MS,MDD}.tsv files that already exist in `out_dir`:
      * the GWAS Catalog endpoint that was used (releases/latest/, aggregated by MONDO term),
      * the access date (the date `latest` was fetched),
      * the genome build and the p-value / merge-window parameters,
      * the MONDO IDs aggregated per disorder,
      * the per-disorder locus count (counted from each TSV on disk), and
      * a SHA256 checksum of each TSV on disk.

    The returned dict is JSON-serializable. Reproduction note: `releases/latest` is a
    moving pointer and is NOT immutable; for exact reproduction use the dated archive +
    these checksums rather than re-resolving `latest`.

    Parameters
    ----------
    out_dir : str | os.PathLike
        Directory containing gwas_loci_{AD,ALS,MS,MDD}.tsv.

    Returns
    -------
    dict  -- the provenance metadata.
    """
    meta = {
        "source": "NHGRI-EBI GWAS Catalog",
        "source_url": GWAS_CATALOG_BULK_ZIP,
        "endpoint_description": (
            "GWAS Catalog ontology-annotated full associations (releases/latest/), "
            "aggregated per disorder by MONDO disease-ontology term; genome-wide-significant "
            "lead variants (p <= 5e-8) merged into loci within a 500-kb window"
        ),
        "access_date": GWAS_CATALOG_RELEASE,
        "genome_build": "GRCh38",
        "pmax": PMAX,
        "merge_window_bp": WINDOW,
        "mondo_ids": MONDO_MAP,
        "reproducibility_note": (
            "`releases/latest/` is a moving pointer and is NOT immutable. For exact "
            "reproduction, use the dated archive for access_date together with the "
            "per-disorder SHA256 checksums recorded here; do not assume re-resolving "
            "`latest` returns identical loci."
        ),
        "disorders": {},
    }
    for disorder in MONDO_MAP:
        tsv_path = os.path.join(out_dir, f"gwas_loci_{disorder}.tsv")
        if not os.path.exists(tsv_path):
            meta["disorders"][disorder] = {"n_loci": None, "sha256": None,
                                           "file": f"gwas_loci_{disorder}.tsv (MISSING)"}
            continue
        meta["disorders"][disorder] = {
            "file":   f"gwas_loci_{disorder}.tsv",
            "n_loci": _tsv_n_loci(tsv_path),
            "sha256": _sha256_file(tsv_path),
        }
    return meta


def write_source_provenance(out_dir) -> str:
    """Write gwas_loci_source.json into out_dir from the files on disk; return its path."""
    meta = build_source_provenance(out_dir)
    meta_path = os.path.join(out_dir, "gwas_loci_source.json")
    with open(meta_path, "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2)
    return meta_path


def _default_out_dir() -> str:
    return os.path.join(
        os.path.dirname(__file__), "..", "..", "results", "M7_genetic_anchor"
    )


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    """Rebuild GWAS loci TSVs using curated bulk download as primary source.

    Strategy:
    1. PRIMARY: fetch_trait_loci_curated — downloads full ontology-annotated
       associations file from EBI FTP, filters by MONDO ID (p <= 5e-8).
       This is the most complete source (covers all published lead SNPs across
       all studies in the GWAS Catalog).
    2. FALLBACK: fetch_trait_loci (SumStats API + TSV) if curated download fails.
    """
    out_dir = os.path.join(
        os.path.dirname(__file__), "..", "..", "results", "M7_genetic_anchor"
    )
    os.makedirs(out_dir, exist_ok=True)

    for disorder in EFO_MAP:
        efo_id   = EFO_MAP[disorder]
        mondo_id = MONDO_MAP[disorder]
        print(f"\n=== {disorder} (MONDO: {mondo_id} / EFO: {efo_id}) ===")

        try:
            loci, route = fetch_trait_loci_curated(mondo_id, efo_id=efo_id)
        except Exception as e:
            print(f"  [curated] failed ({e}), falling back to SumStats/TSV route.")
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

    # Write provenance metadata from the files just written (counts + SHA256 from disk).
    meta_path = write_source_provenance(out_dir)
    print(f"\nWrote source provenance -> {meta_path} "
          f"(GWAS Catalog accessed {GWAS_CATALOG_RELEASE})")


if __name__ == "__main__":
    # --provenance-only: (re)build gwas_loci_source.json from the gwas_loci_*.tsv files
    # ALREADY on disk, WITHOUT re-downloading. Use this to record counts + checksums for
    # loci that were fetched in a prior run (the `latest/` URL is a moving pointer, so
    # refetching could change the loci and is unnecessary for provenance).
    if "--provenance-only" in sys.argv:
        out_dir = _default_out_dir()
        path = write_source_provenance(out_dir)
        meta = build_source_provenance(out_dir)
        print(f"Wrote {path} (from files on disk; no download)")
        for d, info in meta["disorders"].items():
            print(f"  {d}: n_loci={info.get('n_loci')} sha256={str(info.get('sha256'))[:16]}…")
    else:
        main()
