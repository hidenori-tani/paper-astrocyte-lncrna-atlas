"""Extract features for expanded 500-lncRNA training set."""
from pathlib import Path
import gc
import numpy as np
import pandas as pd
import torch
from multimolecule import RnaTokenizer, RnaFmModel
import RNA

INPUT = Path("data/intermediate/F5_training/lncRNA_sequences_expanded.csv")
OUT_DIR = Path("data/intermediate/F5_training")


def gc_content(seq):
    seq = seq.upper()
    if len(seq) == 0: return 0
    return (seq.count("G") + seq.count("C")) / len(seq)


def kmer_freqs(seq, k=3):
    from itertools import product
    seq = seq.upper().replace("T", "U").replace("N", "")
    bases = "ACGU"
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
    try:
        seq_rna = seq.upper().replace("T", "U")[:1024]
        ss, mfe = RNA.fold(seq_rna)
        paired = ss.count("(") + ss.count(")")
        return {
            "mfe": mfe,
            "mfe_per_nt": mfe / len(seq_rna) if len(seq_rna) > 0 else 0,
            "paired_ratio": paired / len(ss) if len(ss) > 0 else 0,
            "structure_length": len(ss),
        }
    except Exception:
        return {"mfe": 0, "mfe_per_nt": 0, "paired_ratio": 0, "structure_length": 0}


def main():
    df = pd.read_csv(INPUT)
    print(f"Loaded {len(df)} sequences")

    # Basic features
    print("\n[1] Basic features...")
    df["gc_content"] = df["sequence"].apply(gc_content)
    df["seq_length_log"] = np.log1p(df["length"])

    # k-mer
    print("[2] k-mer features...")
    kmer_data = np.array([kmer_freqs(s, k=3) for s in df["sequence"]])

    # Structure
    print("[3] ViennaRNA structure (this takes time)...")
    struct_features = []
    for i, seq in enumerate(df["sequence"]):
        struct_features.append(structure_features(seq))
        if (i + 1) % 50 == 0:
            print(f"  progress: {i+1}/{len(df)}")
    struct_df = pd.DataFrame(struct_features)

    # RNA-FM embeddings
    print("\n[4] Loading RNA-FM...")
    tokenizer = RnaTokenizer.from_pretrained("multimolecule/rnafm")
    model = RnaFmModel.from_pretrained("multimolecule/rnafm").eval()
    device = "mps" if torch.backends.mps.is_available() else "cpu"
    model = model.to(device)
    print(f"  Device: {device}")

    print("[5] Extracting embeddings...")
    embeddings = []
    for i, seq in enumerate(df["sequence"]):
        seq_rna = seq.upper().replace("T", "U")[:1022]
        try:
            inputs = tokenizer(seq_rna, return_tensors="pt").to(device)
            with torch.no_grad():
                out = model(**inputs)
            emb = out.last_hidden_state.cpu().numpy()[0, 1:-1].mean(axis=0)
            embeddings.append(emb)
        except Exception as e:
            print(f"  ! err at {i}: {e}")
            embeddings.append(np.zeros(640))
        if (i + 1) % 50 == 0:
            print(f"  progress: {i+1}/{len(df)}")
        if (i + 1) % 20 == 0 and device == "mps":
            torch.mps.empty_cache()

    embeddings = np.array(embeddings)
    print(f"\n  Final: {embeddings.shape}")

    # Save
    np.save(OUT_DIR / "rnafm_embeddings_expanded.npy", embeddings)
    np.save(OUT_DIR / "kmer_features_expanded.npy", kmer_data)
    struct_df.to_csv(OUT_DIR / "structure_features_expanded.csv", index=False)

    feat_df = pd.concat([
        df[["ensembl_gene", "symbol", "class_label", "is_panNI", "length", "gc_content", "seq_length_log"]].reset_index(drop=True),
        struct_df.reset_index(drop=True),
    ], axis=1)
    feat_df.to_csv(OUT_DIR / "features_expanded.csv", index=False)
    print(f"\nSaved expanded features.")
    print(f"By class:\n{feat_df['class_label'].value_counts().to_string()}")
    print(f"\nFeature summary by class:\n{feat_df.groupby('class_label')[['gc_content', 'length', 'mfe_per_nt', 'paired_ratio']].mean().round(3).to_string()}")


if __name__ == "__main__":
    main()
