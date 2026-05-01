# RNA Foundation Model Selection — 2026-05-01

Layer 3（dynamic-aware functional embedding）でlncRNA配列を埋め込むためのpretrained foundation model選定。Web検索（2026年現在）と各モデルの公式ドキュメント・ライセンス精査の結果。

---

## 1. 候補モデル一覧

| Model | パラメータ | アーキテクチャ | 事前学習データ | License | 公式リポジトリ |
|------|---------|----------|------------|---------|----|
| **RNA-FM** | 99M | 12-layer BERT, 640-dim emb | RNAcentral (~25M) | **MIT** | [ml4bio/RNA-FM](https://github.com/ml4bio/RNA-FM) |
| **RiNALMo** | 650M | 33 Transformer blocks, 1280-dim, RoPE+SwiGLU+FlashAttn-2 | 36M ncRNA (RNAcentral, Rfam, nt, Ensembl) | **CC-BY-NC-ND** | [lbcb-sci/RiNALMo](https://github.com/lbcb-sci/RiNALMo) |
| **AIDO.RNA** | 1.6B | 32 layers, 2048 hidden | 42M ncRNA (~30B nucleotides) | **GenBio AI Community License** (custom) | [genbio-ai/AIDO.RNA-1.6B](https://huggingface.co/genbio-ai/AIDO.RNA-1.6B) |
| RNA-FM 650M variant | 650M | (RNA-FM拡大版・要確認) | — | MIT想定 | RNA-FM repo |

---

## 2. 評価軸別スコア

| 評価項目 | RNA-FM | RiNALMo | AIDO.RNA |
|--------|------|---------|---------|
| **lncRNA特異性能** | ✅ 既にlncRNA局在予測等で実証 | ✅ ncRNA分類で強い | ✅ SOTA (24/26タスク) |
| **モデルサイズ** | ✅ 小（99M） | △ 中（650M） | × 大（1.6B） |
| **GPU要求** | ✅ V100 24GB可 | △ A100 40GB推奨 | × A100 80GB必須 |
| **License** | ✅ **MIT（最自由）** | ❌ **CC-BY-NC-ND（非商用・改変禁止）** | △ Custom community license |
| **Fine-tuning容易性** | ✅ 公式APIあり | ✅ 公式repoあり | ✅ ModelGeneratorで対応 |
| **実装の枯れ具合** | ✅ Nature Methods 2024（成熟） | ✅ Nat Commun 2025（新しめ） | △ NeurIPS 2024 workshop（最新） |
| **メンテナンス** | ✅ 47 commits、エコシステム充実 | ○ 活発 | ○ 活発（Genbio AI主導） |
| **fine-tuning事例** | 多数（subcellular localization等） | 中（structure prediction系） | 新しい（事例蓄積中） |

---

## 3. ライセンス分析（重要）

### RiNALMoの問題

RiNALMoは **CC-BY-NC-ND 4.0** で、以下の制約があります：

- **NC**（NonCommercial）: 商用利用不可
- **ND**（NoDerivatives）: 改変・派生物作成不可

⚠️ 「派生物作成不可」は **fine-tuning でモデル重みを改変することが不明瞭** に解釈される可能性あり。学術論文での使用は通常OKとされるが、将来的に：

- 我々のfine-tuned modelを公開する際の制約
- 商用応用（創薬等）への展開が不可
- Nat Commun級論文では「reproducible research」のため重み公開が査読要件 → CC-BY-NC-NDではcompliance不明

→ **RiNALMoは使用回避を推奨**

### RNA-FM（MIT）の自由度

MIT license = **任意の用途で使用・改変・再配布可（著作権表示維持のみ要求）**。学術 and 商用両方OK。

### AIDO.RNA（Custom license）

GenBio AI Community Licenseの内容は要精読。基本的に学術用途は許可される設計だが、商用利用時の条件確認が必要。

---

## 4. 採用決定（M1段階）

### 🌟 採用: **RNA-FM（primary）+ AIDO.RNA（comparison/fallback）**

**理由**：

1. **RNA-FM（MIT）をprimary**
   - License最自由・将来制約ゼロ
   - 99M paramsで先生のGPU環境（M1判断中）にfit
   - lncRNA局在予測等の前例あり、実装が枯れている
   - Nature Methods 2024掲載の安定版
   - F5アーキテクチャでは「sequence encoder」モジュールに組み込む

2. **AIDO.RNA-1.6B（comparison/fallback）**
   - Layer 3 のablation studyで「small (RNA-FM) vs large (AIDO.RNA)」比較を実施
   - Reviewerに対する「scale経済性」証明
   - 訓練困難ならfine-tuningせずfeature extractor only利用可

3. **RiNALMo は不採用**
   - CC-BY-NC-NDのND制約が不明瞭
   - 学術論文では使えても、将来の応用展開（創薬・特許）で制約

### F5アーキテクチャでの組込み方

```
[Input]                    [Encoder]                [Fusion]
配列                  →  RNA-FM (99M)         ─┐
二次構造（RNAfold）   →  CNN/Transformer       ├→ Cross-modal Attention → Astrocyte function head
turnover動態         →  MLP/Embedding         ─┘
```

---

## 5. M2-M4タスクへの展開

### M2 W1（2026-06）：環境準備
- [ ] RNA-FM repoクローン・動作確認
- [ ] サンプルlncRNA配列でembedding抽出テスト
- [ ] AIDO.RNA-1.6B inference用GPU memoryプロファイル

### M3（2026-07）：Layer 1実データ統合後
- [ ] アストロサイト発現lncRNAリスト確定
- [ ] RNA-FMでembedding抽出（数千〜万配列）

### M4（2026-08）：F5訓練
- [ ] sequence encoder (RNA-FM) + structure encoder + turnover encoder の統合アーキ実装
- [ ] PyTorch Lightning でfine-tuning パイプライン
- [ ] AIDO.RNA-1.6B との比較ベンチマーク

---

## 6. ベンチマーク戦略（査読対策）

論文中で以下のベンチマークを必ず実施し、reviewerの想定反論を潰す：

| ベンチマーク | 比較対象 | 期待される結果 |
|----------|--------|-----------|
| Sequence-only baseline | RNA-FM only | turnover-aware F5が上回る |
| F5 vs configure ablations | F5 - turnover modality, F5 - structure modality | turnover modalityが寄与する |
| F5 vs既存lncRNA function predictor | lncFinder, DeepLNC, LncADeep 2.0 | F5が新タスク（亜型予測）でリード |
| F5 RNA-FM vs F5 AIDO.RNA | 同じF5で encoderだけ差し替え | scale-up効果を可視化 |

---

## 7. リスクと対処

| リスク | 対処 |
|------|----|
| RNA-FMがlncRNA特化タスクで弱い | M2 W1でlncRNA局在予測等のbenchmark再現確認 → 弱ければAIDO.RNAに切替 |
| AIDO.RNA inferenceがGPU不足で動かない | feature extractor only利用（重み更新なし）でfit |
| 新しい model（2026年以降）が登場 | M3で再サーベイ・必要なら入れ替え |
| License解釈の問題 | 投稿前に学内法務 or 共著者と確認 |

---

## 8. 関連References

- **RNA-FM**: Chen et al. *Nature Methods* 2024 — [GitHub: ml4bio/RNA-FM](https://github.com/ml4bio/RNA-FM)
- **RiNALMo**: Penić et al. *Nature Communications* 2025 — [PMC12219582](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219582/)
- **AIDO.RNA**: Zou et al. *NeurIPS 2024 Workshop / bioRxiv* — [Hugging Face: genbio-ai/AIDO.RNA-1.6B](https://huggingface.co/genbio-ai/AIDO.RNA-1.6B)
- **A Comparative Review of RNA Language Models** (2025) — [arXiv:2505.09087](https://arxiv.org/pdf/2505.09087)

→ 上記論文情報は最終投稿時に [feedback_manuscript_reference_verification.md](../../../../.claude/projects/-Users-tanihidenori-claude-work/memory/feedback_manuscript_reference_verification.md) に従って著者・DOI・誌名再検証必須。

---

## 9. 結論

**Primary: RNA-FM（MIT、99M params）**
**Comparison: AIDO.RNA-1.6B（custom license、SOTA performance）**
**不採用: RiNALMo（CC-BY-NC-ND license制約）**

この選定でM4の本訓練に着手可能。GPU環境が確定すれば（先生の判断待ち）即座にM2 W1のembedding抽出テストを開始できる。
