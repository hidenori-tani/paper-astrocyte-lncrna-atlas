"""
Batch fetch sequences for expanded training labels.
Uses Ensembl REST POST endpoint for batches of 50.
"""
import json
import subprocess
import time
import urllib.parse
from pathlib import Path
import pandas as pd

LABELS_PATH = Path("data/intermediate/F5_training/lncRNA_labels_expanded.csv")
OUT_PATH = Path("data/intermediate/F5_training/lncRNA_sequences_expanded.csv")


def post_ensembl(endpoint, payload, max_retries=3):
    base = "https://rest.ensembl.org"
    url = base + endpoint
    body = json.dumps(payload)
    for attempt in range(max_retries):
        try:
            r = subprocess.run(
                ["curl", "-sS", "--max-time", "60",
                 "-X", "POST", "-H", "Content-Type: application/json",
                 "-H", "Accept: application/json",
                 url, "-d", body],
                capture_output=True, text=True, check=True,
            )
            data = json.loads(r.stdout)
            if isinstance(data, dict) and "error" in data:
                print(f"    API error: {data['error'][:200]}")
                if "rate limit" in data["error"].lower():
                    time.sleep(5)
                    continue
                return None
            return data
        except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
            if attempt == max_retries - 1:
                return None
            time.sleep(2)


def get_canonical_seq_batch(gene_ids, batch_size=20):
    """For each gene, fetch canonical transcript sequence."""
    all_seqs = {}
    for batch_start in range(0, len(gene_ids), batch_size):
        batch = gene_ids[batch_start:batch_start + batch_size]
        # First, batch lookup for transcript IDs
        lookup_payload = {"ids": batch, "expand": 1}
        result = post_ensembl("/lookup/id", lookup_payload)
        if not result:
            print(f"  ! Lookup failed for batch {batch_start}")
            continue

        # For each gene, pick canonical transcript
        canonical_tx = {}
        for gid in batch:
            gene = result.get(gid)
            if gene is None or not isinstance(gene, dict):
                continue
            txs = gene.get("Transcript", [])
            if not txs:
                continue
            canon = next((t for t in txs if t.get("is_canonical")), None)
            if canon is None:
                canon = max(txs, key=lambda t: t.get("length", 0))
            canonical_tx[gid] = canon["id"]

        # Now batch sequence fetch
        if canonical_tx:
            tx_ids = list(canonical_tx.values())
            seq_payload = {"ids": tx_ids, "type": "cdna"}
            seq_result = post_ensembl("/sequence/id", seq_payload)
            if seq_result and isinstance(seq_result, list):
                # Map back: tx_id -> seq via order
                for entry in seq_result:
                    tx_id = entry.get("id")
                    seq = entry.get("seq", "")
                    # Find which gene this belongs to
                    for gid, txid in canonical_tx.items():
                        if txid == tx_id:
                            all_seqs[gid] = (txid, seq)

        print(f"  progress: {batch_start + len(batch)}/{len(gene_ids)} - cumulative: {len(all_seqs)}")
        time.sleep(1.0)  # Rate limit
    return all_seqs


def main():
    df = pd.read_csv(LABELS_PATH)
    print(f"Labels to fetch: {len(df)}")

    # Some entries have ensembl_id directly (e.g. ENSG...) others may be symbols
    # Filter to those with proper Ensembl ID format
    df["ensembl_clean"] = df["ensembl_id"].apply(
        lambda x: x if (isinstance(x, str) and x.startswith("ENSG")) else None
    )
    valid = df[df["ensembl_clean"].notna()].copy()
    print(f"Valid Ensembl IDs: {len(valid)}")

    gene_ids = valid["ensembl_clean"].unique().tolist()
    print(f"Unique genes: {len(gene_ids)}")

    # Fetch sequences
    print("\nFetching sequences (batched)...")
    seqs = get_canonical_seq_batch(gene_ids, batch_size=20)
    print(f"\nFetched: {len(seqs)} / {len(gene_ids)}")

    # Build output
    rows = []
    for _, row in valid.iterrows():
        gid = row["ensembl_clean"]
        if gid in seqs:
            tx_id, seq = seqs[gid]
            rows.append({
                "ensembl_gene": gid,
                "ensembl_transcript": tx_id,
                "symbol": row["gene_symbol"],
                "class_label": row["class_label"],
                "is_panNI": row["is_panNI"],
                "log2FC": row["log2FC"],
                "padj": row["padj"],
                "length": len(seq),
                "sequence": seq[:1024],  # truncate for RNA-FM
            })

    out = pd.DataFrame(rows)
    out.to_csv(OUT_PATH, index=False)
    print(f"\nSaved: {OUT_PATH} ({len(out)} sequences)")
    print(f"By class:\n{out['class_label'].value_counts().to_string()}")
    print(f"Length stats: median={out['length'].median():.0f}, max={out['length'].max()}")


if __name__ == "__main__":
    main()
