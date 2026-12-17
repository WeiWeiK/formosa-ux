# 專案需求摘要

- 狀態：Phase 0 版本。
- 證據日期：2026-12-16。
- 相關文件：[擁有者的決定與待決事項](decisions-needed.md)、[MVP 範圍](mvp.md)、[分階段計畫](roadmap.md)、[ADR 索引](../adr/README.md)、[研究文件索引](../research/README.md)、[進度](../PROGRESS.md)。

> 本文摘要專案擁有者提供的需求文件 `REQUIREMENTS.md`。原文屬 Phase 0 工作筆記（未公開），不在本 repo。這裡用自己的話概述各節的要求，並列出回應各節的文件；摘要與原文不一致時，以原文為準。其他文件寫的「REQUIREMENTS §十七」「需求文件 §十一」，都是指原文的章節編號。

## 1. 開頭各段

| 段落 | 要求摘要 | 回應的文件 |
|---|---|---|
| 專案定位 | 給臺灣產品用的開源產品語言工具，涵蓋介面規範、術語管理、在地化與文案品質檢查，不綁模型、框架或程式碼庫。它不是 humanizer、翻譯工具、prompt 集合，也不是只給某個模型用的 skill。 | [ADR 0001](../adr/0001-positioning-and-scope.md)；[研究報告](../research/phase-0-report.md) 第 3 節 |
| 核心優先順序 | 依序是：介面文字的實際品質；語意、情境與用語一致；成熟平台的內容設計；低成本接入；可驗證、可重現的改善；合法開源與長期維護。 | [ADR 0001](../adr/0001-positioning-and-scope.md)；[mvp.md](mvp.md) |
| 專案範圍 | 第一階段只做使用者看得到的產品介面文字、UX writing、內容設計、臺灣用語與在地化品質。無障礙、排版、表單之後再擴充。第一版不做 UI framework 或設計系統。 | [ADR 0001](../adr/0001-positioning-and-scope.md)；[mvp.md](mvp.md) 第 4.3 節 |
| 開發要求 | 依研究與測試結果選技術，不預設技術棧。避免過度工程與過度依賴 AI。成功的標準是採用後可驗證的品質改善，不是程式碼量、規則數、整合數或 stars。 | [研究報告](../research/phase-0-report.md)；[ADR 0003](../adr/0003-engine-approach.md)；[ADR 0004](../adr/0004-implementation-language-and-distribution.md) |
| 專案使命與工作方式 | 建立開源的臺灣產品語言與介面內容品質基礎設施。執行者要兼顧架構、工程、內容設計、在地化與開源維護。先研究、驗證與設計，再分階段實作。 | [roadmap.md](roadmap.md)；[PROGRESS.md](../PROGRESS.md) |

## 2. 各節

| 節 | 要求摘要 | 回應的文件 |
|---|---|---|
| §一 核心願景 | 做一套與模型、框架、程式語言、平台都無關的臺灣產品語言品質基礎設施。使用者包括 AI coding agent、工程師、設計與文案人員、在地化團隊、企業與公部門團隊。 | [ADR 0001](../adr/0001-positioning-and-scope.md)；[ADR 0009](../adr/0009-integration-order-and-ci-gate.md) |
| §二 要解決的問題 | AI 生成的介面文字常見的問題：空洞或行銷語氣、中國用語、翻譯腔、公文腔、多餘的客套、重複畫面已有的資訊、命名不一致、缺少錯誤或權限資訊、格式不合臺灣習慣，而且沒有可以自動執行的審查。 | [研究報告](../research/phase-0-report.md) 第 5 節；[gap-analysis.md](../research/gap-analysis.md) |
| §三 文字類型 | 介面文字、技術文件、開發者溝通、行銷、客服、使用者輸入、法律文字的品質標準不同。先處理正式介面文字。不套用 humanizer 的口語化與情緒表達，也不以 AI 偵測分數當指標。 | [ADR 0001](../adr/0001-positioning-and-scope.md) |
| §四 目標品質 | 以成熟商業平台的內容設計為研究對象，但不模仿它們的品牌語氣。需求文件裡的改寫範例只是方向，不是字串替換規則。精簡不能犧牲必要的操作與風險資訊。 | [ADR 0001](../adr/0001-positioning-and-scope.md)；[ADR 0008](../adr/0008-autofix-policy.md) |
| §五 研究既有專案與規範 | 5.1–5.4 是初始來源清單：臺灣繁中與在地化、國際內容設計、自動化檢查工具、跨模型與 agent 整合。5.5 列出每個來源要分析的項目，要求從原始碼、測試與正式文件查證，並記錄日期、版本與 commit。 | [sources.md](../research/sources.md)；[comparison-matrix.md](../research/comparison-matrix.md)；[licensing.md](../research/licensing.md) |
| §六 原創規範 | 建立原創、有版本、可被其他工具引用的規範。每條規則要有 ID、理由、適用範圍、正反例、嚴重程度、來源，以及能否自動檢查或修正。人讀的文件、給 AI 的摘要、機器可讀資料與測試，要出自同一個事實來源。 | [ADR 0002](../adr/0002-rule-data-single-source-of-truth.md)；[mvp.md](mvp.md) 第 6 節；[roadmap.md](roadmap.md) 第 5 節 |
| §七 情境與語意 | 不做單純的禁用詞表或全域替換。同一個詞、同一段文字，要依語境與 UI 角色判斷。研究怎麼用結構化資料描述角色、元件、領域與實際行為。系統行為不能由 AI 假設；判斷不了時，提示人工確認。 | [ADR 0006](../adr/0006-context-and-role-model.md)；[ADR 0005](../adr/0005-lexical-layer.md) |
| §八 模型與平台無關 | 核心規則、資料與引擎不綁任何模型、agent、IDE、框架、作業系統或 Git 平台。不用 AI 也能做基本檢查。LLM 是可以停用的選用能力。以離線、本機、免 API key 為優先，並研究分層架構。 | [ADR 0003](../adr/0003-engine-approach.md)；[ADR 0009](../adr/0009-integration-order-and-ci-gate.md)；[mvp.md](mvp.md) 第 4.3 節 |
| §九 接入既有 repo | 低成本接入，不要求改架構。依優先順序研究 skill、AGENTS.md、CLI、MCP、Schema、CI、pre-commit 與報告格式等整合，以及各種框架與語系檔格式的擷取。要分得出使用者可見文字與識別字、註解、log、測試資料等，不做全域替換。 | [ADR 0007](../adr/0007-extraction-tiers-and-formats.md)；[ADR 0009](../adr/0009-integration-order-and-ci-gate.md)；[G12](../research/experiments/g12-extraction-census.md) |
| §十 語氣與產業設定 | 用可擴充的 profile 處理不同產業與正式程度。每個專案能自訂用語、稱謂、嚴重程度、例外與掃描範圍，既有產品的正式用語不被強制覆寫。高風險領域不宣稱語言檢查等於法規遵循。 | [ADR 0010](../adr/0010-style-profiles-and-default.md) |
| §十一 品質引擎與自動修正 | 結合確定性檢查與語意審查。每個修正都要分類，從可安全自動修正到不得修改。要保護程式碼、占位符、ICU、標記、key、品牌名、使用者輸入與風險資訊。修正要可追蹤，預設不做破壞性修改。 | [ADR 0003](../adr/0003-engine-approach.md)；[ADR 0008](../adr/0008-autofix-policy.md) |
| §十二 評估與 benchmark | 用原創、授權明確的語料與可重現的測試證明效果。測試涵蓋誤判、漏判、語境差異、修正安全、跨模型與效能。設硬性失敗條件，不偽造結果。AI judge 不能取代臺灣母語人士與專業人員的人工評估。 | [ADR 0011](../adr/0011-evaluation-and-benchmark-governance.md)；[實驗紀錄](../research/experiments/README.md) |
| §十三 工程品質 | 要有成熟開源軟體的工程品質：清楚的模組與 schema、各層測試、可重現的建置、合理的相依套件與供應鏈安全、版本與相容政策。預設 local-first、privacy-first。repo 內容是不可信的輸入，不執行掃描對象的程式。避免過度工程。 | [mvp.md](mvp.md) 第 5 節；[roadmap.md](roadmap.md) 第 9 節；[AGENTS.md](../../AGENTS.md) |
| §十四 授權與來源治理 | 從第一天處理授權：確認第三方授權，區分借鑑原則與複製內容，記錄顯名，確認授權相容，不收授權不明的內容。評估程式碼、規範、詞庫與語料各自適合的授權。 | [licensing.md](../research/licensing.md)；[ADR 0012](../adr/0012-licensing.md)；[sources.md](../research/sources.md) |
| §十五 社群與長期維護 | 做成社群共同維護的專案。研究貢獻、治理、安全、來源、變更紀錄、RFC 與提案流程等文件。用語會隨產業與時間改變，要能討論例外。繁體中文是主要文件語言，另有英文文件。 | [roadmap.md](roadmap.md) 第 4 節第 10 項、第 9 節 |
| §十六 開發原則 | 不一次生成整個專案，不預設最佳架構，不以假資料或空實作冒充完成，不讓核心依賴特定模型，不自稱官方或業界標準。重要決策用 ADR 記錄背景、方案、證據、理由、風險與遷移成本。 | [ADR 索引](../adr/README.md)；[ADR 範本](../adr/0000-template.md) |
| §十七 分階段執行 | 列出 Phase 0 到 6 各自的產出。可以依研究結果調整順序，但不能跳過驗證、授權檢查與品質審查。 | [roadmap.md](roadmap.md)；[研究文件索引](../research/README.md)；[PROGRESS.md](../PROGRESS.md) |
| §十八 每個階段的工作方式 | 開始前讀既有規範與決策、分析可能影響的模組、定義完成條件。完成後跑測試，檢查一致性、過度設計、授權與安全，更新文件與 roadmap，回報未完成事項與技術債。用持久化的文件讓其他 agent 或開發者接手。 | [AGENTS.md](../../AGENTS.md)；[PROGRESS.md](../PROGRESS.md) 第 8 節 |
| §十九 最終成功條件 | 低成本接入；agent 能在生成前取得規範、修改後執行審查；不用 AI 也能檢查；能自訂用語與 profile；CI 能擋下重要問題；修正不破壞語意與程式；不反覆改寫已經合格的文字；有可重現的證據；授權與維護機制清楚。 | [mvp.md](mvp.md)；[roadmap.md](roadmap.md) |
| §二十 現在開始執行 | 先做 Phase 0：獨立查證來源，建立持久化的研究與規劃文件，再提出 MVP 與分階段計畫。可逆、低風險的事可以自己處理；授權、重大架構、對外發布、付費服務、敏感資料傳輸與不可逆操作要先確認。 | [decisions-needed.md](decisions-needed.md)；[mvp.md](mvp.md)；[roadmap.md](roadmap.md) |

需求文件最後另有一段 Git 作業說明，內含帳號資訊，本摘要不收錄。push 與 PR 的時機由擁有者決定，見 [AGENTS.md](../../AGENTS.md) 的 Git 一節。
