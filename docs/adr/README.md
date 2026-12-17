# 架構決策紀錄（ADR）

本資料夾記錄 Formosa UX 的重要決策。每份 ADR 依需求文件 §十六 的欄位撰寫：決策背景、問題定義、候選方案與優缺點、實際證據、採用理由、放棄其他方案的理由、長期維護影響、潛在風險、未來遷移成本，另加「重新檢討的條件」。

目前的 12 份 ADR 都是 Phase 0 研究後提出的提案，**沒有一份已經採用**。每一份都要由專案擁有者確認後才算定案。需求文件 §二十 另外規定：授權、重大架構、對外發布、付費服務、敏感資料傳輸與不可逆操作，都要先確認。

「需求文件」指專案擁有者提供的需求說明（`REQUIREMENTS.md`，Phase 0 工作筆記，未公開）；各節摘要見 [requirements-summary.md](../planning/requirements-summary.md)。

## 狀態定義

| 狀態 | 意思 |
|---|---|
| Proposed | 依 Phase 0 證據提出的建議，等待專案擁有者確認。 |
| Proposed — needs owner decision | 主要決定本身是 D1–D9 之一（見 [decisions-needed.md](../planning/decisions-needed.md)），要專案擁有者在選項之間選擇。選擇之前不能定案。 |
| Accepted | 專案擁有者已確認，可以依此實作。 |
| Rejected | 不採用。保留紀錄與理由。 |
| Superseded by NNNN | 已被編號 NNNN 的 ADR 取代。 |

## 索引

| 編號 | 主題 | 狀態 | 待專案擁有者決定 |
|---|---|---|---|
| [0001](0001-positioning-and-scope.md) | 定位與範圍 | Proposed | MVP 範圍邊界與差異化說法（O2） |
| [0002](0002-rule-data-single-source-of-truth.md) | 規則資料是單一事實來源；規則格式 | Proposed | 無 |
| [0003](0003-engine-approach.md) | 檢查引擎的做法 | Proposed | 實作語言（D6，與 0004 一起） |
| [0004](0004-implementation-language-and-distribution.md) | 實作語言與發布方式 | Proposed — needs owner decision | 參考引擎的語言與發布通路（D6）、發布前的商標查詢（D7） |
| [0005](0005-lexical-layer.md) | 用語層（字元層與詞彙層） | Proposed | 分層方式、zhtw-mcp 轉接器、樂詞網臺灣欄的地位（O1），隨本 ADR 確認；與上游聯絡要另外同意（D8） |
| [0006](0006-context-and-role-model.md) | 情境與角色模型 | Proposed | 缺少資訊的規則是否進 MVP（O2） |
| [0007](0007-extraction-tiers-and-formats.md) | 擷取分層與格式順序 | Proposed | 無 |
| [0008](0008-autofix-policy.md) | 自動修正政策 | Proposed | 無 |
| [0009](0009-integration-order-and-ci-gate.md) | 整合順序；以 CI 為關卡 | Proposed | 外部 LLM 實驗（D4）；先做 skill 還是引擎、CI 原生格式放在哪個階段（O2） |
| [0010](0010-style-profiles-and-default.md) | 風格 profile 與預設值 | Proposed — needs owner decision | 預設 profile，或不設預設（D2） |
| [0011](0011-evaluation-and-benchmark-governance.md) | 評估與 benchmark 治理 | Proposed — needs owner decision | 母語標註預算（D3）、codex 題目（D5）、外部 LLM 實驗（D4）、內部影子語料（D9） |
| [0012](0012-licensing.md) | 授權方案；名稱與商標 | Proposed — needs owner decision | 授權方案（D1，在第一個外部 PR 之前）、發布前的商標查詢（D7） |

標為 Proposed — needs owner decision 的是 0004（D6）、0010（D2）、0011（D3、D4、D5、D9）、0012（D1、D7），因為它們的主要決定就是 D1–D9 之一。其他 ADR 的待決事項是附帶的；這些 ADR 本身只需要擁有者接受（O4）。D、O 編號見 [decisions-needed.md](../planning/decisions-needed.md)。

ADR 之間的關係：

- 0002 定義的規則資料與 JSON Schema，是 0003、0004、0005、0006、0010 共用的契約。
- 0011 管所有對外的品質宣稱。其他 ADR 引用的數字，在 0011 的條件達成之前，只代表 Phase 0 原型在合成題與開源語系檔上的結果。
- 0012 決定哪些資料可以進 repo，會影響 0005、0010、0011。

所有待決事項與先後順序整理在 [../planning/decisions-needed.md](../planning/decisions-needed.md)。

## 證據的讀法

- **證據日期**：2026-12-16。之後上游的變動沒有反映在這些 ADR 中。
- **出處**：ADR 引用 Phase 0 工作筆記（未公開），以檔名與節次標示，例如 `verify/licences.md` C13。公開的研究整理見 [../research/phase-0-report.md](../research/phase-0-report.md) 與 [../research/experiments/README.md](../research/experiments/README.md)。
- **輪次**：研究分三輪，第二、三輪修正了不少第一輪的說法。說法衝突時，第三輪優先於第二輪，第二輪優先於第一輪。數字一律取最後一次量測的值。
- **數字**：保留分母。方括號是 95% 信賴區間；除非另外註明，都是 Clopper-Pearson 精確區間。
- **標記**：VERIFIED 表示 Phase 0 重做或讀過原始資料確認；REPORTED 表示只有來源自己的說法；UNKNOWN 表示沒有查到或無法查證。
- **標註的限制**：到 Phase 0 為止，所有標籤都出自同一個模型家族（Claude；另有 180 題由 codex 撰寫，再由 Claude 審核）。文中的 κ 都是同一家族內的再測一致性，不是母語人士之間的一致性。沒有臺灣母語人士參與標註。這些數字不能當成對外的品質宣稱（ADR 0011）。
- **不入庫的內容**：測試題原文、量測語料的字串、中間層詞表都不在 repo 中。ADR 只用題目 ID、數量與少數例詞描述。

## 新增、修改與取代

1. 複製 [0000-template.md](0000-template.md)，取下一個編號，檔名用 `NNNN-short-kebab-slug.md`。
2. 新 ADR 一律從 Proposed 開始。
3. 已 Accepted 的 ADR 不改決策內容。要改變決策時，寫一份新的 ADR，並把舊 ADR 的狀態改為 `Superseded by NNNN`。錯字與失效連結可以直接修正。
4. 每份 ADR 都有「重新檢討的條件」。條件成立時，開新的 ADR，或在 [../PROGRESS.md](../PROGRESS.md) 記錄為什麼不需要改。

## 相關文件

- [../research/phase-0-report.md](../research/phase-0-report.md)：Phase 0 研究報告
- [../research/gap-analysis.md](../research/gap-analysis.md)：功能缺口分析
- [../research/comparison-matrix.md](../research/comparison-matrix.md)：開源專案比較矩陣
- [../research/sources.md](../research/sources.md)：來源清單
- [../research/licensing.md](../research/licensing.md)：授權分析
- [../research/risks.md](../research/risks.md)：風險清單
- [../research/assumptions.md](../research/assumptions.md)：假設清單
- [../research/experiments/README.md](../research/experiments/README.md)：實驗紀錄
- [../planning/mvp.md](../planning/mvp.md)：MVP 範圍
- [../planning/roadmap.md](../planning/roadmap.md)：分階段計畫
- [../planning/decisions-needed.md](../planning/decisions-needed.md)：待專案擁有者決定的事項
