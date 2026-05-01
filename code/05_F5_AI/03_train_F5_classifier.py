"""
F5 Multimodal MVP Classifier + Ablation Study

Tasks:
1. Pan-NI vs Negative: Can F5 separate pan-NI lncRNAs from random?
2. DAA-specific vs other pan-NI: Can F5 distinguish DAA-specific class?

Ablation: sequence-only (RNA-FM) vs full multimodal (RNA-FM + structure + turnover proxy)
"""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, classification_report
from sklearn.pipeline import Pipeline

DATA_DIR = Path("data/intermediate/F5_training")
OUTPUT_DIR = Path("results/M1")


def load_features():
    df = pd.read_csv(DATA_DIR / "features_no_rnafm.csv")
    rnafm = np.load(DATA_DIR / "rnafm_embeddings.npy")
    kmer = np.load(DATA_DIR / "kmer_features.npy")
    return df, rnafm, kmer


def evaluate_modality(name, X, y, n_splits=5, seed=42):
    """Cross-validated evaluation."""
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("clf", GradientBoostingClassifier(n_estimators=100, max_depth=3, random_state=seed)),
    ])
    aucs = cross_val_score(pipeline, X, y, cv=cv, scoring="roc_auc")
    accs = cross_val_score(pipeline, X, y, cv=cv, scoring="accuracy")
    return {
        "modality": name,
        "n_features": X.shape[1],
        "auc_mean": aucs.mean(),
        "auc_std": aucs.std(),
        "acc_mean": accs.mean(),
        "acc_std": accs.std(),
    }


def main():
    df, rnafm, kmer = load_features()
    print(f"Loaded: {len(df)} samples")
    print(f"RNA-FM: {rnafm.shape}, k-mer: {kmer.shape}")

    # Structure features
    struct_cols = ["mfe", "mfe_per_nt", "paired_ratio", "structure_length"]
    struct = df[struct_cols].values
    # Turnover proxies (sequence-based)
    turnover_cols = ["gc_content", "seq_length_log"]
    turnover = df[turnover_cols].values

    # ========== Task 1: Pan-NI vs Negative ==========
    print("\n" + "=" * 60)
    print("TASK 1: Pan-NI vs Negative (binary)")
    print("=" * 60)
    y_panNI = df["is_panNI"].values
    print(f"Class distribution: {dict(pd.Series(y_panNI).value_counts())}")

    modalities_task1 = []

    # Sequence-only (RNA-FM)
    modalities_task1.append(evaluate_modality("RNA-FM (640)", rnafm, y_panNI))

    # k-mer only
    modalities_task1.append(evaluate_modality("k-mer (64)", kmer, y_panNI))

    # Structure only
    modalities_task1.append(evaluate_modality("Structure (4)", struct, y_panNI))

    # Turnover proxy only
    modalities_task1.append(evaluate_modality("Turnover proxy (2)", turnover, y_panNI))

    # Sequence + structure
    X = np.hstack([rnafm, struct])
    modalities_task1.append(evaluate_modality("RNA-FM + Structure", X, y_panNI))

    # Sequence + turnover
    X = np.hstack([rnafm, turnover])
    modalities_task1.append(evaluate_modality("RNA-FM + Turnover", X, y_panNI))

    # FULL F5: Sequence + Structure + Turnover
    X = np.hstack([rnafm, struct, turnover])
    modalities_task1.append(evaluate_modality("F5 Full (RNA-FM + Struct + Turnover)", X, y_panNI))

    res1 = pd.DataFrame(modalities_task1)
    print("\n" + res1.to_string(index=False))

    # ========== Task 2: DAA-specific vs other Pan-NI ==========
    print("\n" + "=" * 60)
    print("TASK 2: DAA-specific vs Global-down (within pan-NI)")
    print("=" * 60)
    sub_mask = df["class_label"].isin(["DAA_specific", "Global_down"]).values
    sub_idx = np.where(sub_mask)[0]
    y_daa = (df["class_label"].iloc[sub_idx] == "DAA_specific").values.astype(int)
    print(f"Subset: {len(sub_idx)} samples")
    print(f"Class distribution: {dict(pd.Series(y_daa).value_counts())}")

    if len(sub_idx) >= 5 and y_daa.sum() >= 2 and (1 - y_daa).sum() >= 2:
        modalities_task2 = []
        modalities_task2.append(evaluate_modality("RNA-FM (640)", rnafm[sub_idx], y_daa, n_splits=3))
        modalities_task2.append(evaluate_modality("Structure (4)", struct[sub_idx], y_daa, n_splits=3))
        modalities_task2.append(evaluate_modality("Turnover (2)", turnover[sub_idx], y_daa, n_splits=3))
        modalities_task2.append(evaluate_modality("F5 Full", np.hstack([rnafm[sub_idx], struct[sub_idx], turnover[sub_idx]]), y_daa, n_splits=3))
        res2 = pd.DataFrame(modalities_task2)
        print("\n" + res2.to_string(index=False))
    else:
        res2 = None
        print("Too few samples for Task 2")

    # ========== Save results ==========
    res1.to_csv(OUTPUT_DIR / "F5_task1_panNI_vs_negative_ablation.csv", index=False)
    if res2 is not None:
        res2.to_csv(OUTPUT_DIR / "F5_task2_DAA_vs_global_ablation.csv", index=False)

    # ========== Feature importance ==========
    print("\n" + "=" * 60)
    print("FEATURE IMPORTANCE (Task 1, F5 Full model)")
    print("=" * 60)
    X = np.hstack([rnafm, struct, turnover])
    feature_names = (
        [f"RNAFM_{i}" for i in range(640)]
        + ["mfe", "mfe_per_nt", "paired_ratio", "structure_length"]
        + ["gc_content", "seq_length_log"]
    )

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("clf", GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=42)),
    ])
    pipeline.fit(X, y_panNI)
    importances = pipeline.named_steps["clf"].feature_importances_
    imp_df = pd.DataFrame({"feature": feature_names, "importance": importances})
    imp_df = imp_df.sort_values("importance", ascending=False)
    print(imp_df.head(20).to_string(index=False))

    # Aggregate by category
    print("\nFeature importance by category:")
    cat = imp_df.copy()
    cat["category"] = cat["feature"].apply(lambda f: "RNA-FM" if f.startswith("RNAFM_") else ("Structure" if f in ["mfe", "mfe_per_nt", "paired_ratio", "structure_length"] else "Turnover"))
    print(cat.groupby("category")["importance"].sum().to_string())

    imp_df.to_csv(OUTPUT_DIR / "F5_feature_importance.csv", index=False)


if __name__ == "__main__":
    main()
