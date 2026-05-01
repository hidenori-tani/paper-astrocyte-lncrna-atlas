# Astrocyte lncRNA Paper Project

**目的**: AD・ALS・MS・MDD 4疾患を横断するアストロサイトlncRNA × turnover × AI予測のDry論文

**設計書**: [2026-05-01-astrocyte-lncrna-paper-design.md](2026-05-01-astrocyte-lncrna-paper-design.md)

**実装プラン**:
- M1: [plans/2026-05-01-M1-implementation-plan.md](plans/2026-05-01-M1-implementation-plan.md)

**ステータス**: M1進行中（2026-05）

**投稿目標**: 2026-11 Nature Communications

## ディレクトリ構造

```
.
├── 2026-05-01-astrocyte-lncrna-paper-design.md  設計書
├── plans/                                        実装プラン（月次）
├── code/                                         解析スクリプト
│   ├── env/                                      conda env / requirements
│   ├── 01_data_ingestion/                        データダウンロード
│   ├── 02_qc/                                    QC・前処理
│   └── ...                                       (M2以降で追加)
├── data/                                         データ（gitignore対象）
│   ├── raw/                                      公開データ未加工
│   └── intermediate/                             中間データ
├── notebooks/                                    Jupyter notebooks
├── results/                                      結果（図・表・サマリー）
│   └── M1/                                       月別
├── manuscript/                                   原稿（M6以降）
└── gates/                                        月末ゲートレポート
```

## Quick start（M1中盤以降）

```bash
cd code/env
conda env create -f environment.yml
conda activate astrocyte-lncrna
```

## 関連メモリ・文書

- 戦略: [llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md](../../llm-wiki/wiki/analyses/lncrna_astrocyte_teacher_context.md)
- 並走中の他プロジェクト: TiBS / JB / Hepatology / IUBMB / SPReAD / 内藤記念

## ライセンス・データ利用方針

- 公開データのみ使用（GEO, SRA, dbGaP申請待ち含む, GTEx, OpenTargets, GWAS Catalog）
- dbGaP制限データは別途申請手続き
- 解析コードは投稿時にGitHub公開予定
