# 01 Decision Memo — Glia (Wiley) pivot

**作成日**: 2026-05-19（火）
**判断者**: 谷英典（Dr. ヒディ）
**状態**: 確定 → submission-ready

---

## 経緯

| 日付 | イベント |
|---|---|
| 2026-05-02 | Nature Neuroscience pre-submission inquiry 投稿 |
| 2026-05-11 | Nat Neuro soft desk reject（"more appropriate for a specialist journal than for the broad readership"）|
| 2026-05-12 | Cell Systems pre-submission inquiry 投稿 |
| 2026-05-16 | Cell Systems generic desk reject（"wider and more appreciative readership in another journal"）|
| 2026-05-16 | Brain (Oxford) full submission — BRAIN-2026-01597 |
| **2026-05-19** | **Brain desk reject**（Ammar Al-Chalabi, Deputy Editor・"do not rank sufficiently high in the competition for space"・"you say 'we' but you are a single author"）|

**4 連続 desk reject の構造**: いずれも科学的質ではなく fit / competition / readership 理由。Brain の editor 指摘で "we → I/passive" の文体問題が判明（単著であるため）。

---

## Pivot 判断

### 採用: **Glia (Wiley) への直接 full submission**

### Glia を選ぶ理由

1. **APC = 0**（subscription route 確定; OnlineOpen は optional, opt-out 可能）
2. **scope 完全一致**: アストロサイト × lncRNA × 神経疾患 が Glia の主流出版枠（2024-2025の precedent: Schröder PRDM16-DT・LOC100909675 × CTCF アストロサイト増殖・Zhang AK018453 EAE）
3. **specialist audience**: Nat Neuro / Cell Systems / Brain の "broad readership" reject パターンを回避
4. **Editor 親和性**: Helmut Kettenmann（Max Delbrück Center Berlin）はアストロサイト single-cell の世界的権威。本論文の cross-disorder snRNA-seq atlas は彼の関心領域に直撃
5. **dry / computational 受理実績**: 2024-2025 Glia に snRNA-seq / DAA / cross-disease 論文が多数受理されている
6. **single-author submission 許容**（Wiley/Glia 規定）

### 不採用となった選択肢

| 候補 | 不採用理由 |
|---|---|
| Brain Communications | OA only・APC £2,906（経済制約に合わない） |
| Acta Neuropathologica | IF~12 は Brain と同水準・desk reject パターン再発リスク。wet-bias risk |
| Molecular Neurobiology | Glia と比べ specialist 度が低い・第 2 候補に温存 |
| Mol Psychiatry | MDD 軸への再構成必要・4 疾患統合の核心が崩れる |

---

## Brain desk reject から Glia に向けた改稿（2026-05-19 単日完遂）

| 改稿項目 | 工数実測 | 状態 |
|---|---|---|
| "we" → "I" / passive 全置換 | ~1h | ✅ 完了（残存 0 件） |
| Reference 形式変換（AMA 数字 → Glia name-year）| ~2h | ✅ 完了（49 refs） |
| Abstract 圧縮（400w → 234w）| ~45min | ✅ 完了 |
| Main Points 新規作成（≤250 chars 3 bullets）| ~15min | ✅ 完了（246 chars） |
| Title 微調整（specialist audience 向け）| ~10min | ✅ 完了 |
| Cover letter 新規（Kettenmann/Ransom 宛・PRDM16-DT 差別化）| ~1h | ✅ 完了 |
| Suggested reviewers 更新（神経グリア・lncRNA 専門家 8 名）| ~30min | ✅ 完了 |
| build_glia_docx.py 新規・manuscript.docx ビルド | ~45min | ✅ 完了 |
| **合計** | **~6.5h** | ✅ 全工程完了 |

---

## 期待値

- **Best case**: editor triage を通り、査読に回り、major revision を経て受理（2027 年内受理 → 2028 年 4 月教授昇進審査に組み込み可能）
- **Realistic case**: 査読の上 major revision 要求（wet validation・LIFR-AS1 knockdown 等）→ revision 可否判断
- **Worst case**: Glia desk reject → Molecular Neurobiology（subscription, APC=0）→ Journal of Neurochemistry → Cellular and Molecular Neurobiology の梯子

---

## 撤退基準

以下のいずれかで **Glia 投稿後の戦略再評価**：

1. Glia desk reject（〜2-3 週で判明する想定）→ Molecular Neurobiology へ pivot（cover letter のみ書き直し、本文は流用可）
2. 査読に回ったが major revision 要求が wet validation を含む → 共同研究者開拓または revision 可否判断
3. 月末ゲートで脳疲労マーカー閾値超え → 戦略全体の T2/T3 シフト

---

## 並走する他案件への配慮

- 内藤記念奨励金（5/29 提出）→ ✅ **完了済**（先生報告 2026-05-19）
- BBA-GRM major revision 提出済（R1）・editor 返答待ち
- Kcnq1ot1 / IDI2-AS1 / TiBS / JB / IUBMB editorial assessment 待ち
- 装置運用世代の研究者本 / Doing and Being / The Photographic Mind 等 Kindle・ペーパーバック多数

→ Glia への 4 連続 reject 後の即日改稿は、本人の psychological resilience と Claude Code 装置運用の優位性を示すケース。Brain editor の "we / I" 指摘は将来の単著論文すべてに適用される構造的フィードバックで、本改稿パターンは再利用可能。

---

## 関連メモリ

- project_astrocyte_lncrna_paper_submission.md（要更新）
- feedback_high_impact_paper_workflow.md（TiBS 流 3 段階 polish）
- feedback_manuscript_reference_verification.md（自己引用検証）
- user_brain_fatigue_root_cause.md（脳疲労マーカー）
- feedback_hss_brake.md（突っ走り防止）

---

## Editor profile（Kettenmann 宛 cover letter の根拠）

**Helmut Kettenmann, Ph.D.**
- Max Delbrück Center for Molecular Medicine（Berlin）/ Chinese Academy of Sciences Institute of Brain Cognition and Brain Disease（深圳）
- アストロサイト・ミクログリアの電気生理学・single-cell トランスクリプトミクスの先導者
- *Physiology and Pathophysiology of Astrocytes*（CRC Press）共編者
- 4 疾患統合アストロサイト lncRNA atlas は彼の関心領域に直撃

**Bruce R. Ransom, M.D., Ph.D.**
- University of Washington School of Medicine
- アストロサイトイオン恒常性・代謝・脳虚血。比較的 wet 寄り

→ cover letter は両 EIC 宛、Kettenmann を意識した specialist astrocyte framing。
