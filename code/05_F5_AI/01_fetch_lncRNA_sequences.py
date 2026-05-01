"""
Fetch lncRNA sequences from Ensembl REST API for F5 training.

Strategy:
- Pan-NI core (positive class for DAA-specific): 25 lncRNAs
- Pan-NI core (positive class for global-DOWN): 10 lncRNAs
- Negative class (NOT in pan-NI, randomly sampled): 100 lncRNAs

Total: ~135 lncRNAs for MVP training.

Sequences truncated to first 1024nt for RNA-FM input.
"""
from pathlib import Path
import json
import subprocess
import time
import urllib.parse
import pandas as pd

OUTPUT_DIR = Path("data/intermediate/F5_training")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DAA_SPECIFIC = [
    # Strongly DAA-DOWN with sig padj
    "RMST", "LINC01515", "LINC02328", "MEF2C-AS1", "UFL1-AS1",
    "ZFHX4-AS1", "RASSF8-AS1",
]
GLOBAL_DOWN = [
    # DOWN in disease but not DAA-specific
    "LIFR-AS1", "ARHGAP5-AS1", "PTPRG-AS1", "RAP2C-AS1",
    "PAXBP1-AS1", "PKN2-AS1",
]
PAN_NI_CORE_DOWN = DAA_SPECIFIC + GLOBAL_DOWN + [
    "LINC02774", "LINC00174", "LINC00844", "FZD4-DT", "NCK1-DT",
    "ZFPM2-AS1", "GNA14-AS1", "LINC02256",
]
PAN_NI_CORE_UP = ["MIR4300HG", "DLEU2", "SNHG14", "NEAT1", "MEG3"]


def ensembl_get(endpoint, params=None, max_retries=3):
    base = "https://rest.ensembl.org"
    url = base + endpoint
    if params:
        qs = urllib.parse.urlencode(params)
        url = f"{url}?{qs}"
    for attempt in range(max_retries):
        try:
            r = subprocess.run(
                ["curl", "-sS", "--max-time", "30",
                 "-H", "Content-Type: application/json",
                 url],
                capture_output=True, text=True, check=True,
            )
            return json.loads(r.stdout)
        except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
            if attempt == max_retries - 1:
                raise
            time.sleep(1)


def get_gene_info(symbol):
    """Lookup gene by symbol."""
    try:
        return ensembl_get(f"/lookup/symbol/homo_sapiens/{symbol}")
    except Exception as e:
        return None


def get_canonical_transcript_seq(gene_id):
    """Get canonical transcript cDNA sequence."""
    try:
        # Get gene with transcripts
        gene = ensembl_get(f"/lookup/id/{gene_id}", {"expand": 1})
        if not gene:
            return None, None

        transcripts = gene.get("Transcript", [])
        if not transcripts:
            return None, None

        # Pick canonical or longest
        canonical = next((t for t in transcripts if t.get("is_canonical")), None)
        if canonical is None:
            canonical = max(transcripts, key=lambda t: t.get("length", 0))

        tx_id = canonical["id"]
        # Fetch sequence
        seq_data = ensembl_get(f"/sequence/id/{tx_id}", {"type": "cdna"})
        return tx_id, seq_data.get("seq", "")
    except Exception as e:
        print(f"  ! error for {gene_id}: {e}")
        return None, None


def main():
    rows = []
    print("=" * 60)
    print("Fetching lncRNA sequences from Ensembl")
    print("=" * 60)

    # Positive set: Pan-NI core
    targets = []
    for s in DAA_SPECIFIC:
        targets.append((s, "DAA_specific", 1))
    for s in GLOBAL_DOWN:
        targets.append((s, "Global_down", 1))
    for s in PAN_NI_CORE_UP:
        targets.append((s, "Pan_UP", 1))

    print(f"\n[1] Fetching {len(targets)} pan-NI lncRNAs...")
    for symbol, class_label, positive in targets:
        gene_info = get_gene_info(symbol)
        if not gene_info:
            print(f"  ! {symbol}: not found")
            continue
        gene_id = gene_info["id"]
        tx_id, seq = get_canonical_transcript_seq(gene_id)
        if seq:
            row = {
                "symbol": symbol,
                "ensembl_gene": gene_id,
                "ensembl_transcript": tx_id,
                "class_label": class_label,
                "is_panNI": positive,
                "length": len(seq),
                "sequence": seq[:1024],  # Truncate for RNA-FM
            }
            rows.append(row)
            print(f"  ✓ {symbol} ({gene_id}, len={len(seq)})")
        else:
            print(f"  ! {symbol}: no sequence")
        time.sleep(0.2)

    # Negative set: random non-pan-NI lncRNAs from HGNC
    print("\n[2] Fetching negative set (random HGNC lncRNAs)...")
    hgnc = pd.read_csv("data/external/hgnc_lncRNA.csv")
    negative_pool = hgnc[~hgnc["symbol"].isin(PAN_NI_CORE_DOWN + PAN_NI_CORE_UP)]
    negative_pool = negative_pool[negative_pool["ensembl_gene_id"].notna()]
    # Sample 100 with seed
    import random
    random.seed(42)
    sampled = negative_pool.sample(n=min(100, len(negative_pool)), random_state=42)

    successful_neg = 0
    for _, row in sampled.iterrows():
        if successful_neg >= 50:  # cap at 50 to save time
            break
        symbol = row["symbol"]
        gene_id = row["ensembl_gene_id"]
        tx_id, seq = get_canonical_transcript_seq(gene_id)
        if seq:
            rows.append({
                "symbol": symbol,
                "ensembl_gene": gene_id,
                "ensembl_transcript": tx_id,
                "class_label": "negative",
                "is_panNI": 0,
                "length": len(seq),
                "sequence": seq[:1024],
            })
            successful_neg += 1
            if successful_neg % 10 == 0:
                print(f"  progress: {successful_neg}")
        time.sleep(0.2)

    df = pd.DataFrame(rows)
    out = OUTPUT_DIR / "lncRNA_sequences_panel.csv"
    df.to_csv(out, index=False)
    print(f"\n[3] Saved: {out}")
    print(f"  Total: {len(df)} lncRNAs")
    print(f"  By class:\n{df['class_label'].value_counts().to_string()}")
    print(f"  Sequence length stats: median={df['length'].median():.0f}, max={df['length'].max()}, min={df['length'].min()}")


if __name__ == "__main__":
    main()
