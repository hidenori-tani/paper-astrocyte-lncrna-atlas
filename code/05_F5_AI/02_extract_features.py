"""
F5 Multimodal feature extraction:
- RNA-FM sequence embeddings (640-dim, mean-pooled)
- Structure features (ViennaRNA: MFE, paired ratio, etc.)
- Sequence-based turnover proxies (GC content, length, k-mer freqs)
"""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import torch
from multimolecule import RnaTokenizer, RnaFmModel

INPUT_CSV = Path("data/intermediate/F5_training/lncRNA_sequences_panel.csv")
OUTPUT_DIR = Path("data/intermediate/F5_training")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def gc_content(seq):
    seq = seq.upper()
    if len(seq) == 0:
        return 0
    return (seq.count("G") + seq.count("C")) / len(seq)


def kmer_freqs(seq, k=3):
    """Return frequencies of all 4^k kmers."""
    seq = seq.upper().replace("T", "U").replace("N", "")
    bases = "ACGU"
    from itertools import product
    kmers = ["".join(p) for p in product(bases, repeat=k)]
    counts = {km: 0 for km in kmers}
    total = 0
    for i in range(len(seq) - k + 1):
        km = seq[i:i + k]
        if km in counts:
            counts[km] += 1
            total += 1
    if total == 0:
        return np.zeros(len(kmers))
    return np.array([counts[km] / total for km in kmers])


def structure_features(seq):
    """ViennaRNA MFE structure analysis."""
    try:
        import RNA
        seq_rna = seq.upper().replace("T", "U")[:1024]  # max 1024 for compatibility
        ss, mfe = RNA.fold(seq_rna)
        # paired ratio
        paired = ss.count("(") + ss.count(")")
        paired_ratio = paired / len(ss) if len(ss) > 0 else 0
        # mfe per nucleotide
        mfe_per_nt = mfe / len(seq_rna) if len(seq_rna) > 0 else 0
        return {
            "mfe": mfe,
            "mfe_per_nt": mfe_per_nt,
            "paired_ratio": paired_ratio,
            "structure_length": len(ss),
        }
    except ImportError:
        return {"mfe": 0, "mfe_per_nt": 0, "paired_ratio": 0, "structure_length": 0}
    except Exception as e:
        return {"mfe": 0, "mfe_per_nt": 0, "paired_ratio": 0, "structure_length": 0}


def main():
    df = pd.read_csv(INPUT_CSV)
    print(f"Loaded {len(df)} sequences")

    # 1. Sequence-based features
    print("\n[1] Computing sequence-based features...")
    df["gc_content"] = df["sequence"].apply(gc_content)
    df["seq_length_log"] = np.log1p(df["length"])

    # k-mer features (3-mer = 64 features)
    print("\n[2] Computing 3-mer features (64 features)...")
    kmer_data = np.array([kmer_freqs(s, k=3) for s in df["sequence"]])
    print(f"  k-mer matrix: {kmer_data.shape}")

    # 3. Structure features (ViennaRNA)
    print("\n[3] Computing ViennaRNA structure features...")
    struct_features = []
    for i, seq in enumerate(df["sequence"]):
        sf = structure_features(seq)
        struct_features.append(sf)
        if (i + 1) % 20 == 0:
            print(f"  progress: {i+1}/{len(df)}")
    struct_df = pd.DataFrame(struct_features)

    # 4. RNA-FM embeddings
    print("\n[4] Loading RNA-FM (multimolecule)...")
    tokenizer = RnaTokenizer.from_pretrained("multimolecule/rnafm")
    model = RnaFmModel.from_pretrained("multimolecule/rnafm")
    model.eval()
    # Try MPS for Apple silicon
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    model = model.to(device)
    print(f"  Device: {device}")

    print("\n[5] Extracting RNA-FM embeddings...")
    embeddings = []
    for i, seq in enumerate(df["sequence"]):
        seq_rna = seq.upper().replace("T", "U")
        # Truncate to 1022 (for special tokens)
        seq_rna = seq_rna[:1022]
        try:
            inputs = tokenizer(seq_rna, return_tensors="pt").to(device)
            with torch.no_grad():
                out = model(**inputs)
            # Mean pool over sequence (excluding special tokens)
            hidden = out.last_hidden_state.cpu().numpy()
            # exclude first/last (CLS/SEP) tokens
            emb = hidden[0, 1:-1].mean(axis=0)
            embeddings.append(emb)
        except Exception as e:
            print(f"  ! error at {i}: {e}")
            embeddings.append(np.zeros(640))
        if (i + 1) % 10 == 0:
            print(f"  progress: {i+1}/{len(df)} - last shape: {embeddings[-1].shape}")
        # Free GPU memory
        if (i + 1) % 5 == 0:
            if device == "mps":
                torch.mps.empty_cache()

    embeddings = np.array(embeddings)
    print(f"\n  Final embedding matrix: {embeddings.shape}")

    # 5. Save all features
    print("\n[6] Saving features...")
    np.save(OUTPUT_DIR / "rnafm_embeddings.npy", embeddings)
    np.save(OUTPUT_DIR / "kmer_features.npy", kmer_data)
    struct_df.to_csv(OUTPUT_DIR / "structure_features.csv", index=False)

    # Combined feature dataframe (excluding RNA-FM emb due to size)
    features_df = pd.concat([
        df[["symbol", "ensembl_gene", "class_label", "is_panNI", "length", "gc_content", "seq_length_log"]].reset_index(drop=True),
        struct_df.reset_index(drop=True),
    ], axis=1)
    features_df.to_csv(OUTPUT_DIR / "features_no_rnafm.csv", index=False)
    print(f"  Saved: {OUTPUT_DIR}/{{'rnafm_embeddings.npy', 'kmer_features.npy', 'structure_features.csv', 'features_no_rnafm.csv'}}")

    print("\n[7] Summary by class:")
    print(features_df.groupby("class_label")[["gc_content", "length", "mfe_per_nt", "paired_ratio"]].mean().round(3).to_string())


if __name__ == "__main__":
    main()
