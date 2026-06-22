"""
eqtl_annotation.py
──────────────────
Brain-eQTL annotation for pan-NI core lncRNAs + host genes (GTEx v8, GENCODE v26).

Design decisions
  - GTEx v8 uses GENCODE v26.  Unversioned Ensembl IDs return 0 hits, so we first
    call the /reference/gene endpoint to resolve the versioned gencodeId.
  - For lncRNAs absent from GTEx v26 by symbol, we fall back to the unversioned
    Ensembl ID from core_loci.tsv (e.g., NCK1-DT is called NCK1-AS1 in v26).
  - All brain tissues from GTEx v8 are queried; results are aggregated across tissues.
  - eqtl_level:
      "lncRNA"   — GTEx has an independent eQTL for the lncRNA itself
      "host"     — GTEx has an eQTL for the host gene, but not for the lncRNA
      "none"     — no brain eQTL found for either
  - Concordance (eqtl_gwas_concordant): for the 5 priority overlapping lncRNAs,
    test whether any brain eVariant falls inside the FULL GWAS-locus interval
    extended by ±WINDOW_BP, i.e. within [locus.start - WINDOW_BP, locus.end + WINDOW_BP].
    (Fixed from the earlier endpoint-only test, which missed an eVariant lying deep
    inside a wide locus, >WINDOW_BP from both boundaries.)  This is an LD-proxy
    annotation, NOT formal colocalisation (PP4 etc.).
    NOTE: As of the v7 honest downgrade these concordance flags are DROPPED from the
    active eqtl_annotation.tsv (which now carries gene/host_gene/kind/eqtl_present/
    eqtl_level/tissues/n_eqtl only) and are routed to
    results/M7_genetic_anchor/_exploratory_not_used/eqtl_concordance.tsv. They are NOT
    ingested by assemble_table.py, ST7, or the figures, and the manuscript makes no
    concordance/colocalization claim; they are retained there only as provenance and
    are computed correctly (full-interval) for hygiene.
  - Honest framing: host-gene eQTLs are NEVER reported as lncRNA eQTLs.
"""

from __future__ import annotations

import csv
import json
import ssl
import time
import urllib.parse
import urllib.request
import urllib.error
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    import certifi
    _SSL_CTX = ssl.create_default_context(cafile=certifi.where())
except ImportError:
    _SSL_CTX = ssl.create_default_context()

from overlap_enrichment import norm_chr, DISORDERS, load_core_loci, load_gwas_loci

# ──────────────────────────────────────────────────────────────────────────────
# Paths
# ──────────────────────────────────────────────────────────────────────────────
_REPO = Path(__file__).resolve().parent.parent.parent
_M7   = _REPO / "results" / "M7_genetic_anchor"
EQTL_TSV = _M7 / "eqtl_annotation.tsv"
# Exploratory eVariant-vs-GWAS concordance flags are routed OUT of the active results dir
# (v7 honest downgrade): the manuscript makes no eVariant–GWAS concordance claim, and
# assemble_table.py / ST7 do not read these columns.
_EXPLORATORY = _M7 / "_exploratory_not_used"
EQTL_CONCORDANCE_TSV = _EXPLORATORY / "eqtl_concordance.tsv"

# ──────────────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────────────
GTEX_API = "https://gtexportal.org/api/v2"
GENOME_BUILD = "GRCh38/hg38"
GENCODE_VER  = "v26"

BRAIN_TISSUES = [
    "Brain_Cortex",
    "Brain_Frontal_Cortex_BA9",
    "Brain_Hippocampus",
    "Brain_Anterior_cingulate_cortex_BA24",
    "Brain_Caudate_basal_ganglia",
    "Brain_Nucleus_accumbens_basal_ganglia",
    "Brain_Putamen_basal_ganglia",
    "Brain_Amygdala",
    "Brain_Cerebellum",
    "Brain_Cerebellar_Hemisphere",
    "Brain_Hypothalamus",
    "Brain_Spinal_cord_cervical_c-1",
    "Brain_Substantia_nigra",
]

# 5 priority lncRNAs from overlap_matrix.tsv (overlap ≥1 disorder GWAS locus)
PRIORITY_LNCRNAS = {
    "MEF2C-AS1":  ["AD", "MDD"],
    "LINC01572":  ["AD", "MDD"],
    "NCK1-DT":    ["MDD"],
    "PAXBP1-AS1": ["AD"],
    "ZFHX4-AS1":  ["MDD"],
}

# LD-proxy concordance window (bp)
WINDOW_BP = 100_000


# ──────────────────────────────────────────────────────────────────────────────
# Pure helpers
# ──────────────────────────────────────────────────────────────────────────────

def snp_concordant(
    evariant: Tuple[str, int],
    gwas_snps: List[Tuple[str, int]],
    window: int = WINDOW_BP,
) -> bool:
    """Return True if evariant is on the same chromosome and within *window* bp
    of any SNP in gwas_snps.

    Both chromosome labels are normalised via norm_chr() so "23"→"X" etc.

    Parameters
    ----------
    evariant  : (chr_str, pos_int) of the GTEx eVariant
    gwas_snps : list of (chr_str, pos_int) representing GWAS lead-SNP positions
    window    : bp tolerance for co-localisation (default 100 kb as LD proxy)
    """
    e_chr = norm_chr(evariant[0])
    e_pos = int(evariant[1])
    for (g_chr_raw, g_pos_raw) in gwas_snps:
        if norm_chr(g_chr_raw) == e_chr:
            if abs(e_pos - int(g_pos_raw)) <= window:
                return True
    return False


# ──────────────────────────────────────────────────────────────────────────────
# GTEx API helpers (with simple in-memory cache)
# ──────────────────────────────────────────────────────────────────────────────

def _gtex_get(url: str, retries: int = 3) -> dict:
    """HTTP GET a GTEx API URL and return parsed JSON.

    Uses certifi CA bundle when available so macOS Python 3.13 can verify
    the GTEx TLS certificate without installing /Applications/Python*/Certificates.command.
    """
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=_SSL_CTX)
    )
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with opener.open(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise RuntimeError(f"GTEx API failed for {url}: {exc}") from exc
    return {}


# Cache: symbol/ensembl → versioned gencodeId (or None)
_gencode_id_cache: Dict[str, Optional[str]] = {}


def _resolve_gencode_id(symbol: str, ensembl_unversioned: str) -> Optional[str]:
    """Resolve the versioned gencodeId for a gene symbol/Ensembl ID.

    Strategy:
      1. Try gene symbol via /reference/gene.
      2. If not found (empty data), fall back to unversioned Ensembl ID.
         GTEx may know the gene under a different alias (e.g. NCK1-DT → NCK1-AS1).
    Returns versioned ID like 'ENSG00000081189.15', or None if absent from GTEx v26.
    """
    cache_key = symbol
    if cache_key in _gencode_id_cache:
        return _gencode_id_cache[cache_key]

    # Attempt 1: by symbol
    url = (
        f"{GTEX_API}/reference/gene"
        f"?geneId={urllib.parse.quote(symbol)}"
        f"&gencodeVersion={GENCODE_VER}"
        f"&genomeBuild={urllib.parse.quote(GENOME_BUILD)}"
    )
    try:
        data = _gtex_get(url).get("data", [])
    except Exception:
        data = []

    if data:
        gid = data[0].get("gencodeId")
        _gencode_id_cache[cache_key] = gid
        return gid

    # Attempt 2: by unversioned Ensembl ID
    if ensembl_unversioned:
        url2 = (
            f"{GTEX_API}/reference/gene"
            f"?geneId={urllib.parse.quote(ensembl_unversioned)}"
            f"&gencodeVersion={GENCODE_VER}"
            f"&genomeBuild={urllib.parse.quote(GENOME_BUILD)}"
        )
        try:
            data2 = _gtex_get(url2).get("data", [])
        except Exception:
            data2 = []
        if data2:
            gid2 = data2[0].get("gencodeId")
            _gencode_id_cache[cache_key] = gid2
            return gid2

    _gencode_id_cache[cache_key] = None
    return None


def fetch_brain_eqtl(symbol: str, ensembl_unversioned: str = "") -> List[Dict]:
    """Fetch independent brain eQTLs for a gene across all BRAIN_TISSUES.

    Returns a list of dicts with keys:
      tissue, variant_id, chr, pos, gene_symbol, pval

    Returns [] if the gene is absent from GTEx v26 or has no brain eQTLs.
    Responses are cached per (symbol, tissue) pair.
    """
    gid = _resolve_gencode_id(symbol, ensembl_unversioned)
    if gid is None:
        return []

    results: List[Dict] = []
    for tissue in BRAIN_TISSUES:
        cache_key = f"{gid}::{tissue}"
        if cache_key not in _eqtl_tissue_cache:
            url = (
                f"{GTEX_API}/association/independentEqtl"
                f"?gencodeId={urllib.parse.quote(gid)}"
                f"&tissueSiteDetailId={urllib.parse.quote(tissue)}"
                f"&genomeBuild={urllib.parse.quote(GENOME_BUILD)}"
            )
            try:
                resp_data = _gtex_get(url).get("data", [])
            except Exception:
                resp_data = []
            _eqtl_tissue_cache[cache_key] = resp_data

        for hit in _eqtl_tissue_cache[cache_key]:
            vid = hit.get("variantId", "")
            # Parse variant_id: e.g. "chr5_88265141_C_T_b38"
            raw_chr = hit.get("chromosome", "")  # GTEx already provides this
            raw_pos = hit.get("pos", 0)
            if raw_chr:
                parsed_chr = norm_chr(raw_chr)
            else:
                # Fallback: parse from variantId
                parts = vid.split("_")
                parsed_chr = norm_chr(parts[0]) if parts else ""
                raw_pos = int(parts[1]) if len(parts) > 1 else 0

            results.append({
                "tissue":       tissue,
                "variant_id":   vid,
                "chr":          parsed_chr,
                "pos":          int(raw_pos),
                "gene_symbol":  hit.get("geneSymbol", symbol),
                "pval":         hit.get("pValue", float("nan")),
            })

    return results


# Per-tissue eQTL cache (module-level)
_eqtl_tissue_cache: Dict[str, List[Dict]] = {}


# ──────────────────────────────────────────────────────────────────────────────
# GWAS lead-SNP extraction
# ──────────────────────────────────────────────────────────────────────────────

def evariant_in_locus_interval(
    evariant: Tuple[str, int],
    loci: List[Dict],
    window: int = WINDOW_BP,
) -> bool:
    """Return True if evariant falls inside the FULL interval of any locus, ±window.

    Interval membership test: ev_pos ∈ [locus.start - window, locus.end + window]
    on the same (normalised) chromosome. This correctly handles wide loci, where an
    eVariant deep inside the locus is concordant even if it is >window bp from both
    boundaries (the endpoint-only test missed this case).

    Parameters
    ----------
    evariant : (chr_str, pos_int) of the GTEx eVariant
    loci     : list of dicts with keys 'chr', 'start', 'end'
    window   : bp to extend each locus on both sides (default 100 kb LD proxy)
    """
    e_chr = norm_chr(evariant[0])
    e_pos = int(evariant[1])
    for loc in loci:
        if norm_chr(loc["chr"]) != e_chr:
            continue
        lo = int(loc["start"]) - window
        hi = int(loc["end"]) + window
        if lo <= e_pos <= hi:
            return True
    return False


def _gwas_intervals_for_locus(disorder: str, lncrna_name: str) -> List[Dict]:
    """Return the full GWAS-locus intervals ({chr,start,end}) that overlap the lncRNA.

    Returns the actual locus intervals (NOT just endpoints) so that
    evariant_in_locus_interval can test full-interval membership ±WINDOW_BP.
    """
    from overlap_enrichment import load_core_loci, locus_overlaps, FLANK_BP

    core_rows = {r["lncRNA"]: r for r in load_core_loci(kind_filter="lncRNA")}
    if lncrna_name not in core_rows:
        return []
    gene = core_rows[lncrna_name]

    gwas_rows = load_gwas_loci(disorder)
    return [
        {"chr": norm_chr(loc["chr"]), "start": int(loc["start"]), "end": int(loc["end"])}
        for loc in gwas_rows
        if locus_overlaps(gene, [loc], flank=FLANK_BP)
    ]


# ──────────────────────────────────────────────────────────────────────────────
# Main annotation
# ──────────────────────────────────────────────────────────────────────────────

def main() -> None:
    """Run eQTL annotation for all core lncRNAs + host genes.

    Writes results/M7_genetic_anchor/eqtl_annotation.tsv.
    Prints a plain-text summary: lncRNA-level eQTL counts, host-level-only counts,
    and concordance flags for the 5 priority hits.
    """

    lncrna_rows = load_core_loci(kind_filter="lncRNA")
    host_rows   = load_core_loci(kind_filter="host")

    # Build host-gene lookup: lncRNA name → host row (if any)
    # core_loci.tsv uses lncRNA column for both kinds; host rows have kind=="host"
    # Association is positional / name-based from build_core_loci.py.
    # We match by loading the full table once.
    all_rows = load_core_loci()
    host_by_name: Dict[str, Dict] = {}
    for r in all_rows:
        if r.get("kind") == "host":
            # The host gene name might correspond to a known lncRNA host
            host_by_name[r["lncRNA"]] = r

    # Build reverse lookup: for each lncRNA find its host gene by symbol
    # The relationship is encoded in MEMORY and known from the manuscript.
    # We derive it from the core_loci list: host genes that appear in the same
    # genomic neighbourhood. For the priority 5 we know the mapping explicitly.
    _lncrna_to_host: Dict[str, str] = {
        "MEF2C-AS1":  "MEF2C",
        "LINC01572":  "",          # no named host in core_loci for LINC01572
        "NCK1-DT":    "NCK1",
        "PAXBP1-AS1": "PAXBP1",
        "ZFHX4-AS1":  "ZFHX4",
    }
    # Generic mapping from build_core_loci: all host genes paired with lncRNA names
    # that share the same genomic neighbourhood. We supplement with the full list.
    _extra_host_map: Dict[str, str] = {
        "ARHGAP5-AS1": "ARHGAP5",
        "UFL1-AS1":    "UFL1",
        "RAP2C-AS1":   "RAP2C",
        "GNA14-AS1":   "GNA14",
        "ZFPM2-AS1":   "ZFPM2",
        "PKN2-AS1":    "PKN2",
        "RASSF8-AS1":  "RASSF8",
        "LIFR-AS1":    "LIFR",
        "FZD4-DT":     "FZD4",
        "PTPRG-AS1":   "PTPRG",
    }
    _lncrna_to_host.update(_extra_host_map)

    # Build lookup from lncRNA symbol → Ensembl ID (for GTEx fallback)
    ensembl_by_symbol: Dict[str, str] = {r["lncRNA"]: r.get("ensembl", "") for r in all_rows}

    output_rows: List[Dict] = []
    concordance_rows: List[Dict] = []
    concordance_summary: List[str] = []

    print("Fetching brain eQTLs from GTEx v8 (GRCh38)…")
    print(f"{'Gene':<22} {'Kind':<7} {'eQTL?':<7} {'Level':<8} {'Tissues':<60} {'n':>4}")
    print("-" * 115)

    for lnc_row in lncrna_rows:
        symbol   = lnc_row["lncRNA"]
        ensembl  = ensembl_by_symbol.get(symbol, "")

        # ── Fetch lncRNA-level eQTL ──
        lnc_eqtls = fetch_brain_eqtl(symbol, ensembl)
        lnc_tissues = sorted({h["tissue"] for h in lnc_eqtls})
        lnc_present = len(lnc_eqtls) > 0

        # ── Fetch host-gene eQTL ──
        host_sym    = _lncrna_to_host.get(symbol, "")
        host_ensembl = ensembl_by_symbol.get(host_sym, "")
        host_eqtls  = fetch_brain_eqtl(host_sym, host_ensembl) if host_sym else []
        host_tissues = sorted({h["tissue"] for h in host_eqtls})
        host_present = len(host_eqtls) > 0

        # ── Determine level ──
        if lnc_present:
            eqtl_level = "lncRNA"
        elif host_present:
            eqtl_level = "host"
        else:
            eqtl_level = "none"

        eqtl_present = lnc_present or host_present
        tissues_str = "|".join(lnc_tissues) if lnc_present else ("|".join(host_tissues) if host_present else "")
        n_eqtl = len(lnc_eqtls) if lnc_present else len(host_eqtls)

        # ── Concordance for priority overlapping lncRNAs ──
        concordance_flags: Dict[str, bool] = {}
        if symbol in PRIORITY_LNCRNAS:
            for dis in PRIORITY_LNCRNAS[symbol]:
                gwas_intervals = _gwas_intervals_for_locus(dis, symbol)
                # Test concordance using the lncRNA-level eVariants first; fall back to host.
                # Full-interval membership ±WINDOW_BP (fixed from endpoint-only test).
                eqtl_source = lnc_eqtls if lnc_present else host_eqtls
                concordant = any(
                    evariant_in_locus_interval((h["chr"], h["pos"]), gwas_intervals, window=WINDOW_BP)
                    for h in eqtl_source
                )
                concordance_flags[dis] = concordant

                # Narrative for summary
                evar_level_label = "lncRNA-eQTL" if lnc_present else ("host-eQTL" if host_present else "no-eQTL")
                status = "CONCORDANT" if concordant else "no concordance"
                concordance_summary.append(
                    f"  {symbol} × {dis}: {status} ({evar_level_label})"
                )

        # ── Assemble ACTIVE output row (descriptive only — NO concordance) ──
        out = {
            "gene":          symbol,
            "host_gene":     host_sym,
            "kind":          "lncRNA",
            "eqtl_present":  "yes" if eqtl_present else "no",
            "eqtl_level":    eqtl_level,
            "tissues":       tissues_str,
            "n_eqtl":        n_eqtl,
        }
        output_rows.append(out)

        # ── Assemble EXPLORATORY concordance row (NOT used in the manuscript) ──
        # The eVariant-vs-GWAS-locus concordance flags are routed to
        # _exploratory_not_used/eqtl_concordance.tsv. The manuscript makes no claim that
        # any eVariant coincides with a GWAS signal, so these columns are dropped from the
        # active eqtl_annotation.tsv (see SF-3 / v7 honest downgrade).
        if symbol in PRIORITY_LNCRNAS:
            conc = {"gene": symbol, "host_gene": host_sym, "eqtl_level": eqtl_level}
            for dis in DISORDERS:
                if dis in PRIORITY_LNCRNAS[symbol]:
                    conc[f"concordant_{dis}"] = "yes" if concordance_flags.get(dis, False) else "no"
                else:
                    conc[f"concordant_{dis}"] = "NA"
            concordance_rows.append(conc)

        # Print progress line
        flag_str = " ".join(
            f"{d}={'Y' if concordance_flags.get(d) else 'n'}"
            for d in (PRIORITY_LNCRNAS.get(symbol, []))
        )
        print(
            f"{symbol:<22} {'lncRNA':<7} {'yes' if eqtl_present else 'no':<7} "
            f"{eqtl_level:<8} {tissues_str[:58]:<60} {n_eqtl:>4}  {flag_str}"
        )

    # ── Write ACTIVE TSV (descriptive eQTL annotation only — NO concordance) ──
    cols = ["gene", "host_gene", "kind", "eqtl_present", "eqtl_level", "tissues", "n_eqtl"]
    with open(EQTL_TSV, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols, delimiter="\t")
        writer.writeheader()
        writer.writerows(output_rows)
    print(f"\nWrote {EQTL_TSV}  (descriptive eQTL annotation only)")

    # ── Write EXPLORATORY concordance TSV (NOT used in the manuscript) ──
    EQTL_CONCORDANCE_TSV.parent.mkdir(parents=True, exist_ok=True)
    conc_cols = ["gene", "host_gene", "eqtl_level"] + [f"concordant_{d}" for d in DISORDERS]
    with open(EQTL_CONCORDANCE_TSV, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=conc_cols, delimiter="\t")
        writer.writeheader()
        writer.writerows(concordance_rows)
    print(f"Wrote {EQTL_CONCORDANCE_TSV}  (EXPLORATORY — eVariant–GWAS concordance, "
          "not used in the manuscript)")

    # ── Summary ──
    n_lncrna_level = sum(1 for r in output_rows if r["eqtl_level"] == "lncRNA")
    n_host_only    = sum(1 for r in output_rows if r["eqtl_level"] == "host")
    n_none         = sum(1 for r in output_rows if r["eqtl_level"] == "none")

    print("\n═══ eQTL Coverage Summary ═══")
    print(f"  Core lncRNAs queried : {len(output_rows)}")
    print(f"  lncRNA-level eQTL    : {n_lncrna_level}")
    print(f"  host-level only      : {n_host_only}")
    print(f"  none                 : {n_none}")
    print()
    print("═══ Priority concordance (eVariant ±100 kb of GWAS locus boundary) ═══")
    for line in concordance_summary:
        print(line)
    print()
    print("NOTE: Host-gene eQTLs are NOT attributed to the lncRNA (see eqtl_level column).")
    print("NOTE: Concordance is an LD-proxy test, not formal colocalisation (PP4 etc.).")


if __name__ == "__main__":
    main()
