# ADR 0003：檢查引擎的做法

| 欄位 | 內容 |
|---|---|
| 狀態 | Accepted（2026-12-17）。專案擁有者在 Phase 0 追蹤項目上照提案接受（O4），沒有另選方案，所以接受的是本 ADR 建議的方案 D。實作語言另由 ADR 0004 決定（D6）。 |
| 日期 | 2026-12-17（接受）；證據日期 2026-12-16 |
| 決策者 | 專案擁有者 |
| 取代 | 無 |
| 相關 | ADR 0002、0004、0005、0007、0008、0009；需求文件 §八、§十一、§十三 |

## 決策背景

需求文件 §八 要求確定性檢查引擎與模型無關，§十三 要求本機優先、不執行被掃描 repo 的程式碼。第一輪評估了 Vale、textlint、LanguageTool、Harper 等引擎，以及五個既有的 zh-TW 檢查器。第二輪在容器內重做了關鍵實驗（`verify/engines-extraction.md` V1 到 V14）。

## 問題定義

Formosa 的確定性檢查要建在既有引擎上，還是自己寫一個小核心？如果自己寫，核心要負責哪些事？

## 候選方案

### 方案 A：以 Vale 為引擎（必要相依）

- 優點：成熟、單一執行檔、規則包生態系。
- 缺點：
  - 預設詞範本讓夾在漢字之間的漢字詞靜默漏抓：0 個警示、結束碼 0（V1）。
  - `vale fix --apply` 是隱藏指令，最多跑 10 輪。實測時它把 ICU 訊息的語法逗號改成全形（formatjs 回報 `MALFORMED_ARGUMENT`），把占位符 `{user}` 改名，也改寫了 plural 分支內的文字；JSON 仍然合法，Vale 的「修正後重新檢查、有問題就撤回」機制沒有察覺（V3）。
  - 程式碼檔預設只檢查註解。22 個 grammar 中沒有 Swift、Dart、Vue、Svelte；`.swift` 被對應到 C grammar；`.dart`、`.vue`、`.svelte` 以 `[*]` 套用時被當成純文字整檔檢查（V7）。
  - 無法表達需要情境事實的 require 類規則（ADR 0002）。

### 方案 B：以 textlint 為引擎

- 優點：外掛生態系，prh 詞彙規則成熟。
- 缺點：
  - textlint 16 宣告 `engines.node >=22.12.0`（16.0.0 於 2026-11-15 發布）。實測在 Node 20 上也能跑，只有 EBADENGINE 警告；Node 20 已在 2026-04-30 EOL，所以真正的成本是「需要 Node」（V4）。
  - 設定檔或外掛載入失敗時，只印出「No rules found」並以 1 結束，與「有 lint error」同一個結束碼。JSX 外掛在 TypeScript 7.0.2 下崩潰，訊息仍是同一句；有效的 prh 規則也一起失效。加上 `--output-file` 時一律以 0 結束（V4）。
  - 同樣無法承載情境事實。

### 方案 C：以既有的 zh-TW 檢查器為引擎（例如 zhtw-mcp）

- 優點：已有詞彙規則與簡繁處理。
- 缺點：在乾淨的臺灣文字上誤報占比 83/100 = 83.0% [74.2, 89.8]，發布與維護方式有風險（ADR 0005）。它的規則來源也有授權問題（ADR 0012）。

### 方案 D：自己寫小核心，規則由資料驅動（建議，已採用）

- 做法：核心讀 ADR 0002 的規則資料。比對是簡單的部分；核心的工作在擷取、遮罩、位移、抑制、baseline 與輸出。之後從同一份資料產生 Vale 規則包，不把 Vale 當必要相依。
- 優點：能表達角色與情境事實；行為可控；不受上游引擎的修正與載入問題影響。
- 缺點：要自己維護解析、輸出與測試；「自建引擎」這條路已經很擠，差異必須來自資料品質與情境模型。

## 實際證據

### 比對不是瓶頸（VERIFIED，V12）

Vale、textlint＋prh、60 行 Python 與暴力比對在 6,034 筆上完全一致；lookbehind 抑制補測也一致（75 筆抑制、150 筆命中）。但預設檢查範圍不同：prh 預設不查連結文字與引言區塊，Vale 跳過程式碼與 HTML 註解。

### 位移單位各不相同（VERIFIED，V5）

| 工具 | 位移單位 |
|---|---|
| `@babel/parser`、`oxc-parser` | UTF-16 |
| `@swc/core` | UTF-8 位元組，從 1 起算 |
| tree-sitter | UTF-8 位元組；欄位也是位元組 |
| ast-grep | 位移是位元組；欄位是 code point |
| Vale | rune（code point） |
| textlint／prh | UTF-16 |
| S1 原型 | code point，結束位置不含 |

一個漢字在 UTF-8 是 3 個位元組、在 UTF-16 是 1 個單位。混用時，第一個漢字之後的每個位置都會錯。

### 斷詞不能當精確率過濾器（VERIFIED，D4，單一判讀者）

- 以 ICU（`Intl.Segmenter`）做整詞比對，至少藏起 26 個真錯誤，例如「文檔」被切成兩個字 13 次。它擋下的 31 個非詞，以例外清單都能處理。相對於「子字串比對加例外」，淨效果是負的。
- jieba 另把約 140 個以上的中國大陸用語藏在較長的詞裡。
- CKIP 工具是 GPL-3.0，線上服務限學術非營利；jieba-zh_TW 的詞典推定源自 CKIP。兩者都不能隨 Formosa 散布（`verify/licences.md` X4）。

### 既有 zh-TW 檢查器都自建引擎（第一輪，未被修正）

兩個 twlint 版本（TypeScript）、twlinter（Rust）、zh-tw-lint（單一 Python 檔）、zhtw-mcp（Rust），以及中文排版工具 zhlint、lint-md、autocorrect，都沒有建在 Vale 或 textlint 上（`dossiers/lint-engines.md`）。這佐證了「通用引擎不適合」，也表示自建本身不是差異。

### S1 原型的引擎特性（VERIFIED，`spikes/e1-rules/README.md`）

- 只用 Python 標準函式庫；沒有網路、子行程、`eval` 或 `exec`。
- 決定性：同樣輸入的輸出逐位元組相同。
- 每個字串約 0.1 毫秒；222,493 個字串約 20 秒。
- 輸入有一行不是 JSON 時，回報並以 2 結束。
- 比對前遮罩：`{var}`、`{{var}}`、`${var}`、`%{var}`、printf 的 `%s` 與 `%1$s`、ICU 的 plural／select 語法（分支內的文字仍會檢查）、HTML 標籤與實體、URL、反引號程式碼。每個字元換成一個私用區字元，位移不變。

S1 README 列了 17 項已知的缺口與限制。和引擎設計有關的是下列幾項（編號是本 ADR 自己的）：

1. Fluent 的 placeable 沒有遮罩。
2. 占位符本身帶有錯誤細節時，「去掉占位符後是否還有內容」的判斷會錯。
3. 不分「使用」與「提及」：被描述的符號也被當成使用。
4. 角色未知時，沒有逐項的「略過」設定。
5. 沒有逐專案調整嚴重度的機制。
6. ERR-001 與 VAL-001 會對同一字串重複回報。
7. 只看單一字串，不看同一畫面的其他字串。
8. 只有訊息，沒有修正文字。
9. 大量命中的規則：在 222,493 個字串上，OFF-002 每萬字串 70.3 次、EMO-003 每萬字串 44.2 次（ADR 0010 建議改成 profile 開關）。
10. 短樣式會跨詞界誤中。修法是收窄樣式或加例外，不需要斷詞器。

### 其他引擎的可借鑑做法（第一輪，`dossiers/lint-engines.md`）

穩定的逐條 rule ID、以規則範例當測試（prh）、以 context hash 做抑制與 baseline（Harper）、低誤判優先與只讀 repo 內設定（typos）、修正後重新檢查（Vale，但 V3 顯示它抓不到 ICU 損壞）。

## 建議與採用理由

採用方案 D：自己寫小核心，不把 Vale 或 textlint 當必要相依。之後從 ADR 0002 的資料產生 Vale 規則包，給已經在用 Vale 的團隊。

核心的參考實作依 ADR 0004 的決定（D6，2026-12-17）用 Python 標準函式庫寫，讀 ADR 0002 的規則資料，並以 JSON Schema 驗證。是否另做編譯核心，等 Phase 3 之後的閘門量測（ADR 0004）。

核心負責以下工作：

1. **擷取**：依 ADR 0007 的分層，從語系檔與程式碼取出字串、位置與角色線索。
2. **遮罩**：占位符、ICU 語法、HTML 與 Markdown 結構、跳脫字元在比對前遮罩，位移不變。補上 Fluent placeable。
3. **位移正規化**：內部只用一種單位，在每個 parser 的介面轉換，輸出時依格式（JSON、SARIF、GitHub annotation）換成行與欄。S1 用 code point；第一輪的擷取研究建議 UTF-8 位元組。Phase 1 以含 BMP 外字元的測試決定。
4. **抑制與 baseline**：行內抑制註解要寫 rule ID；baseline 用穩定的 fingerprint，讓既有 repo 可以先不擋舊問題（ADR 0009）。
5. **輸出與結束碼**：JSON 報告有 JSON Schema。「設定或載入失敗」與「有發現」用不同的結束碼。
6. **安全**：不連網、不執行被掃描 repo 的程式、不載入 repo 內的外掛程式碼。輸出中的原文片段要截斷並跳脫（ADR 0009）。
7. **不用斷詞器當精確率過濾**：用收窄的樣式與例外清單處理跨詞界誤中（ADR 0005）。

## 放棄其他方案的理由

- **方案 A**：漏抓漢字、修正會破壞 ICU、程式碼檔的處理不符需求，也裝不下情境事實。保留為匯出目標。
- **方案 B**：需要 Node；載入失敗與 lint error 無法分辨，在 CI 中會被當成「有問題」或「沒問題」而不是「設定壞了」；裝不下情境事實。
- **方案 C**：見 ADR 0005。

## 影響與長期維護

- 要維護：格式 parser 的介面、遮罩、位移轉換、抑制、baseline、輸出格式。這比比對本身多很多。
- 所有修正都要經過 ADR 0008 的保護與事後結構比對。
- Vale 規則包是衍生產物，要跟著資料一起測試。匯出檔算程式碼還是資料，是 ADR 0012 還沒有決定的邊界情形。

## 潛在風險

- 自寫 parser 在少見格式上出錯。緩解：T1 格式依 ADR 0007 的順序逐一加入，每種格式有跳脫與編碼的測試。
- 位移轉換錯誤導致回報位置或修正位置錯。緩解：測試含 BMP 外字元與跳脫序列的案例。
- 與其他自建 zh-TW 檢查器的功能重疊，讓使用者難以選擇。緩解：定位見 ADR 0001。

## 未來遷移成本

- 規則在資料檔中，換引擎或換語言不必重寫規則（ADR 0002、0004）。
- 若日後改用外部引擎承載部分規則，只需要新增一個匯出目標。
- 輸出格式與結束碼一旦公開，就要維持相容。

## 重新檢討的條件

- Vale 或 textlint 支援漢字感知的詞界，並能承載情境事實類規則。
- Phase 3 之後的閘門量測（ADR 0004：安裝阻力、速度、擷取需求）決定加做編譯核心。
- 有可散布的 zh-TW 斷詞資源，在 P5 語料上證明能減少誤報而不藏起真錯誤。
- 實際使用中，抑制或 baseline 的設計無法處理大型既有 repo。

## 證據來源

Phase 0 工作筆記（未公開）：

- `verify/engines-extraction.md`：V1、V2、V3、V4、V5、V7、V12。
- `verify/integration-evaluation.md`：D4（斷詞）。
- `verify/licences.md`：X4（CKIP、jieba-zh_TW）。
- `spikes/e1-rules/README.md`：S1 引擎特性與已知缺口。
- `dossiers/lint-engines.md`：各引擎的機制比較與可借鑑做法（第一輪；本 ADR 只用未被後續修正的部分）。

公開文件：

- [../research/comparison-matrix.md](../research/comparison-matrix.md)
- [../research/experiments/e1-ui-role-rules.md](../research/experiments/e1-ui-role-rules.md)
