"""
coloc_stretch.py
────────────────
⚠️ EXPLORATORY — NOT USED IN THE MANUSCRIPT. ⚠️
This module's approximate-Bayes-factor implementation is NOT a valid colocalization:
(i) it scales priors by the number of SNPs, (ii) it does not properly exclude the
shared-SNP configuration in H3, and (iii) it approximates the standard error as 1/√N.
The GTEx public API also returns only nominally significant variant–gene pairs, not the
full cis-window summary statistics that colocalization requires. Accordingly, the v7
honest downgrade REMOVED all PP4 numbers from the manuscript, figures, and supplementary
tables; assemble_table.py and ST7 no longer ingest coloc_pp4.tsv. This module now writes
its output to results/M7_genetic_anchor/_exploratory_not_used/coloc_pp4.tsv and NEVER
mutates genetic_anchor_master.tsv (_update_master_coloc is a disabled no-op). It is
retained only for provenance of what was attempted and explicitly does NOT support any
claim.

Task 7 STRETCH (historical): Wakefield Approximate Bayes Factor (ABF) colocalization for
two priority hits:
  1. NCK1-DT × MDD  — lncRNA-level brain eQTL (Brain_Cerebellar_Hemisphere)
  2. MEF2C × MDD    — host-level brain eQTL   (Brain_Cerebellum)

Method: Giambartolomei et al. (2014) coloc with Wakefield ABF.
  - Pure Python, no R, no scipy required.
  - Inverse normal CDF approximated via Abramowitz & Stegun rational approx.
  - ABF = sqrt((se²)/(se²+W)) * exp(0.5 * W * z² / (se²+W))
  - Priors: p1=1e-4, p2=1e-4, p12=1e-5  (Giambartolomei 2014 defaults)
  - W_gwas  = 0.04   (≈ 0.2², conservative for binary trait / log-OR scale)
  - W_eqtl  = 0.0625 (≈ 0.25², appropriate for log-fold normalized eQTL effect)

Data assembly:
  - GWAS p-values + beta: GWAS Catalog Summary Statistics API (study GCST009979,
    Levey et al. 2021, major MDD GWAS with summary statistics).
  - eQTL effect + p-value: GTEx v8 public API singleTissueEqtl endpoint.
    IMPORTANT: The GTEx public API returns only NOMINALLY SIGNIFICANT eQTL pairs
    (not all cis variants). This is documented honestly below and in the output.

Honesty notes
─────────────
The GTEx public API (singleTissueEqtl endpoint) returns only variants that pass
the tissue-specific nominal p-value threshold (~1e-3 to 1e-4), NOT the complete
cis-window association scan. This means the coloc analysis is restricted to the
subset of variants that are already nominally significant eQTLs.  Consequence:
  * PP4 may be inflated if the GWAS signal overlaps only with significant eQTL
    SNPs by chance.
  * PP3 interpretation is unreliable — absence of shared signal may reflect
    missing cis-variant data, not true distinct causal variants.
  * The result is best treated as a colocalization SIGNAL CHECK rather than a
    rigorous formal coloc (which requires full cis-association statistics).
This limitation is reflected in the 'note' column of coloc_pp4.tsv.
"""

from __future__ import annotations

import csv
import json
import math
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

# ──────────────────────────────────────────────────────────────────────────────
# Paths
# ──────────────────────────────────────────────────────────────────────────────
_REPO = Path(__file__).resolve().parent.parent.parent
_M7   = _REPO / "results" / "M7_genetic_anchor"

# EXPLORATORY-ONLY output. This module's PP4 is not a valid colocalization (see the
# module docstring), so its output is written to the _exploratory_not_used/ directory and
# is NEVER ingested into genetic_anchor_master.tsv. The manuscript states only that
# "colocalization was not performed".
_EXPLORATORY = _M7 / "_exploratory_not_used"
COLOC_TSV  = _EXPLORATORY / "coloc_pp4.tsv"
MASTER_TSV = _M7 / "genetic_anchor_master.tsv"

# ──────────────────────────────────────────────────────────────────────────────
# Constants
# ──────────────────────────────────────────────────────────────────────────────
GTEX_API = "https://gtexportal.org/api/v2"
GWAS_API = "https://www.ebi.ac.uk/gwas/summary-statistics/api"

# Priors (Giambartolomei 2014 defaults)
P1  = 1e-4   # prior probability SNP is causal for trait 1 only
P2  = 1e-4   # prior probability SNP is causal for trait 2 only
P12 = 1e-5   # prior probability SNP is causal for both traits

# Prior effect-size variances (Wakefield W)
W_GWAS = 0.04     # 0.2^2, conservative for log-OR binary trait GWAS
W_EQTL = 0.0625  # 0.25^2, standard for normalized eQTL effect (NES / log-fold)

# GTEx v8 sample sizes (from tissueSiteDetail API; documented in eqtl_annotation.py)
GTEX_N: Dict[str, int] = {
    "Brain_Cerebellar_Hemisphere":               175,
    "Brain_Cerebellum":                          209,
    "Brain_Caudate_basal_ganglia":               194,
    "Brain_Nucleus_accumbens_basal_ganglia":      202,
    "Brain_Hippocampus":                         165,
    "Brain_Amygdala":                            129,
    "Brain_Hypothalamus":                        170,
    "Brain_Anterior_cingulate_cortex_BA24":      147,
    "Brain_Frontal_Cortex_BA9":                  175,
    "Brain_Cortex":                              205,
    "Brain_Putamen_basal_ganglia":               170,
    "Brain_Spinal_cord_cervical_c-1":            126,
    "Brain_Substantia_nigra":                    114,
}

# GWAS study accession (Levey et al. 2021, MDD, with full summary statistics)
MDD_GWAS_STUDY = "GCST009979"

# Coloc region: GWAS locus ± FLANK_BP
FLANK_BP = 200_000


# ──────────────────────────────────────────────────────────────────────────────
# Pure mathematical functions (no I/O, unit-testable)
# ──────────────────────────────────────────────────────────────────────────────

def _inv_norm(p: float) -> float:
    """Inverse normal CDF approximation (Abramowitz & Stegun 26.2.17).

    Returns z such that Phi(z) = p.  Error < 4.5e-4 for 0 < p < 1.
    """
    if p <= 0.0:
        return -math.inf
    if p >= 1.0:
        return math.inf
    if p < 0.5:
        sign = -1.0
        q = p
    else:
        sign = 1.0
        q = 1.0 - p
    t = math.sqrt(-2.0 * math.log(q))
    c0, c1, c2 = 2.515517, 0.802853, 0.010328
    d1, d2, d3 = 1.432788, 0.189269, 0.001308
    z = t - (c0 + c1 * t + c2 * t * t) / (1.0 + d1 * t + d2 * t * t + d3 * t * t * t)
    return sign * z


def _z_from_p_beta(p: float, beta: float) -> float:
    """Derive Z-score from two-sided p-value and sign of beta.

    Uses: |z| = |Phi^{-1}(p/2)|, then assign sign from beta.
    Clamps p to [1e-300, 1-1e-15] to avoid numeric issues.
    """
    p_clamped = max(1e-300, min(p, 1.0 - 1e-15))
    abs_z = abs(_inv_norm(p_clamped / 2.0))
    return abs_z if beta >= 0.0 else -abs_z


def _log_wakefield_abf(z: float, se: float, W: float) -> float:
    """Log Approximate Bayes Factor for one SNP (Wakefield 2009).

    log(ABF) = 0.5 * log(se² / (se² + W)) + 0.5 * W * z² / (se² + W)

    Parameters
    ----------
    z  : Z-score (beta / se)
    se : standard error of the effect estimate
    W  : prior variance of the true effect size
    """
    r = W / (W + se * se)
    return 0.5 * math.log(1.0 - r) + 0.5 * r * z * z


def parse_gtex_variant(variant_id: str) -> Tuple[str, int]:
    """Parse a GTEx variantId string into (chrom, pos).

    Expected format: chrN_POS_REF_ALT_b38  (e.g. chr3_136938110_T_A_b38).

    Returns
    -------
    (chrom, pos) where chrom has the 'chr' prefix stripped, e.g. '3' or 'X'.

    Raises
    ------
    ValueError if the format is not recognised.
    """
    parts = variant_id.split("_")
    if len(parts) < 2 or not parts[0].startswith("chr"):
        raise ValueError(f"Unrecognised GTEx variantId format: '{variant_id}'")
    chrom = parts[0][3:]   # strip 'chr'
    try:
        pos = int(parts[1])
    except ValueError:
        raise ValueError(f"Cannot parse position from variantId: '{variant_id}'")
    return chrom, pos


def coloc_abf(
    z_gwas: List[float],
    z_eqtl: List[float],
    maf: List[float],
    n_gwas: int,
    n_eqtl: int,
    W_gwas: float = W_GWAS,
    W_eqtl: float = W_EQTL,
    p1: float = P1,
    p2: float = P2,
    p12: float = P12,
) -> Dict:
    """Wakefield ABF colocalization (Giambartolomei et al. 2014).

    Computes the five posterior probabilities PP0..PP4 for configurations:
      PP0 — neither trait has a causal variant in this locus
      PP1 — only trait 1 (GWAS) has a causal variant
      PP2 — only trait 2 (eQTL) has a causal variant
      PP3 — both traits have causal variants, but DISTINCT ones
      PP4 — both traits share a single causal variant

    Parameters
    ----------
    z_gwas  : Z-scores for each SNP in the locus (GWAS)
    z_eqtl  : Z-scores for each SNP in the locus (eQTL)
    maf     : Minor allele frequency for each SNP (currently unused in ABF
              computation, kept for API completeness; standard Wakefield ABF
              does not require MAF directly).
    n_gwas  : GWAS sample size (used to derive SE from Z-score approximation)
    n_eqtl  : eQTL sample size
    W_gwas  : prior effect-size variance for GWAS (default 0.04)
    W_eqtl  : prior effect-size variance for eQTL (default 0.0625)
    p1, p2, p12 : coloc priors (Giambartolomei 2014 defaults)

    Returns
    -------
    dict with keys: pp0, pp1, pp2, pp3, pp4, n_snps

    Notes
    -----
    SE estimation:
      We do not have sample size per-SNP, so we use the approximation
      se ≈ 1 / sqrt(N) for quantitative traits, which is suitable when
      |Z| = |beta| / se.  For a more precise estimate one would need MAF:
        se ≈ 1 / sqrt(2 * N * MAF * (1 - MAF))
      but this requires reliable MAF from both datasets.
      Using se = 1/sqrt(N) is conservative and consistent with the
      Wakefield derivation for the limiting case of large N.
    """
    n = len(z_gwas)
    if n == 0:
        raise ValueError("z_gwas must not be empty")
    if len(z_eqtl) != n or len(maf) != n:
        raise ValueError(
            f"z_gwas, z_eqtl, maf must have equal length; "
            f"got {n}, {len(z_eqtl)}, {len(maf)}"
        )

    # SE approximation: se ≈ 1 / sqrt(N)
    se_gwas  = 1.0 / math.sqrt(n_gwas)
    se_eqtl  = 1.0 / math.sqrt(n_eqtl)

    # Per-SNP log(ABF)
    lbf1 = [_log_wakefield_abf(z, se_gwas,  W_gwas) for z in z_gwas]
    lbf2 = [_log_wakefield_abf(z, se_eqtl,  W_eqtl) for z in z_eqtl]

    # Log sums needed for each configuration (log-sum-exp for numeric stability)
    def _log_sum_exp(lvals: List[float]) -> float:
        if not lvals:
            return -math.inf
        mx = max(lvals)
        if math.isinf(mx) and mx < 0:
            return -math.inf
        return mx + math.log(sum(math.exp(v - mx) for v in lvals))

    lH1 = _log_sum_exp(lbf1)         # log sum ABF_GWAS
    lH2 = _log_sum_exp(lbf2)         # log sum ABF_eQTL
    lH4 = _log_sum_exp([a + b for a, b in zip(lbf1, lbf2)])  # log sum ABF_GWAS * ABF_eQTL

    # Log prior weights for the 5 hypotheses (Giambartolomei et al. 2014 Table 1):
    #   H0: no association with either trait       prior ∝ 1
    #   H1: only GWAS causal variant               prior ∝ n * p1
    #   H2: only eQTL causal variant               prior ∝ n * p2
    #   H3: both have causal variants, DISTINCT    prior ∝ n*(n-1) * p1 * p2
    #   H4: single shared causal variant           prior ∝ n * p12
    # Unnormalized log posteriors (ABF of H0 = 1, so log = 0):
    lnH0 = 0.0
    lnH1 = math.log(n * p1)         + lH1
    lnH2 = math.log(n * p2)         + lH2
    lnH3 = math.log(n * (n - 1) * p1 * p2) + lH1 + lH2
    lnH4 = math.log(n * p12)        + lH4

    # Normalise to get posteriors
    log_posts = [lnH0, lnH1, lnH2, lnH3, lnH4]
    mx = max(log_posts)
    unnorm = [math.exp(v - mx) for v in log_posts]
    total = sum(unnorm)
    pp0, pp1, pp2, pp3, pp4 = [u / total for u in unnorm]

    return {
        "pp0":    pp0,
        "pp1":    pp1,
        "pp2":    pp2,
        "pp3":    pp3,
        "pp4":    pp4,
        "n_snps": n,
    }


# ──────────────────────────────────────────────────────────────────────────────
# Network helpers
# ──────────────────────────────────────────────────────────────────────────────

def _http_get(url: str, retries: int = 3) -> dict:
    """HTTP GET JSON with retries."""
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=_SSL_CTX)
    )
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"Accept": "application/json"})
            with opener.open(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError as exc:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise RuntimeError(f"HTTP GET failed for {url}: {exc}") from exc
    return {}


def _fetch_gwas_snps(chrom: str, bp_lower: int, bp_upper: int, study: str) -> List[Dict]:
    """Fetch GWAS SNPs from GWAS Catalog Summary Statistics API.

    Returns list of dicts with keys: rsid, pos, beta, p_value, eaf.
    Only returns SNPs where both beta AND p_value are non-null.
    Paginates automatically (size=1000 per page).
    """
    results: List[Dict] = []
    page_url = (
        f"{GWAS_API}/chromosomes/{chrom}/associations"
        f"?bp_lower={bp_lower}&bp_upper={bp_upper}"
        f"&study_accession={study}&size=1000"
    )
    seen_urls: set = set()

    while page_url and page_url not in seen_urls:
        seen_urls.add(page_url)
        try:
            data = _http_get(page_url)
        except Exception as exc:
            print(f"    GWAS API error: {exc}")
            break

        assocs = data.get("_embedded", {}).get("associations", {})
        for v in assocs.values():
            beta = v.get("beta")
            p = v.get("p_value")
            rsid = v.get("variant_id")
            pos = v.get("base_pair_location")
            eaf = v.get("effect_allele_frequency")
            if beta is not None and p is not None and rsid and pos is not None:
                results.append({
                    "rsid":  rsid,
                    "pos":   int(pos),
                    "beta":  float(beta),
                    "p":     float(p),
                    "eaf":   float(eaf) if eaf is not None else float("nan"),
                })

        next_href = data.get("_links", {}).get("next", {}).get("href")
        page_url = next_href or None

    return results


def _fetch_eqtl_snps(gencode_id: str, tissue: str) -> List[Dict]:
    """Fetch nominally significant eQTL SNPs from GTEx v8 public API.

    Returns list of dicts with keys: rsid, pos, beta (NES), p_value.

    NOTE: GTEx singleTissueEqtl returns ONLY nominally significant pairs,
    not all cis-variants. This is a limitation for formal coloc.
    """
    results: List[Dict] = []
    page = 0
    while True:
        url = (
            f"{GTEX_API}/association/singleTissueEqtl"
            f"?gencodeId={urllib.parse.quote(gencode_id)}"
            f"&tissueSiteDetailId={urllib.parse.quote(tissue)}"
            f"&datasetId=gtex_v8&itemsPerPage=250&page={page}"
        )
        try:
            data = _http_get(url)
        except Exception as exc:
            print(f"    GTEx API error: {exc}")
            break

        hits = data.get("data", [])
        for h in hits:
            rsid = h.get("snpId")
            pos  = h.get("pos")
            nes  = h.get("nes")   # normalized effect size = beta
            pval = h.get("pValue")
            if rsid and pos is not None and nes is not None and pval is not None:
                results.append({
                    "rsid":  rsid,
                    "pos":   int(pos),
                    "beta":  float(nes),
                    "p":     float(pval),
                })

        paging = data.get("paging_info", {})
        n_pages = paging.get("numberOfPages", 0)
        page += 1
        if page >= n_pages or len(hits) == 0:
            break

    return results


def _resolve_gencode_id(symbol: str) -> Optional[str]:
    """Resolve versioned gencodeId for a gene symbol in GTEx v26."""
    url = (
        f"{GTEX_API}/reference/gene"
        f"?geneId={urllib.parse.quote(symbol)}"
        f"&gencodeVersion=v26"
        f"&genomeBuild=GRCh38%2Fhg38"
    )
    try:
        data = _http_get(url)
        hits = data.get("data", [])
        if hits:
            return hits[0].get("gencodeId")
    except Exception:
        pass
    return None


# ──────────────────────────────────────────────────────────────────────────────
# Per-locus coloc runner
# ──────────────────────────────────────────────────────────────────────────────

def run_locus_coloc(
    locus_name: str,
    gene: str,
    level: str,             # "lncRNA" or "host"
    disorder: str,
    gwas_chrom: str,
    gwas_start: int,
    gwas_end: int,
    eqtl_gencode_id: str,
    eqtl_tissue: str,
    n_gwas: int,
    n_eqtl: int,
    gwas_study: str = MDD_GWAS_STUDY,
    flank: int = FLANK_BP,
) -> Dict:
    """Run Wakefield coloc for one locus.

    Returns a result dict with keys:
      locus, gene, level, disorder, n_shared_snps, pp3, pp4, feasible, note
    """
    result_base = {
        "locus":         locus_name,
        "gene":          gene,
        "level":         level,
        "disorder":      disorder,
        "n_shared_snps": 0,
        "pp3":           float("nan"),
        "pp4":           float("nan"),
        "feasible":      False,
        "note":          "",
    }

    print(f"\n  [{locus_name}] Fetching GWAS SNPs (chr{gwas_chrom}:{gwas_start - flank}-{gwas_end + flank})...")
    gwas_snps = _fetch_gwas_snps(
        gwas_chrom,
        gwas_start - flank,
        gwas_end   + flank,
        gwas_study,
    )
    print(f"  [{locus_name}] GWAS SNPs retrieved: {len(gwas_snps)}")
    if not gwas_snps:
        result_base["note"] = (
            f"GWAS Catalog SS API returned 0 SNPs for study {gwas_study} "
            f"at chr{gwas_chrom}:{gwas_start - flank}-{gwas_end + flank}"
        )
        return result_base

    print(f"  [{locus_name}] Fetching eQTL SNPs ({eqtl_tissue}, gencodeId={eqtl_gencode_id})...")
    eqtl_snps = _fetch_eqtl_snps(eqtl_gencode_id, eqtl_tissue)
    print(f"  [{locus_name}] eQTL SNPs retrieved (sig only): {len(eqtl_snps)}")
    if not eqtl_snps:
        result_base["note"] = (
            f"GTEx API returned 0 significant eQTL pairs for "
            f"{eqtl_gencode_id} in {eqtl_tissue}"
        )
        return result_base

    # Intersect on rsID
    gwas_by_rsid = {s["rsid"]: s for s in gwas_snps}
    eqtl_by_rsid = {s["rsid"]: s for s in eqtl_snps}
    shared_rsids  = set(gwas_by_rsid.keys()) & set(eqtl_by_rsid.keys())
    n_shared = len(shared_rsids)
    result_base["n_shared_snps"] = n_shared
    print(f"  [{locus_name}] Shared SNPs (rsID intersection): {n_shared}")

    MIN_SNPS = 20
    if n_shared < MIN_SNPS:
        result_base["note"] = (
            f"Insufficient shared SNPs for reliable coloc: "
            f"only {n_shared} shared (need ≥ {MIN_SNPS}). "
            f"GTEx API is restricted to nominally significant eQTL pairs; "
            f"full cis-association scan not available via public API."
        )
        return result_base

    # Build parallel arrays
    shared_list = sorted(shared_rsids)
    z_gwas  = []
    z_eqtl  = []
    maf_arr = []
    for rsid in shared_list:
        g = gwas_by_rsid[rsid]
        e = eqtl_by_rsid[rsid]
        zg = _z_from_p_beta(g["p"], g["beta"])
        ze = _z_from_p_beta(e["p"], e["beta"])
        z_gwas.append(zg)
        z_eqtl.append(ze)
        maf_arr.append(g["eaf"] if not math.isnan(g.get("eaf", float("nan"))) else 0.3)

    # Run coloc
    try:
        cres = coloc_abf(
            z_gwas, z_eqtl, maf_arr,
            n_gwas=n_gwas, n_eqtl=n_eqtl,
        )
    except Exception as exc:
        result_base["note"] = f"coloc_abf failed: {exc}"
        return result_base

    result_base["feasible"]      = True
    result_base["pp3"]           = round(cres["pp3"], 4)
    result_base["pp4"]           = round(cres["pp4"], 4)
    result_base["n_shared_snps"] = n_shared
    result_base["note"] = (
        "Approximate coloc: GTEx API provides only nominally significant eQTL "
        "pairs, not full cis-scan. PP4 may be biased; interpret as signal check."
    )
    return result_base


# ──────────────────────────────────────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────────────────────────────────────

def main() -> None:
    """Run coloc for NCK1-DT × MDD and MEF2C × MDD; write results."""
    print("=" * 70)
    print("Task 7 STRETCH: Wakefield ABF colocalization")
    print("=" * 70)

    # ── Locus definitions ────────────────────────────────────────────────────
    # From gwas_loci_MDD.tsv:
    #   NCK1-DT: chr3:136681578-136765048 (lead rs6795372)
    #   MEF2C:   chr5:88249501-88919777   (lead rs3814424)
    #
    # GTEx gene IDs (from eqtl_annotation.py):
    #   NCK1-DT → GTEx calls it NCK1-AS1 → ENSG00000239213.5
    #   MEF2C              → ENSG00000081189.15
    #
    # Best brain tissues (highest N, has eQTL):
    #   NCK1-DT: Brain_Cerebellar_Hemisphere (n=175, MAF=0.32 independent eQTL)
    #   MEF2C:   Brain_Cerebellum (n=209, has sig pairs)

    print("\nResolving gencodeIds from GTEx API...")
    gencode_nck1_as1 = _resolve_gencode_id("NCK1-AS1") or "ENSG00000239213.5"
    gencode_mef2c    = _resolve_gencode_id("MEF2C")    or "ENSG00000081189.15"
    print(f"  NCK1-AS1 (=NCK1-DT in GTEx): {gencode_nck1_as1}")
    print(f"  MEF2C:                         {gencode_mef2c}")

    loci = [
        {
            "locus_name":       "NCK1-DT",
            "gene":             "NCK1-DT",
            "level":            "lncRNA",
            "disorder":         "MDD",
            "gwas_chrom":       "3",
            "gwas_start":       136681578,
            "gwas_end":         136765048,
            "eqtl_gencode_id":  gencode_nck1_as1,
            "eqtl_tissue":      "Brain_Cerebellar_Hemisphere",
            "n_gwas":           170_756,   # Levey 2021 MDD: 59,851 cases + 113,154 controls
            "n_eqtl":           GTEX_N["Brain_Cerebellar_Hemisphere"],
        },
        {
            "locus_name":       "MEF2C",
            "gene":             "MEF2C",
            "level":            "host",
            "disorder":         "MDD",
            "gwas_chrom":       "5",
            "gwas_start":       88249501,
            "gwas_end":         88919777,
            "eqtl_gencode_id":  gencode_mef2c,
            "eqtl_tissue":      "Brain_Cerebellum",
            "n_gwas":           170_756,
            "n_eqtl":           GTEX_N["Brain_Cerebellum"],
        },
    ]

    rows = []
    for locus in loci:
        print(f"\n{'─'*60}")
        print(f"Running coloc for {locus['locus_name']} × {locus['disorder']}")
        res = run_locus_coloc(**locus)
        rows.append(res)
        print(f"  feasible={res['feasible']}, n_shared={res['n_shared_snps']}, "
              f"PP4={res['pp4']}, PP3={res['pp3']}")
        print(f"  note: {res['note'][:120]}")

    # ── Write coloc_pp4.tsv to the EXPLORATORY dir (never the active results) ──
    COLOC_TSV.parent.mkdir(parents=True, exist_ok=True)
    cols = ["locus", "gene", "level", "disorder", "n_shared_snps",
            "pp3", "pp4", "feasible", "note"]
    with open(COLOC_TSV, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=cols, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows)
    print(f"\nWrote {COLOC_TSV}  (EXPLORATORY — not used in the manuscript)")

    # ── Master table is NOT updated ──────────────────────────────────────────
    # The v7 honest downgrade removed every PP4 number from the manuscript, figures,
    # and supplementary tables. coloc PP4 is NOT a valid colocalization, so this output
    # is exploratory-only and is never written into genetic_anchor_master.tsv.
    print("\ngenetic_anchor_master.tsv is NOT modified (coloc is exploratory-only; "
          "the manuscript states colocalization was not performed).")

    # ── Summary ───────────────────────────────────────────────────────────────
    print("\n" + "=" * 70)
    print("Coloc summary:")
    for res in rows:
        tag = "FEASIBLE" if res["feasible"] else "INFEASIBLE"
        print(
            f"  [{tag}] {res['locus']} × {res['disorder']}:  "
            f"n_shared={res['n_shared_snps']},  "
            f"PP4={res['pp4']},  PP3={res['pp3']}"
        )
        print(f"          {res['note'][:100]}")
    print()
    print("INTERPRETATION:")
    print("  GTEx public API provides only nominally-significant eQTL pairs,")
    print("  not full cis-association statistics. Formal coloc (PP4) requires")
    print("  complete cis-scan data (available in GTEx v8 bulk download, ~30GB).")
    print("  These results are approximate signal checks, not rigorous coloc.")


def _update_master_coloc(coloc_rows: List[Dict]) -> None:
    """DISABLED (v7 honest downgrade): no longer mutates genetic_anchor_master.tsv.

    The earlier version of this function injected a `coloc_pp4` column into
    genetic_anchor_master.tsv. coloc PP4 here is NOT a valid colocalization (see the
    module docstring), and the manuscript states colocalization was not performed, so
    this function intentionally does nothing — the exploratory coloc output never enters
    the master table. Retained only so historical call sites are explicit no-ops.
    """
    print("  [skip] _update_master_coloc is disabled: coloc is exploratory-only and is "
          "NOT written into genetic_anchor_master.tsv.")
    return


if __name__ == "__main__":
    main()
