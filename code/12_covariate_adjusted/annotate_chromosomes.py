"""
Reviewer #2 point 9: sex-chromosome transcripts must be removed BEFORE the panel is defined,
or two panels reported. Chromosome is resolved from Ensembl REST (POST /lookup/id, batched)
for every member of the AD donor-level signature, and both panels are written out.
"""
import json, time, subprocess, tempfile
from pathlib import Path
import pandas as pd

OUT = Path("results/M10_replicated_core"); OUT.mkdir(parents=True, exist_ok=True)
URL = "https://rest.ensembl.org/lookup/id"

def lookup(ids, chunk=500, retries=3):
    """Ensembl POST /lookup/id via curl (urllib fails TLS verification behind the local proxy)."""
    got = {}
    for i in range(0, len(ids), chunk):
        part = ids[i:i+chunk]
        payload = json.dumps({"ids": part})
        for attempt in range(retries):
            with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
                f.write(payload); tmp = f.name
            r = subprocess.run(
                ["curl", "-s", "--max-time", "180", "-H", "Content-Type: application/json",
                 "-H", "Accept: application/json", "-X", "POST", URL, "-d", "@" + tmp],
                capture_output=True, text=True)
            try:
                got.update(json.loads(r.stdout)); break
            except Exception:
                if attempt == retries - 1:
                    raise RuntimeError(f"Ensembl lookup failed: {r.stdout[:300]} {r.stderr[:300]}")
                time.sleep(3 * (attempt + 1))
        print(f"  resolved {len(got)}/{len(ids)}")
        time.sleep(0.5)
    return got


full = (pd.read_csv("results/M9_covariate_adjusted/AD_pseudobulk_full_adjusted.csv")
          .dropna(subset=["gene_symbol"]).drop_duplicates("gene_symbol"))
anchor = full[(full.padj < 0.05) & (full.log2FoldChange < 0)].copy()
ids = [i.split(".")[0] for i in anchor.ensembl_id]
print(f"annotating {len(ids)} signature members")
info = lookup(ids)

anchor["chromosome"] = [ (info.get(i) or {}).get("seq_region_name") for i in ids ]
unresolved = anchor.chromosome.isna().sum()
anchor["sex_chromosome"] = anchor.chromosome.isin(["X", "Y"])
print(f"\nunresolved: {unresolved}")
print(anchor.chromosome.value_counts(dropna=False).head(30).to_string())
print(f"\nsex-chromosome members: {int(anchor.sex_chromosome.sum())}")
print(sorted(anchor.loc[anchor.sex_chromosome, 'gene_symbol'].tolist())[:40])

anchor.to_csv(OUT / "AD_signature_panelA_raw.csv", index=False)
anchor[~anchor.sex_chromosome].to_csv(OUT / "AD_signature_panelB_autosomal.csv", index=False)
json.dump(dict(panelA_raw=int(len(anchor)),
               panelB_autosomal=int((~anchor.sex_chromosome).sum()),
               sex_chromosome_removed=int(anchor.sex_chromosome.sum()),
               unresolved_chromosome=int(unresolved),
               sex_chromosome_genes=sorted(anchor.loc[anchor.sex_chromosome,"gene_symbol"].tolist())),
          open(OUT / "panel_definition.json", "w"), indent=2)
print("\nwrote panelA/panelB")
