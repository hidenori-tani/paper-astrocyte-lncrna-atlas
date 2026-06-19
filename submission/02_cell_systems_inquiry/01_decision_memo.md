# Decision Memo: Pre-submission Inquiry vs Full Submission

**作成日**: 2026-05-12
**判断者**: 谷英典先生
**支援**: Claude Code（情報整理のみ）

---

## TL;DR（先生の判断のための要約）

**推奨**: **Pre-submission inquiry を先行**（オプションA）

**理由**：
- Cell Systems は Inquiry を**明示的に歓迎**しており、Thursday review + Friday return という**最速級の turnaround**
- 投稿 portal 操作・cover letter・reviewers・figures 最終化に時間がかかるところ、**Inquiry なら abstract + figures + legends だけで判定取得**できる
- Nat Neuro の soft reject 直後で、scope 不適合の早期検出が最重要（同じ過ちを避ける）
- 編集者から positive な感触を取れれば、その後の full submission 通過確率が大幅向上

**ただし以下の条件なら Full submission 直行も妥当**：
- 図と原稿の最終化に追加負荷をかけたくない事情がある
- Cell Systems の scope 適合性に高い自信がある（Gemini 査読では "natural home" 評価あり）

---

## 比較表

| 観点 | A: Inquiry 先行 | B: Full submission 直行 |
|------|----------------|------------------------|
| **判定までの時間** | Friday return（最速 3-5日） | 2-4週間（initial editorial decision） |
| **必要な準備物** | inquiry email + abstract + figures + legends | 全manuscript + STAR Methods + cover letter + reviewers + figures (LZW TIFF) + supplementary |
| **scope mismatch リスク** | 低（事前判定で除外） | 中（reject 時にロスタイム大） |
| **編集者との対話機会** | あり（positive な感触取得可） | 投稿時点では一方向 |
| **撤回しやすさ** | 高（Inquiry段階） | 低（Full submission 撤回は記録に残る） |
| **3段階polish 完了の必要性** | abstract + cover only（軽い） | manuscript 全体（重い） |
| **時間効率（best case）** | 1週間で full submission 開始可 | 1ヶ月待った後 reject なら最悪 |
| **時間効率（worst case）** | Inquiry reject → 即 pivot 可 | Full reject → editor の文面で次誌判定難 |

---

## 各オプションの詳細

### オプションA: Pre-submission Inquiry 先行（推奨）

**Cell Systems の Inquiry 慣行**：
- Email送信先：systems@cell.com
- 必要内容：title, abstract, figures with legends
- 編集者 review：Thursday mornings (Eastern US)
- 返答締切：Friday close of business
- 出典：[Cell Systems Information for Authors](https://www.cell.com/cell-systems/information-for-authors)

**推奨タイムライン**：
| 日 | アクション |
|----|-----------|
| 5/12 (火) | Inquiry email 草案作成（このフォルダ内）・3段階polish |
| 5/13 (水) | Polish 完了・docx化・先生 final review |
| 5/14 (木) | **送信**（Cell Systems の Thursday review に間に合う） |
| 5/15-16 | Friday response 待機 |
| 5/16 (金) または 5/17 (土) | Inquiry 結果受信 |

**Positive response の場合**：
→ 即座に full submission 準備（cover letter 確定・reviewers リスト確定・manuscript polish → STAR Methods 再構成 → LZW TIFF figures → Editorial Manager 投稿）

**Negative response の場合**：
→ 24時間以内に次誌（Brain, Acta Neuropathologica, Molecular Psychiatry）へ pivot 用 cover letter 準備

### オプションB: Full Submission 直行

**追加で必要な準備**：
1. STAR Methods 形式への再構成（既存 methods は通常形式）
2. Figures の matplotlib + BioRender 生成（現在 outline のみ）
3. LZW TIFF 圧縮
4. Cover letter 完成版
5. Suggested / Excluded reviewers 確定リスト（Excluded 3名以内）
6. Supplementary tables (Excel)
7. Data/Code availability（GitHub repo public 化 or anonymous reviewer access）
8. Editorial Manager portal 登録 + metadata 入力

**所要時間見積もり**：
- 図生成（M6 W1-3 planned）：1-2週間
- STAR Methods 再構成：3-5日
- Cover letter + reviewers + portal 準備：2-3日
- 3段階polish：1週間
- **合計**：3-4週間

---

## 戦略的考慮

### Nat Neuro reject の教訓

Editor Marin 氏の文面 "more appropriate for a specialist journal" は明確な scope シグナル。同じパターンを避けるため、**事前判定を取れるオプションA が安全策**。

### Cell Systems "natural home" 仮説の検証

Gemini が「Cell Systems は pure-Dry の natural home」と評価していたが、これは**仮説**。Inquiry で実証することで、Full submission の安心感が増す。

### 並行する他案件への影響

memory 確認：
- TiBS, JB, Hepatology, IUBMB Life — いずれも editorial assessment / 査読中
- Kcnq1ot1 Liver International — 5/12 投稿完了
- 内藤記念奨励金 — 5/15 学内提出、5/29 財団提出
- IDI2-AS1 アレルギー論文 — 次誌選定待ち

**先生の脳パワー保護**の観点で、Cell Systems を Inquiry 先行にすれば、5/15 の内藤記念提出と並走しても破綻しにくい。

---

## 推奨判断

✅ **オプションA（Inquiry先行）を推奨**

理由：
1. **時間効率**：1週間で scope 判定取得・worst case でも即 pivot 可
2. **リスク管理**：Nat Neuro soft reject の教訓を活かす
3. **負荷分散**：内藤記念 5/15 提出と並走可能
4. **TiBS流ワークフロー整合**：3段階polish を inquiry email から段階的に適用

ただし、先生が「もう scope は十分検討した・直接投稿したい」という判断なら**オプションB**も妥当。

---

## 確定後のアクション

**Aを選択する場合**：
1. [03_inquiry_email.md](03_inquiry_email.md) を3段階polish
2. PDF/docx 化
3. 5/14 (木) に Cell Systems editorial office へ email 送信

**Bを選択する場合**：
1. [02_format_compliance_check.md](02_format_compliance_check.md) の要修正点を全て実装
2. STAR Methods 再構成
3. 3段階polish 完走
4. Figures 生成（matplotlib + BioRender + LZW TIFF）
5. [04_cover_letter.md](04_cover_letter.md) + [05_reviewers_list.md](05_reviewers_list.md) を確定
6. Editorial Manager 投稿
