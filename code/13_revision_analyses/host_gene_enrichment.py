"""
R#1 point 4 (explicit background) and R#2 point 6 (hypothesis-generating framing).

The submitted analysis supplied no custom background, so g:Profiler used its default of all
annotated human genes. That inflates enrichment for any set of antisense/divergent host genes,
because such host genes are not a random draw from the genome. Here the background is the host
genes of every lncRNA tested in the same differential-expression analysis.
"""
import json, re, subprocess, tempfile
from pathlib import Path
import pandas as pd

OUT = Path("results/M11_revision"); OUT.mkdir(parents=True, exist_ok=True)
SUFFIX = re.compile(r"-(AS\d*|DT|IT\d*|OT\d*)$", re.I)

def host(sym):
    m = SUFFIX.search(str(sym))
    return SUFFIX.sub("", str(sym)) if m else None

AD = (pd.read_csv("results/M9_covariate_adjusted/AD_pseudobulk_full_adjusted.csv")
        .dropna(subset=["gene_symbol"]).drop_duplicates("gene_symbol"))
core = pd.read_csv("results/M10_replicated_core/replicated_core_panelB.csv")

query = sorted({h for h in (host(s) for s in core.gene_symbol) if h})
bg    = sorted({h for h in (host(s) for s in AD.gene_symbol) if h})
print(f"replicated core            : {len(core)} lncRNAs")
print(f"  -> host genes (query)    : {len(query)}  {query}")
print(f"background = host genes of all {len(AD)} tested lncRNAs : {len(bg)}")

def gprofiler(q, background=None, label=""):
    payload = {"organism": "hsapiens", "query": q, "sources": ["GO:BP","GO:MF","GO:CC","KEGG","REAC","WP"],
               "user_threshold": 0.05, "significance_threshold_method": "g_SCS", "no_evidences": True}
    if background:
        payload["domain_scope"] = "custom"; payload["background"] = background
    else:
        payload["domain_scope"] = "annotated"
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(payload, f); tmp = f.name
    r = subprocess.run(["curl","-s","--max-time","300","-H","Content-Type: application/json",
                        "-X","POST","https://biit.cs.ut.ee/gprofiler/api/gost/profile/","-d","@"+tmp],
                       capture_output=True, text=True)
    try:
        res = json.loads(r.stdout).get("result", [])
    except Exception:
        print(f"  [{label}] g:Profiler call failed: {r.stdout[:200]}"); return pd.DataFrame()
    if not res: 
        print(f"  [{label}] no significant terms"); return pd.DataFrame()
    df = pd.DataFrame(res)[["source","native","name","p_value","intersection_size","term_size"]]
    return df.sort_values("p_value")

print("\n--- (a) default background (as submitted: all annotated human genes) ---")
a = gprofiler(query, None, "default")
if len(a): print(a.head(12).to_string(index=False))
a.to_csv(OUT/"R1p4_GO_default_background.csv", index=False)

print("\n--- (b) explicit background = host genes of all tested lncRNAs (as requested) ---")
b = gprofiler(query, bg, "custom")
if len(b): print(b.head(12).to_string(index=False))
else: print("  -> no term survives g:SCS correction against the matched background")
b.to_csv(OUT/"R1p4_GO_custom_background.csv", index=False)

json.dump(dict(n_core=len(core), n_query_hosts=len(query), query_hosts=query,
               n_background_hosts=len(bg),
               n_terms_default_background=int(len(a)),
               n_terms_custom_background=int(len(b))),
          open(OUT/"R1p4_GO_summary.json","w"), indent=2)
print(f"\ndefault-background terms: {len(a)}   custom-background terms: {len(b)}")
