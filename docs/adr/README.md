# 架構決策紀錄（ADR）

本資料夾記錄 Formosa UX 的重要決策。每份 ADR 依需求文件 §十六 的欄位撰寫：決策背景、問題定義、候選方案與優缺點、實際證據、採用理由、放棄其他方案的理由、長期維護影響、潛在風險、未來遷移成本，另加「重新檢討的條件」。

目前的 12 份 ADR 是 Phase 0 研究後提出的提案。2026-12-17 專案擁有者在 Phase 0 追蹤項目上回覆，12 份都改為 Accepted：

- 0004、0010、0012 隨擁有者對 D6、D2、D1 的選擇接受。
- 0001–0003、0005–0009 與 0011 照提案接受（O4；擁有者的話：「照提案先接受，之後有意見再改」），連同 D3、D4 等決定要求的修改。ADR 列了幾個方案、擁有者沒有逐一指定的地方，接受的是該 ADR 自己的建議；各 ADR 的狀態列寫明是哪一個方案。

之後要改，依下面「新增、修改與取代」的規則，寫新的 ADR 取代舊的。需求文件 §二十 另外規定：授權、重大架構、對外發布、付費服務、敏感資料傳輸與不可逆操作，都要先確認。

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

| 編號 | 主題 | 狀態 | 接受方式 | 待專案擁有者決定 |
|---|---|---|---|---|
| [0001](0001-positioning-and-scope.md) | 定位與範圍 | Accepted（2026-12-17） | 照提案（O4），方案 C | 無 |
| [0002](0002-rule-data-single-source-of-truth.md) | 規則資料是單一事實來源；規則格式 | Accepted（2026-12-17） | 照提案（O4），方案 D | 無 |
| [0003](0003-engine-approach.md) | 檢查引擎的做法 | Accepted（2026-12-17） | 照提案（O4），方案 D | 無 |
| [0004](0004-implementation-language-and-distribution.md) | 實作語言與發布方式 | Accepted（2026-12-17） | D6：協調者的建議（MVP 參考引擎用 Python 標準函式庫） | 發布原則、第一個發布通路與套件名稱（跟 D7 一起）；編譯核心閘門的門檻數字（Phase 1 寫下） |
| [0005](0005-lexical-layer.md) | 用語層（字元層與詞彙層） | Accepted（2026-12-17） | 照提案（O4），方案 C | 樂詞網臺灣欄能否當可接受用法的權威（O1 的第三點，Phase 2 寫用語資料之前）；與上游聯絡（D8） |
| [0006](0006-context-and-role-model.md) | 情境與角色模型 | Accepted（2026-12-17） | 照提案（O4），方案 C | 缺少資訊的規則是否進 MVP：Phase 1 情境事實試行有結果後決定（O2） |
| [0007](0007-extraction-tiers-and-formats.md) | 擷取分層與格式順序 | Accepted（2026-12-17） | 照提案（O4），方案 C | 無 |
| [0008](0008-autofix-policy.md) | 自動修正政策 | Accepted（2026-12-17） | 照提案（O4），方案 C | 無 |
| [0009](0009-integration-order-and-ci-gate.md) | 整合順序；以 CI 為關卡 | Accepted（2026-12-17） | 照提案（O4），方案 B；加註 D4 的後果 | CI 原生格式放在 MVP 還是 Phase 4（O2）；是否建立線上測試 repo（O3 未決的部分） |
| [0010](0010-style-profiles-and-default.md) | 風格 profile 與預設值 | Accepted（2026-12-17） | D2：方案 B，具名預設 `formal`（正式） | 其他五個開關的預設值（Phase 2 附證據提出） |
| [0011](0011-evaluation-and-benchmark-governance.md) | 評估與 benchmark 治理 | Accepted（2026-12-17） | 照提案（O4），方案 C，依 D3、D4 修改 | codex 題目（D5）；內部影子語料（D9） |
| [0012](0012-licensing.md) | 授權方案；名稱與商標 | Accepted（2026-12-17） | D1：方案 C，JSON Schema 檔採 MIT | 其餘三種授權邊界情形（第一個這類檔案入庫時決定）；貢獻者條款；發布前的商標查詢（D7） |
| [0013](0013-first-check-only-and-rule-suppression.md) | first_check_only 與跨規則抑制 | Accepted（2026-12-17） | 方案 B；Q1–Q6 照建議 | 無 |

2026-12-17 之前，0004（D6）、0010（D2）、0011（D3、D4、D5、D9）、0012（D1、D7）標為 Proposed — needs owner decision，因為它們的主要決定就是 D1–D9 之一；其他 ADR 是 Proposed。上表最後一欄是接受之後仍待決定的事項，它們不改變各 ADR 的 Accepted 狀態。D、O 編號見 [decisions-needed.md](../planning/decisions-needed.md)。

ADR 之間的關係：

- 0002 定義的規則資料與 JSON Schema，是 0003、0004、0005、0006、0010 共用的契約。0004 決定 MVP 參考引擎用 Python 標準函式庫實作這份契約。
- 0011 管評估與品質宣稱。依 D3 的決定（不出母語標註預算），目前不做對外的品質宣稱；其他 ADR 引用的數字都是內部參考，只代表 Phase 0 原型在合成題與開源語系檔上的結果，標籤來自單一模型家族。
- D4 決定先不做外部 LLM 實驗，影響 0006、0008（路線中沒有語意層）、0009（agent 端的整合只是建議性的）與 0011。
- 0012 決定哪些資料可以進 repo、各用什麼授權，會影響 0002、0005、0010、0011。

擁有者的決定與仍待決的事項，整理在 [../planning/decisions-needed.md](../planning/decisions-needed.md)。

## 證據的讀法

- **證據日期**：2026-12-16。2026-12-17 接受時沒有更新證據；之後上游的變動沒有反映在這些 ADR 中。
- **出處**：ADR 引用 Phase 0 工作筆記（未公開），以檔名與節次標示，例如 `verify/licences.md` C13。公開的研究整理見 [../research/phase-0-report.md](../research/phase-0-report.md) 與 [../research/experiments/README.md](../research/experiments/README.md)。
- **輪次**：研究分三輪，第二、三輪修正了不少第一輪的說法。說法衝突時，第三輪優先於第二輪，第二輪優先於第一輪。數字一律取最後一次量測的值。
- **數字**：保留分母。方括號是 95% 信賴區間；除非另外註明，都是 Clopper-Pearson 精確區間。
- **標記**：VERIFIED 表示 Phase 0 重做或讀過原始資料確認；REPORTED 表示只有來源自己的說法；UNKNOWN 表示沒有查到或無法查證。
- **標註的限制**：到 Phase 0 為止，所有標籤都出自同一個模型家族（Claude；另有 180 題由 codex 撰寫，再由 Claude 審核）。文中的 κ 都是同一家族內的再測一致性，不是母語人士之間的一致性。沒有臺灣母語人士參與標註。這些數字只當內部參考，不能當成對外的品質宣稱。擁有者決定不出母語標註預算（D3），之後只有單一模型家族標籤的數字也一樣（ADR 0011）。
- **不入庫的內容**：測試題原文、量測語料的字串、中間層詞表都不在 repo 中（Phase 0 推送時的允許清單，O3）。ADR 只用題目 ID、數量與少數例詞描述。

## 新增、修改與取代

1. 複製 [0000-template.md](0000-template.md)，取下一個編號，檔名用 `NNNN-short-kebab-slug.md`。
2. 新 ADR 一律從 Proposed 開始。
3. 已 Accepted 的 ADR 不改決策內容。要改變決策時，寫一份新的 ADR，並把舊 ADR 的狀態改為 `Superseded by NNNN`。錯字與失效連結可以直接修正。ADR 中明列「之後決定、補記在本 ADR」的項目（例如 0012 的四種授權邊界情形），決定後在原 ADR 補記並註明日期，這不算改變決策。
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
- [../planning/decisions-needed.md](../planning/decisions-needed.md)：擁有者的決定與待決事項
