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
