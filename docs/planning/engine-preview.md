# 檢查器預覽版（Phase 3 提前的一部分）

- 日期：2026-12-26
- 狀態：預覽版，未發布。可以從 git 安裝來試用，不上 PyPI 或 npm，不建 release 或 tag。
- 程式：[src/formosa_ux/](../../src/formosa_ux/)；測試：[tests/](../../tests/)；CI：[.github/workflows/ci.yml](../../.github/workflows/ci.yml)。
- 規則資料：[data/rules/first-batch.json](../../data/rules/first-batch.json)（8 條）、[data/charsets/](../../data/charsets/)、[data/profiles/formal.json](../../data/profiles/formal.json)，都沒有改。
- 2026-12-26 補記：規則資料加了[語氣規則第一批](tone-rules.md) 4 條，引擎加了 `pattern` 偵測（該文件第 3.2 節）。同日再加[中國用語第一批](china-terms.md) 1 條，`term` 偵測加 `skip_quoted`（該文件第 3.2 節），共 13 條。同日[語氣規則第二批](tone-rules.md)新增 FUX-MKT-003（該文件第 8 節），現在共 14 條。本文件其餘部分描述的是首批 8 條時的狀態。
- 2026-12-27 補記：T3 不再檢查 `console.log`、`console.error` 等呼叫的引數，略過的字面值數目寫在終端機摘要（第 3.2 節）。規則資料升為 0.5.0：FUX-LEX-001 加「什麽」這類「麽」字寫法，FUX-LEX-002 移出「字符」（[開源語料量測](../research/experiments/oss-fp-measurement.md)第 9 節）。範例 297 個，單元測試 55 個。

## 1. 為什麼先做

路線圖要 Phase 2 的閘門過了才進 Phase 3。這次調整順序，理由有兩個：

1. Phase 2 的閘門「字元層在 P5 上 0 誤報」要有能執行規則的引擎才能量。
2. 首批規則的 104 個範例還沒被任何引擎跑過（[首批規則](phase2-first-rules.md)第 8 節）。

所以先做引擎預覽版。P5 量測與詞彙擴充接在後面另開 PR。Phase 2 的閘門還沒過，MVP 也還沒完成：第 5 節列出 [mvp.md](mvp.md) 第 5 節的驗收條件哪些做了、哪些沒做。

## 2. 範圍

| 項目 | 預覽版做的 | 沒做的 |
|---|---|---|
| 規則 | 首批 8 條，三種偵測：`charset`、`term`、`profile`。規則 ID、嚴重度、訊息、修正類別都讀資料檔 | 其他偵測方式、需要情境事實的規則。資料中出現時，載入失敗（結束碼 2），不默默略過 |
| profile | `formal`，或延伸 `formal` 一層的專案 profile。pending 的五個開關不執行 | 其他內附 profile |
| 輸入 | T1：JSON 語系檔（巢狀 key；`_locales/*/messages.json` 只讀 `message`）。直接輸入：JSONL。T3：`.ts` `.tsx` `.js` `.jsx` `.mjs` `.vue` `.astro` `.html` 的字面值與文字節點 | T2、YAML、PO、Android XML、Laravel PHP、`.xcstrings`／`.strings` 等格式 |
| 輸出 | 繁中終端機文字；符合 [report.schema.json](../../schemas/report.schema.json) 的 JSON 報告 | SARIF、GitHub annotation、GitLab Code Quality |
| 其他 | 專案設定檔、行內忽略、`self-test` 指令 | 自動修正、`--changed`、baseline、指紋、skill、MCP |

## 3. 設計上的取捨

Schema v0 與 ADR 沒有定的地方，選最小的做法，理由如下。

### 3.1 規則怎麼跑

- 載入時先用 `tools/validate_schemas.py` 的 Validator 驗證規則資料與 profile，再做 Schema 表達不了的檢查（[Schema v0](schemas-v0.md) 第 12 節）：規則 ID 不重複；`first_check_only` 的 ID 存在、不跨組、嚴重度不遞增；字集檔的 `count` 與 `chars_sha256` 和內容相符；`detection.params` 是引擎認得的格式。任何一項不符就以結束碼 2 結束。驗證程式不另寫一份：安裝檔把同一個檔案包進去。
- 角色：規則讀角色時，角色未知或來源低於 `min_role_source`，依 `when_role_unknown` 處理（`skip`、降為 info、照跑）。`user_content` 與 `code` 這兩個宣告的角色永不檢查。由 key 或啟發式得到的角色，發現最高 warning（ADR 0006 第 2 點）。
- `first_check_only` 依 ADR 0013：在角色與 profile 判斷之後、以一個字串為範圍抑制。
- 修正類別依擁有者 2026-12-17 對字集的決定（[字元層字集](charsets-unihan.md)第 6 節）：R1 只有唯一對應字而且它在 Big5 內時才是 `safe_autofix`；唯一對應字不在 Big5（70 字）或有兩個以上對應字時是 `suggest`。部首只標記，不給替換字。T3 一律 `do_not_modify`，最高 warning（Schema v0 第 3.3 節）。預覽版不寫檔，修正類別只寫在報告裡。
- 範例怎麼算（`self-test`）：範例沒有寫的開關當成 pending。依據是 FUX-PROF-001 邊界範例的說明「沒有設定 address 時，規則不執行」。範例寫了角色而沒寫 `role_source` 時當成 `declared`（Schema v0 第 4.5 節）。一個範例要同時符合兩種跑法：所有規則一起跑（含 `first_check_only`），以及那條規則單獨跑。

### 3.2 擷取

- 目錄中的 JSON 檔，只有路徑中有 `zh-TW`、`zh_TW`、`zh-Hant` 這類片段時才當語系檔。其他名稱的語系檔要在指令中直接寫出檔名。
- 目錄中路徑像 zh-TW 語系檔、但格式不支援的檔案（例如 `zh-TW.yml`）是錯誤，結束碼 2。專案確定不需要檢查時，把它加進 `exclude`。指令中直接寫出的不支援檔案也是錯誤。
- 其他含中文、但不在支援格式內的檔案（例如 `.md`、`.svelte`），終端機的摘要會列出數目與副檔名，不影響結束碼。
- T3 是詞法層級的啟發式，不是 parser。字串與 template literal 要含漢字才算候選；`${…}` 在字串中換成一個 U+FFFC，位置涵蓋整段運算式，運算式內的字串另外取出。JSX 與 HTML 的文字節點也取出。註解、regex literal、`<style>` 略過。物件 key 與變數名稱用漢字時，盡量不當成文字。
- 2026-12-27 起，`console.log`、`info`、`warn`、`error`、`debug`、`trace`、`dir`、`dirxml`、`table`、`group`、`groupCollapsed`、`assert`、`count`、`timeLog` 的引數不檢查。這些是寫給工程師看的紀錄訊息，不是介面文字（需求文件 §九 要求分開 log 與使用者可見文字）。引數照一般程式碼斷詞，所以跨行、樣板字串、巢狀括號、字串中的括號都會找到正確的右括號；同一行在呼叫之外的字串照常檢查。`window.console.log(…)` 與 `console.log?.(…)` 也算；`myconsole.log(…)` 不算。找不到右括號時，整段照一般程式碼檢查，避免一個壞掉的呼叫藏住檔案其餘部分。略過的字面值只計數，終端機摘要列出數目。`alert`、`confirm`、`toast`、`throw new Error(…)` 這類可能顯示給使用者的呼叫，照常檢查。
- 預設排除（ADR 0007 第 4 點、AC-15）：測試與 fixture 路徑（`test`、`tests`、`__tests__`、`__mocks__`、`__fixtures__`、`fixture(s)`、`e2e`、`cypress`、`playwright`、`*.test.*`、`*.spec.*`），相依套件與建置輸出（`node_modules`、`vendor`、`dist`、`build`、`out`、`.next` 等），以及 `*.min.js`、`*.d.ts`。`scripts/`、`tools/`、seed 與 migration 不排除。指令中直接寫出的檔案一律檢查。
- 不跟隨符號連結。單檔上限 16 MiB。檔案要是 UTF-8；不是時是錯誤，不當成通過。

### 3.3 專案設定檔

Schema v0 沒有定專案設定（第 1 節）。預覽版用根目錄的 `.formosa-ux.json`，嚴格 JSON，不認得的欄位直接是錯誤，免得拼錯就默默關掉檢查。

```json
{
  "profile": "formal",
  "fail_on": "error",
  "exclude": ["src/legacy/**"],
  "default_excludes": true,
  "disable_rules": ["FUX-PROF-002"],
  "ignore": [
    {"path": "src/locales/zh-TW.json", "key": "legal.terms", "rules": ["FUX-PROF-001"], "reason": "合約原文"}
  ]
}
```

- `profile`：內附的 id，或專案 profile 檔的路徑（相對於設定檔）。專案 profile 只能延伸 `formal`，只覆寫已決定的開關（Schema v0 第 5.4 節）。
- `ignore` 要寫 `path`，加 `key` 或 `line`，再列 `rules`；不接受「全部忽略」。
- 原始碼中的行內忽略：註解寫 `formosa-ux-ignore-line FUX-XXX-000 -- 理由`，或 `formosa-ux-ignore-next-line …`。沒有規則 ID 的忽略標記是錯誤（ADR 0003 第 4 點要求寫 rule ID）。
- 被忽略的發現不放進 JSON 報告，報告格式不變；終端機摘要寫出略過幾筆（Schema v0 第 3.4 節）。
- 命令列的 `--profile`、`--fail-on`、`--exclude`、`--no-default-excludes`、`--disable-rule` 優先於設定檔。

### 3.4 報告與結束碼

- 結束碼 0：沒有發現達到 `--fail-on`（預設 error）；1：至少一筆；2：設定、輸入或規則資料錯誤。有任何錯誤時一律是 2，即使其他檔案的檢查結果照常列出。
- 規則資料或 profile 載不進來時，報告仍符合 Schema：`ruleData.version` 寫 `0.0.0`、`sha256` 是空字串的雜湊，profile 的開關都寫 pending。這時報告只用來看錯誤。
- 報告不放被掃描的字串。終端機輸出會引用命中的那一小段，截斷並跳脫。每一行都以固定的文字開頭（「錯誤」「摘要：」等），被掃描的值不會出現在行首，所以不會被當成 `::error::` 這類 workflow command。控制字元、U+2028、U+2029 與雙向控制字元都改寫成可見的 `\uXXXX`。
- `fingerprint` 寫 null（計算方式還沒定，mvp.md 第 6.8 節）。
- 報告與終端機輸出沒有時間、主機名稱或絕對路徑。路徑相對於 `--root`（預設是目前目錄），根目錄外的路徑是錯誤。

### 3.5 安裝

- `pyproject.toml` 沒有執行期相依（ADR 0004）。建置後端用 hatchling：它只在安裝時建置 wheel，不在執行期載入。規則資料、四份 Schema 與驗證程式由 `force-include` 包進 wheel，repo 中只有一份。
- 套件名稱與指令名稱暫用 `formosa-ux`。這不是發布；正式名稱跟商標檢查（D7）一起決定。

## 4. 驗證（2026-12-26）

- 104 個範例：`formosa-ux self-test`，104/104 符合；各條規則單獨跑也是 104/104。
- 單元測試 39 個，涵蓋確定性（兩次輸出逐位元組相同）、不開網路連線、壞的規則資料與輸入（結束碼 2）、角色不明、T3 不出 error、BMP 以外字元與 `\uXXXX` 跳脫的欄位、CRLF／CR／BOM／U+2028、控制字元與 `::error` 字樣的跳脫、註解與排除路徑、設定檔與行內忽略。
- 在 `python:3.11-slim` 與 `python:3.12-slim` 容器內以 `--network none` 跑過全部測試；本機是 Python 3.14。
- 從乾淨目錄用 `uvx --from git+…@分支` 與 `pipx run --spec git+…@分支` 實際安裝並執行過。
- `python3 -I tools/validate_schemas.py`（87 個檔案、0 個失敗）與 `--self-test` 通過；`reuse lint` 通過。
- 在擁有者的兩個未公開專案上試跑過，結果只回報給擁有者，不寫進本 repo。

## 5. 對照 mvp.md 第 5 節

| ID | 預覽版 |
|---|---|
| AC-01 確定性 | 有測試 |
| AC-02 離線 | 有測試；CI 另在無網路容器內跑 |
| AC-03 Schema | 規則資料與 profile 載入時驗證；測試驗證報告 |
| AC-04 結束碼 | 有測試 |
| AC-05 字元層在 P5 上 0 誤報 | 2026-12-26 量過：重建的 P5 上 0 誤報（[開源語料量測](../research/experiments/oss-fp-measurement.md)第 4.1 節） |
| AC-06 詞彙層不出 error | 規則資料符合（FUX-LEX-001 是 warning） |
| AC-07 key 角色不出 error | 有測試 |
| AC-08 缺資訊規則 | 不適用：預覽版不執行需要事實的規則 |
| AC-09 每條至少 5 正 5 反 | 有測試 |
| AC-10、AC-11 自動修正 | 不適用：預覽版不寫檔 |
| AC-12 `--changed` 與字串消失 | 沒做 |
| AC-13 位置 | 有測試 |
| AC-14 不可信字串 | 有測試 |
| AC-15 排除 | 預設排除與設定有測試；`scripts/` 等路徑的低信心標記沒做（報告沒有這個欄位） |
| AC-16 效能 | 沒有正式量測 |
| AC-17 授權 | `reuse lint` 通過，CI 也跑 |

## 6. 資料問題（沒有改資料）

- FUX-CHAR-002 的第 1 個範例（「这」）的說明寫「同一個字也在 R1 內；依 first_check_only，實際只輸出 FUX-CHAR-001 的發現」。「这」只在 S2′，不在 R1，所以實際輸出的是 FUX-CHAR-002 的發現。範例的 `expect` 與 `severity` 仍然對，只有說明不對。建議改說明，或換一個同時在兩個字集中的字（依定義兩個字集不重疊，所以後者做不到）。
- `detection.params` 的格式仍是暫定（首批規則第 8 節）。引擎目前認得的參數就是資料中有的那些；認不得的參數一律是載入錯誤。

## 7. 已知限制

- 只有 8 條規則：字元層 3 條、詞彙層 1 條（12 個詞）、profile 4 條（稱謂、「請」、冒號）。抓不到語氣、公文腔、行銷、用詞、冒號以外的標點寬度、中英空格、缺少資訊。沒有發現不代表沒有問題。
- 「請」與標籤冒號兩條規則只在角色已宣告時執行，而目前只有 JSONL 能宣告角色。語系檔與原始碼中的字串，這兩條都不會跑。
- T3 是啟發式：可能把非 UI 的字串（log、錯誤代碼說明、資料）當成候選，也可能漏掉寫法特殊的文字。所以只回報，最高 warning。`console.*` 的引數已略過（第 3.2 節），其他紀錄工具（例如 `logger.info`、`debug(…)`）的引數仍會被檢查。
- `console.*` 略過的數目只在終端機摘要，JSON 報告沒有這個欄位；要加，得改報告 Schema。
- 稱謂規則以單字比對：「你們」會被標記，建議的「您」需要人改寫成合適的說法。
- 被忽略的發現不在 JSON 報告裡；要稽核忽略標記，目前只能看終端機摘要的數字與原始碼。
- 沒有量測。字元層的 error 依據仍是 ADR 0005 的 Phase 0 數字，分母小。

## 8. 請擁有者決定

擁有者 2026-12-26 決定：3 題都照建議。記錄在[待決事項](decisions-needed.md)第 13 節。

| # | 問題 | 建議 |
|---|---|---|
| 1 | 建置後端 hatchling 是第三方套件。ADR 0004 寫的是參考引擎只用標準函式庫；建置工具算不算在內 | 不算：它只在安裝時用，執行期沒有相依。記在本文件，不另寫 ADR |
| 2 | T3 的發現最高到 warning（Schema v0 第 13 節第 6 項，「Phase 3 之前」決定） | 照 Schema v0：預覽版已這樣做，Schema 也這樣檢查 |
| 3 | 目錄中遇到不支援格式的 zh-TW 語系檔時，整次檢查是結束碼 2 | 維持：不讓未檢查的語系檔看起來像通過；不需要時用 `exclude` 排除 |
