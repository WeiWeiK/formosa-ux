# 比較矩陣（REQUIREMENTS §5.5）

證據日期：2026-12-16。本文只列有採用價值的來源；全部來源、版本與證據見 [sources.md](sources.md) 與 [sources.json](sources.json)。授權細節見 [licensing.md](licensing.md)。

## 讀法

- 每組一張表，列是 REQUIREMENTS §5.5 的要點，欄是來源。§5.5 把「優點與缺點」列為一項，表中拆成兩列。
- 第二輪、第三輪的更正已套用；被更正的第一輪數字不再出現。
- 沒有標記的事實都是 VERIFIED。只引述來源自己說法的標「R」（REPORTED），查不到的寫「未查」或標「U」（UNKNOWN）。「—」表示不適用。
- 數字保留分母；有量測時附 95% 區間（Clopper-Pearson）。
- 每張表下方的「依據」是 Phase 0 工作筆記（未公開）的檔名。

處置用語與 sources.json 的 `disposition` 對應：直接整合＝`integrate`、借鑑原則＝`principles`、重新實作＝`reimplement`、不應採用＝`reject`、僅供參考＝`reference-only`。

## 1. zh-TW 與 UI 文案檢查器

| §5.5 要點 | zhtw-mcp | ui-microcopy | twlint（Termdock-dev） | AutoCorrect | Microcopy（Vale 套件） |
|---|---|---|---|---|---|
| 版本／commit | 0.1.0；`1da77a8`（2026-12-14） | `7c82c74`（最後 push 2026-10-06） | npm 1.5.3；`c7201a0`（2026-12-04） | 2.16.3（2026-01-03）；main 最後 commit 2026-06-23 | v0.1.0；`180e897`（2026-11-23） |
| 專案定位 | zh-TW 語言 linter：兩岸用詞、簡體殘留、標點、字形 | zh-TW、en、ja 的 UI 文案 skill，附 linter | 簡體與中國大陸用語檢查，可自動修正 | CJK 排版：空格、全半形、標點 | 英文 UI 文案的 Vale 套件 |
| 實際功能 | 2,014 條詞彙規則（1,986 條啟用）＋24 條大小寫規則；修正；MCP 工具 | 依 UI 角色檢查長度、詞彙與用語；輸入是「角色＋文字」 | CSV 詞典比對；詞條有 `autofix_safe` 欄，可自動修正 | 12 條排版規則（預設 10 條）；檢查與修正 | 16 條英文規則（9 條 warning、7 條 suggestion） |
| 技術架構 | Rust；Aho-Corasick 比對＋本機計分；第三層交給 MCP 宿主的 LLM | Claude Code skill＋只用標準函式庫的 linter 腳本（654 行） | TypeScript，依賴 opencc-js | Rust 核心；29 個 pest 文法；Python、Node、Ruby、Java、WASM、LSP 綁定 | Vale 樣式（YAML 正規式）＋I18n View（dasel） |
| 規則設計 | 規則帶正向、否定、位置線索（前後 40 字）；`to` 只有一個值才自動修正 | RULES 有 24 項、23 個 id（10 項 error、14 項 warn），另有角色長度與 zh-TW 詞彙（40 條）兩類 | 欄位：confidence、domain、match_type、context_before／after／exclude、autofix_safe | kebab-case 規則名；0 關閉、1 error、2 warning | 依 key 或上層名稱把字串分成 label 與 message；5 條 label 規則只跑語系檔 |
| 資料格式 | `assets/ruleset.json`；輸入 plain、markdown、yaml、json（JSON 只查值，保護占位符） | 輸入 tsv、json、jsonl、arb、text、md；ARB 一律當 generic 角色 | CSV 詞典 1,027 列，其中 UI 領域 100 列 | `.autocorrectrc`（YAML／JSON，附 schema） | Vale 樣式 YAML |
| 語意與情境判斷 | 前後 40 字的線索詞；短 UI 字串常沒有線索，會漏抓 | 依宣告的角色判斷；不從 key 推斷角色 | 前文線索與排除詞 | 沒有詞彙情境 | 只有 label／message 兩類 |
| 臺灣繁體中文適用 | 高：兩岸詞彙、教育部標點 | 高：有 zh-TW 詞彙與角色規則 | 中：詞條出處沒有記錄 | 中：CJK 通用，沒有臺灣用語 | 無：只有英文 |
| 正式產品介面適用 | 低：沒有 UI 角色，只有 `relaxed` 旗標 | 高：11 個 UI 角色，12 個角色有長度上限 | 低：有 UI 領域詞條，沒有 UI 角色 | 中：排版規則可用於 UI 字串 | 中：英文 UI 文案 |
| AI 與非 AI 使用方式 | 非 AI 為主；第三層可交給宿主 LLM | AI skill＋確定性 linter | 非 AI | 非 AI | 非 AI |
| 自動化能力 | CLI、SARIF、baseline、`--diff-from`、MCP、hook | 有 error 時 exit 1；`--strict` 對 warn 也失敗 | CLI；輸出 stylish、json | CLI、LSP、CI；輸出 diff、json、rdjson | `vale` CLI，可進 CI |
| 優點 | 詞彙層最成熟；新規則須附證據 | 目前找到唯一的 zh-TW UI 角色檢查器 | context 欄位與 `autofix_safe` 的資料結構 | 成熟；多語言綁定；22 位貢獻者 | label／message 分流的做法 |
| 缺點 | VS Code zh-hant 抽 60 筆：明確誤報 11（18% [9.5, 30.4]）；E2 乾淨層誤報占比 83/100 [74.2, 89.8] | E1 保留集：召回 66/141＝0.468 [0.384, 0.554]（與 E1 原型規則集 S1 的召回差異 McNemar p＝0.89），乾淨字串誤報 42/160＝0.263 [0.196, 0.338]（S1 為 3/160） | VS Code zh-hant 實測標記 514/30,017（1.71%），可修正 41（0.14%） | 沒有 SARIF、GitLab Code Quality、skill | 只有英文 |
| 已知限制 | `lint` 沒有 `--fix` 也會就地改寫非 JSON 檔；PO、ARB、XML、TSX、`.strings` 當純文字 | 對話框標題可否用問句，契約與規則互相矛盾 | 只輸出 stylish、json | 不檢查 zh-TW 用詞 | 依賴 Vale；Vale 預設字界樣板會漏抓漢字之間的詞 |
| 維護狀態與封存狀態 | 活躍，未封存；425 commits（單一維護者 360）；外部 PR 29 個，合併 23 個 | 未封存；15 commits、0 stars；2026-09-30 建立 | 活躍；2026 年 5 個 release；舊址 HCYT/twlint 已封存 | 未封存；2026 年 1 個 release | v0.1.0，由 Vale 作者維護 |
| 授權及再散布限制 | MIT；55 條規則（deaitone 45、voiceguard 10）的上游涉及 CC BY-SA，未列聲明 | 沒有授權：不可複製 | 改寫過的 Apache 文字，不是 SPDX Apache-2.0；商標限制 | MIT | MIT |
| 商業使用限制 | 允許（保留聲明）；若匯入規則，55 條要排除 | 不可 | 不明 | 允許（保留聲明） | 允許（保留聲明） |
| 外部依賴及安全風險 | 只有滾動 `latest`，資產會重新上傳，沒有簽章，只能以 sha256 釘選；`--verify` 會連到 translate.googleapis.com | Claude Code（skill 部分） | npm 供應鏈 | 文件中的 action 與 image 用可變參照 | Vale 執行檔 |
| 處置 | 僅供參考：不當預設後端；日後最多做使用者自行安裝的選用建議型 adapter（不隨附、不阻擋 CI、記錄 sha256） | 借鑑原則（角色清單、長度上限的做法）；不複製內容 | 借鑑原則（CSV 結構）；詞條不取用 | 借鑑原則；可在文件中推薦搭配 | 借鑑原則（label／message 分流） |

依據：`verify/competitors-lexical.md`、`experiments/e1-heldout.md`、`experiments/e2-lexical.md`、`gaps/g11-competitors.md`、`gaps/g11-competitors/sources.json`、`dossiers/zh-linters-direct-competitors.md` §7、`dossiers/lint-engines.md` §6–8、`dossiers/agent-ci-integration.md` §16、`verify/licences.md` C9、C10。E1 與 E2 的標註都來自單一模型家族，kappa 是同家族重測，不是標註者間一致度。

## 2. TMS／CAT 的品質檢查

這一組是翻譯平台與桌面 CAT 工具，用途是檢查譯文，不是檢查產品原文。G11 比對的工具都沒有 zh-TW 專屬或依 UI 角色的檢查（0/13）。AI QA 多為線上付費服務，結果不具確定性；Weblate 的 AI add-on 可以接本機模型。

| 工具 | 中文特定檢查 | 依 UI 角色 | 非 AI 語氣 | AI QA | 擴充方式 | 授權 | 離線 |
|---|---|---|---|---|---|---|---|
| Crowdin | 一般中文；術語與拼字只支援簡中 | 無 | 無 | 有：8 類含 Style | Enterprise 沙盒 JS、Crowdin Apps | 專有 SaaS | 否 |
| Lokalise | 無 | 無 | 無 | 有：AI LQA、Vantage | 未見 | 專有 SaaS | 否 |
| Phrase TMS | 無 | 無 | 無 | 部分：QPS 只給分數 | regex | 專有 SaaS | 否 |
| Phrase Strings | 無 | 無 | 無 | 部分：QPS 分數 | 無 | 專有 SaaS | 否 |
| Smartling | 一般 CJK | 無 | 部分（禁 emoji 選項） | 有：LQA Agent，明說不評語氣 | regex | 專有 SaaS | 否 |
| Transifex | U | 無 | 無 | 有：TQI | regex、placeholder | 專有 SaaS | 否 |
| Weblate | 一般 CJK | 無 | 無 | 有：5 類，可接本機模型 | 自訂 Python 檢查、旗標、add-on | GPL-3.0 | 是（自架） |
| Pontoon | 一般中文（經 translate-toolkit） | 無 | 無 | 無 | 改程式 | BSD-3-Clause | 是（自架） |
| pofilter（translate-toolkit） | 一般中文；zh_TW 模組只設字元 | 無 | 無 | 無 | Python 子類別 | GPL-3.0-or-later | 是 |
| Xbench | 無 | 無 | 無 | 無 | checklist、QA plugin API | 專有，要註冊（R） | U |
| Verifika | 一般 | 無 | 無 | 部分：宣稱有預訓練引擎（R） | 使用者自訂檢查 | 專有 | 部分（桌面版） |
| Okapi CheckMate | 無 | 無 | 無 | 無 | pattern、Okapi pipeline（Java） | Apache-2.0 | 是 |
| memoQ | 一般（全形數字、自訂語言標點） | 無 | 無 | 部分：AIQE 只給 MT 分數（R） | regex、QA profile | 專有 | 是（桌面版，R） |
| Trados | U | 無 | 無 | 部分：Smart Review 給分（R） | regex、word list、外掛 | 專有 | 是（桌面版，R） |

§5.5 其他要點（整組）：

- 定位、功能、架構：翻譯管理或翻譯編輯環境內的 QA；規則多為 placeholder、術語、標點、長度、一致性、regex。
- 情境判斷：沒有 UI 角色模型；Crowdin Enterprise 的 JS 檢查拿得到 key、context、maxLength，是最接近的擴充點。
- 適用程度：中文檢查只到一般 CJK；沒有臺灣用語或 UI 文案規則。
- AI 與自動化：AI QA 需連網、付費，結果不具確定性。Weblate 可自架，AI 可接本機模型。
- 授權與依賴：專有 SaaS 不能整合，只能做匯出對象；Weblate、pofilter 是 GPL，只能當外部程式或參考。
- 處置：Formosa UX 的規則格式日後可匯出成 Weblate 檢查與 Crowdin Enterprise 自訂 QA，也能當 AI QA 的風格指南輸入。各工具本身是僅供參考（Weblate 借鑑原則）。

依據：`gaps/g11-competitors.md` §2（表 A–C、T1–T6）、`gaps/g11-competitors/sources.json`。

## 3. 通用文字 lint 引擎

| §5.5 要點 | Vale | textlint＋textlint-rule-prh | LanguageTool |
|---|---|---|---|
| 版本／commit | v3.32.0；`d5a9d06` | textlint v16.1.4（`b003b44`）；prh v6.1.1 | v6.8；`06590dd` |
| 專案定位 | 通用文字 linter，規則寫成樣式套件 | JS 規則框架；prh 做詞彙替換 | 多語文法與拼字檢查 |
| 實際功能 | 正規式規則、字數、拼字；`fix --apply`（隱藏指令） | 規則外掛；prh 以 YAML 詞表替換 | 文法、拼字、風格建議 |
| 技術架構 | Go；regexp2（可用 lookaround，位移以 rune 計）；tree-sitter 做程式碼檔 | Node.js；TxtAST；位移以 UTF-16 計 | 伺服器；HTTP JSON API（R） |
| 規則設計 | `Style.檔名` 為規則 ID；suggestion／warning／error 可逐條覆寫 | 規則模組名為 ID（prh 全部詞條同為 `prh`）；none／warning／error／info | XML `<rule id>` |
| 資料格式 | YAML 樣式；`.vale.ini` | `.textlintrc*`；prh YAML 詞表 | XML 規則 |
| 語意與情境判斷 | 只有正規式；預設字界樣板對夾在漢字之間的詞靜默漏抓；`nonword: true`＋lookbehind 才正確 | prh 加 lookbehind／lookahead 可得正確的中文情境結果 | 中文規則只針對中國大陸 |
| 臺灣繁體中文適用 | 低：每條規則都要手動處理字界與 `Lang` | 低：中文生態只有一個已封存的排版 preset | 無：抽查 108,298 個漢字，簡體標記命中 6,767、繁體 2 |
| 正式產品介面適用 | 低：程式碼檔預設只查註解；`.vue`、`.svelte`、`.dart` 以 `[*]` 設定時整檔當純文字 | 低：JSON 外掛已停更 | 低 |
| AI 與非 AI 使用方式 | 非 AI；實驗性 MCP server | 非 AI；`--mcp` 啟動 MCP server | 非 AI |
| 自動化能力 | CLI、JSON、Go 範本；Formats 套件有 SARIF 2.1.0；`vale test` | 11 種內建輸出，沒有 SARIF；`--output-file` 一律 exit 0 | 伺服器 API（R） |
| 優點 | 成熟；無遙測；只有 `vale sync` 會連網；官方套件庫 45 個套件 | JS 規則 API 彈性高 | 多語文法 |
| 缺點 | `fix --apply` 會改寫 ICU plural 分支、把 ICU 逗號改成全形、把占位符改名 | 修正逐條套用、重新解析，沒有驗證與撤回；載入失敗只顯示 No rules found 並 exit 1 | 中文規則不適用 zh-TW，且未維護 |
| 已知限制 | 沒有 baseline；官方套件庫沒有中日韓套件 | 最小安裝（prh＋3 個外掛）129 個 npm 套件、84 MB | 未查 |
| 維護狀態與封存狀態 | 活躍；最近 200 個 commit 有 198 個出自一人；2026 年 27 個 release | 活躍；近乎單人維護 | 活躍 |
| 授權及再散布限制 | MIT | MIT | LGPL-2.1 |
| 商業使用限制 | 允許（保留聲明） | 允許（保留聲明） | 允許（依 LGPL 條件） |
| 外部依賴及安全風險 | 單一執行檔；Tengo 腳本在沙盒內；grammar 在 wazero 執行 | npm 供應鏈；宣告 node ≥22.12，但 Node 20（已 EOL）實際可執行 | 未查 |
| 處置 | 借鑑原則：不做硬性相依；日後由規則資料產生 Vale 套件 | 借鑑原則：不做硬性相依 | 不應採用 |

補充：同一批規則在 Vale、textlint＋prh 與 60 行自寫比對器上都得到 6,034 筆、位置相同；但 prh 預設不查連結文字與引言，所以這個「結果相同」只對純段落文字成立。

依據：`dossiers/lint-engines.md` §6–8、`verify/engines-extraction.md` V1–V4、V7、V12、`sources/lint-engines.json`、`sources/zh-linters-direct-competitors.json`（languagetool-zh）。

## 4. 字串擷取、parser 與格式驗證

| §5.5 要點 | ast-grep | tree-sitter＋挑選的 grammar | 框架官方 compiler | formatjs CLI `verify` | jsonc-parser、eemeli/yaml | tree-sitter-language-pack |
|---|---|---|---|---|---|---|
| 版本／commit | 0.51.4；`b74fe44` | 0.27.3；`e1cd46a` | @vue/compiler-sfc 3.5.47、svelte 5.61.1、@angular/compiler 22.3.3、Herb 0.11.3 | npm @formatjs/cli 6.23.8；crate formatjs_cli 1.15.1 | jsonc-parser 3.3.1；yaml 2.9.1 | 2.2.0 |
| 專案定位 | 結構化搜尋與改寫 | 容錯、增量的語法解析 | 各框架的官方 parser | 比較來源與目標語系的訊息結構 | JSON／YAML 的定位與最小編輯 | 426 個 grammar 的打包 |
| 實際功能 | YAML 規則、`fix` 只替換節點範圍 | 具體語法樹，位元組範圍 | 範本運算式與 source span；Angular 直接切出 ICU 分支 | 占位符、複數、標記、資源參照 | `modify` 回傳最小編輯；yaml 有 CST 與節點範圍 | 執行期下載預編譯 grammar |
| 技術架構 | Rust CLI＋napi／pyo3 綁定，底層 tree-sitter | C 函式庫 | Node.js（Herb 另有 Ruby、C、WASM） | Rust 原生 CLI，經 npm 平台套件散布 | JS | Python 套件＋GitHub Releases |
| 規則設計 | pattern、kind、`inside`／`has`、`fix` | 無規則 | 無規則 | 結構相等檢查 | 無規則 | 無規則 |
| 資料格式 | 輸出 JSON（UTF-8 byteOffset）與 SARIF 2.1.0 | 範本需第二層注入解析 | 各框架 AST | ICU JSON、Java printf JSON、Apple `.strings`／`.stringsdict`／`.xcstrings`、Android XML | JSON、JSONC、ARB、xcstrings；YAML | 各語言 AST |
| 語意與情境判斷 | 只到語法層（可用 `inside` 取父元素） | 只到語法層 | 與框架語意一致 | 只比結構，不看文字內容 | 無 | 只到語法層 |
| 臺灣繁體中文適用 | 中立（column 以 code point 計） | 中立（column 以位元組計） | 中立 | 中立；zh-TW 不該出現的 `one` 分支在英文→zh-TW 比對時會報 | 中立 | 中立 |
| 正式產品介面適用 | 高：可定位 JSX、TSX 中的 UI 字串 | 高：涵蓋程式碼與語系檔格式 | 最準確，但各綁一個框架 | 高：防止修改破壞占位符 | 高：只改 1 行 | 原型驗證用 |
| AI 與非 AI 使用方式 | 非 AI、確定性 | 非 AI | 非 AI | 非 AI；不改檔 | 非 AI | 非 AI |
| 自動化能力 | CLI 可進 CI；`fix` 可批次套用 | 可嵌入任何語言 | 需 Node 環境 | 以 exit code 進 CI | 函式庫 | 需先預抓 grammar 才能離線 |
| 優點 | 宣告式、可版本化；`fix` 就是 span splice | 一套 API 處理程式碼與語系檔 | 範本解析最準 | 實測抓到型別錯誤、遺失參數、刪除的標記與資源參照 | 實測 JSON、JSONC、ARB、xcstrings 改一個值都只動 1 行 | 原型驗證方便 |
| 缺點 | 不內建 Vue、Svelte、Angular、Blade、ERB、Jinja grammar | 容錯解析不能當驗證閘門；grammar 品質不一（Jinja 系失敗） | 版本要跟框架升級 | 修改前後都是 zh-TW 時：Android 同語系直接中止，要把修改前副本宣告成別的語系；ICU 不查多出的 `one` 與 select 分支刪減 | 只適用 JSON、YAML；yaml 高階 API 會重排 | 離線時無法下載 grammar |
| 已知限制 | 需自備範本語言 grammar 的動態函式庫 | 位元組層級定位會漏掉跳脫、字元參照、PO 分段中的詞 | 只服務單一框架 | 不支援 PO、XLIFF、Fluent、i18next；`<xliff:g>` 被拿掉不報（設計如此） | anchor／alias 讓一個值影響多個 key | wheel 3.5 MB（解開 9.3 MB） |
| 維護狀態與封存狀態 | 活躍 | 核心活躍；grammar 各自不同 | 活躍 | 活躍 | 活躍 | 活躍 |
| 授權及再散布限制 | MIT | 核心與選用 grammar 為 MIT；每個 grammar 要各自記錄 | MIT | MIT（repo 根目錄沒有 LICENSE，各 package 有）；兩個 printf crate 為 BSD-3-Clause | MIT／ISC | 套件 MIT；內建 426 個 grammar 的 SPDX 授權資料 |
| 商業使用限制 | 允許（保留聲明） | 允許（保留聲明） | 允許 | 允許 | 允許 | 允許；grammar 依各自授權 |
| 外部依賴及安全風險 | npm 套件有 `postinstall` 與平台原生執行檔；`customLanguages.libraryPath` 會載入原生函式庫，不可讀受測 repo 的 `sgconfig.yml` | 原生程式碼：自行編譯或鎖定 sha256 | Vue 9 個相依、Svelte 15 個、Angular 1 個 | 原生執行檔；README 宣稱不抓外部實體（R） | jsonc-parser、yaml 0 個相依 | 執行期下載原生函式庫（有 sha256 manifest） |
| 處置 | 直接整合（候選） | 直接整合（挑選 grammar） | 直接整合（若核心用 JS） | 直接整合，作為選用的外部驗證步驟 | 直接整合（只用來定位或 splice） | 僅供參考 |

依據：`dossiers/extraction-and-fix.md` §8–9、`verify/engines-extraction.md` V5、V6、V8、V13、`gaps/g12-census.md`。G12 的 33 個 repo 中，PO、ARB、XLIFF、properties、TOML 語系檔都是 0/33，所以第一階段 parser 不必涵蓋這些格式。

## 5. 詞彙與字元資料

| §5.5 要點 | OpenCC 詞典 | Unihan | 國教院 OGDL 版名詞 CSV | 教育部國語辭典 | Microsoft Terminology Collection |
|---|---|---|---|---|---|
| 版本／commit | `d2d21fd` | Unicode 18.0.0 | data.gov.tw 詮釋資料更新 2026-08-12 | 重編本 2015_20260929 版 | zip Last-Modified 2025-02-06 |
| 專案定位 | 簡繁與地區詞轉換 | Unicode 漢字資料庫 | 學術名詞與兩岸對照名詞 | 官方辭典 | 廠商術語庫（概念式） |
| 實際功能 | TWPhrases 876 條地區詞 | `kTraditionalVariant` 等字元對應 | 英文、臺灣、中國大陸譯名對照 | 詞目、釋義、例句 | 概念、定義、詞性 |
| 技術架構 | 純文字詞典＋轉換程式 | 純文字資料檔 | CSV | 網站＋下載檔 | 111 個 TBX 檔 |
| 規則設計 | 收錄標準：名詞優先，不收依情境才成立的詞 | 無規則；Formosa UX 由此取 F-min 字集 | 無規則 | 無規則 | 無規則 |
| 資料格式 | `key<TAB>值` 加 `#` 註解，沒有詞性或情境欄 | 文字欄位檔 | CSV（序號、英文、中文、中國大陸譯名等） | 辭典資料 | TBX XML（繁中 55,523 個 termEntry） |
| 語意與情境判斷 | 無：例如「項目」一律轉「專案」 | 無 | 無；兩岸對照名詞-計算機 1,531 列中 494 列有多個臺灣譯名 | 有釋義，可人工判斷詞義 | 有定義與詞性，可區分詞義 |
| 臺灣繁體中文適用 | 中：當平面禁用詞表掃已上線的 VS Code zh-hant，標記 2,409/30,017（8.0%） | 高（字元層）：F-min 1,903 字在 50,845 句中誤報 0 | 高，但學術譯名常與已上線 UI 用語不同 | 高 | 低：繁中標為 HKG、TWN 合併，含港式譯名 |
| 正式產品介面適用 | 低 | 中：只做字元層 error | 低：學術標準不等於 UI 慣用詞 | 低 | 中：有 UI 用詞，但不分台港 |
| AI 與非 AI 使用方式 | 非 AI | 非 AI | 非 AI；可當人工查證依據 | 只作人工查證 | 只作人工查證 |
| 自動化能力 | 可產生比對表（zhtw-mcp 即以釘選版本產生） | 可程式化產生字集 | 可程式化讀取 | 只能原樣整檔收錄 | 44 MB XML，需串流解析 |
| 優點 | 寬鬆授權、廣泛使用 | 權威、可重現 | 開放授權、有領域分類 | 官方用字 | 結構最完整（概念、定義、詞性） |
| 缺點 | 為轉換設計，不是用語規範 | 不含詞彙 | 15416（電子計算機）與 ODS 約 1.7% 不同，有編碼缺損 | 授權禁止改作 | 不分台港；授權限制 |
| 已知限制 | 第一輪說「排除的 430 字是繁簡同形」不成立，見 Unihan 欄 | 284 個 GB2312 有、Big5 沒有的常用簡體字不在 F-min；G5 另建 S2′（281 字，另排除 3 個字，見工作筆記），P5 語料 23/23 為真錯 | 要用 OGDL 附件的三段顯名格式 | 不能加註或改寫 | 2025 年下載檔適用哪份條款沒有寫明（U） |
| 維護狀態與封存狀態 | 活躍 | 隨 Unicode 版本更新 | 詮釋資料 2026-08-12 | 持續更新 | 原 Language Portal 宣布於 2023-06-30 移除 |
| 授權及再散布限制 | Apache-2.0；repo 沒有 NOTICE 檔 | Unicode-3.0，附聲明 | OGDL-Taiwan-1.0（與 CC BY 4.0 相容）；未顯名視為自始未取得授權 | CC BY-ND 3.0 臺灣（沒有 SPDX id） | 沒有授權檔；使用條款只限個人、非商業 |
| 商業使用限制 | 允許（附授權） | 允許（附聲明） | 允許（顯名） | 不可改作 | 不可 |
| 外部依賴及安全風險 | 純資料 | 純資料；sha256 記錄於工作筆記 | 純資料；下載點曾連不上（第二輪逾時，第三輪可連） | 純資料 | 純資料 |
| 處置 | 借鑑原則（收錄標準）；不當平面詞表 | 直接整合（F-min 與 S2′ 字集） | 直接整合（附 OGDL 顯名；15416 逐列核對後才用） | 僅供參考 | 僅供參考 |

依據：`dossiers/terminology-data.md` §2–3、`verify/competitors-lexical.md` 第 8 項、`verify/licences.md` C1、C2、X2、X5、`gaps/g5-lexical-middle.md`、`sources/terminology-data.json`。詞表內容不收進 repo，只記錄設計與量測結果。

## 6. 可公開的評估語料候選

「不應標記」語料用來量誤報。第一輪的乾淨層有 92.9% 是 copyleft 或自訂授權，只能做內部影子語料；下列是授權允許公開的候選。

| 語料 | 授權 | 規模 | 釘選 | 用途與限制 |
|---|---|---|---|---|
| VS Code 語言包 zh-hant | MIT | 30,017 個不重複 zh-TW 字串 | `8f05b2d` | 開發者工具字串多；含「您」1,554 個字串 |
| AOSP（frameworks/base、Settings、Dialer） | Apache-2.0 | frameworks/base 有 1,993 個不重複漢字字串 | `1cdfff5`、`7c59825`、`544da8b` | 手機系統字串；稱謂以「你」為主 |
| Cloudscape components 的 zh-TW 字串 | Apache-2.0（保留一行 NOTICE） | 440 個 key，51 個元件 | `4bde4fc` | 企業主控台字串；網站文件另適用 AWS Site Terms |
| Common Voice zh-TW | CC0 | 18,835 句 | `534412d` | 不是 UI 語料；`taipei_city_gov.txt` 的原始授權未查 |
| PDIS 設計系統 | MIT | 未計 | `6925f60` | 政府設計系統的說明文字；2022 年後停更 |

依據：`verify/licences.md` C12、S2.20、`gaps/g5-lexical-middle.md`（P5 語料）、`sources/terminology-data.json`、`verify/style-locale-content.md` 第 2 項。在至少 2 位 native 標註者完成標註前，這些語料不能支撐公開的品質宣稱。

## 7. zh-TW 寫作規範與政府規範

| §5.5 要點 | Mozilla zh-TW 風格指南 | Microsoft 繁中風格指南（PDF） | 教育部《重訂標點符號手冊》 | 行政院《文書處理手冊》附錄 | 〈政府網站服務管理規範〉 | PDIS 設計系統 |
|---|---|---|---|---|---|---|
| 版本／commit | `50ad513`；zh-TW 內容最後實質修改 2021 | PDF 62 頁，2024-09 修改 | 修訂版（2008）；PDF 2025-10 修改 | 112-09-20 修正版，160 頁 | 11 原則、32 參考指引；參考指南 113 年 4 月 | `6925f60`（2022-10-25） |
| 專案定位 | 社群翻譯規範 | 廠商在地化規範 | 書寫標點規範 | 公文規範 | 政府網站管理規範 | 政府設計系統（PDIS 與國發會合作） |
| 實際功能 | 稱謂、空格、冒號、刪節號 | 稱謂、「請」、標點、句型、UI 元件名稱 | 15 種標點 | 用字表、標點、數字使用原則 | 白話、法定用語、按鈕文字 | 設計系統網站；按鈕頁有 3 句按鈕文字原則 |
| 技術架構 | Markdown | PDF | PDF＋HTML | PDF | HTML | 網站＋repo |
| 規則設計 | 短而明確；指定依教育部手冊 | 軟體與文件兩套標點 | 一般文體，沒有 UI 情境 | 用字表可直接檢查；數字原則需語意判斷 | 原則層級，多需人工判斷 | 只有按鈕文字的 3 句原則 |
| 資料格式 | 文字 | 文字 | 文字 | 文字 | 文字 | 文字 |
| 語意與情境判斷 | 沒有情境分級 | 有錯誤訊息句型 | 無 | 「畫／劃」依詞性選字：只有「規畫、策畫、擘畫」改「劃」可確定性檢查 | 多需人工 | 無 |
| 臺灣繁體中文適用 | 高 | 高 | 高（官方） | 高（公部門基準） | 高（官方） | 高 |
| 正式產品介面適用 | 中（產品翻譯） | 高（涵蓋最廣） | 低（不談 UI 與空格） | 中（公文情境） | 中（網站） | 中（只有按鈕） |
| AI 與非 AI 使用方式 | 規則依據；可作 AI 提示的約束 | 只當規則依據；不可複製進提示或規則庫 | 規則依據 | 可改寫成規則與提示 | 政府 profile 依據 | 政府 profile 依據 |
| 自動化能力 | 空格、冒號、刪節號可做字元檢查 | 部分可做字元檢查 | 標點碼位需正規化 | 用字表可確定性檢查 | 低 | 低 |
| 優點 | 短、明確 | 涵蓋最廣 | 官方 | 開放授權、公部門基準 | CC BY 4.0、官方 | MIT、出自政府單位 |
| 缺點 | 半形冒號與單一刪節號是 Mozilla 慣例；Firefox 句尾冒號 70.9% 是全形，與規範不一致 | 半形問號、驚嘆號等是 Microsoft 慣例 | 不談空格與 UI | 公文情境；與教育部手冊有差異 | 沒有稱謂、標點、空格規定 | 2022 年後停更、自述未完成；沒有完整 UI 文案規範 |
| 已知限制 | 授權檔與 README 互相矛盾 | 只能引用頁碼與要點 | 只引用項目名稱 | 另有「文書處理相關釋例」（115.11.2 更新），數字規則可能與釋例衝突 | 平台宣告附「不得再授權」 | — |
| 維護狀態與封存狀態 | repo 活躍；zh-TW 內容少更新 | 2024-09 | 修訂版 2008 | 2023-09 | 2025-12 仍有更新 | 停更，未封存 |
| 授權及再散布限制 | LICENSE.md 為 CC BY 4.0，README 寫 CC BY-SA 4.0；保守視同 BY-SA | 沒有授權；使用條款：個人、非商業、不得衍生 | CC BY-NC-ND 2.5 台灣版 | OGDL-Taiwan-1.0，須顯名 | CC BY 4.0，不得再授權 | MIT |
| 商業使用限制 | 允許（姓名標示，保守視同 ShareAlike） | 不可 | 不可 | 允許（顯名） | 允許（顯名） | 允許 |
| 外部依賴及安全風險 | 無 | 無 | 無 | 無 | 無 | 無 |
| 處置 | 借鑑原則 | 借鑑原則（只引用） | 借鑑原則（只引用） | 重新實作 | 借鑑原則 | 借鑑原則 |

另有兩個常被引用的來源：《中文文案排版指北》（MIT，純字元規則，非臺灣用語，借鑑原則）與 l10n.tw 工作流程規範（授權連結錯誤，借鑑原則）。數位部《政府數位服務指引》附件 3 只說國內沒有可參考的易用性原則，內容寫作部分引用〈政府網站服務管理規範〉。

依據：`dossiers/zh-tw-style.md` §1.12、`verify/style-locale-content.md` 第 2、4、5a、12a、13 項、`verify/licences.md` C3、C4、X1、X5。

## 8. 國際內容設計規範

國際規範沒有處理 zh-TW 用語、標點或稱謂，彼此的規則也互相矛盾（例如 Title Case 與 sentence case、確認按鈕可否用 Yes／No）。所以只借原則，不把任何一家當標準。授權分類沿用 G16。

| 來源 | 授權分類 | 授權 | 可借鑑的部分 | 限制 | 處置 |
|---|---|---|---|---|---|
| Microsoft Win32 UX guidelines | 可改寫 | 文件 CC BY 4.0、程式 MIT；不含商標權 | 錯誤、確認、文字頁的結構 | 2020–2022 年版；範例多為截圖 | 借鑑原則 |
| Microsoft Writing Style Guide | 快照可改寫；線上版只能引用 | 封存快照 `c6945c3` 為 CC BY 4.0＋MIT；線上版適用 Learn 使用條款 | 語氣、全球化寫作 | 只能改寫封存快照 | 借鑑原則 |
| Carbon（封存的 carbon-website） | 可改寫 | Apache-2.0（`5e9cd1d`，沒有 NOTICE 檔） | 動作詞彙表結構、刪除分級、空狀態類型 | 新站適用 IBM Terms of use；writing style 改連 IBM Style | 借鑑原則；結構重新實作 |
| GOV.UK Service Manual、Design System | 可改寫 | OGL v3.0；Design System repo 為 MIT | 按鈕、驗證、表格、問題頁 | Service Manual UI 頁 2018 年後未更新 | 借鑑原則 |
| GitLab Pajamas | 可改寫 | MIT | UI 文字、空狀態、破壞性操作、權限處理 | — | 借鑑原則 |
| Twilio Paste | 可改寫 | MIT | 錯誤類型分類、詞彙表 | — | 借鑑原則 |
| PatternFly | 可改寫 | MIT | 錯誤訊息；術語表欄位 | — | 借鑑原則 |
| Ant Design 文案 | 可改寫 | MIT | 跨語系錨點 ID | zh-CN 規範，不能直接套用 | 借鑑原則 |
| Apple HIG、Material 3、Intuit、Stripe、Shopify.dev | 只能引用 | 沒有開放授權 | 原則佐證 | 不可複製 | 借鑑原則 |
| Atlassian | 只能引用 | ADS 授權（2025-03-13）：不得修改、翻譯、散布 | 只限觀念 | 不可複製 | 借鑑原則 |
| Polaris（封存 repo） | 只能引用 | MIT 文字加上只限 Shopify 整合用途的條款 | 原則佐證 | 無法符合用途條件 | 借鑑原則 |
| Cloudscape 網站 | 只能引用 | AWS Site Terms（個人使用） | 刪除與錯誤訊息的頁面範本 | 字串另見第 6 組 | 借鑑原則 |
| Mailchimp | 只能引用 | CC BY-NC 4.0 | — | 非商業 | 僅供參考 |

依據：`dossiers/intl-content-design.md` §7–10、`gaps/g16-principles.md`、`gaps/g16-principles.json`、`verify/licences.md` C5–C7、`verify/style-locale-content.md` 第 9、11 項。

## 9. Agent 與 CI 整合

| §5.5 要點 | Agent Skills 規格 | AGENTS.md | MCP | SARIF 2.1.0＋GitHub code scanning | GitLab Code Quality | pre-commit |
|---|---|---|---|---|---|---|
| 版本／commit | `83021e2`（2026-11-04），沒有 tag | `d001185`（2026-09-10） | 最新修訂 2026-07-28；TS SDK v2.5.0 | OASIS Standard（2020-03-27） | `9fc08b9`（2026-12-16 查） | v4.7.0 |
| 專案定位 | agent 操作知識的封裝 | 給 agent 看的 README | agent 與工具之間的協定 | 靜態分析結果交換格式 | 在 MR 顯示品質問題 | commit 前在本機執行檢查 |
| 實際功能 | 資料夾＋`SKILL.md`，漸進載入 | 純 Markdown 指示 | 工具呼叫，`inputSchema`／`outputSchema` | 規則中繼資料＋結果＋`partialFingerprints` | CodeClimate 子集 JSON | 執行 hook |
| 技術架構 | 檔案系統 | 檔案系統；最近的檔案優先 | JSON-RPC；需常駐伺服器行程 | JSON | JSON 陣列 | Python 工具 |
| 規則設計 | 6 個 frontmatter 欄位 | 無 schema | JSON Schema 2020-12 | `tool.driver.rules[]` | `check_name` 對應規則，6 個必要欄位 | `.pre-commit-hooks.yaml` |
| 資料格式 | Markdown＋YAML frontmatter | Markdown | JSON | JSON | JSON | YAML |
| 語意與情境判斷 | 由模型詮釋 | 無 | 無 | 無 | 無 | 無 |
| 臺灣繁體中文適用 | 中立；中文 description 的觸發效果 U | 中立 | 中立 | 中立；CJK 呈現未測 | 中立；CJK 呈現未測 | 中立 |
| 正式產品介面適用 | — | — | — | — | — | — |
| AI 與非 AI 使用方式 | 只有 AI；由模型決定是否載入 | 只有 AI；每次 session 被動載入 | 只有 AI；由模型決定是否呼叫 | 兩者皆可 | 兩者皆可 | 以非 AI 為主；agent 用 `git commit` 時也會觸發 |
| 自動化能力 | 非確定性 | 非確定性 | 非確定性 | CI 上傳 | CI | 本機確定性 |
| 優點 | 開放規格，多家 agent 支援 | 純文字，不需安裝 | 結構化輸出 | GitHub 原生顯示 | MR 內顯示 | 普及 |
| 缺點 | 各 agent 讀取的目錄不同：Claude Code 只讀 `.claude/skills`；Grok Build 的 Terminal UI 不讀專案層 `.agents/skills`；Zed 要受信任的 worktree；Copilot 各介面不同 | 只是建議；Codex 只略過明確標為 untrusted 的專案，沒有信任紀錄時照常載入 | 2026-07-28 是破壞性修訂（移除 session 與 `initialize` 握手等） | 只限公開或付費 repo；每 run 25,000 筆（只留 5,000）、10 MB | 逐行標示要 Ultimate；`fingerprint` 必須穩定 | 使用者端要有執行環境 |
| 已知限制 | 沒有版本號；清單預算會截掉描述 | 增加 context 成本；不可放規則清單 | SDK 主版本前進快 | 2.2 只到 CSD01 | 文件授權未查 | `system`／`script` 已改名 |
| 維護狀態與封存狀態 | 未封存；LF Projects／AAIF | AAIF | 活躍 | 穩定標準 | 活躍 | 活躍 |
| 授權及再散布限制 | Apache-2.0（規格、程式）、CC BY 4.0（文件） | MIT | 程式由 MIT 轉 Apache-2.0 中；文件 CC BY 4.0 | OASIS IPR；可實作，不可複製規格文字 | 格式可實作 | MIT |
| 商業使用限制 | 允許 | 允許 | 允許 | 允許實作 | 允許實作 | 允許 |
| 外部依賴及安全風險 | 第三方 skill 可夾帶 prompt injection 與腳本 | 增加 context | 本機伺服器遭惡意啟動、工具描述注入 | 上傳需 `security-events: write` | 低 | 會執行 hook repo 的程式碼，`rev` 要釘選 |
| 處置 | 直接整合（薄 skill，放 `.agents/skills` 與 `.claude/skills`） | 直接整合（15 行以內的片段） | 借鑑原則；延後 | 直接整合 | 直接整合 | 直接整合 |

整合順序：CLI／JSON／exit code／`--changed` → AGENTS.md 片段 → CI 格式（GitHub annotation、GitLab Code Quality、SARIF 2.1.0）→ 薄 skill → MCP（延後）→ 規則套件匯出。CI 是閘門。

依據：`dossiers/agent-ci-integration.md` §16–17、`verify/integration-evaluation.md` A1–A7。

## 10. 地區格式、排版與無障礙

| 來源 | 用途 | 授權 | 限制 | 處置 |
|---|---|---|---|---|
| CLDR 49＋ICU／`Intl` | 日期、數字、貨幣、列舉、複數、民國曆 | Unicode-3.0，附聲明；UTS #35 規格文字不可散布 | 不是政府標準；輸出隨版本漂移；用「新台幣」與 `$` | 直接整合（資料＋平台 API） |
| libphonenumber v9.0.45 | 電話號碼解析與驗證 | Apache-2.0 | 以空格分隔，不是臺灣常見的連字號 | 直接整合（需要時） |
| libaddressinput | 地址欄位與格式 | 程式 Apache-2.0；資料 CC BY 4.0 | 用「台」不用「臺」；更新慢 | 借鑑原則 |
| 〈網站無障礙規範〉（2026-05-29 修正，2026-11-30 生效）與 WCAG 2.2 | 無障礙要求；成功準則與檢測碼 | 規範未見開放授權；WCAG 為 W3C Document License（沒有 SPDX id） | 3.1.2 有機器檢測碼 HM2310200C（p51），代碼表在 pp.48–65；WCAG 只引用成功準則編號 | 借鑑原則 |
| 營利事業統一編號檢查碼 | 檢查碼由可被 10 整除改為可被 5 整除 | 政府公告 | 說明頁與附件 pp.1–5 已確認 | 僅供參考（實作驗證規則時依公告） |
| CSS `text-autospace`（MDN BCD v8.1.13） | 中英間距的瀏覽器支援資料 | CC0 | CSSWG 已決議初始值為 `normal`，但三家瀏覽器的預設值仍是 `no-autospace`，沒有改變的時程 | 直接整合（支援資料） |
| W3C clreq | 中文排版需求 | W3C-20150513，允許修改（附 NOTICE 與變更聲明） | 不是 UI 文案規範 | 借鑑原則 |

依據：`dossiers/locale-typography-a11y.md` §15–16、`verify/style-locale-content.md` 第 6、7 項與新風險 11、`verify/licences.md` C8、S1、S2.27。

## 11. 跨組結論

- 沒有現成工具同時做到：UI 角色條件下的缺資訊檢查（需宣告的事實）、測過精確度的 zh-TW 公文腔、冗詞、行銷與道歉規則、可切換的 profile、可匯出到 Vale、Weblate 與 Crowdin Enterprise 的規則格式，以及 native 標註的公開評估。這是 Formosa UX 的差異化範圍。
- 最接近的兩個工具各缺一半：zhtw-mcp 有詞彙層，沒有 UI 角色；ui-microcopy 有 UI 角色，沒有授權，乾淨字串誤報 42/160 = 0.263 [0.196, 0.338]。
- 詞彙層的 error 只放字元層（F-min 與 S2′）；詞彙只能是 warning 或 info，要升為 error 需在至少 299 個機會中誤報 0。
- 這些判斷的證據多來自單一模型家族的標註與合成探針。公開品質宣稱前，需要至少 2 位 native 標註者。

相關文件：[Phase 0 研究報告](phase-0-report.md)、[缺口分析](gap-analysis.md)、[實驗紀錄](experiments/README.md)、[架構決策紀錄](../adr/README.md)。
