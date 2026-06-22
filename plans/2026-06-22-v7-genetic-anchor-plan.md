# Astrocyte lncRNA atlas v7 — Genetic-Anchor Revision Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a human-genetics (GWAS × brain-eQTL) convergence layer + AD cross-cohort replication to the cross-disorder astrocyte lncRNA atlas, demote the weak F5 AI to supplement, and sharpen the narrative — so the paper clears the "computational-only / no causal evidence" desk-reject bar at a computational-friendly venue.

**Architecture:** Pure dry, public-data, $0. Existing differential-expression results (`results/M1/*.csv`) supply the pan-neuroinflammation (pan-NI) core lncRNA list. New code in `code/09_genetic_anchor/` resolves core-locus coordinates, intersects them with disorder GWAS loci, annotates brain eQTLs (GTEx/MetaBrain), runs lightweight overlap+enrichment (primary) and optional `coloc` (stretch). New code in `code/10_replication_AD/` replicates the AD pan-NI core in an independent AD snRNA-seq cohort. Manuscript source forks to `manuscript/v7_genetic_anchor/`.

**Tech Stack:** Python 3 (pandas, numpy, scipy, requests, matplotlib), mygene.info REST, GWAS Catalog REST, GTEx Portal API v2, pytest. Optional R `coloc` (stretch only).

**Design spec:** [2026-06-22-astrocyte-v7-genetic-anchor-design.md](../2026-06-22-astrocyte-v7-genetic-anchor-design.md)

**Success criteria (two-tier, pre-registered — design §6.2):**
- **Tier-1 (strong):** ≥3 core lncRNAs show GWAS-locus overlap + colocalizing brain eQTL (PP4>0.5) in ≥1 disorder → "genetically anchored" claim.
- **Tier-2 (fallback):** core loci significantly enriched near disorder GWAS loci + host-gene brain-eQTL evidence → "genetic contextualization" claim. **Never overclaim beyond the achieved tier.**

---

## File Structure

**Create:**
- `code/09_genetic_anchor/00_spike_feasibility.py` — M0 de-risk probe (one-shot)
- `code/09_genetic_anchor/build_core_loci.py` — core lncRNA + host-gene GRCh38 coordinates
- `code/09_genetic_anchor/fetch_gwas_loci.py` — genome-wide-significant loci for AD/ALS/MS/MDD
- `code/09_genetic_anchor/overlap_enrichment.py` — positional overlap + permutation enrichment
- `code/09_genetic_anchor/eqtl_annotation.py` — brain-eQTL lookup + GWAS-SNP concordance
- `code/09_genetic_anchor/coloc_stretch.py` — (stretch) coloc PP4
- `code/09_genetic_anchor/assemble_table.py` — master genetic-annotation table
- `code/09_genetic_anchor/tests/` — pytest for each pure function
- `code/10_replication_AD/fetch_cohort2.py`, `astro_lncrna_de.py`, `replication_test.py` + `tests/`
- `code/08_figures/fig4_genetic_anchor.py` — new main Figure 4
- `manuscript/v7_genetic_anchor/` — revised manuscript source (forked from v5_molneuro)
- `results/M7_genetic_anchor/`, `results/M7_replication/` — outputs

**Modify (in v7 fork only — never edit v5/v6 in place):**
- Abstract, Introduction, Results (new genetic-anchor section; F5 section shrunk), Discussion, Conclusion, figure legends, references.

**Convention:** `results/M1/*.csv` are read-only inputs. All new outputs go under `results/M7_*`. Commit after every task. The repo is a **nested git repo** — run all `git` from inside `research/paper-lncRNA-Brain/`.

---

## Phase M0 — Feasibility spike (de-risk external data BEFORE building)

### Task 1: One-shot feasibility probe

**Files:**
- Create: `code/09_genetic_anchor/00_spike_feasibility.py`
- Output: `results/M7_genetic_anchor/_spike_report.md`

- [ ] **Step 1: Write the probe script**

```python
"""M0 feasibility spike. Confirms each external source is reachable and returns
the expected shape for a SINGLE representative core lncRNA + host gene before we
build the full pipeline. Writes a human-readable report. Idempotent; GET-only."""
import json, sys, textwrap
import requests
from pathlib import Path

OUT = Path("results/M7_genetic_anchor"); OUT.mkdir(parents=True, exist_ok=True)
report = []

# 1) mygene: resolve a core lncRNA + host gene to GRCh38 coordinates
r = requests.get("https://mygene.info/v3/query",
                 params={"q": "MEF2C-AS1", "species": "human",
                         "fields": "symbol,ensembl.gene,genomic_pos_hg19,genomic_pos"},
                 timeout=30).json()
report.append(("mygene MEF2C-AS1", json.dumps(r, indent=2)[:800]))

# 2) GWAS Catalog REST: genome-wide-significant associations for one trait (MDD, EFO_0003761)
g = requests.get("https://www.ebi.ac.uk/gwas/rest/api/efoTraits/EFO_0003761/associations",
                 params={"size": 5}, timeout=60).json()
report.append(("GWAS Catalog EFO_0003761 assoc keys", str(list(g.get("_embedded", {}).keys()))))

# 3) GTEx Portal API v2: eQTL for one gene (MEF2C, ENSG00000081189) in Brain_Cortex
#    (gencodeId must include version; spike tries the unversioned lookup first)
gt = requests.get("https://gtexportal.org/api/v2/association/independentEqtl",
                  params={"gencodeId": "MEF2C", "tissueSiteDetailId": "Brain_Cortex"},
                  timeout=60)
report.append(("GTEx independentEqtl MEF2C status", f"{gt.status_code}; body[:400]={gt.text[:400]}"))

with open(OUT / "_spike_report.md", "w") as f:
    f.write("# M0 feasibility spike\n\n")
    for title, body in report:
        f.write(f"## {title}\n\n```\n{textwrap.shorten(body, 1500)}\n```\n\n")
print("spike done ->", OUT / "_spike_report.md")
```

- [ ] **Step 2: Run the probe**

Run: `cd research/paper-lncRNA-Brain && python3 code/09_genetic_anchor/00_spike_feasibility.py`
Expected: prints `spike done -> results/M7_genetic_anchor/_spike_report.md`, no traceback.

- [ ] **Step 3: Read the report and record decisions**

Open `results/M7_genetic_anchor/_spike_report.md`. Confirm: (a) mygene returns `genomic_pos` with chr/start/end; (b) GWAS Catalog returns an `associations` embedded list; (c) GTEx API returns 200 with eQTL records OR a clean empty result. **If GTEx v2 schema differs from the params above, record the working endpoint/params in the report — later tasks consume exactly what the spike confirmed.** If any source is unreachable, note the documented fallback (GWAS Catalog → published supplementary table; GTEx API → MetaBrain cortex eQTL flat file).

- [ ] **Step 4: Commit**

```bash
cd research/paper-lncRNA-Brain
git add code/09_genetic_anchor/00_spike_feasibility.py results/M7_genetic_anchor/_spike_report.md
git commit -m "spike(v7-genetic-anchor): confirm mygene/GWAS-Catalog/GTEx reachability + schemas"
```

---

## Phase M1 — Genetic-anchor analysis

### Task 2: Core-locus coordinate table

**Files:**
- Create: `code/09_genetic_anchor/build_core_loci.py`
- Test: `code/09_genetic_anchor/tests/test_build_core_loci.py`
- Input (read-only): `results/M1/4disease_DOWN_in_3plus.csv`, `results/M1/4disease_DOWN_in_all.csv`, `results/M1/4disease_UP_in_all.csv`
- Output: `results/M7_genetic_anchor/core_loci.tsv`

- [ ] **Step 1: Write the failing test** (pure parsing/assembly function, no network)

```python
# tests/test_build_core_loci.py
import pandas as pd
from code.genetic_anchor_build import assemble_core_table  # thin importable alias; see Step 3

def test_assemble_core_table_dedupes_and_tags_class():
    down3 = pd.DataFrame({"lncRNA": ["RMST", "LIFR-AS1"]})
    down_all = pd.DataFrame({"lncRNA": ["LIFR-AS1", "ARHGAP5-AS1"]})
    up_all = pd.DataFrame({"lncRNA": ["MIR4300HG"]})
    coords = {"RMST": ("12", 97424783, 97664406, "+", "ENSG_RMST"),
              "LIFR-AS1": ("5", 38502000, 38560000, "-", "ENSG_LIFRAS1"),
              "ARHGAP5-AS1": ("14", 32100000, 32140000, "+", "ENSG_AR"),
              "MIR4300HG": ("11", 0, 1, "+", "ENSG_MIR")}
    df = assemble_core_table(down3, down_all, up_all, coords)
    assert set(df["lncRNA"]) == {"RMST", "LIFR-AS1", "ARHGAP5-AS1", "MIR4300HG"}
    assert df.loc[df.lncRNA == "MIR4300HG", "direction"].iloc[0] == "up"
    assert df.loc[df.lncRNA == "RMST", "direction"].iloc[0] == "down"
    assert df["chr"].notna().all()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd research/paper-lncRNA-Brain && python3 -m pytest code/09_genetic_anchor/tests/test_build_core_loci.py -v`
Expected: FAIL (`ModuleNotFoundError` / `ImportError`).

- [ ] **Step 3: Implement**

Write `code/09_genetic_anchor/build_core_loci.py` with a pure `assemble_core_table(down3, down_all, up_all, coords)` that unions the lncRNA sets, tags `direction` (up for up_all members else down), and joins coordinates from `coords` (chr,start,end,strand,ensembl). Add a `resolve_coords(symbols)` that calls mygene.info (`/v3/query` then `/v3/gene`) to fill `coords`, and a `main()` that reads the three CSVs, resolves coordinates for core lncRNAs **and** their host genes (host list from design §4.1), writes `results/M7_genetic_anchor/core_loci.tsv`. Expose `assemble_core_table` via a top-level import shim `code/genetic_anchor_build.py` (`from code.genetic_anchor.build_core_loci import assemble_core_table`) OR adjust the test import to the real module path — keep import path consistent across all tasks.

- [ ] **Step 4: Run unit test + the real fetch**

Run: `python3 -m pytest code/09_genetic_anchor/tests/test_build_core_loci.py -v` → Expected: PASS
Run: `python3 code/09_genetic_anchor/build_core_loci.py` → Expected: writes `core_loci.tsv`; print row count == (core lncRNAs + host genes).

- [ ] **Step 5: Verify output shape**

Run: `python3 -c "import pandas as pd; d=pd.read_csv('results/M7_genetic_anchor/core_loci.tsv',sep='\t'); print(d.shape); assert d['chr'].notna().all(); print(d.head())"`
Expected: every row has a chromosome; no unresolved symbols (if any unresolved, the script must list them — resolve manually via mygene and add to a small override dict, do not drop silently).

- [ ] **Step 6: Commit**

```bash
git add code/09_genetic_anchor/build_core_loci.py code/09_genetic_anchor/tests/test_build_core_loci.py code/genetic_anchor_build.py results/M7_genetic_anchor/core_loci.tsv
git commit -m "feat(v7): core lncRNA + host-gene GRCh38 locus table"
```

### Task 3: GWAS significant-locus tables (AD/ALS/MS/MDD)

**Files:**
- Create: `code/09_genetic_anchor/fetch_gwas_loci.py`
- Test: `code/09_genetic_anchor/tests/test_fetch_gwas_loci.py`
- Output: `results/M7_genetic_anchor/gwas_loci_{AD,ALS,MS,MDD}.tsv`

EFO trait IDs: AD=`EFO_0000249`, ALS=`EFO_0000253`, MS=`EFO_0003885`, MDD=`EFO_0003761`.

**⚠️ M0 spike correction (2026-06-22):** the GWAS Catalog **REST `efoTraits/<EFO>/associations` endpoint is BROKEN (HTTP 404)**. Use the **Summary Statistics API** instead:
`GET https://www.ebi.ac.uk/gwas/summary-statistics/api/traits/<EFO>/associations?p_upper=5e-8&size=<N>` (paginate via the `_links.next.href`). The response `_embedded.associations` is a **dict-of-dicts** (keys "0","1",…) — iterate `.values()`, not as a list. Each value has `chromosome`, `base_pair_location`, `variant_id` (rsid), `p_value`. **Per-trait availability:** not every trait has harmonized summary statistics; if a trait returns 404/empty from the SumStats API, fall back to that trait's GWAS Catalog association **TSV download** (`https://www.ebi.ac.uk/gwas/api/search/downloads?q=<EFO>&...`) and parse `CHR_ID`,`CHR_POS`,`SNPS`,`P-VALUE`. Verify ≥1 GW-significant locus per disorder before continuing.

- [ ] **Step 1: Write the failing test** (pure locus-merge function)

```python
# tests/test_fetch_gwas_loci.py
from code.genetic_anchor.fetch_gwas_loci import merge_loci

def test_merge_loci_collapses_within_window():
    snps = [("1", 1_000_000, "rsA", 1e-9), ("1", 1_300_000, "rsB", 2e-10),
            ("1", 5_000_000, "rsC", 3e-9)]
    loci = merge_loci(snps, window=500_000)   # ±500kb → first two merge
    assert len(loci) == 2
    assert loci[0]["chr"] == "1" and loci[0]["start"] <= 1_000_000 <= loci[0]["end"]

def test_merge_loci_filters_subthreshold():
    snps = [("2", 10, "rsX", 1e-7)]           # > 5e-8 → dropped
    assert merge_loci(snps, window=500_000, pmax=5e-8) == []
```

- [ ] **Step 2: Run test → FAIL**

Run: `python3 -m pytest code/09_genetic_anchor/tests/test_fetch_gwas_loci.py -v` → Expected: FAIL (ImportError).

- [ ] **Step 3: Implement**

`merge_loci(snps, window=500_000, pmax=5e-8)`: drop SNPs with p>pmax, sort by chr/pos, merge SNPs within `window` into a locus dict `{chr,start,end,lead_rsid,min_p}`. `fetch_trait_loci(efo_id)`: page the GWAS Catalog **Summary Statistics API** `/gwas/summary-statistics/api/traits/<EFO>/associations?p_upper=5e-8&size=...` (follow `_links.next.href`), iterate `_embedded.associations.values()`, extract `(chromosome, base_pair_location, variant_id, p_value)`, call `merge_loci`. `main()` writes one TSV per disorder. **Fallback (per the M0 correction above):** if a trait's SumStats API is 404/empty, download that trait's GWAS Catalog association TSV (`/gwas/api/search/downloads?...`) and parse `CHR_ID`, `CHR_POS`, `SNPS`, `P-VALUE`.

- [ ] **Step 4: Run unit test + real fetch**

Run: `python3 -m pytest code/09_genetic_anchor/tests/test_fetch_gwas_loci.py -v` → PASS
Run: `python3 code/09_genetic_anchor/fetch_gwas_loci.py` → writes 4 TSVs; print per-disorder locus count.

- [ ] **Step 5: Sanity-check counts**

Run: `python3 -c "import pandas as pd,glob; [print(f, len(pd.read_csv(f,sep='\t'))) for f in sorted(glob.glob('results/M7_genetic_anchor/gwas_loci_*.tsv'))]"`
Expected: AD/ALS/MS each ≥ ~10 loci; MDD ≥ ~20. If any disorder returns 0, switch that disorder to the TSV-download fallback before proceeding.

- [ ] **Step 6: Commit**

```bash
git add code/09_genetic_anchor/fetch_gwas_loci.py code/09_genetic_anchor/tests/test_fetch_gwas_loci.py results/M7_genetic_anchor/gwas_loci_*.tsv
git commit -m "feat(v7): genome-wide-significant GWAS loci for AD/ALS/MS/MDD"
```

### Task 4: Positional overlap + permutation enrichment

**Files:**
- Create: `code/09_genetic_anchor/overlap_enrichment.py`
- Test: `code/09_genetic_anchor/tests/test_overlap_enrichment.py`
- Output: `results/M7_genetic_anchor/overlap_matrix.tsv`, `results/M7_genetic_anchor/enrichment_stats.json`

- [ ] **Step 1: Write the failing tests**

```python
# tests/test_overlap_enrichment.py
from code.genetic_anchor.overlap_enrichment import locus_overlaps, enrichment_pvalue

def test_locus_overlaps_true_when_inside_window():
    gene = {"chr": "5", "start": 38_502_000, "end": 38_560_000}
    loci = [{"chr": "5", "start": 38_400_000, "end": 38_600_000}]
    assert locus_overlaps(gene, loci, flank=100_000) is True

def test_locus_overlaps_false_other_chrom():
    gene = {"chr": "5", "start": 100, "end": 200}
    loci = [{"chr": "7", "start": 100, "end": 200}]
    assert locus_overlaps(gene, loci, flank=0) is False

def test_enrichment_pvalue_in_unit_interval():
    # 3/4 core overlap; background overlap prob ~0.1 → small p
    p = enrichment_pvalue(core_hits=3, core_n=4,
                          background_hit_fracs=[0.1]*999 + [0.9], n_perm=1000)
    assert 0.0 <= p <= 1.0
```

- [ ] **Step 2: Run → FAIL.** `python3 -m pytest code/09_genetic_anchor/tests/test_overlap_enrichment.py -v`

- [ ] **Step 3: Implement**

`locus_overlaps(gene, loci, flank)`: True if any locus on same chr with interval-overlap after expanding gene by `flank`. `build_background(core_loci, all_lncrna_loci, match_on=("chr","length_decile","expr_decile"))`: sample matched non-core lncRNAs (expression deciles from `results/M1` mean-expression if available, else length+chr only — document which). `enrichment_pvalue(core_hits, core_n, background_hit_fracs, n_perm)`: empirical p = fraction of permutations whose background overlap-count ≥ core overlap-count. `main()`: per disorder, compute the core×disorder overlap matrix and a permutation enrichment p (matched background), write `overlap_matrix.tsv` + `enrichment_stats.json`.

- [ ] **Step 4: Run tests → PASS; run real analysis.**

Run: `python3 -m pytest code/09_genetic_anchor/tests/test_overlap_enrichment.py -v` → PASS
Run: `python3 code/09_genetic_anchor/overlap_enrichment.py` → writes matrix + stats; print per-disorder enrichment p.

- [ ] **Step 5: Commit**

```bash
git add code/09_genetic_anchor/overlap_enrichment.py code/09_genetic_anchor/tests/test_overlap_enrichment.py results/M7_genetic_anchor/overlap_matrix.tsv results/M7_genetic_anchor/enrichment_stats.json
git commit -m "feat(v7): core-locus x GWAS overlap matrix + permutation enrichment"
```

### Task 5: Brain-eQTL annotation + GWAS-SNP concordance

**Files:**
- Create: `code/09_genetic_anchor/eqtl_annotation.py`
- Test: `code/09_genetic_anchor/tests/test_eqtl_annotation.py`
- Output: `results/M7_genetic_anchor/eqtl_annotation.tsv`

- [ ] **Step 1: Write the failing test** (pure concordance function; network mocked out)

```python
# tests/test_eqtl_annotation.py
from code.genetic_anchor.eqtl_annotation import snp_concordant

def test_snp_concordant_exact_match():
    assert snp_concordant(evariant=("5", 38_500_100), gwas_snps=[("5", 38_500_100)], window=0) is True

def test_snp_concordant_within_ld_window():
    assert snp_concordant(("5", 38_500_100), [("5", 38_550_000)], window=100_000) is True

def test_snp_concordant_false_far():
    assert snp_concordant(("5", 38_500_100), [("5", 40_000_000)], window=100_000) is False
```

- [ ] **Step 2: Run → FAIL.** `python3 -m pytest code/09_genetic_anchor/tests/test_eqtl_annotation.py -v`

- [ ] **Step 3: Implement**

`fetch_brain_eqtl(symbol_or_id)`: **per M0 spike corrections** — (1) first resolve the **versioned** GTEx gencodeId via `GET /api/v2/reference/gene?geneId=<symbol>&gencodeVersion=v26&genomeBuild=GRCh38/hg38` (unversioned IDs silently return 0 hits); (2) then query `/api/v2/association/independentEqtl?gencodeId=<ENSG…N>&tissueSiteDetailId=<brain tissue>` across all brain tissues with `genomeBuild=GRCh38/hg38`; return list of `{tissue, variant_id, chr, pos, gene_id, pval}` (empty list if none). **lncRNA coverage fallback (critical):** GTEx v8 uses GENCODE v26, so many astrocyte lncRNAs (e.g. LINC00174) are NOT in GTEx — for any core lncRNA absent from GTEx annotation, fall back to **MetaBrain cortex cis-eQTL flat-files** (download once, index by gene symbol/Ensembl). Record per gene which source supplied the eQTL. Expect sparse lncRNA-level hits → most genetic support will be host-gene-level (Tier-2; this is anticipated, not a failure). `snp_concordant(evariant, gwas_snps, window)`: True if any GWAS SNP on same chr within `window` bp (proxy for LD; document the window, default 100kb). `main()`: for each core lncRNA **and** its host gene, fetch brain eQTLs; for each disorder, flag `eqtl_present` and `eqtl_gwas_concordant` (eVariant concordant with a disorder GWAS SNP). Write `eqtl_annotation.tsv`. **Honest framing rule (design §4.1):** record at the gene level whether the eQTL is for the lncRNA itself vs the host gene — never report a host-gene eQTL as a lncRNA eQTL.

- [ ] **Step 4: Run tests → PASS; run real annotation.**

Run: `python3 -m pytest code/09_genetic_anchor/tests/test_eqtl_annotation.py -v` → PASS
Run: `python3 code/09_genetic_anchor/eqtl_annotation.py` → writes `eqtl_annotation.tsv`; print counts of lncRNA-level vs host-level eQTLs and concordant hits.

- [ ] **Step 5: Commit**

```bash
git add code/09_genetic_anchor/eqtl_annotation.py code/09_genetic_anchor/tests/test_eqtl_annotation.py results/M7_genetic_anchor/eqtl_annotation.tsv
git commit -m "feat(v7): brain-eQTL annotation + GWAS-SNP concordance (lncRNA vs host level)"
```

### Task 6: Assemble master genetic table + decide achieved Tier

**Files:**
- Create: `code/09_genetic_anchor/assemble_table.py`
- Test: `code/09_genetic_anchor/tests/test_assemble_table.py`
- Output: `results/M7_genetic_anchor/genetic_anchor_master.tsv`, `results/M7_genetic_anchor/TIER_DECISION.md`

- [ ] **Step 1: Write the failing test**

```python
# tests/test_assemble_table.py
from code.genetic_anchor.assemble_table import decide_tier

def test_tier1_when_three_coloc_hits():
    rows = [{"lncRNA": x, "gwas_overlap": True, "coloc_pp4": 0.8} for x in "abc"]
    assert decide_tier(rows, enrichment_sig=True)["tier"] == 1

def test_tier2_when_enrichment_only():
    rows = [{"lncRNA": "a", "gwas_overlap": True, "coloc_pp4": 0.0, "host_eqtl": True}]
    assert decide_tier(rows, enrichment_sig=True)["tier"] == 2

def test_tier0_when_nothing():
    rows = [{"lncRNA": "a", "gwas_overlap": False, "coloc_pp4": 0.0, "host_eqtl": False}]
    assert decide_tier(rows, enrichment_sig=False)["tier"] == 0
```

- [ ] **Step 2: Run → FAIL.** `python3 -m pytest code/09_genetic_anchor/tests/test_assemble_table.py -v`

- [ ] **Step 3: Implement**

`decide_tier(rows, enrichment_sig)`: Tier-1 if ≥3 lncRNAs with `gwas_overlap and coloc_pp4>0.5`; else Tier-2 if `enrichment_sig` and ≥1 row with `gwas_overlap and host_eqtl`; else Tier-0. `main()`: left-join `core_loci` + `overlap_matrix` + `eqtl_annotation` (+ `coloc` results if Task 8 ran, else `coloc_pp4=NA`), write `genetic_anchor_master.tsv`; call `decide_tier`, write `TIER_DECISION.md` stating the achieved tier and the exact claim language permitted at that tier (copy the two-tier wording from design §6.2).

- [ ] **Step 4: Run tests → PASS; assemble.**

Run: `python3 -m pytest code/09_genetic_anchor/tests/test_assemble_table.py -v` → PASS
Run: `python3 code/09_genetic_anchor/assemble_table.py` → writes master table + `TIER_DECISION.md`; **print the achieved tier.**

- [ ] **Step 5: Checkpoint — report Tier to user.**

Stop and report the achieved Tier + the master table summary to 先生 before drafting any manuscript claims. The Tier gates how strongly Results/Abstract may be worded.

- [ ] **Step 6: Commit**

```bash
git add code/09_genetic_anchor/assemble_table.py code/09_genetic_anchor/tests/test_assemble_table.py results/M7_genetic_anchor/genetic_anchor_master.tsv results/M7_genetic_anchor/TIER_DECISION.md
git commit -m "feat(v7): master genetic-anchor table + pre-registered tier decision"
```

### Task 7: (STRETCH) Full colocalization PP4

**Run only if Task 6 reached Tier-2 and time allows; skip silently to Task 8 if Tier-1 already met or data too heavy. Log the skip in `TIER_DECISION.md`.**

**Files:**
- Create: `code/09_genetic_anchor/coloc_stretch.py` (+ `tests/test_coloc_stretch.py`)
- Output: `results/M7_genetic_anchor/coloc_pp4.tsv`

- [ ] **Step 1:** Write a test for the pure input-builder `make_coloc_dataset(region_gwas, region_eqtl)` asserting it returns matched SNP vectors (same length, aligned positions).
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement: for each locus with both signals, download the GWAS region sumstats + GTEx all-pairs region, align SNPs, run `coloc.abf` via `rpy2`→R `coloc` (or the Python `pyfinemap`/`coloc` port if R unavailable), emit PP4. Update `assemble_table` inputs with `coloc_pp4`.
- [ ] **Step 4:** Run → PASS; produce `coloc_pp4.tsv`; re-run Task 6 `assemble_table.py` to refresh tier.
- [ ] **Step 5:** Commit `"feat(v7): optional coloc PP4 for dual-signal loci"`.

### Task 8: New main Figure 4 (genetic anchor)

**Files:**
- Create: `code/08_figures/fig4_genetic_anchor.py`
- Output: `manuscript/v7_genetic_anchor/figures/Fig4.pdf` (vector), `Fig4.png` (preview)

- [ ] **Step 1:** Write a smoke test `tests/test_fig4.py` asserting `build_fig4_dataframe(master_tsv)` returns a non-empty long-form frame with columns `{lncRNA, disorder, gwas_overlap, eqtl, coloc_pp4}`.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement a dot/heatmap: rows=core lncRNAs (ordered by total genetic support), cols=4 disorders; dot fill=overlap, ring=eQTL concordance, size/intensity=coloc PP4. Highlight convergent hits (e.g., MEF2C-AS1/MEF2C). Save **vector PDF** (`savefig('.pdf')`, no rasterization) per [reference_scholarone_figure_submission_tips].
- [ ] **Step 4:** Run → PASS; render PDF+PNG; open PNG to eyeball.
- [ ] **Step 5:** Commit `"feat(v7): main Figure 4 — genetic-anchor dotplot"`.

---

## Phase M2 — AD cross-cohort replication

### Task 9: Fetch independent AD snRNA-seq cohort

**Files:**
- Create: `code/10_replication_AD/fetch_cohort2.py`
- Output: `data/replication_AD/` (gitignored raw), `results/M7_replication/cohort2_meta.json`

**Primary cohort:** Mathys et al. 2023 (ROSMAP prefrontal cortex snRNA-seq) or Mathys 2019 (GSE138852) / Sadick 2022 (GSE167490) — pick the first that is **openly downloadable without controlled access** (the M0-style check is Step 1 here). **Fallback:** if no raw snRNA-seq is openly downloadable in budget, use a processed astrocyte pseudobulk matrix from a public AD resource and document the substitution in `cohort2_meta.json`.

- [ ] **Step 1:** Write `tests/test_fetch_cohort2.py` asserting `validate_cohort(adata_or_df)` raises if no astrocyte-marker genes (AQP4/GFAP/SLC1A2) are present.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement download + `validate_cohort`. Record n_cells, n_donors, source accession in `cohort2_meta.json`.
- [ ] **Step 4:** Run → PASS; print cohort meta.
- [ ] **Step 5:** Commit (code + meta json only; raw data is gitignored) `"feat(v7): fetch independent AD cohort for replication"`.

### Task 10: Astrocyte lncRNA DE in cohort 2

**Files:**
- Create: `code/10_replication_AD/astro_lncrna_de.py` (+ `tests/`)
- Output: `results/M7_replication/cohort2_astro_lncRNA_DE.csv`

- [ ] **Step 1:** Write test for pure `lncrna_filter(genes, annotation)` (keeps only GENCODE/HGNC lncRNA biotypes) on a synthetic gene list.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement: subset astrocytes (markers), DE (Wilcoxon at cell level + DESeq2 pseudobulk if donor metadata exists — mirror `code/03_cross_disease` methods exactly so it is comparable), restrict to lncRNAs, write DE CSV.
- [ ] **Step 4:** Run → PASS; run real DE; print n DE lncRNAs.
- [ ] **Step 5:** Commit `"feat(v7): astrocyte lncRNA DE in independent AD cohort"`.

### Task 11: Replication test of AD pan-NI core

**Files:**
- Create: `code/10_replication_AD/replication_test.py` (+ `tests/`)
- Output: `results/M7_replication/replication_summary.json`, `Supplementary_replication_table.tsv`

- [ ] **Step 1:** Write test for `replication_rate(discovery_core, replication_de, fdr=0.05)` → returns dict with `n_tested, n_concordant_direction, n_significant, rate`; verify on synthetic where 2/3 replicate.
- [ ] **Step 2:** Run → FAIL.
- [ ] **Step 3:** Implement: intersect AD pan-NI core (from `results/M1`) with cohort-2 DE; count concordant-direction and FDR<0.05; binomial p for direction concordance vs 0.5; write summary + table.
- [ ] **Step 4:** Run → PASS; **report replication rate to 先生 (checkpoint).**
- [ ] **Step 5:** Commit `"feat(v7): AD pan-NI core replication rate in independent cohort"`.

---

## Phase M3 — Manuscript revision (v7 fork)

### Task 12: Fork v7 source + lock harmonized numbers

**Files:**
- Create: `manuscript/v7_genetic_anchor/` (copy of `v5_molneuro/*.md`)
- Apply the v6_gene numeric corrections **into the source** (25 core, 103,781 astrocytes, MS=20,089) so v7 source is self-consistent (no build-time patching).

- [ ] **Step 1:** `cp -r manuscript/v5_molneuro manuscript/v7_genetic_anchor` (then delete F5/AI build artifacts not reused).
- [ ] **Step 2:** Grep-replace stale numbers in v7 source: `grep -rn "30-lncRNA\|97,692\|14,400\|15 effective" manuscript/v7_genetic_anchor/` → fix each to 25 / 103,781 / 20,089 / "13 donors". Verify zero remaining.
- [ ] **Step 3:** Commit `"chore(v7): fork v5 source, lock harmonized cohort/core numbers"`.

### Task 13: Write the genetic-anchor Results subsection + demote F5

**Files:**
- Modify: `manuscript/v7_genetic_anchor/05_results_molneuro.md`, `06_discussion_molneuro.md`, `07_figure_legends_*.md`

- [ ] **Step 1:** Insert a new Results subsection "Human genetics anchors the pan-neuroinflammation core" describing overlap/enrichment/eQTL(/coloc), worded **strictly at the achieved Tier** (read `TIER_DECISION.md`; if Tier-2, use "genetic contextualization", not "colocalization-proven").
- [ ] **Step 2:** Cut the F5 Results section to a 2–3 sentence pointer ("an exploratory multimodal analysis is provided as Supplementary Note S1"); move full F5 text + old Fig4 to `manuscript/v7_genetic_anchor/SUPP_noteS1_F5.md` and Supplementary Figure.
- [ ] **Step 3:** Renumber figures (new Fig4=genetic anchor; old Fig4→Supp); fix every in-text `Figure N` reference and legend. Grep to confirm no dangling references.
- [ ] **Step 4:** Commit `"feat(v7): genetic-anchor results section; demote F5 to Supplementary Note S1"`.

### Task 14: Sharpen thesis (Abstract / Intro / Discussion / Conclusion)

**Files:**
- Modify: `02_abstract_250w_molneuro.md`, `03_introduction_molneuro.md`, `06_discussion_molneuro.md`

- [ ] **Step 1:** Rewrite the thesis sentence in Abstract + Intro final paragraph to the design §4.4 wording; de-hedge claims that the genetic layer now supports; keep hedges where Tier limits.
- [ ] **Step 2:** Add a Discussion paragraph interpreting the genetic convergence + a limitations sentence on lncRNA-eQTL sparsity (honest framing).
- [ ] **Step 3:** Update references: add GWAS/eQTL source citations (Bellenguez 2022, van Rheenen 2021, IMSGC 2019, Howard 2019, GTEx 2020). **Each new PMID verified via EFetch before insertion** ([feedback_manuscript_reference_verification]). Renumber Vancouver citations.
- [ ] **Step 4:** Commit `"feat(v7): sharpen thesis around genetic convergence; add GWAS/eQTL refs"`.

### Task 15: QA gauntlet (the established 4-stage standard)

- [ ] **Step 1:** Run all pytest suites: `python3 -m pytest code/09_genetic_anchor code/10_replication_AD -v` → all PASS.
- [ ] **Step 2:** Reference audit — every new PMID EFetch-verified; Claude fact-check ×3 of the genetic-anchor section against the master table (no claim exceeds the data).
- [ ] **Step 3:** Three-party review (gpt / gemini / claude) + Codex adversarial review of the genetic-anchor section and code ([feedback_four_reviewer_codex_usage]). Fix all real findings.
- [ ] **Step 4:** Overclaim scan vs `TIER_DECISION.md` — confirm no Abstract/Results sentence claims above the achieved Tier.
- [ ] **Step 5:** Commit `"qa(v7): pytest + reference audit + 3-party/Codex review + overclaim scan"`.

---

## Phase M4 — Venue selection + submission package

### Task 16: Verify target venue (mandatory 3-step)

- [ ] **Step 1:** Shortlist computational-only-friendly venues for a descriptive genetics-anchored atlas. Run `python3 ~/claude-work/scripts/verify_journal_oa.py <ISSN>` for each; record is_oa/is_in_doaj/apc_prices in the conversation.
- [ ] **Step 2:** For the chosen venue, physically confirm the guidelines (Read repo PDF if present, else WebFetch the official author-guidelines page) and **quote** the OA/subscription/APC sentence. Per CLAUDE.md, do NOT tell 先生 "$0/hybrid/free" until both steps pass. (Re-verify even journals checked 2026-06-22 — OA status drifts.)
- [ ] **Step 3:** Present the verified venue + APC reality to 先生 for the go decision. Commit a `submission/07_<venue>_submission/DECISION.md` capturing the verification.

### Task 17: Build submission package

- [ ] **Step 1:** Build the venue-styled manuscript DOCX from v7 source (back up any existing DOCX first per [feedback_docx_manual_edit_no_overwrite]); assemble cover letter, figures (vector PDF/TIFF per venue), supplementary (incl. F5 Note S1), declarations.
- [ ] **Step 2:** Final physical pre-submission check ([feedback_final_check_verify_figures_and_limits]): grep guide PDF for word/abstract/reference/figure limits and confirm compliance; `pdftotext|grep` every figure PDF for stale terms; read the compiled submission PDF end to end.
- [ ] **Step 3:** Commit `"build(v7): <venue> submission package + final pre-submission checks"`. Hand the portal-input guide to 先生 (submission is 先生's manual step).

---

## Self-Review (run before handing off)

**Spec coverage:** design §4.1 genetic anchor → Tasks 2–8; §4.2 AD replication → Tasks 9–11; §4.3 F5 demotion → Task 13; §4.4 thesis → Task 14; §6.2 two-tier criteria → Task 6 `decide_tier` + Task 13/15 wording gates; §8 venue 3-step → Task 16; §9 QA → Task 15 + Task 17. No uncovered section.

**Placeholders:** external-data tasks (3,5,9) intentionally inspect-then-assert real schemas confirmed in the M0 spike (Task 1) rather than hardcoding uncertain formats — each names its concrete source, expected columns, and a documented fallback. Not open-ended TODOs.

**Type/name consistency:** `assemble_core_table`, `merge_loci`, `locus_overlaps`, `enrichment_pvalue`, `snp_concordant`, `decide_tier`, `replication_rate` are each defined once and consumed consistently; import path shim fixed in Task 2 Step 3 and reused.

**Risk note for executor:** Tasks 3/5/9 depend on live external resources; the M0 spike (Task 1) gates them. If the spike shows a source is down or a format changed, update that task's fetch to the documented fallback before continuing — do not fabricate data.
