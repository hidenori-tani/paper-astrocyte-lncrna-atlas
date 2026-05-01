# Environment Setup Log

## GPU Environment Selection（先生判断待ち）

### 評価対象

#### 1. 横浜薬科大学 内部GPU
- **アクセス**: 学内サーバ確認必要
- **スペック**: 確認待ち
- **コスト**: 無料 / 学内利用枠
- **メリット**: コスト最小・データ制約なし
- **デメリット**: スペック未知数・他研究室との共用可能性
- **アクション**: 川嶋先生・三好先生・情報科に問合せ要

#### 2. Google Colab Pro+
- **スペック**: A100 40GB or V100、最大24時間連続
- **コスト**: 約 $50/月
- **メリット**: 即時開始可能・セットアップ最小
- **デメリット**: 連続稼働制限・大規模訓練に不向き
- **適用フェーズ**: M3-M4の中規模実験向け

#### 3. Lambda Cloud / Paperspace / RunPod
- **スペック**: A100 80GB / H100 利用可能（時間課金）
- **コスト**: A100 80GB ≈ $1.5/時間
- **メリット**: 必要時のみ起動・大規模訓練対応
- **デメリット**: クレカ登録必要・budget管理要
- **適用フェーズ**: M4の本訓練向け

#### 4. AIST経由（既存ネットワーク）
- **アクセス**: 廣瀬先生・落谷先生ルートで打診可？
- **スペック**: ABCI（最大級）
- **コスト**: 学術利用枠
- **メリット**: 大規模対応・コスト低
- **デメリット**: アカウント取得・利用申請の手続き
- **適用フェーズ**: M4以降の大規模実験

### 推奨パス（Claude Codeからの提案）

**段階的GPU調達**：

1. **M1-M2前半**: CPU only OK（QC・前処理メイン）→ ローカルMac mini / 学内デスクトップ
2. **M2後半-M3**: Google Colab Pro+ で scRNA-seq統合（Harmony / scVI 軽量GPU運用）
3. **M4本訓練**: Lambda Cloud A100 80GB で **F5マルチモーダルAI訓練**（実時間2-4週間想定）
4. **M5以降**: Colab Pro+ レベルで充分

→ M1 W2-W3で先生が「学内GPU」 or 「クラウド前提」 を判断する。

---

## Conda Environment

ファイル: [environment.yml](environment.yml)

### 構築手順

```bash
cd research/paper-lncRNA-Brain/code/env

# Conda未導入なら Miniforge or Mambaforge を推奨
# https://github.com/conda-forge/miniforge

# Environment作成
mamba env create -f environment.yml  # mamba (高速版) 推奨
# または
conda env create -f environment.yml

# Activate
conda activate astrocyte-lncrna

# 追加pip依存
pip install -r requirements-extra.txt

# 動作確認
python -c "import scanpy as sc; import torch; print('scanpy:', sc.__version__, 'torch:', torch.__version__, 'CUDA:', torch.cuda.is_available())"
```

### 想定出力
```
scanpy: 1.10.x torch: 2.x.x CUDA: True (or False if CPU only)
```

### トラブルシューティング

#### macOS Apple Silicon (M1/M2/M3)
- `pytorch-cuda=12.1` は M シリーズで使えない → `pytorch::pytorch` のみで MPS バックエンド使用可
- `environment-mac.yml` を別途作成が必要かも

#### SSL Cert verification failed
- Python urllib SSL エラーが M1 Task 1 で発生
- 対処: curl経由（subprocess呼出）に書き換え済 [pubmed_audit.py](../01_data_ingestion/pubmed_audit.py)

---

## RNA Foundation Models（M1 Task 4 詳細別記）

詳細評価: [results/M1/foundation_model_selection.md](../../results/M1/foundation_model_selection.md)

採用候補（M1 Task 4現時点）：
- **RNA-FM** （ml4bio・100M params・MIT license候補）
- **RiNALMo** （2024・non-coding RNA pretrained）

採用最終決定はM1 W2末。
