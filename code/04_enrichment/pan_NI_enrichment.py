"""
GO/Pathway enrichment for Pan-NI core lncRNAs.

Strategy: lncRNAs themselves often lack direct functional annotation,
so we analyze the SENSE/HOST genes of the antisense/divergent lncRNAs
in the pan-NI core panel.
"""
from pathlib import Path
import pandas as pd
import json
import subprocess
import urllib.parse

OUTPUT_DIR = Path("results/M1")


def gprofiler_query(gene_list, organism="hsapiens", sources=None):
    """Use g:Profiler g:GOSt REST API."""
    if sources is None:
        sources = ["GO:BP", "GO:MF", "GO:CC", "KEGG", "REAC", "WP", "TF", "MIRNA", "HPA", "CORUM", "HP"]
    payload = {
        "organism": organism,
        "query": gene_list,
        "sources": sources,
        "no_iea": False,
        "user_threshold": 0.05,
        "all_results": False,
        "ordered": False,
        "no_evidences": True,
        "combined": False,
        "measure_underrepresentation": False,
        "domain_scope": "annotated",
        "significance_threshold_method": "g_SCS",
    }
    body = json.dumps(payload)
    r = subprocess.run(
        ["curl", "-sS", "-X", "POST", "-H", "Content-Type: application/json",
         "https://biit.cs.ut.ee/gprofiler/api/gost/profile/", "-d", body],
        capture_output=True, text=True, check=True,
    )
    return json.loads(r.stdout)


def get_sense_gene_from_lncrna(symbol):
    """Strip antisense/divergent suffix to get sense gene."""
    for suffix in ["-AS1", "-AS2", "-AS3", "-AS4", "-DT", "-IT1", "-IT2"]:
        if symbol.endswith(suffix):
            return symbol[: -len(suffix)]
    return None


def main():
    # Load pan-NI DOWN candidates from 4-disease and 3-disease analyses
    down_4 = pd.read_csv(OUTPUT_DIR / "4disease_DOWN_in_3plus.csv")
    down_3 = pd.read_csv(OUTPUT_DIR / "3disease_DOWN_in_all.csv")

    print("=" * 60)
    print("Pan-NI Core: Enrichment Analysis")
    print("=" * 60)

    # Combine DOWN candidates
    all_down = pd.concat([
        down_4["gene_symbol"].dropna(),
        down_3["gene_symbol"].dropna(),
    ]).unique().tolist()
    print(f"\n1. Pan-NI DOWN lncRNAs: {len(all_down)}")
    print(f"   {all_down[:15]}...")

    # Extract sense genes from antisense/divergent
    sense_genes = []
    for s in all_down:
        sg = get_sense_gene_from_lncrna(s)
        if sg:
            sense_genes.append(sg)
    sense_genes = list(set(sense_genes))
    print(f"\n2. Extracted sense genes (host genes of antisense/divergent): {len(sense_genes)}")
    print(f"   {sense_genes}")

    if len(sense_genes) < 3:
        print("Too few sense genes for enrichment.")
        return

    # Run g:Profiler enrichment
    print("\n3. Running g:Profiler enrichment on sense genes...")
    res = gprofiler_query(sense_genes)
    if "result" not in res:
        print("API error:", res)
        return

    results = res["result"]
    print(f"   Total enriched terms: {len(results)}")

    # Sort by p-value, take top
    results_sorted = sorted(results, key=lambda x: x.get("p_value", 1.0))[:50]

    enrich_df = pd.DataFrame([
        {
            "source": r.get("source", ""),
            "term_id": r.get("native", ""),
            "term_name": r.get("name", ""),
            "p_value": r.get("p_value", ""),
            "intersection_size": r.get("intersection_size", 0),
            "term_size": r.get("term_size", 0),
            "query_size": r.get("query_size", 0),
            "effective_domain_size": r.get("effective_domain_size", 0),
        }
        for r in results_sorted
    ])
    out_csv = OUTPUT_DIR / "pan_NI_sense_genes_enrichment.csv"
    enrich_df.to_csv(out_csv, index=False)
    print(f"\n4. Saved: {out_csv}")

    # Summarize by source
    print("\n5. Top 5 per source:")
    for src in enrich_df["source"].unique():
        sub = enrich_df[enrich_df["source"] == src].head(5)
        print(f"\n  === {src} ===")
        for _, r in sub.iterrows():
            print(f"    p={r['p_value']:.2e} | size={r['intersection_size']}/{r['term_size']} | {r['term_name'][:80]}")

    # Save sense gene list for record
    with open(OUTPUT_DIR / "pan_NI_sense_genes.txt", "w") as f:
        for g in sense_genes:
            f.write(g + "\n")


if __name__ == "__main__":
    main()
