"""
Task 2 – Core-locus coordinate table (GRCh38).

Reads three input CSVs (lncRNA-symbol column = 'gene_symbol'), queries
mygene.info for GRCh38 coordinates, and writes
results/M7_genetic_anchor/core_loci.tsv.

Usage:
    python3 code/09_genetic_anchor/build_core_loci.py
"""
from __future__ import annotations

import time
from pathlib import Path
from typing import Any

import pandas as pd
import requests

# ── constants ─────────────────────────────────────────────────────────────────
INPUT_DIR = Path("results/M1")
OUTPUT_DIR = Path("results/M7_genetic_anchor")

INPUT_DOWN3 = INPUT_DIR / "4disease_DOWN_in_3plus.csv"
INPUT_DOWN_ALL = INPUT_DIR / "4disease_DOWN_in_all.csv"
INPUT_UP_ALL = INPUT_DIR / "4disease_UP_in_all.csv"

OUTPUT_TSV = OUTPUT_DIR / "core_loci.tsv"

# lncRNA symbol column in all three input CSVs
LNCRNA_COL = "gene_symbol"

# Design-specified host genes (sense partners of antisense/divergent core lncRNAs)
HOST_GENES = [
    "ARHGAP5", "UFL1", "NCK1", "RAP2C", "GNA14", "ZFHX4", "ZFPM2",
    "PKN2", "PAXBP1", "MEF2C", "RASSF8", "LIFR", "FZD4", "PTPRG",
]

MYGENE_QUERY_URL = "https://mygene.info/v3/query"
MYGENE_GENE_URL = "https://mygene.info/v3/gene/{}"

# Known symbol → Ensembl + GRCh38 coord overrides (hand-fixed where mygene fails).
# LINC00844: mygene has no genomic_pos; confirmed via Ensembl REST GRCh38.
# ZFHX4-AS1: mygene has no genomic_pos; confirmed via Ensembl REST GRCh38.
_COORD_OVERRIDES: dict[str, tuple[str, int, int, str, str]] = {
    # format: symbol -> (chr, start, end, strand, ensembl_id)
    "LINC00844": ("10", 58967778, 59066396, "+", "ENSG00000237949"),
    "ZFHX4-AS1": ("8",  76483936, 76698953, "-", "ENSG00000253661"),
}


# ── pure functions ─────────────────────────────────────────────────────────────

def assemble_core_table(
    down3: pd.DataFrame,
    down_all: pd.DataFrame,
    up_all: pd.DataFrame,
    coords: dict[str, tuple[Any, Any, Any, Any, Any]],
) -> pd.DataFrame:
    """Union lncRNA symbols; tag direction; join coordinates.

    Parameters
    ----------
    down3, down_all, up_all:
        DataFrames with a 'lncRNA' column (symbol strings).
    coords:
        {symbol: (chr, start, end, strand, ensembl_id)}

    Returns
    -------
    DataFrame with columns: lncRNA, direction, chr, start, end, strand, ensembl
    """
    # Build sets
    symbols_down: set[str] = set()
    for df in (down3, down_all):
        col = "lncRNA" if "lncRNA" in df.columns else df.columns[0]
        symbols_down.update(df[col].dropna().tolist())

    symbols_up: set[str] = set()
    if "lncRNA" in up_all.columns:
        symbols_up.update(up_all["lncRNA"].dropna().tolist())
    elif len(up_all.columns) > 0:
        symbols_up.update(up_all[up_all.columns[0]].dropna().tolist())

    all_symbols = symbols_down | symbols_up

    rows = []
    for sym in sorted(all_symbols):
        direction = "up" if sym in symbols_up else "down"
        coord = coords.get(sym)
        if coord:
            chr_, start, end, strand, ensembl = coord
        else:
            chr_, start, end, strand, ensembl = None, None, None, None, None
        rows.append({
            "lncRNA": sym,
            "direction": direction,
            "chr": chr_,
            "start": start,
            "end": end,
            "strand": strand,
            "ensembl": ensembl,
        })

    return pd.DataFrame(rows, columns=["lncRNA", "direction", "chr", "start", "end", "strand", "ensembl"])


def _parse_genomic_pos(pos: Any) -> tuple[str, int, int, str] | None:
    """Extract (chr, start, end, strand) from mygene genomic_pos field.

    genomic_pos can be a dict or a list of dicts (multiple assemblies).
    We want the GRCh38 entry (assembly = 'hg38' or no assembly key present
    when the endpoint already filters for GRCh38).
    """
    if not pos:
        return None
    # normalise to list
    entries = pos if isinstance(pos, list) else [pos]
    for entry in entries:
        if not isinstance(entry, dict):
            continue
        # mygene /v3 returns GRCh38 by default; assembly key may be absent
        assembly = entry.get("assembly", "")
        if assembly and assembly not in ("hg38", "GRCh38", ""):
            continue
        chr_ = str(entry.get("chr", "")).replace("chr", "")
        start = entry.get("start")
        end = entry.get("end")
        strand_raw = entry.get("strand", 0)
        strand = "+" if int(strand_raw) >= 0 else "-"
        if chr_ and start is not None and end is not None:
            return chr_, int(start), int(end), strand
    return None


def resolve_coords(
    symbols: list[str],
) -> tuple[dict[str, tuple[str, int, int, str, str]], list[str]]:
    """Query mygene.info to build coords dict for each symbol.

    Returns
    -------
    coords : {symbol: (chr, start, end, strand, ensembl_id)}
    unresolved : list of symbols that could not be mapped
    """
    coords: dict[str, tuple[str, int, int, str, str]] = {}
    unresolved: list[str] = []

    for sym in symbols:
        # Apply override first
        if sym in _COORD_OVERRIDES:
            coords[sym] = _COORD_OVERRIDES[sym]
            continue

        try:
            r = requests.get(
                MYGENE_QUERY_URL,
                params={
                    "q": sym,
                    "species": "human",
                    "fields": "symbol,ensembl.gene,genomic_pos",
                },
                timeout=30,
            )
            r.raise_for_status()
            data = r.json()
        except Exception as exc:
            print(f"  [WARN] mygene query failed for {sym!r}: {exc}")
            unresolved.append(sym)
            time.sleep(0.3)
            continue

        hits = data.get("hits", [])
        resolved = False
        for hit in hits:
            # Prefer exact symbol match (case-insensitive)
            hit_sym = (hit.get("symbol") or "").upper()
            if hit_sym != sym.upper():
                continue
            gpos = hit.get("genomic_pos")
            parsed = _parse_genomic_pos(gpos)
            if not parsed:
                continue
            chr_, start, end, strand = parsed
            # Get Ensembl gene ID
            ensembl_raw = hit.get("ensembl", {})
            if isinstance(ensembl_raw, list):
                ensembl_id = ensembl_raw[0].get("gene", "") if ensembl_raw else ""
            elif isinstance(ensembl_raw, dict):
                ensembl_id = ensembl_raw.get("gene", "")
            else:
                ensembl_id = str(ensembl_raw) if ensembl_raw else ""
            coords[sym] = (chr_, start, end, strand, ensembl_id)
            resolved = True
            break

        if not resolved:
            # Fallback: try /v3/gene/<id> if we have an Ensembl ID in first hit
            fallback_done = False
            for hit in hits[:3]:
                ensembl_raw = hit.get("ensembl", {})
                if isinstance(ensembl_raw, list):
                    eid = ensembl_raw[0].get("gene", "") if ensembl_raw else ""
                elif isinstance(ensembl_raw, dict):
                    eid = ensembl_raw.get("gene", "")
                else:
                    eid = ""
                if not eid:
                    continue
                try:
                    r2 = requests.get(
                        MYGENE_GENE_URL.format(eid),
                        params={"fields": "symbol,ensembl.gene,genomic_pos"},
                        timeout=30,
                    )
                    r2.raise_for_status()
                    gene_data = r2.json()
                    gpos = gene_data.get("genomic_pos")
                    parsed = _parse_genomic_pos(gpos)
                    if parsed:
                        chr_, start, end, strand = parsed
                        coords[sym] = (chr_, start, end, strand, eid)
                        fallback_done = True
                        break
                except Exception as exc2:
                    print(f"  [WARN] mygene gene/{eid} failed for {sym!r}: {exc2}")
                time.sleep(0.2)

            if not fallback_done:
                # Last resort: accept first hit regardless of symbol match
                for hit in hits[:1]:
                    gpos = hit.get("genomic_pos")
                    parsed = _parse_genomic_pos(gpos)
                    if parsed:
                        chr_, start, end, strand = parsed
                        ensembl_raw = hit.get("ensembl", {})
                        if isinstance(ensembl_raw, list):
                            eid = ensembl_raw[0].get("gene", "") if ensembl_raw else ""
                        elif isinstance(ensembl_raw, dict):
                            eid = ensembl_raw.get("gene", "")
                        else:
                            eid = ""
                        coords[sym] = (chr_, start, end, strand, eid)
                        print(f"  [INFO] {sym!r}: used first-hit fallback (hit symbol={hit.get('symbol')!r})")
                        fallback_done = True
                        break

            if not fallback_done:
                print(f"  [UNRESOLVED] {sym!r}: no usable hit in mygene response")
                unresolved.append(sym)

        time.sleep(0.15)  # polite rate-limit

    return coords, unresolved


# ── main ───────────────────────────────────────────────────────────────────────

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # ── read inputs ────────────────────────────────────────────────────────────
    down3_raw = pd.read_csv(INPUT_DOWN3)
    down_all_raw = pd.read_csv(INPUT_DOWN_ALL)
    up_all_raw = pd.read_csv(INPUT_UP_ALL)

    # lncRNA column is 'gene_symbol' in all three files
    def _symbols(df: pd.DataFrame) -> list[str]:
        return df[LNCRNA_COL].dropna().tolist()

    lncrna_symbols: list[str] = sorted(set(
        _symbols(down3_raw) + _symbols(down_all_raw) + _symbols(up_all_raw)
    ))

    print(f"Core lncRNAs: {len(lncrna_symbols)} symbols")
    print(f"Host genes:   {len(HOST_GENES)} symbols")
    all_symbols = lncrna_symbols + [g for g in HOST_GENES if g not in lncrna_symbols]
    print(f"Total to resolve: {len(all_symbols)}")

    # ── resolve coordinates ────────────────────────────────────────────────────
    print("\nQuerying mygene.info …")
    coords, unresolved = resolve_coords(all_symbols)
    print(f"\nResolved: {len(coords)}, Unresolved: {len(unresolved)}")
    if unresolved:
        print(f"UNRESOLVED SYMBOLS: {unresolved}")

    # ── build lncRNA rows ──────────────────────────────────────────────────────
    down3_df = pd.DataFrame({LNCRNA_COL: _symbols(down3_raw)}).rename(
        columns={LNCRNA_COL: "lncRNA"})
    down_all_df = pd.DataFrame({LNCRNA_COL: _symbols(down_all_raw)}).rename(
        columns={LNCRNA_COL: "lncRNA"})
    up_all_df = pd.DataFrame({LNCRNA_COL: _symbols(up_all_raw)}).rename(
        columns={LNCRNA_COL: "lncRNA"})

    lncrna_table = assemble_core_table(down3_df, down_all_df, up_all_df, coords)
    lncrna_table["kind"] = "lncRNA"

    # ── build host-gene rows ───────────────────────────────────────────────────
    host_rows = []
    for sym in HOST_GENES:
        coord = coords.get(sym)
        if coord:
            chr_, start, end, strand, ensembl = coord
        else:
            chr_, start, end, strand, ensembl = None, None, None, None, None
        host_rows.append({
            "lncRNA": sym,
            "direction": "host",
            "chr": chr_,
            "start": start,
            "end": end,
            "strand": strand,
            "ensembl": ensembl,
            "kind": "host",
        })
    host_table = pd.DataFrame(host_rows)

    # ── combine and write ──────────────────────────────────────────────────────
    combined = pd.concat([lncrna_table, host_table], ignore_index=True)

    # Unresolved symbols get blank chr (not silently dropped)
    for sym in unresolved:
        if sym not in combined["lncRNA"].values:
            combined = pd.concat([
                combined,
                pd.DataFrame([{"lncRNA": sym, "direction": "unknown",
                               "chr": None, "start": None, "end": None,
                               "strand": None, "ensembl": None, "kind": "unknown"}])
            ], ignore_index=True)

    combined.to_csv(OUTPUT_TSV, sep="\t", index=False)
    print(f"\nWrote {len(combined)} rows → {OUTPUT_TSV}")
    print(f"  lncRNA rows: {(combined['kind']=='lncRNA').sum()}")
    print(f"  host rows:   {(combined['kind']=='host').sum()}")
    if unresolved:
        print(f"  UNRESOLVED (chr=NaN): {unresolved}")


if __name__ == "__main__":
    main()
