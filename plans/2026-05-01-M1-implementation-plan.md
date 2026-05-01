# Astrocyte lncRNA Paper — M1 Implementation Plan (2026-05)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** M1（2026-05・最初の1ヶ月）で、本論文プロジェクトのスコープを最終確定させ、計算環境を整備し、scRNA-seq解析パイプラインのproof-of-conceptを完成させる。

**Architecture:** 1週目=文献監査・データセット調査、2週目=計算環境構築、3週目=AD scRNA-seqをPOCとしてパイプライン構築、4週目=月末ゲート評価＋M2移行判断。

**Tech Stack:** Python (Scanpy, scvi-tools, PyTorch), R (Seurat, DESeq2), GitHub for code versioning, conda for env management, GPU環境（M1で確定）

**Reference Documents:**
- 設計書: [2026-05-01-astrocyte-lncrna-paper-design.md](../2026-05-01-astrocyte-lncrna-paper-design.md)
- 戦略文書: [llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md](../../../llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md)

---

## File Structure

M1で作成・更新するファイル群：

```
research/paper-lncRNA-Brain/
├── 2026-05-01-astrocyte-lncrna-paper-design.md   (既存・参照のみ)
├── plans/
│   ├── 2026-05-01-M1-implementation-plan.md      (本書)
│   └── (M2-M6プランはゲートごとに追加)
├── code/
│   ├── env/
│   │   ├── environment.yml                        (conda env定義・新規作成)
│   │   └── requirements.txt                       (pip追加分・新規作成)
│   ├── 01_data_ingestion/
│   │   ├── download_geo.py                        (新規作成)
│   │   ├── download_cellxgene.py                  (新規作成)
│   │   └── manifest.yaml                          (データセット台帳・新規作成)
│   └── 02_qc/
│       ├── qc_pipeline.py                         (新規作成)
│       └── astrocyte_extraction.py                (新規作成)
├── data/
│   ├── raw/                                       (生データ・gitignore対象)
│   ├── intermediate/                              (中間データ・gitignore対象)
│   └── README.md                                  (データ管理ルール記載)
├── notebooks/
│   ├── 01_literature_audit.ipynb                  (新規作成)
│   ├── 02_dataset_enumeration.ipynb               (新規作成)
│   └── 03_AD_scRNA_POC.ipynb                      (新規作成)
├── results/
│   └── M1/
│       ├── literature_audit.md                    (新規作成)
│       ├── dataset_feasibility_matrix.md          (新規作成)
│       └── AD_POC_summary.md                      (新規作成)
├── gates/
│   └── M1_gate_2026-05-31.md                      (M1ゲートレポート・新規作成)
└── .gitignore                                     (新規作成)
```

---

## M1 タスクリスト（4週間）

### Task 0: リポジトリ初期化（Week 1 Day 1, 30分）

**Files:**
- Create: `research/paper-lncRNA-Brain/.gitignore`
- Create: `research/paper-lncRNA-Brain/data/README.md`
- Create: `research/paper-lncRNA-Brain/README.md`

- [ ] **Step 1: .gitignoreを作成**

ファイルパス: `research/paper-lncRNA-Brain/.gitignore`

内容:
```gitignore
# Data files (large)
data/raw/
data/intermediate/
data/external/
*.h5ad
*.loom
*.bam
*.fastq*
*.bigwig
*.bw

# Python
__pycache__/
*.py[cod]
*.so
.ipynb_checkpoints/
.pytest_cache/
.venv/
venv/

# R
.Rhistory
.RData
.Ruserdata

# Editor
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Secrets
.env
*.pem
credentials.json
```

- [ ] **Step 2: data/README.md を作成**

ファイルパス: `research/paper-lncRNA-Brain/data/README.md`

内容:
```markdown
# Data Management Rules

## Directory structure
- `raw/` — 公開リポジトリから直接ダウンロードした未加工データ。**読み取り専用**。
- `intermediate/` — QC済・前処理済の中間データ。再生成可。
- `external/` — 共同研究先などから受領した非公開データ（あれば）。

## Rules
1. `raw/` のファイルは絶対に編集しない
2. すべての加工はnotebookまたはscript経由で実行し、コードをcommit
3. データセットは `code/01_data_ingestion/manifest.yaml` に台帳として登録
4. dbGaP/制限付きデータは別途データ利用契約に従う
5. このディレクトリは `.gitignore` に含まれている（Git追跡外）
```

- [ ] **Step 3: プロジェクトREADMEを作成**

ファイルパス: `research/paper-lncRNA-Brain/README.md`

内容:
```markdown
# Astrocyte lncRNA Paper Project

**目的**: AD・ALS・MS・MDD 4疾患を横断するアストロサイトlncRNA × turnover × AI予測のDry論文

**設計書**: [2026-05-01-astrocyte-lncrna-paper-design.md](2026-05-01-astrocyte-lncrna-paper-design.md)

**実装プラン**:
- M1: [plans/2026-05-01-M1-implementation-plan.md](plans/2026-05-01-M1-implementation-plan.md)

**ステータス**: M1進行中（2026-05）

**投稿目標**: 2026-11 Nature Communications

## Quick start

```bash
cd code/env
conda env create -f environment.yml
conda activate astrocyte-lncrna
```
```

- [ ] **Step 4: コミット**

```bash
cd /Users/tanihidenori/claude-work
git init research/paper-lncRNA-Brain 2>/dev/null || true
cd research/paper-lncRNA-Brain
git add .gitignore data/README.md README.md
git commit -m "init: scaffold astrocyte lncRNA paper project"
```

> ⚠️ もし既にトップレベルで git管理されていればそちらを使用。M1 Day 1で git運用方針を確認・確定する。

---

### Task 1: 文献監査（Week 1, 6-8時間）

**目的**: 4疾患それぞれのアストロサイト・lncRNA・scRNA-seq関連の最新文献を網羅的にリストアップし、本論文の差別化軸を再確認する。

**Files:**
- Create: `notebooks/01_literature_audit.ipynb`
- Create: `results/M1/literature_audit.md`

- [ ] **Step 1: PubMed検索クエリの設計**

ファイルパス: `notebooks/01_literature_audit.ipynb`（新規作成）

最初のセル（Markdown）:
```markdown
# Literature Audit — M1 Week 1

## 検索クエリ（4疾患 × 軸）

### 軸1: 疾患 × アストロサイト × scRNA-seq
- AD: `(Alzheimer*[ti]) AND (astrocyte*[ti] OR glia[ti]) AND (single-cell[tiab] OR snRNA-seq[tiab])`
- ALS: `(amyotrophic lateral sclerosis[ti] OR ALS[ti]) AND (astrocyte*[ti] OR glia[ti]) AND (single-cell[tiab])`
- MS: `(multiple sclerosis[ti] OR MS[ti]) AND (astrocyte*[ti]) AND (single-cell[tiab])`
- MDD: `(major depressive disorder[ti] OR depression[ti] OR MDD[ti]) AND (astrocyte*[ti] OR glia[ti]) AND (single-cell[tiab])`

### 軸2: lncRNA × アストロサイト
- `(lncRNA[tiab] OR long non-coding RNA[tiab]) AND (astrocyte*[tiab])`

### 軸3: lncRNA × turnover/half-life
- `(lncRNA[tiab]) AND (half-life[tiab] OR turnover[tiab] OR SLAM-seq[tiab] OR TT-seq[tiab] OR Bru-seq[tiab])`

### 軸4: AI/ML × lncRNA function prediction
- `(lncRNA[tiab]) AND (deep learning[tiab] OR machine learning[tiab] OR transformer[tiab])`
```

- [ ] **Step 2: PubMedから論文リスト取得（手動 or Biopython）**

各クエリをPubMedで実行し、過去5年（2021-2026）に絞ってタイトル・著者・年・DOIを取得。

オプションA（手動）: PubMed UIで実行 → CSVエクスポート → notebookに貼り付け
オプションB（自動）:

```python
from Bio import Entrez
import pandas as pd

Entrez.email = "hidenori.tani@yok.hamayaku.ac.jp"

queries = {
    "AD_astrocyte_scRNA": "(Alzheimer*[ti]) AND (astrocyte*[ti] OR glia[ti]) AND (single-cell[tiab] OR snRNA-seq[tiab])",
    "ALS_astrocyte_scRNA": "(amyotrophic lateral sclerosis[ti] OR ALS[ti]) AND (astrocyte*[ti] OR glia[ti]) AND (single-cell[tiab])",
    "MS_astrocyte_scRNA": "(multiple sclerosis[ti] OR MS[ti]) AND (astrocyte*[ti]) AND (single-cell[tiab])",
    "MDD_astrocyte_scRNA": "(major depressive disorder[ti] OR depression[ti] OR MDD[ti]) AND (astrocyte*[ti] OR glia[ti]) AND (single-cell[tiab])",
    "lncRNA_astrocyte": "(lncRNA[tiab] OR long non-coding RNA[tiab]) AND (astrocyte*[tiab])",
    "lncRNA_turnover": "(lncRNA[tiab]) AND (half-life[tiab] OR turnover[tiab] OR SLAM-seq[tiab] OR TT-seq[tiab] OR Bru-seq[tiab])",
    "AI_lncRNA_function": "(lncRNA[tiab]) AND (deep learning[tiab] OR machine learning[tiab] OR transformer[tiab])",
}

results = []
for name, query in queries.items():
    handle = Entrez.esearch(db="pubmed", term=query, retmax=200, mindate="2021", maxdate="2026")
    record = Entrez.read(handle)
    handle.close()
    pmids = record["IdList"]
    print(f"{name}: {len(pmids)} hits")
    # fetch details ...
```

- [ ] **Step 3: 競合論文・先行研究の抽出**

特に以下のチェックリストで先行研究を判定：
- [ ] アストロサイト亜型 lncRNA を疾患横断で扱った論文（あれば本論文の差別化要再考）
- [ ] lncRNA turnover をマルチモーダルAIに統合した先行研究（**あれば致命的・要再考**）
- [ ] dynamic-aware lncRNA functional embedding の先行例

検索結果を `results/M1/literature_audit.md` に整理。

- [ ] **Step 4: 結果サマリーを書く**

ファイルパス: `results/M1/literature_audit.md`

テンプレート:
```markdown
# Literature Audit Results — 2026-05-XX

## 検索結果サマリー

| クエリ | ヒット数 | 直接競合 | 間接関連 |
|------|--------|--------|--------|
| AD × astrocyte × scRNA | XX | YY | ZZ |
| ALS × astrocyte × scRNA | XX | YY | ZZ |
| ... | ... | ... | ... |

## 重要な競合論文（要精読）

### 1. [Author Year, Journal]
- DOI:
- 要旨:
- 本論文との差別化:

## 重要な先行データソース

### scRNA-seq datasets
- AD: ...
- ALS: ...
- MS: ...
- MDD: ...

### Turnover / dynamic RNA-seq datasets
- マウスアストロサイト SLAM-seq: ...
- TT-seq: ...

## 差別化軸の再確認

| 本論文の独自性主張 | 先行研究との差別化 | 強度 |
|----------------|----------------|----|
| dynamic-aware functional embedding | XX | 強/中/弱 |
| 4疾患横断 × turnover × AI | YY | 強/中/弱 |

## 結論

差別化軸は維持可能/要修正/再考必要。
```

- [ ] **Step 5: コミット**

```bash
cd research/paper-lncRNA-Brain
git add notebooks/01_literature_audit.ipynb results/M1/literature_audit.md
git commit -m "docs: M1 literature audit complete"
```

---

### Task 2: データセット調査・feasibility評価（Week 1-2, 6-8時間）

**目的**: 4疾患のscRNA-seq公開データセットの実利用可能性を確認し、各疾患の最終データセット候補を確定する。マウスdynamic RNA-seqも同様。

**Files:**
- Create: `notebooks/02_dataset_enumeration.ipynb`
- Create: `code/01_data_ingestion/manifest.yaml`
- Create: `results/M1/dataset_feasibility_matrix.md`

- [ ] **Step 1: GEO・CELLxGENE・dbGaPで4疾患scRNA-seqを網羅検索**

ファイルパス: `notebooks/02_dataset_enumeration.ipynb`

検索対象:
- **GEO** (NCBI): https://www.ncbi.nlm.nih.gov/gds/
- **CELLxGENE** (Chan-Zuckerberg): https://cellxgene.cziscience.com/
- **dbGaP** (制限付きヒトデータ)
- **EGA** (European)
- **HCA** (Human Cell Atlas)

検索キーワード例: "Alzheimer single-cell", "ALS motor cortex single-nucleus" など

- [ ] **Step 2: 各候補データセットの実利用可能性を評価**

評価項目:
| 項目 | チェック内容 |
|----|-----------|
| アクセス | 公開 / dbGaP申請必要 / 申請不可 |
| サンプル数 | ≥3 cases & ≥3 controls 推奨 |
| 細胞数 | アストロサイト ≥1000 cells/sample 推奨 |
| 配列深度 | UMI count median ≥1000 |
| アノテーション | 既存cell type label有無 |
| バイオプシー部位 | 該当疾患の関連脳領域か |
| プラットフォーム | 10x Chromium / Drop-seq / Smart-seq |
| メタデータ | 性別・年齢・剖検時間等 |
| ライセンス | CC-BY系 / 制限付き |

- [ ] **Step 3: データセット台帳（manifest.yaml）作成**

ファイルパス: `code/01_data_ingestion/manifest.yaml`

例:
```yaml
datasets:
  - id: AD_001
    disease: AD
    accession: GSE######
    publication_doi: 10.xxxx/xxxx
    samples:
      n_cases: 12
      n_controls: 9
    cells_total: 80000
    astrocytes_estimated: 8000
    platform: 10x_v3
    region: prefrontal_cortex
    access: public
    license: CC-BY
    download_url: https://...
    download_method: wget|datasets|cellxgene
    md5_check: pending
    status: candidate

  - id: ALS_001
    ...
```

- [ ] **Step 4: feasibility matrix作成**

ファイルパス: `results/M1/dataset_feasibility_matrix.md`

各疾患について「採用候補2つ・予備1つ」の選定根拠を記録。

- [ ] **Step 5: マウスdynamic RNA-seqデータの調査**

別途、`manifest.yaml` の `mouse_dynamic_data:` セクションで以下を調査：
- マウスアストロサイト SLAM-seq / TT-seq / Bru-seq公開データ
- 神経炎症モデル（5xFAD, SOD1G93A, EAE, CSDS）の動態データ

- [ ] **Step 6: dbGaPアクセス申請の要否判定**

候補データセットでdbGaP申請が必要なものをリスト化し、IRB手続きの負荷見積。

- [ ] **Step 7: コミット**

```bash
cd research/paper-lncRNA-Brain
git add notebooks/02_dataset_enumeration.ipynb code/01_data_ingestion/manifest.yaml results/M1/dataset_feasibility_matrix.md
git commit -m "data: M1 dataset enumeration and feasibility matrix"
```

---

### Task 3: 計算環境構築（Week 2, 4-6時間）

**目的**: GPU環境を確定させ、conda env / Python・R環境を整備する。

**Files:**
- Create: `code/env/environment.yml`
- Create: `code/env/requirements.txt`
- Create: `code/env/setup_log.md`

- [ ] **Step 1: GPU環境の選択肢評価**

評価対象:
- 横浜薬科大学GPU（学内）
- Google Colab Pro+（$50/月）
- Lambda Cloud / Paperspace（時間課金）
- AIST経由（既存ネットワーク）

ファイルパス: `code/env/setup_log.md` に評価結果を記録：
```markdown
# GPU Environment Selection Log

## 検討した選択肢

### 1. 横浜薬科大学GPU
- アクセス: ...
- スペック: ...
- コスト: 無料 or 学内課金
- 結論: ...

### 2. Google Colab Pro+
- スペック: A100 40GB可
- コスト: $50/月
- 制約: 連続稼働12-24時間制限
- 結論: ...

### 3. Lambda Cloud
- ...

## 採用決定

→ [選択された環境]
理由: ...
```

- [ ] **Step 2: conda environment.yml作成**

ファイルパス: `code/env/environment.yml`

```yaml
name: astrocyte-lncrna
channels:
  - conda-forge
  - bioconda
  - pytorch
  - nvidia
dependencies:
  - python=3.11
  - pip
  - jupyter
  - jupyterlab
  - numpy
  - pandas
  - scipy
  - matplotlib
  - seaborn
  - scikit-learn
  # Single-cell
  - scanpy
  - anndata
  - leidenalg
  - python-igraph
  - scrublet
  # Bioinformatics
  - pysam
  - pybedtools
  - biopython
  - bowtie2
  - samtools
  - star
  - salmon
  # ML
  - pytorch>=2.0
  - pytorch-cuda=12.1
  - transformers
  - lightning
  # R via rpy2
  - r-base
  - r-essentials
  - bioconductor-deseq2
  - bioconductor-mast
  - r-seurat
  - rpy2
  - pip:
    - scvi-tools
    - harmonypy
    - cellxgene-census
    - rna-fm  # if available, else install from source
```

- [ ] **Step 3: requirements.txt（pip追加分）作成**

ファイルパス: `code/env/requirements.txt`

```
scvi-tools>=1.0
harmonypy
cellxgene-census
biopython
gget
scrublet
celltypist
omnipath
```

- [ ] **Step 4: 環境構築実行・動作確認**

```bash
cd research/paper-lncRNA-Brain/code/env
conda env create -f environment.yml
conda activate astrocyte-lncrna
pip install -r requirements.txt

# 動作確認
python -c "import scanpy; import torch; print(scanpy.__version__, torch.__version__, torch.cuda.is_available())"
```

期待出力例: `1.10.x 2.x.x True`

- [ ] **Step 5: GPU動作確認スクリプト**

```bash
python -c "
import torch
print('CUDA available:', torch.cuda.is_available())
print('Device count:', torch.cuda.device_count())
if torch.cuda.is_available():
    print('Device name:', torch.cuda.get_device_name(0))
    print('Memory:', torch.cuda.get_device_properties(0).total_memory / 1e9, 'GB')
"
```

- [ ] **Step 6: setup_log.mdを更新**

セットアップ手順・トラブルシューティング・GPU動作確認結果を記録。

- [ ] **Step 7: コミット**

```bash
cd research/paper-lncRNA-Brain
git add code/env/
git commit -m "env: M1 conda environment setup"
```

---

### Task 4: AI Foundation Model選定（Week 2, 2-3時間）

**目的**: Layer 3で使用するRNA foundation model（RNA-FM / RiNALMo / Splice-BERT等）を選定する。

**Files:**
- Update: `code/env/setup_log.md`
- Create: `results/M1/foundation_model_selection.md`

- [ ] **Step 1: 候補モデルの比較表作成**

ファイルパス: `results/M1/foundation_model_selection.md`

```markdown
# RNA Foundation Model Selection — M1

## 候補

| Model | Pretraining data | Size | Public weights | License | Last update |
|-------|----------------|------|--------------|--------|------------|
| RNA-FM | RNAcentral 23M | ~100M params | ✓ | MIT? | 2022-2023 |
| RiNALMo | non-coding RNA | XX | ✓ | XX | 2024 |
| Splice-BERT | mRNA splicing | XX | ✓ | XX | 2023 |
| UTR-LM | 5'UTR | XX | ✓ | XX | 2023 |
| GENA-LM | DNA (related) | XX | ✓ | XX | 2024 |

## 評価軸

1. lncRNA配列での性能（既知lncRNA function prediction benchmark）
2. fine-tuningの容易さ
3. 計算資源要求
4. ライセンス商用利用可否
5. メンテナンス状態（最終更新が古いと地雷）

## 採用決定

→ [モデル名]
理由: ...

## ベンチマーク予定

M4で以下を実施:
- 既知lncRNA function prediction（RNAcentral function annotations）でzero-shot/fine-tuning性能測定
- アストロサイト特異的発現lncRNA分類タスク
```

- [ ] **Step 2: 各モデルのレポジトリ調査**

GitHub repo / model card / Hugging Face をチェックし、現実的に動かせるかを確認。

- [ ] **Step 3: モデルウェイトの取得テスト（採用候補のみ）**

```bash
# 例: RNA-FM
git clone https://github.com/ml4bio/RNA-FM.git
cd RNA-FM
# README per実行
```

実際に小さい配列でembedding生成テスト：

```python
# example
import torch
from rna_fm import pretrained
model, alphabet = pretrained.rna_fm_t12()
batch_converter = alphabet.get_batch_converter()
data = [("test1", "AUGCAUCG")]
batch_labels, batch_strs, batch_tokens = batch_converter(data)
with torch.no_grad():
    results = model(batch_tokens, repr_layers=[12])
print(results["representations"][12].shape)
```

- [ ] **Step 4: 採用決定を文書化**

selection.md に最終決定とその根拠を明記。

- [ ] **Step 5: コミット**

```bash
cd research/paper-lncRNA-Brain
git add results/M1/foundation_model_selection.md code/env/setup_log.md
git commit -m "docs: M1 foundation model selection"
```

---

### Task 5: AD scRNA-seq POCパイプライン構築（Week 3-4, 12-16時間）

**目的**: 4疾患の中で最もデータが豊富なADを選び、scRNA-seq → アストロサイト抽出 → lncRNA差次発現解析までのend-to-endパイプラインをPOCとして完成させる。

**Files:**
- Create: `code/01_data_ingestion/download_geo.py`
- Create: `code/02_qc/qc_pipeline.py`
- Create: `code/02_qc/astrocyte_extraction.py`
- Create: `notebooks/03_AD_scRNA_POC.ipynb`
- Create: `results/M1/AD_POC_summary.md`

- [ ] **Step 1: AD scRNA-seqダウンロードスクリプト**

ファイルパス: `code/01_data_ingestion/download_geo.py`

```python
"""
Download AD scRNA-seq dataset from GEO/CELLxGENE.
Usage: python download_geo.py --dataset AD_001 --output ../data/raw/AD_001/
"""
import argparse
import yaml
from pathlib import Path
import subprocess
import hashlib


def load_manifest(manifest_path: Path) -> dict:
    with open(manifest_path) as f:
        return yaml.safe_load(f)


def download_dataset(dataset_entry: dict, output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    method = dataset_entry["download_method"]
    url = dataset_entry["download_url"]
    if method == "wget":
        subprocess.run(["wget", "-c", url, "-P", str(output_dir)], check=True)
    elif method == "cellxgene":
        # use cellxgene-census API
        import cellxgene_census
        # ... implementation per dataset entry
        raise NotImplementedError("Implement per dataset entry")
    else:
        raise ValueError(f"Unknown method: {method}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--manifest", default="manifest.yaml", type=Path)
    args = parser.parse_args()
    manifest = load_manifest(args.manifest)
    entry = next(d for d in manifest["datasets"] if d["id"] == args.dataset)
    download_dataset(entry, args.output)
```

- [ ] **Step 2: ダウンロード実行**

```bash
cd research/paper-lncRNA-Brain/code/01_data_ingestion
python download_geo.py --dataset AD_001 --output ../../data/raw/AD_001/
```

ダウンロード成功後、ファイル整合性チェック（MD5など）。

- [ ] **Step 3: QCパイプライン**

ファイルパス: `code/02_qc/qc_pipeline.py`

```python
"""
QC pipeline for scRNA-seq:
- Load h5ad/loom/mtx
- Filter cells (min counts, min genes)
- Filter genes (min cells)
- Doublet removal (Scrublet)
- MT% filter
- Save QC'd anndata
"""
import argparse
from pathlib import Path
import scanpy as sc
import scrublet as scr
import numpy as np


def run_qc(adata, min_counts=500, min_genes=200, min_cells=3, mt_threshold=20.0):
    # MT genes
    adata.var["mt"] = adata.var_names.str.startswith(("MT-", "mt-"))
    sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True, log1p=False)

    # Filter cells
    sc.pp.filter_cells(adata, min_counts=min_counts)
    sc.pp.filter_cells(adata, min_genes=min_genes)
    sc.pp.filter_genes(adata, min_cells=min_cells)

    # MT filter
    adata = adata[adata.obs["pct_counts_mt"] < mt_threshold].copy()

    # Doublet
    counts = adata.X
    scrub = scr.Scrublet(counts)
    doublet_scores, predicted_doublets = scrub.scrub_doublets()
    adata.obs["doublet_score"] = doublet_scores
    adata.obs["predicted_doublet"] = predicted_doublets
    adata = adata[~adata.obs["predicted_doublet"]].copy()

    return adata


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    adata = sc.read_h5ad(args.input)
    adata_qc = run_qc(adata)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    adata_qc.write(args.output)
    print(f"QC complete: {adata.shape} -> {adata_qc.shape}")
```

- [ ] **Step 4: アストロサイト抽出スクリプト**

ファイルパス: `code/02_qc/astrocyte_extraction.py`

```python
"""
Extract astrocytes from QC'd scRNA-seq.
Strategy:
1. If existing cell_type annotation in adata.obs: filter directly
2. Otherwise: leiden clustering + marker-based annotation (AQP4, GFAP, SLC1A2, ALDH1L1)
"""
import argparse
from pathlib import Path
import scanpy as sc
import numpy as np

ASTROCYTE_MARKERS = ["AQP4", "GFAP", "SLC1A2", "ALDH1L1", "S100B"]


def extract_astrocytes(adata, existing_label_col=None):
    if existing_label_col and existing_label_col in adata.obs.columns:
        astro_mask = adata.obs[existing_label_col].str.lower().str.contains("astro")
        return adata[astro_mask].copy()

    # Otherwise: cluster and annotate
    sc.pp.normalize_total(adata, target_sum=1e4)
    sc.pp.log1p(adata)
    sc.pp.highly_variable_genes(adata, n_top_genes=2000)
    sc.pp.scale(adata, max_value=10)
    sc.tl.pca(adata, n_comps=50)
    sc.pp.neighbors(adata, n_neighbors=15)
    sc.tl.leiden(adata, resolution=0.8)

    # Score astrocyte markers
    sc.tl.score_genes(adata, gene_list=ASTROCYTE_MARKERS, score_name="astro_score")

    # Assign cluster as astrocyte if mean astro_score > threshold
    cluster_scores = adata.obs.groupby("leiden")["astro_score"].mean()
    astro_clusters = cluster_scores[cluster_scores > 0.3].index.tolist()
    print(f"Astrocyte clusters: {astro_clusters}")

    return adata[adata.obs["leiden"].isin(astro_clusters)].copy()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--label-col", default=None)
    args = parser.parse_args()
    adata = sc.read_h5ad(args.input)
    astro = extract_astrocytes(adata, args.label_col)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    astro.write(args.output)
    print(f"Astrocyte extraction: {adata.shape} -> {astro.shape}")
```

- [ ] **Step 5: パイプライン統合のJupyter notebook**

ファイルパス: `notebooks/03_AD_scRNA_POC.ipynb`

セル構造:
1. 環境ロード
2. データ読み込み
3. QC実行 + before/after可視化
4. アストロサイト抽出 + マーカー発現プロット
5. lncRNA差次発現解析（GENCODE annotation merge）
6. 結果の中間保存

```python
# Cell 1
import scanpy as sc
import pandas as pd
import numpy as np
from pathlib import Path

sc.settings.figdir = Path("../results/M1/figures/")
sc.settings.figdir.mkdir(parents=True, exist_ok=True)

# Cell 2: load
adata = sc.read_h5ad("../data/raw/AD_001/full.h5ad")
print(adata)

# Cell 3: QC
sys.path.append("../code/02_qc")
from qc_pipeline import run_qc
adata_qc = run_qc(adata)
sc.pl.violin(adata_qc, ["n_genes_by_counts", "total_counts", "pct_counts_mt"], jitter=0.4, save="_QC_AD.png")

# Cell 4: astrocyte extraction
from astrocyte_extraction import extract_astrocytes
astro = extract_astrocytes(adata_qc, existing_label_col="cell_type")
sc.pl.umap(astro, color=["AQP4", "GFAP", "SLC1A2"], save="_astro_markers_AD.png")

# Cell 5: lncRNA filter
gencode_lncrna = pd.read_csv("../data/external/gencode_v44_lncRNA_ids.txt", header=None)[0].tolist()
lncrna_in_adata = [g for g in gencode_lncrna if g in astro.var_names]
print(f"lncRNAs in dataset: {len(lncrna_in_adata)}")

# Cell 6: differential expression case vs control
sc.tl.rank_genes_groups(astro, groupby="disease_status", method="wilcoxon", use_raw=False)
de_df = sc.get.rank_genes_groups_df(astro, group="AD")
de_df_lncrna = de_df[de_df["names"].isin(lncrna_in_adata)]
de_df_lncrna.to_csv("../results/M1/AD_POC_DE_lncRNA.csv", index=False)
print(f"Significant lncRNAs (q<0.05): {(de_df_lncrna['pvals_adj'] < 0.05).sum()}")

# Cell 7: save intermediate
astro.write("../data/intermediate/AD_001_astrocytes.h5ad")
```

- [ ] **Step 6: POC結果サマリーを書く**

ファイルパス: `results/M1/AD_POC_summary.md`

テンプレート:
```markdown
# AD scRNA-seq POC Summary — M1

## データセット
- ID: AD_001
- 出典: GSE######
- セル数: XXXX → QC後 YYYY

## アストロサイト抽出
- 抽出セル数: ZZZZ
- マーカー発現確認: AQP4 ✓ / GFAP ✓ / SLC1A2 ✓

## lncRNA差次発現
- データセット内lncRNA数: XXXX
- 有意（q<0.05）: YYY
- Top 10 上位lncRNA: [リスト]

## パイプラインの動作確認
- [x] ダウンロード自動化
- [x] QC pipeline
- [x] Astrocyte extraction
- [x] DE分析
- [x] 中間データ保存

## M2への持ち越し課題
- ALS / MS / MDD への展開
- Harmony統合
- 亜型クラスタリング
```

- [ ] **Step 7: コミット**

```bash
cd research/paper-lncRNA-Brain
git add code/01_data_ingestion/download_geo.py code/02_qc/ notebooks/03_AD_scRNA_POC.ipynb results/M1/AD_POC_summary.md
git commit -m "feat: M1 AD scRNA POC pipeline complete"
```

---

### Task 6: M1月末ゲートレポート作成（Week 4最終日, 2時間）

**目的**: M1の進捗・状態評価をレポートにまとめ、M2への移行可否を判断する。

**Files:**
- Create: `gates/M1_gate_2026-05-31.md`

- [ ] **Step 1: M1ゲートレポートを書く**

ファイルパス: `gates/M1_gate_2026-05-31.md`

```markdown
# M1 Gate Report — 2026-05-31

## 1. 科学的進捗（計画 vs 実績）

| タスク | 計画 | 実績 | 評価 |
|------|----|----|----|
| Task 0: リポジトリ初期化 | Week 1 | XX | ✓/△/✗ |
| Task 1: 文献監査 | Week 1 | XX | ✓/△/✗ |
| Task 2: データセット調査 | Week 1-2 | XX | ✓/△/✗ |
| Task 3: 計算環境構築 | Week 2 | XX | ✓/△/✗ |
| Task 4: AI model選定 | Week 2 | XX | ✓/△/✗ |
| Task 5: AD POC | Week 3-4 | XX | ✓/△/✗ |

総合進捗: XX%

## 2. 自分の状態（脳疲労チェック）

| 項目 | 状態 |
|----|----|
| 早朝覚醒 | あり/なし（頻度） |
| 睡眠の質 | 良/普通/悪 |
| 気分 | 安定/低下傾向 |
| 食欲 | 正常/低下 |
| 自律神経症状 | あり/なし |
| ジャーナリング継続 | ✓/✗ |
| 救急セット利用 | あり/なし |

総合: 良好/要注意/危険

## 3. 既存4本ライン状況

| 論文 | 状態 | 必要対応 |
|----|----|--------|
| TiBS | assessment待ち | なし |
| JB | assessment待ち | なし |
| Hepatology | assessment待ち | なし |
| IUBMB | assessment待ち | なし |

緊急対応: あり/なし

## 4. M2移行判断

選択肢:
- [ ] **A: T1継続**（M2-M6を当初計画通り進める）
- [ ] **B: T2シフト**（9ヶ月計画に変更）
- [ ] **C: T3シフト**（12ヶ月計画に変更）
- [ ] **D: 一時休止**（緊急休養）

判断根拠:
...

## 5. M2タスク優先順位

M1の結果を踏まえ、M2の重点を以下に設定:
1. ...
2. ...
3. ...

## 6. 次のM2プラン作成タスク

- [ ] M2 implementation plan を作成（writing-plans skill）
- [ ] 必要ならスコープ調整
```

- [ ] **Step 2: 先生との状態確認対話**

ゲート判断は先生の主観的状態評価が必須。Claude Codeとの対話で以下を確認：
- 物理的疲労感
- 精神的負荷感
- やり残し感（前倒し体質チェック）
- 予算申請（内藤記念5/26等）への影響

- [ ] **Step 3: コミット**

```bash
cd research/paper-lncRNA-Brain
git add gates/M1_gate_2026-05-31.md
git commit -m "docs: M1 gate report 2026-05-31"
```

---

## M2-M6 高レベルアウトライン（M1ゲート後に詳細化）

各月のゴールと主要タスクの方向性のみ記載。詳細プランは月末ゲート後に作成する。

### M2 (2026-06): scRNA-seq統合・QC完了
- ALS / MS / MDDのデータダウンロード（M1で確定したデータセット）
- 4疾患統合パイプライン（Harmony / scVI）
- アストロサイト抽出統合
- 月末ゲート②: アストロサイト亜型確定可否

### M3 (2026-07): 亜型lncRNAマーカー + turnover解析
- 反応性アストロサイト亜型（homeostatic / reactive / DAA）抽出
- 各亜型のlncRNAマーカー同定
- 疾患横断保存 vs 疾患特異lncRNA
- マウス公開SLAM-seq/TT-seqデータの取得・解析開始
- ヒト⇔マウス ortholog mapping pipeline構築
- 月末ゲート③: Layer 1+2結果固定

### M4 (2026-08): AI多モーダルモデル
- foundation model（M1選定済）のfine-tuning準備
- 配列・構造・turnoverの3モダリティ統合アーキ実装
- 訓練データセット構築（Layer 1出力をラベルに）
- 訓練・ハイパーパラメータ探索
- ベンチマーク（既存lncRNA function predictor比較）
- ⚠️ 並行で科研費基盤C執筆開始
- 月末ゲート④: AI出力確認

### M5 (2026-09): GWAS・eQTL・全validation
- ⚠️ 学期再開・後期授業（情報処理演習・生物系実習Ⅱ）
- GWAS colocalization（4疾患）
- eQTL/sQTL関連（GTEx, PsychENCODE）
- Perturb-seq公開データ統合（あれば）
- AIベンチマーク完成
- 月末ゲート⑤: ⚠️負荷自己評価必須・T2/T3シフト判断

### M6 (2026-10): 原稿執筆
- 図作成（BioRender）
- 原稿執筆（Introduction / Methods / Results / Discussion）
- 3段階polish（Claude → Gemini → ChatGPT）[feedback_high_impact_paper_workflow.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_high_impact_paper_workflow.md)
- 自己引用検証（PubMed / J-STAGE）[feedback_manuscript_reference_verification.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md)
- LZW TIFF圧縮 / 投稿フォーマット整備
- 月末ゲート⑥: 投稿可否最終判断

### 2026-11: Nature Communications投稿
- portal入力2-3 round確認 [feedback_scholarone_proof_iteration.md](../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_scholarone_proof_iteration.md)
- 投稿完了

---

## Self-Review チェック

✅ **Spec coverage**: 設計書のLayer 1, 2, 3すべてに対応するタスクをM1-M6に配置
✅ **Placeholder scan**: M1詳細はTBDなし、M2-M6はoutline段階であることを明示
✅ **Type consistency**: ファイル名・関数名（`run_qc`, `extract_astrocytes`）統一
✅ **Risk gates**: 月末ゲートが全月に配置済
✅ **Health checks**: 脳疲労チェックが全ゲートに必須項目として組込
✅ **References**: 関連メモリ・設計書への相対パス参照を記載

---

## 実行モード選択

プラン保存先: [plans/2026-05-01-M1-implementation-plan.md](plans/2026-05-01-M1-implementation-plan.md)

実行方式は2種類：

**1. Subagent-Driven（推奨）**: タスクごとに新しいサブエージェントを起動、私がレビュー、高速イテレーション

**2. Inline Execution**: 本セッション内で executing-plans skill 経由で逐次実行、チェックポイント付き

ただし本論文プロジェクトは**6ヶ月の長期プロジェクト**であり、M1だけでも4週間（先生の週8時間想定で32時間）かかります。Claude Code単独で「自動実行」する性質のものではなく、**先生が主体で進め、Claude Codeが各タスクで支援する**運用が現実的です。

そのため、推奨運用は：
- **タスク単位で先生が「これ手伝って」と指示** → Claude Code がそのタスクのコード生成・解析支援・レビューを実施
- **週次・月次でClaude Codeに進捗確認・ゲートレポート作成を依頼**
- **行き詰まったら設計書・プランを参照しながら相談**

