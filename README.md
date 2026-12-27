# formosa-ux
專為台灣打造的開源產品語言引擎，提供繁體中文介面規範、術語管理、在地化與文案品質檢查。不限模型、框架與程式碼庫。

> 狀態：Phase 2 進行中。有一個可以從 git 安裝的檢查器預覽版，只有 14 條規則，還不是 MVP，也沒有發布到任何套件庫。

## 怎麼用（預覽版）

需要 Python 3.11 以上。不用 clone，也不用發布套件，在專案根目錄執行：

```sh
uvx --from git+https://github.com/WeiWeiK/formosa-ux formosa-ux check .
# 或
pipx run --spec git+https://github.com/WeiWeiK/formosa-ux formosa-ux check .
```

在 CI 中建議用 `@<commit>` 固定版本，例如 `git+https://github.com/WeiWeiK/formosa-ux@<commit>`。

- 讀的檔案：路徑中有 `zh-TW`、`zh_TW`、`zh-Hant` 的 JSON 語系檔；JSONL（每行一個物件：`text`，可加 `id`、`role`、`role_source`、`locale`）；`.ts` `.tsx` `.js` `.jsx` `.mjs` `.vue` `.astro` `.html` 裡的字串與文字節點。註解不讀。測試、fixture、`node_modules`、`dist` 等路徑預設略過。
- 不讀的格式：YAML、PO、Android XML、PHP、`.xcstrings`／`.strings` 等。目錄中有這類 zh-TW 語系檔時，檢查以錯誤結束，不算通過；不需要檢查時，在設定檔的 `exclude` 排除。
- 結束碼：0 沒有達到 `--fail-on`（預設 error）的發現；1 有；2 設定、輸入或規則資料錯誤。
- `--format json` 輸出符合 [report.schema.json](schemas/report.schema.json) 的報告；`--output FILE` 另存一份。`--profile` 換 profile，`--fail-on warning` 讓 warning 也擋。
- 專案設定放在根目錄的 `.formosa-ux.json`：排除路徑、換 profile、停用規則、忽略特定 key 或行。原始碼中可用 `// formosa-ux-ignore-line FUX-PROF-004 -- 理由` 忽略一行，一定要寫規則 ID。格式見 [engine-preview.md](docs/planning/engine-preview.md) 第 3.3 節。
- 預設 profile 是 `formal`：稱謂用「您」、指示句前加「請」、UI 冒號用全形。專案用「你」時，寫一個延伸 `formal` 的專案 profile。

預覽版只有 14 條規則：

| 嚴重度 | 規則 |
|---|---|
| error | 字元層 3 條：簡體專用字（`FUX-CHAR-001`）、GB2312 有而 Big5 沒有的字（`FUX-CHAR-002`）、相容表意字與部首碼位（`FUX-CHAR-003`） |
| warning | 「么」「麽」「后」「于」寫出的 17 個詞，例如「什么」「什麽」「之后」（`FUX-LEX-001`）、稱謂（`FUX-PROF-001`）、標籤冒號與中文後的冒號寬度（`FUX-PROF-003`、`004`） |
| info | 用正體字寫出的 48 個中國大陸用語，例如「軟件」「視頻」「服務器」（`FUX-LEX-002`）；指示句前的「請」（`FUX-PROF-002`）；語氣 5 條：浮誇形容與最高級（`FUX-MKT-001`）、空泛或絕對化的承諾（`FUX-MKT-002`）、空泛的商業術語，例如「賦能」「一站式解決方案」（`FUX-MKT-003`）、驗證與說明等訊息中的道歉（`FUX-EMO-001`）、道歉後要使用者修改輸入（`FUX-EMO-002`） |

- 中國用語只收在臺灣介面文字中幾乎沒有別的意思的詞，每個詞附一個建議詞。「項目」「文件」「信息」「程序」「數據」「支持」「通過」「質量」「打印」這類在臺灣有正當用法的詞不報。「字符」可能是 glyph 也可能是 character，沒有英文原文分不出，也不報；「字符串」照報。跨在兩個詞之間的命中（例如「電視頻道」中的「視頻」）、引號與書名號內的文字不報；沒有引號的產品名稱會被標記，要放過時用 `ignore`。預設只提醒，不讓檢查失敗。說明見 [china-terms.md](docs/planning/china-terms.md)。
- 語氣規則只比對固定詞句，預設只提醒，不讓檢查失敗；`--fail-on info` 時才會擋。單獨出現時常有正當用法的詞只收固定搭配：「輕鬆」「立即」「最佳」「保證」「無縫」「解決方案」單獨出現不報，「一站式」只報「一站式解決方案」「一站式平台」「一站式體驗」，所以「一站式服務窗口」不報，行銷頁上的「一站式服務」也不報。引號與書名號內的文字、含「不保證」「不代表」等字眼的子句不檢查。說明見 [tone-rules.md](docs/planning/tone-rules.md)。
- 「請」、標籤冒號與 `FUX-EMO-001` 只在角色已宣告時（目前只有 JSONL）檢查。
- 行銷頁本來就會大量命中行銷三條。JSONL 可以宣告角色 `marketing_copy`（行銷文案）或 `legal_text`（法律文字），語氣規則就不執行，其他規則照常；語系檔與原始碼中的字串，在設定檔用 `exclude` 或 `disable_rules` 排除。
- 原始碼中的字串（T3）只回報，最高 warning，不會擋 CI。`console.log`、`console.error` 等呼叫的引數是給工程師看的紀錄訊息，不檢查，終端機摘要會列出略過幾個；`alert`、`toast`、`throw new Error(…)` 照常檢查。
- 抓不到的：詞表以外的中國用語、要看英文原文才能判斷的多義詞（例如「文件」是 file 還是 document）、詞表以外的行銷說法與道歉、需要上下文才能判斷的語氣（例如錯誤訊息該不該道歉）、公文腔、冗詞、冒號以外的標點寬度、中英空格、缺少資訊。中國用語與語氣規則都沒有在產品語料上量過誤報。沒有發現不代表沒有問題。
- 不做自動修正。

### 可以貼進別的專案 AGENTS.md 的片段

```markdown
## zh-TW 介面文字檢查（Formosa UX 預覽版）
- 改了使用者看得到的 zh-TW 文字（語系檔 JSON、.ts .tsx .js .jsx .mjs .vue .astro .html 中的字串）後，在 repo 根目錄執行：
  `uvx --from git+https://github.com/WeiWeiK/formosa-ux@<commit> formosa-ux check .`
- 結束碼 0：沒有 error；1：有 error，要修；2：設定或輸入錯誤，不算通過。
- 要給程式讀時加 `--format json`。
- error 只來自字元層（簡體字、Big5 以外的字、相容字與部首），改成對應的臺灣用字。
- warning／info 是建議：依情境判斷，不確定就保留原文並說明。中國用語、語氣類的 info（行銷用語、道歉）也一樣：引述、專有名詞、系統造成使用者損失時的道歉與法律聲明可以保留。原始碼字面值只回報，不自動修改。
- 不得為了消除發現而刪除、隱藏或改寫使用者看得到的文字的意思；不得修改 Formosa 的規則資料。
- 要忽略時，寫 `formosa-ux-ignore-line <規則 ID> -- 理由`，或在 .formosa-ux.json 的 ignore 寫明理由。
- 這是預覽版，只有 14 條規則；中國用語只查 48 個詞，語氣只查少數固定詞句，缺少資訊抓不到。沒有發現不代表沒有問題。
```

規格與資料格式見 [Schema v0](docs/planning/schemas-v0.md)；預覽版的設計與限制見 [engine-preview.md](docs/planning/engine-preview.md)。

## 這個專案要做什麼

Formosa UX 的方向是一個離線、確定性、授權開放的品質層，檢查使用者看得到的 zh-TW 產品介面文字，例如按鈕、錯誤訊息、確認對話框、空狀態。預計包含四部分：

- 書面規範：有版本號，每條規則有固定 ID，有爭議的慣例用風格 profile 切換。
- 結構化的規則與用語資料。
- 不依賴任何模型的檢查器，可以在 CI 中執行。
- 評估語料。

它不是 humanizer、簡繁轉換器、翻譯工具、prompt 集合，也不是設計系統。它不是官方或業界標準，也不宣稱是第一個同類工具。

## 已決定的事（2026-12-17）

- 授權：方案 C，見下方「授權」。
- 預設風格 profile 是「正式」（`formal`）：稱謂用「您」，祈使句前多半加「請」，UI 冒號用全形。這是一種慣例，不是「臺灣標準」，也不表示其他寫法是錯的。專案可以換 profile；用「你」或省略主詞的一側也保留為 profile。
- 沒有母語標註的預算，所以不做公開的品質宣稱。研究數字只當內部參考。
- 外部 LLM 實驗先不做，不為了實驗把專案內容送到其他模型服務。
- 參考引擎只用 Python 標準函式庫；規則資料與 JSON Schema 是與語言無關的契約。Phase 3 之後，再依量測決定要不要做編譯核心。
- 還沒決定的事（例如商標檢查、對外聯絡）見 [decisions-needed.md](docs/planning/decisions-needed.md)。

## Phase 0 的主要發現

以下是 Phase 0 的研究量測，只當內部參考，不是產品品質宣稱。需要判讀的部分，標籤都出自同一個模型家族。

- 13 個 TMS／CAT 工具中，有 zh-TW 特定 QA 檢查的是 0/13 [0.000, 0.247]，依 UI 角色檢查的也是 0/13。但已經有一個 zh-TW 介面角色 linter（KoukeNeko/ui-microcopy，沒有授權檔）。
- 原型規則在 360 題合成測試題上，非詞彙缺陷召回 68/141 = 0.482 [0.397, 0.568]，乾淨題誤報 3/160 = 0.019 [0.004, 0.054]；需要情境事實的缺陷只抓到 10/53 = 0.189 [0.094, 0.320]。所有標籤都出自同一個模型家族，沒有臺灣母語人士參與標註。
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
| [docs/adr/README.md](docs/adr/README.md) | 架構決策紀錄（ADR，12 份都已 Accepted） |
| [docs/planning/engine-preview.md](docs/planning/engine-preview.md) | 檢查器預覽版的設計、驗證與限制 |
| [docs/planning/mvp.md](docs/planning/mvp.md) | MVP 範圍與驗收條件 |
| [docs/planning/roadmap.md](docs/planning/roadmap.md) | 分階段計畫 |
| [docs/planning/decisions-needed.md](docs/planning/decisions-needed.md) | 擁有者的決定與待決事項 |
| [docs/planning/requirements-summary.md](docs/planning/requirements-summary.md) | 專案需求文件各節的摘要 |
| [docs/PROGRESS.md](docs/PROGRESS.md) | 目前進度與接續方式 |
| [AGENTS.md](AGENTS.md) | 給 AI agent 的工作說明 |
| [LICENSE](LICENSE) | MIT 授權全文（程式碼） |
| [LICENSES/](LICENSES/)、[REUSE.toml](REUSE.toml) | 用到的授權全文與各路徑的授權標示 |

## 授權

擁有者在 2026-12-17 選了授權方案 C（[ADR 0012](docs/adr/0012-licensing.md)）：

| 內容 | 授權 |
|---|---|
| 程式碼與 JSON Schema 檔 | [MIT](LICENSES/MIT.txt) |
| 文件、書面規範、規則與用語資料、Schema 範例與 profile 資料 | CC BY 4.0 |
| 評估語料（只限 100% 原創：沒有第三方字串，也沒有樂詞網內容） | CC0 1.0 |
| 第三方資料 | 保留原授權 |

授權用 REUSE 3.3 管理：各路徑的授權寫在 [REUSE.toml](REUSE.toml)，用到的授權全文放在 [LICENSES/](LICENSES/)。目前 `docs/`、`README.md`、`AGENTS.md` 標為 CC BY 4.0；文件中有出處的簡短引文仍依原權利人的條件，見 ADR 0012。分析與理由見 [licensing.md](docs/research/licensing.md)。

## English summary

**Status:** Phase 2 is in progress. A preview checker with 14 rules can be installed from git. It is not the MVP and is not published to any package index.

**How to use the preview** (Python 3.11 or later), from the root of your project:

```sh
uvx --from git+https://github.com/WeiWeiK/formosa-ux formosa-ux check .
pipx run --spec git+https://github.com/WeiWeiK/formosa-ux formosa-ux check .
```

It reads JSON locale files whose path contains `zh-TW`, `zh_TW` or `zh-Hant`, JSONL input, and strings in `.ts` `.tsx` `.js` `.jsx` `.mjs` `.vue` `.astro` `.html` files (comments, tests, fixtures and `node_modules` are skipped). It does not read YAML, PO, Android XML or other formats; a zh-TW locale file in one of those formats makes the run fail instead of pass. Exit status 0 means no finding at `--fail-on` (default `error`), 1 means at least one, 2 means a settings, input or rule-data error. `--format json` prints a report that follows [report.schema.json](schemas/report.schema.json). Only character-level rules (simplified-only characters, characters outside Big5, compatibility ideographs and radicals) produce errors; 12 lexical variants, forms of address, 請 and colon width are warnings or info, and strings found in source code are report-only. One lexical rule flags 49 Mainland China terms written in Traditional characters (such as 軟件, 視頻 and 服務器) and suggests the Taiwan term; ambiguous words such as 項目, 文件 or 信息 are left out, a Taiwan word-boundary list skips hits that straddle two words, and quoted text is skipped ([china-terms.md](docs/planning/china-terms.md)). Five tone rules match fixed phrases for marketing hype, empty promises, empty business jargon (such as 賦能 and 一站式解決方案) and unneeded apologies. Words with common legitimate uses, such as 輕鬆, 立即, 最佳 or 一站式服務 (a government service counter), are only flagged in fixed combinations. JSONL input can declare the roles `marketing_copy` or `legal_text` to turn the tone rules off for that string. The China-terms and tone rules are info only, so they never fail a run unless you pass `--fail-on info`. The tone rules skip text inside quotation marks and clauses with disclaimers such as 不保證 ([tone-rules.md](docs/planning/tone-rules.md)). Neither has been measured for false positives on product text. China terms outside the list, words whose meaning depends on the English source, tone that needs context, missing information and most punctuation are not checked, so no findings does not mean no problems. The AGENTS.md snippet above (in Traditional Chinese) tells an agent when to run it and how to read the result. Design notes and limits: [engine-preview.md](docs/planning/engine-preview.md).

**What Formosa UX aims to be:** an offline, deterministic, openly licensed quality layer for user-visible Traditional Chinese (Taiwan, zh-TW) product UI text. It is planned as four parts: a versioned written specification with stable rule IDs and switchable style profiles; structured rule and term data; a checker that does not depend on any model; and an evaluation corpus. It is not a humanizer, a script converter, a translation tool, a prompt pack or a design system. It is not an official or industry standard, and it does not claim to be the first tool of its kind.

**Decided on 2026-12-17:**

- Licence: scheme C (see Licence below).
- The default style profile is `formal` (正式): 您 (formal "you"), 請 ("please") before most imperatives, and full-width colons in UI text. It is one convention, not a Taiwan standard, and it does not mean other choices are wrong. Projects can switch profiles; the 你 / omitted-subject side stays available as a profile.
- There is no budget for native-speaker annotation, so the project makes no public quality claims. Research figures are for internal reference only.
- External LLM experiments are not run, and project content is not sent to external AI services.
- The reference engine uses the Python standard library only; rule data and JSON Schema are the language-neutral contract. After Phase 3, measurements decide whether to add a compiled core.
- Open decisions (for example the trademark check and outreach) are listed in [decisions-needed.md](docs/planning/decisions-needed.md).

**Key Phase 0 findings** (evidence date 2026-12-16; brackets are exact 95% Clopper-Pearson intervals). These figures are research measurements for internal reference only. They are not product quality claims. Where judgement was needed, all labels come from a single model family.

- No checked TMS/CAT tool has built-in zh-TW-specific or UI-role-aware QA checks (0/13 each, [0.000, 0.247]). A zh-TW UI-role linter already exists (KoukeNeko/ui-microcopy, created 2026-09-30, no licence).
- A rule prototype, tested on 360 synthetic held-out items, found 68/141 non-lexical defects (0.482 [0.397, 0.568]) with 3/160 false positives on clean items (0.019 [0.004, 0.054]). It caught only 10/53 defects that need context facts (0.189 [0.094, 0.320]). The verdict is PARTIAL. All labels come from one model family; no native Taiwanese annotator was involved.
- Lexical layer: only character-level checks (simplified-only and GB2312-only characters, compatibility ideographs and radicals) may block; no false positives were found for them in the corpora measured (the compatibility-ideograph and radical check had no hits, so its zero is uninformative). Word-level rules stay at warning or info, because no word reached the bar of at least 299 correct-usage opportunities with zero false positives.
- Of 33 Taiwanese repositories sampled across 11 strata (10 technology stacks plus government and civic tech; a non-random sample), 30/33 have at least 20 hard-coded zh-TW candidate strings (90.9% [75.7%, 98.1%]); parsing locale files alone covers 5/33 (15.2% [5.1%, 31.9%]).
- 你/您 (informal/formal "you") and colon width differ across the zh-TW locale files of 13 shipped international products, and style guides disagree on 請 ("please"), so these become profile switches.

**Licence:** the owner chose scheme C ([ADR 0012](docs/adr/0012-licensing.md)). Code and JSON Schema files use the [MIT licence](LICENSES/MIT.txt). Documentation, the written specification and rule and term data are CC BY 4.0. The evaluation corpus is CC0 1.0, but only where it is 100% original, with no third-party strings and no content from the NAER term bank (樂詞網). Third-party data keeps its own licence. Licensing is managed with REUSE 3.3: per-path licensing is in [REUSE.toml](REUSE.toml), and the texts of the licences in use are in [LICENSES/](LICENSES/). Today `docs/`, `README.md` and `AGENTS.md` are CC BY 4.0; short attributed quotations in the docs stay under their owners' terms (see ADR 0012). Examples and profile data use CC BY 4.0. The analysis is in [licensing.md](docs/research/licensing.md) (in Traditional Chinese).

**Next:** See [PROGRESS.md](docs/PROGRESS.md), the [Phase 0 report](docs/research/phase-0-report.md) (both in Traditional Chinese) and the [ADR index](docs/adr/README.md).
