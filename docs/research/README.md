# 研究文件索引

狀態：Phase 0 研究與 Phase 1 試行已完成。證據日期分別為 2026-12-16、2026-12-17。

這個資料夾放 Phase 0 的研究與 Phase 1 的實驗紀錄。架構方向寫在 ADR，2026-12-17 已全部 Accepted；擁有者的決定與仍待決的事項見 [decisions-needed.md](../planning/decisions-needed.md)。

`docs/` 下的文件（包括本資料夾）以 CC BY 4.0 授權，標示在 `REUSE.toml`；文件中附出處的簡短引文仍屬原權利人，依原權利人的條件使用。

## REQUIREMENTS §十七 的產出

| §十七 列的產出 | 檔案 | 內容 |
|---|---|---|
| 研究報告 | [phase-0-report.md](phase-0-report.md) | 方法、主要結果、架構方向、限制、反面證據、待決事項 |
| 來源清單 | [sources.md](sources.md)、[sources.json](sources.json) | 合併、去重，並套用 round 2 與 round 3 更正後的來源登錄 |
| 開源專案比較矩陣 | [comparison-matrix.md](comparison-matrix.md) | 依 REQUIREMENTS §5.5 的比較點，比較有採用價值的來源 |
| 授權分析 | [licensing.md](licensing.md) | 授權方案 A–E、可以與不可以進 repo 的內容、顯名義務、名稱與商標 |
| 功能缺口分析 | [gap-analysis.md](gap-analysis.md) | 既有工具的介面層計分、站得住的差異化、Formosa 原型自己的缺口 |
| 潛在風險 | [risks.md](risks.md) | 風險登錄 |
| 尚未確認的假設 | [assumptions.md](assumptions.md) | 假設登錄：已驗證、被推翻、未驗證，附證據 |

## Phase 1 試行與重標

標籤都來自同一模型家族，沒有母語人工標註，數字只供內部參考。

- [E1 第 11 節](experiments/e1-ui-role-rules.md)記錄 `formal` 重算、標註偏離與擁有者保留兩份標籤的決定。
- [CF1](experiments/cf1-context-facts-trial.md) 檢查能否從程式碼推出情境事實，建議缺資訊規則延後。
- [G12 第 11 節](experiments/g12-extraction-census.md)記錄 G12 與 V11 的同模型盲重標。EXCL 的非 UI 比例不穩。

## 其他相關文件

| 檔案 | 內容 |
|---|---|
| [experiments/README.md](experiments/README.md) | 實驗紀錄：E1（依 UI 角色的規則）、E2（詞彙後端）、G5（詞彙中間層）、G12（擷取普查）、G16（內容設計原則） |
| [../adr/README.md](../adr/README.md) | 架構決策紀錄 ADR 0001–0012，2026-12-17 全部 Accepted |
| [../planning/mvp.md](../planning/mvp.md) | MVP 範圍、非目標、驗收條件 |
| [../planning/roadmap.md](../planning/roadmap.md) | Phase 1–6 與各階段的關卡 |
| [../planning/decisions-needed.md](../planning/decisions-needed.md) | 擁有者的決定（2026-12-17）與仍待決的事項、選項與建議 |
| [../planning/requirements-summary.md](../planning/requirements-summary.md) | 專案需求文件（REQUIREMENTS，未公開）各節的摘要，以及回應各節的文件 |
| [../PROGRESS.md](../PROGRESS.md) | 專案進度與接續方式 |
| [../../AGENTS.md](../../AGENTS.md) | 給 AI agent 的工作說明 |

## 建議閱讀順序

- **要做決定的人：** [decisions-needed.md](../planning/decisions-needed.md) → [phase-0-report.md](phase-0-report.md) 第 1 節（摘要）與第 9 節（擁有者的決定）→ [licensing.md](licensing.md) → [ADR 索引](../adr/README.md)。
- **想參與開發的人：** [phase-0-report.md](phase-0-report.md) → [gap-analysis.md](gap-analysis.md) → [experiments/](experiments/README.md) → [mvp.md](../planning/mvp.md)。
- **接手的 AI agent：** [AGENTS.md](../../AGENTS.md) → [PROGRESS.md](../PROGRESS.md) → 本索引 → [ADR 索引](../adr/README.md)。

## 證據慣例

這些慣例適用於本資料夾的所有文件。

- **狀態標記。**
  - VERIFIED：在原始碼、官方文件或實際執行中確認。
  - REPORTED：只有作者、廠商或二手的說法，沒有獨立重現。
  - UNKNOWN：無法取得或無法確認（例如要登入、頁面回 403、要瀏覽器才能查）。
- **查核判定**（round 2）：CONFIRMED（重現成立）、CORRECTED（大意成立，但數字或細節要改）、REFUTED（不成立）、UNVERIFIABLE（拿不到一手資料）。
- **比例。** 一律寫出分母，例如 68/141 = 0.482。除非另有說明，方括號是 exact Clopper-Pearson 95% 信賴區間；單尾的上界會另外註明。
- **預先登錄。** 實驗與補查在量測前寫下門檻與判讀規則，並記錄 sha256。事後加做的分析標「事後」，不改變判定。
- **輪次優先。** 同一件事有多輪結果時，以較晚的一輪為準：round 3 > round 2 > round 1。被更正的 round-1 數字不再使用；目前採用的值列在 [phase-0-report.md](phase-0-report.md) 2.4 節。
- **標註者。** 目前所有標籤都出自同一個模型家族（Claude；部分測試題的措辭由 codex 產生，再由 Claude 審過）。文中的 κ 是同一家族的重測一致性，不是標註者之間的一致性。沒有任何臺灣母語人士參與標註。
- **內部參考。** 擁有者在 2026-12-17 決定不出母語標註的預算（D3 選 (c)）。所以 Phase 0 的數字，以及日後只有同一模型家族標籤的數字，都只當內部參考，不當產品的品質宣稱；在摘要中引用時，標明「內部參考」。已發布的數字保留，它們是附帶限制的量測。
- **協調者。** 指 Phase 0 負責整合三輪研究、寫出這些文件的 agent。文中的「協調者建議」不是決定。
- **日期。** Phase 0 的證據日期是 2026-12-16。版本、star 數、套件與名稱是否被占用，都以這一天為準。

## 工作筆記（未公開）

Phase 1 的三項實驗另有未公開的預先登錄、標籤、掃描與計分紀錄，檔名見各實驗的重現段落。

Phase 0 的證據來自 Phase 0 工作筆記（未公開），以檔名引用，例如 `verify/licences.md`、`gaps/g11-competitors.md`。檔案清單見 [phase-0-report.md](phase-0-report.md) 附錄。

工作筆記包括：9 份 round-1 研究 dossier 與 469 筆來源登錄、round-2 查核報告與實驗紀錄、round-3 補查報告、360 題 held-out、自寫腳本，以及釘選版本的第三方 repo 與網頁副本。

下列內容不放進 repo：

| 內容 | 為什麼不放 | repo 裡放什麼 |
|---|---|---|
| 第三方網頁、規範與指南的原文 | 授權不允許，或授權不明 | 出處、位置、結構與數量；最多一小段附出處的引文 |
| 量測語料的字串 | 多數是 AGPL、GPL、MPL 或自訂授權；乾淨層中 copyleft 或自訂授權占 92.9% | 只有計數與比例 |
| E1 held-out 的題目 | codex 產出的 176 題（另有 4 題經 Claude 修改）使用條款未確認（D5）；Claude 撰寫的題目：授權方案已定（方案 C），但要不要公開還沒決定，以 CC0 公開前要先確認 100% 原創 | 只以題目 ID 引用，例如 `e1h-confirm-04` |
| G5 的詞彙中間層詞表 | v1 沒有通過發布門檻：warning＋error 旗標的誤報占比 63.5% [57.0, 69.3]（加權 157.4/248）；以 P5-dev 校正、在 P5-test 上量仍有 42.1% [26.3, 59.2]（16/38）。也還沒有母語審稿 | 設計、欄位與量測結果 |
| 沒有授權的程式與詞表（例如 ui-microcopy） | 視為保留所有權利 | 結構與數量的描述 |
| 原型 S1（規則檔與引擎） | Phase 0 只發布文件；原型是實驗用的凍結版本（v0.1.0），留在工作筆記 | 規模與實驗結果 |
| G12 個人專案的名稱、commit 與代號對照 | 個人開發者的 repo 不公開列名 | 代號 P01–P22、層、授權與通道（[experiments/g12-extraction-census.md](experiments/g12-extraction-census.md) 第 9 節） |

如果要重現某個數字，工作筆記中保留了腳本、釘選的 commit 與 sha256；各實驗的重現說明見 [experiments/](experiments/README.md)。
