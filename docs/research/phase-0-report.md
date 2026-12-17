# Formosa UX Phase 0 研究報告

狀態：Phase 0 研究完成，當時尚無可用程式。本文寫作時，提出的架構方向都是提案，對應的 ADR 都是 Proposed。2026-12-17 擁有者接受了全部 12 份 ADR，並決定了 D1、D2、D3、D4、D6，見第 9 節。本文其他各節保留寫作時的內容，只在已決定的地方加上 2026-12-17 的註記；研究結果沒有改。仍待決的事項列在 [decisions-needed.md](../planning/decisions-needed.md)。

證據日期：2026-12-16。決定日期：2026-12-17。

## 閱讀說明

- 本文的證據來自 Phase 0 工作筆記（未公開）。文中寫成「工作筆記 `verify/licences.md`」這種形式，反引號內是工作筆記的檔名，§ 是該檔的章節。工作筆記含第三方文字、語料字串與尚未決定授權的測試題，所以不放進 repo，原因見[研究文件索引](README.md)。
- 每個比例都寫出分母。方括號是 exact Clopper-Pearson 95% 信賴區間。
- 狀態標記：VERIFIED 表示在原始碼、官方文件或實際執行中確認；REPORTED 表示只有作者、廠商或二手的說法，沒有獨立重現；UNKNOWN 表示無法取得或無法確認。
- 同一件事有多輪結果時，以較晚的一輪為準（round 3 > round 2 > round 1）。被後續輪次更正的 round-1 數字，本文不再使用（見 2.4 節）。
- 文中的 REQUIREMENTS 指擁有者提供的專案需求文件（工作筆記，未公開）；各節摘要見 [requirements-summary.md](../planning/requirements-summary.md)。
- 「協調者」指 Phase 0 負責整合三輪研究、寫出這些文件的 agent。文中的「協調者建議」不是決定。
- **所有標籤都出自同一個模型家族**：Claude；部分測試題的措辭由 codex 產生，再由 Claude 審過。文中的 κ 都是同一家族的重測一致性，不是標註者之間的一致性。目前沒有任何臺灣母語人士參與標註。這是本文所有品質數字共同的限制。

## 1. 摘要

以下的數字都是 Phase 0 的內部參考，不是產品的品質宣稱（D3，見第 9 節）。品質相關的數字，標籤都來自同一個模型家族（見閱讀說明）。

1. **定位。** Formosa UX 的方向是一個離線、確定性、授權開放的品質層，檢查的是使用者看得到的 zh-TW 產品介面文字。它由四部分組成：有版本、規則 ID 固定、可切換 profile 的書面規範；結構化的規則與用語資料；檢查器；評估語料。它不是 humanizer、簡繁轉換器、翻譯工具、prompt 集合，也不是設計系統。它不能宣稱是「第一個 zh-TW 介面角色 linter」，因為 KoukeNeko/ui-microcopy 已在 2026-09-30 建立（沒有授權檔）；也不能宣稱是官方或業界標準。
2. **既有工具沒有做到這一層；最接近的替代品是 AI QA。** 13 個 TMS／CAT 工具中，有 zh-TW 特定內建檢查的是 0/13 [0.000, 0.247]，依 UI 角色檢查的也是 0/13。13 個工具中有 4 個（4/13 [0.091, 0.614]）提供可依風格指南評語氣的 AI QA，但要連網、要付費，同樣的輸入不保證得到同樣的結果（Weblate 可自架並接本機模型）。依預先登錄的計分，沒有工具做到 Formosa 介面層 8 項能力的 80%；最接近的 ui-microcopy 是 3.5/8。
3. **E1：確定性規則抓得到語氣類問題，抓不太到需要情境的問題。** 原型 S1 在 360 題合成 held-out 上的判定是 PARTIAL（不穩、受標籤影響）。非詞彙缺陷召回 68/141 = 0.482 [0.397, 0.568]，乾淨題誤報 3/160 = 0.019 [0.004, 0.054]。語氣子集召回 58/88 = 0.659 [0.550, 0.757]；情緒、公文腔、行銷三類規則標記的 53 題全是缺陷（53/53 = 1.000 [0.933, 1.000]）。需要情境事實的缺陷只抓到 10/53 = 0.189 [0.094, 0.320]。
4. **與 ui-microcopy 同題比較：召回差異不顯著，乾淨題命中差很多，但差異主要來自風格慣例。** 召回 66/141 = 0.468 [0.384, 0.554] 對 68/141（exact McNemar p = 0.89；預先登錄的判讀：不確定）；乾淨題命中 42/160 = 0.263 [0.196, 0.338] 對 3/160。ui-microcopy 的乾淨題命中多半是問句標題、長度與第二人稱這類慣例判斷。S1 的優勢只在採用某一套尚未決定的風格時成立。
5. **用語層：error 級只放字元層。** zhtw-mcp 在乾淨層的旗標中，誤報占 83/100 = 83.0% [74.2, 89.8]，不適合當預設後端。字元層（F-min R1 的 1,903 字、S2′ 的 281 字、R3 相容表意字與部首）在已量的語料上誤報是 0；其中 R3 在 E2 的 16 個專案語料（222,493 筆）中沒有命中（P5 沒有跑 R3），它的 0 誤報沒有資訊量。自編的 195 詞中間層，沒有一個詞達到 error 門檻（≥ 299 個正確用法機會且 0 誤報），所以詞彙規則只到 warning 或 info。
6. **擷取：只靠語系檔不夠。** 分 11 層（10 種技術棧加政府與公民科技）抽的 33 個臺灣 repo（非隨機樣本）中，30/33 = 90.9% [75.7, 98.1] 有至少 20 個硬編碼 zh-TW 候選字串；只解析語系檔，只涵蓋 5/33 = 15.2% [5.1, 31.9]。MVP 需要語系檔解析、範本文字節點，以及只回報的通用字面值啟發式。
7. **引擎與整合。** 比對本身很簡單，價值在解析、抑制、baseline 與輸出。建議自建小核心，以規則資料（YAML 或 JSON 加 JSON Schema）為單一事實來源，不硬性相依 Vale 或 textlint。整合從 CLI 與 JSON 報告開始；CI 是關卡，agent 整合只有建議性質。自動修正預設關閉，只開放字元層與排版。
8. **有爭議的慣例做成 profile。** 你／您／省略、「請」、冒號寬度、「！」、「之」、確認標題用問句、中英間距、「繼續／開始使用」，在已查的風格指南與產品語系檔之間沒有共同做法。預設值由擁有者決定（2026-12-17 已決定：具名預設 `formal`，見第 9 節 D2）。
9. **評估要換成母語標註。** 對外發表任何品質數字之前，需要至少兩位臺灣母語內容設計者撰寫並標註新的 held-out。公開的「不應被標記」語料只用寬鬆授權來源；copyleft 語料只在測試時下載，不進 repo。（2026-12-17：擁有者不出母語標註的預算，不對外發表品質數字，見第 9 節 D3。）
10. **授權與名稱由擁有者決定。** 建議方案 C：程式碼 MIT；規範與規則、用語資料 CC BY 4.0；評估語料只有在 100% 原創時才用 CC0 1.0；以 REUSE 3.3 管理。替代方案是方案 D（Apache-2.0）。名稱的商標狀態是 UNKNOWN。（2026-12-17：授權已決定採方案 C；商標查詢仍待決，見第 9 節 D1、D7。）

## 2. 研究範圍與方法

### 2.1 三輪研究

| 輪次 | 做了什麼 | 工作筆記 |
|---|---|---|
| round 1 | 9 個主題的研究 dossier；共登錄 469 筆來源 | `dossiers/*.md`、`sources/*.json` |
| round 2 | 5 份對抗式查核（回到一手來源重做）；E1、E2 兩個預先登錄的實驗；E1 held-out 題組；規則原型；一份完整性批判 | `verify/*.md`、`experiments/*.md`、`spikes/e1-rules/README.md` |
| round 3 | 4 項缺口補查：競品類別（G11）、內容設計原則（G16）、詞彙中間層（G5）、擷取普查與效能（G12） | `gaps/*.md` |

round 1 的 9 個主題：臺灣繁中風格、術語資料、語系排版與無障礙、國際內容設計、檢查引擎、中文檢查器與直接競品、擷取與修正、情境判斷與評估、agent 與 CI 整合。

round 2 的查核分成授權（`verify/licences.md`）、競品與詞彙工具（`verify/competitors-lexical.md`）、引擎與擷取（`verify/engines-extraction.md`）、整合與評估（`verify/integration-evaluation.md`）、風格語系與內容（`verify/style-locale-content.md`），另有完整性批判（`verify/critic.md`）。

### 2.2 方法

- **預先登錄。** E1、E2、G5、G11、G12 與 critic 的快速檢查，都在量測前寫下門檻與判讀規則，並記錄 sha256。事後加做的分析另外標「事後」，不改變判定。
- **查核。** round 2 的每一項都回到原始來源重新取得，判定為 CONFIRMED、CORRECTED、REFUTED 或 UNVERIFIABLE。
- **重算。** critic 重算了 19 組主要比例與區間、8 個比率，全部相符（工作筆記 `verify/critic.md` Q5）。
- **來源。** 第一輪 469 筆來源登錄的結構都正確；REQUIREMENTS §五 點名的 41 項來源都有登錄。第一輪 1,315 條證據中，VERIFIED 1,216、REPORTED 60、UNKNOWN 39（`verify/critic.md`）。合併、去重並套用更正後，是 441 個條目、1,427 條證據（VERIFIED 1,323、REPORTED 66、UNKNOWN 38），見 [sources.md](sources.md)。
- **第三方程式只當資料讀。** 需要執行時（例如 jieba、ast-grep、zhtw-mcp），在斷網的容器中執行。語料字串只在工作筆記中處理，報告只留計數。

### 2.3 主要限制

1. **標註。** held-out 的 clean／defect 標籤、語料抽樣的判讀、詞彙誤報的判讀，都出自同一個模型家族。盲標 κ（E2 為 0.85 [0.68, 0.96]，G5 為 0.45，bootstrap 區間 0.21–0.67）是同家族重測，不能當成標註者之間的一致性。
2. **held-out 是合成題。** 參考風格（「你」或省略稱謂、全形冒號）由撰寫的 agent 自選，而這正是有爭議的慣例之一。clean 標籤依這套風格而定。
3. **樣本不是隨機樣本。** G12 的 33 個 repo 來自關鍵字搜尋（中位數 7 stars）。乾淨層語料是用含受測詞的詞表挑出來的，只能算「相對乾淨」（工作筆記 `verify/integration-evaluation.md` E2）。
4. **TMS／CAT 只讀了廠商文件。** 沒有帳號，沒有實測。AI QA 在 zh-TW 介面文案上的表現沒有量。
5. **真實 AI 產出沒有量。** LLM 實際寫出的 zh-TW 介面文字中，各類缺陷的盛行率未知（`verify/critic.md` G4）。E1 依點估計粗估：缺陷盛行率 5% 時，精確率約 0.58；20% 時約 0.87。
6. **語意層沒有測。** 用 LLM 做語意審查的精確率、成本與延遲都沒有量（`verify/critic.md` G7）。

### 2.4 已更正的 round-1 主張

工作筆記中的 round-1 dossier 還留著幾個已被更正的數字。下表只列目前採用的值；引用時以這一欄為準。

| 主題 | 目前採用 | 依據（工作筆記） |
|---|---|---|
| 有沒有其他 zh-TW 介面角色工具 | 有：KoukeNeko/ui-microcopy | `verify/competitors-lexical.md`、`gaps/g11-competitors.md` |
| 臺灣有沒有公開的政府設計系統 | 有：PDIS 設計系統（MIT；2022-10-25 後沒有 commit；自述尚未完成）。政府的 UI 文案指南仍然沒有，按鈕頁只有 3 句按鈕文字原則 | `verify/style-locale-content.md` §5 |
| zh-TW 放在標準語系檔的 repo 比例 | 13/33 = 39.4% [22.9, 57.9]。round 1 的 1/10 不能外推到各技術棧（0.10 落在這個區間外）；JS 網頁前端三層 1/9 = 11.1% [0.3, 48.2]，只做描述 | `gaps/g12-census.md` |
| twlint 在 VS Code 語系檔的標記率 | 實跑 514/30,017 = 1.71%，其中可自動修正 41 條（0.14%） | `verify/competitors-lexical.md` |
| 依 key 名稱推斷角色的精確度 | 73/80 = 0.91 [0.83, 0.96]；嚴格標準 0.83 [0.72, 0.90]；只適用有語系檔的專案 | `verify/engines-extraction.md` V11 |
| 程式碼字面值中「模糊」位置的比例 | 排除 test、check、seed 路徑後約 45.9% | `verify/engines-extraction.md` V9 |
| 召回率所需樣本數 | 精確 CP：±10pp 需 104 個正例，±5pp 需 402 個（p = 0.5） | `verify/integration-evaluation.md` C2 |
| 斷詞能否當精確度過濾器 | 不能，是淨損失：ICU 藏起至少 26 個真錯誤（「文檔」被切成「文／檔」13 次、「默認為」被切成「默／認為」9 次、「文件夾」被包在較長的詞內 4 次） | `verify/integration-evaluation.md` D4 |
| 17 條內容設計原則 | 16 條 VERIFIED、#15 CONTESTED；不能寫成「17 條各有 3 個以上組織支持」 | `gaps/g16-principles.md` |
| 樂詞網（NAER）兩岸對照的授權 | 依 OGDL 引用時，要取 opendata 網站的 CSV，不是 terms 網站的 ODS；資料集 15416 與 ODS 約有 1.7% 不同，要逐筆確認 | `gaps/g5-lexical-middle.md` |
| 教育部《重訂標點符號手冊》的授權 | CC BY-NC-ND 2.5 TW：只能引用條目名稱與位置 | `verify/style-locale-content.md` §12 |
| Firefox、VS Code 語系檔中代名詞「你」的數量 | 0（round 1 的腳本把「迷你」算成代名詞） | `verify/style-locale-content.md` §2 |
| Codex 何時略過 AGENTS.md | 只略過明確標為 untrusted 的專案 | `verify/integration-evaluation.md` A3 |
| Codex 的 skill 描述超出預算時 | 先平均截短；只有連名稱都放不下時，才移除全部描述 | `verify/integration-evaluation.md` E4 |
| A 類詞放 error 級的依據 | 在 round 1 乾淨層的 13 個專案中，正確用法機會只有 8 個，全是「視頻」跨詞界的情形（「檢視＋頻道」6 個、「電視＋頻道」2 個；要求是 ≥ 299 個）；0/8 的單尾 95% 上界是 31.2%（雙尾 36.9%）。詞彙規則改為 warning | `verify/integration-evaluation.md` D2、`verify/critic.md` §7、`gaps/g5-lexical-middle.md` |

## 3. 定位

提案（ADR 0001，見 [ADR 索引](../adr/README.md)）：

- **範圍。** 使用者看得到的 zh-TW 產品介面文字，例如按鈕、頁面標題、錯誤訊息、空狀態、確認對話框、權限訊息。REQUIREMENTS 把第一階段限定在介面文字、UX writing、內容設計、臺灣術語與在地化品質。
- **組成。**
  1. 書面規範：有版本號，每條規則有固定 ID，有爭議的慣例用 profile 切換。
  2. 結構化的規則與用語資料。
  3. 離線、確定性的檢查器。
  4. 評估語料。
- **不是什麼。** 不是 humanizer、簡繁轉換器、翻譯工具、prompt 集合，也不是設計系統。
- **不宣稱什麼。**
  - 不宣稱是第一個 zh-TW 介面角色 linter：ui-microcopy 已經有 11 個 UI 角色與依角色的規則（工作筆記 `gaps/g11-competitors.md` §4）。
  - 不宣稱是官方標準或業界最佳。REQUIREMENTS §十六 也這樣要求。
- **與 AI 的關係。** 檢查器不依賴任何模型。AI agent 透過 CLI、AGENTS.md 片段或 skill 使用同一份規範。是否需要 LLM 語意審查層，還沒有證據（2.3 第 6 點）。

## 4. 既有工具與市場缺口

詳細分析見 [gap-analysis.md](gap-analysis.md)，逐項比較見 [comparison-matrix.md](comparison-matrix.md)。

| 類別 | 查了什麼 | 結果 | 依據（工作筆記） |
|---|---|---|---|
| TMS／CAT 的 QA | 13 個工具的官方文件 | zh-TW 特定檢查 0/13 [0.000, 0.247]；依 UI 角色 0/13；AI QA 評語氣 4/13 [0.091, 0.614] | `gaps/g11-competitors.md` §2 |
| 擴充市集與套件 | VS Code Marketplace 與 Open VSX（1,046 個結果）、PyPI（110 個名稱命中）、Chrome Web Store（可讀 8 頁） | zh-TW 介面文案 QA 工具：0/1,046 [0.000, 0.004]、0/110 [0.000, 0.033]、0/8 [0.000, 0.369] | `gaps/g11-competitors.md` §3 |
| zh-TW 介面角色 linter | KoukeNeko/ui-microcopy | 有 11 個 UI 角色與依角色的規則；沒有授權檔，不能重用 | `gaps/g11-competitors.md` §4 |
| 英文介面文案規則 | jdkato/microcopy（Vale 套件，MIT） | 16 條英文規則；依 key 把字串分成 label 與 message | `gaps/g11-competitors.md` §4.6 |
| 詞彙工具 | zhtw-mcp、twlint、OpenCC | 只處理詞彙與標點；E1 非詞彙缺陷召回分別是 9/141 與 0/141（zhtw-mcp、twlint） | `experiments/e1-eval.md`、`experiments/e2-lexical.md` |
| 通用檢查引擎 | Vale、textlint | Vale 預設設定下漏掉夾在漢字之間的詞，而且不顯示錯誤（結束碼 0）；`vale fix --apply` 會破壞 ICU 訊息；textlint 設定載入失敗與有錯誤同一結束碼（1），加 `--output-file` 時一律以 0 結束 | `verify/engines-extraction.md` V1–V4 |
| 政府資源 | PDIS 設計系統 | MIT；UI 文案規則只有按鈕頁 3 句 | `verify/style-locale-content.md` §5 |

依 G11 預先登錄的判讀（R5 與 §6），加上協調者的整理，目前（2026-12-16）站得住的差異化有五項：

1. 依 UI 角色與結構化情境事實，檢查訊息是否缺少必要資訊。
2. 針對 zh-TW 介面文字的公文腔、冗詞、行銷誇飾與道歉規則，並量過精確率。E1 中，被標記的題目幾乎都是缺陷（68/72）；但「不必要敬語、道歉、祝賀、感嘆」這一類規則的類別對齊精確率只有 14/42 = 0.333 [0.196, 0.495]：被它標記的題目中，只有三分之一的缺陷屬於這一類。這個數字偏低，主要是 held-out 的類別比引擎的規則類別細；依引擎類別計，類別對齊精確率是情緒 23/26 = 0.885 [0.698, 0.976]、公文腔 17/18 = 0.944 [0.727, 0.999]、行銷 15/16 = 0.938 [0.698, 0.998]（工作筆記 `experiments/e1-eval.md` §7）。
3. 可切換的風格 profile：把有爭議的慣例做成設定，而不是寫死。
4. 規則格式可以另外匯出成 Vale 規則包、Weblate 檢查、Crowdin Enterprise 自訂 QA，也可以當 AI QA 的風格指南輸入。
5. 由母語人士標註、授權開放的評估語料（協調者提出，G11 沒有列）。

「站得住」只表示受查工具都沒有內建，不表示 Formosa 已經做得好。第 1 項正是 E1 最弱的地方（情境類召回 10/53）。第 5 項現在還不存在。

## 5. 實驗與量測

各實驗的完整紀錄在 [experiments/](experiments/README.md)。

### 5.1 E1：依 UI 角色的確定性規則

詳見 [e1-ui-role-rules.md](experiments/e1-ui-role-rules.md)。

**原型 S1。** v0.1.0 於 2026-12-16 凍結：39 條規則（35 條缺陷規則，加上 4 個預設關閉的風格開關），規則檔 1,119 行 YAML，引擎是單一 Python 檔（832 行，只用標準函式庫），附 156 個自我測試範例。不連網、不用 LLM、沒有隨機性；同樣的輸入產生逐位元組相同的輸出（工作筆記 `spikes/e1-rules/README.md`、`experiments/e1-eval.md`）。

**held-out 題組。** 360 題合成題，10 種 UI 角色各 36 題（16 題 clean、16 題 defect、4 題依 profile 而定）。合計 clean 160、defect 160、profile 題 40。160 題 defect 中，141 題是非詞彙缺陷，19 題是中國用語；53 題需要情境事實才判斷得出來。另有 57 題誘答題、5 組同字配對。措辭來源：Claude 撰寫 180 題；codex 產生 176 題，另有 4 題由 Claude 修改（工作筆記 `experiments/e1-heldout.md`）。codex 產出的使用條款尚未確認，所以這批題目不進 repo，題目只以 ID 引用（例如 `e1h-confirm-04`）。

**預先登錄的門檻。** 非詞彙缺陷召回 ≥ 0.50、clean 誤報 ≤ 0.05、profile 題上沒有 error 級發現，判 PASS；召回 < 0.30 或誤報 > 0.10，判 FAIL；其他是 PARTIAL。

| 執行設定 | 非詞彙缺陷召回 | clean 誤報 | profile 題：error 數；有旗標 | 依門檻 |
|---|---|---|---|---|
| E1-R1 主分析 | 68/141 = 0.482 [0.397, 0.568] | 3/160 = 0.019 [0.004, 0.054] | 0；1/40 | PARTIAL |
| E1-R2 不給情境 | 58/141 = 0.411 [0.329, 0.497] | 0/160 [0.000, 0.023] | 0；0/40 | PARTIAL |
| E1-R3 角色全設為 unknown | 69/141 = 0.489 [0.404, 0.575] | 7/160 = 0.044 [0.018, 0.088] | 0；1/40 | PARTIAL |
| E1-R4 情境轉接器（次要分析） | 72/141 = 0.511 [0.425, 0.596] | 6/160 = 0.037 [0.014, 0.080] | 0；1/40 | PASS（不穩） |
| S-a 排除撰寫者列出的爭議題（敏感度分析） | 64/126 = 0.508 [0.417, 0.598] | 1/143 = 0.007 [0.000, 0.038] | — | PASS |

**判定：PARTIAL（不穩、受標籤影響）。** 兩個區間都跨過門檻；排除爭議題後就變成 PASS。事後扣掉理由說錯的 3 題命中，召回是 65/141 = 0.461。

其他結果：

- **語氣類。** 召回 58/88 = 0.659 [0.550, 0.757]。情緒、公文腔、行銷三類規則各自標記 26、18、16 題，全部是缺陷；三類合計標記 53 題（有些題目同時被兩類標記），53/53 = 1.000 [0.933, 1.000]。
- **情境類。** 召回 10/53 = 0.189 [0.094, 0.320]；把情境事實轉成引擎讀得懂的欄位後（E1-R4）是 14/53 = 0.264 [0.153, 0.403]。原因有二：held-out 的事實格式和引擎的 schema 對不上；「require」型檢查要求文字出現某個標記說法，認不出換句話說。E1-R1 的 3 個誤報全部來自後者（`e1h-confirm-04`、`e1h-confirm-27` 為 error 級，`e1h-confirm-35` 為 warning 級）；profile 題上的 1 個旗標（`e1h-confirm-16`）也是。
- **缺少必要資訊的規則。** 精確率 15/19 = 0.789 [0.544, 0.939]。理由正確的情境規則發現只有 9/18 = 0.500 [0.260, 0.740]。
- **整體精確率。** 有旗標的 72 題中 68 題是缺陷，0.944 [0.864, 0.985]。
- **漏判分類（事後）。** 73 題漏判中，補規則就能抓的 34 題（34/141 = 0.241）、要情境事實的 27 題、要理解語意的 12 題（12/141 = 0.085 [0.045, 0.144]）。語意類雖然少，但「錯誤宣稱系統能力」的 19 題中有 9 題屬於這類，這是對使用者傷害最大的一類。
- **翻譯腔。** 同類別召回 0/14；文字層看得到，但每個句型都有正當用法。
- **過度貼合。** 開發集召回 30/30、誤報 0/72，到 held-out 掉到 0.482。39 條規則中有 20 條在 E1-R1 主分析中沒有觸發。
- **同字配對。** 同一段文字在不同情境下一題該報、一題不該報，5 組只分對 1 組（E1-R4 為 2 組）。
- **profile 開關。** 35/40 = 0.875 [0.732, 0.958]；「請」沒有對應開關，排除後是 35/35。
- **真實語料。** 8 個乾淨層專案共 53,332 個字串，角色全設為 unknown 時被標出 1,228 個，每萬字串 230.3 [217.7, 243.3]。抽 100 個旗標，82 個成立（0.820 [0.731, 0.890]）。其中 70 個只由「之」或「！」標出，64/70 = 0.914 [0.823, 0.968] 成立；其他規則 18/30 = 0.600 [0.406, 0.773]。這兩條規則是產品風格選擇，應做成 profile 開關。
- **依 key 猜角色時的缺少資訊規則。** 只在 key 推斷角色下才出現的旗標，抽 30 個只有 3 個有用（3/30 = 0.100 [0.021, 0.265]）。
- **工作量估計（E1 評估者的判斷，不是量測）。** 把原型擴充成可維護的規則集，約 6.5 到 10 人週，其中新 held-out 的撰寫與標註約 2 到 3 人週；不含語意層。之後每月約 1 到 2 天維護。

### 5.2 與 ui-microcopy 的同題比較

這是 critic 的快速檢查（工作筆記 `verify/critic.md` Q1），同一批 held-out。ui-microcopy 的版本釘在 2026-10-06 的 commit，critic 在斷網的容器中執行它的檢查器；沒有取用它的程式或詞表。

| 指標 | S1（warning 以上） | ui-microcopy（warn 以上） |
|---|---|---|
| 非詞彙缺陷召回 | 68/141 = 0.482 [0.397, 0.568] | 66/141 = 0.468 [0.384, 0.554] |
| 其中語氣子集 | 58/88 | 46/88 |
| 其中情境子集 | 10/53 | 20/53 |
| clean 命中 | 3/160 = 0.019 [0.004, 0.054] | 42/160 = 0.263 [0.196, 0.338] |
| profile 題命中 | 1/40 | 19/40 = 0.475 [0.315, 0.639] |
| 中國用語召回 | 0/19（不在 S1 範圍內） | 10/19 = 0.526 [0.289, 0.756] |

- 召回差異不顯著：只有 S1 抓到 27 題、只有 ui-microcopy 抓到 25 題，exact McNemar p = 0.89。依預先登錄的規則，判讀為「不確定」。兩者聯集是 93/141 = 0.660 [0.575, 0.737]。
- clean 命中的差異顯著（0 對 39，p ≈ 3.6×10⁻¹²），但大多是慣例之爭：ui-microcopy 的 17 個 clean error 中，16 個是確認對話框用問句當標題。ui-microcopy 獨有的 25 題命中中，19 題只靠長度或第二人稱規則。
- 事後拿掉長度、第二人稱、問句標題三條規則後，ui-microcopy 的 clean 命中降到 9/160 = 0.056 [0.026, 0.104]，召回也降到 31/141。只拿掉長度與第二人稱時，它的情境子集召回是 10/53，和 S1 相同；所以情境事實沒有顯示出對 ui-microcopy 的優勢，只對 S1 自己有幫助（不給情境時 S1 是 58/141）。
- 結論：S1 的精確度優勢，只在採用某一套風格時成立，而這套風格還沒有人決定（見 6.7 節）。ui-microcopy 本身也不一致：它的角色說明允許確認對話框在按鈕能回答時用問句當標題，它的檢查器卻把任何問號結尾的對話框標題都報成 error（工作筆記 `gaps/g11-competitors.md` §4.2）。

### 5.3 用語層：E2

詳見 [e2-lexical-backend.md](experiments/e2-lexical-backend.md)。工作筆記 `experiments/e2-lexical.md`。

| 系統 | T1：乾淨層旗標中的誤報占比（門檻 ≤ 10%） | T2：乾淨層標記率（門檻 ≤ 0.5%） | 判定 |
|---|---|---|---|
| zhtw-mcp（設定 C0） | 83/100 = 83.0% [74.2, 89.8]；把無法判定的 15 筆也算進來，上下界是 83% 到 98% | 1,515/53,332 = 2.84% [2.70, 2.99]（以記錄計） | 不可當預設詞彙後端 |
| F-min（自建最小層） | 0/2（乾淨層只有 2 個命中，都是真漏字；暫定） | 1/53,332 | 可以常駐的底線層；召回太低，不能單獨當詞彙層（T1 暫定） |

- **zhtw-mcp 的誤報多半是臺灣本來就用的詞。** 100 個抽樣旗標中，45 個在樂詞網兩岸對照表中、同一概念列在臺灣欄；35 個有電子計算機名詞或一般臺灣用法支持。
- **zhtw-mcp 看不到 JSON 字串裡的簡體字。** 語料中有 32 個字串含簡體專用字，它一個也沒有標成簡體字。原始碼與合成測試都確認，它的 JSON 模式不做簡繁偵測。
- **F-min 精確，但召回低。** 三層合計 102 個抽樣命中沒有誤報（0/102 [0, 3.6]%，事後合併）。在漏字較多的語料上，F-min 只抓到 zhtw-mcp 真漏字的約 9%（保守界 6.4% 到 12.9%）。
- **相依風險（VERIFIED）。** zhtw-mcp 沒有發布到 crates.io。它只有滾動更新的 `latest` release，每次上游 push 都會覆蓋資產，沒有簽章，也沒有 attestation。版本號一直是 0.1.0。近 90 天 40 個人工 commit 中有 38 個出自同一人。ruleset 在 90 天內改了 14 次。
- **授權疑慮（部分 REPORTED）。** 有 55 條規則的上游涉及 CC BY-SA 4.0 內容，`THIRD-PARTY-NOTICES.md` 都沒有列出（VERIFIED）。
  - `src:deaitone` 45 條（其中 13 條停用）：推定來自 CC BY-SA 4.0 的 de-ai-tone。這是依標籤名稱與加入時間推斷的，zhtw-mcp 沒有寫出上游（REPORTED，工作筆記 `verify/licences.md` C9）。
  - `src:voiceguard` 10 條：上游是 MIT，但經 speak-human-tw 承接中文維基百科的 CC BY-SA 4.0 內容。
  - Formosa 不複製它的規則（[licensing.md](licensing.md) 第 6 節）。若日後要匯入，至少要排除這 55 條，其餘也要逐條確認。
- **另一套標註法的結果。** round 2 在 VS Code 語系檔上另抽 60 個 zhtw-mcp 旗標：明確誤報 11/60 = 18.3% [9.5, 30.4]、真漏字 6/60 = 10% [3.8, 20.5]、可爭議 72%（工作筆記 `verify/competitors-lexical.md`）。兩種標註法對齊後，都表示真漏字只占 zhtw-mcp 旗標的 17% 以下（工作筆記 `verify/critic.md` §7）。
- **什麼證據會改變判定。** 兩位以上臺灣母語審稿人判讀同一批 100 個旗標，若誤報占比 ≤ 10%，T1 的結論會改變，乾淨層的定義也要重新檢討。但乾淨層標記率 1,515/53,332 = 2.84% [2.70, 2.99] 仍高於 T2 的 0.5% 門檻；要上游修改後 T1 與 T2 都通過，才重新考慮讓 zhtw-mcp 當預設後端（工作筆記 `experiments/e2-lexical.md` §5.3）。目前的 83% 主要依樂詞網臺灣欄判讀，沒有母語人士確認。

### 5.4 詞彙中間層：G5

詳見 [g5-lexical-middle-layer.md](experiments/g5-lexical-middle-layer.md)。工作筆記 `gaps/g5-lexical-middle.md`。

目的：在 F-min（太窄）與 zhtw-mcp（太吵）之間，試做一層自編詞表。詞表只留在工作筆記，不進 repo。

- **詞表。** 195 個自編詞條，初始層級 error 20、warning 153、info 22。
- **量測語料（P5，可散布）。** VS Code zh-hant（30,017 個字串）、AOSP（6,273）、Cloudscape（336）、Common Voice zh-TW 句子（18,835）、PDIS 設計系統（770）；合併去重後 55,868 個字串。
- **結果。**
  - 0/195 個詞達到 error 門檻。128 個詞在 P5 中完全沒出現。機會數超過 299 的只有兩個詞，而它們在臺灣用法下幾乎每次都是誤報。
  - 初始層級的 warning＋error 旗標中，誤報占 63.5% [57.0, 69.3]（加權 157.4/248）；被標字串 228/55,868，每萬個 40.8 個 [35.7, 46.5]。
  - 在 P5 的一半校正、另一半量測，誤報占比仍有 42.1% [26.3, 59.2]（16/38），高於 10% 門檻。
  - 誤報的原因（n = 151）：詞義在臺灣本來就成立 61%、跨詞界湊出來的 37%、專有名詞 2%。
  - 字元層 S2′（GB2312 有、Big5 沒有的 284 字，排除 3 個在臺灣文字中有正當用途的字，剩 281 字）：P5 上 23 次命中全是真漏字，誤報 0；以字串計，每萬字串誤報的單尾上界是 0.54。
  - 漏字語料上的召回（500 筆分層加權樣本，其中 140 個真漏字）：F-min 單獨 0.004 [0.000, 0.013]；F-min 加中間層（warning＋error）0.296 [0.207, 0.399]，依門檻判「不足（暫定）」；含 info 時 0.419 [0.319, 0.532]；zhtw-mcp 0.303 [0.236, 0.397]。加權精確率：中間層 v1 0.788（F 層 43/49 = 87.8% [75.2, 95.4]，U 層 7/10；加權無法判定占比 0.152）；zhtw-mcp 0.468（81/173 = 46.8% [39.2, 54.5]；加權無法判定占比 0.364）。F 層是 zhtw-mcp 或 F-min 有標的記錄，U 層是其餘記錄。
  - 盲標 κ = 0.45（0.21–0.67），同一模型家族。
- **NAER 資料。** 樂詞網的 OGDL 版 CSV 現在可以下載。三份兩岸對照表與 round 1 使用的 ODS 比對：15284 內容相同；15406 實質相同（2 列只差標記格式）；15275 的 ODS 每一列都在 CSV 中，CSV 多 1 列。三份都可依 OGDL 引用；電子計算機名詞（15416）約有 1.7% 不同，要逐筆確認。
- **建議的層級配置。** error 只放字元層（F-min R1、S2′、R3）；詞彙規則最多 warning，而且要有英文原文判斷詞義，並有臺灣詞界保護；多義詞（例如「項目」「文件」「程序」「登錄」「數據」「對象」）放 info，預設隱藏。詞彙要升到 error，必須逐詞證明 ≥ 299 個正確用法機會且 0 誤報。

### 5.5 F-min 在 held-out 上

critic 的快速檢查（工作筆記 `verify/critic.md` Q2）：

- 中國用語題 3/19 = 0.158 [0.034, 0.396]，全部來自 A 類詞（例如「默認」「網絡」「信息」）。clean 0/160 [0, 0.023]；profile 題 0/40。
- 依預先登錄的規則：F-min 單獨不足以當 MVP 的用語底線；但它的阻擋級精確度沒有被推翻。

### 5.6 擷取普查：G12

詳見 [g12-extraction-census.md](experiments/g12-extraction-census.md)。工作筆記 `gaps/g12-census.md`。

分 11 層：10 種技術棧（React、Vue、Svelte／Angular、Python 範本、Laravel、Android、Swift、Flutter、Go、Rails），加 1 層政府與公民科技（不限技術棧）。每層 3 個，共 33 個臺灣 repo，全部釘選 commit。

| 量測 | 結果 |
|---|---|
| 有 zh-TW 語系檔（≥ 20 個值） | 13/33 = 39.4% [22.9, 57.9]；JS 網頁前端 1/9 = 11.1% [0.3, 48.2]（只做描述），其他層 12/24 = 50.0% [29.1, 70.9] |
| 有硬編碼 zh-TW（≥ 20 個候選） | 30/33 = 90.9% [75.7, 98.1]；只有硬編碼 20/33，兩者都有 10/33，只有語系檔 3/33 |
| 只做語系檔（T1）能涵蓋的 repo | 5/33 = 15.2% [5.1, 31.9] |
| 語系檔加框架感知（T1＋T2） | 8/33 = 24.2% [11.1, 42.3]；事後最寬鬆的算法最多 14/33 |
| 通用字面值啟發式（T3）的候選是 UI 或內容 | 43/60 = 71.7% [58.6, 82.5]；只算 UI 是 31/60。程式碼字面值 31/46，資料檔 0/14。2026-12-17 [同模型重標](experiments/g12-extraction-census.md)分別為 29/46 [0.475, 0.768]、2/14 [0.018, 0.428]（探索性，僅供內部參考） |
| T1、T2 的候選是 UI | 19/20、32/40 |
| 語系檔格式（有 ≥ 20 個值的 repo 數） | JSON 4、Rails YAML 3、Android `strings.xml` 2、Laravel `lang/` PHP 2、`.xcstrings` 1、Apple `.strings` 1。PO、ARB、XLIFF、`.properties`、TOML 都是 0/33（CP 上界 10.6%） |
| 測試、腳本、seed 等路徑占非註解漢字 ≥ 10% 的 repo | 12/33 = 36.4% [20.4, 54.9]；測試路徑抽到的 21 筆全是非 UI，`scripts/` 的 4 筆中 2 筆是 UI |
| 程式碼與範本中，漢字出現在註解的比例 | 31.0%（35,736／115,141；repo 叢集 bootstrap 95% 區間 15.2–35.8%；各 repo 平均 19.1%） |
| 範本文字節點占候選 ≥ 20% 的 repo | 13 個 |

效能（G18）：最大的 3 個 repo 實際讀取 26.3、8.9、6.9 MB，在 2 顆 CPU、4 GB 記憶體的容器中，用正規式基準掃描，中位時間 5.1、3.9、1.2 秒，記憶體峰值 113、423、40 MiB。時間最長與記憶體最高的不是同一個 repo。依預先登錄的規則，MVP 可以全量掃描，不需要增量模式。這量的是正規式基準，不是 Formosa 的引擎。

### 5.7 內容設計原則：G16

詳見 [g16-principles.md](experiments/g16-principles.md)。工作筆記 `gaps/g16-principles.md`。

- 17 條原則、78 組「原則 × 組織」引用全部回到原文重查：支持 71、部分支持 6、不支持 1（SAP 不支持 #16）、無法開啟 0。失敗率 1/78 = 1.3% [0.03, 6.94]。
- 16/17 條 VERIFIED（至少 3 個獨立組織明白表達核心主張）。#15（介面用「你」稱呼使用者）是 CONTESTED：GNOME 的介面指南建議不要用。
- #14a 與 #16 要換來源才湊到 3 個組織；#12 與 #16 剛好 3 個，沒有備援。round 1 高估了 6 條原則的組織數。
- 子條款：19 條中 10 條 VERIFIED、8 條不足 3 個組織、1 條 CONTESTED（#6 的「不要用『繼續』『開始使用』這類籠統按鈕」，Apple 與 GOV.UK 反對）。
- E1 引用的 13 條原則全部 VERIFIED。
- 授權：可以改寫成規則文字的來源集中在少數幾個（例如 GOV.UK、Win32 UX guide 與 Microsoft Style Guide 的 CC BY 封存快照、Carbon 的封存 repo）；Apple、Google M3、Atlassian、Shopify Polaris 等只能引用；WCAG 只引用成功準則編號。

## 6. 架構方向（提案）

以下各節對應 [ADR 索引](../adr/README.md) 中的 ADR 0002–0012。寫作時狀態都是 Proposed；2026-12-17 都已 Accepted（見第 9 節）。

### 6.1 規則資料與引擎

- **規則資料是單一事實來源。** YAML 或 JSON，加上 JSON Schema。規範文件、檢查器、匯出的規則包都由同一份資料產生。
- **比對不是瓶頸。** 在 500 個隨機漢字 Markdown 檔、300 條隨機詞對照上，一個 60 行的標準函式庫 Python 比對器、Vale 與 textlint＋prh 都找到 6,034 筆，位置完全相同（工作筆記 `verify/engines-extraction.md` V12）。這只對純段落文字成立：Python 版不解析 Markdown，prh 預設也不查連結文字與引言。真正的工作量在解析、抑制、baseline 與輸出格式。
- **不硬性相依 Vale 或 textlint。**
  - Vale 預設的詞樣板在漢字之間比對不到詞，而且不顯示錯誤（V1）；改用 `nonword` 加 lookbehind 可以運作（V2）。
  - `vale fix --apply` 會破壞 ICU 訊息：把語法逗號改成全形，也會改掉占位符名稱（V3）。
  - Vale 對程式碼檔只查註解；`.vue`、`.svelte`、`.dart` 只能整檔當純文字（V7）。
  - textlint 16 宣告 `engines.node >= 22.12`，但在已停止支援的 Node 20 上實測也能跑；設定載入失敗時只印「No rules found」並以 1 結束，和「有錯誤」同碼；加 `--output-file` 時一律以 0 結束，CI 可能靜默通過（V4）。
- **之後再從同一份資料產生 Vale 規則包。**

### 6.2 實作語言與發布（擁有者決定）

| 選項 | 證據 | 主要風險 |
|---|---|---|
| Python | 原型 S1 已存在，單一檔案、只用標準函式庫，每字串約 0.1 ms（`verify/critic.md` G18） | 非 Python 團隊要另外安裝執行環境 |
| Rust 單一執行檔，加 npm／PyPI 包裝 | typos 把 Rust 執行檔包進 PyPI wheel（1.53.0 有 7 個平台 wheel）；autocorrect 有 Rust 核心加多語言 binding（工作筆記 `dossiers/lint-engines.md` §3.7、§3.9） | binding 會落後：autocorrect 的 PyPI 版本落後核心 2 個 minor，Maven 落後 6 個 |
| TypeScript | twlint 以 TypeScript 撰寫；對前端團隊的觸及較直接（協調者列出的考量，未量測） | 要管 Node 版本與相依套件重量。textlint 的經驗：宣告 Node ≥ 22.12（Node 20 實測可跑）；peer dependency 解析到新版 TypeScript 時，外掛載入失敗，所有規則一起失效（V4） |

協調者的建議：規則資料與 JSON Schema 是不分語言的契約；MVP 參考引擎用 Python 標準函式庫寫；Phase 3 之後依可量測的門檻（安裝摩擦、速度、擷取需求）決定是否改寫成編譯式核心。這需要擁有者決定（2026-12-17 已照這個建議決定，見第 9 節 D6）。

### 6.3 情境與角色模型

- **角色來源分級：** 宣告的中繼資料 > 框架或元件屬性 > key 名稱 > 啟發式。
- **依 key 推斷的角色不能觸發 error 級規則。** 角色本身的精確度不差（0.91），但缺少資訊規則在 key 推斷角色下只有 3/30 有用。這兩個數字量的是不同的東西：前者是角色對不對，後者是規則有沒有用（工作筆記 `verify/critic.md` G13）。
- **缺少資訊的規則只在事實有宣告時才執行。** 情境事實的 schema 是 Phase 1 的設計工作，要先找真實專案試行，因為目前沒有任何資料來源（`verify/critic.md` G3）。
- **注意：** REQUIREMENTS 的範例本身就要求「資料刪除及不可復原資訊，必須由實際系統行為支持，不得由 AI 自行假設」。沒有宣告的事實，不應由檢查器或 agent 猜。

### 6.4 擷取範圍與格式

依 G12（5.6 節）：

- **T1 語系檔解析器，依序：** JSON（巢狀，以及瀏覽器擴充的 messages 格式）、Rails YAML、Android `strings.xml`、Laravel `lang/` PHP、`.xcstrings`／`.strings`。PO、ARB、XLIFF、`.properties`、TOML 延後（0/33）。
- **T2：** 先做範本文字節點，再做 UI sink 與屬性。
- **T3 通用字面值啟發式：只回報。** 有必要，因為 30/33 有硬編碼，只做語系檔只涵蓋 5/33。資料檔預設關閉（0/14 是 UI，另見 [G12 第 11.5 節](experiments/g12-extraction-census.md)的重標限制）。
- **路徑：** 預設排除測試與 fixture 路徑；腳本與 seed 標成低信心，不靜默丟棄；註解跳過。
- **寫回：** 依解析器定位的範圍直接替換（span splice），再用另一個比較器檢查占位符與標記。重新解析只抓得到語法錯誤，不能當安全閘門（V13）。
- **位移：** 各解析器的單位不同（Babel、oxc 與 textlint 用 UTF-16；swc 用 UTF-8 位元組＋1，因為模組 span 由 1 起算；tree-sitter 的位移與欄都用位元組；ast-grep 的 byteOffset 用 UTF-8 位元組，column 用 code point；Vale 用 rune），要統一轉換（V5）。

### 6.5 自動修正

- 預設只回報。
- 安全的自動修正只限字元層詞彙修正與排版切換，而且要保護占位符與標記，修正後再做結構比對。
- 不重寫整個字串。
- 使用者看得到的字串消失時，要當成發現回報。證據：一篇論文中，最大的模型在 125 次作業中有 44 次以刪檔「消除」檢查器的問題（REPORTED；作者任職於該檢查器的公司，工作筆記 `verify/integration-evaluation.md` B9）。
- 其他工具的修正問題：zhtw-mcp 的 `lint` 即使不加 `--fix`，也會改寫非 JSON 檔（`verify/competitors-lexical.md`）；formatjs verify 漏掉 ICU 的 `one` 分支與被刪掉的分支（V8）。

### 6.6 整合順序

依「觸及範圍／維護成本」排序：

1. CLI：JSON 報告、JSON Schema、明確的結束碼、`--changed`。
2. AGENTS.md 片段，15 行以內，只寫指令與禁止事項，不寫規則（round 1 的設計判斷，工作筆記 `dossiers/agent-ci-integration.md` §17）。Claude Code 從 v2.1.277 起只在沒有 CLAUDE.md 時直接讀 AGENTS.md，否則要在 CLAUDE.md 用 `@AGENTS.md` 匯入（`verify/integration-evaluation.md` A2）。
3. CI 格式：
   - GitHub workflow annotation：每個 step 每種類型最多 10 個、每個 job 最多 50 個；訊息要跳脫（A5）。
   - GitLab Code Quality：MR 比較需要目標分支上的 baseline 報告（A7）。
   - SARIF：只接受 2.1.0；gzip 後 10 MB；每檔 20 個 run；每個 run 25,000 個結果（只顯示 5,000 個）；GitHub code scanning 限公開 repo 或有 Code Security 的帳戶（A6）。
4. 薄的 skill，同時放 `.agents/skills/` 與 `.claude/skills/`。Claude Code 只讀 `.claude/skills/`；Codex、OpenCode、Cline 等讀 `.agents/skills/`；Gemini CLI、Zed、Junie 只在受信任的專案載入（A1）。描述要以英文開頭並保持簡短：Claude Code 超出預算時，最少被叫用的 skill 最先失去描述；Codex 以位元組數估算 token，中文描述每字成本約是英文的 3 倍（E4）。
5. MCP 之後再做：2026-07-28 的修訂有破壞性變更（A4）。
6. 規則包匯出（Vale、Weblate、Crowdin）之後再做。

CI 是關卡。agent 整合只有建議性質：AGENTS.md 與 skill 是 context，不是強制設定；在不受信任的專案中可能被略過。輸出不能原樣回顯很長的不受信任字串：一篇論文量到 skill 注入攻擊對前沿模型的成功率最高 80%；另一篇檢查 31,132 個 skill，26.1% 至少有一項弱點（B11）。

### 6.7 風格 profile

有爭議的慣例沒有共同的「臺灣標準」：

| 來源 | 稱謂 | 「請」 | 介面冒號 |
|---|---|---|---|
| Microsoft zh-TW 在地化風格指南 | 「您」 | 祈使動詞前多數情況加 | 半形 |
| round 1 的 zh-tw-style 建議 | 不設預設 | — | 全形 |
| E1 held-out 的參考風格（agent 自選） | 「你」或省略 | 只用在請求 | 全形 |
| REQUIREMENTS 的範例 | 「你」 | — | — |
| ui-microcopy | 介面角色不得用「你」 | — | — |

已上線產品的語系檔也分成兩邊（工作筆記 `verify/style-locale-content.md` §2，只計數）。量的是 13 個國際開源產品的 zh-TW 語系檔：

- 以「你」為主：Chromium、AOSP、WordPress、Signal。
- 以「您」為主：Firefox、VS Code、GNOME、Mastodon、Element、GitLab、LibreOffice、Nextcloud。
- 兩者並用：Discourse（「您」323 個字串、「你」320 個）。

全形冒號的比例：VS Code 約 13%、WordPress 約 25%、Firefox 約 70%，其他產品約 90% 到 100%。

所以以下都做成 profile 開關：你／您／省略、「請」、冒號寬度、「！」、「之」、確認標題能否用問句、中英間距、「繼續／開始使用」。G16 的 #15 是 CONTESTED，#6 的子條款也是 CONTESTED，支持這個做法。

預設值由擁有者決定。依證據有兩個選項：「不設預設，專案必須宣告」，或指定一個有名稱的預設 profile。這個決定會改變什麼算 clean，也會改變所有誤報率與 5.2 節的比較結果。（2026-12-17：擁有者指定具名預設 `formal`，受影響的題目還沒重標，見第 9 節 D2。）

### 6.8 評估與 benchmark 治理

- **對外發表品質數字之前，** 需要一份新的 held-out，由至少兩位臺灣母語內容設計者撰寫，各自標註後再裁決，並報告標註者之間的一致性。E1 評估建議 500 題以上。這需要擁有者決定預算（約 2 到 3 人週）。（2026-12-17：擁有者決定不出這個預算，見第 9 節 D3。）
- **硬性失敗條件。** 必要資訊遺失、風險描述錯誤、程式碼或占位符被破壞，不能用其他分數抵銷（REQUIREMENTS §十二）。
- **樣本數。** 單一規則要證明誤報率 ≤ 1%，需要 299 個正確用法機會且 0 誤報（單尾 CP）；有 1、2、3 個誤報時分別需要 473、628、773 個。召回率要做到 ±10pp，需要 104 個正例（p = 0.5）；p = 0.9 時需要 64 個（`verify/integration-evaluation.md` C1、C2）。
- **可公開的「不應被標記」語料只用寬鬆授權來源：** VS Code zh-hant（MIT）、AOSP（Apache-2.0）、Cloudscape（Apache-2.0，要一併附 LICENSE 與 NOTICE）、Common Voice zh-TW（CC0；其中 `taipei_city_gov.txt` 的原始來源授權未查，UNKNOWN）、PDIS（MIT）。這些語料本身也有真漏字：PDIS 有「圖標」「網絡」等詞，VS Code 與 Common Voice 有簡體字形的「內」（`gaps/g5-lexical-middle.md`）；PDIS 自 2022-10-25 後也沒有更新。所以當成「不應被標記」的基準之前，要先人工檢查，並把已知漏字記錄下來。
- **copyleft 語料只當內部影子語料。** 乾淨層中 copyleft 或自訂授權占 92.9%。這些語料只在測試時依釘選的 commit 下載，不 commit 進 repo。是否保留這種影子語料，由擁有者決定。
- **AI judge 只能是其中一種評估方式。** 證據：
  - ui-microcopy-eval 的 LLM judge 精確率只有 1/27 = 0.037 [0.001, 0.190]，與人工判讀的 κ 約 0（REPORTED，作者自述）。
  - 一篇以 8 個 LLM 做遊戲 LQA 的論文（AMTA 2026）中，中文的錯誤漏報率是 77.2%，CJK 語言的平均 F1 只有 0.466。論文沒有說明是簡體還是繁體（`verify/integration-evaluation.md` B19）。

## 7. 授權與名稱

詳見 [licensing.md](licensing.md)。

- **現況。** repo 只有一份 MIT 授權檔（`LICENSE`）。（2026-12-17 依 D1 新增了 `LICENSES/` 與 `REUSE.toml`。）
- **方案。** 方案 A 到 E 列在工作筆記 `verify/licences.md` C13。協調者建議方案 C：程式碼維持 MIT；書面規範與規則、用語資料用 CC BY 4.0（從 NAER 的 OGDL 資料衍生的部分保留顯名，CC BY 4.0 符合 OGDL 第 4.2 條）；評估語料只有在 100% 原創時才用 CC0 1.0；以 REUSE 3.3 管理（`LICENSES/`、`REUSE.toml`）。若專利授權重要，替代方案是方案 D（程式碼 Apache-2.0）。從 MIT 改成 Apache-2.0 需要所有貢獻者同意，所以要在接受外部 PR 之前決定。由擁有者決定（2026-12-17 已決定採方案 C，見第 9 節 D1）。
- **不能進 repo 的東西。** CC BY-SA、GPL、AGPL、BY-ND、BY-NC 的內容；沒有授權的程式與詞表（例如 ui-microcopy）；量測語料的字串；held-out 題目（codex 產出的條款未確認；Claude 撰寫的部分等授權決定。2026-12-17 授權方案已決定，這部分要不要公開仍未決定）；G5 的中間層詞表。
- **名稱。** 2026-12-16 查核時，完全同名的套件、帳號與網域都未被使用（VERIFIED，工作筆記 `verify/licences.md` C14）；發布前要重查。但相近名稱很擁擠：nagameTW/formosa-humanizer、npm 的 `formosa-mcp` 與 `@formosa-mcp` scope（約 50 個套件）、Hugging Face 的 OpenFormosa。商標狀態 UNKNOWN（TIPO、USPTO、WIPO 需要瀏覽器才能查）。套件不能取名 `formosa-mcp` 或 `formosa-humanizer`。

## 8. 反面證據與仍不確定的地方

以下證據不改變上述方向，但會影響優先順序或說法：

1. **模型產出的 zh-TW 介面文字可能大多可以接受。** ui-microcopy-eval 的作者自述（REPORTED，單一評分者）：只給 brief 時，315 個 zh-TW 字串中國用語比例是 0.0%（0–1%）；盲評者接受 97% 的對照組輸出；把 linter 當生成後的過濾器是 −1 pp [−3, 0]（`gaps/g11-competitors.md` §4.3）。如果成立，Formosa 的價值更依賴缺少資訊與情境類規則（最難量的部分），以及人寫、翻譯或舊系統留下的文字。
2. **「離線」不再是 AI 路線的硬限制。** AI QA 已經在 4 到 5 個主流平台上，Weblate 可以接本機模型。
3. **團隊可以自己寫。** Crowdin Enterprise 的自訂 JS 與 Weblate 的自訂檢查，讓團隊能自己寫依 key 的 zh-TW 規則。
4. **採用訊號弱。** ui-microcopy 與 jdkato/microcopy 都是 0 stars；Vale 規則包不太靠 stars 散布，所以這只是弱訊號。另一方面，簡體中文的 microcopy skill 在 LobeHub 有 2,547 次安裝，但它是生成前的指引，不是檢查器。
5. **E1 的規則來源與參考風格由同一個 agent 決定。** 標籤一換，判定就可能從 PARTIAL 變成 PASS 或 FAIL。
6. **乾淨層不完全乾淨。** 用另一份獨立的 37 詞表計算，原本為 0 的 8 個專案中只剩 3 個仍為 0（`verify/integration-evaluation.md` E2）。
7. **效能數字是正規式基準。** Formosa 的引擎加上擷取與解析之後的效能，還沒有量。

## 9. 擁有者的決定（2026-12-17）

Phase 0 寫作時（證據日期 2026-12-16），下列事項都待擁有者決定，順序依協調者整理的優先順序。擁有者在 2026-12-17 回覆了其中幾項。完整的選項、後果與仍待決的細節見 [decisions-needed.md](../planning/decisions-needed.md)；決定之後的計畫見 [roadmap.md](../planning/roadmap.md)。

| 編號 | 事項 | 2026-12-17 的狀態 |
|---|---|---|
| D1 | 授權方案 | 已決定：方案 C。程式碼 MIT；書面規範與規則、用語資料 CC BY 4.0；評估語料只在 100% 原創時用 CC0 1.0；用 REUSE 3.3 管理（`LICENSES/`、`REUSE.toml`）。ADR 0012 Accepted。2026-12-17 補記：JSON Schema 檔採 MIT，其餘三種邊界情形在首次加入時決定（[licensing.md](licensing.md) 第 2.5 節） |
| D2 | 預設風格 profile | 已決定：ADR 0010 的方案 B，一個具名預設 `formal`（「正式」）：稱謂用「您」，祈使句前多半加「請」，UI 冒號用全形。擁有者的理由是平台上的文字要讀起來專業、正式。其他五個開關的預設值在 Phase 2 依證據提出。`formal` 不是臺灣標準；專案可以換 profile，「你」或省略主詞的一側也保留為 profile |
| D3 | 母語標註的預算 | 已決定：(c) 不出預算。不對外宣稱品質；Phase 0 的數字與日後只有同一模型家族標籤的數字都只當內部參考。母語 held-out 與母語重標不在計畫內，有預算時才重新打開 |
| D4 | 外部 LLM 實驗 | 已決定：(c) 先不做。G4、G6、G7 不跑；語意層不在路線上；不為了實驗把專案內容送到其他模型服務（擁有者指派、在 repo 裡工作的開發 agent 不算在內）。要重新考慮，需擁有者另外明確同意 |
| D5 | codex 字句的測試題 | 仍待決。D3 選 (c) 之後，公開 E1 題目不再是對外品質宣稱的前提，優先度降低 |
| D6 | 實作語言與發布方式 | 已決定：照 6.2 節的協調者建議。規則資料與 JSON Schema 是不分語言的契約；MVP 參考引擎只用 Python 標準函式庫；Phase 3 之後依可量測的閘門決定是否做編譯核心。ADR 0004 Accepted。第一個發布通路還沒決定 |
| D7 | 發布套件前的商標查詢 | 仍待決 |
| D8 | 對外聯絡 | 仍待決 |
| D9 | 內部 copyleft 影子語料 | 仍待決 |
| O1 | 用語政策的細節 | 分層與 zhtw-mcp 轉接器隨 ADR 0005 接受；樂詞網臺灣欄能否當可接受用法的權威，仍待決 |
| O2 | MVP 範圍的邊界 | 差異化說法與「先做引擎再做 skill」隨 ADR 0001、0009 接受；缺資訊規則是否進 MVP、CI 原生格式放在哪個階段，仍待決 |
| O3 | 推送允許清單與線上測試 repo | Phase 0 的推送（commit a624fa3）只放了文件；語料字串、held-out 題目、第三方 clone、G5 中間層詞表與 G12 個人 repo 的代號對照都留在工作筆記。允許清單的 Phase 0 部分依這個實際做法定案。線上測試 repo 仍待決 |
| O4 | ADR 的接受 | 已決定：12 份 ADR 全部 Accepted。0004、0010、0012 隨 D6、D2、D1 接受，其他 9 份照提案接受。ADR 列了替代方案、擁有者沒有明確選的地方，接受的是該 ADR 自己的建議 |

2026-12-17 補記：擁有者已同意開始 Phase 1，後續決定見[待決事項](../planning/decisions-needed.md)第 13 節。

本報告第 1、6、7 節中「由擁有者決定」的字樣，以及第 10 節的下一步，是 Phase 0 寫作時的狀態，原文沒有改寫；已決定的地方在原句後面加了 2026-12-17 的註記。

## 10. 下一步

依 [roadmap.md](../planning/roadmap.md) 與 [mvp.md](../planning/mvp.md)。研究面最可能改變決策的缺口（工作筆記 `verify/critic.md` §8）：

1. 母語標註（G1）：重標 held-out、E2 的 100 個旗標、E1 語料的 100 個旗標與 5.2 節的爭議題，再重算。
2. 預設 profile（G2）：決定後重標受影響的題目。
3. 情境事實的來源（G3）：選 3 到 5 個不同技術棧的真實 repo 試行 schema，量涵蓋率與精確率。
4. 真實 AI 產出的缺陷分布（G4）與生成前指引的效果（G6）：需要擁有者同意外部 LLM 實驗。
5. 詞彙中間層（G5）：加上英文原文詞義規則與臺灣詞界保護後，重新量誤報。

2026-12-17 的狀態：上面第 1 項不在計畫內（D3）；第 2 項的預設已決定（`formal`），[重標結果](experiments/e1-ui-role-rules.md)只供內部參考，標籤來自單一模型家族，兩份都經擁有者同意保留（偏離見第 11 節）。第 3 項已做 [CF1 試行](experiments/cf1-context-facts-trial.md)；第 4 項不做（D4）。目前的下一步見 [PROGRESS.md](../PROGRESS.md) 第 6 節。

進度與接續方式見 [PROGRESS.md](../PROGRESS.md)；風險見 [risks.md](risks.md)；假設見 [assumptions.md](assumptions.md)。

## 附錄：工作筆記檔案

以下都是 Phase 0 工作筆記（未公開）。

| 檔案 | 內容 |
|---|---|
| `REQUIREMENTS.md` | 專案需求原文 |
| `dossiers/*.md`（9 份） | round 1 各主題的研究 |
| `sources/*.json`（9 份） | round 1 來源登錄，469 筆 |
| `verify/licences.md` | 授權查核，方案 A–E（C13）、名稱（C14） |
| `verify/competitors-lexical.md` | 競品與詞彙工具查核 |
| `verify/engines-extraction.md` | 引擎與擷取查核（V1–V14） |
| `verify/integration-evaluation.md` | 整合事實、論文、樣本數與斷詞重跑（A–E） |
| `verify/style-locale-content.md` | 風格、語系與內容查核 |
| `verify/critic.md` | 完整性批判、UIMC 與 F-min 快速檢查、缺口清單 G1–G20 |
| `experiments/e1-heldout.md` | E1 held-out 題組設計 |
| `experiments/e1-eval.md` | E1 評估 |
| `experiments/e2-lexical.md` | E2 詞彙後端 |
| `spikes/e1-rules/README.md` | 原型 S1 說明 |
| `gaps/g11-competitors.md` | G11 競品類別 |
| `gaps/g16-principles.md` | G16 內容設計原則 |
| `gaps/g5-lexical-middle.md` | G5 詞彙中間層 |
| `gaps/g12-census.md` | G12 擷取普查與效能 |
