# M6 Colab セットアップガイド — 手作業 3 ステップ

**先生の手作業はわずか3ステップ**。すべて含まれた notebook を Colab にアップして実行するだけ。

---

## 📦 必要なもの

- Google アカウント（hidey0001@gmail.com で OK）
- ブラウザ（Chrome / Safari / Firefox）

**追加の手順・支払い・登録は一切不要**

---

## 🚀 3 ステップ

### ステップ 1: Colab を開く（30秒）

ブラウザで [colab.research.google.com](https://colab.research.google.com) を開き、Google アカウントでサインイン。

---

### ステップ 2: Notebook をアップロード（30秒）

左上の **File → Upload notebook** をクリック。

ローカルから以下のファイルを選択：

```
/Users/tanihidenori/claude-work/research/paper-lncRNA-Brain/code/06_M6_colab/M6_F5_full_pipeline.ipynb
```

→ Colab にロードされます。

---

### ステップ 3: GPU を有効化して実行（1分）

1. **Runtime → Change runtime type** をクリック
2. **Hardware accelerator** を **T4 GPU** に変更 → **Save**
3. **Runtime → Run all** をクリック

これで完了です。

---

## ⏱️ 何が起きるか（約 2-3 時間・自動）

```
0:00 - GPU確認 (10秒)
0:00 - Drive マウント (Google認証ダイアログが1回表示・承認)
0:01 - 訓練データ展開 (5秒)
0:01 - 依存パッケージインストール (2分)
0:03 - 構造特徴量計算 (1分)
0:04 - RNA-FM Fine-tuning (5-fold cross-validation)
        Fold 1/5: 20分
        Fold 2/5: 20分
        Fold 3/5: 20分
        Fold 4/5: 20分
        Fold 5/5: 20分
2:24 - 結果保存 (10秒)
完了
```

合計：約 **2.5 時間**

---

## 📊 完了後の出力

Google Drive の `F5_M6_results/` フォルダに以下が保存されます：

```
F5_M6_results/
├── M6_results_summary.json    # AUC、比較結果のサマリ
├── fold_1_checkpoint.pt        # 訓練済モデル fold 1
├── fold_2_checkpoint.pt
├── fold_3_checkpoint.pt
├── fold_4_checkpoint.pt
└── fold_5_checkpoint.pt
```

---

## ⚠️ もし途中でセッションが切れたら

**Colab Free は 12時間で自動切断・90分の無操作で切断**することがあります。

**対処**：
1. ブラウザのタブを開いたままにする（最低限のキーボード操作・タブ切替えがあれば OK）
2. 切れた場合：再度 **Runtime → Run all** をクリック → 続きから再開可能（fold ごとにチェックポイント保存）

---

## 🆘 トラブルシューティング

### "GPU 未設定" と表示される
→ ステップ 3 の Runtime → Change runtime type を再確認。T4 GPU が選ばれているか。

### Drive マウント失敗
→ 認証ダイアログでアカウントを選んで承認。ポップアップブロックを許可。

### "Disk full" エラー
→ Colab の `/content/` は 100GB あるので通常問題なし。Drive 側のストレージを確認。

### "CUDA out of memory" エラー
→ batch_size を 4 → 2 に減らす（コード内に明示的に書いてあります）。

---

## 📞 結果が出たあとの次の作業（自動・手作業不要）

完了後、`M6_results_summary.json` の中身を Claude に教えてください：

```json
{
  "fold_aucs": [...],
  "mean_auc": 0.XX,
  "improvement_over_M5": 0.XX
}
```

これを Manuscript Result 5 に統合し、論文の最終版に組み込みます。

---

## 💰 コスト

**完全無料**。Colab Free GPU、Google Drive 15GB 無料枠を使います。

クレジットカード登録・サブスクリプション・課金は一切ありません。

---

## まとめ

```
手作業: 3 ステップ・約 2 分
待機時間: 約 2.5 時間（自動・放置 OK）
コスト: ¥0
```
