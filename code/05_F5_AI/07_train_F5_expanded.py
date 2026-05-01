"""F5 expanded training (n=500) with proper ablation"""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

DATA_DIR = Path("data/intermediate/F5_training")
OUTPUT_DIR = Path("results/M1")


def load():
    df = pd.read_csv(DATA_DIR / "features_expanded.csv")
    rnafm = np.load(DATA_DIR / "rnafm_embeddings_expanded.npy")
    kmer = np.load(DATA_DIR / "kmer_features_expanded.npy")
    return df, rnafm, kmer


def evaluate(name, X, y, seed=42, n_splits=5, model="gbc"):
    cv = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=seed)
    if model == "gbc":
        clf = GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=seed)
    elif model == "lr":
        clf = LogisticRegression(max_iter=2000, random_state=seed, C=1.0)
    elif model == "rf":
        clf = RandomForestClassifier(n_estimators=300, max_depth=8, random_state=seed, n_jobs=-1)
    pipeline = Pipeline([("scaler", StandardScaler()), ("clf", clf)])
    aucs = cross_val_score(pipeline, X, y, cv=cv, scoring="roc_auc")
    return {
        "modality": name,
        "n_features": X.shape[1],
        "auc_mean": aucs.mean(),
        "auc_std": aucs.std(),
        "model": model,
    }


def main():
    df, rnafm, kmer = load()
    print(f"Loaded {len(df)} samples")
    struct = df[["mfe", "mfe_per_nt", "paired_ratio", "structure_length"]].values
    turnover = df[["gc_content", "seq_length_log"]].values

    # ====== Task 1: Pan-NI vs Negative ======
    print("\n" + "=" * 60)
    print("TASK 1: Pan-NI vs Negative (n=500)")
    print("=" * 60)
    y = df["is_panNI"].values
    print(f"Class: 0={int((y==0).sum())}, 1={int((y==1).sum())}")

    results = []
    for model_name in ["gbc", "lr"]:
        print(f"\n--- model: {model_name} ---")
        for desc, X in [
            ("RNA-FM", rnafm),
            ("k-mer", kmer),
            ("Structure", struct),
            ("Turnover proxy", turnover),
            ("RNA-FM+Struct", np.hstack([rnafm, struct])),
            ("RNA-FM+Turnover", np.hstack([rnafm, turnover])),
            ("Struct+Turnover", np.hstack([struct, turnover])),
            ("F5 Full (RNA-FM+Struct+Turnover)", np.hstack([rnafm, struct, turnover])),
            ("F5 + k-mer", np.hstack([rnafm, kmer, struct, turnover])),
        ]:
            r = evaluate(desc, X, y, model=model_name)
            results.append(r)
            print(f"  {desc:40s} | feat={r['n_features']:4d} | AUC={r['auc_mean']:.3f}±{r['auc_std']:.3f}")

    res_df = pd.DataFrame(results)
    res_df.to_csv(OUTPUT_DIR / "F5_expanded_task1_ablation.csv", index=False)

    # ====== Task 2: 4-class classification (DAA / Global / UP / Negative) ======
    print("\n" + "=" * 60)
    print("TASK 2: 4-class lncRNA function (DAA/Global/UP/Neg)")
    print("=" * 60)
    label_map = {"DAA_specific": 0, "Global_down": 1, "Pan_UP": 2, "negative": 3}
    y_multi = df["class_label"].map(label_map).values
    print(f"Class distribution: {dict(pd.Series(y_multi).value_counts().sort_index())}")

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    multi_results = []
    for desc, X in [
        ("RNA-FM", rnafm),
        ("Turnover proxy", turnover),
        ("F5 Full", np.hstack([rnafm, struct, turnover])),
    ]:
        from sklearn.metrics import accuracy_score
        from sklearn.model_selection import cross_validate
        clf = GradientBoostingClassifier(n_estimators=200, max_depth=3, random_state=42)
        pipeline = Pipeline([("scaler", StandardScaler()), ("clf", clf)])
        cv_res = cross_validate(pipeline, X, y_multi, cv=cv, scoring="accuracy")
        acc = cv_res["test_score"].mean()
        std = cv_res["test_score"].std()
        baseline = max(np.bincount(y_multi)) / len(y_multi)
        multi_results.append({"modality": desc, "n_features": X.shape[1], "acc_mean": acc, "acc_std": std, "baseline": baseline})
        print(f"  {desc:40s} | acc={acc:.3f}±{std:.3f} (baseline {baseline:.3f})")
    pd.DataFrame(multi_results).to_csv(OUTPUT_DIR / "F5_expanded_task2_multiclass.csv", index=False)

    # ====== Task 3: DAA-specific vs other-pan-NI (within Pan-NI) ======
    print("\n" + "=" * 60)
    print("TASK 3: DAA-specific vs other Pan-NI (n=250)")
    print("=" * 60)
    panni_mask = df["is_panNI"] == 1
    sub_idx = np.where(panni_mask)[0]
    y_daa = (df["class_label"].iloc[sub_idx] == "DAA_specific").values.astype(int)
    print(f"  Pan-NI subset n={len(sub_idx)}: DAA_specific={y_daa.sum()}, other={len(y_daa)-y_daa.sum()}")

    daa_results = []
    for desc, X in [
        ("RNA-FM", rnafm[sub_idx]),
        ("Structure", struct[sub_idx]),
        ("Turnover proxy", turnover[sub_idx]),
        ("F5 Full", np.hstack([rnafm[sub_idx], struct[sub_idx], turnover[sub_idx]])),
    ]:
        r = evaluate(desc, X, y_daa, n_splits=5)
        daa_results.append(r)
        print(f"  {desc:40s} | feat={r['n_features']:4d} | AUC={r['auc_mean']:.3f}±{r['auc_std']:.3f}")
    pd.DataFrame(daa_results).to_csv(OUTPUT_DIR / "F5_expanded_task3_DAA.csv", index=False)

    # ====== Feature importance ======
    print("\n" + "=" * 60)
    print("FEATURE IMPORTANCE (Task 1, F5 Full GBC)")
    print("=" * 60)
    X_full = np.hstack([rnafm, struct, turnover])
    feat_names = (
        [f"RNAFM_{i}" for i in range(640)]
        + ["mfe", "mfe_per_nt", "paired_ratio", "structure_length"]
        + ["gc_content", "seq_length_log"]
    )
    pipeline = Pipeline([("scaler", StandardScaler()), ("clf", GradientBoostingClassifier(n_estimators=300, max_depth=4, random_state=42))])
    pipeline.fit(X_full, y)
    imp = pipeline.named_steps["clf"].feature_importances_
    imp_df = pd.DataFrame({"feature": feat_names, "importance": imp}).sort_values("importance", ascending=False)
    print(imp_df.head(20).to_string(index=False))

    cat_imp = imp_df.copy()
    cat_imp["category"] = cat_imp["feature"].apply(
        lambda f: "RNA-FM" if f.startswith("RNAFM_") else
                  ("Structure" if f in ["mfe", "mfe_per_nt", "paired_ratio", "structure_length"] else "Turnover")
    )
    print("\nCategory totals:")
    print(cat_imp.groupby("category")["importance"].sum().to_string())

    imp_df.to_csv(OUTPUT_DIR / "F5_expanded_feature_importance.csv", index=False)


if __name__ == "__main__":
    main()
