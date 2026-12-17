# 授權分析

- 狀態：Phase 0 研究結果。擁有者在 2026-12-17 選了方案 C（D1），[ADR 0012](../adr/0012-licensing.md) 改為 Accepted。決定見第 2.4 節，已做的步驟見第 2.5 節，仍待決的事見第 8.1 節；其他各節是 Phase 0 的研究結果。
- 證據日期：2026-12-16。決定日期：2026-12-17。
- 本文件不是法律意見。涉及法律判斷的地方（例如「是否構成改作」「是否受著作權保護」）標為「推論」或 UNKNOWN。
- 證據出處：Phase 0 工作筆記（Phase 0 working notes，未公開），以檔名與節次標示，例如 `verify/licences.md` C13。
  - 主要依據是 round 2 的授權查核 `verify/licences.md`（下文的 C1–C14、X1–X5、S1、S2.x 都指這份檔案的節次）。
  - round 3 有更新的地方以 round 3 為準。例如 `gaps/g5-lexical-middle.md` 第 3 節更新了 C1 的樂詞網結論。
- 標記：VERIFIED＝查核者讀過原始授權檔、條款頁或 API；REPORTED＝來自次級來源或推斷；UNKNOWN＝查不到，附原因。`verify/licences.md` 的判定詞（CONFIRMED、CORRECTED）照原樣引用。
- 本文件只寫授權結構、數量與少數名稱，不抄錄授權條款、規則清單、詞表或語料字串。完整的來源登記見 [sources.md](sources.md)。

## 1. 摘要

1. **只用 MIT 不夠。** 程式碼、書面規範、規則與用語資料、評估語料的性質不同，應分開授權（C13，CONFIRMED）。
2. **五個方案；擁有者選了方案 C（2026-12-17）。**
   - 方案 A–E 見第 2.3 節。
   - 方案 C 是協調者的建議：程式碼維持 MIT；書面規範與規則、用語資料用 CC BY 4.0；評估語料只有在 100% 原創時才用 CC0 1.0；以 REUSE 3.3 管理。決定與已做的步驟見第 2.4、2.5 節。
   - 當時列的替代方案是方案 D（程式碼改用 Apache-2.0），適用於重視明示專利授權的情況；擁有者沒有選。
   - 決定在接受任何外部 PR 之前做出。
3. **能改寫進 repo 的第三方內容不多，而且幾乎都要顯名或保留聲明。** 例如樂詞網的 OGDL 版 CSV、行政院《文書處理手冊》（OGDL）、Microsoft Win32 UX 指南與 Writing Style Guide 封存快照（CC BY 4.0）、Carbon 封存 repo（Apache-2.0）、GOV.UK 與幾個 MIT 授權的設計系統、Unicode 資料（Unicode-3.0）、OpenCC 字典（Apache-2.0）。見第 3.2 節。
4. **許多權威來源只能引用。** 教育部辭典（CC BY-ND 3.0 台灣版）、教育部《重訂標點符號手冊》（CC BY-NC-ND 2.5 台灣版）、Microsoft 繁體中文風格指南（沒有授權，只有使用條款），以及 Apple、Google、Atlassian、Polaris 等。CC BY-SA、GPL、AGPL、BY-ND、BY-NC 的內容一律不入庫（C13）。見第 3.3、3.4 節。
5. **量誤報用的「乾淨層」語料幾乎都是 copyleft 或自訂授權。** 53,332 條中有 49,523 條（92.9%）屬 AGPL／GPL、MPL-2.0 或自訂授權（C12，全數計算）。這些字串只能當內部影子語料：依固定 commit 在測試時下載，不入庫，只公布彙總數字。
6. **可公開的「不應被標記」語料來自 5 個寬鬆授權來源**，合計 55,868 個去重字串（`gaps/g5-lexical-middle.md` 第 5.1 節）。公開前還有兩件事沒查：Common Voice 其中一個檔的原始來源授權，以及 AOSP 三個 repo 是否附 NOTICE 檔（第 5.2 節）。
7. **zhtw-mcp 只當使用者自行安裝的選用工具。** 它的規則中有 55 條（`src:deaitone` 45 條、`src:voiceguard` 10 條）的上游涉及 CC BY-SA 4.0 來源，它的 `THIRD-PARTY-NOTICES.md` 沒有列出；deaitone 的上游對應是推斷的（REPORTED；C9；`experiments/e2-lexical.md` 第 4.4 節）。Formosa 不打包它，也不複製它的規則。
8. **名稱：完全同名的套件名與網域都沒有人用，但相近名稱很擠，商標狀態 UNKNOWN。** 任何套件都不可命名為 `formosa-mcp` 或 `formosa-humanizer`。發布套件前要做商標檢索（C14）。

## 2. Formosa UX 自己的授權

### 2.1 現況

- Phase 0 文件入庫前，repo 只有 `README.md` 與 `LICENSE` 兩個檔；`LICENSE` 是 MIT 全文。2026-12-17 依方案 C 另外加上 `LICENSES/` 與 `REUSE.toml`（第 2.5 節）；根目錄的 `LICENSE` 沒有改。
- MIT 的授權標的寫的是軟體與相關文件檔案。用在純資料或語料上，字面不貼切，但不是不能用。MIT 沒有明示專利授權（C13）。
- 「全部 MIT」實際上做不到。只要收錄樂詞網（OGDL）、Unicode 或 Apache-2.0 的資料，這些檔案就要保留自己的授權與顯名（C13 方案 A）。
- OGDL 的顯名義務跟著再轉授權的受領人走。把資料改標 MIT 不會解除這項義務（C1，推論）。

### 2.2 相容性依據

下表整理 C13 的相容性證據（2026-12-16）。附連結的各列，查核者直接讀了原文：

| 來源 | 與 Formosa 有關的重點 |
|---|---|
| [CC FAQ](https://creativecommons.org/faq/#can-i-apply-a-creative-commons-license-to-software)：CC 授權能否用在軟體 | 不建議用在軟體：沒有原始碼散布與專利條款，目前與主要軟體授權不相容。可以用在軟體文件 |
| [FSF 授權清單](https://www.gnu.org/licenses/license-list.html) | CC BY 4.0 與所有版本的 GPL 相容，但不應用在軟體。CC0 與 GPL 相容，但不建議用在軟體，因為 CC0 第 4(a) 條明言不授予專利。Apache-2.0 與 GPLv3 相容、與 GPLv2 不相容；FSF 因為專利條款，建議較大的程式用 Apache-2.0。MIT（Expat）與 GPL 相容。Unicode License v3 與所有版本的 GPL 相容 |
| [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.txt) 第 3(a)(4) 條 | 分享改作時，改作者可以自選授權，只要不妨礙受領人遵守 CC BY 4.0。所以從 CC BY 4.0 來源（以及依 OGDL 第 4.2 條轉入的樂詞網資料）衍生的資料，可以放在 MIT 或 CC BY 4.0 檔案裡，但原始部分的顯名義務不會消失 |
| CC BY 4.0 第 2(b)(2) 條 | 不授權專利與商標 |
| [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/legalcode.txt) 第 4(a) 條 | 不授予專利 |
| [OGDL 第 1 版](https://data.gov.tw/license) 第 3.2、4.2 條 | 未依附件格式顯名，視為自始未取得授權；依 CC BY 4.0 的方式利用，視為符合本條款。所以含樂詞網衍生內容的檔案不能用 CC0 釋出，用 CC BY 4.0 釋出則合規 |
| CC FAQ（相容性） | CC BY-SA 4.0 只能單向相容到 GPLv3，不能轉成 MIT、CC BY 或 CC0 |
| MPL-2.0 | 檔案層級 copyleft，可以與其他授權的檔案放在同一個 repo |
| [REUSE 3.3](https://reuse.software/spec-3.3/) | 授權全文放 `LICENSES/<SPDX id>.txt`；以檔頭 `SPDX-License-Identifier` 或 `REUSE.toml` 標示每個檔案的授權；`reuse lint` 可以在 CI 檢查 |

### 2.3 方案 A–E

來源：C13。相容性有原文依據；C13 只列方案，不做決定。

| 方案 | 程式碼 | 書面規範 | 規則與用語資料 | 評估語料 | 主要優點 | 主要代價或風險 |
|---|---|---|---|---|---|---|
| A 全部 MIT | MIT | MIT | MIT | MIT | 單一授權，最容易理解 | 字面上不適合資料與文件；樂詞網、Unicode、Apache-2.0 資料仍須另標，實際上做不到全部 MIT；沒有專利授權 |
| B MIT＋CC BY 4.0 | MIT | CC BY 4.0 | CC BY 4.0（樂詞網部分同時記錄 OGDL 顯名） | CC BY 4.0 | 符合 CC 與 FSF「軟體用軟體授權、內容用 CC」的建議；OGDL 第 4.2 條直接相容；與 MicrosoftDocs 的做法相同 | 使用規則資料的下游工具要顯名；兩套授權要用 REUSE 管理 |
| C MIT＋CC BY 4.0＋CC0 語料 | MIT | CC BY 4.0 | CC BY 4.0 | CC0 1.0 | 語料可被任何 benchmark、論文、商業評測無負擔使用 | 語料必須 100% 原創，不能混入任何第三方字串或樂詞網內容；CC0 不授權專利（對語料影響小） |
| D Apache-2.0＋CC BY 4.0（＋CC0 語料） | Apache-2.0 | CC BY 4.0 | CC BY 4.0 | CC BY 4.0 或 CC0 | 明示專利授權與貢獻者專利授權；企業法務較熟悉；NOTICE 機制可以集中放第三方顯名 | 與 GPLv2-only 專案不相容；修改的檔案要標示變更；從 MIT 改成 Apache-2.0 需要全部既有貢獻者同意 |
| E 程式碼 MIT OR Apache-2.0 雙授權 | MIT OR Apache-2.0 | CC BY 4.0 | CC BY 4.0 | CC0 或 CC BY 4.0 | 下游自選；Rust 生態常見 | 兩份授權並列，說明成本略高 |

各方案的共同點（C13）：

- 第三方資料（樂詞網、Unihan、CLDR、OpenCC、Cloudscape 字串）一律保留原授權，集中記錄在來源清單與 `LICENSES/`。
- CC BY-SA、GPL、AGPL、BY-ND、BY-NC 的內容一律不入庫。
- 若要防止書面規範被改寫後冒稱是同一份規範，可以用名稱與商標政策處理，不必用 ND 授權。ND 會擋掉翻譯與在地改寫。

### 2.4 決定：方案 C

**擁有者在 2026-12-17 選了方案 C**，也就是協調者原本的建議。

- 程式碼與 JSON Schema 檔採 MIT（ADR 0012 的 2026-12-17 補記）。根目錄的 `LICENSE` 不變。
- 書面規範、規則與用語資料：CC BY 4.0。樂詞網衍生的內容照樣依 OGDL 附件格式顯名；以 CC BY 4.0 散布，依 OGDL 第 4.2 條視為合規。
- 評估語料：只有 100% 原創時才用 CC0 1.0。含任何第三方字串或樂詞網內容的語料不能用 CC0。
- 第三方資料保留原授權。OGDL-Taiwan-1.0、Unicode-3.0、Apache-2.0 的全文，等真的收錄這類資料時才加進 `LICENSES/`。
- 管理：REUSE 3.3（`LICENSES/`、`REUSE.toml`）。`reuse lint` 現在在本機執行，有 CI 之後放進 CI。

**理由（依 C13 的證據）：**

- 符合 CC 與 FSF 的建議：軟體用軟體授權，內容用 CC。同一個 repo 內文件用 CC BY 4.0、程式碼用 MIT，已有 `MicrosoftDocs/win32` 的實例（C5、C13）。
- OGDL 第 4.2 條讓樂詞網資料直接相容。
- 程式碼授權不變，不必處理既有貢獻者同意的問題。
- CC0 語料讓任何 benchmark、論文與商業評測都能無負擔使用。

**代價：**

- 使用規則資料的下游工具要顯名。規則資料在方案 B–E 都是 CC BY 4.0，所以這是 B–E 共同的代價（C13 列在方案 B）。
- 兩種以上的授權要用 REUSE 管理。
- 目前還沒有一份語料確認符合 CC0 的條件（見第 5.2、5.3 節）。

**當時的替代方案：方案 D（程式碼改用 Apache-2.0）。** 適用於擁有者認為明示的專利授權重要的情況；擁有者沒有選。

- 優點：明示專利授權與貢獻者專利授權；企業法務較熟悉；NOTICE 機制可以集中放第三方顯名。
- 代價：與 GPLv2-only 專案不相容；修改的檔案要標示變更。
- 從 MIT 改成 Apache-2.0 需要全部既有貢獻者同意。現在貢獻者少，改的成本最低，越晚越高（`verify/licences.md` 新風險 8）。

**時點：** 在接受任何外部 PR 之前定案（`verify/critic.md` 第 9 節第 1 點）。之後要改程式碼授權，仍要全部既有貢獻者同意。

**狀態：** Accepted（2026-12-17）。決策寫在 [ADR 0012](../adr/0012-licensing.md)（另見 [ADR 索引](../adr/README.md)）；仍待決的細節見第 2.5、8.1 節與 [decisions-needed.md](../planning/decisions-needed.md)。要改這個決定，依 ADR 索引的規則寫一份新的 ADR 取代 0012。

### 2.5 選定之後要做的事

1. **已完成（2026-12-17）：根目錄 `LICENSE` 維持 MIT。** GitHub 首頁顯示的授權由根目錄的 `LICENSE` 決定（C13），所以首頁仍顯示 MIT：
   - `MicrosoftDocs/win32` 根目錄放 CC BY 4.0，另放 `LICENSE-CODE`（MIT），GitHub 顯示 CC-BY-4.0。
   - `fsfe/reuse-tool` 只用 `LICENSES/` 與 `REUSE.toml`，GitHub API 的授權欄是 null。
2. **已完成（2026-12-17）：`LICENSES/` 放授權全文。** REUSE 3.3 不允許放沒有任何檔案使用的授權全文，目前有 CC-BY-4.0 與 MIT。加入第一份 CC0 原創語料時再放 CC0-1.0 全文；收錄樂詞網、Unicode 或 Apache-2.0 資料時，再加 OGDL-Taiwan-1.0、Unicode-3.0、Apache-2.0。2026-12-17 補記：`data/charsets/` 收錄 Unihan 衍生的字集，已加 `LICENSES/Unicode-3.0.txt` 與根目錄的 `NOTICE`（[charsets-unihan.md](../planning/charsets-unihan.md)）。這些都是 SPDX id；`OGDL-Taiwan-1.0` 在 SPDX 清單內，但不是 OSI 核可的授權（C1）。
3. **已完成（2026-12-17）：`REUSE.toml` 依路徑標示授權。** `reuse lint` 現在在本機執行；repo 還沒有 CI，有 CI 之後放進 CI。現在的對照：

   | 路徑 | 授權 |
   |---|---|
   | `docs/**`、`README.md`、`AGENTS.md` | CC-BY-4.0 |
   | `tools/**` | MIT |
   | `schemas/*.schema.json` | MIT |
   | `schemas/examples/**`、`data/profiles/**` | CC-BY-4.0 |
   | `data/charsets/**`（2026-12-17 補記） | Unicode-3.0（Unihan 衍生） |
   | `NOTICE`（2026-12-17 補記） | CC-BY-4.0；其中的 Unicode 聲明照原文 |
   | `LICENSE` | 不另外標示。它就是 MIT 全文；REUSE 3.3 的 Covered Files 不含根目錄的 `LICENSE`，`reuse lint` 不檢查它。若 `reuse lint` 要求標示，就標為 MIT |

   - 每筆標示的著作權行都是「2026 LambertWayne Tech Ltd.」，與根目錄的 `LICENSE` 相同。
   - 文件中附出處的簡短引文，仍依原權利人的條件使用，不因這份對照變成 CC BY 4.0（見[研究文件索引](README.md)與 ADR 0012）。
   - 還不存在的路徑不先寫進 `REUSE.toml`。日後的對照依 ADR 0012：程式碼 MIT；規則與用語資料 CC-BY-4.0；原創的評估語料 CC0-1.0；從第三方衍生的資料逐檔保留原授權。
4. 第三方顯名由程式依資料檔的出處欄位產生，OGDL 照附件格式。OGDL 對顯名錯誤的後果重（自始不取得授權），手寫容易出錯（`verify/licences.md` 新風險 10）。收錄第一份第三方資料時要有。2026-12-17 補記：Unihan 字集的 `NOTICE` 是手寫的，因為 Unicode-3.0 的聲明只有一段固定文字；OGDL 資料收錄前仍要有產生程式。
5. 來源清單以授權原文為準，不能只看套件 metadata 或 GitHub 的授權欄。carbon-website、twlint、eslint-plugin-i18next、cuimao-translator、cn-tw-terms 都有 metadata 與授權檔不一致的情形（`verify/licences.md` 新風險 6）。

擁有者已確認 JSON Schema 檔採 MIT。下列邊界情形仍待首次加入時決定，結果記在 ADR 0012。

- 規則 ID 清單，以及由規則資料產生的匯出檔（Vale、Weblate、Crowdin），各算程式碼還是資料。
- 書面規範裡的正誤例句與評估語料的界線。同一句話若同時放在兩處，會落在兩種授權下。

## 3. 第三方內容：哪些可以進 repo

### 3.1 分類

採 `gaps/g16-principles.md` 第 0.5 節的分類，再加上 C13 的排除規則：

| 類別 | 定義 | Formosa 的做法 |
|---|---|---|
| 可改寫 | 允許改寫、翻譯與再散布（含商業），條件只有標示出處或保留聲明：MIT、Apache-2.0、BSD、CC BY 4.0、OGL v3.0、CC0 或美國公有領域。OGDL 依第 4.2 條與 CC BY 4.0 相容，也歸這一類 | 可以改寫進標準，或收錄成資料；依第 4 節顯名 |
| 可改寫，但有 share-alike 或 copyleft | CC BY-SA、GPL、GFDL | 不入庫 |
| 只能引用 | 保留所有權利、沒有授權聲明、限定用途，或只限非商業 | 只寫原則、短語、網址與位置；規則文字自己寫 |
| 不明 | 授權或條款頁打不開 | 先當作只能引用 |

內容設計來源的分布（`gaps/g16-principles.md` 第 3.4 節）：17 條內容設計原則的 78 筆引用，用到 53 份文件。區間把這 78 筆當成撰寫過程的樣本來算；就這份清單本身而言是普查。

- 可改寫 26/53（49.1%，95% CI 35.06%–63.16%）；只能引用 24/53（45.3%，31.56%–59.55%）；不明 3/53（5.7%，1.18%–15.66%）。
- 21 個組織中，至少有一份可改寫文件的有 9 個（42.9%，21.82%–65.98%）：GOV.UK、Microsoft、Vercel、Ant Design、IBM、GitLab、Twilio、Red Hat、ByteDance Semi。
- 17 條原則都至少有一個可改寫的來源佐證（17/17，80.49%–100%）。最薄的是 #4、#14b（只有 GOV.UK）與 #17（只有 Microsoft 封存快照與 Win32 指南）。

### 3.2 可以在條件下改寫或收錄

除另有註明外，授權狀態為 VERIFIED。

| 來源 | 授權 | 條件與注意 | 證據 |
|---|---|---|---|
| 樂詞網 OGDL 版 CSV：兩岸對照名詞-計算機（[data.gov.tw 15275](https://data.gov.tw/dataset/15275)）、兩岸對照名詞-通信（15284）、資訊名詞-兩岸中小學教科書（15406） | OGDL-Taiwan-1.0（data.gov.tw API `license`＝1） | 從 `opendata.naer.edu.tw` 的 CSV 取用，不用 `terms.naer.edu.tw` 下載頁的 ODS。與 ODS 比對：15284 內容相同（466＝466 列）；15406 實質相同（865 列中 863 列一致，另 2 列只差格式）；15275 的 ODS 1,531 列全在 CSV 的 1,532 列之內。依 OGDL 附件格式顯名，不能放進 CC0 檔案 | `gaps/g5-lexical-middle.md` §3；C1 |
| 樂詞網 電子計算機名詞（data.gov.tw 15416） | OGDL-Taiwan-1.0 | CSV 與 ODS 共同 131,809 列，只在 CSV 2,395 列、只在 ODS 2,173 列（約 1.7%）。逐筆確認：證據列必須在 OGDL CSV 中找得到 | `gaps/g5-lexical-middle.md` §3 |
| 國教院在 data.gov.tw 的資料集 | 149 個資料集的授權欄都是 OGDL 第 1 版 | 標 OGDL 表示國教院主張擁有完整權利或可再轉授權，可作合理信賴。網站宣告另寫明非國教院權利所有者要原權利人同意（見第 3.4 節的兩岸對照表） | C1 |
| 行政院《文書處理手冊》（112-09-20 修正，PDF 160 頁） | OGDL 第 1 版（行政院〈政府網站資料開放宣告〉） | 依 OGDL 附件格式顯名。宣告保留三項例外：機關特別聲明須經同意的著作、第三人著作人格權、不得惡意變更。附錄〈法律統一用字表〉源自立法院，是否屬第三人著作或屬著作權法第 9 條不受保護的公文，屬法律判斷；只改寫成規則並註明出處，風險低（推論） | C3 |
| 〈政府網站服務管理規範〉（webguide 平台） | CC BY 4.0，另寫「不得再授權、僅得以原提供機關名義提供公眾使用」 | 轉載時標示「數位發展部，CC BY 4.0」，不包進 Formosa 自己的再授權 | C3 附記 |
| Microsoft Win32 UX guidelines（`MicrosoftDocs/win32`） | 文件 CC BY 4.0、程式碼 MIT；`ThirdPartyNotices` 寫明不授予 Microsoft 名稱與商標 | 可以改寫規則文字。錯誤訊息頁的正誤範例多為截圖（44 個標籤中 37 個接圖），能改寫的是規則文字 | C5；`verify/style-locale-content.md` §16 |
| Microsoft Writing Style Guide 封存快照（`MicrosoftDocs/microsoft-style-guide@c6945c32`，最後推送 2024-11-13） | CC BY 4.0（程式碼 MIT） | 只有快照可以改寫；線上版適用 Microsoft Learn 使用條款（見第 3.3 節）。快照已過時：快照的 sorry 條目建議改用 Oops 或 Hmm，線上版已刪掉這句。改寫前要逐段對照線上版 | C5；`gaps/g16-principles.md` §7 |
| carbon-website 封存 repo（`5e9cd1da`，2026-09-30 封存） | Apache-2.0 | repo 沒有 NOTICE 檔。義務是附授權全文、修改過的檔案標示變更、保留 "Copyright 2018 IBM Corp." 與檔內既有聲明。`package.json` 寫 MIT，與 `LICENSE` 不一致，以 `LICENSE` 為準。新站適用 IBM Terms of use，只能引用 | C7 |
| GOV.UK Design System 與 Service Manual | repo 為 MIT，網站內容為 OGL v3.0 | 可以改寫，標示出處 | `gaps/g16-principles.md` §2.1 |
| GitLab Pajamas、Twilio Paste、Ant Design、ByteDance Semi、Vercel web-interface-guidelines、PatternFly | MIT | 可以改寫，保留著作權與授權聲明 | `gaps/g16-principles.md` §2.1 |
| PDIS 設計系統（`PDIS/design-system@6925f60`） | MIT | 2022-10-25 之後沒有 commit，自述尚未完成。按鈕頁有 3 句按鈕文字原則，是目前找到唯一出自政府單位的 UI 文案規則；引用時註明出處 | `verify/style-locale-content.md` §5 |
| 《中文文案排版指北》 | MIT | 可以重用，保留聲明 | S2.30 |
| W3C clreq | W3C Software and Document License 2023（SPDX `W3C-20150513`） | 允許修改，條件是附完整 NOTICE 與變更聲明 | S1 |
| Unihan、CLDR 資料、ICU 的自有部分 | Unicode-3.0 | 聲明要隨所有副本，或出現在相關文件中；不得以權利人名義宣傳。CLDR 內的 UTS #35 規格文字與 MF2 規格文字，不得為公開散布而複製或修改，只能連結 | C8 |
| OpenCC 字典（例如 `TWPhrases.txt`，876 條） | Apache-2.0 | 沒有 NOTICE 檔。附授權全文、修改的檔案標示變更、保留檔頭聲明。取用的檔案維持 Apache-2.0，不會變成 MIT | X2 |
| libaddressinput 資料 | 資料 CC BY 4.0，程式 Apache-2.0 | 收錄資料要顯名 | S2.27 |
| 中華郵政 3 碼郵遞區號（`County_h_10906.xml`，368 個不重複的 3 碼） | OGDL 第 1 版 | 要顯名。只能檢查格式與前 3 碼；3+3 資料不能散布（見第 3.4 節）。round 1 VERIFIED，round 2 沒有重查 | `dossiers/locale-typography-a11y.md` §4.1 |
| 兩份社群詞表：StopChLang_Dictionary（762 組）、Chinese-Vocabulary-Radar（788 筆） | MIT（REPORTED：G11 的候選清單沒有標示是否讀過授權原文） | 只記為詞彙層的候選來源；Phase 0 沒有抄錄，也沒有評估。收錄前要讀授權原文 | `gaps/g11-competitors.md` §3.2 |

### 3.3 只能引用

| 來源 | 授權或條款 | 可以做的事 | 證據 |
|---|---|---|---|
| 教育部《重編國語辭典修訂本》《國語辭典簡編本》（[授權說明頁](https://language.moe.gov.tw/001/Upload/Files/site_content/M0001/respub/index.html)） | CC BY-ND 3.0 台灣版（SPDX 沒有台灣版 id）。可商用、可原樣散布；不得修改個別條目；不論是否再散布，都要完整保留使用說明 | 只在本機查詢，不收錄釋義。規劃中的「臺灣詞界保護」不能用辭典全文。g0v/moedict-data 的 metadata 寫 MIT，但辭典本文仍屬教育部 | C2；`gaps/g5-lexical-middle.md` §11 |
| 教育部《重訂標點符號手冊》 | CC BY-NC-ND 2.5 台灣版（[版權頁](https://language.moe.gov.tw/001/Upload/files/SITE_CONTENT/M0001/HAU/c2.htm)；PDF 文字層沒有授權字樣） | NC 條款使手冊內容不能進入任何可商用的 Formosa 產物，連附上原文作參考也不行。只引用條目名稱與位置，規則文字自己寫 | X1；`verify/style-locale-content.md` §12 |
| Microsoft 繁體中文風格指南 PDF（62 頁）與 Microsoft Terminology | 沒有授權；適用 [Microsoft Terms of Use](https://www.microsoft.com/en-us/legal/terms-of-use)：只限個人、非商業使用，不得修改或製作衍生作品，資料彙編受保護 | 只引用頁碼。TBX 檔內沒有授權檔是 round 1 的觀察，round 2 沒有重新下載（REPORTED） | X5 |
| Microsoft Writing Style Guide 線上版 | [Microsoft Learn 使用條款](https://learn.microsoft.com/en-us/legal/termsofuse)：除非另有標示，只供個人、非商業使用 | 只引用網址 | C5 |
| Cloudscape 網站上的指南 | 頁尾 All rights reserved；Site terms 連到 [AWS Site Terms](https://aws.amazon.com/terms/)，只允許個人使用，不得修改或衍生使用 | 只借鑑原則、引用網址。i18n 字串是另一回事（Apache-2.0，見第 5.2 節） | C6 |
| Carbon 新站 | [IBM Terms of use](https://www.ibm.com/legal/terms)：有限的存取與顯示，不得鏡像 | 只引用 | C7 |
| Atlassian Design System | [ADS License](https://atlassian.design/license)：只限 Atlassian 外掛用途；不得修改、翻譯、製作衍生作品或散布 | 只引用，連翻譯都不行 | `verify/style-locale-content.md` §10 |
| Shopify Polaris | MIT 文字加上限定用途條款（只能用於與 Shopify 整合或互通的應用），不是 OSI 授權 | Formosa 無法符合這個條件，只引用 | S2.5；`verify/style-locale-content.md` §10 |
| Mailchimp 內容風格指南 | CC BY-NC 4.0 | 只引用 | S2.6；`gaps/g16-principles.md` §7 |
| Apple HIG、Google Material 3、Stripe、Adobe Spectrum、Intuit、Canva | 沒有開放授權。Spectrum 頁面沒有聲明，Adobe 條款頁回 403，依頁面歸類 | 只引用原則與短語 | `gaps/g16-principles.md` §2.2、§5、§7 |
| W3C WCAG 2.2 | [W3C Document License](https://www.w3.org/copyright/document-license/)（沒有 SPDX id）：可以照原樣複製；衍生內容只限放在軟體與其文件中，不得作為技術規範發表 | Formosa 的書面規範只引用成功準則編號，不改寫 WCAG 文字 | S1；`verify/licences.md` 新風險 7 |
| Mozilla styleguides 的 zh-TW 指南 | `LICENSE.md` 是 CC BY 4.0，`README.md` 第 18 行寫 CC BY-SA 4.0；兩者在同一個 commit 加入；zh-TW 內容寫於加入授權之前 | 視為 BY-SA：只借鑑原則，不複製文字 | C4 |
| l10n.tw 的 HackMD 指南 | 授權連結把 by-nc-sa/3.0 與 by/4.0 兩個網址黏在一起；原文源自 2009 年的簡體文件 | 授權不明，只引用。HackMD 沒有版本，引用要記抓取日期與 sha256 | `verify/style-locale-content.md` §3 |
| WordPress zh-TW 譯文樣式指南與詞彙表 | 指南頁沒有授權聲明；詞彙表 repo 沒有授權 | 只引用 | S2.21；`dossiers/zh-tw-style.md`（round 1） |
| TOCFL 華語八千詞、TBCL 2026 | 版權所有，未見開放授權 | 只能拿來人工確認，不散布。round 1 VERIFIED，round 2 沒有重查 | `dossiers/terminology-data.md` |
| SARIF 2.1.0 規格 | OASIS IPR 政策（RF on RAND），不是 OSI 授權 | 可以實作，不複製規格文字。round 1 的來源記錄註明依據 `LICENSE.md`，但沒有另標查證狀態；round 2 沒有重查（REPORTED） | `sources/agent-ci-integration.json`（round 1） |
| SAP Fiori、Canada.ca、GNOME HIG | UNKNOWN：SAP 回 403、Canada.ca 條款頁抓不到、GNOME 原始碼站回 406。Canada.ca 只允許非商業重製是 REPORTED | 先當作只能引用 | `gaps/g16-principles.md` §2.1、§7 |

### 3.4 不得複製進 repo 的內容

這裡指文字、資料、規則、詞表與字串。第三方程式的使用方式見第 6 節。

| 原因 | 來源（舉例） | 證據 |
|---|---|---|
| share-alike（CC BY-SA 4.0） | de-ai-tone；stop-slop-zh-tw；taiwords 的 `data/`；cn-tw-terms 的 `data/`（GitHub 顯示 MIT，但 `data/LICENSE.md` 是 CC BY-SA 4.0）；英文維基 "Signs of AI writing" 與中文維基〈AI生成文的特徵〉；GitLab 的 `doc/`；OWASP Cheat Sheet | C11；S2.16；S2.18；C12；`gaps/g16-principles.md` §7 |
| 規則或清單取自 BY-SA 來源 | blader/humanizer（MIT，但 26 個 pattern 取自 BY-SA 的維基頁）；zhtw-mcp 的 `src:deaitone` 45 條（上游對應是推斷）與 `src:voiceguard` 10 條（見第 6 節） | C9；C11 |
| GPL／AGPL | 量測語料中的 Mastodon、Nextcloud、Immich、Grafana（AGPL-3.0）；Element（AGPL-3.0-or-later、GPL-3.0-or-later 或商業授權三選一）；Discourse、Jellyfin（GPL-2.0-or-later）；WordPress（GPL-2.0-or-later）。另有 Signal-Desktop（AGPL-3.0）、CKIP 的模型（GPL-3.0）、Wikimedia Codex 的文件（GPL-2.0 repo）、NVDA 的 zh_TW 符號檔（GPL-2.0-or-later 加例外） | C12；X4；S2.7；S2.29 |
| MPL-2.0 | Firefox zh-TW 譯文；Mozilla 術語 TBX。MPL 是檔案層級 copyleft，法律上可以獨立成 MPL 檔案並存，但量測語料一律不入庫，術語也不從這裡匯入 | C12；C13；S2.19 |
| 禁止改作或只限非商業 | 教育部辭典（BY-ND）與標點手冊（BY-NC-ND）的內容；g0v/moedict-data-csld（REPORTED：中華文化總會以 CC BY-NC-ND 4.0 授權給萌典）；CKIP 線上斷詞服務的產出與直接衍生資料（限學術與非營利，不得用於商業產品，不得轉給第三人）；Salesforce SLDS 的圖示（CC BY-ND 4.0） | C2；X1；X4；S2.8；`dossiers/terminology-data.md`（round 1） |
| 自訂或限定用途授權 | Open WebUI 的譯文（品牌條款，不是 OSI 授權）；Polaris；Atlassian | C12；`verify/style-locale-content.md` §10 |
| 沒有授權（保留所有權利） | KoukeNeko/ui-microcopy（UIMC）與 ui-microcopy-eval；localization-tw；tw-chinese-copywriting-skill；cn2tw4programmer；doc_proofread；WordPress zh-TW 詞彙表；cuimao-translator（只有 README 寫 MIT，沒有授權檔）；anthropics/skills 的 `doc-coauthoring` 資料夾；G12 抽樣 33 個 repo 中沒有標示授權的 8 個 | `gaps/g11-competitors.md` §4.1；S2.15；S2.21；C9；S2.1；`gaps/g12-census.md` §5 |
| 第三人權利 | 中華文化總會來源的兩岸對照表：中華語文知識庫「兩岸差異用詞」（[版權聲明](https://www.chinese-linguipedia.org/copyright.html)）、教育部簡編本[附錄 ID=54](https://dict.concised.moe.edu.tw/appendix.jsp?ID=54)、樂詞網「01 兩岸常用詞語對照表」DOCX（629 列），以及收錄它們的下游專案（例如 zh-tw-skills、localization-tw）。國教院的 149 個 OGDL 資料集中，沒有標題含「常用」或「一般名詞」的資料集 | X3；S2.17 |
| 推定衍生自 CKIP 服務的產出 | jieba-zh_TW 與 jieba-tw 相同的 308,431 行詞典（推定；README 要求遵守 CKIP 服務條款） | X4 |
| 申請制資料 | 中華郵政 3+3 郵遞區號：公開授權聲明只允許重製與公開呈現，沒有明文允許改作或再散布；資料要申請帳號才能下載 | `dossiers/locale-typography-a11y.md` §4.1（round 1） |
| 使用條款未知 | E1 held-out 中由 codex 產生的 180 則（176 則原樣、4 則經 Claude 修改） | `experiments/e1-heldout.md` §12；`verify/critic.md` §9 |

### 3.5 Phase 0 工作檔中不能推送的部分

Phase 0 工作筆記裡有一些檔案不能進公開 repo（`verify/critic.md` 第 9 節第 11 點；`gaps/g11-competitors.md` §9；`gaps/g12-census.md` §5；`gaps/g5-lexical-middle.md` §13）：

- 第三方 repo 的 clone，以及下載的網頁、PDF 與詞表。
- 含第三方字串的檔案：量測語料、E2 與 G5 的私有標註檔、G12 的逐筆標註與普查輸出。
- 沒有授權的 UIMC 程式與詞表。
- codex 產生的題目。E1 held-out 的 360 則目前都不入庫，只以 ID 引用（第 5.3 節）。
- G5 的中間層詞表 v1。設計與量測寫在 [experiments/g5-lexical-middle-layer.md](experiments/g5-lexical-middle-layer.md)，詞表本身不入庫。
- G12 個人專案的名稱、commit 與代號對照。公開文件用 P01–P22 代表個人開發者的 repo，只列層別、授權與通道。

Phase 0 的推送（commit a624fa3）照這份清單做，O3 的 Phase 0 部分因此定案（[decisions-needed.md](../planning/decisions-needed.md)）。

## 4. 顯名與聲明義務

| 授權 | 義務 | 適用的來源 | Formosa 的做法 | 證據 |
|---|---|---|---|---|
| OGDL-Taiwan-1.0 | 依附件格式顯名，共三段：提供機關、年份與資料集名稱及版本；一句釋出聲明；條款網址。未依附件顯名，視為自始未取得授權（第 3.2 條）。顯名義務跟著再轉授權的受領人（第 1.2 條）。另有賠償責任條款（第 6.3 條：使用者因故意或過失致機關受損時要賠償），CC BY 4.0 與 MIT 沒有這類條款 | 樂詞網 OGDL CSV；行政院《文書處理手冊》；中華郵政 3 碼區號 | 資料檔另標 `OGDL-Taiwan-1.0`，或依第 4.2 條以 CC BY 4.0 散布，同時保留 OGDL 顯名；不能用 CC0。顯名文字由程式依附件格式產生 | C1；C13；`verify/licences.md` 新風險 10 |
| 樂詞網網站宣告（[`terms.naer.edu.tw/mysite/about/2/`](https://terms.naer.edu.tw/mysite/about/2/)） | 應註明出處。全文沒有提到 OGDL，也沒有 CC BY 4.0 相容條款。另有三項 OGDL 沒有的條件：機關特別聲明的著作與非國教院權利所有的著作要另經同意；不得侵害第三人著作人格權；不得惡意變更，展示資訊與原資料不符時使用者自負民刑事責任 | `terms.naer.edu.tw` 下載頁的 ODS | 不用 ODS 當來源，改用 OGDL CSV | C1；`gaps/g5-lexical-middle.md` §3 |
| CC BY 4.0 | 標示出處並保留聲明；不含專利與商標（第 2(b)(2) 條） | Win32 UX、Writing Style Guide 快照、webguide 規範、libaddressinput 資料；方案 C（已採用）下 Formosa 自己的規範與資料 | 來源清單記錄原作、授權與網址；不暗示原作者背書 | C5；C13 |
| Apache-2.0 | 附授權全文（第 4(a) 條）；修改的檔案加註變更（4(b)）；保留原有著作權聲明（4(c)）；原作品附有 NOTICE 時要一併轉載（4(d)） | Carbon 封存 repo（沒有 NOTICE）；OpenCC（沒有 NOTICE）；Cloudscape 字串（有一行 NOTICE）；AOSP 字串（是否有 NOTICE 未查） | `LICENSES/Apache-2.0.txt`；修改處標示；Cloudscape 的 NOTICE 一併收錄 | C7；X2；C6；`verify/style-locale-content.md` §16 |
| MIT | 著作權與授權聲明要隨所有副本或主要部分 | VS Code 語言包（GitHub API 顯示 NOASSERTION，`LICENSE.md` 是 MIT）、PDIS、第 3.2 節的設計系統 repo、兩份 MIT 詞表 | 保留原著作權行 | C12；S2.30 |
| Unicode-3.0 | 聲明要隨所有副本，或出現在相關文件中；不得以權利人名義宣傳；Unicode 名稱與標誌是商標 | Unihan（F-min R1 與 S2′ 字集的來源）、CLDR 資料 | 在 NOTICE 附 [Unicode 聲明](https://www.unicode.org/license.txt) | C8 |
| W3C Software and Document License 2023 | 附完整 NOTICE 與變更聲明 | clreq | 同左 | S1 |
| CC0 1.0 | 沒有顯名條件；不授予專利（第 4(a) 條） | Common Voice zh-TW 句子；方案 C（已採用）下 Formosa 的原創語料 | 仍在來源清單記錄 commit，以便重現 | C13；S2.20；`dossiers/terminology-data.md` |

其他顯名注意：

- webguide 的規範標示「數位發展部，CC BY 4.0」，不包進 Formosa 的再授權（C3 附記）。
- 以 CC BY 4.0 改寫 Microsoft 文件時，不能用 Microsoft 名義背書（C5）。
- twlint 的 `LICENSE` 是改寫過的 Apache-2.0：第 2 條換成 MIT 式文字，第 9 條改為 Support，已經不是 SPDX 的 `Apache-2.0`。若要引用 twlint 的程式或規則資料，依 `LICENSE` 原文標為自訂授權，不能只寫 `Apache-2.0`（C10）。

## 5. 評估語料與測試資料

### 5.1 量測語料：只做內部影子語料

round 1 的量測語料有 16 個專案、222,493 條 zh-TW 字串。C12 依查到的授權分類，全數計算（不是抽樣）：

| 授權類別 | 條數 | 占比 |
|---|---|---|
| 寬鬆授權（Home Assistant、VS Code、GitLab、Mattermost i18n、Zulip、Gitea） | 147,433 | 66.3% |
| 強 copyleft（AGPL／GPL） | 51,362 | 23.1% |
| MPL-2.0 | 18,280 | 8.2% |
| 自訂授權（Open WebUI） | 5,418 | 2.4% |

用來量誤報的「乾淨層」8 個專案共 53,332 條：

| 授權類別 | 條數 | 占比 |
|---|---|---|
| 寬鬆授權（只有 Zulip） | 3,809 | 7.1% |
| AGPL／GPL | 25,825 | 48.4% |
| MPL-2.0 | 18,280 | 34.3% |
| 自訂授權（Open WebUI） | 5,418 | 10.2% |

- 結論：這些字串不入庫。公開 benchmark 只附腳本與固定 commit，讓使用者在測試時自行下載重現；只公布彙總數字（C12；`verify/licences.md` 新風險 1）。
- C12 修正過的細節（CORRECTED）：
  - Discourse 與 Jellyfin 是 GPL-2.0-or-later，不是單純的 GPL-2.0。
  - Element 是三選一的多重授權。
  - Home Assistant core 根目錄沒有 NOTICE 檔；Zulip 與 Mattermost 有。
- 其他已確認的細節：Grafana 的 `public/locales` 不在它的 Apache-2.0 例外清單內；Mattermost 的 `server/i18n/` 與 `webapp/` 是 Apache-2.0；GitLab 只有 `doc/`、`ee/`、`jh/` 以外是 MIT，`doc/` 是 CC BY-SA 4.0（C12）。
- 是否保留這份內部影子語料做迴歸測試，由擁有者決定（`verify/critic.md` 第 9 節第 12 點）。

### 5.2 可公開的「不應被標記」語料（P5）

`gaps/g5-lexical-middle.md` 第 5.1 節（VERIFIED，2026-12-16）。只算含至少一個漢字的字串：

| 語料 | 授權 | 版本 | 去重字串 | 顯名與注意 |
|---|---|---|---|---|
| VS Code 繁體中文語言包（[`microsoft/vscode-loc`](https://github.com/microsoft/vscode-loc)） | MIT | `8f05b2d`（2026-12-12） | 30,017 | 保留著作權聲明 |
| AOSP zh-rTW：frameworks/base、Settings、Dialer 三個 `strings.xml` | Apache-2.0 | `1cdfff55`、`7c598253`、`544da8ba` | 6,273 | 附授權全文、標示修改。這三個 repo 是否附 NOTICE 檔，Phase 0 沒有查（UNKNOWN） |
| Cloudscape `all.zh-TW.json`（[`cloudscape-design/components`](https://github.com/cloudscape-design/components)） | Apache-2.0 | `4bde4fc8`（2026-12-16） | 336 | 一併收錄 `LICENSE` 與 `NOTICE`（一行版權聲明），標示修改 |
| Common Voice zh-TW 句子（[`common-voice/common-voice`](https://github.com/common-voice/common-voice)，3 個檔） | CC0 1.0（`server/data/LICENSE`；repo 本身是 MPL-2.0） | `534412d` | 18,835 | 見下方說明 |
| PDIS 設計系統的文件與範例頁（[`PDIS/design-system`](https://github.com/PDIS/design-system)） | MIT | `6925f60`（2022-10-25） | 770 | 保留著作權聲明 |
| 合計（合併去重） | | | 55,868 | |

Common Voice 的說明：

- zh-TW 目錄有 6 個檔，檔名中沒有維基百科擷取檔，所以 zh-TW 子集的 BY-SA 風險低於全庫（S2.20）。
- P5 用的是其中 3 個檔（sentence-collector、setences、taipei_city_gov），沒有用 chatlogs、lms、singleword-benchmark（`gaps/g5-lexical-middle.md` §12；`dossiers/terminology-data.md`）。
- `taipei_city_gov.txt` 原始來源的授權沒有查（UNKNOWN，S2.20）。Common Voice 以 CC0 釋出這些句子，但上游來源本身的條款要另外確認（推論）。

公開前要補的事：

- 查 AOSP 三個 repo 的 NOTICE 檔，以及 `taipei_city_gov.txt` 的來源授權。
- 這份語料是否真的「乾淨」不是授權問題，見 [experiments/g5-lexical-middle-layer.md](experiments/g5-lexical-middle-layer.md)。

### 5.3 E1 held-out 與 Phase 0 產生的其他資料

- **E1 held-out（360 則）**：全部為這份資料新寫（`experiments/e1-heldout.md` §12）。
  - Claude 撰寫 180 則。
  - codex 依 Claude 寫的規格產生 180 則：176 則原樣，4 則經 Claude 修改。
- **codex 產出的使用條款沒有查證，狀態 UNKNOWN。** 入庫前要擁有者確認條款，或改由人工重寫（`verify/critic.md` 第 9 節第 3 點）。
- 授權方案已定（方案 C，2026-12-17）。Claude 撰寫的 180 則要不要公開還沒決定；要以 CC0 1.0 公開，先確認 100% 原創（見下方的原創性比對）。D3 選 (c) 之後，公開 E1 題目不再是任何對外品質宣稱的前提。目前兩部分都不放進 repo，只以 ID 引用。
- **原創性比對**（`experiments/e1-heldout.md` §6.4）：撰寫者用程式比對過 round 1 的 probe 集、REQUIREMENTS 的範例與量測語料。
  - 與量測語料（AGPL／GPL）比對，最後有 15/360 則完全相同，全部是 6 個字以內的通用短標籤。
  - 這麼短的標籤是否受著作權保護，屬法律判斷（UNKNOWN）。
  - 方案 C（已採用）要求 CC0 語料 100% 原創。入庫前應做同樣的比對，並決定如何處理這類通用短標籤（推論）。
- **G5 中間層詞表 v1（195 筆）**：詞條由 G5 代理自寫。其中 71 筆的建議詞與樂詞網臺灣欄相同，這些筆加註 OGDL 顯名。Phase 0 不入庫（`gaps/g5-lexical-middle.md` §4）。
- **F-min 與 S2′ 字集**：由 Unihan 18.0.0 計算（R1 1,903 字；S2′ 281 字）。隨 Formosa 散布時附 Unicode-3.0 聲明（C8；`experiments/e2-lexical.md` §5.2）。

### 5.4 新的人工撰寫語料

- Phase 0 的結論是：公開任何品質宣稱之前，要有至少兩位臺灣母語內容設計師撰寫並標註的新 held-out。擁有者在 2026-12-17 選了 D3 的 (c)，不出預算，所以這份語料不在計畫內，也不做對外的品質宣稱；有預算時才重新打開（[decisions-needed.md](../planning/decisions-needed.md)、[roadmap.md](../planning/roadmap.md) 第 11 節）。
- 若日後委託撰寫：方案 C 已採用，這份語料要能以 CC0 1.0 釋出，所以撰寫與標註的委託要事先寫明授權（推論）。
- 不得以任何第三方字串或樂詞網內容為底稿（C13 方案 C 的條件）。專案自己寫、想以 CC0 釋出的語料也一樣。

## 6. 執行期相依套件與規則匯出

**zhtw-mcp**（[`sysprog21/zhtw-mcp`](https://github.com/sysprog21/zhtw-mcp)，MIT，HEAD `1da77a8`）

- 只呼叫使用者自行安裝的版本（PATH 或設定的路徑）。Formosa 不打包、不下載、不 vendoring，所以不涉及再散布，Formosa 的授權不受影響（`experiments/e2-lexical.md` §4.4、§5.2）。
- 若將來要打包或鏡像，要附 zhtw-mcp 的 MIT 聲明與 OpenCC 的 Apache-2.0 聲明。另外，二進位檔內含下列規則：
  - `src:deaitone` 45 條（32 條啟用、13 條停用）。對應到 de-ai-tone（CC BY-SA 4.0）是依標籤名稱與時間推斷的，zhtw-mcp 沒有寫出上游（REPORTED）。E2 比對原文：45 條中 24 條的 `from` 詞、14 條的 `to` 詞出現在 de-ai-tone 原文，兩者都出現的有 8 條。
  - `src:voiceguard` 10 條。上游 voice-guard-zhtw 是 MIT，但它的內容經 speak-human-tw 承接中文維基頁（CC BY-SA 4.0）。
  - 這些是否構成受保護的改作：UNKNOWN（法律問題）。
  - `disabled_tags` 只在執行時停用規則，資料仍在二進位檔內，解決不了散布問題（C9；`experiments/e2-lexical.md` §4.4）。
- 不把 zhtw-mcp 的任何規則複製進 Formosa repo（`experiments/e2-lexical.md` §4.4）。
- 供應鏈：只有滾動更新的 `latest` release，沒有簽章或 attestation，輸出沒有版本資訊。報告要記錄所用二進位檔的 sha256（`experiments/e2-lexical.md` §4.1、§5.2）。

**斷詞資源**

- CKIP 系工具與模型是 GPL-3.0；CKIP 線上服務限學術與非營利，產出與直接衍生資料不得用於商業產品。隨 Formosa 散布的斷詞資源都不能來自 CKIP 系（X4）。
- ICU 的自有部分是 Unicode-3.0，但 `LICENSE` 另列第三方授權，例如中日文斷詞字典涉及 Libtabe 與 IPADIC。打包 ICU 資料要附這些聲明；使用執行環境內建的 `Intl`、`Intl.Segmenter` 不涉及再散布（C8）。
- Formosa 不以斷詞當精確度過濾。ICU 與 jieba 會把真錯誤切開或包進較長的詞而藏起來；相對於「子字串比對加例外清單」，ICU 的淨效果是負的：在 4,862 條含目標詞的真實 zh-TW UI 字串中，它藏起至少 26 個真錯誤；它擋下的 50 個非詞中，31 個例外清單本來就能處理，其餘 19 個在沒有英文原文時本來就不會報（`verify/integration-evaluation.md` D3、D4，CORRECTED）。

**擷取工具**

- tree-sitter-language-pack 2.2.0 在執行期才下載 grammar。發布的套件為 426 個 grammar 都附了 SPDX 授權（MIT 359、Apache-2.0 41、其他 26）。這些值是自動產生的，打包散布前仍要抽查上游授權（`verify/engines-extraction.md` V6）。

**只能當外部程式或借鑑原則的工具**

- LanguageTool（LGPL-2.1）、translate-toolkit 與 translation-finder（GPL-3.0）、WeblateOrg/locale_lint（GPL-3.0-or-later，已封存）。不併入 Formosa 的程式碼（S2.10、S2.11、S2.22）。

**規則匯出**（Vale 規則包、Crowdin Enterprise 自訂 QA、Weblate 自訂檢查、AI QA 的風格指南輸入）

- 匯出檔由 Formosa 的規則資料產生。它算程式碼還是資料還沒決定（第 2.5 節）；若算資料，就帶著規則資料的 CC BY 4.0，下游要顯名（C13 方案 B 的代價）。
- Weblate 是 GPL-3.0（`gaps/g11-competitors.md` §2.1）。依 FSF 的相容性判斷，MIT 與 CC BY 4.0 都與 GPL 相容，所以採用的方案 C 不妨礙提供 Weblate 檢查（推論，依 C13）。

## 7. 名稱與商標

### 7.1 完全同名（C14，CONFIRMED，2026-12-16）

2026-12-16 查核時，完全同名的套件、帳號與網域都未被使用（C14）；發布前重查。VS Code Marketplace 只有 1 個名稱含 formosa 的佈景主題擴充，Open VSX 沒有；網路搜尋 "Formosa UX" 沒有同名產品或公司。

### 7.2 相近名稱

| 名稱 | 做什麼 | 風險 |
|---|---|---|
| [`nagameTW/formosa-humanizer`](https://github.com/nagameTW/formosa-humanizer)（MIT，30 stars，2026-07-24 建立，最後 push 2026-10-22） | 以臺灣用語與中文標點改寫 blader/humanizer | 名稱、語言、用途都重疊，而且正是 Formosa UX 要區隔的 humanizer 類型。它也承接 blader/humanizer 的維基 BY-SA 來源問題 |
| npm `formosa-mcp`（MIT，2026-10-29 建立）與 `@formosa-mcp` scope（約 50 個套件，2026-03） | 臺灣公共資料的 MCP server | Formosa UX 若發布 MCP server，不能取名 `formosa-mcp`，也容易被誤認為同一系列 |
| Hugging Face [`OpenFormosa`](https://huggingface.co/OpenFormosa)（5 個資料集、8 個模型、55 位追蹤者） | 臺灣繁體中文語言資源 | 同一個領域。另有 50 筆以上名稱含 formosa 的資料集 |
| npm `formosa`（React 驗證函式庫，2022 年後沒有更新）、PyPI `formosa`（天文光譜工具） | 其他領域 | 混淆風險低 |

### 7.3 商標

- 商標狀態 UNKNOWN。TIPO 檢索頁只回轉址頁；USPTO 與 WIPO Brand DB 需要 JavaScript；USPTO 後端 API 回 405。所以無法查證「FORMOSA」或「FORMOSA UX」在第 9、42 類是否已有註冊（C14）。
- 網路搜尋顯示 Formosa 是臺灣的舊稱，被多家大型企業用作名稱（REPORTED，沒有查商標登記）。
- 發布任何套件之前，以瀏覽器在 TIPO 檢索「FORMOSA UX」與「FORMOSA」的第 9、42 類，或請專業人士查詢。由擁有者決定（C14；`verify/critic.md` 第 9 節第 10 點）。

### 7.4 命名與背書規則

1. 任何套件都不可命名為 `formosa-mcp` 或 `formosa-humanizer`（C14）。
2. 名稱與規則 ID 不用 "TWLint" 或近似字樣。twlint 的 `TRADEMARK.md` 宣告這個名稱是專案商標：用在產品名稱、商業產品、可能混淆的衍生名稱與網域，都要書面許可；聯絡方式還是沒有填寫的範本文字，實務上無法取得許可（C10）。
3. CC BY 4.0 不授權商標（第 2(b)(2) 條）；Win32 的 `ThirdPartyNotices` 寫明不授予 Microsoft 的名稱與商標；Unicode License 不得以權利人名義宣傳，Unicode 名稱與標誌是商標。改寫或引用時不暗示原作者背書（C5、C8）。
4. MQM：W3C 社群小組 2018 草案的條款要求，修改內容的衍生作品要註明出處，而且不得自稱 MQM；實作可以聲明「使用 MQM」。themqm.org 的內容則是 CC BY 4.0。若改編 MQM 的錯誤分類，Formosa 的分類不用 MQM 當名稱（round 1 VERIFIED，round 2 沒有重查；`dossiers/nlp-context-and-evaluation.md` §5.1）。
5. 書面規範若要防止被改寫後冒稱是同一份規範，用名稱與商標政策處理，不用 ND 授權（C13）。

## 8. 未決事項

### 8.1 需要擁有者決定

這裡只列與授權和名稱有關的決定，順序依協調者整理的擁有者決策清單。完整的選項、建議與各自阻擋的工作見 [decisions-needed.md](../planning/decisions-needed.md)。

1. **授權方案：已決定（2026-12-17）。** 方案 C，ADR 0012 Accepted；`LICENSES/` 與 `REUSE.toml` 已加上（第 2.4、2.5 節）。還沒決定的是：
   - 第 2.5 節仍待決定的邊界檔案有規則 ID 清單、匯出檔、同時出現在規範與語料中的例句。首次加入時決定，記在 ADR 0012。
   - 貢獻者條款：第一輪曾提議 DCO，第二輪的授權查核沒有分析（ADR 0012）。
   - Claude 撰寫的 180 則要不要公開（第 5.3 節）。
2. **codex 產生的 180 則**：確認使用條款後入庫，或改由人工重寫（D5，仍待決）。D3 選 (c) 之後，公開 E1 題目不再是任何對外品質宣稱的前提，優先度降低。
3. **商標檢索**：發布套件之前（D7，仍待決）。
4. **對外聯絡**（D8，仍待決；以後才做，每一項都要事先同意，`verify/critic.md` 第 9 節第 7 點；`experiments/e2-lexical.md` §5.2）：
   - zhtw-mcp 維護者：在 `THIRD-PARTY-NOTICES.md` 補上 de-ai-tone 與 voice-guard-zhtw 的出處。
   - UIMC 作者：授權。
   - 國教院：電子計算機名詞（15416）CSV 與 ODS 的差異。其他三表已由 G5 比對解決（`gaps/g5-lexical-middle.md` §3）。
   - l10n.tw：授權意圖。
   - 教育部：只取詞目是否算修改個別條目。
5. **內部影子語料**：是否保留 AGPL／GPL 語料做迴歸測試（只在測試時下載，不入庫）（D9，仍待決）。

### 8.2 法律判斷（UNKNOWN，本文件無法決定）

- zhtw-mcp 的 `src:deaitone` 規則是否構成 CC BY-SA 作品的受保護改作（`experiments/e2-lexical.md` §8）。
- 《文書處理手冊》附錄〈法律統一用字表〉是否屬第三人著作，或屬著作權法第 9 條不受保護的公文（C3）。
- 〈網站無障礙規範〉等以部令發布的規範，是否屬著作權法第 9 條的「命令或公文」（`dossiers/locale-typography-a11y.md`，round 1）。
- 6 個字以內的通用 UI 標籤是否受著作權保護（第 5.3 節）。
- 只取教育部辭典的詞目、不取釋義，是否算修改個別條目。使用說明寫明「不涉及更改」個別條目內容的調整可不被認定違反（C2）；只取詞目算不算這種調整，說明沒有寫（推論）。

### 8.3 尚未查證

- AOSP 三個 repo 是否附 NOTICE 檔（第 5.2 節）。
- Common Voice `taipei_city_gov.txt` 原始來源的授權（S2.20）。
- Microsoft Terminology TBX（176 MB zip）檔內是否有授權檔：round 2 沒有重新下載（X5，REPORTED）。
- IBM Style 文件（以程式抓取時回 403／401）、SAP、Canada.ca、GNOME HIG 的條款（`verify/style-locale-content.md` §9；`gaps/g16-principles.md` §2.1、§7）。
- 數位發展部《政府數位服務指引》PDF 的授權：沒有找到開放宣告頁（round 1 UNKNOWN，`dossiers/zh-tw-style.md`）。
- 電子計算機名詞的 OGDL CSV 與網站 ODS 哪一份較新，將來是否同步（`gaps/g5-lexical-middle.md` §12）。

## 9. 證據索引

都是 Phase 0 工作筆記（未公開）：

| 主題 | 檔案與節次 |
|---|---|
| 授權查核總表 | `verify/licences.md`：C1–C14、X1–X5、S1、S2.1–S2.30、總結與新風險 |
| 樂詞網 OGDL 版比對（更新 C1）、P5 語料、詞表 v1 的授權依據 | `gaps/g5-lexical-middle.md` §3、§4、§5.1、§11、§12 |
| 內容設計來源的授權分類 | `gaps/g16-principles.md` §0.5、§2.1、§3.4、§7 |
| UIMC 與其他競品的授權、兩份 MIT 詞表 | `gaps/g11-competitors.md` §3.2、§4.1、§9 |
| G12 抽樣 repo 的授權 | `gaps/g12-census.md` §5 |
| zhtw-mcp 的授權、出處與供應鏈 | `experiments/e2-lexical.md` §4、§5 |
| E1 held-out 的來源、原創性與授權 | `experiments/e1-heldout.md` §6、§12 |
| 標點手冊、文書處理手冊、Atlassian、Polaris、PDIS、Win32、Cloudscape、l10n.tw | `verify/style-locale-content.md` §3、§5、§10、§12、§13、§16 |
| tree-sitter-language-pack 的授權資料 | `verify/engines-extraction.md` V6 |
| 未回寫的修正、擁有者決定 | `verify/critic.md` §2.2、§9 |
| round 1 才有、round 2 沒有重查的條目 | `dossiers/locale-typography-a11y.md` §4；`dossiers/terminology-data.md`；`dossiers/zh-tw-style.md`；`sources/agent-ci-integration.json`；`dossiers/nlp-context-and-evaluation.md` §5.1 |

## 相關文件

- [Phase 0 研究報告](phase-0-report.md)
- [來源清單](sources.md)
- [比較矩陣](comparison-matrix.md)
- [風險清單](risks.md)
- [假設清單](assumptions.md)
- [ADR 索引](../adr/README.md)；[ADR 0012 授權](../adr/0012-licensing.md)
- [擁有者的決定與待決事項](../planning/decisions-needed.md)
- 實驗：[E1](experiments/e1-ui-role-rules.md)、[E2](experiments/e2-lexical-backend.md)、[G5](experiments/g5-lexical-middle-layer.md)、[G16](experiments/g16-principles.md)
