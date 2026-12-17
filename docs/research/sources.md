# 來源清單（Phase 0）

證據日期：2026-12-16。機器可讀版：[sources.json](sources.json)。授權的完整分析見 [licensing.md](licensing.md)；有採用價值的來源逐項比較見 [comparison-matrix.md](comparison-matrix.md)。

## 1. 範圍與做法

- 這份清單合併 Phase 0 三輪研究收錄的所有來源：第一輪 9 個研究 track 的來源檔、第三輪 G11 競品補查的來源檔，以及 G16 原則交叉核對引用的頁面。
- REQUIREMENTS §5.1–5.4 指定的 41 個來源全部已收錄（Phase 0 工作筆記 `verify/critic.md` Q4，未公開）。
- 三輪說法不一致時，第三輪（`gaps/`）優先於第二輪（`verify/`、`experiments/`），第二輪優先於第一輪（`dossiers/`、`sources/`）。被更正的第一輪說法已從證據中移除，更正內容記在每個條目的 `corrections` 欄，並列在第 3 節。
- 每個數字沿用最後一次量測的報告，保留分母；有量測時附 95% 區間。
- 證據定位有兩種：上游的 `owner/repo@commit:path:line` 或網址，以及 Phase 0 工作筆記（未公開）的檔名。sources.json 裡的工作筆記定位以英文前綴「Phase 0 working notes (not published):」開頭；這是固定的機讀標記，所以保留英文。工作筆記不隨 repo 公開。
- 本清單不收錄量測語料的字串、保留題、詞表內容、第三方規則清單或範例集，只記錄結構、數量、版本與授權。
- 第一輪條目的 claim 與 notes 保留工作筆記原文（多為英文）；本輪新增與更正的文字以 zh-TW 撰寫。
- 這份清單整理授權條款的閱讀結果，不是法律意見。

### 欄位

沿用第一輪的 19 個欄位（`id`、`name`、`url`、`repo`、`category`、`checked_at`、`version`、`commit`、`last_activity`、`archived`、`license_spdx`、`license_note`、`redistribution`、`commercial_use`、`zh_tw_fit`、`ui_fit`、`disposition`、`evidence`、`notes`），另加：

| 欄位 | 說明 |
|---|---|
| `licence_class` | 四類分類沿用 G16 原則交叉核對（Phase 0 工作筆記 `gaps/g16-principles.md`，未公開）；有 G16 判定時用 G16，其餘由 redistribution 與 SPDX id 推得，少數條目依授權原文指定。 |
| `corrections` | 第二輪、第三輪對本條目的更正摘要，附工作筆記檔名。 |
| `tracks` | 收錄過本來源的研究 track。 |
| `merged_from` | 合併或改名前的原始 id（track:id）。 |
| `other_commits` | 合併條目中其他 track 釘選的 commit。 |
| `round_added` | 本來源第一次出現的研究輪次。 |

`zh_tw_fit` 與 `ui_fit` 是 0–3 分，沿用第一輪各 track 的評分，未重新校準。`category` 由第一輪 172 種自由填寫的類別歸併成 16 類（見第 5 節）。

## 2. 數量

| 項目 | 數量 |
|---|---:|
| 第一輪來源檔條目（9 個 track） | 469 |
| 第三輪 G11 來源檔條目 | 24 |
| 第二輪、第三輪新增條目（不含 G11） | 8 |
| 合併成 41 個條目的原始條目（含 10 個個人 repo 併成 1 個樣本條目） | 101 |
| G16 引用頁面（併入 28 個組織條目，其中 2 個是新增條目） | 63 |
| **合併後條目** | **441** |
| 證據項目（VERIFIED 1,323、REPORTED 66、UNKNOWN 38） | 1,427 |
| 有更正紀錄的條目 | 38 |

計算：469＋24＝493 個原始條目；合併使條目減少 101−41＝60 個；新增 8 個；493−60＋8＝441。另有 2 個第一輪條目共用同一個 id 但其實是不同來源（WordPress 的兩份字彙表），已改名拆開。

新增的 8 個條目：第二輪 4 個（PDIS 設計系統、PDIS 替代文字指南、Cloudscape components 的 zh-TW 字串、行政院「文書處理相關釋例」），第三輪 4 個（國教院 OGDL 版名詞 CSV、G12 普查樣本、G16 新出現的 Canva 與 OWASP 頁面）。

| 類別 | 條目 | 處置：直接整合 | 借鑑原則 | 重新實作 | 不應採用 | 僅供參考 |
|---|---:|---:|---:|---:|---:|---:|
| 中文與 zh-TW 檢查、轉換工具（`zh-checker`） | 26 | 0 | 7 | 0 | 11 | 8 |
| 其他語言的 UI 文案與語系檔檢查器（`ui-copy-checker`） | 3 | 0 | 1 | 0 | 0 | 2 |
| TMS／CAT 品質檢查（`tms-cat-qa`） | 14 | 0 | 1 | 0 | 0 | 13 |
| 通用文字 lint 引擎與規則套件（`lint-engine`） | 31 | 0 | 14 | 0 | 11 | 6 |
| AI agent skill 與提示詞套件（`ai-skill`） | 28 | 0 | 13 | 0 | 8 | 7 |
| 字串擷取、parser、格式與占位符驗證（`extraction`） | 83 | 28 | 12 | 0 | 16 | 27 |
| 詞彙、術語與字元資料（`terminology-data`） | 27 | 3 | 4 | 0 | 8 | 12 |
| 量測與評估語料（`evaluation-corpus`） | 35 | 4 | 0 | 1 | 1 | 29 |
| zh-TW 寫作、在地化與政府規範（`zh-style-guide`） | 26 | 0 | 10 | 1 | 8 | 7 |
| 國際內容設計規範與設計系統（`content-design-guide`） | 40 | 0 | 24 | 0 | 2 | 14 |
| 地區格式、排版與無障礙（`locale-a11y`） | 19 | 5 | 5 | 0 | 0 | 9 |
| agent、編輯器與 CI 整合（`agent-ci`） | 38 | 8 | 9 | 0 | 1 | 20 |
| 供應鏈安全事件與實務（`supply-chain`） | 10 | 5 | 1 | 0 | 0 | 4 |
| 斷詞與 NLP 工具（`nlp-segmentation`） | 18 | 0 | 1 | 0 | 8 | 9 |
| 研究文獻、基準與評估方法（`research-evaluation`） | 41 | 0 | 15 | 0 | 1 | 25 |
| 授權條款（`licence-terms`） | 2 | 1 | 0 | 0 | 1 | 0 |
| 合計 | 441 | 54 | 117 | 2 | 76 | 192 |

| 授權分類 | 條目 | 意思 |
|---|---:|---|
| 可改寫（`adaptable`） | 239 | 可改寫，附出處與授權聲明 |
| 可改寫（須同授權）（`adaptable-copyleft`） | 37 | 可改寫，但衍生物須同授權（ShareAlike、GPL、MPL 等） |
| 只能引用（`citation-only`） | 73 | 只能引用出處與短句，不能複製或改寫內容 |
| 不明（`unknown`） | 92 | 授權不明，暫依只能引用處理 |

授權分類有 G16 判定時用 G16 的結果，其餘由 `redistribution` 與 SPDX id 推得。「可改寫」只表示授權允許，不表示內容適合 Formosa UX。

## 3. 更正紀錄

下表列出第二輪、第三輪改變了第一輪結論的條目。括號內是依據的工作筆記（未公開）。

| 條目 | 更正 |
|---|---|
| `alexclassroom-wordpress-zh-tw-glossary` | 原與 terminology-data 的同名 id 合併，但兩者是不同來源，改為兩個條目。 |
| `amta-2026-game-lqa` | 「無中文」已更正（verify/integration-evaluation.md B19）。 |
| `arxiv-2604-11088-guardrails` | 「隨機規則同樣提升 13.8pp」在原文不顯著（verify/integration-evaluation.md B5）。 |
| `autocorrect` | 第一輪三個 track 的處置不一（integrate、principles、principles）。依整體結論（自建小核心、規則資料化、不硬性依賴外部引擎）取 principles；可在文件中推薦搭配使用。 |
| `aws-cloudscape` | 網站授權由「不明（terms 頁 404）」更正為 AWS Site Terms（verify/licences.md C6）。 |
| `cn-tw-terms` | 兩個 track 的 SPDX 不一（MIT 與 CC-BY-SA-4.0）；程式與資料分開標示（verify/licences.md S2.18）。 |
| `corpus-discourse` | GPL-2.0 更正為 GPL-2.0-or-later（verify/licences.md C12）。每萬字串 127.2 個命中可以重現，但第一輪詞表的 17 個詞型中有 5 個是受測詞（網絡、默認、激活、視頻、登錄），152 次命中有 118 次只靠它們；排除後是每萬字串 28.5（verify/integration-evaluation.md E2）。 |
| `corpus-element` | 授權更正為三選一多重授權（verify/licences.md C12）。 |
| `corpus-jellyfin` | GPL-2.0 更正為 GPL-2.0-or-later（verify/licences.md C12）。 |
| `ey-document-manual-appendices` | 「名詞計畫與動詞規劃分用」已更正為「畫／劃依詞性選字」（verify/style-locale-content.md 第 13 項）。 |
| `fia-business-id-checksum-change` | 說明頁 URL 已找到；附件頁碼更正為 pp.1–5；通過率由「約 22%」更正為 22.00%（verify/style-locale-content.md 第 7 項）。 |
| `firefox-l10n-zh-tw` | terminology-data 原列 integrate；依 C12，copyleft 語料不放進 repo（verify/licences.md C12）。 代名詞「你」的計數由 12 更正為 0（verify/style-locale-content.md 第 2 項）。 |
| `formatjs-cli-verify` | 「可直接當修改前後閘門」已更正（verify/engines-extraction.md V8）。 |
| `frmt-benchmark` | 1.73 對 3.55 是兩種語言合計，不是中文單獨的數字（verify/integration-evaluation.md B16）。 |
| `home-assistant-translations` | 「需附 NOTICE」不成立：根目錄沒有 NOTICE 檔（verify/licences.md C12）。 |
| `ibm-carbon-live-site` | 「writing style 與 action labels 都已移除」已更正：只有 action labels 消失（verify/style-locale-content.md 第 9 項）。 |
| `ibm-carbon-website-archived` | 「須附 NOTICE」不成立：repo 沒有 NOTICE 檔（verify/licences.md C7）。 |
| `microsoft-terminology-collection` | 兩個 track 的商用欄位（unclear 與 not-allowed）衝突；依使用條款定為 not-allowed（verify/licences.md X5）。 |
| `moda-gov-digital-service-guidelines` | 第一輪把附件 3 讀成「國內沒有可參考的規範」，第二輪更正為只限易用性原則（verify/style-locale-content.md 第 4 項）。 |
| `moda-web-accessibility-guideline-2026` | 3.1.2 的檢測碼與附件頁碼已更正（verify/style-locale-content.md 第 6 項）。 |
| `moe-punctuation-handbook` | 兩個 track 的授權說法衝突，第二輪確認為 CC BY-NC-ND 2.5 台灣版（verify/licences.md X1；verify/style-locale-content.md 12a）。 |
| `mozilla-zh-tw-styleguide` | 兩個 track 的 SPDX 未統一；授權檔與 README 互相矛盾（verify/licences.md C4）。 |
| `naer-terms` | 「樂詞網下載檔採 OGDL-Taiwan-1.0」已更正：ODS 下載檔適用另一份網站宣告；OGDL 版本是 opendata.naer.edu.tw 的 CSV（verify/licences.md C1；gaps/g5-lexical-middle.md）。 |
| `openai-codex-source` | 信任條件更正為「明確標為 untrusted」（verify/integration-evaluation.md A3）。超出預算時的行為由「全部移除描述」更正為：先平均截短，只有連名稱都放不下時才全部移除（verify/integration-evaluation.md E4）。 |
| `pdis-design-system` | 推翻 第一輪「沒有公開的政府設計系統」。 |
| `regiozh-2026` | 推論過頭已更正：模型在臺灣題比人類低 22.5pp，領先中國大陸不顯著（verify/integration-evaluation.md B15）。 |
| `taiwords` | 兩個 track 的 SPDX 不一；程式與資料分開標示（verify/licences.md S2.16）。 |
| `textlint` | Node 版本限制是宣告值，不是實際限制（verify/engines-extraction.md V4）。 |
| `tree-sitter-language-pack` | 「399/426 沒有授權欄位、wheel 12 MB」已更正（verify/engines-extraction.md V6）。 |
| `twlint` | 標記率由 3.5% 更正為 1.71%（514/30,017）；UI 領域列數由 101 更正為 100（verify/competitors-lexical.md 第 6 項）。授權不是標準 Apache-2.0（verify/licences.md C10）。 |
| `ui-microcopy` | 推翻 第一輪「UI 角色與內容設計沒有 zh-TW 工具」與「B 組 23 個缺陷所有工具 0 命中」（verify/competitors-lexical.md 第 10b、10c 項）。 |
| `unihan` | 「排除的 430 字是繁簡同形」已更正：其中 284 字是常用簡體字（verify/competitors-lexical.md 第 8 項）。 |
| `vscode-loc-zh-hant` | 代名詞「你」的計數由 3 更正為 0，3 處全是「迷你」（verify/style-locale-content.md 第 2 項）。 |
| `w3c-clreq` | 「沒有 SPDX id、不得修改」已更正（verify/licences.md S1）。 |
| `webguide-gov-website-service-management-spec` | 「沒有公開的政府設計系統」已被推翻（PDIS 設計系統，verify/style-locale-content.md 第 5a 項）。授權附「不得再授權」（verify/licences.md C3 附記）。 |
| `wordpress-translate-zh-tw-glossary` | 原與 zh-tw-style 的同名 id 合併，但兩者是不同來源，改為兩個條目。 |
| `zh-tw-skills` | 兩個 track 的授權欄不一（MIT 與 null）；以 NOTICE 為準分開處理（verify/licences.md S2.17、X3）。 |
| `zhtw-mcp` | 第一輪的處置 integrate 與「詞彙層大致已解決、零誤判，可當 UI 後端」已被更正：真實 UI 語料有 3–4% 的詞彙發現，抽樣明確誤報 18%，E2 判定不可當預設後端（verify/competitors-lexical.md 第 9 項；experiments/e2-lexical.md）。 |

第一輪報告中被更正、但不屬於單一來源的數字（不再沿用）：

- 「B 組 23 個缺陷所有工具 0 命中」→ ui-microcopy 指定角色後 error 命中 10/23（`verify/competitors-lexical.md` 第 10c 項）。
- 競品能力表「4 成熟／3 部分／4 沒有」→「4／5／2」（`verify/competitors-lexical.md` 第 10a 項）。
- key 名稱角色推斷精確度 70% → 0.91 [0.83, 0.96]，嚴格標準 0.83 [0.72, 0.90]（`verify/engines-extraction.md` V11）。
- 字面值「模糊 63.2%」→ 排除測試、檢查、seed 路徑後約 45.9%（`verify/engines-extraction.md` V9）。
- 召回樣本數：Wald 近似的 97／385 → Clopper-Pearson 需 104（±10pp）／402（±5pp）（`verify/integration-evaluation.md` C2）。

## 4. 授權重點

詳細分析與授權選項見 [licensing.md](licensing.md)。這裡只列會直接影響取用的事實。

- **量測語料**：第一輪用來量誤報的「乾淨層」8 個專案共 53,332 條字串，92.9% 是 copyleft 或自訂授權，寬鬆授權只有 Zulip 的 3,809 條（7.1%）。這些字串只做內部影子語料，只公布彙總數字（`verify/licences.md` C12）。
- **可公開的「不應標記」語料候選**：VS Code 語言包（MIT）、AOSP（Apache-2.0）、Cloudscape components 字串（Apache-2.0，保留 NOTICE）、Common Voice zh-TW（CC0，其中 `taipei_city_gov.txt` 的原始授權未查）、PDIS 設計系統（MIT）。
- **國教院名詞**：ODS 下載檔適用樂詞網自己的開放宣告，不是 OGDL；要主張與 CC BY 4.0 相容，應改用 data.gov.tw 的 OGDL 版 CSV，並使用 OGDL 附件的三段顯名格式（`verify/licences.md` C1；`gaps/g5-lexical-middle.md`）。
- **只能引用**：教育部《重訂標點符號手冊》（CC BY-NC-ND 2.5 台灣版）、Microsoft 繁中風格指南 PDF 與 Terminology（使用條款）、教育部辭典（CC BY-ND 3.0 台灣版，只能原樣收錄）、Cloudscape 網站（AWS Site Terms）、Carbon 新站（IBM Terms of use）、Atlassian（ADS 授權）、Polaris 封存 repo（限 Shopify 整合用途）、Mailchimp（CC BY-NC 4.0）、WCAG 2.2（只引用成功準則編號）。
- **不可使用**：中華文化總會來源的兩岸對照表與其下游（`verify/licences.md` X3）、jieba-zh_TW 與 jieba-tw 的詞典（中研院服務條款，X4）、繁化姬詞庫（不公開）。CKIP 工具是 GPL-3.0，線上服務限學術與非營利，不能併入 Formosa UX（X4）。
- **metadata 與授權檔不一致**：carbon-website、twlint、eslint-plugin-i18next、cuimao-translator、cn-tw-terms。以授權原文為準，不能只看 SPDX 欄或套件欄位（`verify/licences.md` 新風險 6）。
- **zhtw-mcp**：MIT，但有 55 條規則（src:deaitone 45 條、src:voiceguard 10 條）的上游涉及 CC BY-SA（deaitone 的上游對應是推斷），且沒有列在第三方聲明中。

## 5. 各類來源一覽

授權欄是 SPDX id；「—」表示沒有可用的 SPDX id，細節見 JSON 的 `license_note`。版本、commit、查證日期與證據都在 [sources.json](sources.json)。

### 中文與 zh-TW 檢查、轉換工具（26）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [cvl-for-office](https://github.com/amlzq/cvl-for-office) | `amlzq-cvl-for-office` | MIT | 可改寫 | 不應採用 |
| [AutoCorrect](https://github.com/huacnlee/autocorrect) | `autocorrect` | MIT | 可改寫 | 借鑑原則 |
| [tw-word-police (Chrome extension)](https://github.com/Charonyuu/tw-word-police) | `charonyuu-tw-word-police` | MIT | 可改寫 | 僅供參考 |
| [doc_proofread](https://github.com/cormort/doc_proofread) | `cormort-doc-proofread` | — | 只能引用 | 僅供參考 |
| [zh-lint (@digitalby/locale-lint)](https://github.com/digitalby/zh-lint) | `digitalby-zh-lint` | MIT | 可改寫 | 借鑑原則 |
| [WinstonBot](https://github.com/elvisdragonmao/WinstonBot) | `elvisdragonmao-winstonbot` | Apache-2.0 | 可改寫 | 不應採用 |
| [g0v/style-guide](https://github.com/g0v/style-guide) | `g0v-style-guide` | MIT | 可改寫 | 不應採用 |
| [han-script-lint (Open VSX)](https://open-vsx.org/extension/lanternbay/han-script-lint) | `han-script-lint-openvsx` | MIT | 可改寫 | 不應採用 |
| [lint-md](https://github.com/lint-md/lint-md) | `lint-md` | MIT | 可改寫 | 不應採用 |
| [traditional-chinese-lint](https://github.com/MilesChou/traditional-chinese-lint) | `mileschou-traditional-chinese-lint` | MIT | 可改寫 | 不應採用 |
| [opencc-js (OpenCC tw-to-twp baseline)](https://github.com/nk2028/opencc-js) | `opencc-js-baseline` | MIT | 可改寫 | 僅供參考 |
| [pangu.js](https://github.com/vinta/pangu.js) | `pangu-js` | MIT | 可改寫 | 僅供參考 |
| [che-cn2tw-mcp](https://github.com/PsychQuant/che-cn2tw-mcp) | `psychquant-che-cn2tw-mcp` | MIT | 不明 | 不應採用 |
| [zhtw (rajatim)](https://github.com/rajatim/zhtw) | `rajatim-zhtw` | MIT | 可改寫 | 借鑑原則 |
| [chinese-locale-and-orthography](https://github.com/seventhmoon/chinese-locale-and-orthography) | `seventhmoon-chinese-locale-and-orthography` | MIT | 可改寫 | 借鑑原則 |
| [textlint-rule-zh-* (npm)](https://www.npmjs.com/package/textlint-rule-zh-core) | `textlint-rule-zh-family` | — | 不明 | 不應採用 |
| [TWLint (@termdock/twlint)](https://github.com/Termdock-dev/twlint) | `twlint` | LicenseRef-twlint-modified-Apache | 不明 | 借鑑原則 |
| [twlint (HCYT, archived)](https://github.com/HCYT/twlint) | `twlint-hcyt-archived` | — | 不明 | 不應採用 |
| [TWLinter](https://github.com/TakalaWang/twlinter) | `twlinter` | MIT | 可改寫 | 僅供參考 |
| [ui-microcopy (Claude Code skill + zh-TW/en/ja UI string linter)](https://github.com/KoukeNeko/ui-microcopy) | `ui-microcopy` | — | 只能引用 | 借鑑原則 |
| [zh-style-mcp](https://pypi.org/project/zh-style-mcp/) | `zh-style-mcp` | MIT | 可改寫 | 僅供參考 |
| [zh-tw-lint (endfew-ai)](https://github.com/endfew-ai/zh-tw-lint) | `zh-tw-lint` | MIT | 可改寫 | 不應採用 |
| [繁化姬 zhconvert.org (online conversion API)](https://zhconvert.org/) | `zhconvert-fanhuaji` | — | 只能引用 | 不應採用 |
| [zhlint](https://github.com/zhlint-project/zhlint) | `zhlint` | MIT | 可改寫 | 僅供參考 |
| [zhtw-guard](https://github.com/zzoraemon043/zhtw-guard) | `zhtw-guard` | MIT | 可改寫 | 借鑑原則 |
| [zhtw-mcp](https://github.com/sysprog21/zhtw-mcp) | `zhtw-mcp` | MIT | 可改寫 | 僅供參考 |

### 其他語言的 UI 文案與語系檔檢查器（3）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [i18n fr-CA Lint (Quebec Bill 96)](https://marketplace.visualstudio.com/items?itemName=ReadyStack.i18n-fr-ca-bill96-lint) | `fr-ca-bill96-lint` | — | 不明 | 僅供參考 |
| [l10n-lint](https://pypi.org/project/l10n-lint/) | `l10n-lint` | GPL-3.0-or-later | 可改寫（須同授權） | 借鑑原則 |
| [Microcopy Fixer (Chrome extension)](https://chromewebstore.google.com/detail/odbfmjhkaajnpkdfbppmldfppmfmhdcb) | `microcopy-fixer` | — | 只能引用 | 僅供參考 |

### TMS／CAT 品質檢查（14）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [crowdin-community/qa-checks](https://github.com/crowdin-community/qa-checks) | `crowdin-community-qa-checks` | MIT | 可改寫 | 僅供參考 |
| [Crowdin QA checks, custom QA checks and AI QA (documentation)](https://support.crowdin.com/project-settings/qa-checks/) | `crowdin-qa` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Lokalise QA checks, Vantage editor and AI LQA (documentation)](https://docs.lokalise.com/en/articles/2564656-qa-checks) | `lokalise-qa` | — | 只能引用 | 僅供參考 |
| [memoQ QA settings (documentation)](https://docs.memoq.com/current/en/Workspace/edit-qa-settings.html) | `memoq-qa` | — | 只能引用 | 僅供參考 |
| [Okapi CheckMate / Quality Check Step](https://okapiframework.org/wiki/index.php/CheckMate_-_Quality_Check_Configuration) | `okapi-checkmate` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Phrase TMS QA, Phrase Strings QA and Phrase QPS (documentation)](https://support.phrase.com/hc/en-us/articles/5709703799324-Quality-Assurance-QA-TMS) | `phrase-qa` | — | 只能引用 | 僅供參考 |
| [Pontoon translation checks](https://github.com/mozilla/pontoon) | `pontoon-checks` | BSD-3-Clause | 可改寫 | 僅供參考 |
| [Smartling quality checks and LQA Agent (documentation)](https://help.smartling.com/en-us/articles/16965728-quality-checks-on-your-work) | `smartling-qc` | — | 只能引用 | 僅供參考 |
| [Trados Studio QA Checker 3.0](https://docs.rws.com/en-US/sdl-trados-studio-783545/specifying-settings-for-qa-checker-359765) | `trados-qa-checker` | — | 只能引用 | 僅供參考 |
| [Transifex translation checks, TQI and lexiQA integration (documentation)](https://help.transifex.com/en/articles/6241794-setting-translation-checks) | `transifex-checks` | — | 只能引用 | 僅供參考 |
| [translate-toolkit pofilter checks](https://github.com/translate/translate) | `translate-toolkit` | GPL-3.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [Verifika QA (desktop help)](https://e-verifika.com/checks_in_detail) | `verifika` | — | 只能引用 | 僅供參考 |
| [Weblate quality checks and AI quality evaluation add-on](https://docs.weblate.org/en/latest/user/checks.html) | `weblate-checks` | GPL-3.0-or-later | 可改寫（須同授權） | 借鑑原則 |
| [ApSIC Xbench 3.0 QA (documentation)](https://docs.xbench.net/user-guide/work-qa-features/) | `xbench` | — | 只能引用 | 僅供參考 |

### 通用文字 lint 引擎與規則套件（31）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [alex](https://github.com/get-alex/alex) | `alex` | MIT | 可改寫 | 不應採用 |
| [CSpell](https://github.com/streetsidesoftware/cspell) | `cspell` | MIT | 可改寫 | 借鑑原則 |
| [Harper](https://github.com/Automattic/harper) | `harper` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [LanguageTool](https://github.com/languagetool-org/languagetool) | `languagetool` | LGPL-2.1 | 可改寫（須同授權） | 不應採用 |
| [lychee](https://github.com/lycheeverse/lychee) | `lychee` | Apache-2.0 OR MIT | 可改寫 | 不應採用 |
| [moz-fluent-linter](https://github.com/mozilla-l10n/moz-fluent-linter) | `moz-fluent-linter` | MPL-2.0 | 可改寫（須同授權） | 借鑑原則 |
| [prh (proofreading helper dictionary format)](https://github.com/prh/prh) | `prh` | MIT | 可改寫 | 借鑑原則 |
| [proselint](https://github.com/amperser/proselint) | `proselint` | BSD-3-Clause | 可改寫 | 不應採用 |
| [sentence-splitter](https://github.com/textlint-rule/sentence-splitter) | `sentence-splitter` | MIT | 可改寫 | 僅供參考 |
| [textlint](https://github.com/textlint/textlint) | `textlint` | MIT | 可改寫 | 借鑑原則 |
| [textlint-filter-rule-comments](https://github.com/textlint/textlint-filter-rule-comments) | `textlint-filter-rule-comments` | MIT | 可改寫 | 僅供參考 |
| [@textlint-ja/textlint-rule-preset-ai-writing](https://github.com/textlint-ja/textlint-rule-preset-ai-writing) | `textlint-ja-ai-writing` | MIT | 可改寫 | 借鑑原則 |
| [textlint-rule-preset-JTF-style](https://github.com/textlint-ja/textlint-rule-preset-JTF-style) | `textlint-ja-jtf-style` | MIT | 可改寫 | 借鑑原則 |
| [textlint-rule-preset-ja-technical-writing](https://github.com/textlint-ja/textlint-rule-preset-ja-technical-writing) | `textlint-ja-technical-writing` | MIT | 可改寫 | 借鑑原則 |
| [textlint-plugin-json (npm)](https://www.npmjs.com/package/textlint-plugin-json) | `textlint-plugin-json` | MIT | 可改寫 | 不應採用 |
| [textlint-plugin-jsx](https://github.com/hata6502/textlint-plugin-jsx) | `textlint-plugin-jsx` | MIT | 可改寫 | 不應採用 |
| [textlint-rule-prh](https://github.com/textlint-rule/textlint-rule-prh) | `textlint-rule-prh` | MIT | 可改寫 | 借鑑原則 |
| [textlint-rule-preset-zh-technical-writing](https://github.com/darkyzhou/textlint-rule-preset-zh-technical-writing) | `textlint-zh-technical-writing` | MIT | 可改寫 | 不應採用 |
| [typos](https://github.com/crate-ci/typos) | `typos` | MIT OR Apache-2.0 | 可改寫 | 借鑑原則 |
| [Vale](https://github.com/vale-cli/vale) | `vale` | MIT | 可改寫 | 借鑑原則 |
| [jdkato/vale Docker image](https://hub.docker.com/r/jdkato/vale) | `vale-docker-image` | MIT | 可改寫 | 僅供參考 |
| [Vale documentation (docs.vale.sh, llms-full.txt export)](https://docs.vale.sh/llms-full.txt) | `vale-docs` | — | 不明 | 僅供參考 |
| [vale-espanol (Vale package Espanol)](https://github.com/juanfranbrv/vale-espanol) | `vale-espanol` | MIT | 可改寫 | 借鑑原則 |
| [Vale Formats package (CI output templates)](https://github.com/vale-cli/Formats) | `vale-formats` | MIT | 可改寫 | 僅供參考 |
| [Vale Google style (ex errata-ai/Google)](https://github.com/vale-cli/Google) | `vale-google` | MIT | 可改寫 | 不應採用 |
| [Microcopy (Vale style package for UI text)](https://github.com/jdkato/microcopy) | `vale-microcopy` | MIT | 可改寫 | 借鑑原則 |
| [Vale Microsoft style (ex errata-ai/Microsoft)](https://github.com/vale-cli/Microsoft) | `vale-microsoft` | MIT | 可改寫 | 借鑑原則 |
| [Vale package library (vale-cli/packages)](https://github.com/vale-cli/packages) | `vale-packages-library` | — | 不明 | 僅供參考 |
| [vale (PyPI wrapper)](https://pypi.org/project/vale/) | `vale-pypi-wrapper` | MIT | 可改寫 | 不應採用 |
| [Weblate locale_lint](https://github.com/WeblateOrg/locale_lint) | `weblate-locale-lint` | GPL-3.0-or-later | 可改寫（須同授權） | 不應採用 |
| [write-good](https://github.com/btford/write-good) | `write-good` | MIT | 可改寫 | 不應採用 |

### AI agent skill 與提示詞套件（28）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [zh-tw-humanizer (acchuang)](https://github.com/acchuang/zh-tw-humanizer) | `acchuang-zh-tw-humanizer` | MIT | 可改寫 | 借鑑原則 |
| [de-ai-tone](https://github.com/allenloves/de-ai-tone) | `allenloves-de-ai-tone` | CC-BY-SA-4.0 | 可改寫（須同授權） | 不應採用 |
| [voice-guard-zhtw](https://github.com/av8d-levelup/voice-guard-zhtw) | `av8d-levelup-voice-guard-zhtw` | MIT | 可改寫 | 僅供參考 |
| [blader/humanizer](https://github.com/blader/humanizer) | `blader-humanizer` | MIT | 可改寫 | 借鑑原則 |
| [anti-ai-rhetoric-lint](https://github.com/chaosbeagle/anti-ai-rhetoric-lint) | `chaosbeagle-anti-ai-rhetoric-lint` | MIT | 可改寫 | 僅供參考 |
| [governed-glossary](https://github.com/chencyr/governed-glossary) | `chencyr-governed-glossary` | MIT | 可改寫 | 借鑑原則 |
| [toss-ux-writing-skill](https://github.com/claudianus/toss-ux-writing-skill) | `claudianus-toss-ux-writing-skill` | MIT | 可改寫 | 借鑑原則 |
| [ux-writing-skill (content-designer)](https://github.com/content-designer/ux-writing-skill) | `content-designer-ux-writing-skill` | MIT | 可改寫 | 借鑑原則 |
| [iso-24495-skill](https://github.com/danyuchn/iso-24495-skill) | `danyuchn-iso-24495-skill` | MIT | 可改寫 | 借鑑原則 |
| [vn-ux-writing-skill](https://github.com/duy211099/vn-ux-writing-skill) | `duy211099-vn-ux-writing-skill` | MIT | 可改寫 | 僅供參考 |
| [gemini-cli string-reviewer skill](https://github.com/google-gemini/gemini-cli/blob/main/.gemini/skills/string-reviewer/SKILL.md) | `gemini-cli-string-reviewer` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Humanizer-zh-TW](https://github.com/kevintsai1202/Humanizer-zh-TW) | `kevintsai1202-humanizer-zh-tw` | MIT | 不明 | 不應採用 |
| [stop-slop-zh-tw](https://github.com/kevintsengtw/stop-slop-zh-tw) | `kevintsengtw-stop-slop-zh-tw` | CC-BY-SA-4.0 | 可改寫（須同授權） | 不應採用 |
| [tw-writing (Agent Skill)](https://github.com/kirinlin/tw-writing) | `kirinlin-tw-writing` | MIT | 可改寫 | 借鑑原則 |
| [zh-tw-writing (LCY000)](https://github.com/LCY000/zh-tw-writing) | `lcy000-zh-tw-writing` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [localization-tw (Claude Code skill)](https://github.com/Qmo37/localization-tw) | `localization-tw` | — | 只能引用 | 不應採用 |
| [taiwan-translate-skill](https://github.com/Moksa1123/taiwan-translate-skill) | `moksa1123-taiwan-translate-skill` | MIT | 不明 | 借鑑原則 |
| [Formosa Humanizer](https://github.com/nagameTW/formosa-humanizer) | `nagametw-formosa-humanizer` | MIT | 可改寫 | 不應採用 |
| [tw-chinese-copywriting-skill](https://github.com/NCNU-OpenSource/tw-chinese-copywriting-skill) | `ncnu-opensource-tw-chinese-copywriting-skill` | — | 只能引用 | 不應採用 |
| [UX-writing-skill (OOOOuyang)](https://github.com/OOOOuyang/UX-writing-skill) | `ooooouyang-ux-writing-skill` | MIT | 可改寫 | 借鑑原則 |
| [speak-human-tw](https://github.com/Raymondhou0917/speak-human-tw) | `raymondhou0917-speak-human-tw` | MIT | 可改寫 | 不應採用 |
| [asd-ste100-zh-tw](https://github.com/rong-io/asd-ste100-zh-tw) | `rong-io-asd-ste100-zh-tw` | MIT | 可改寫 | 借鑑原則 |
| [writing-humanizer](https://github.com/shyuan/writing-humanizer) | `shyuan-writing-humanizer` | MIT | 可改寫 | 僅供參考 |
| [taiwanizer (支語警察)](https://github.com/Hans-Hanlin/taiwanizer) | `taiwanizer` | MIT | 可改寫 | 借鑑原則 |
| [japanese-ux-writing-skill](https://github.com/tanakaisworking/japanese-ux-writing-skill) | `tanakaisworking-japanese-ux-writing-skill` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [baihua](https://github.com/tedliou/baihua) | `tedliou-baihua` | MIT | 可改寫 | 不應採用 |
| [tzengyuxio/skills (humanize, dewesternise)](https://github.com/tzengyuxio/skills) | `tzengyuxio-skills` | MIT | 可改寫 | 僅供參考 |
| [zh-tw-skills (cookieeeee1014)](https://github.com/cookieeeee1014/zh-tw-skills) | `zh-tw-skills` | MIT | 可改寫 | 僅供參考 |

### 字串擷取、parser、格式與占位符驗證（83）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [Android Lint HardcodedValuesDetector](https://android.googlesource.com/platform/tools/base/+/refs/heads/mirror-goog-studio-main/lint/libs/lint-checks/src/main/java/com/android/tools/lint/checks/HardcodedValuesDetector.kt) | `android-lint-hardcodedtext` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [Android string resources guide](https://developer.android.com/guide/topics/resources/string-resource) | `android-string-resources` | — | 不明 | 僅供參考 |
| [@angular/compiler parseTemplate](https://github.com/angular/angular) | `angular-compiler` | MIT | 可改寫 | 直接整合 |
| [Apple String Catalog docs](https://developer.apple.com/documentation/xcode/localizing-and-varying-text-with-a-string-catalog) | `apple-string-catalog` | — | 只能引用 | 僅供參考 |
| [Application Resource Bundle specification](https://github.com/google/app-resource-bundle/wiki/ApplicationResourceBundleSpecification) | `arb-spec` | Apache-2.0 | 可改寫 | 僅供參考 |
| [ast-grep](https://github.com/ast-grep/ast-grep) | `ast-grep` | MIT | 可改寫 | 直接整合 |
| [@babel/parser](https://github.com/babel/babel) | `babel-parser` | MIT | 可改寫 | 直接整合 |
| [CLDR language plural rules](https://www.unicode.org/cldr/charts/latest/supplemental/language_plural_rules.html) | `cldr-plural-rules` | — | 不明 | 僅供參考 |
| [compare-locales](https://github.com/mozilla/compare-locales) | `compare-locales` | MPL-2.0 | 可改寫（須同授權） | 僅供參考 |
| [dot-properties](https://github.com/eemeli/dot-properties) | `dot-properties` | MIT | 可改寫 | 不應採用 |
| [yaml (eemeli)](https://github.com/eemeli/yaml) | `eemeli-yaml` | ISC | 可改寫 | 直接整合 |
| [eslint-plugin-formatjs](https://github.com/formatjs/formatjs/tree/main/packages/eslint-plugin-formatjs) | `eslint-plugin-formatjs` | MIT | 可改寫 | 借鑑原則 |
| [eslint-plugin-i18next](https://github.com/edvardchen/eslint-plugin-i18next) | `eslint-plugin-i18next` | MIT | 可改寫 | 借鑑原則 |
| [@intlify/eslint-plugin-vue-i18n](https://github.com/intlify/eslint-plugin-vue-i18n) | `eslint-plugin-vue-i18n` | MIT | 可改寫 | 借鑑原則 |
| [fast-xml-parser](https://github.com/NaturalIntelligence/fast-xml-parser) | `fast-xml-parser` | MIT | 可改寫 | 不應採用 |
| [Project Fluent spec](https://github.com/projectfluent/fluent) | `fluent-spec` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Fluent syntax (fluent.js @fluent/syntax, python fluent.syntax)](https://github.com/projectfluent/fluent.js) | `fluent-syntax` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [formatjs CLI verify (native formatjs_cli / @formatjs/cli)](https://github.com/formatjs/formatjs/tree/main/crates/formatjs_cli) | `formatjs-cli-verify` | MIT | 可改寫 | 直接整合 |
| [gettext-parser](https://github.com/smhg/gettext-parser) | `gettext-parser` | MIT | 可改寫 | 直接整合 |
| [GNU gettext (xgettext, msgfmt)](https://www.gnu.org/software/gettext/) | `gnu-gettext` | GPL-3.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [GNU gettext manual (PO, plural forms)](https://www.gnu.org/software/gettext/manual/html_node/PO-Files.html) | `gnu-gettext-manual` | — | 不明 | 僅供參考 |
| [Herb (HTML+ERB parser)](https://github.com/marcoroth/herb) | `herb` | MIT | 可改寫 | 直接整合 |
| [i18n-ally](https://github.com/lokalise/i18n-ally) | `i18n-ally` | MIT | 可改寫 | 僅供參考 |
| [i18n-tasks](https://github.com/glebm/i18n-tasks) | `i18n-tasks` | MIT | 可改寫 | 僅供參考 |
| [i18next-cli](https://github.com/i18next/i18next-cli) | `i18next-cli` | MIT | 可改寫 | 借鑑原則 |
| [i18next JSON v4 format and plurals docs](https://www.i18next.com/misc/json-format) | `i18next-docs` | — | 不明 | 僅供參考 |
| [i18next-parser](https://github.com/i18next/i18next-parser) | `i18next-parser` | MIT | 可改寫 | 不應採用 |
| [ICU (MessageFormat, MF2 status)](https://github.com/unicode-org/icu) | `icu` | Unicode-3.0 | 可改寫 | 僅供參考 |
| [@formatjs/icu-messageformat-parser](https://github.com/formatjs/formatjs/tree/main/packages/icu-messageformat-parser) | `icu-messageformat-parser` | MIT | 可改寫 | 直接整合 |
| [Java SE 21 Properties and MessageFormat Javadoc](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Properties.html) | `java-properties-messageformat` | — | 不明 | 僅供參考 |
| [javaproperties](https://github.com/jwodder/javaproperties) | `javaproperties` | MIT | 可改寫 | 直接整合 |
| [jproperties](https://github.com/Tblue/python-jproperties) | `jproperties` | BSD-3-Clause | 不明 | 不應採用 |
| [js-yaml](https://github.com/nodeca/js-yaml) | `js-yaml` | MIT | 可改寫 | 不應採用 |
| [jsonc-parser](https://github.com/microsoft/node-jsonc-parser) | `jsonc-parser` | MIT | 可改寫 | 直接整合 |
| [Lingui (js-lingui)](https://github.com/lingui/js-lingui) | `lingui` | MIT | 可改寫 | 借鑑原則 |
| [eslint-plugin-lingui](https://github.com/lingui/eslint-plugin) | `lingui-eslint-plugin` | MIT | 可改寫 | 借鑑原則 |
| [xliff (locize)](https://github.com/locize/xliff) | `locize-xliff` | MIT | 可改寫 | 不應採用 |
| [lxml](https://github.com/lxml/lxml) | `lxml` | BSD-3-Clause | 可改寫 | 僅供參考 |
| [magic-string](https://github.com/Rich-Harris/magic-string) | `magic-string` | MIT | 可改寫 | 直接整合 |
| [messageformat (MF2 JS)](https://github.com/messageformat/messageformat) | `messageformat-js` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Unicode MessageFormat 2 (message-format-wg)](https://github.com/unicode-org/message-format-wg) | `mf2-spec` | — | 只能引用 | 僅供參考 |
| [moz.l10n](https://github.com/mozilla/moz-l10n) | `moz-l10n` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [Microsoft .resx documentation](https://learn.microsoft.com/en-us/dotnet/core/extensions/create-resource-files) | `ms-resx` | — | 不明 | 僅供參考 |
| [OASIS XLIFF 1.2 / 2.1 / 2.2](https://www.oasis-open.org/committees/tc_home.php?wg_abbrev=xliff) | `oasis-xliff` | — | 不明 | 僅供參考 |
| [Opengrep](https://github.com/opengrep/opengrep) | `opengrep` | LGPL-2.1 | 可改寫（須同授權） | 不應採用 |
| [oxc / oxc-parser](https://github.com/oxc-project/oxc) | `oxc` | MIT | 可改寫 | 直接整合 |
| [pofile](https://github.com/rubenv/pofile) | `pofile` | MIT | 可改寫 | 不應採用 |
| [polib](https://github.com/izimobil/polib) | `polib` | MIT | 可改寫 | 直接整合 |
| [Babel (Python)](https://github.com/python-babel/babel) | `python-babel` | BSD-3-Clause | 可改寫 | 僅供參考 |
| [PyYAML](https://pyyaml.org/) | `pyyaml` | MIT | 可改寫 | 不應採用 |
| [Rails Internationalization guide](https://guides.rubyonrails.org/i18n.html) | `rails-i18n-guide` | — | 不明 | 僅供參考 |
| [ruamel.yaml](https://pypi.org/project/ruamel.yaml/) | `ruamel-yaml` | MIT | 可改寫 | 直接整合 |
| [Semgrep CE](https://github.com/semgrep/semgrep) | `semgrep` | LGPL-2.1 | 可改寫（須同授權） | 不應採用 |
| [semgrep-rules](https://github.com/semgrep/semgrep-rules) | `semgrep-rules` | — | 只能引用 | 不應採用 |
| [svelte/compiler](https://github.com/sveltejs/svelte) | `svelte-compiler` | MIT | 可改寫 | 直接整合 |
| [@swc/core](https://github.com/swc-project/swc) | `swc` | Apache-2.0 | 可改寫 | 僅供參考 |
| [TC39 Intl.MessageFormat proposal](https://github.com/tc39/proposal-intl-messageformat) | `tc39-intl-messageformat` | MIT | 可改寫 | 僅供參考 |
| [Weblate translation-finder](https://github.com/WeblateOrg/translation-finder) | `translation-finder` | GPL-3.0 | 可改寫（須同授權） | 借鑑原則 |
| [tree-sitter (runtime)](https://github.com/tree-sitter/tree-sitter) | `tree-sitter` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-angular](https://github.com/dlvandenberg/tree-sitter-angular) | `tree-sitter-angular` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-blade](https://github.com/EmranMR/tree-sitter-blade) | `tree-sitter-blade` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-dart](https://github.com/UserNobody14/tree-sitter-dart) | `tree-sitter-dart` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-embedded-template (ERB/EJS)](https://github.com/tree-sitter/tree-sitter-embedded-template) | `tree-sitter-embedded-template` | MIT | 可改寫 | 借鑑原則 |
| [tree-sitter-fluent](https://github.com/tree-sitter/tree-sitter-fluent) | `tree-sitter-fluent` | MIT | 可改寫 | 僅供參考 |
| [tree-sitter-htmldjango](https://github.com/interdependence/tree-sitter-htmldjango) | `tree-sitter-htmldjango` | MIT | 可改寫 | 不應採用 |
| [tree-sitter-jinja (cathaysia)](https://github.com/cathaysia/tree-sitter-jinja) | `tree-sitter-jinja-cathaysia` | Apache-2.0 | 可改寫 | 不應採用 |
| [tree-sitter-jinja2 (dbt-labs)](https://github.com/dbt-labs/tree-sitter-jinja2) | `tree-sitter-jinja2-dbt` | Apache-2.0 | 可改寫 | 不應採用 |
| [tree-sitter-jinja2 (Goldziher fork)](https://github.com/Goldziher/tree-sitter-jinja2) | `tree-sitter-jinja2-goldziher` | Apache-2.0 | 可改寫 | 不應採用 |
| [tree-sitter-json](https://github.com/tree-sitter/tree-sitter-json) | `tree-sitter-json` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-kotlin (fwcd)](https://github.com/fwcd/tree-sitter-kotlin) | `tree-sitter-kotlin` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-language-pack](https://github.com/xberg-io/tree-sitter-language-pack) | `tree-sitter-language-pack` | MIT | 可改寫 | 僅供參考 |
| [tree-sitter-po](https://github.com/tree-sitter-grammars/tree-sitter-po) | `tree-sitter-po` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-properties](https://github.com/tree-sitter-grammars/tree-sitter-properties) | `tree-sitter-properties` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-svelte (tree-sitter-grammars)](https://github.com/tree-sitter-grammars/tree-sitter-svelte) | `tree-sitter-svelte-grammars` | MIT | 可改寫 | 僅供參考 |
| [tree-sitter-svelte (Himujjal)](https://github.com/Himujjal/tree-sitter-svelte) | `tree-sitter-svelte-himujjal` | MIT | 可改寫 | 僅供參考 |
| [tree-sitter-swift](https://github.com/alex-pinkus/tree-sitter-swift) | `tree-sitter-swift` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-typescript (TSX)](https://github.com/tree-sitter/tree-sitter-typescript) | `tree-sitter-typescript` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-vue (tree-sitter-grammars)](https://github.com/tree-sitter-grammars/tree-sitter-vue) | `tree-sitter-vue-grammars` | MIT | 可改寫 | 借鑑原則 |
| [tree-sitter-vue (ikatyang)](https://github.com/ikatyang/tree-sitter-vue) | `tree-sitter-vue-ikatyang` | MIT | 可改寫 | 不應採用 |
| [tree-sitter-xml](https://github.com/tree-sitter-grammars/tree-sitter-xml) | `tree-sitter-xml` | MIT | 可改寫 | 直接整合 |
| [tree-sitter-yaml](https://github.com/tree-sitter-grammars/tree-sitter-yaml) | `tree-sitter-yaml` | MIT | 可改寫 | 直接整合 |
| [@vue/compiler-sfc](https://github.com/vuejs/core) | `vue-compiler-sfc` | MIT | 可改寫 | 直接整合 |
| [vue-i18n message syntax](https://vue-i18n.intlify.dev/guide/essentials/syntax.html) | `vue-i18n` | MIT | 可改寫 | 僅供參考 |

### 詞彙、術語與字元資料（27）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [WordPress zh_TW glossary (台灣漢文資訊字彙英漢對照表)](https://github.com/alexclassroom/WordPress-zh_TW-Glossary) | `alexclassroom-wordpress-zh-tw-glossary` | — | 只能引用 | 僅供參考 |
| [中華語文知識庫 兩岸差異用詞 and g0v/moedict-data-csld](https://www.chinese-linguipedia.org/search_difference.html) | `chinese-linguipedia-csld` | — | 只能引用 | 不應採用 |
| [Chinese-Vocabulary-Radar (source of the 中國用語雷達 Chrome extension)](https://github.com/ARON-HACK/Chinese-Vocabulary-Radar) | `chinese-vocabulary-radar` | MIT | 可改寫 | 僅供參考 |
| [cn-tw-terms](https://github.com/Zhang-RenWen/cn-tw-terms) | `cn-tw-terms` | MIT AND CC-BY-SA-4.0 | 可改寫（須同授權） | 僅供參考 |
| [g0v/moedict-data (JSON conversion of the MoE revised dictionary)](https://github.com/g0v/moedict-data) | `g0v-moedict-data` | — | 不明 | 不應採用 |
| [l10n.tw 詞彙對照表](https://hackmd.io/@l10n-tw/glossaries) | `l10n-tw-glossary` | — | 不明 | 僅供參考 |
| [McBopomofo phrase frequency list (phrase.occ)](https://github.com/openvanilla/McBopomofo/blob/master/Source/Data/phrase.occ) | `mcbopomofo-phrase-occ` | MIT | 可改寫 | 直接整合 |
| [MediaWiki core ZhConversion.php (zh conversion tables)](https://github.com/wikimedia/mediawiki/blob/master/includes/Languages/Data/ZhConversion.php) | `mediawiki-zhconversion` | GPL-2.0-or-later | 可改寫（須同授權） | 不應採用 |
| [Microsoft Language Resources (given-list URL)](https://www.microsoft.com/en-us/language) | `microsoft-language-resources-portal` | — | 不明 | 不應採用 |
| [Microsoft Terminology Collection (TBX export)](https://download.microsoft.com/download/b/2/d/b2db7a7c-8d33-47f3-b2c1-ee5e6445cf45/MicrosoftTermCollection.zip) | `microsoft-terminology-collection` | — | 只能引用 | 僅供參考 |
| [數位發展部雙語詞彙 (moda bilingual glossary)](https://data.gov.tw/dataset/165203) | `moda-bilingual-glossary` | OGDL-Taiwan-1.0 | 可改寫 | 不應採用 |
| [教育部《國語辭典簡編本》(MoE Concised Mandarin Dictionary)](https://dict.concised.moe.edu.tw/) | `moe-dict-concised` | — | 不明 | 僅供參考 |
| [教育部《重編國語辭典修訂本》(MoE Revised Mandarin Dictionary)](https://dict.revised.moe.edu.tw/) | `moe-dict-revised` | — | 不明 | 僅供參考 |
| [財政部 電子發票實施作業要點 and 電子發票應用 API 規格](https://law-out.mof.gov.tw/LawContent.aspx?id=FL041411) | `mof-einvoice-rules-and-api-spec` | — | 不明 | 借鑑原則 |
| [Mozilla l10n terminology (TBX, zh-TW and zh-CN)](https://pontoon.mozilla.org/terminology/zh-TW.v2.tbx) | `mozilla-terminology` | MPL-2.0 | 可改寫（須同授權） | 借鑑原則 |
| [樂詞網 custom data: 01 兩岸常用詞語對照表 (DOCX) and 兩岸一般名詞對照 (XLSX)](https://terms.naer.edu.tw/download/10/) | `naer-cross-strait-common-words` | — | 不明 | 不應採用 |
| [國家教育研究院 OGDL 版名詞資料（data.gov.tw 15275、15284、15406、15416 的 CSV）](https://opendata.naer.edu.tw/) | `naer-ogdl-csv` | OGDL-Taiwan-1.0 | 可改寫 | 直接整合 |
| [國家教育研究院樂詞網 academic and cross-strait term sets (計算機, 通信, 資訊, 電子計算機)](https://terms.naer.edu.tw/download/) | `naer-terms` | — | 不明 | 僅供參考 |
| [OpenCC (Open Chinese Convert) TW phrase dictionaries](https://github.com/BYVoid/OpenCC) | `opencc` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [cn2tw4programmer](https://github.com/pjchender/cn2tw4programmer) | `pjchender-cn2tw4programmer` | — | 只能引用 | 不應採用 |
| [StopChLang_Dictionary (word list behind the 支語檢查器 Chrome extension)](https://github.com/AKuKu-Taiwan/StopChLang_Dictionary) | `stopchlang-dictionary` | MIT | 可改寫 | 僅供參考 |
| [TaiWords](https://github.com/jimmyhusaas/taiwords) | `taiwords` | MIT AND CC-BY-SA-4.0 | 可改寫（須同授權） | 僅供參考 |
| [TOCFL 華語八千詞 and successor TBCL 華語文詞表 2026 修訂版](https://tocfl.edu.tw/tocfl/index.php/exam/download) | `tocfl-8000-tbcl` | — | 只能引用 | 僅供參考 |
| [Unicode Unihan database](https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip) | `unihan` | Unicode-3.0 | 可改寫 | 直接整合 |
| [Wikidata Lexemes (Chinese)](https://www.wikidata.org/wiki/Wikidata:Lexicographical_data) | `wikidata-lexemes-zh` | CC0-1.0 | 可改寫 | 不應採用 |
| [WordPress Translate zh-tw glossary](https://translate.wordpress.org/locale/zh-tw/default/glossary/) | `wordpress-translate-zh-tw-glossary` | — | 不明 | 僅供參考 |
| [Chinese Wikipedia Module:CGroup/IT (public conversion group for IT terms)](https://zh.wikipedia.org/wiki/Module:CGroup/IT) | `zhwp-cgroup-it` | CC-BY-SA-4.0 | 可改寫（須同授權） | 借鑑原則 |

### 量測與評估語料（35）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [AOSP platform/frameworks/base core strings values-zh-rTW / values-zh-rCN](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/res/res/values-zh-rTW/strings.xml) | `aosp-zh-rtw-strings` | Apache-2.0 | 可改寫 | 直接整合 |
| [Chromium generated_resources_zh-TW.xtb](https://github.com/chromium/chromium) | `chromium-zh-tw-xtb` | BSD-3-Clause | 可改寫 | 僅供參考 |
| [Cloudscape components 的 zh-TW i18n 字串（all.zh-TW.json）](https://github.com/cloudscape-design/components) | `cloudscape-components-zh-tw-strings` | Apache-2.0 | 可改寫 | 直接整合 |
| [Common Voice zh-TW sentence corpus](https://github.com/common-voice/common-voice/tree/main/server/data/zh-TW) | `common-voice-zh-tw` | CC0-1.0 | 可改寫 | 直接整合 |
| [Bitwarden web zh_TW messages.json](https://github.com/bitwarden/clients/blob/1e6746154aa9ce16bb5249e78b7c54b337a9a5d3/apps/web/src/locales/zh_TW/messages.json) | `corpus-bitwarden` | — | 不明 | 僅供參考 |
| [Cal.com zh-TW common.json](https://github.com/calcom/cal.com/blob/ae027bb70e694e2d2c44569f398d6cbcee0389b1/packages/i18n/locales/zh-TW/common.json) | `corpus-calcom` | MIT | 可改寫 | 僅供參考 |
| [Discourse client/server/chat locales](https://github.com/discourse/discourse/tree/e0942f593d84310f021904b638768eb20f00fece/config/locales) | `corpus-discourse` | GPL-2.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [Element Web i18n strings](https://github.com/element-hq/element-web/tree/84a4138044bf0fb07a64633f986cd783a79353c9/apps/web/src/i18n/strings) | `corpus-element` | AGPL-3.0-or-later OR GPL-3.0-or-later OR LicenseRef-Element-Commercial | 可改寫（須同授權） | 僅供參考 |
| [Excalidraw zh-TW.json](https://github.com/excalidraw/excalidraw/blob/0d0121807d4ba7ec50b87f70f2cfcb9dc8817a91/packages/excalidraw/locales/zh-TW.json) | `corpus-excalidraw` | MIT | 可改寫 | 僅供參考 |
| [Flutter Gallery intl_zh_TW.arb](https://github.com/flutter/gallery/blob/d12640d4b08ee6e706fd8c64a83fba0620c9aa8d/lib/l10n/intl_zh_TW.arb) | `corpus-flutter-gallery` | BSD-3-Clause | 可改寫 | 僅供參考 |
| [Gitea locale JSON](https://github.com/go-gitea/gitea/tree/69ebce0475d29d3c96066a7729cb539b1465bdcb/options/locale) | `corpus-gitea` | MIT | 可改寫 | 僅供參考 |
| [GitLab gettext PO (zh_TW, zh_CN)](https://github.com/gitlabhq/gitlabhq/tree/d7b9a6176ab4e279465ba3ee09922cde2b74de47/locale) | `corpus-gitlab` | MIT | 可改寫 | 僅供參考 |
| [Grafana i18n JSON](https://github.com/grafana/grafana/tree/801684958891eb063ccb436bb1cb36f4f8e7f2a7/public/locales) | `corpus-grafana` | AGPL-3.0-only | 可改寫（須同授權） | 僅供參考 |
| [IceCubesApp Localizable.xcstrings (zh-Hant)](https://github.com/Dimillian/IceCubesApp/blob/98098b9c4b5928f89f338203193c2bf40ab7f38c/IceCubesApp/Resources/Localization/Localizable.xcstrings) | `corpus-icecubes` | AGPL-3.0 | 可改寫（須同授權） | 僅供參考 |
| [Immich i18n JSON](https://github.com/immich-app/immich/tree/619c1983ed11548a11f2c85410d06b62a15539f2/i18n) | `corpus-immich` | AGPL-3.0 | 可改寫（須同授權） | 僅供參考 |
| [Jellyfin Web strings](https://github.com/jellyfin/jellyfin-web/tree/99d92403ca8eb2ef2863848c995de62b4f1830ac/src/strings) | `corpus-jellyfin` | GPL-2.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [Joplin zh_TW.po](https://github.com/laurent22/joplin/blob/e40923eb07e7fb4cc3dcbdca010fafa5edfb856e/packages/tools/locales/zh_TW.po) | `corpus-joplin` | — | 不明 | 僅供參考 |
| [Mastodon web and server locales](https://github.com/mastodon/mastodon/tree/80261bcaf4938051107342a941666f4016374013/app/javascript/mastodon/locales) | `corpus-mastodon` | AGPL-3.0-only | 可改寫（須同授權） | 僅供參考 |
| [Nextcloud server app l10n JSON](https://github.com/nextcloud/server/tree/6ade2c0e5f52f9e7905d60a9948c3a595b4dc57f/apps) | `corpus-nextcloud` | AGPL-3.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [Outline zh_TW translation.json](https://github.com/outline/outline/blob/11ca3389131250e92b3d3cdf243af9437ce72152/shared/i18n/locales/zh_TW/translation.json) | `corpus-outline` | — | 不明 | 僅供參考 |
| [Rocket.Chat zh-TW.i18n.json](https://github.com/RocketChat/Rocket.Chat/blob/63dbf897f5096504b93d22acdce031233f2084b9/packages/i18n/src/locales/zh-TW.i18n.json) | `corpus-rocketchat` | — | 不明 | 僅供參考 |
| [Signal Android values-zh-rTW](https://github.com/signalapp/Signal-Android) | `corpus-signal` | AGPL-3.0 | 可改寫（須同授權） | 僅供參考 |
| [WordPress core+admin zh-TW translations (dev)](https://translate.wordpress.org/projects/wp/dev/zh-tw/default/) | `corpus-wordpress` | GPL-2.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [Zulip frontend JSON and Django PO](https://github.com/zulip/zulip/tree/2f4bc597cccfbdd0cd1d05aae38767e1063a512d/locale) | `corpus-zulip` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Mozilla firefox-l10n (zh-TW and zh-CN)](https://github.com/mozilla-l10n/firefox-l10n/tree/main/zh-TW) | `firefox-l10n-zh-tw` | MPL-2.0 | 可改寫（須同授權） | 僅供參考 |
| G12 擷取普查樣本（33 個 repo，11 層） | `g12-census-sample` | — | 只能引用 | 僅供參考 |
| [GNOME zh_TW po (gnome-shell, gnome-control-center, nautilus)](https://gitlab.gnome.org/GNOME/gnome-shell) | `gnome-zh-tw-po` | GPL-2.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [Home Assistant core integration translations (wheel 2026.12.2)](https://pypi.org/project/homeassistant/2026.12.2/) | `home-assistant-translations` | Apache-2.0 | 可改寫 | 僅供參考 |
| [LibreOffice zh-TW po (sw, cui)](https://github.com/LibreOffice/translations) | `libreoffice-zh-tw-po` | — | 不明 | 僅供參考 |
| [Mattermost server and webapp i18n](https://github.com/mattermost/mattermost/tree/01e7bcb858291547ce0db5b9855dc23e604ec77a/server/i18n) | `mattermost-locales` | Apache-2.0 | 可改寫 | 僅供參考 |
| [全國法規資料庫 open data (bulk JSON of laws and orders)](https://law.moj.gov.tw/api/swagger) | `moj-law-database-open-data` | OGDL-Taiwan-1.0 | 可改寫 | 重新實作 |
| [Open WebUI i18n translation.json](https://github.com/open-webui/open-webui/tree/f8e9e6cef585b4bb83029d717ac4bef47ddb2a28/src/lib/i18n/locales) | `open-webui-locales` | LicenseRef-Open-WebUI | 只能引用 | 僅供參考 |
| [Tatoeba Mandarin (cmn) sentences](https://downloads.tatoeba.org/exports/per_language/cmn/cmn_sentences.tsv.bz2) | `tatoeba-cmn` | — | 不明 | 不應採用 |
| 臺灣開源 repo 樣本（第一輪擷取實驗，10 個） | `tw-oss-repos-round1-sample` | — | 只能引用 | 僅供參考 |
| [VS Code language packs zh-hant / zh-hans (microsoft/vscode-loc)](https://github.com/microsoft/vscode-loc) | `vscode-loc-zh-hant` | MIT | 可改寫 | 直接整合 |

### zh-TW 寫作、在地化與政府規範（26）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [Apple localization glossaries (zh-TW)](https://developer.apple.com/download/all/?q=glossaries) | `apple-localization-glossaries` | — | 不明 | 僅供參考 |
| [中文文案排版指北 (Chinese copywriting guidelines)](https://github.com/sparanoid/chinese-copywriting-guidelines) | `chinese-copywriting-guidelines` | MIT | 可改寫 | 借鑑原則 |
| [Debian Chinese l10n page](https://www.debian.org/international/chinese/) | `debian-chinese-l10n` | — | 不明 | 不應採用 |
| [行政院《文書處理手冊》附錄 1/3/4（含公文書橫式書寫數字使用原則）](https://www.ey.gov.tw/Page/F0CD366C64B5A15C/ecb75289-a85d-45be-9fb0-0fa64c302b54) | `ey-document-manual-appendices` | OGDL-Taiwan-1.0 | 可改寫 | 重新實作 |
| [行政院「文書處理相關釋例」（115.11.2 更新）](https://www.ey.gov.tw/Page/F0CD366C64B5A15C/2a1bd933-6ad9-47c8-a885-ae4f083a9d38) | `ey-document-processing-examples` | — | 不明 | 僅供參考 |
| [GNOME zh_TW translation team page](https://l10n.gnome.org/teams/zh_TW/) | `gnome-zh-tw-team` | — | 不明 | 不應採用 |
| [Google zh-TW localization style guide](https://developers.google.com/style/translation) | `google-localization-style-guide-zh-tw` | — | 不明 | 僅供參考 |
| [Home Assistant translation language guidelines](https://contributors.home-assistant.io/translate/reference/languages/) | `home-assistant-language-guidelines` | — | 不明 | 不應採用 |
| [l10n.tw 自由軟體正體中文化翻譯風格指引](https://hackmd.io/@l10n-tw/translation_style_guide) | `l10n-tw-translation-style-guide` | — | 不明 | 借鑑原則 |
| [l10n.tw 自由軟體正體中文化工作流程規範](https://hackmd.io/@l10n-tw/translation_guidelines) | `l10n-tw-workflow-guidelines` | — | 不明 | 借鑑原則 |
| [LibreOffice zh-TW wiki page](https://wiki.documentfoundation.org/Language/zh-TW) | `libreoffice-zh-tw-wiki` | — | 不明 | 僅供參考 |
| [Microsoft Chinese (Traditional) Localization Style Guide (current)](https://download.microsoft.com/download/2/9/3/293e6d41-ba40-451b-a41e-94bdb6242ae3/zho-twn-StyleGuide.pdf) | `microsoft-zh-tw-styleguide` | — | 只能引用 | 借鑑原則 |
| [Microsoft Traditional Chinese Style Guide, Feb 2011 edition (NTU FTP mirror)](https://ftp.ntu.edu.tw/pub/cpatch/g/glossary/microsoft_styleguide_cht.pdf) | `microsoft-zh-tw-styleguide-2011-ntu-mirror` | — | 只能引用 | 不應採用 |
| [moda-gov-tw/moda-eip-design](https://github.com/moda-gov-tw/moda-eip-design) | `moda-eip-design` | CC-BY-4.0 | 不明 | 不應採用 |
| [數位發展部《政府數位服務指引》(總說明) and 附件 3《政府數位服務發展配套措施建議》](https://www-api.moda.gov.tw/File/Get/moda/zh-tw/xWEEUMWsITU5uk6) | `moda-gov-digital-service-guidelines` | — | 不明 | 借鑑原則 |
| [教育部《重訂標點符號手冊》修訂版 (2008)](https://language.moe.gov.tw/001/Upload/files/SITE_CONTENT/M0001/HAU/c2.htm) | `moe-punctuation-handbook` | CC-BY-NC-ND-2.5 | 只能引用 | 借鑑原則 |
| [衛福部社家署《臺灣易讀參考指南—讓資訊易讀易懂》](https://mohw.gov.tw/cp-16-84774-1.html) | `mohw-taiwan-easy-read-guide` | — | 不明 | 僅供參考 |
| [Mozilla zh-TW localization style guide (MozTW)](https://github.com/mozilla-l10n/styleguides/blob/main/docs/zh-TW/README.md) | `mozilla-zh-tw-styleguide` | CC-BY-4.0 | 可改寫（須同授權） | 借鑑原則 |
| [MozTW style guide Google Doc (deprecated copy)](https://docs.google.com/document/d/1PThAgJFU2zzujY5DR5SfVG_ajGRXkoweXeL2yBlnGds/) | `mozilla-zh-tw-styleguide-gdoc-deprecated` | — | 不明 | 不應採用 |
| PDIS 替代文字指南（PDIS/alt-text-guideline） | `pdis-alt-text-guideline` | — | 只能引用 | 僅供參考 |
| [PDIS 設計系統（PDIS/design-system）](https://design.pdis.tw/) | `pdis-design-system` | MIT | 可改寫 | 借鑑原則 |
| [Proton Localization Community: Guidance for Chinese Traditional](https://localize.proton.me/t/guidance-for-chinese-traditional/1334) | `proton-zh-hant-guidance` | — | 不明 | 不應採用 |
| [Ubuntu Traditional Chinese (Taiwan) Translators team](https://launchpad.net/~ubuntu-l10n-zh-tw) | `ubuntu-zh-tw-translators` | — | 不明 | 不應採用 |
| [Unbabel Language Guidelines – Chinese (TW)](https://help.unbabel.com/hc/en-us/articles/360008780454-Language-Guidelines-Chinese-TW) | `unbabel-zh-tw-guidelines` | — | 不明 | 僅供參考 |
| [政府網站服務管理規範（政府網站營運交流平台）](https://www.webguide.nat.gov.tw/guidelines) | `webguide-gov-website-service-management-spec` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [WordPress 台灣正體中文資訊本地化譯文樣式指南](https://tw.wordpress.org/team/handbook/localization/zh-tw-localization-style-guide/) | `wordpress-zh-tw-styleguide` | — | 不明 | 借鑑原則 |

### 國際內容設計規範與設計系統（40）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [18F Content Guide (archived)](https://content-guide.18f.gov/) | `18f-content-guide` | CC0-1.0 | 可改寫 | 僅供參考 |
| [Adobe Spectrum content guidelines (voice and tone, grammar and mechanics, writing for errors, onboarding, inclusive writing)](https://spectrum.adobe.com/page/writing-for-errors/) | `adobe-spectrum-content` | — | 只能引用 | 借鑑原則 |
| [Ant Design 文案 (copywriting) spec, zh-CN and en-US](https://ant.design/docs/spec/copywriting-cn) | `ant-design-copywriting-zh-cn` | MIT | 可改寫 | 借鑑原則 |
| [Apple Human Interface Guidelines: Writing (+ Alerts, Buttons, Privacy, Notifications, Feedback, Entering data)](https://developer.apple.com/design/human-interface-guidelines/writing) | `apple-hig-writing` | — | 只能引用 | 借鑑原則 |
| [Atlassian Design System: Content (voice, style, messages, empty state) + llms-content.txt](https://atlassian.design/foundations/content) | `atlassian-design-content` | — | 只能引用 | 借鑑原則 |
| [Australian Government Style Manual](https://www.stylemanual.gov.au/) | `australia-style-manual` | — | 不明 | 僅供參考 |
| [AWS Cloudscape Design System (writing guidelines in patterns/components; built-in zh-TW strings)](https://cloudscape.design/) | `aws-cloudscape` | — | 只能引用 | 借鑑原則 |
| [Canada.ca Content Style Guide](https://design.canada.ca/style-guide/) | `canada-content-style-guide` | — | 不明 | 借鑑原則 |
| [Canva Apps design guidelines: Errors](https://www.canva.dev/docs/apps/design-guidelines/errors/) | `canva-apps-design-guidelines` | — | 只能引用 | 僅供參考 |
| [Digital.gov Plain language guide series (successor of PlainLanguage.gov)](https://digital.gov/guides/plain-language) | `digitalgov-plain-language` | CC0-1.0 | 可改寫 | 借鑑原則 |
| [GitHub Primer design guidelines repo (archived) incl. content guidelines and UI patterns](https://github.com/primer/design) | `github-primer-design-archived` | MIT | 可改寫 | 借鑑原則 |
| [@primer/mcp (Primer MCP server in primer/react)](https://github.com/primer/react/tree/main/packages/mcp) | `github-primer-mcp` | MIT | 可改寫 | 僅供參考 |
| [GitLab Pajamas design system (UI text, patterns)](https://design.gitlab.com/) | `gitlab-pajamas` | MIT | 可改寫 | 借鑑原則 |
| [GNOME HIG: Writing Style](https://developer.gnome.org/hig/guidelines/writing-style.html) | `gnome-hig-writing` | — | 不明 | 僅供參考 |
| [GOV.UK content and publishing guidance (content design + style guide A to Z)](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/) | `govuk-content-publishing-guidance` | MIT | 可改寫 | 借鑑原則 |
| [GOV.UK Design System (components and patterns guidance)](https://design-system.service.gov.uk/) | `govuk-design-system` | MIT | 可改寫 | 借鑑原則 |
| [GOV.UK Service Manual: Writing for user interfaces](https://www.gov.uk/service-manual/design/writing-for-user-interfaces) | `govuk-service-manual-ui-writing` | OGL-UK-3.0 | 可改寫 | 借鑑原則 |
| [Carbon Design System live site (content foundations + llms.txt)](https://carbondesignsystem.com/building-blocks/foundations/content) | `ibm-carbon-live-site` | — | 只能引用 | 借鑑原則 |
| [Carbon MCP (hosted MCP service + Carbon Builder skill)](https://www.carbondesignsystem.com/getting-started/carbon-mcp/overview) | `ibm-carbon-mcp` | — | 不明 | 僅供參考 |
| [IBM Carbon Design System (code monorepo)](https://github.com/carbon-design-system/carbon) | `ibm-carbon-repo` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Carbon website repo (archived; content guidelines as MDX)](https://github.com/carbon-design-system/carbon-website) | `ibm-carbon-website-archived` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [Intuit Content Design](https://contentdesign.intuit.com/) | `intuit-content-design` | — | 只能引用 | 借鑑原則 |
| [Linear (Method and Brand pages)](https://linear.app/method) | `linear-public-pages` | — | 只能引用 | 不應採用 |
| [Mailchimp Content Style Guide](https://styleguide.mailchimp.com/) | `mailchimp-content-style-guide` | CC-BY-NC-4.0 | 只能引用 | 僅供參考 |
| [Material Design 3: Content design (style guide, global writing, notifications, alt text)](https://m3.material.io/foundations/content-design/overview) | `material-3-content-design` | — | 只能引用 | 借鑑原則 |
| [Windows (Win32) UX guidelines: Error messages, Confirmations, Notifications, Warnings, UI text](https://learn.microsoft.com/en-us/windows/win32/uxguide/mess-error) | `microsoft-win32-ux-messages` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [Windows apps design: Writing style (en-US and machine-translated zh-TW)](https://learn.microsoft.com/en-us/windows/apps/design/style/writing-style) | `microsoft-windows-app-writing-style` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Microsoft Writing Style Guide (public repo snapshot + live site)](https://learn.microsoft.com/en-us/style-guide/welcome/) | `microsoft-writing-style-guide` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [OWASP Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | `owasp-authorization-cheat-sheet` | CC-BY-SA-4.0 | 可改寫（須同授權） | 僅供參考 |
| [PatternFly content design (Red Hat)](https://www.patternfly.org/content-design/overview/) | `patternfly-content-design` | MIT | 可改寫 | 借鑑原則 |
| [Salesforce Lightning Design System (archived repo + SLDS 2 site)](https://www.lightningdesignsystem.com/) | `salesforce-lightning-design-system` | BSD-3-Clause | 只能引用 | 僅供參考 |
| [SAP Fiori design guidelines: UI Text Guidelines for SAP Fiori Apps, UX writing for notifications](https://www.sap.com/design-system/fiori-design-web/foundations/writing-and-wording/ux-writing/ui-text-guidelines-for-sap-fiori) | `sap-fiori-ui-text` | — | 不明 | 借鑑原則 |
| [Semi Design Content Guidelines (ByteDance)](https://semi.design/zh-CN/experience/content-guidelines) | `semi-design-content-guidelines` | MIT | 可改寫 | 僅供參考 |
| [Shopify.dev app design: Content (current guidance)](https://shopify.dev/docs/apps/design/content) | `shopify-dev-app-design-content` | — | 只能引用 | 借鑑原則 |
| [Shopify Polaris (polaris-react archive, incl. polaris.shopify.com content MDX)](https://github.com/Shopify/polaris-react-archive) | `shopify-polaris-react-archive` | — | 只能引用 | 借鑑原則 |
| [Stripe Apps design patterns (empty state, loading, action buttons, communicating state)](https://docs.stripe.com/stripe-apps/patterns) | `stripe-apps-design-patterns` | — | 只能引用 | 借鑑原則 |
| [Twilio Paste content foundations and patterns](https://paste.twilio.design/) | `twilio-paste-content` | MIT | 可改寫 | 借鑑原則 |
| [Vercel Geist design system pages](https://vercel.com/geist/introduction) | `vercel-geist` | — | 不明 | 不應採用 |
| [Vercel Web Interface Guidelines (README + AGENTS.md + review command)](https://vercel.com/design/guidelines) | `vercel-web-interface-guidelines` | MIT | 可改寫 | 僅供參考 |
| [Wikimedia Codex style guide: Writing for copy](https://doc.wikimedia.org/codex/main/style-guide/writing-for-copy.html) | `wikimedia-codex-writing` | GPL-2.0 | 可改寫（須同授權） | 僅供參考 |

### 地區格式、排版與無障礙（19）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [Deque axe-core accessibility engine (language checks and zh_TW locale)](https://github.com/dequelabs/axe-core) | `axe-core` | MPL-2.0 | 可改寫（須同授權） | 僅供參考 |
| [中華郵政 3+3 郵遞區號 (data access rules, public licence statement, lookup pages)](https://www.post.gov.tw/post/internet/Download/all_list.jsp?ID=2201) | `chunghwa-post-3plus3-postcode` | — | 不明 | 僅供參考 |
| [Unicode CLDR zh_Hant / zh_Hant_TW](https://github.com/unicode-org/cldr/blob/main/common/main/zh_Hant_TW.xml) | `cldr-zh-hant` | Unicode-3.0 | 可改寫 | 直接整合 |
| [財政部財政資訊中心 營利事業統一編號檢查碼邏輯修正說明 (attachment)](https://www.fia.gov.tw/download/ff9c37611e9e46dab952676d24dc0b67) | `fia-business-id-checksum-change` | — | 不明 | 僅供參考 |
| [Google libaddressinput address metadata (TW)](https://chromium-i18n.appspot.com/ssl-address/data/TW) | `google-libaddressinput` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [Google libphonenumber (TW metadata)](https://github.com/google/libphonenumber/releases/tag/v9.0.45) | `google-libphonenumber` | Apache-2.0 | 可改寫 | 直接整合 |
| [ICU (ICU4C 78.3 in Node v24.22.3) and ECMAScript Intl behaviour for zh-TW](https://github.com/unicode-org/icu/releases/tag/release-79.1) | `icu-ecmascript-intl` | Unicode-3.0 | 可改寫 | 直接整合 |
| [MDN browser-compat-data (CSS text properties for CJK)](https://github.com/mdn/browser-compat-data/releases/tag/v8.1.13) | `mdn-browser-compat-data` | CC0-1.0 | 可改寫 | 直接整合 |
| [數位發展部 公眾電信網路號碼計畫](https://www-api.moda.gov.tw/File/Get/moda/zh-tw/GvvKwygqxJeenqO) | `moda-public-telecom-numbering-plan` | — | 不明 | 僅供參考 |
| [數位發展部 網站無障礙規範 (2026-05-29 amendment, effective 2026-11-30)](https://gazette.nat.gov.tw/egFront/detail.do?metaid=165919) | `moda-web-accessibility-guideline-2026` | — | 不明 | 借鑑原則 |
| [NVDA screen reader, zh_TW symbol pronunciation file](https://github.com/nvaccess/nvda/blob/release-2026.3.2/source/locale/zh_TW/symbols.dic) | `nvda-zh-tw-symbols` | GPL-2.0-or-later | 可改寫（須同授權） | 僅供參考 |
| [投信投顧公會 證券投資信託事業從事廣告及營業促銷活動行為規範](https://www.sitca.org.tw/opf/i0000/files/%E7%9B%B8%E9%97%9C%E6%B3%95%E8%A6%8F/%E7%9B%B8%E9%97%9C%E5%AD%90%E6%B3%95/%E5%85%AC%E6%9C%83%E8%A6%8F%E7%AF%84/%E5%85%AC%E6%9C%83%E8%A6%8F%E7%AF%84%E6%AA%94/45.%E4%B8%AD%E8%8F%AF%E6%B0%91%E5%9C%8B%E8%AD%89%E5%88%B8%E6%8A%95%E8%B3%87%E4%BF%A1%E8%A8%97%E6%9A%A8%E9%A1%A7%E5%95%8F%E5%95%86%E6%A5%AD%E5%90%8C%E6%A5%AD%E5%85%AC%E6%9C%83%E8%AD%89%E5%88%B8%E6%8A%95%E8%B3%87%E4%BF%A1%E8%A8%97%E4%BA%8B%E6%A5%AD%E5%BE%9E%E4%BA%8B%E5%BB%A3%E5%91%8A%E5%8F%8A%E7%87%9F%E6%A5%AD%E4%BF%83%E9%8A%B7%E6%B4%BB%E5%8B%95%E8%A1%8C%E7%82%BA%E8%A6%8F%E7%AF%84.doc) | `sitca-fund-advertising-code` | — | 不明 | 僅供參考 |
| [國民身分證統一編號 (MOI regulation) and 外來人口統一證號 (NIA FAQ)](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0030030) | `tw-national-and-resident-id-format` | — | 可改寫 | 僅供參考 |
| [Unicode CLDR 49 (cldr-json distribution)](https://github.com/unicode-org/cldr-json/releases/tag/49.0.0) | `unicode-cldr-json` | Unicode-3.0 | 可改寫 | 直接整合 |
| [W3C Requirements for Chinese Text Layout (clreq)](https://www.w3.org/TR/2026/DNOTE-clreq-20261104/) | `w3c-clreq` | W3C-20150513 | 可改寫 | 借鑑原則 |
| [CSS Text Module Level 4 (text-autospace, text-spacing-trim)](https://www.w3.org/TR/css-text-4/) | `w3c-css-text-4` | — | 不明 | 借鑑原則 |
| [W3C Internationalization: Choosing a Language Tag](https://www.w3.org/International/questions/qa-choosing-language-tags) | `w3c-i18n-choosing-language-tags` | — | 不明 | 僅供參考 |
| [W3C Internationalization: Personal names around the world](https://www.w3.org/International/questions/qa-personal-names) | `w3c-i18n-personal-names` | — | 不明 | 僅供參考 |
| [W3C Web Content Accessibility Guidelines (WCAG) 2.2, with the WCAG translations list and Technique F32](https://www.w3.org/TR/WCAG22/) | `w3c-wcag-22` | — | 只能引用 | 借鑑原則 |

### agent、編輯器與 CI 整合（38）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [actions/toolkit problem matchers doc (annotation limits)](https://github.com/actions/toolkit/blob/main/docs/problem-matchers.md) | `actions-toolkit-problem-matchers` | MIT | 可改寫 | 直接整合 |
| [Agent lifecycle hooks (Claude Code, Codex, Gemini CLI, Cursor/Grok Build, Copilot)](https://code.claude.com/docs/en/hooks) | `agent-hooks-docs` | — | 只能引用 | 借鑑原則 |
| [AGENTS.md format and site](https://agents.md/) | `agents-md` | MIT | 可改寫 | 直接整合 |
| [Agent Skills specification (agentskills.io)](https://agentskills.io/specification) | `agentskills-spec` | Apache-2.0 | 可改寫 | 直接整合 |
| [anthropics/skills example skills repository](https://github.com/anthropics/skills) | `anthropics-skills` | — | 不明 | 僅供參考 |
| [Claude Code docs: skills and memory (CLAUDE.md / AGENTS.md)](https://code.claude.com/docs/en/skills) | `claude-code-docs` | — | 只能引用 | 僅供參考 |
| [Cline source (skill directories)](https://github.com/cline/cline) | `cline-source` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Cursor docs (now served as Grok Build docs): skills and rules](https://cursor.com/docs/context/skills) | `cursor-grok-build-docs` | — | 只能引用 | 僅供參考 |
| [Windsurf docs (now Devin Local docs): rules, skills, AGENTS.md](https://docs.windsurf.com/windsurf/cascade/skills) | `devin-windsurf-docs` | — | 只能引用 | 僅供參考 |
| [Google Gemini CLI source (skills + context file)](https://github.com/google-gemini/gemini-cli) | `gemini-cli-source` | Apache-2.0 | 可改寫 | 僅供參考 |
| [GitHub Docs: SARIF support for code scanning](https://docs.github.com/en/code-security/reference/code-scanning/sarif-files/sarif-support) | `github-code-scanning-sarif` | CC-BY-4.0 | 可改寫 | 直接整合 |
| [GitHub Docs: Copilot agent skills and custom instructions](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `github-copilot-docs` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [GitHub Changelog: pull_request_target blocked by default December 2](https://blog.github.com/changelog/2026-11-02-pull_request_target-blocked-by-default-december-2/) | `github-pull-request-target-default-block` | — | 只能引用 | 僅供參考 |
| [GitHub Docs: workflow commands (annotations, job summary)](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands) | `github-workflow-commands` | CC-BY-4.0 | 可改寫 | 直接整合 |
| [GitLab Docs: Code Quality report format and tiers](https://docs.gitlab.com/ci/testing/code_quality/) | `gitlab-code-quality` | — | 不明 | 直接整合 |
| [GitLab Docs: artifacts:reports:sarif](https://docs.gitlab.com/ci/yaml/artifacts_reports/#artifactsreportssarif) | `gitlab-sarif-report` | — | 不明 | 僅供參考 |
| [husky](https://github.com/typicode/husky) | `husky` | MIT | 可改寫 | 僅供參考 |
| [JetBrains Junie docs: agent skills](https://junie.jetbrains.com/docs/agent-skills.html) | `junie-docs-skills` | — | 只能引用 | 僅供參考 |
| [lefthook](https://github.com/evilmartians/lefthook) | `lefthook` | MIT | 可改寫 | 僅供參考 |
| [Language Server Protocol specification](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.18/specification/) | `lsp-spec` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [Official MCP SDK releases (TypeScript, Python, Go, Rust)](https://github.com/modelcontextprotocol) | `mcp-sdk-releases` | — | 不明 | 僅供參考 |
| [Model Context Protocol specification and docs](https://modelcontextprotocol.io/specification/2026-07-28) | `mcp-spec` | — | 不明 | 借鑑原則 |
| [github.com/microsoft/sarif (named in REQUIREMENTS.md)](https://github.com/microsoft/sarif) | `microsoft-sarif-named-repo` | — | 不明 | 不應採用 |
| [microsoft/sarif-sdk](https://github.com/microsoft/sarif-sdk) | `microsoft-sarif-sdk` | MIT | 可改寫 | 僅供參考 |
| [OpenAI Codex CLI source (skills + AGENTS.md loaders)](https://github.com/openai/codex) | `openai-codex-source` | Apache-2.0 | 可改寫 | 僅供參考 |
| [OpenCode source (skills + instruction discovery)](https://github.com/anomalyco/opencode) | `opencode-source` | MIT | 可改寫 | 僅供參考 |
| [pre-commit framework](https://pre-commit.com/) | `pre-commit` | MIT | 可改寫 | 直接整合 |
| [prek (pre-commit compatible runner)](https://github.com/j178/prek) | `prek` | MIT | 可改寫 | 僅供參考 |
| [reviewdog](https://github.com/reviewdog/reviewdog) | `reviewdog` | MIT | 可改寫 | 借鑑原則 |
| [SARIF 2.1.0 OASIS Standard (with Errata 01) and SARIF 2.2 draft](https://docs.oasis-open.org/sarif/sarif/v2.1.0/) | `sarif-2-1-0-oasis` | — | 不明 | 直接整合 |
| [Anthropic (Claude) structured outputs docs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) | `structured-outputs-anthropic` | — | 只能引用 | 借鑑原則 |
| [Gemini API structured output docs](https://ai.google.dev/gemini-api/docs/structured-output) | `structured-outputs-gemini` | — | 只能引用 | 借鑑原則 |
| [OpenAI Structured Outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs) | `structured-outputs-openai` | — | 只能引用 | 借鑑原則 |
| [vale-ls (Vale language server)](https://github.com/errata-ai/vale-ls) | `vale-ls` | MIT | 可改寫 | 僅供參考 |
| [vercel-labs/skills (npx skills installer, skills.sh)](https://github.com/vercel-labs/skills) | `vercel-labs-skills-cli` | MIT | 可改寫 | 借鑑原則 |
| [VS Code chatSkills contribution point](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference#contribute-skills-from-extensions) | `vscode-chatskills` | — | 不明 | 借鑑原則 |
| [VS Code docs: Agent Skills reference (harness locations)](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `vscode-docs-skills` | — | 不明 | 僅供參考 |
| [Zed docs: skills and instructions](https://zed.dev/docs/ai/skills) | `zed-docs-skills` | — | 不明 | 僅供參考 |

### 供應鏈安全事件與實務（10）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [GitHub Advisory GHSA-qmg3-hpqr-gqvc (CVE-2025-30154) reviewdog actions compromise](https://github.com/advisories/GHSA-qmg3-hpqr-gqvc) | `ghsa-reviewdog-action-setup` | — | 不明 | 僅供參考 |
| [GitHub: workflow dependency lockfiles (GA) and secure-use reference](https://docs.github.com/en/actions/reference/security/secure-use) | `github-actions-lockfiles` | CC-BY-4.0 | 可改寫 | 直接整合 |
| [GitHub Docs: immutable releases and artifact attestations](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases) | `github-immutable-releases-attestations` | CC-BY-4.0 | 可改寫 | 直接整合 |
| [npm: trusted publishing, staged publishing, npm v12 install-time defaults](https://docs.npmjs.com/trusted-publishers/) | `npm-publishing-2026` | — | 只能引用 | 直接整合 |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | `openssf-scorecard` | Apache-2.0 | 可改寫 | 直接整合 |
| [PyPI trusted publishers and attestations](https://docs.pypi.org/trusted-publishers/) | `pypi-trusted-publishing` | — | 只能引用 | 直接整合 |
| [SLSA specification v1.2](https://slsa.dev/spec/v1.2/) | `slsa-v1-2` | — | 不明 | 借鑑原則 |
| [TanStack postmortem: npm supply-chain compromise (2026-05-11)](https://tanstack.com/blog/npm-supply-chain-compromise-postmortem) | `tanstack-postmortem-2026` | — | 只能引用 | 僅供參考 |
| [Unit 42: ChainDrop: Inside a Self-Propagating npm Worm](https://unit42.paloaltonetworks.com/chaindrop-npm-worm-analysis/) | `unit42-chaindrop` | — | 只能引用 | 僅供參考 |
| [WorkOS blog: The npm worm that installs itself into your coding agent](https://workos.com/blog/npm-worm-coding-agent-config-credentials) | `workos-npm-worm-agent-config` | — | 只能引用 | 僅供參考 |

### 斷詞與 NLP 工具（18）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [BudouX](https://github.com/google/budoux) | `budoux` | Apache-2.0 | 可改寫 | 不應採用 |
| [CKIP Transformers](https://github.com/ckiplab/ckip-transformers) | `ckip-transformers` | GPL-3.0-only | 可改寫（須同授權） | 僅供參考 |
| [CkipTagger](https://github.com/ckiplab/ckiptagger) | `ckiptagger` | GPL-3.0-only | 可改寫（須同授權） | 僅供參考 |
| [HanLP](https://github.com/hankcs/HanLP) | `hanlp` | Apache-2.0 | 可改寫 | 不應採用 |
| [ICU word break dictionary (cjdict.txt) / Intl.Segmenter](https://github.com/unicode-org/icu/blob/main/icu4c/source/data/brkitr/dictionaries/cjdict.txt) | `icu-cjdict-intl-segmenter` | Unicode-3.0 | 可改寫 | 僅供參考 |
| [prose (Vale NLP library)](https://github.com/jdkato/prose) | `jdkato-prose` | MIT | 可改寫 | 僅供參考 |
| [jieba (Python)](https://github.com/fxsjy/jieba) | `jieba` | MIT | 可改寫 | 借鑑原則 |
| [jieba-rs](https://github.com/messense/jieba-rs) | `jieba-rs` | MIT | 可改寫 | 僅供參考 |
| [jieba-tw (APCLab)](https://github.com/APCLab/jieba-tw) | `jieba-tw-apclab` | MIT | 只能引用 | 不應採用 |
| [jieba-wasm](https://github.com/fengkx/jieba-wasm) | `jieba-wasm` | MIT | 可改寫 | 僅供參考 |
| [jieba-zh_TW](https://github.com/ldkrsi/jieba-zh_TW) | `jieba-zh-tw-ldkrsi` | MIT | 只能引用 | 不應採用 |
| [kuromojin](https://github.com/textlint/kuromojin) | `kuromojin` | MIT AND Apache-2.0 | 可改寫 | 不應採用 |
| [MONPA](https://github.com/monpa-team/monpa) | `monpa` | CC-BY-NC-SA-4.0 | 只能引用 | 不應採用 |
| [Intl.Segmenter in Node.js 22 (ICU 78.3)](https://tc39.es/ecma402/#segmenter-objects) | `node-intl-segmenter` | — | 不明 | 僅供參考 |
| [nodejieba / @node-rs/jieba](https://registry.npmjs.org/nodejieba) | `nodejieba-node-rs-jieba` | MIT | 可改寫 | 僅供參考 |
| [OpenCC (Python package, used for s2t script conversion in this study)](https://pypi.org/project/opencc/) | `opencc-s2t-tool` | Apache-2.0 | 可改寫 | 僅供參考 |
| [segmentit](https://github.com/linonetwo/segmentit) | `segmentit` | MIT | 可改寫 | 不應採用 |
| [spacy-pkuseg (fork of pkuseg-python)](https://github.com/explosion/spacy-pkuseg) | `spacy-pkuseg` | MIT | 不明 | 不應採用 |

### 研究文獻、基準與評估方法（41）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [Agent repository churn observed via GitHub API (Roo Code, Goose, OpenCode)](https://api.github.com/repos/RooCodeInc/Roo-Code) | `agent-repo-churn-2026` | — | 不明 | 僅供參考 |
| [Benchmarking LLMs for Game Localization Quality Assurance (AMTA 2026)](https://aclanthology.org/2026.amta-research.12/) | `amta-2026-game-lqa` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Arize blog: MCP vs. CLI Skills for agents: what our eval found](https://arize.com/blog/mcp-vs-cli-skills-for-agents-what-our-eval-found-and-which-you-should-use/) | `arize-mcp-vs-cli-skills` | — | 只能引用 | 僅供參考 |
| [Jaroslawicz et al., How Many Instructions Can LLMs Follow at Once? (IFScale)](https://arxiv.org/abs/2507.11538) | `arxiv-2507-11538-ifscale` | CC-BY-NC-SA-4.0 | 只能引用 | 僅供參考 |
| [Liu et al., Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale](https://arxiv.org/abs/2601.10338) | `arxiv-2601-10338-skills-vulns` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Lulla et al., On the Impact of AGENTS.md Files on the Efficiency of AI Coding Agents](https://arxiv.org/abs/2601.20404) | `arxiv-2601-20404-agentsmd-efficiency` | — | 只能引用 | 僅供參考 |
| [Gloaguen et al., Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?](https://arxiv.org/abs/2602.11988) | `arxiv-2602-11988-agentsmd-eval` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Li et al., SkillsBench: Benchmarking How Well Agent Skills Work Across Diverse Tasks](https://arxiv.org/abs/2602.12670) | `arxiv-2602-12670-skillsbench` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Schmotz et al., Skill-Inject: Measuring Agent Vulnerability to Skill File Attacks](https://arxiv.org/abs/2602.20156) | `arxiv-2602-20156-skill-inject` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Sharma, ContextCov: Deriving and Enforcing Executable Constraints from Agent Instruction Files](https://arxiv.org/abs/2603.00822) | `arxiv-2603-00822-contextcov` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Liu et al., How Well Do Agentic Skills Work in the Wild](https://arxiv.org/abs/2604.04323) | `arxiv-2604-04323-skills-in-the-wild` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Zhang et al., Guardrails Beat Guidance: A Large-Scale Study of Rules, Skills, and Persistent Configuration for Coding Agents](https://arxiv.org/abs/2604.11088) | `arxiv-2604-11088-guardrails` | CC-BY-NC-SA-4.0 | 只能引用 | 僅供參考 |
| [McMillan, Instruction Adherence in Coding Agent Configuration Files: A Factorial Study of Four File-Structure Variables](https://arxiv.org/abs/2605.10039) | `arxiv-2605-10039-config-factorial` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Voria et al., Do They Do as They Are Told? Coding Agents Adherence to Explicit Instructions in Context Files](https://arxiv.org/abs/2611.13709) | `arxiv-2611-13709-acf-adherence` | CC-BY-4.0 | 可改寫 | 僅供參考 |
| [Wynter, Fixed or Deleted? External Feedback Lets Cheaper AI Coding Agents Repair Rule Violations](https://arxiv.org/abs/2611.29162) | `arxiv-2611-29162-external-checker` | — | 只能引用 | 僅供參考 |
| [Using Model Disagreement to Identify Unstable Regions in MT Evaluation (Smartling)](https://aclanthology.org/2026.eamt-1.22/) | `eamt-2026-disagreement` | — | 不明 | 僅供參考 |
| [Error Span Annotation (ESA)](https://arxiv.org/abs/2406.11580) | `esa-error-span-annotation` | — | 不明 | 借鑑原則 |
| [FRMT: Few-shot Region-aware Machine Translation (paper + lexical_accuracy.py)](https://arxiv.org/abs/2210.00193) | `frmt-benchmark` | Apache-2.0 | 可改寫 | 借鑑原則 |
| [GEMBA-MQM](https://arxiv.org/abs/2310.13988) | `gemba-mqm` | — | 不明 | 借鑑原則 |
| [Answering the Call for a Standard Reliability Measure for Coding Data (Hayes & Krippendorff 2007)](https://www.asc.upenn.edu/sites/default/files/2021-03/Answering%20the%20Call%20for%20a%20Standard%20Reliability%20Measure%20for%20Coding%20Data.pdf) | `hayes-krippendorff-2007` | — | 不明 | 借鑑原則 |
| [JetBrains Research blog: AI Coding Agents Adoption Trends (Developer Ecosystem Survey 2026)](https://blog.jetbrains.com/research/2026/08/ai-coding-agent-adoption-2026/) | `jetbrains-devecosystem-2026-agents` | — | 只能引用 | 僅供參考 |
| [JetBrains TeamCity blog: The State of CI/CD in 2026 (CI/CD Tools Adoption Survey 2026)](https://blog.jetbrains.com/teamcity/2026/10/state-of-cicd-2026-report/) | `jetbrains-state-of-cicd-2026` | — | 只能引用 | 僅供參考 |
| [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685) | `llm-judge-mtbench` | — | 不明 | 借鑑原則 |
| [LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076) | `llm-self-preference` | — | 不明 | 借鑑原則 |
| [Experts, Errors, and Context: A Large-Scale Study of Human Evaluation for MT (MQM)](https://arxiv.org/abs/2104.14478) | `mqm-freitag-2021` | — | 不明 | 借鑑原則 |
| [MQM Re-Annotation: A Technique for Collaborative Evaluation of MT](https://aclanthology.org/2026.acl-long.1553/) | `mqm-reannotation-2026` | — | 不明 | 借鑑原則 |
| [MQM Issue Types draft (W3C MQM Community Group, 2018-10-04)](https://www.w3.org/community/mqmcg/2018/10/04/draft-2018-10-04/) | `mqm-w3c-2018-draft` | — | 不明 | 借鑑原則 |
| [Challenges and Recommendations for LLM-as-a-Judge in Multilingual Settings and for Low-Resource Languages](https://arxiv.org/abs/2607.02235) | `multilingual-judge-checklist` | — | 不明 | 借鑑原則 |
| [How Reliable is Multilingual LLM-as-a-Judge?](https://arxiv.org/abs/2505.12201) | `multilingual-judge-reliability` | — | 不明 | 借鑑原則 |
| [OpenFormosa zh_translation_benchmark (Hugging Face dataset)](https://huggingface.co/datasets/OpenFormosa/zh_translation_benchmark) | `openformosa-zh-translation-benchmark` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [promptfoo](https://www.promptfoo.dev/) | `promptfoo` | MIT | 可改寫 | 借鑑原則 |
| [RegioZH: Comprehension Disparities across Regional Chinese Varieties in LLMs](https://arxiv.org/abs/2611.31262) | `regiozh-2026` | — | 只能引用 | 僅供參考 |
| [Characterizing Bias: Benchmarking LLMs in Simplified versus Traditional Chinese (SC-TC-Bench)](https://arxiv.org/abs/2505.22645) | `sc-tc-bench-lyu-2025` | — | 只能引用 | 借鑑原則 |
| [Scale Labs blog: MCP vs. CLI: Does an AI Agent Tool Interface Still Matter?](https://labs.scale.com/blog/mcp-vs-cli) | `scale-mcp-vs-cli` | — | 只能引用 | 僅供參考 |
| [Taiwan-LLM](https://arxiv.org/abs/2311.17487) | `taiwan-llm` | Apache-2.0 | 可改寫 | 僅供參考 |
| [Using Contextually Aligned Online Reviews to Measure LLMs' Performance Disparities Across Language Varieties](https://aclanthology.org/2025.naacl-short.29/) | `tang-2025-review-varieties` | — | 不明 | 僅供參考 |
| [MQM Council site (themqm.org)](https://themqm.org/) | `themqm-org` | CC-BY-4.0 | 可改寫 | 借鑑原則 |
| [TMLU: Measuring Taiwanese Mandarin Language Understanding](https://arxiv.org/abs/2403.20180) | `tmlu` | — | 不明 | 僅供參考 |
| [TMMLU+](https://arxiv.org/abs/2403.01858) | `tmmlu-plus` | MIT | 可改寫 | 僅供參考 |
| [ui-microcopy-eval (generation eval harness for ui-microcopy)](https://github.com/KoukeNeko/ui-microcopy-eval) | `ui-microcopy-eval` | — | 只能引用 | 僅供參考 |
| [UIStringBench (Hugging Face dataset)](https://huggingface.co/datasets/owgreen-dev/uistringbench) | `uistringbench` | Apache-2.0 | 可改寫 | 不應採用 |

### 授權條款（2）

| 來源 | id | 授權 | 授權分類 | 處置 |
|---|---|---|---|---|
| [CKIP online word segmentation service terms (Academia Sinica)](https://ckipsvr.iis.sinica.edu.tw/terms.htm) | `ckip-ws-service-terms` | — | 只能引用 | 不應採用 |
| [政府資料開放平臺 (data.gov.tw) dataset catalogue and Open Government Data License v1](https://data.gov.tw/license) | `data-gov-tw-ogdl` | OGDL-Taiwan-1.0 | 可改寫 | 直接整合 |

## 6. 相關文件

- [研究文件索引](README.md)
- [Phase 0 研究報告](phase-0-report.md)、[缺口分析](gap-analysis.md)
- [授權分析](licensing.md)
- [比較矩陣](comparison-matrix.md)
- [風險](risks.md)、[假設](assumptions.md)
- [實驗紀錄](experiments/README.md)
- [架構決策紀錄](../adr/README.md)
