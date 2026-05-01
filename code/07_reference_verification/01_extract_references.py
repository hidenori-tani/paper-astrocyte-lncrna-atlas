"""
Extract all [REF: ...] placeholders from manuscript and structure them
for systematic PubMed verification.

Outputs: references_to_verify.json
"""
import json
import re
from pathlib import Path

MANUSCRIPT_DIR = Path("manuscript/v1_draft")
OUT_PATH = Path("results/M1/references_to_verify.json")


# Manually curated reference list with expected authors/year/topic for searching
REFERENCES = [
    # --- Astrocyte biology core ---
    {"id": "REF_001", "key": "Liddelow 2017 Nature", "topic": "reactive astrocyte A1/A2 neurodegeneration",
     "search_terms": ["Liddelow", "reactive astrocyte", "2017"]},
    {"id": "REF_002", "key": "Khakh Sofroniew 2015 Nat Neurosci", "topic": "astrocyte biology",
     "search_terms": ["Khakh Sofroniew", "astrocyte", "2015"]},
    {"id": "REF_003", "key": "Escartin 2021 Nat Neurosci", "topic": "reactive astrocyte consensus nomenclature",
     "search_terms": ["Escartin", "reactive astrocyte", "consensus", "2021"]},
    {"id": "REF_004", "key": "Sofroniew 2009", "topic": "reactive astrogliosis",
     "search_terms": ["Sofroniew", "reactive astrogliosis", "2009"]},

    # --- Disease scRNA-seq atlases ---
    {"id": "REF_005", "key": "Mathys 2019 Nature", "topic": "AD single-cell transcriptomics",
     "search_terms": ["Mathys", "Alzheimer", "single-cell", "2019"]},
    {"id": "REF_006", "key": "Mathys 2023 Cell", "topic": "AD single-cell atlas updated",
     "search_terms": ["Mathys", "Alzheimer", "atlas", "2023"]},
    {"id": "REF_007", "key": "Schirmer 2019 Nature", "topic": "MS scRNA-seq",
     "search_terms": ["Schirmer", "multiple sclerosis", "single-cell", "2019"]},
    {"id": "REF_008", "key": "Nagy 2020 Nat Neurosci", "topic": "MDD scRNA-seq",
     "search_terms": ["Nagy", "depressive", "single-nucleus", "2020"]},
    {"id": "REF_009", "key": "Habib 2020 Nat Neurosci", "topic": "DAA disease-associated astrocyte",
     "search_terms": ["Habib", "disease-associated astrocyte", "2020"]},
    {"id": "REF_010", "key": "Sadick 2022 Neuron", "topic": "AD astrocyte single-cell",
     "search_terms": ["Sadick", "astrocyte", "Alzheimer", "2022"]},
    {"id": "REF_011", "key": "Limone 2024", "topic": "ALS single-cell motor cortex",
     "search_terms": ["Limone", "amyotrophic lateral sclerosis", "single-cell"]},
    {"id": "REF_012", "key": "Maitra 2023", "topic": "MDD single-cell",
     "search_terms": ["Maitra", "depressive", "single-cell", "2023"]},
    {"id": "REF_013", "key": "Gabitto 2023", "topic": "SEA-AD",
     "search_terms": ["Gabitto", "Seattle Alzheimer", "2023"]},
    {"id": "REF_014", "key": "Gittings 2023 Acta Neuropathol", "topic": "C9-ALS single-nucleus",
     "search_terms": ["Gittings", "C9", "ALS", "2023"]},
    {"id": "REF_015", "key": "Fagiani 2025", "topic": "MS senescent glia",
     "search_terms": ["Fagiani", "senescent", "multiple sclerosis"]},

    # --- lncRNA reviews / specific ---
    {"id": "REF_016", "key": "Chen 2017 Annu Rev Genet", "topic": "lncRNA review",
     "search_terms": ["lncRNA", "long non-coding RNA", "review", "Annual Review", "2017"]},
    {"id": "REF_017", "key": "Statello 2021 Nat Rev Mol Cell Biol", "topic": "lncRNA molecular mechanism",
     "search_terms": ["Statello", "long non-coding RNA", "2021"]},
    {"id": "REF_018", "key": "Schröder 2024 Acta Neuropathol", "topic": "PRDM16-DT astrocyte AD",
     "search_terms": ["Schröder PRDM16-DT", "astrocyte"]},
    {"id": "REF_019", "key": "Irwin 2023 bioRxiv", "topic": "NEAT1 reactive astrocyte AD",
     "search_terms": ["Irwin", "NEAT1", "astrocyte", "Alzheimer"]},
    {"id": "REF_020", "key": "Zhang 2022 Glia", "topic": "AK018453 EAE astrocyte",
     "search_terms": ["AK018453", "EAE", "astrocyte"]},
    {"id": "REF_021", "key": "Engreitz 2016", "topic": "lncRNA local regulation",
     "search_terms": ["Engreitz", "lncRNA", "local"]},
    {"id": "REF_022", "key": "Faghihi 2008", "topic": "antisense lncRNA",
     "search_terms": ["Faghihi", "antisense", "BACE1"]},
    {"id": "REF_023", "key": "Ng 2013 EMBO J", "topic": "RMST midbrain neurogenesis",
     "search_terms": ["Ng", "RMST", "midbrain", "2013"]},

    # --- Disease genetics ---
    {"id": "REF_024", "key": "Levey 2021 Nat Neurosci", "topic": "MDD GWAS MEF2C",
     "search_terms": ["Levey", "depression", "GWAS", "2021"]},
    {"id": "REF_025", "key": "Anderson 2016 Nature", "topic": "STAT3 reactive astrocyte",
     "search_terms": ["Anderson", "STAT3", "astrocyte", "2016"]},

    # --- Sox-10 ---
    {"id": "REF_026", "key": "Britsch 2001", "topic": "Sox10 glial",
     "search_terms": ["Britsch", "Sox10", "2001"]},
    {"id": "REF_027", "key": "Stolt 2002", "topic": "Sox10 oligodendrocyte",
     "search_terms": ["Stolt", "Sox10", "2002"]},

    # --- Computational tools ---
    {"id": "REF_028", "key": "Wolf 2018 Scanpy", "topic": "scanpy paper",
     "search_terms": ["Wolf", "scanpy", "2018"]},
    {"id": "REF_029", "key": "Virshup 2024 anndata", "topic": "anndata",
     "search_terms": ["Virshup", "anndata"]},
    {"id": "REF_030", "key": "Lorenz 2011 ViennaRNA", "topic": "ViennaRNA package",
     "search_terms": ["Lorenz", "ViennaRNA", "2011"]},
    {"id": "REF_031", "key": "Love 2014 DESeq2", "topic": "DESeq2 paper",
     "search_terms": ["Love", "DESeq2", "2014"]},
    {"id": "REF_032", "key": "Muzellec 2023 pyDESeq2", "topic": "pyDESeq2",
     "search_terms": ["Muzellec", "pyDESeq2"]},
    {"id": "REF_033", "key": "Pedregosa 2011 scikit-learn", "topic": "scikit-learn paper",
     "search_terms": ["Pedregosa", "scikit-learn", "2011"]},
    {"id": "REF_034", "key": "Yates 2020 Ensembl", "topic": "Ensembl REST API",
     "search_terms": ["Yates", "Ensembl", "2020"]},
    {"id": "REF_035", "key": "Raudvere 2019 g:Profiler", "topic": "g:Profiler",
     "search_terms": ["Raudvere", "g:Profiler", "2019"]},
    {"id": "REF_036", "key": "Megill 2021 CELLxGENE", "topic": "CELLxGENE",
     "search_terms": ["Megill", "cellxgene"]},
    {"id": "REF_037", "key": "Paszke 2019 PyTorch", "topic": "PyTorch NeurIPS",
     "search_terms": ["Paszke", "PyTorch"]},
    {"id": "REF_038", "key": "Chen 2024 RNA-FM Nat Methods", "topic": "RNA-FM",
     "search_terms": ["RNA-FM", "RNA foundation model"]},

    # --- ML / deep learning ---
    {"id": "REF_039", "key": "Mosbach 2021 fine-tuning instability", "topic": "BERT fine-tuning instability",
     "search_terms": ["Mosbach", "fine-tuning", "BERT", "instability"]},

    # --- lncRNA AI ---
    {"id": "REF_040", "key": "Patel 2024 lncRNA AI", "topic": "explainable AI lncRNA breast cancer",
     "search_terms": ["Patel", "lncRNA", "explainable AI"]},
    {"id": "REF_041", "key": "Zhou 2024 LncADeep", "topic": "LncADeep 2.0",
     "search_terms": ["LncADeep", "Zhou"]},

    # --- RNA dynamics methods ---
    {"id": "REF_042", "key": "Herzog 2017 SLAM-seq", "topic": "SLAM-seq paper",
     "search_terms": ["Herzog", "SLAM-seq", "2017"]},
    {"id": "REF_043", "key": "Schwalb 2016 TT-seq", "topic": "TT-seq paper",
     "search_terms": ["Schwalb", "TT-seq", "2016"]},

    # --- mRNA half-life ---
    {"id": "REF_044", "key": "Sharova 2009 mRNA half-life", "topic": "mouse mRNA half-life",
     "search_terms": ["Sharova", "mRNA", "half-life", "2009"]},
    {"id": "REF_045", "key": "Yang 2003 mRNA half-life", "topic": "mRNA decay",
     "search_terms": ["Yang", "mRNA decay", "2003"]},
]


def main():
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(REFERENCES, f, ensure_ascii=False, indent=2)
    print(f"Wrote {len(REFERENCES)} references to {OUT_PATH}")
    print()
    for r in REFERENCES:
        print(f"  {r['id']}: {r['key']}")


if __name__ == "__main__":
    main()
