# GitHub 公開と Zenodo DOI 取得の手順（R#2 指摘14）

作成 2026-08-06。すべて実測で確認済み。推測で書いた箇所はありません。

> ## ✅ 完了（2026-08-06 23:12）
>
> | | |
> |---|---|
> | **Concept DOI（原稿に記載）** | **10.5281/zenodo.21824683** — 常に最新版へ解決 |
> | Version DOI v1.0.0-R1 | 10.5281/zenodo.21824684 |
> | Version DOI v1.0.1-R1（最新） | 10.5281/zenodo.21825125 — 寄託行列と DOI 入り原稿を含む |
> | 記録 | https://zenodo.org/records/21825125（public / open / embargo なし） |
> | 著者 | Tani, Hidenori — ORCID 0000-0001-6390-4136・所属あり・MIT |
>
> Concept DOI を `curl -sIL` で追跡し、`https://zenodo.org/records/21825125` に解決することを確認済み。
> 以下の手順は記録として残す（再実行の必要はない）。

---

## 0. 実測した現状（ここが出発点）

| 項目 | 実測結果 |
|---|---|
| `github.com/hidenori-tani/paper-astrocyte-lncrna-atlas` | **既に存在し PUBLIC**（最終 push 2026-05-25） |
| リモートの中身 | **コミット1個だけ**（`3d6584230` "Initial commit"）・50ファイル |
| ローカルの履歴 | `main` 29コミット、`v7-genetic-anchor` 63コミット |
| 履歴の関係 | **無関係**（共通祖先なし）→ 普通の `git push` は拒否される |
| ローカルの remote 設定 | **未設定** |
| リモート50ファイルのローカル存在 | **50/50 すべて存在**（欠落0） |
| リモートだけにあった内容 | `README.md` のみ（公開用の説明文）→ **2026-08-06 に全面書き直し済み** |
| 100MB 超の追跡ファイル | **0件**（`data/` は `.gitignore` 済み・h5ad は入らない） |
| `gh` CLI | インストール済み・`hidenori-tani` で認証済み・`repo` スコープあり |
| LICENSE | **無かった**（原稿は MIT と記載）→ 2026-08-06 に追加済み |

**結論：「public 化」は不要です。必要なのは、今回の改訂作業をリモートに反映することだけです。**

---

## 1. 先に決めていただく1点

リモートにある「コミット1個のスナップショット」をどう扱うか。

### 案A（推奨）：ローカルの履歴で置き換える

- リモートの50ファイルは全てローカルにあり、**失われる固有の内容はありません**
- 唯一固有だった公開用 README は、改訂内容に合わせて書き直し済み（旧版は「30-lncRNA コア」「Target journal: Molecular Neurobiology」と、**現在は誤りの記述**が残っています）
- 履歴が63コミットになり、査読者が求めた再現性の水準に合う

### 案B：`main` は残し、新ブランチに置く

- 非破壊だが、`main` に誤った記述が残り続ける
- Zenodo は既定ブランチのリリースを取るため、結局 `main` の扱いを決める必要が出る

---

## 2. GitHub 側の手順（案Aの場合）

`gh` は認証済みなので、**私が実行できます**。ご指示があれば代行します。手動で行う場合のコマンドは以下です。

```bash
cd ~/claude-work/research/paper-lncRNA-Brain

# (1) 改訂作業をコミット（パスを明示して、意図しないものを混ぜない）
git add -- LICENSE .zenodo.json README.md \
          code/11_validation_cohorts code/12_covariate_adjusted code/13_revision_analyses \
          results/M8_validation results/M9_covariate_adjusted \
          results/M10_replicated_core results/M11_revision \
          manuscript/v8_revision_R1 submission/08_brain_research_R1
git commit -m "revision(R1): donor-level reanalysis, independent ALS/MS cohorts, out-of-sample tests"

# (2) v7 の作業を main に取り込む（63コミットを一本化）
git checkout main
git merge v7-genetic-anchor --no-edit

# (3) remote を設定
git remote add origin https://github.com/hidenori-tani/paper-astrocyte-lncrna-atlas.git
git fetch origin

# (4) 置き換え（--force-with-lease：リモートが想定と違えば中止される安全版）
git push --force-with-lease origin main
```

**確認：** push 後に `gh repo view hidenori-tani/paper-astrocyte-lncrna-atlas --web` で
README が新しくなっていること、`code/11〜13` と `manuscript/v8_revision_R1` が見えることを目視確認します。

---

## 3. Zenodo 側の手順（先生のブラウザ操作・約5分）

Zenodo 公式ドキュメント（help.zenodo.org/docs/github/）で確認した現行の画面遷移です。

### 3-1. アカウント連携

1. https://zenodo.org を開く
2. 右上 **Sign up / Log in** → **Log in with GitHub**
3. GitHub の認可画面で **Authorize zenodo**

（既に Zenodo アカウントがある場合は、ログイン後にプロフィールメニュー →
**Linked accounts** → GitHub の **Connect**）

### 3-2. リポジトリを有効化 ← **リリースより前に必ず**

1. ヘッダーのプロフィールメニュー → **GitHub**
2. ヘッダーの **Sync now** をクリック
3. 一覧から **paper-astrocyte-lncrna-atlas** を探し、**スライダーを ON**
4. ページを再読み込みして、有効化された一覧に入っていることを確認

> 🚨 **順序が重要です。** Zenodo はスライダーを ON にした**後**に作成されたリリースだけを
> 取り込みます。先にリリースを作ってしまうと DOI は発行されず、作り直しになります。

### 3-3. リリースを作成すると DOI が自動発行される

```bash
cd ~/claude-work/research/paper-lncRNA-Brain
git tag -a v1.0.0-R1 -m "Brain Research revision R1: donor-level reanalysis with independent cohorts"
git push origin v1.0.0-R1
gh release create v1.0.0-R1 \
  --title "v1.0.0-R1 — Brain Research revision" \
  --notes "Donor-level, covariate-adjusted reanalysis with independent ALS and MS validation cohorts and out-of-sample resampling tests."
```

数分で Zenodo に記録が現れます。

### 3-4. DOI を原稿に入れる

Zenodo は **2種類の DOI** を発行します。

- **Concept DOI**（全バージョン共通・常に最新へ解決）← **論文にはこちらを書きます**
- Version DOI（このリリース固有）

Zenodo の記録ページ左側の **Versions** 欄に「Cite all versions」として出るのが Concept DOI です。
取得したら教えてください。原稿の

`manuscript/v8_revision_R1/10_statements.md` の **`DOI_PLACEHOLDER`**

を実際の DOI に置き換えて DOCX を再ビルドします（機械ゲートで置換漏れも検出できるようにします）。

---

## 4. 私が準備済みのファイル

| ファイル | 内容 |
|---|---|
| `LICENSE` | MIT（原稿の記載と一致。従来リポジトリには無かった） |
| `.zenodo.json` | DOI 記録のメタデータ。著者名・**ORCID 0000-0001-6390-4136**・所属が正しく入る（これが無いと GitHub のユーザー名だけの記録になります） |
| `README.md` | 改訂内容に全面書き直し。撤回した3つの主張も明記 |

---

## 5. 注意点

- **`data/` は push されません**（`.gitignore` 済み）。取得した h5ad 約2GBは含まれず、
  代わりに全ファイルの SHA-256 と取得スクリプトが入ります。これは査読者の要求
  （"exact input file checksums"）を満たす形です。
- Zenodo は公開リポジトリのみ対象です。今回は既に public なので問題ありません。
- DOI は**発行後に取り消せません**。リリース作成前に README とライセンスを確認してください。
