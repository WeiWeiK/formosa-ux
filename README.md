# formosa-ux
專為台灣打造的開源產品語言引擎，提供繁體中文介面規範、術語管理、在地化與文案品質檢查。不限模型、框架與程式碼庫。

> 狀態：Phase 0 研究完成，尚未有可用程式

目前這個 repo 只有研究與規劃文件，還沒有可以安裝或執行的程式。下面的方向都是提案，還要由擁有者確認。

## 這個專案要做什麼

Formosa UX 的方向是一個離線、確定性、授權開放的品質層，檢查使用者看得到的 zh-TW 產品介面文字，例如按鈕、錯誤訊息、確認對話框、空狀態。預計包含四部分：

- 書面規範：有版本號，每條規則有固定 ID，有爭議的慣例用風格 profile 切換。
- 結構化的規則與用語資料。
- 不依賴任何模型的檢查器，可以在 CI 中執行。
- 評估語料。

它不是 humanizer、簡繁轉換器、翻譯工具、prompt 集合，也不是設計系統。它不是官方或業界標準，也不宣稱是第一個同類工具。

## Phase 0 的主要發現

- 13 個 TMS／CAT 工具中，有 zh-TW 特定 QA 檢查的是 0/13 [0.000, 0.247]，依 UI 角色檢查的也是 0/13。但已經有一個 zh-TW 介面角色 linter（KoukeNeko/ui-microcopy，沒有授權檔）。
- 原型規則在 360 題合成測試題上，非詞彙缺陷召回 68/141 = 0.482 [0.397, 0.568]，乾淨題誤報 3/160 = 0.019 [0.004, 0.054]；需要情境事實的缺陷只抓到 10/53 = 0.189 [0.094, 0.320]。所有標籤都出自同一個模型家族，還沒有臺灣母語人士標註。
- 用語層：error 級只適合放字元層（例如簡體字混入）；詞彙層規則只到 warning 或 info。
- 分 11 層（10 種技術棧加政府與公民科技）抽樣的 33 個臺灣 repo（非隨機樣本）中，30/33 有至少 20 個硬編碼的 zh-TW 候選字串（90.9% [75.7%, 98.1%]）；只解析語系檔，只涵蓋 5/33（15.2% [5.1%, 31.9%]）。
- 你／您與冒號寬度，在已量的 13 個國際產品的 zh-TW 語系檔之間做法不同；「請」的規定在各風格指南之間不同。所以要做成 profile。

方括號是 95% 信賴區間。方法、限制與完整結果見 [Phase 0 研究報告](docs/research/phase-0-report.md)。

## 文件地圖

| 文件 | 內容 |
|---|---|
| [docs/research/README.md](docs/research/README.md) | 研究文件索引與證據慣例 |
| [docs/research/phase-0-report.md](docs/research/phase-0-report.md) | Phase 0 研究報告 |
| [docs/research/sources.md](docs/research/sources.md)、[sources.json](docs/research/sources.json) | 來源清單 |
| [docs/research/comparison-matrix.md](docs/research/comparison-matrix.md) | 開源專案比較矩陣 |
| [docs/research/licensing.md](docs/research/licensing.md) | 授權分析、名稱與商標 |
| [docs/research/gap-analysis.md](docs/research/gap-analysis.md) | 功能缺口分析 |
| [docs/research/risks.md](docs/research/risks.md) | 潛在風險 |
| [docs/research/assumptions.md](docs/research/assumptions.md) | 尚未確認的假設 |
| [docs/research/experiments/README.md](docs/research/experiments/README.md) | 實驗紀錄（E1、E2、G5、G12、G16） |
| [docs/adr/README.md](docs/adr/README.md) | 架構決策紀錄（ADR，狀態都是 Proposed） |
| [docs/planning/mvp.md](docs/planning/mvp.md) | MVP 範圍與驗收條件 |
| [docs/planning/roadmap.md](docs/planning/roadmap.md) | 分階段計畫 |
| [docs/planning/decisions-needed.md](docs/planning/decisions-needed.md) | 待擁有者決定的事項 |
| [docs/planning/requirements-summary.md](docs/planning/requirements-summary.md) | 專案需求文件各節的摘要 |
| [docs/PROGRESS.md](docs/PROGRESS.md) | 目前進度與接續方式 |
| [AGENTS.md](AGENTS.md) | 給 AI agent 的工作說明 |
| [LICENSE](LICENSE) | MIT 授權 |

## 授權

目前 repo 只有一份 MIT 授權檔（[LICENSE](LICENSE)）。書面規範、規則與用語資料、評估語料要用什麼授權，還沒有決定；方案與建議見 [licensing.md](docs/research/licensing.md)。

## English summary

**Status:** Phase 0 (research) is complete. There is no usable code yet. All directions below are proposals awaiting the owner's decisions.

**What Formosa UX aims to be:** an offline, deterministic, openly licensed quality layer for user-visible Traditional Chinese (Taiwan, zh-TW) product UI text. It is planned as four parts: a versioned written specification with stable rule IDs and switchable style profiles; structured rule and term data; a checker that does not depend on any model; and an evaluation corpus. It is not a humanizer, a script converter, a translation tool, a prompt pack or a design system. It is not an official or industry standard, and it does not claim to be the first tool of its kind.

**Key Phase 0 findings** (evidence date 2026-12-16; brackets are exact 95% Clopper-Pearson intervals):

- No checked TMS/CAT tool has built-in zh-TW-specific or UI-role-aware QA checks (0/13 each, [0.000, 0.247]). A zh-TW UI-role linter already exists (KoukeNeko/ui-microcopy, created 2026-09-30, no licence).
- A rule prototype, tested on 360 synthetic held-out items, found 68/141 non-lexical defects (0.482 [0.397, 0.568]) with 3/160 false positives on clean items (0.019 [0.004, 0.054]). It caught only 10/53 defects that need context facts (0.189 [0.094, 0.320]). The verdict is PARTIAL. All labels so far come from one model family; no native Taiwanese annotator has labelled anything yet.
- Lexical layer: only character-level checks (simplified-only and GB2312-only characters, compatibility ideographs and radicals) may block; no false positives were found for them in the corpora measured (the compatibility-ideograph and radical check had no hits, so its zero is uninformative). Word-level rules stay at warning or info, because no word reached the bar of at least 299 correct-usage opportunities with zero false positives.
- Of 33 Taiwanese repositories sampled across 11 strata (10 technology stacks plus government and civic tech; a non-random sample), 30/33 have at least 20 hard-coded zh-TW candidate strings (90.9% [75.7%, 98.1%]); parsing locale files alone covers 5/33 (15.2% [5.1%, 31.9%]).
- 你/您 (informal/formal "you") and colon width differ across the zh-TW locale files of 13 shipped international products, and style guides disagree on 請 ("please"), so these become profile switches.

**Next:** the owner decides the licence scheme, the default style profile, the budget for at least two native annotators, and the implementation language. See [decisions-needed.md](docs/planning/decisions-needed.md), the [Phase 0 report](docs/research/phase-0-report.md) (in Traditional Chinese) and the [ADR index](docs/adr/README.md).
