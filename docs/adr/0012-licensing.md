# ADR 0012：授權方案；名稱與商標

| 欄位 | 內容 |
|---|---|
| 狀態 | Accepted（2026-12-17）。專案擁有者在 Phase 0 追蹤項目上對 D1 選了方案 C。四種邊界情形、貢獻者條款與商標查詢（D7）仍待決定。 |
| 日期 | 2026-12-17（接受）；證據日期 2026-12-16 |
| 決策者 | 專案擁有者 |
| 取代 | 無 |
| 相關 | ADR 0002、0004、0005、0010、0011；需求文件 §十四、§二十；[../research/licensing.md](../research/licensing.md)；[../planning/decisions-needed.md](../planning/decisions-needed.md) D1、D7 |

本 ADR 不是法律意見。完整的授權分析、第三方來源分類與顯名義務，見 [../research/licensing.md](../research/licensing.md)。這裡記錄決定、選項、理由與後果。

## 決策背景

- Phase 0 文件入庫前，repo 只有 `README.md` 與 `LICENSE` 兩個檔；`LICENSE` 是 MIT 全文，在本 ADR 接受之前是唯一的授權檔。
- 需求文件 §十四 要求從第一天處理授權：研究適合程式碼、規範文件、詞庫與評估語料的授權方案；MIT、Apache 2.0、CC BY 4.0 都可以評估，但要先分析適用性與相容性；並盡量讓個人、企業、政府、研究人員與其他開源專案都能低障礙使用。
- 需求文件 §二十 規定授權決策要先經專案擁有者確認。
- Formosa 會有四種性質不同的內容：程式碼、書面規範、規則與用語資料、評估語料。另外還可能收錄第三方資料，例如樂詞網的對照資料（OGDL）、Unihan（Unicode-3.0）、OpenCC 的字典（Apache-2.0）。
- 時點：程式碼授權若之後要從 MIT 改成 Apache-2.0，需要全部既有貢獻者同意。現在貢獻者少，改的成本最低，越晚越高（`verify/licences.md` 新風險 8）。所以要在接受第一個外部 PR 之前定案（`verify/critic.md` §9 第 1 點）。

## 問題定義

四種內容各用什麼授權；多種授權怎麼在同一個 repo 裡管理；哪些第三方內容不能進 repo。名稱與商標放在本 ADR 一併記錄，因為它們決定書面規範怎麼防止被冒用。

## 實際證據

以下除另外註明，都是第二輪查核者直接讀過授權原文的結果（`verify/licences.md` C13，VERIFIED）。

### 相容性

- **MIT**：授權標的是「Software and associated documentation files」。用在純資料或語料上，字面不貼切，但不是不能用。沒有明示專利授權。
- **CC 授權用在軟體**：CC 的 FAQ 不建議，因為沒有原始碼散布與專利條款；用在軟體文件可以。
- **FSF 的意見**：CC BY 4.0 與所有版本的 GPL 相容，但不應用在軟體。CC0 與 GPL 相容，但不建議用在軟體，因為 CC0 第 4(a) 條明言不授予專利。Apache-2.0 與 GPLv3 相容、與 GPLv2 不相容。MIT（Expat）與 GPL 相容。
- **CC BY 4.0**：第 3(a)(4) 條允許改作者自選改作的授權，只要不妨礙受領人遵守 CC BY 4.0，但原始部分的顯名義務不會消失。第 2(b)(2) 條不授權專利與商標。
- **OGDL 第 1 版**（[條款](https://data.gov.tw/license)）：
  - 第 3.2 條：沒有依附件格式顯名，視為自始未取得授權。這項義務跟著再轉授權的受領人走，所以含樂詞網衍生內容的檔案不能用 CC0 釋出。
  - 第 4.2 條：依 CC BY 4.0 的方式利用，視為符合本條款。
  - 第 6.3 條：使用者因故意或過失使機關受損時要賠償。CC BY 4.0 與 MIT 沒有這種條款。
  - 顯名格式有三段：提供機關、年份與資料名稱版本；一句釋出聲明；條款網址。
- **樂詞網資料的來源檔**：第二輪發現，`terms.naer.edu.tw` 下載的 ODS 適用的網站宣告沒有提到 OGDL，另有「不得惡意變更」等條件（`verify/licences.md` C1，CORRECTED）。第三輪從 data.gov.tw 的 OGDL 資料集下載了 4 份 CSV 與 ODS 比對（`gaps/g5-lexical-middle.md` §3，VERIFIED）：通信 466 列內容相同；計算機 ODS 的 1,531 列全部在 CSV 中（CSV 多 1 列）；中小學教科書 863／865 列相同，差異只在標記格式；電子計算機約有 1.7% 不同，要逐筆確認。結論：引用樂詞網對照時以 OGDL CSV 為來源，不用 ODS。
- **其他要保留聲明的授權**：Unicode-3.0（Unihan、CLDR）、Apache-2.0（OpenCC、Cloudscape 字串）、MPL-2.0（Mozilla 的術語資料）。MPL-2.0 是檔案層級的 copyleft，可以和其他授權的檔案放在同一個 repo。
- **CC BY-SA 4.0**：只能單向相容到 GPLv3，不能轉成 MIT、CC BY 或 CC0，所以排除。
- **混合授權的管理**：[REUSE 3.3](https://reuse.software/spec-3.3/) 規定授權全文放 `LICENSES/<SPDX id>.txt`，每個檔案以檔頭的 `SPDX-License-Identifier` 或 `REUSE.toml` 標示；`reuse lint` 可以在 CI 檢查。`MicrosoftDocs/win32` 根目錄放 CC BY 4.0、另放 MIT 的 `LICENSE-CODE`，GitHub 顯示 CC-BY-4.0；`fsfe/reuse-tool` 只用 `LICENSES/` 與 `REUSE.toml`，GitHub API 的授權欄是 null。也就是說，GitHub 首頁顯示哪一份授權，取決於根目錄的 `LICENSE`。

### 第三方內容（摘要）

完整清單與條件見 [../research/licensing.md](../research/licensing.md) 第 3 節。

| 類別 | 例子 | 處理 |
|---|---|---|
| 可在條件下收錄或改寫 | 樂詞網 OGDL CSV、行政院《文書處理手冊》（OGDL）、Microsoft Win32 UX 指南（CC BY 4.0）、Microsoft Writing Style Guide 的封存快照 `c6945c32`（CC BY 4.0）、carbon-website 封存 repo（Apache-2.0）、Unihan 與 CLDR 資料（Unicode-3.0）、OpenCC 字典（Apache-2.0）、Cloudscape 字串（Apache-2.0） | 保留原授權與聲明，記錄在來源清單；資料不會因為放進 repo 就變成 MIT |
| 只能引用（原則、條目名稱、網址、短語） | 教育部國語辭典（CC BY-ND 3.0 臺灣）、教育部《重訂標點符號手冊》（CC BY-NC-ND 2.5 臺灣）、Microsoft 繁體中文風格指南 PDF 與 Terminology（沒有授權，只有使用條款）、Microsoft Style Guide 線上版、Cloudscape 網站（AWS Site Terms）、Carbon 新站（IBM Terms of use）、Atlassian 與 Polaris（限定用途）、Mailchimp 內容風格指南（CC BY-NC 4.0）、Mozilla styleguides（LICENSE 與 README 寫的授權不一致，保守視為 BY-SA） | 只借鑑原則，不複製文字或例句 |
| 規範文字只引用編號或連結 | WCAG（只引用成功準則編號）、UTS #35 與 MessageFormat 2 的規格文字（只能連結） | 不改寫、不摘錄 |
| 不收錄 | CC BY-SA、GPL、AGPL、BY-ND、BY-NC 的內容；copyleft 與自訂授權的量測語料（ADR 0011）；中華文化總會來源的兩岸對照表及其下游；CKIP 工具與 jieba-zh_TW 詞典；zhtw-mcp 規則中上游涉及 CC BY-SA 的 55 條（其中 45 條的上游對應是推斷，REPORTED；其餘規則也要逐條確認）；來自維基百科 CC BY-SA 頁面的 humanizer 類規則；沒有授權檔的 UIMC | 不入庫，只記錄來源與排除理由 |

另外兩點：

- twlint 的 `LICENSE` 是改寫過的 Apache-2.0，不是 SPDX 的 `Apache-2.0`；它還有限制 "TWLint" 名稱的商標檔。若要引用，以授權原文為準；Formosa 的名稱與規則 ID 不用 TWLint 或近似字樣（C10）。
- 套件 metadata 與授權檔不一致的情形不少（carbon-website、twlint、eslint-plugin-i18next、cuimao-translator、cn-tw-terms）。來源清單以授權原文為準（`verify/licences.md` 新風險 6）。

### Phase 0 產生的資料

| 資料 | 現況 | 能否入庫 |
|---|---|---|
| E1 held-out 中 codex 撰寫的 180 題 | codex 產出的使用條款 UNKNOWN | 等專案擁有者決定（D5）：確認條款，或改由人工重寫（ADR 0011） |
| E1 held-out 中 Claude 撰寫的 180 題 | 撰寫者新寫的 | 本 ADR 已定案：只有 100% 原創的部分能以 CC0 1.0 入庫，入庫前先排除與量測語料完全相同的字串。是否入庫沒有決定；Phase 0 推送時留在工作筆記（O3） |
| G5 中間層詞表 v1（195 筆） | 由 G5 代理自寫；71 筆的建議詞與樂詞網臺灣欄相同，要加註 OGDL 顯名 | Phase 0 不入庫 |
| F-min 與 S2′ 字集 | 由 Unihan 18.0.0 計算 | 可以，附 Unicode-3.0 聲明 |

E1 held-out 兩部分合計有 15/360 則與量測語料中的字串完全相同，都是 6 個字以內的通用短標籤。這麼短的標籤是否受著作權保護，屬法律判斷（UNKNOWN）。

### 名稱與商標（`verify/licences.md` C14，2026-12-16）

- 2026-12-16 查核時，完全同名的套件、帳號與網域都未被使用；發布前重查。
- 相近名稱很擠，而且在同一個領域：
  - `nagameTW/formosa-humanizer`：MIT，30 stars，2026-07-24 建立，以臺灣用語改寫 humanizer，正是 Formosa UX 要區隔的類型。
  - npm 的 `formosa-mcp`（2026-10-29 建立）與 `@formosa-mcp` scope（約 50 個臺灣公共資料 MCP server）。
  - Hugging Face 的 OpenFormosa 組織（5 個資料集、8 個模型），同樣做臺灣繁體中文語言資源。
- 商標：TIPO、USPTO 與 WIPO 的檢索都需要瀏覽器，查核者無法完成。是否已有「FORMOSA」或「FORMOSA UX」在第 9、42 類的註冊，狀態 UNKNOWN。

## 候選方案

來源：`verify/licences.md` C13。C13 只列方案，不做決定。

| 方案 | 程式碼 | 書面規範 | 規則與用語資料 | 評估語料 | 主要優點 | 主要代價或風險 |
|---|---|---|---|---|---|---|
| A 全部 MIT | MIT | MIT | MIT | MIT | 只有一種授權，最容易理解 | 字面上不適合資料與文件；樂詞網、Unicode、Apache-2.0 的資料仍要另外標示，實際上做不到全部 MIT；沒有專利授權 |
| B MIT＋CC BY 4.0 | MIT | CC BY 4.0 | CC BY 4.0（樂詞網部分同時記錄 OGDL 顯名） | CC BY 4.0 | 符合 CC 與 FSF「軟體用軟體授權、內容用 CC」的建議；OGDL 第 4.2 條直接相容；與 MicrosoftDocs 的做法相同 | 使用規則資料的下游工具要顯名；兩種授權要用 REUSE 管理 |
| C MIT＋CC BY 4.0＋CC0 語料 | MIT | CC BY 4.0 | CC BY 4.0 | CC0 1.0 | 語料可以被任何 benchmark、論文與商業評測無負擔使用 | 語料必須 100% 原創，不能混入任何第三方字串或樂詞網內容；CC0 不授予專利（對語料影響小） |
| D Apache-2.0＋CC BY 4.0 | Apache-2.0 | CC BY 4.0 | CC BY 4.0 | CC BY 4.0 或 CC0 | 明示專利授權與貢獻者的專利授權；企業法務較熟悉；NOTICE 機制可以集中放第三方顯名 | 與 GPLv2-only 專案不相容；修改的檔案要標示變更；從 MIT 改成 Apache-2.0 需要全部既有貢獻者同意 |
| E 程式碼雙授權 | MIT OR Apache-2.0 | CC BY 4.0 | CC BY 4.0 | CC0 或 CC BY 4.0 | 下游自己選；Rust 生態系常見 | 兩份授權並列，說明成本略高 |

各方案的共同點：

- 第三方資料一律保留原授權，集中記錄在來源清單與 `LICENSES/`。
- CC BY-SA、GPL、AGPL、BY-ND、BY-NC 的內容一律不入庫。
- 若要防止書面規範被改寫後冒稱是同一份規範，用名稱與商標政策處理，不用 ND 授權。ND 會擋掉翻譯與在地改寫。

## 建議與採用理由

協調者建議方案 C。2026-12-17 專案擁有者選了方案 C。

### 決定

- 程式碼：MIT，維持現狀。根目錄的 `LICENSE` 不變，GitHub 首頁也就顯示 MIT。
- 書面規範、規則與用語資料：CC BY 4.0。樂詞網衍生的內容照樣依 OGDL 附件格式顯名；以 CC BY 4.0 散布，依 OGDL 第 4.2 條視為合規。
- 評估語料：只有 100% 原創時才用 CC0 1.0，也就是不含任何第三方字串，也不含國家教育研究院（樂詞網）的內容。含這些內容的部分不能用 CC0，要保留原授權。例如 ADR 0011 的「不應被標記」語料來自 VS Code、AOSP、Cloudscape、Common Voice 與 PDIS，維持各自的 MIT、Apache-2.0 或 CC0（Common Voice 的 `taipei_city_gov.txt` 原始來源授權 UNKNOWN）。
- 第三方資料保留原授權。OGDL-Taiwan-1.0、Unicode-3.0、Apache-2.0 的全文，只在真的收錄這類資料時才加進 `LICENSES/`。
- 管理：REUSE 3.3（`LICENSES/`、`REUSE.toml`）。`reuse lint` 現在在本機執行，有 CI 之後放進 CI。
- 替代方案 D（程式碼改用 Apache-2.0）沒有採用。

### 現有路徑的標示（`REUSE.toml`）

`REUSE.toml` 只標示 repo 中已經存在的路徑：

| 路徑 | 授權 | 說明 |
|---|---|---|
| `docs/**`、`README.md`、`AGENTS.md` | CC-BY-4.0 | 文件中附出處的簡短引文，仍依原權利人的條款，不因為放在文件裡就變成 CC BY 4.0。[../research/README.md](../research/README.md) 也寫明這一點 |
| `LICENSE` | 不標示 | 這個檔案就是 MIT 全文。REUSE 3.3 的 Covered Files 不含根目錄的 `LICENSE`，`reuse lint` 不檢查它。若 `reuse lint` 對它報錯，改標為 MIT |

- 每一筆標示的著作權行都是 `2026 LambertWayne Tech Ltd.`，與根目錄 `LICENSE` 相同。
- 還不存在的路徑，不預先寫進 `REUSE.toml`。
- `LICENSES/` 只放有檔案使用的授權全文：REUSE 3.3 不允許放沒有任何檔案使用的授權。2026-12-17 只有 `CC-BY-4.0.txt`。MIT 與 CC0-1.0 的全文，在第一個 MIT 程式碼檔、第一份 CC0 原創語料加入的同一個變更裡放入。

### 未來路徑的預定對照

新增檔案時，依下表標示（檔頭的 SPDX 標籤，或寫進 `REUSE.toml`）：

| 內容 | 授權 |
|---|---|
| 程式碼 | MIT |
| 規則與用語資料 | CC-BY-4.0 |
| 100% 原創的評估語料 | CC0-1.0 |
| 第三方衍生的資料 | 逐檔保留原授權（例如 OGDL-Taiwan-1.0、Unicode-3.0、Apache-2.0），並記錄出處與顯名 |

### 還沒有決定的邊界情形

C13 沒有分析下列四種情形，這次也沒有決定。第一個這類檔案入庫時再決定，並補記在本 ADR：

1. JSON Schema 檔：算程式碼（MIT）還是資料（CC BY 4.0）。
2. 規則 ID 清單：同上。
3. 由規則資料產生的匯出檔（Vale、Weblate、Crowdin）：同上。
4. 同時出現在書面規範與評估語料中的例句：同一句話放在兩處，就會落在 CC BY 4.0 與 CC0 1.0 兩種授權下。

（2026-12-17 補記）邊界情形 1（JSON Schema 檔）仍未決定。Phase 1 加入第一批 schema 檔，暫時這樣處理：

- 新檔案是 `schemas/report.schema.json`、`schemas/rules.schema.json`、`schemas/profile.schema.json`，說明見 [../planning/schemas-v0.md](../planning/schemas-v0.md)。
- `REUSE.toml` 暫時把 `schemas/*.schema.json` 標為 MIT。這是 Phase 1 協調者的建議，不是決定；合併到 main 之前，由擁有者確認或改定。之後加入的 schema 檔（例如情境事實的 `schemas/context-facts.schema.json`）由同一條標示涵蓋，一樣是暫定。
- 「影響與長期維護」寫遇到邊界情形要「先決定、補記在本 ADR，再入庫」。這次擁有者還沒有決定；依擁有者 2026-12-17 對 Phase 1 的指示（不自行決定，先暫標建議的授權，合併前由擁有者確認），檔案先帶著暫定的標示放在 Phase 1 的工作分支，等擁有者決定後才合併到 main。
- 建議 MIT 的理由：
  - schema 是可執行的介面契約，由驗證工具與程式碼產生器讀取。ADR 0004 把規則資料加 JSON Schema 當成與實作語言無關的契約。
  - 下游常把 schema 複製進自己的程式碼。
  - CC 與 FSF 都建議軟體不要用 CC 授權（見「採用理由」第 1 點）。
  - 有創作性的內容（規則文字、用語、範例）放在資料檔，維持 CC BY 4.0。
- 所以 schema 不列舉規則 ID（只用 `pattern` 規定格式），也不放例句；驗證工具 `tools/validate_schemas.py` 拒絕 `examples` 關鍵字。邊界情形 2 與 4 這次沒有觸發。範例檔 `schemas/examples/**` 標 CC BY 4.0。
- 擁有者若改選 CC BY 4.0，只要改 `REUSE.toml` 中 `schemas/*.schema.json` 那一條。目前沒有外部貢獻者，改授權不需要其他人同意。`LICENSES/MIT.txt` 照樣保留，`tools/` 的程式碼使用它。
- `LICENSES/MIT.txt` 在同一個變更中加入，使用它的是三個 schema 檔（暫定）與 `tools/validate_schemas.py`。「現有路徑的標示」中「2026-12-17 只有 `CC-BY-4.0.txt`」與「影響與長期維護」中「現在只有 CC-BY-4.0」，寫的都是這次變更之前的狀態。
- 邊界情形 2、3、4 與貢獻者條款，仍未決定。

### 其他沒有決定或要沿用的細節

- 貢獻者條款：這次沒有決定。第一輪曾提議貢獻者簽 DCO，第二輪的授權查核沒有分析這一點。
- 委託撰寫或標註的內容，要在委託時寫明授權，否則無法以 CC0 釋出。擁有者決定不出母語標註預算（D3），目前沒有委託的計畫；日後若有，照這一條（ADR 0011）。
- 商標查詢（D7）：發布任何套件之前，在 TIPO 查「FORMOSA UX」與「FORMOSA」第 9、42 類，或請專業人士查。仍待決定。

### 採用理由

C13 的證據：

1. 符合 CC 與 FSF 的建議：軟體用軟體授權，內容用 CC。同一個 repo 內文件用 CC BY 4.0、程式碼用 MIT，已有 MicrosoftDocs 的實例。
2. OGDL 第 4.2 條讓樂詞網資料可以用 CC BY 4.0 散布。
3. 程式碼授權不變，不用處理既有貢獻者同意的問題。
4. CC0 的語料讓任何 benchmark、論文與商業評測都能直接使用，符合需求文件 §十四「低障礙使用」的目標。

時點：D1 要在接受第一個外部 PR 之前定案，因為之後改程式碼授權要全部貢獻者同意；2026-12-17 定案。

代價：

- 使用規則資料的下游工具要顯名。規則資料在方案 B 到 E 都是 CC BY 4.0，所以這是 B 到 E 共同的代價。
- 兩種以上的授權要用 REUSE 管理。
- 目前還沒有任何一份語料確認符合 CC0 的條件（ADR 0011）。

### 決定的狀態

| 項目 | 狀態 | 影響 |
|---|---|---|
| 授權組合（D1） | 已決定（2026-12-17）：方案 C；替代方案 D 沒有採用 | `LICENSES/`、`REUSE.toml`、每個資料檔的授權標示；ADR 0011 的原創語料可以用 CC0 |
| 現有路徑的標示 | 已決定，見「現有路徑的標示」 | — |
| 未來路徑 | 依「未來路徑的預定對照」 | 新增檔案時的標示 |
| 四種邊界情形 | 未決定：第一個這類檔案入庫時決定，補記在本 ADR | 這些檔案的授權標示 |
| 邊界情形 1：JSON Schema 檔 | （2026-12-17 補記）未決定。暫標 MIT，合併到 main 之前由擁有者確認或改定；見「還沒有決定的邊界情形」的補記 | `REUSE.toml` 中 `schemas/*.schema.json` 的標示 |
| 貢獻者條款 | 未決定 | 接受外部 PR 的流程 |
| 商標查詢（D7） | 未決定：發布任何套件之前完成 | 套件名稱（ADR 0004） |

## 放棄其他方案的理由

- **方案 A**：實際上做不到。只要收錄樂詞網、Unicode 或 Apache-2.0 的資料，這些檔案就要保留自己的授權與顯名；OGDL 的顯名義務也不會因為改標 MIT 而解除。
- **方案 B**：可行，和 C 只差在語料。語料若無法確保 100% 原創（例如含樂詞網內容），就只能用 CC BY 4.0，也就是 B 的做法；第三方字串則保留原授權。
- **方案 D**：沒有採用。代價是與 GPLv2-only 專案不相容，而且要改既有的 MIT。若採用者或貢獻者要求明示的專利授權，依「重新檢討的條件」再評估。
- **方案 E**：下游可以自選，但要多說明一份授權。Rust 生態系常見這種做法。ADR 0004 的 MVP 參考引擎用 Python 標準函式庫（D6）；Phase 3 之後若加做編譯核心，再看這一點。

## 影響與長期維護

- `LICENSES/` 只放有檔案使用的授權全文，現在只有 CC-BY-4.0。MIT、CC0-1.0 的全文，等第一個這類檔案加入時再放；OGDL-Taiwan-1.0、Unicode-3.0、Apache-2.0 的全文，等真的收錄樂詞網、Unicode 或 Apache-2.0 的資料時再加。`OGDL-Taiwan-1.0` 在 SPDX 清單內，但不是 OSI 核可的授權。
- 新增檔案時，依「未來路徑的預定對照」標示。遇到四種邊界情形之一，先決定、補記在本 ADR，再入庫。
- 第三方顯名由程式依資料檔的出處欄位產生（ADR 0002 的 sources 欄位），OGDL 照附件格式。OGDL 對顯名錯誤的後果重，手寫容易出錯（`verify/licences.md` 新風險 10）。
- 樂詞網資料改版時，要重新下載 OGDL CSV，並更新顯名中的年份與資料版本。
- 書面規範的名稱與規則 ID 要有名稱政策；不用其他專案的名稱或商標（例如 TWLint），也不用公司商標當 profile 名稱（ADR 0010）。
- 任何套件都不命名為 `formosa-mcp` 或 `formosa-humanizer`（ADR 0004）。

## 潛在風險

- **OGDL 顯名出錯。** 未依格式顯名就視為自始未取得授權，另有賠償條款。緩解：由程式依 OGDL 附件格式產生聲明（`verify/licences.md` 新風險 10）。
- **樂詞網資料版本漂移。** 電子計算機名詞的 OGDL CSV 與網站 ODS 約有 1.7% 不同，哪一份比較新、之後是否同步，都不知道（UNKNOWN，`gaps/g5-lexical-middle.md` §12）。緩解：只用 OGDL CSV，證據列逐筆核對。
- **CC0 語料被汙染。** 混入第三方字串或樂詞網內容，就失去 CC0 的資格。緩解：入庫前與量測語料比對（E1 的做法），委託時寫明授權。
- **沒有專利授權。** MIT、CC BY 4.0 與 CC0 都沒有明示專利授權。若企業採用時提出要求，再評估方案 D；越晚改，成本越高。
- **上游授權標示不一致。** 只看 SPDX 欄位或 GitHub 的授權欄會誤判。緩解：來源清單以授權原文為準。
- **名稱混淆與商標。** 相近名稱多，商標狀態 UNKNOWN。緩解：發布前查商標；套件名稱避開 `formosa-mcp` 與 `formosa-humanizer`。
- **法律判斷。** 例如只取教育部辭典的詞目是否算修改、短標籤是否受著作權保護。本 ADR 不做判斷；必要時請專業人士確認，對外聯絡要先經專案擁有者同意。

## 未來遷移成本

- 程式碼從 MIT 改成 Apache-2.0：需要全部既有貢獻者同意。貢獻者越多越難。
- 含樂詞網衍生內容的資料，之後不能改成 CC0。
- 之後若改成其他方案，資料檔與文件都要重新標示（推論），並寫新的 ADR 取代本 ADR。

## 重新檢討的條件

- 第一個屬於四種邊界情形的檔案要入庫。
- 要收錄授權類型不在本 ADR 範圍的新第三方資料。
- 採用者或貢獻者要求明示的專利授權。
- ADR 0004 的閘門決定加做編譯核心（例如用 Rust 時，方案 E 的分量會不同）。
- 商標查詢有結果。
- 樂詞網的 OGDL 資料集或授權條款改變。

## 證據來源

Phase 0 工作筆記（未公開）：

- 需求文件（`REQUIREMENTS.md`）：§十四、§二十。
- `verify/licences.md`：C1（樂詞網與 OGDL）、C2（教育部辭典）、C3（文書處理手冊）、C4（Mozilla）、C5（Microsoft）、C6（Cloudscape）、C7（carbon-website）、C8（Unicode）、C9（zhtw-mcp）、C10（twlint）、C11（humanizer）、C12（量測語料）、C13（授權方案與相容性）、C14（名稱）、X1–X5、S1（W3C）、S2.5（Polaris）、S2.6（Mailchimp）、新風險 1–10。
- `verify/style-locale-content.md`：§10（Atlassian 與 Polaris）。
- `gaps/g5-lexical-middle.md`：§3（OGDL CSV 與 ODS 比對）、§4（詞表 v1 的授權依據）、§12（UNKNOWN 項目）。
- `experiments/e1-heldout.md`：§6.4（原創性檢查）、§12（授權與來源）。
- `experiments/e2-lexical.md`：F-min 與 S2′ 的字集來源。
- `verify/critic.md`：§9 第 1、3、7、10、11、12 點。

公開文件：

- [../research/licensing.md](../research/licensing.md)
- [../research/sources.md](../research/sources.md)
- [../planning/decisions-needed.md](../planning/decisions-needed.md)
