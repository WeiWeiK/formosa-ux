# 功能缺口分析

狀態：Phase 0 研究完成，尚未有可用程式。證據日期：2026-12-16。

本文回答 REQUIREMENTS §十七 的「功能缺口分析」：既有工具是否已經在檢查 zh-TW 產品介面文字？Formosa UX 能補上的缺口在哪裡？哪些缺口連 Formosa 自己的原型也還沒補上？

閱讀說明：

- 證據來自 Phase 0 工作筆記（未公開），寫成「工作筆記 `gaps/g11-competitors.md`」這種形式。主要依據是 round 3 的 G11 競品補查，以及 round 2 的實驗與查核。
- 比例都寫出分母；方括號是 exact Clopper-Pearson 95% 信賴區間。VERIFIED、REPORTED、UNKNOWN 的意思見[研究文件索引](README.md)。
- G11 的計分與判讀都由單一標註者完成（G11 的 agent，與 E1 作者、critic 屬同一模型家族），沒有 κ。TMS／CAT 只讀了廠商文件，沒有帳號，也沒有實測。
- 研究結論的總覽在 [phase-0-report.md](phase-0-report.md)；逐項比較在 [comparison-matrix.md](comparison-matrix.md)。

## 1. 方法

### 1.1 分層

沿用 round 1 的分法：

- **詞彙層：** 用語、標點、字形。例如中國用語、簡體字混入、全形與半形。
- **介面層：** UI 角色、內容設計規則、角色來源與風格 profile。

詞彙層的缺口在 E2 與 G5 處理（見 4.6 節）。下面的計分只算介面層。

### 1.2 介面層的 8 項能力

G11 在量測前固定了 8 項能力，每項等權（工作筆記 `gaps/g11-competitors.md` §0.2）：

| 代號 | 能力 | 怎樣才算有 |
|---|---|---|
| A1 | UI 角色模型 | 至少 4 種 UI 角色，而且角色會改變跑哪些檢查或門檻。只有逐字串長度上限，或自由文字的 context 欄位，不算 |
| A2 | 情緒與口語 | 內建檢查驚嘆號、感嘆詞或句末語氣詞、表情符號、祝賀、過度道歉，而且對中文有效 |
| A3 | 行銷誇飾、空洞修飾、AI 慣用語 | 內建，對中文有效 |
| A4 | 公文腔、冗詞、介面自我描述、「點此」 | 內建，對中文有效 |
| A5 | 依角色的缺少資訊 | 內建檢查籠統錯誤、確認框沒說操作的目標或後果、權限不足沒說怎麼辦等。翻譯 QA 的「漏譯」不算 |
| A6 | 情境事實 | 能吃進結構化的系統行為事實（可否復原、連帶刪除、能否重試、誰能授權），並據以檢查文字 |
| A7 | 風格 profile | 內建可切換的風格設定，例如稱謂、冒號寬度、中英間距 |
| A8 | 角色來源 | 自動推斷角色（依 key、元件、檔案結構），或從程式碼與語系檔擷取並區分使用者看得到的文字 |

計分：內建且在一手文件或原始碼中看到，1 分；只有一部分（例如只對英文有效），0.5 分；沒有，或只能靠使用者自己寫規則，0 分。

兩個分數：

- **A_det：** 只算確定性、離線可跑、內建的檢查。這是主分數，因為 Formosa 的定位是離線、確定性。
- **A_any：** 另外加上 AI 功能，但文件要明說。

### 1.3 預先登錄的判讀規則

- **R1：** 任一工具 A_det ≥ 6.5/8，就表示「已有工具做到介面層 80%」，定位要改成貢獻、分叉或整合。
- **R3：** 沒有工具達到 R1，就是「沒有工具做到 80%」。
- **R4：** 任一工具 A_any ≥ 6.5，就表示「對已經在用該平台的團隊，有線上 AI 替代品」。
- **R5：** 某項能力沒有任何受查工具在 A_det 拿到 1 分（VERIFIED），而且屬於 REQUIREMENTS 核心優先順序第 1 到 3 項，就算「目前站得住」；有工具拿到 1 分，就「不能宣稱獨有」。

### 1.4 查了哪些東西

| 類別 | 範圍 |
|---|---|
| TMS／CAT 的 QA | Crowdin、Lokalise、Phrase TMS、Phrase Strings、Smartling、Transifex、Weblate、Pontoon、Xbench、Verifika、Okapi CheckMate、memoQ、Trados，共 13 個 |
| 擴充市集與套件 | VS Code Marketplace、Open VSX、PyPI、Chrome Web Store |
| 直接競品與前例 | KoukeNeko/ui-microcopy、KoukeNeko/ui-microcopy-eval、jdkato/microcopy |
| 詞彙工具 | zhtw-mcp、twlint、OpenCC 及其他（round 2 實測） |
| 通用檢查引擎 | Vale、textlint（round 1 與 round 2） |
| 公部門資源 | PDIS 設計系統、政府網站相關規範（round 2） |

## 2. 結論

1. **沒有工具做到 Formosa 介面層的 80%（R3 成立）。** 競品中最高的 A_det 是 ui-microcopy 的 3.5/8。R1、R4 都不成立。
2. **TMS／CAT 的 QA 是雙語、結構性的檢查**：placeholder、標籤、數字、術語、長度、一致性。zh-TW 特定檢查 0/13，依 UI 角色檢查 0/13。
3. **實際的替代品是 AI QA。** 13 個平台中有 4 個（4/13 = 0.308 [0.091, 0.614]）可以讓 LLM 依風格指南評語氣與風格。缺點是要連網（Weblate 可以自架並接本機模型）、要付費、結果不具確定性，而且沒有針對 zh-TW 介面文案的公開校準。
4. **最接近的工具是 ui-microcopy。** 它有 11 個 UI 角色、依角色的規則與長度上限，但沒有缺少資訊的檢查、情境事實、profile、公文腔與行銷誇飾規則。它沒有授權檔，程式與詞表都不能重用。
5. **目前站得住的差異化**（依 R5 與 G11 §6，加上協調者的整理）：
   1. 依角色與結構化情境事實的缺少資訊檢查（A5、A6）；
   2. zh-TW 介面文字的公文腔、冗詞、行銷誇飾規則（A3、A4），並量過精確率；
   3. 可切換的風格 profile（A7）；
   4. 可以匯出到 Vale、Weblate、Crowdin Enterprise 自訂 QA，也能當 AI QA 風格指南輸入的規則格式；
   5. 母語人士標註、授權開放的評估語料（協調者提出，G11 沒有列；目前還不存在）。
6. **「站得住」不等於「做得好」。** 第 1 項正是 E1 原型最弱的地方：需要情境的缺陷只抓到 10/53。
7. **不能再當差異化的：** 第一個 zh-TW 介面角色 linter；「skill 加 CI linter」的包裝；介面 linter 內建中國用語檢查；給 app 內模型輸出用的執行期契約；依角色的長度上限；依 key 推斷角色；情緒與口語規則。

## 3. 介面層計分

| 工具 | A_det（/8） | A_any（/8） | 說明 |
|---|---|---|---|
| Crowdin、Weblate | 0.5 | 2.5 | A8 部分（讀語系檔）；AI QA 依風格指南評語氣，並使用 key 等介面情境 |
| Lokalise、Transifex | 0.5 | 2.0 | AI QA 依風格指南評語氣 |
| Trados | 0.5 | 2.0（REPORTED） | 一手文件回 403，只有二手說明 |
| Smartling | 1.0 | 1.0 | 有禁用 emoji 的選項（A2 部分）；它的 LQA Agent 明說不評語氣 |
| Phrase TMS、Phrase Strings、Pontoon、Xbench、Verifika、Okapi CheckMate、memoQ | 0.5 | 0.5 | 只有 A8 部分 |
| ui-microcopy | 3.5 | 5.0（逐項取大為 4.0；延伸算法 6.0） | A1、A2 各 1；A3、A4、A8 各 0.5 |
| jdkato/microcopy | 3.0 | 3.0 | 全部只對英文有效；A8 依 key 推斷角色，給 1 |
| S1（Formosa 原型，只當對照） | 7.0 | 7.0 | A8 為 0：只吃帶角色欄位的輸入，不推斷。7.0 只表示有這些能力，不表示做得好 |

ui-microcopy 在最寬鬆的算法下離 R4 門檻只差 0.5，但它不是線上平台的功能，而是要搭配 LLM agent 使用的 skill。

## 4. 各類工具的發現

### 4.1 TMS／CAT 的 QA

工作筆記 `gaps/g11-competitors.md` §2。

| 判讀 | 結果 |
|---|---|
| T1：zh-TW 特定的內建檢查 | 0/13 [0.000, 0.247]。有一般中文或 CJK 處理的是 6/13 = 0.462 [0.192, 0.749]。Crowdin 的術語一致與拼字檢查只支援簡體中文 |
| T2：依 UI 角色的內建檢查 | 0/13 [0.000, 0.247]。最接近的是逐字串或逐 key 的長度上限，這不是角色 |
| T3：內建、非 AI 的語氣或完整度檢查 | 語氣只有 Smartling 的禁用 emoji 選項，1/13，算部分（0.077 [0.002, 0.360]）。訊息完整度 0/13；「空譯文」檢查的是翻譯有沒有做完，不是訊息本身完不完整 |
| T4：AI QA 依風格指南或品牌語氣評語氣、風格 | 4/13 = 0.308 [0.091, 0.614]（Crowdin、Lokalise、Transifex、Weblate），另有 Trados（REPORTED）。Phrase 與 memoQ 的 AI 只給分數 |
| T5：能不能只檢查單語 zh-TW 文字 | 完全可以 0/13；部分可以 7/13 = 0.538 [0.251, 0.808]，而且都要掛在翻譯專案或原文 QA 底下；不行 5/13；UNKNOWN 1/13。沒有一個工具把單語撰寫當主要模式 |
| T6：能不能承載 Formosa 的規則 | 正規式樣式 10/13 = 0.769 [0.462, 0.950]；依角色分流 2/13 = 0.154 [0.019, 0.454]（Crowdin Enterprise 的自訂 JS、Weblate 的自訂 Python 檢查）；依情境事實的檢查也只有這兩個，而且只能部分承載，因為 context 是自由文字或旗標，不是結構化欄位 |

### 4.2 擴充市集與套件

工作筆記 `gaps/g11-competitors.md` §3。以「zh-TW 介面文案 QA」為準（K1）：

| 通道 | 查詢與回傳 | K1 |
|---|---|---|
| VS Code Marketplace、Open VSX | 13 個關鍵字 × 2 個通道，去重後 1,046 個結果；9 組超過 100 筆，只看了前 100 筆 | 0/1,046 [0.000, 0.004] |
| PyPI | 969,283 個專案中名稱比對命中 110 個；網站搜尋頁會擋自動化存取（UNKNOWN） | 0/110 [0.000, 0.033] |
| Chrome Web Store | 12 個上架頁，4 頁只回外殼（UNKNOWN） | 0/8 [0.000, 0.369] |

鄰近類別有：簡繁混用檢查、中英間距與標點、中文散文的 AI 腔檢查、轉成臺灣用語的工具、在網頁上標出中國用語的瀏覽器擴充。沒有一個是介面文案 QA。其中兩份 MIT 授權的詞表（788 筆與 762 組）記為詞彙中間層的候選來源，沒有抄錄，也沒有評估。

### 4.3 KoukeNeko/ui-microcopy

工作筆記 `gaps/g11-competitors.md` §4.1–§4.5；`verify/critic.md` Q1。

- **狀態（VERIFIED，2026-12-16）。** 2026-09-30 建立，最後一次 push 是 2026-10-06；15 個 commit；0 stars；沒有授權檔，視為保留所有權利。
- **形式。** 一支 654 行、只用標準函式庫的 CLI linter，加上一個 Claude Code skill。
- **規模。** 14 個角色值（11 個 UI 角色、generic、2 個文件角色），其中 12 個有長度上限；25 個規則 id；另有 40 條中國用語與 7 個白名單詞；36 個自我測試。
- **限制。**
  - 不擷取字串，也不從 key 或程式碼推斷角色；每筆字串要自己帶角色。
  - 遇到不認得的角色不會提示錯誤，限定角色的規則就靜默不跑。
  - 內部不一致：角色說明允許確認對話框在按鈕能回答時用問句當標題，檢查器卻把問號結尾的對話框標題都報成 error。
- **與 Formosa 原型 S1 的重疊很小。** 依單人判斷，ui-microcopy 的規則在 S1 有對應的是 9/25 = 0.360 [0.180, 0.575]；S1 的規則在 ui-microcopy 有對應的是 11/39 = 0.282 [0.150, 0.449]。S1 的 13 條缺少資訊規則中，12 條在 ui-microcopy 沒有對應（12/13 = 0.923 [0.640, 0.998]）。
- **同題比較。** 見 [phase-0-report.md](phase-0-report.md) 5.2 節：召回 66/141 對 S1 的 68/141（p = 0.89，差異不顯著）；clean 命中 42/160 對 3/160，差異主要來自問句標題、長度與第二人稱這類慣例。
- **對 Formosa 的意義。** 只能借鑑原則，不能取用程式、規則或詞表。

### 4.4 ui-microcopy-eval

工作筆記 `gaps/g11-competitors.md` §4.3。

- 它量的是「skill 有沒有讓模型寫得更好」，不是「linter 抓得準不準」。題目沒有缺陷標註，所以不能當 Formosa 的偵測基準。
- 規模：v2 有 32 份 held-out brief，2,016 份生成。
- 作者自報的結果（REPORTED，沒有重跑；人工校準只有一位評分者）：
  - skill 相對對照組的淨通過差 +8 pp [+1, +15]。
  - LLM 評審標出的 27 則中，人工只同意 1 則（1/27 = 0.037 [0.001, 0.190]），κ 約 0。
  - 把 linter 當生成後的過濾器：−1 pp [−3, 0]。
  - 只給 brief 時，315 個 zh-TW 字串中出現中國用語的比例是 0.0%（0–1%）。
  - 盲評者接受 97% 的對照組輸出。

### 4.5 jdkato/microcopy 與 Vale 套件庫

工作筆記 `gaps/g11-competitors.md` §4.6。

- Vale 規則包，MIT，v0.1.0 於 2026-11-23 發布，0 stars；已收錄在 Vale 官方套件庫。
- 16 條規則，全部針對英文。
- 它的 I18n View 讀 JSON／YAML 語系檔，依 key 名稱或上層 map 名稱把字串分成 label 與 message 兩類；5 條標籤規則只在語系檔上跑。這是現成、離線、確定性的「依 key 推斷角色」前例，所以依 key 推斷角色不能當 Formosa 的差異化。
- Vale 官方套件庫 45 個套件中，中文套件是 0/45 [0.000, 0.079]。

### 4.6 詞彙工具

| 工具 | 發現 | 依據（工作筆記） |
|---|---|---|
| zhtw-mcp | 2,014 條規則（1,986 條啟用），只有 Base 與 Strict 兩個 profile，沒有 UI 角色，能讀的格式不多。在乾淨層的旗標中，誤報占 83/100 = 83.0% [74.2, 89.8]，標記率 1,515/53,332 = 2.84% [2.70, 2.99]（以記錄計）；JSON 模式不偵測簡體字。不適合當預設後端 | `verify/competitors-lexical.md`、`experiments/e2-lexical.md` |
| twlint | 在 VS Code 語系檔上實跑，標記 514/30,017 = 1.71%，可自動修正 41 條；E1 非詞彙缺陷召回 0/141。授權是修改過的 Apache 授權，另附 TRADEMARK 檔 | `verify/competitors-lexical.md`、`verify/licences.md` C10 |
| OpenCC 臺灣詞組表 | 876 條，Apache-2.0。當成平面禁用詞表時，在 VS Code 語系檔標記 8.0% 的字串 | `verify/competitors-lexical.md`、`verify/licences.md` X2 |
| 現成的簡體字集 | 以「有不同繁體候選」定義簡體字時誤報很多：一個現成工具標記了 VS Code 語系檔 28.9% 的字串。關鍵條件是「不在 Big5」 | `verify/competitors-lexical.md` |
| Unihan 簡體專用字 1,903 字（F-min R1） | 在 50,845 句寬鬆授權語料上誤報 0；但在同樣語料中找到的 25 句真錯誤，只抓到 2 句（2/25 = 8% [1.0, 26.0]） | `verify/competitors-lexical.md` |

結論：詞彙層有不少工具，但沒有一個同時「量過低誤報」又「授權開放」（`gaps/g11-competitors.md` §3.3 M2）。Formosa 的 error 級只放字元層；詞彙規則只到 warning 或 info（[phase-0-report.md](phase-0-report.md) 5.3、5.4 節）。

### 4.7 通用檢查引擎

工作筆記 `verify/engines-extraction.md`。

- Vale 預設的詞樣板在漢字之間比對不到詞，而且不顯示錯誤（V1）。`vale fix --apply` 會破壞 ICU 訊息（V3）。程式碼檔只查註解；`.vue`、`.svelte`、`.dart` 只能整檔當純文字（V7）。
- textlint 16 宣告 `engines.node >= 22.12`，但在已停止支援的 Node 20 上實測也能跑；設定載入失敗時只印「No rules found」並以 1 結束；加 `--output-file` 時一律以 0 結束（V4）。
- 兩者都可以承載詞對照規則（6,034 筆結果相同，V12），但沒有 UI 角色、情境事實與 zh-TW 介面規則。它們適合當匯出通道，不適合當硬性相依。

### 4.8 公部門與公開規範

| 資源 | 發現 | 依據（工作筆記） |
|---|---|---|
| PDIS 設計系統 | 有公開的政府設計系統：MIT，與國發會合作；2022-10-25 後沒有 commit，自述尚未完成。UI 文案規則只有按鈕頁 3 句 | `verify/style-locale-content.md` §5 |
| 政府 UI 文案指南 | 沒有找到 | `verify/style-locale-content.md` §5 |
| Microsoft zh-TW 在地化風格指南 | 最接近的 zh-TW 產品風格指南，但只能引用，不能改寫進規範 | `verify/licences.md` X5 |
| 教育部《重訂標點符號手冊》 | CC BY-NC-ND 2.5 TW，只能引用條目名稱與位置 | `verify/style-locale-content.md` §12 |
| 行政院《文書處理手冊》 | OGDL，可改寫；但另有持續更新的官方釋例，政府 profile 的數字規則可能與之衝突 | `verify/licences.md` C3、`verify/style-locale-content.md` §13 |
| 樂詞網（NAER）兩岸對照 | OGDL 版 CSV 現在可以下載，可依 OGDL 引用 | `gaps/g5-lexical-middle.md` |

## 5. 逐項判讀

| 能力 | 有競品 A_det＝1（VERIFIED）嗎 | 核心優先 1–3？ | G11 判讀 | Formosa 原型 S1 的現況 |
|---|---|---|---|---|
| A1 UI 角色模型 | 有：ui-microcopy | 是 | 不能宣稱獨有 | 有；角色不明時降級或略過 |
| A2 情緒與口語 | 有：ui-microcopy | 是 | 不能宣稱獨有 | E1 召回 18/21（口語人格情緒） |
| A3 行銷誇飾、空洞修飾、AI 慣用語 | 沒有（ui-microcopy 0.5） | 是 | 目前站得住 | E1 召回：過度行銷 9/12、空洞修飾 6/6、AI 慣用語 9/10 |
| A4 公文腔、冗詞、介面自我描述、點此 | 沒有（ui-microcopy 0.5；jdkato 英文 0.5） | 是 | 目前站得住 | E1 召回：公文腔冗長 17/24 |
| A5 依角色的缺少資訊 | 沒有（jdkato 英文 0.5） | 是 | 目前站得住 | E1 召回 16/40；規則精確率 15/19 |
| A6 情境事實 | 沒有 | 是 | 目前站得住 | 情境子集召回 10/53；事實 schema 未定 |
| A7 風格 profile | 沒有 | 是 | 目前站得住 | 4 個開關，35/40（「請」沒有開關） |
| A8 角色來源 | 有：jdkato（英文，依 key 分兩類） | 否 | 不能宣稱獨有，也不是核心 | 沒有；擷取器尚未實作 |

補充：

- A3 中的「AI 慣用語」，中文散文工具已經有了（zh-style-mcp、PlainTone）。站得住的是「zh-TW 介面文字中的行銷誇飾與空洞修飾」。
- E1 的召回都是 360 題合成 held-out 上的結果，標籤出自同一模型家族（見 [phase-0-report.md](phase-0-report.md) 2.3 節）。

## 6. Formosa 自己也還沒補上的缺口

R5 只說明別人沒有。下表是 Formosa 原型自己的缺口，依證據排列。

| 缺口 | 證據（工作筆記） | 需要什麼 |
|---|---|---|
| 需要情境的缺陷抓不到 | 情境子集召回 10/53 = 0.189 [0.094, 0.320]；轉接後 14/53（`experiments/e1-eval.md`） | 情境事實 schema，並找真實專案試行（`verify/critic.md` G3） |
| 「require」型檢查認不出換句話說 | E1-R1 的 3 個誤報都來自這裡，其中 2 個是 error 級；理由正確的情境規則發現只有 9/18 = 0.500 [0.260, 0.740] | 擴充標記說法並容忍改寫，否則降為 warning 或 info |
| 依 key 猜角色時，缺少資訊規則沒用 | 3/30 = 0.100 [0.021, 0.265]（`experiments/e1-eval.md`） | 角色改從宣告或元件取得；key 推斷的角色不觸發 error |
| 語意類缺陷 | 12/141 = 0.085 [0.045, 0.144]，但「錯誤宣稱系統能力」19 題中有 9 題；事後上限：只用文字規則 0.702，加上情境事實 0.894 | 語意審查層沒有測（`verify/critic.md` G7） |
| 翻譯腔 | 同類別召回 0/14；每個句型都有正當用法 | 低層級的文字規則，邊界情況交給語意審查 |
| 同字配對 | 5 組只分對 1 組（轉接後 2 組） | 引擎目前沒有的事實欄位 |
| 術語不一致、重複畫面資訊 | 2/9（兩則都是假象）、0/7 | 專案詞彙表與避用詞；畫面欄位 |
| 規則過度貼合 | 開發集 30/30，held-out 0.482；39 條中 20 條在 E1-R1 主分析中沒有觸發 | 新的、封存的 held-out，每次發行只量一次 |
| 詞彙召回 | 漏字語料上 F-min 加中間層只有 0.296 [0.207, 0.399]；主要漏在開發工具用語，以及用 Big5 合法字代寫的簡體（`gaps/g5-lexical-middle.md`） | 英文原文詞義規則、臺灣詞界保護，再重量誤報 |
| 擷取 | 只有原型，不擷取；30/33 有硬編碼（`gaps/g12-census.md`） | T1 解析器、T2 範本文字節點、只回報的 T3 |
| 寫回與自動修正 | 位元組層級定位會漏掉跳脫或分段的詞（`verify/engines-extraction.md` V13）；修正品質沒有評估（`verify/critic.md` G14） | 解碼、保留位移對照、重新編碼；占位符與標記比較器 |
| 評估 | 沒有母語標註；held-out 中 codex 產出的題目條款未確認 | 至少兩位臺灣母語內容設計者撰寫並標註的新 held-out |

## 7. 生態系的缺口

這些不是某個工具的缺功能，而是整個 zh-TW 介面文字領域缺少的東西：

- **沒有政府的 UI 文案指南。** PDIS 設計系統只有按鈕頁 3 句原則（`verify/style-locale-content.md` §5）。
- **最接近的產品風格指南不能改寫。** Microsoft zh-TW 指南只能引用；教育部標點手冊禁止改作。
- **沒有臺灣使用者對「你／您」偏好的研究。** round 1 與 critic 都沒有找到（`verify/critic.md` §5）。已上線的產品分成兩邊（[phase-0-report.md](phase-0-report.md) 6.7 節）。
- **沒有量過誤報、授權又開放的中間層詞表。** 候選來源有 NAER 的 OGDL CSV 與兩份 MIT 詞表，都還沒評估。
- **沒有中文的 Vale 規則包**（0/45）。
- **沒有 zh-TW 介面文字的偵測基準。** 已查到最相關的公開評估（ui-microcopy-eval）量的是生成品質，而且沒有授權。

## 8. 可以接上的通路

依 T6（`gaps/g11-competitors.md` §2.3、§4.6），Formosa 的規則資料可以另外發布到下列地方。這些是通路，不取代規範本身。

| 通路 | 能承載什麼 | 不能承載什麼 |
|---|---|---|
| Crowdin Enterprise 自訂 QA（沙箱中的 JS） | 正規式樣式；依 key、context、maxLength 分流 | 結構化情境事實（context 是自由文字） |
| Weblate 自訂檢查（Python） | 正規式樣式；依 context、旗標、說明分流 | 同上 |
| Vale 規則包（View 機制） | 離線的樣式規則；依 key 的角色分流 | 依情境事實的檢查 |
| AI QA 的風格指南輸入（Crowdin、Lokalise、Transifex、Weblate） | 規範文字與例句 | 確定性與可重現性 |

## 9. 反面證據

G11 主動找的反面證據（工作筆記 `gaps/g11-competitors.md` §7）：

1. **模型生成的 zh-TW 介面文字可能本來就大多可以接受**（4.4 節的作者自報數字，REPORTED）。如果成立，Formosa 的價值更依賴缺少資訊與情境類規則（最難量的部分），以及人寫、翻譯或舊系統留下的文字。
2. **介面文案 linter 在開源端的採用訊號弱。** ui-microcopy 與 jdkato/microcopy 都是 0 stars；一個 fr-CA 語系檔 linter 把 CI 掃描放在付費層。Vale 規則包不太靠 stars 散布，所以這只是弱訊號。
3. **「離線」不再是 AI 路線的硬限制。** AI QA 已經在 4 到 5 個主流平台上，Weblate 可以接本機模型。
4. **團隊可以自己寫。** Crowdin Enterprise 與 Weblate 的自訂檢查，讓團隊能自己寫依 key 的 zh-TW 規則。Formosa 的規則如果不夠好，團隊用平台內建的擴充也做得到。

## 10. 尚未確認

工作筆記 `gaps/g11-competitors.md` §8：

1. Transifex 各檔案格式的預設檢查清單（要登入）。
2. Trados QA 的一手文件（回 403），以及它的 AI 審閱是否真的會評語氣。
3. Lokalise 的 AI LQA 是否使用 key 說明、截圖等介面情境。
4. Phrase Auto LQA 的類別，以及是否吃風格指南。
5. lexiQA 的 zh-TW 規則內容（線上 API，沒有公開的規則清單）。
6. 4 個只回外殼的 Chrome 上架頁。
7. Packagist 上名為 traditional-chinese-lint 的 PHP 套件（網頁搜尋看到，還沒讀）。
8. 各平台的拼字或文法檢查對 zh-TW 是否有效。
9. AI QA 在 zh-TW 介面文案上的實際表現（需要帳號與付費）。
10. 市集中超過 100 筆的 9 組查詢，只看了前 100 筆。

## 11. 對 MVP 的意義

依 G11 的判讀（工作筆記 `gaps/g11-competitors.md` §6 與 `round3-results.json` 的 G11 摘要）與協調者的立場：

- 定位不以 UI 角色模型、情緒口語規則或中國用語詞表當主打。
- MVP 往 A5、A6（缺少資訊加結構化情境事實）與 A7（profile）走；補上 zh-TW 介面的 A3、A4 規則。這正是 E1 最弱的地方，所以要先有母語標註的基準，才能宣稱品質。
- 以單語 zh-TW 撰寫為主要模式（T5：沒有受查工具這樣做）。
- 規則格式要能匯出到 Crowdin Enterprise 自訂 QA、Weblate 檢查與 Vale 規則包（T6）。
- 把 AI QA 平台當成 Formosa 規範的使用者，而不是能力上的對手。
- 詞彙層照 E2 與 G5 的結論：error 只放字元層。

MVP 的範圍、非目標與驗收條件見 [mvp.md](../planning/mvp.md)；相關決策見 [ADR 索引](../adr/README.md)。
