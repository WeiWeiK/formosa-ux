# Schema v0：報告、規則資料、profile 與情境事實

- 版本：Schema 0.2.0（0.1.0 於 2026-12-17 撰寫；0.2.0 加入規則資料的 `first_check_only`，見 [ADR 0013](../adr/0013-first-check-only-and-rule-suppression.md)）。
- 狀態：提案。擁有者已確認四份 JSON Schema 檔採 MIT（第 11 節）。
- 依據：ADR 0002–0012（對照見第 6.1 節）；[mvp.md](mvp.md) 第 5 節的驗收條件與第 6 節的資料模型草圖；[roadmap.md](roadmap.md) 第 4 節第 7 項；[decisions-needed.md](decisions-needed.md) 的 D1–D4。
- 相關文件：[內部評估計畫](internal-eval-plan.md)、[開源治理](governance.md)、[編譯核心的閘門](compiled-core-gate.md)、[ADR 索引](../adr/README.md)。

> 引用說明：`verify/…`、`dossiers/…`、`clones/…` 是 Phase 0 工作筆記（未公開），不在本 repo。「Phase 1 工作筆記（未公開）」後面接的是 Phase 1 工作筆記內的路徑。CF1 的標籤來自單一模型家族，結果只供內部參考。範例檔中的規則（`FUX-DEMO-*`）、量測紀錄、雜湊與工具名稱都是示意：數字是虛構的，不是量測結果，也不是品質宣稱（D3）。

## 1. 用途

- 定出四份與實作語言無關的契約（ADR 0002 第 1 點、ADR 0004）：
  - 報告：CLI 輸出的 JSON 報告（ADR 0009 第 1 點）。
  - 規則資料：規則的正本（ADR 0002）。
  - profile：風格 profile 與它的開關（ADR 0010）。
  - 情境事實：專案的宣告與掃描器的建議（ADR 0006，第 14 節）。規則的 `needs_facts` 與報告的 `facts` 只規定事實名稱的格式。
- 附上出廠預設 profile `formal` 的資料檔，只寫擁有者已決定的三個開關（D2）。
- 附上只用 Python 標準函式庫的驗證工具（ADR 0004），以及合格與不合格的範例。範例也是 schema 的測試。
- 不在 v0 的內容：
  - 用語（mvp.md 第 6.3 節）與字集（第 6.2 節）的資料格式，以及 `detection.params` 各類型的參數：Phase 2 寫規則資料時定。
  - 擷取出的字串（第 6.6 節）、baseline（第 6.8 節）、專案設定（覆寫用語、嚴重度、例外與掃描範圍）。
  - CI 原生格式（GitHub annotation、GitLab Code Quality、SARIF 2.1.0）：照 ADR 0009 的順序，mvp.md 提議放在 Phase 4（O2）。

## 2. 檔案

| 檔案 | 內容 | 授權 |
|---|---|---|
| [schemas/report.schema.json](../../schemas/report.schema.json) | 報告 | MIT |
| [schemas/rules.schema.json](../../schemas/rules.schema.json) | 規則資料 | MIT |
| [schemas/profile.schema.json](../../schemas/profile.schema.json) | profile | MIT |
| [schemas/context-facts.schema.json](../../schemas/context-facts.schema.json) | 情境事實宣告（第 14 節，2026-12-17 加入） | MIT |
| `schemas/examples/report/` | 合格範例 4 個、不合格範例 16 個、`expected-failures.json` | CC BY 4.0 |
| `schemas/examples/rules/` | 合格範例 5 個、不合格範例 26 個、`expected-failures.json` | CC BY 4.0 |
| `schemas/examples/profile/` | 合格範例 2 個、不合格範例 7 個、`expected-failures.json` | CC BY 4.0 |
| `schemas/examples/context-facts/` | 合格範例 2 個、不合格範例 14 個、`expected-failures.json` | CC BY 4.0 |
| [data/profiles/formal.json](../../data/profiles/formal.json) | 出廠預設 profile `formal` | CC BY 4.0 |
| [tools/validate_schemas.py](../../tools/validate_schemas.py) | 驗證工具 | MIT |
| [LICENSES/MIT.txt](../../LICENSES/MIT.txt) | MIT 授權全文，與根目錄的 `LICENSE` 相同 | — |

- 每個不合格範例只違反一個條件。`expected-failures.json` 寫明理由，以及驗證工具該回報的關鍵字（keyword）與位置（instancePath）。
- 合格的報告範例 `blocking-findings.json` 有六筆發現：字元層、冒號開關、缺少資訊層的兩種情形（事實已宣告、事實沒有宣告）、T3 字面值，以及 T3 字面值上事實沒有宣告的缺少資訊發現（`do_not_modify`，第 6.2 節）。
- 長度上限都以 Unicode code point 計。

## 3. 報告

### 3.1 頂層欄位

| 欄位 | 內容 |
|---|---|
| `schemaVersion` | 固定為 `0.2.0`（第 9 節）。 |
| `tool` | `name` 與 `version`。`version` 用 SemVer。 |
| `ruleData` | 規則資料的 `version` 與檔案的 `sha256`，讓結果追溯到規則資料。 |
| `profile` | 這次實際使用的 profile：`id`、`extends`，以及 8 個開關合併後的 `status` 與 `value`。pending 的開關，`value` 是 null，依它的規則不執行。 |
| `columnKind` | 固定為 `unicodeCodePoints`（第 7 節）。 |
| `input` | 讀取並檢查的檔案數；T1、T2、T3 與直接輸入（JSONL）的字串數；依排除規則略過的檔案數與字串數（mvp.md 第 6.7 節）。 |
| `findings` | 全部發現，含 info（第 3.2 節）。 |
| `stats` | 發現總數，以及依嚴重度、層、修正類別的計數。 |
| `exit` | 結束狀態（第 3.4 節）。 |

報告沒有時間戳記、執行時間、主機名稱或絕對路徑。同一輸入、同一規則版本、同一 profile，報告要逐位元組相同（AC-01）。

### 3.2 發現（finding）

20 個欄位都必填。沒有值時寫 null，不省略，也不用 `oneOf`（round 1 的提案，`dossiers/agent-ci-integration.md` §17；mvp.md 第 6.7 節）。

| 欄位 | 值 | 內容 |
|---|---|---|
| `ruleId` | 字串 | 格式見第 6.3 節。 |
| `severity` | `error`、`warning`、`info` | 這筆發現實際的嚴重度，可以比規則的 `severity` 低。 |
| `layer` | `character`、`lexical`、`role`、`missing_info`、`profile` | 規則所在的層。 |
| `path` | 字串或 null | 相對於 repo 根目錄、以 `/` 分隔的路徑；直接輸入而沒有檔名時為 null。 |
| `line`、`column`、`endLine`、`endColumn` | 正整數或 null | 見第 7 節。四個同時為 null 表示沒有位置。 |
| `key` | 字串或 null | 語系 key，或 JSONL 項的 id。 |
| `locale` | 字串或 null | 語系標籤，例如 `zh-TW`。 |
| `tier` | `T1`、`T2`、`T3` 或 null | 擷取層級（ADR 0007）；直接輸入時為 null。 |
| `message` | 字串 | zh-TW 訊息，來自規則資料，不嵌入被掃描的文字。 |
| `suggestion` | 字串或 null | 局部替換的建議文字。不做整句改寫（ADR 0008 第 3 點）。 |
| `fixClass` | 五類之一 | 見第 6.2 節。 |
| `needsHumanReview` | 布林 | 處理前是否要有人看過。 |
| `fingerprint` | 字串或 null | baseline 比對用。計算方式還沒決定（mvp.md 第 6.8 節），先允許 null。 |
| `role` | 字串或 null | 觸發時用的 UI 角色；規則不讀角色時為 null。角色清單之後再定，這裡只規定格式。 |
| `roleSource` | `declared`、`framework`、`key`、`heuristic` 或 null | 角色來源等級（ADR 0006 第 1 點）。 |
| `profileSwitch` | `{switch, value}` 或 null | profile 層的發現所依據的開關與值；其他層為 null。`value` 限該開關的值（第 5.2 節）。 |
| `facts` | 物件或 null | 發現所依據的情境事實，事實名稱對值。值為 null 表示沒有宣告。v0 只回顯字串、數字與布林；結構化的事實（例如 mvp.md 第 6.5 節的 `on_screen`、`glossary`）不放進來，因為它們可能很長，也可能含被掃描的文字（例如同畫面的其他文字）。第 14.3 節的事實表尚未納入這類結構化欄位。 |

### 3.3 發現的不變條件

JSON Schema 用 `if`／`then` 檢查下列條件。

| 條件 | 依據 | 不合格範例 |
|---|---|---|
| `error` 的 `roleSource` 只能是 `declared`、`framework` 或 null；`role` 層的 `error`，`roleSource` 也不能是 null | ADR 0006 第 2 點；AC-07 | `error-from-key-role.json` |
| `safe_autofix` 只限 `character` 與 `profile` 層，profile 層只限 `colon` 與 `cjk_latin_space` 兩個排版開關；`needsHumanReview` 為 false，而且要有 `suggestion` | ADR 0008 第 2 點 | `safe-autofix-on-role-layer.json` |
| `semantic_review`、`human_confirm`、`do_not_modify` 的 `needsHumanReview` 為 true | ADR 0008 第 2 點 | — |
| `suggest` 而 `suggestion` 為 null 時，`needsHumanReview` 為 true：沒有替換文字，要由人改寫 | ADR 0008 第 3 點 | — |
| `profile` 層一定有 `profileSwitch`，其他層一定是 null | ADR 0010 | `profile-finding-without-switch.json` |
| `missing_info` 層一定有 `facts`（至少一個事實），修正類別只能是 `human_confirm` 或 `do_not_modify` | ADR 0006 第 3 點；ADR 0008 第 2 點 | `missing-info-without-facts.json` |
| `missing_info` 層的 `facts` 中有值為 null（需要的事實沒有宣告）時，只能是 `info`；修正類別照上一列，T3 時照下一列是 `do_not_modify` | ADR 0006 第 3 點 | `unverified-claim-above-info.json` |
| `T3` 的發現是 `do_not_modify`，最高到 `warning` | ADR 0007 第 3 點；ADR 0008 第 2 點 | `t3-finding-with-suggest.json`、`t3-finding-as-error.json` |
| `role` 與 `roleSource` 同時為 null，或同時有值 | ADR 0006 第 1 點 | — |
| 四個位置欄位同時為 null，或同時是整數 | AC-13 | — |

其他不合格範例檢查格式：規則 ID（`rule-id-without-prefix.json`）、必填欄位（`missing-fingerprint.json`）、位置單位（`utf16-column-kind.json`）、pending 開關不能有值（`pending-switch-with-value.json`）、開關的值要在該開關的列舉內（`switch-value-outside-enum.json`；發現的 `profileSwitch.value` 也一樣），以及第 8 節的兩個例子。

### 3.4 結束狀態（AC-04）

| `code` | `status` | 意思 | `errors` |
|---|---|---|---|
| 0 | `no_blocking_findings` | 沒有發現達到 `failOn` | 空陣列 |
| 1 | `blocking_findings` | 至少一筆發現達到 `failOn` | 空陣列 |
| 2 | `run_error` | 設定、輸入或規則資料載入錯誤 | 1 到 50 筆 |

- `failOn` 是阻擋的門檻，預設 `error`。schema 檢查 `status` 與 `findings` 相符。例如 `failOn` 為 `warning`、`status` 為 `no_blocking_findings` 時，`findings` 只能有 info（`pass-with-blocking-finding.json`）。`code` 與 `status` 一一對應（`exit-code-status-mismatch.json`）。
- 規則載入失敗絕不當成通過，一律是 2（AC-04）。`run_error` 時 `findings` 可能不完整，讀取報告的程式一律當失敗處理。
- baseline 與行內抑制還不在 v0。加入時，被抑制的發現不算阻擋級，上面的對應規則要一起改。

## 4. 規則資料

### 4.1 頂層欄位

`schema_version`（固定 `0.2.0`）、`rule_data_version`（SemVer）、`rules`（至少一條），以及選填的 `first_check_only`（第 4.7 節）。規則 ID 不得重複；JSON Schema 查不出重複，由載入規則的程式檢查（第 12 節）。

### 4.2 規則的欄位

必填 18 個，選填 4 個。欄位沿用 mvp.md 第 6.1 節的草圖，差異見第 6.4 節。

| 欄位 | 必填 | 內容 |
|---|---|---|
| `id` | 是 | 格式見第 6.3 節。 |
| `title` | 是 | 規則名稱，最多 80 字。 |
| `description`、`rationale` | 是 | 描述與設計理由，原創，各最多 2,000 字。只有一兩個組織贊成的規則，在 `rationale` 如實寫出（ADR 0002 第 7 點）。 |
| `message` | 是 | 發現的訊息，最多 500 字，不嵌入被掃描的文字。寫「非臺灣用語」這類說法，不寫「簡體用語」（mvp.md 第 6.7 節）。 |
| `layer` | 是 | 五層之一。 |
| `category` | 是 | 分類用的規則族，snake_case，例如 `tone`、`confirmation`、`typography`。不列舉。 |
| `severity` | 是 | 這條規則最高的嚴重度。 |
| `roles` | 是 | 適用的 UI 角色或角色群組；null 表示規則不讀角色。 |
| `when_role_unknown` | 是 | 角色未知，或來源低於 `min_role_source` 時：`skip`、`downgrade`（降為 info）或 `run`。`roles` 為 null 時也為 null（ADR 0006 第 4 點）。 |
| `min_role_source` | 是 | 觸發所需的最低角色來源等級；`roles` 為 null 時也為 null（ADR 0006 第 2 點）。 |
| `detection` | 是 | `type` 加 `params`。`type` 是 `charset`、`term`、`pattern`、`residue`、`require`、`context_residue`、`glossary`、`profile` 之一；`params` 的格式在 Phase 2 依類型定。 |
| `needs_facts` | 是 | 執行前必須已宣告的事實名稱，可以是空陣列。 |
| `when_facts_missing` | 否 | 有事實沒有宣告時：`skip`（省略時的預設）或 `report_unverified`（第 4.4 節）。 |
| `exceptions` | 是 | 例外與不適用情境，各有 `description`，可加 `params`。 |
| `examples` | 是 | 見第 4.5 節。 |
| `sources` | 是 | 至少一個。`id` 對應 [sources.json](../research/sources.json)；`locator` 寫章節或頁碼，不複製來源文字。來源的授權類別記在 sources.json 的 `licence_class`（ADR 0002 第 6 點）。 |
| `fix_class` | 是 | 這條規則的發現最寬鬆的修正類別（第 6.2 節）。 |
| `profile` | 否 | 只用於 profile 層：開關，以及開關每個值下的行為與出處（第 5.2 節）。 |
| `since` | 是 | 加入這條規則的規則資料版本。 |
| `deprecated` | 否 | 廢止的版本、理由與取代的規則。ID 保留，不重複使用（ADR 0002 第 3 點）。 |
| `evidence` | 否 | 量測紀錄（第 4.3 節）。字元層以外的 error 一定要有。 |

### 4.3 量測紀錄（evidence）

欄位是[內部評估計畫](internal-eval-plan.md)第 10 節列的那些。`opportunity_unit` 與 `undecidable` 選填；`undecidable` 是評估計畫第 7 節 (a) 的 UN = 0 要用到的。寫了其他任何欄位，就要寫齊其餘全部欄位。沒有量測時省略，或寫 null 或 `{}`。

| 欄位 | 內容 |
|---|---|
| `corpus_id`、`corpus_sha256` | 語料的 id 與 SHA-256。 |
| `opportunities` | 正確用法的機會數（評估計畫第 2.5 節）。 |
| `opportunity_unit` | 選填。機會的單位；省略時用評估計畫第 2.5 節各層的預設單位。 |
| `false_positives` | 誤報數。 |
| `undecidable` | 選填。規則可能觸發的單位中，標為無法判斷（UN）的數目。這些單位不算進 `opportunities`（評估計畫第 2.5 節）。字元層以外的 error 一定要寫，而且是 0。 |
| `positives`、`true_positives` | 規則標記的總數，以及其中成立的數目；沒有量時為 null。 |
| `ci_method` | 固定 `clopper_pearson`。 |
| `ci95` | `false_positives`／`opportunities` 的雙尾 95% 區間 `[下界, 上界]`。 |
| `label_source` | 標註模型的家族（沒有用模型時為 null）、獨立標註者人數、有沒有母語人工標註。 |
| `in_sample` | 樣本內或污染時為 true（評估計畫第 2.1 節）。 |
| `measured_on` | 量測日期。 |
| `plan_sha256` | 量測依據的評估計畫（凍結版）的 SHA-256。不受該計畫管轄的量測（例如 Phase 0 的數字）為 null。 |

- ADR 0011 第 10 點要的其他資訊（標註者身分、語料的授權類別與 commit、規則版本、用到模型時的模型 ID 與提示雜湊）寫在研究文件與 prereg，由 `corpus_id` 對到（評估計畫第 10 節）。
- 字元層不數機會（評估計畫第 2.5 節）。要記錄曝險時，`opportunities` 記掃描的字串數，並在 `opportunity_unit` 寫明。
- 單尾上界由 `false_positives` 與 `opportunities` 重算，不另外存（評估計畫第 10 節）。
- 範例 `lexical-error-at-threshold.json` 的紀錄是虛構的：299 個機會、0 個誤報、0 個 UN 單位，`ci95` 照 Clopper–Pearson 算成 `[0.0, 0.0123]`。不合格範例 `error-with-false-positive.json` 的 1/400 算成 `[0.000063, 0.01385]`，`error-below-299-opportunities.json` 的 0/120 算成 `[0.0, 0.0303]`。

### 4.4 規則的不變條件

| 條件 | 依據 | 不合格範例 |
|---|---|---|
| `layer` 是 `lexical`、`role`、`missing_info` 或 `profile` 的 `error` 規則，要有 `evidence`：`opportunities` ≥ 299、`false_positives` 為 0、`undecidable` 為 0、`in_sample` 為 false、`plan_sha256` 有值 | ADR 0005 第 1、4 點；ADR 0011 第 3 點；評估計畫第 7 節 (a) | `error-without-evidence.json`、`error-below-299-opportunities.json`、`error-with-false-positive.json`、`error-with-undecidable-units.json`、`error-with-in-sample-evidence.json`、`error-without-plan-hash.json` |
| 讀角色的 `error` 規則：`min_role_source` 只能是 `declared` 或 `framework`，`when_role_unknown` 只能是 `skip` 或 `downgrade` | ADR 0006 第 2 點 | `error-accepts-key-role.json`、`error-runs-on-unknown-role.json` |
| `roles` 為 null 時，`when_role_unknown` 與 `min_role_source` 也是 null；`role` 層的規則一定有 `roles` | ADR 0006 | `role-layer-without-roles.json` |
| `safe_autofix` 只限 `character` 與 `profile` 層，profile 層只限 `colon` 與 `cjk_latin_space` | ADR 0008 第 2 點 | `safe-autofix-on-role-layer.json`、`safe-autofix-on-please-switch.json`、`safe-autofix-on-lexical-layer.json` |
| `missing_info` 層的規則至少需要一個事實，`fix_class` 是 `human_confirm` | ADR 0006 第 3 點；ADR 0008 第 2 點 | `missing-info-without-facts.json`、`missing-info-with-suggest.json` |
| 寫了 `when_facts_missing` 就要有 `needs_facts`；`report_unverified` 只用於 `missing_info` 層 | ADR 0006 第 3 點 | `unverified-outside-missing-info.json` |
| `profile` 層的規則一定有 `profile`，而且 `detection.type` 是 `profile`；其他層兩者都不能用。`profile.values` 的值要在該開關的列舉內 | ADR 0010 第 1 點 | `profile-value-outside-enum.json`、`address-without-omit-value.json` |
| `positive` 範例的 `expect` 是 `flag`，`negative` 是 `pass`；至少一個 `flag`、一個 `pass`；寫了預期的 `severity`，`expect` 就是 `flag` | ADR 0002 第 4 點 | `positive-example-expects-pass.json`、`no-pass-example.json`、`pass-example-with-severity.json` |

另外兩個不合格範例檢查格式：規則 ID 用小寫（`rule-id-lowercase.json`），以及 mvp.md 草案的 `autofix` 欄位（`draft-autofix-field.json`，未定義的欄位一律不合格）。

**error 的門檻。** 299 是單尾 95% Clopper–Pearson 上界 ≤ 1% 的最小機會數：ln(0.05)/ln(0.99) = 298.07（ADR 0005 第 4 點；AC-06）。ADR 0005 寫的是詞彙層；v0 對字元層以外的每一層都用同一個門檻，與評估計畫第 7 節 (a) 相同。其他條件：

- 規則可能觸發的單位中沒有標為無法判斷的（UN = 0；評估計畫第 7 節 (a)）。schema 檢查 `undecidable` 為 0。
- 樣本內與污染的數字不當估計，量測前要依凍結的計畫登錄（ADR 0011 第 3 點）。schema 檢查 `in_sample` 為 false、`plan_sha256` 有值。
- 機會來自可散布的臺灣文字，內部影子語料上的機會不算（ADR 0005 第 4 點；評估計畫第 2.5 節、第 7 節 (a)）。schema 查不出來，由 `corpus_id` 對到的紀錄查核（第 12 節）。

**缺少資訊層。**

- 事實已宣告時，缺少資訊層的規則和其他層一樣：最高到 warning，量測達到上述門檻才能是 error。
- 事實沒有宣告時，依 `when_facts_missing` 處理。`skip` 不執行。`report_unverified` 只在文字宣稱某種系統行為（例如不可復原）而沒有事實佐證時，回報 info 並請人確認（ADR 0006 第 3 點）；報告中的 `facts` 列出缺少的事實，值為 null。
- mvp.md 的 AC-08 寫「沒有宣告情境事實時，缺資訊規則不輸出任何發現」，與 ADR 0006 第 3 點的後半不一致。`skip` 符合 AC-08，`report_unverified` 符合 ADR 0006。建議把 AC-08 改成「不輸出 warning 以上的發現」，由擁有者決定（第 13 節）。

### 4.5 範例即測試

- 每個範例有 `kind`（`positive`、`negative`、`boundary`）、`expect`（`flag` 或 `pass`）與 `text`，可加 `role`、`role_source`、`severity`、`facts`、`profile`、`note`。引擎的自我測試逐一執行（ADR 0002 第 4 點）。範例必須原創（ADR 0012）。
- `role_source` 是範例角色的來源等級，省略時當成 `declared`；`severity` 是 `flag` 範例預期的嚴重度，省略時不檢查。兩者讓自我測試能測 ADR 0006 的角色來源規則：來源低於 `min_role_source` 時跳過或降為 info，key 與啟發式的角色不會出 error。`role-and-missing-info.json` 的 `FUX-DEMO-001` 有一個啟發式角色降為 info 的範例。
- AC-09 要每條規則至少 5 個正例、5 個反例的單元測試。schema 只要求至少一個 `flag`、一個 `pass`：單元測試不一定都放在規則資料中，而且驗證工具的關鍵字子集沒有 `minContains`。數量由測試數量檢查負責（第 12 節）。

### 4.6 用 S1 的 39 條規則試寫（ADR 0002）

ADR 0002 的緩解做法是 Phase 1 先用 S1 的 39 條規則與 ADR 0006 的情境事實試寫 schema；它的重新檢討條件之一是試寫時有放不進去的類型。這裡做規則的部分，只數結構，不引用規則文字（Phase 0 工作筆記 `spikes/e1-rules/rules.yaml`；計數腳本在 Phase 1 工作筆記（未公開）`p4-schemas/s1map/`）。情境事實的部分由情境事實試行 CF1 做，結果寫在 `docs/research/experiments/cf1-context-facts-trial.md`。

| S1 的結構 | 規則數（/39） | v0 的寫法 |
|---|---|---|
| 單一偵測：pattern 20、require 4、residue 3、context_residue 1、glossary 1 | 29 | 一條規則對一條；偵測參數放 `detection.params` |
| profile 開關 | 4 | `address`、`colon`、`cjk_latin_space` 3 條直接對應，每個值的訊息放 `profile.values`。刪節號形式不在 8 個開關內（第 13 節第 4 項） |
| 多項檢查（`checks`，2 到 4 項，每項有自己的訊息；3 條混用不同嚴重度） | 6 | 19 個檢查項拆成 18 條規則，每條一個 ID，嚴重度、訊息與角色各自寫，`evidence` 也各自量。少一條是因為 CONF-003 的「沒有事實佐證」與「宣稱與事實相反」兩項用同一個樣式，併成一條規則，事實沒有宣告時以 `when_facts_missing: report_unverified` 回報 info |

- S1 的其他欄位都有對應：`can_autofix` 改成 `fix_class`；`when_role_unknown` 的 `apply` 對應 `run`；`needs_context` 中規則執行前必須有的事實放 `needs_facts`，只用來擴大搜尋範圍的（例如同畫面的其他文字）放 `params`。
- 依事實決定要不要執行：9 條用 `when`，2 條用 `unless`。事實要有才執行的，寫進 `needs_facts`；事實沒有宣告才回報的，用 `when_facts_missing`（上表）；依事實的值判斷的（等於某值、為真），以及「其中一個成立就執行」的條件（3 條），v0 放在 `detection.params`，schema 檢查不到其中的事實名稱。`needs_facts` 的意思是「全部都要宣告」，所以「其中一個成立」的條件，事實不列進 `needs_facts`；引擎把沒有宣告的事實當成條件不成立。
- v0 寫不出來的行為：
  - `first_check_only`（3 條）：S1 遇到不通過的檢查項就停，只回報那一項。拆成獨立規則後，同一個字串可能多出幾筆發現。Phase 2 用頂層的 `first_check_only` 表達（第 4.7 節）。
  - 層：PUNC-001、PUNC-002 與 CONS-001 不屬於特定角色，v0 暫放 `role` 層，`roles` 寫 `all` 或 `ui`（S1 的寫法）。PUNC-001 在 S1 可以自動修正；v0 的 `safe_autofix` 只限字元層與兩個排版開關，所以它最多到 `suggest`，直到標點寬度做成開關（第 13 節第 4 項）。
- 嚴重度：S1 有 3 條在字元層以外用 error（CONF-002，以及 CONF-003、EMPTY-001 的部分檢查項）。它們沒有第 4.4 節的量測，在 v0 最高到 warning。這是 ADR 0005 與評估計畫的規定，不是格式放不進去。
- 結論：ADR 0002 的這個重新檢討條件沒有觸發。S1 的 `detection.type` 有 7 種值：6 種偵測方式都在 v0 的 `detection.type` 中，`checks` 拆開後也放得進去。放不進去的規則只有刪節號開關，原因是它不在 ADR 0010 的 8 個開關內；這是開關範圍的問題，加一個開關就放得進去。`first_check_only` 是規則之間的行為，與事實條件的寫法一起留到 Phase 2（上面兩項）。這個讀法請擁有者確認（第 13 節）。

### 4.7 `first_check_only`（ADR 0013，2026-12-17 Accepted）

- 選填。陣列，每一項是一組規則 ID：至少兩條、組內不重複，依優先順序排列。
- 對同一個字串，組內第一條有發現的規則保留它的全部發現；組內排在後面的規則在這個字串上的發現不輸出。沒有執行的規則（開關 pending 或 `none`、角色 `skip`、事實未宣告而 `skip`）不算有發現；`report_unverified` 的 info 發現照常輸出，但也不算有發現，不抑制後面的規則。
- 作用範圍是一個字串，不跨字串、不跨檔案；抑制在 profile 合併、角色與事實判斷之後做。省略時各規則獨立，與 0.1.0 相同。
- Schema 檢查：陣列、每組至少兩個 ID、組內不重複、ID 格式。
- 載入端檢查（要讀其他規則，JSON Schema 表達不了）：組內 ID 存在於 `rules`；同一條規則不出現在兩個組；組內後面規則的 `severity` 不得高於前面的，違反時拒絕載入（第 12 節）。
- 報告不記錄被抑制的發現，報告格式不變。量測以抑制後的輸出為準，prereg 寫明當時的規則組。
- 會改變既有結果的情況見 ADR 0013。
- 範例：合格 `first-check-only.json`；不合格 `first-check-boolean.json`、`first-check-singleton.json`、`first-check-duplicate.json`、`first-check-bad-id.json`。

## 5. profile

### 5.1 欄位

| 欄位 | 內容 |
|---|---|
| `schema_version` | 固定 `0.2.0`。 |
| `id` | `^[a-z][a-z0-9-]{0,31}$`。依慣例命名，不用公司的名稱或商標（ADR 0010 第 5 點）。 |
| `name` | 顯示名稱（zh-TW），例如「正式」。 |
| `description` | 說明，最多 1,000 字。 |
| `extends` | 基礎 profile 為 null；專案 profile 寫基礎 profile 的 id（第 5.4 節）。 |
| `switches` | 開關名稱對開關內容。 |

每個開關的欄位：

| 欄位 | `decided` | `pending` |
|---|---|---|
| `status` | `decided` | `pending` |
| `value` | 必填，限該開關的值 | 不能有 |
| `decided_on` | 必填，日期 | 不能有 |
| `basis` | 必填：決定的依據 | 選填：還沒決定的原因 |
| `sources` | 選填：來源 id | 選填 |
| `decide_in` | 不能有 | 必填，目前只有 `phase-2` |

### 5.2 開關與值

| 開關 | 意思 | 值 |
|---|---|---|
| `address` | 稱謂 | `你`、`您`、`omit`（省略主詞） |
| `please` | 祈使句前的「請」 | `prefer`（多半加）、`avoid`（通常不加） |
| `colon` | UI 冒號寬度 | `fullwidth`、`halfwidth` |
| `exclamation` | 驚嘆號「！」 | `allow`、`flag` |
| `zhi` | 「之」 | `allow`、`flag` |
| `confirm_title_question` | 確認對話框標題用問句 | `allow`、`flag` |
| `cjk_latin_space` | 中文和英數字相鄰處的半形空格 | `require`、`forbid` |
| `generic_cta` | 「繼續」「開始使用」這類泛用按鈕文字 | `allow`、`flag` |

- 8 個開關照 ADR 0010 第 1、4 點與 D2。每個開關只有兩、三個值；細節（例如「之」的哪些用法要標記）由規則的 `params` 決定。
- 值寫在三個地方：`profile.schema.json` 的 `switches`、`rules.schema.json` 的 `profile_binding`，以及 `report.schema.json` 的 `profile.switches` 與發現的 `profileSwitch`。規則的 `profile.values` 要列出開關的每一個值，各寫 `check` 或 `none`，所以每個值下規則做什麼都看得到。改值時三個檔案要一起改；驗證工具不比對三者（第 12 節）。
- ADR 0010 要規則資料寫出每個開關兩邊的出處。`profile.values` 的每個值可以有自己的 `sources`，兩邊的出處分開記。範例 `FUX-DEMO-004` 的 `fullwidth` 引以全形為主的產品（Mastodon、GNOME），`halfwidth` 引 Microsoft 指南與以半形為主的 VS Code（`verify/style-locale-content.md` §1、§2）。
- 開關在 profile 中是 pending 時，依它的規則不執行。

### 5.3 `formal`

| 開關 | 狀態 | 值 | 依據 |
|---|---|---|---|
| `address` | decided（2026-12-17） | `您` | D2；ADR 0010 第 2、3 點 |
| `please` | decided（2026-12-17） | `prefer` | D2。依據是 Microsoft 指南與擁有者的偏好；Phase 0 沒有量產品中「請」的頻率（ADR 0010 第 3 點） |
| `colon` | decided（2026-12-17） | `fullwidth` | D2。依據是 Phase 0 的產品量測，與 Microsoft 指南不同（ADR 0010 第 3 點） |
| 其他五個 | pending | — | `decide_in` 為 `phase-2`（ADR 0010 第 4 點） |

- `sources` 只列所選一側的來源 id；兩側的出處見 ADR 0010，日後在規則資料中依值分開記（第 5.2 節）。
- ADR 0010 與 roadmap 把 profile 資料排在 Phase 2。本檔提前在 Phase 1 加入，只寫 D2 已決定的三個值，讓 schema 有一份真的資料可驗證；其他五個開關照樣留到 Phase 2。
- `formal` 是出廠預設，不是 Formosa 對「什麼才正確」的主張（ADR 0010 第 6 點）。這一點也寫在檔案的 `description`。

### 5.4 延伸（extends）

- 基礎 profile（`extends` 為 null）要列出全部 8 個開關。
- 專案 profile 寫 `extends`，只列要覆寫的開關，至少一個，而且都要是 `decided`。
- 只能延伸一層：被延伸的 profile 必須是基礎 profile。JSON Schema 查不出這一點；驗證工具檢查 `data/profiles/` 下的檔案，專案的 profile 由引擎檢查。
- 合併：專案 profile 列出的開關取代基礎 profile 的同名開關，其他沿用。報告的 `profile.switches` 寫合併後的 8 個開關。
- 範例 `project-extends-formal.json`（profile id `example-app`）延伸 `formal`，把 `address` 改成 `你`。這示範「你」的一側也以 profile 提供（ADR 0010 第 6 點）。

## 6. 設計決定

### 6.1 對照 ADR

| 決定 | 內容 | 依據 |
|---|---|---|
| 欄位命名 | 報告用 camelCase；規則資料與 profile 用 snake_case | mvp.md 第 6.1、6.7 節；評估計畫第 10 節的 `evidence` 欄位 |
| 報告欄位全部必填、可為 null | 不用 `oneOf`；讀取報告的程式不必處理欄位不存在的情形 | round 1 的提案（mvp.md 第 6.7 節） |
| 不接受未定義的欄位 | 固定欄位的物件都是 `additionalProperties: false`，拼錯的欄位直接不合格。例外是三處 `params`（`detection`、`exceptions` 與 `profile.values` 中，格式在 Phase 2 定），以及名稱對值的物件（報告與範例的 `facts`、範例的 `profile`、`profile.values`），後者以 `propertyNames` 或開關的列舉限定名稱 | ADR 0002 第 1 點 |
| 五層 | `character`、`lexical`、`role`、`missing_info`、`profile` | ADR 0005、0006、0010 |
| error 的門檻 | 字元層可以是 error；其他層要有 ≥ 299 個機會、0 誤報、UN = 0、樣本外、依凍結計畫登錄的量測 | ADR 0005 第 1、4 點；ADR 0011 第 3 點；評估計畫第 7 節 (a) |
| 角色來源 | 每筆發現記錄來源；key 與啟發式的角色不觸發 error；角色未知時逐條設定 | ADR 0006 第 1、2、4 點；AC-07 |
| 缺少資訊 | 事實已宣告才執行；沒有宣告時 `skip` 或 `report_unverified` | ADR 0006 第 3 點 |
| 修正類別 | 一個五值的列舉（第 6.2 節） | ADR 0008 第 2 點 |
| T3 | `do_not_modify`，最高到 warning | ADR 0007 第 3 點；ADR 0008 第 2 點 |
| profile 開關 | 8 個開關，未決定的明確標為 pending | ADR 0010 第 1、4 點；D2 |
| 位置 | 一種單位：Unicode code point（第 7 節） | ADR 0003 第 3 點；AC-13 |
| 不受信任的字串 | 不回顯原文；有長度上限；不得含控制字元（第 8 節） | ADR 0003 第 6 點；AC-14 |
| 結束碼 | 0、1、2 分開，與 `status` 一一對應 | ADR 0003 第 5 點；ADR 0009 第 1 點；AC-04 |
| 規則 ID | 只用 `pattern` 規定格式，不列舉（第 6.3 節） | ADR 0002 第 3 點；ADR 0012 |
| 範例即測試 | `examples` 至少一個 `flag`、一個 `pass` | ADR 0002 第 4 點 |
| 出處 | 來源 id 加定位，不複製文字 | ADR 0002 第 6 點 |
| 版本 | 每個檔案帶 schema 版本（第 9 節） | ADR 0009 第 1 點；AC-03 |
| 驗證工具 | 只用標準函式庫，限用關鍵字子集（第 10 節） | ADR 0004 |

### 6.2 修正類別的表示法

規則的 `fix_class` 與發現的 `fixClass` 用同一個五值列舉，對應 ADR 0008 第 2 點的五類：

| 值 | ADR 0008 的類別 | 發現的 `needsHumanReview` |
|---|---|---|
| `safe_autofix` | 可安全自動修正 | false |
| `suggest` | 建議修正 | 有 `suggestion` 時 true 或 false；沒有時 true |
| `semantic_review` | 需要 AI 語意審查。保留在資料中，Formosa 不提供（D4） | true |
| `human_confirm` | 需要人工確認 | true |
| `do_not_modify` | 不得自動修改 | true |

- 由上往下，從最寬鬆到最保守，順序照 ADR 0008。規則的 `fix_class` 是上限；發現可以更保守，不能更寬鬆。例如 T3 的發現一律 `do_not_modify`；缺少資訊層的發現至少 `human_confirm`，事實沒有宣告時也一樣，落在 T3 上就是 `do_not_modify`（`blocking-findings.json` 的第六筆）。
- 這取代 mvp.md 第 6.1 節草案的 `autofix`（`none`、`safe`、`suggest`）加 `needs_review`。兩個欄位會出現互相矛盾的組合（例如 `safe` 又要審查），也分不出「需要人工確認」與「不得自動修改」。
- 預設只回報，不寫檔（ADR 0008 第 1 點）。報告沒有「已修正」的欄位；寫回與 diff 的格式在做寫回時再定。

### 6.3 規則 ID

- 格式：`^FUX-[A-Z]{2,8}-[0-9]{3}$`，例如 `FUX-DEMO-001`。中間是規則族的縮寫，2 到 8 個大寫字母；編號是三位數。
- schema 只用 `pattern` 規定格式，不列舉 ID。列舉會讓每加一條規則都要改 schema，而 ID 清單是 ADR 0012 尚未決定的邊界情形 2。
- 規則族的縮寫在分配 ID 時決定，之後不改；規則換到別的 `category` 時，ID 照舊。
- `FUX-DEMO-*` 保留給範例，不給正式的規則用。
- 已指派的正式 ID 永不重用：擁有者 2026-12-17 決定，正式 ID 在進入預設分支前指派，從那時起不重用（[governance.md](governance.md) 第 5 節第 7 項的建議）。不改義仍照 ADR 0002 第 3 點，從正式發布起。廢止的規則保留 ID，標記 `deprecated`。

### 6.4 與 mvp.md 第 6 節草圖的差異

| 項 | 草圖 | v0 | 理由 |
|---|---|---|---|
| 規則的修正欄位 | `autofix`、`needs_review` | `fix_class` | 第 6.2 節 |
| 規則的 `message` | 沒有 | 必填 | 報告的 `message` 來自規則資料，不嵌入被掃描的文字（AC-14） |
| 規則的 `layer` | 沒有 | 必填 | 門檻與修正類別依層而定（ADR 0005、0008） |
| `detection` 的類型 | 6 種 | 加 `charset` 與 `term` | 字元層與用語層（mvp.md 第 6.2、6.3 節） |
| 事實沒有宣告 | 不執行 | `when_facts_missing` | ADR 0006 第 3 點的後半 |
| 發現的欄位 | 12 個 | 20 個：加 `layer`、`key`、`locale`、`tier`、`fixClass`、`role`、`profileSwitch`、`facts` | 讀取報告的程式不必回查規則資料就能分流 |
| profile 的 `default` | 欄位 | 不是欄位 | 出廠預設是 `formal`；專案在設定中選 profile |
| profile 的延伸 | 沒有 | `extends`，一層 | 第 5.4 節 |

## 7. 位置單位（AC-13）

### 7.1 決定

- `columnKind` 固定為 `unicodeCodePoints`，整份報告只有這一種單位。
- 行與欄都從 1 起算。`endLine`、`endColumn` 指向區段之後的位置，不含在區段內。
- 斷行只認 LF、CRLF、CR，CRLF 算一個斷行。其他字元不算斷行，例如 U+000B、U+000C、U+001C–U+001E、U+0085、U+2028、U+2029。Python 的 `str.splitlines()` 會在這些字元斷行，所以引擎不能用它算行號。
- tab 算一欄。檔案開頭的 BOM（U+FEFF）不算欄。
- `path` 不是 null 時，位置指檔案中儲存的文字：先依 UTF-8 解碼，格式的跳脫序列（例如 JSON 的 `\uXXXX`）不先解開。發現落在跳脫序列裡時，區段涵蓋整個跳脫序列。引擎在解碼後的字串上比對，再用位移對照換回檔案中的位置（ADR 0007 第 7 點；`verify/engines-extraction.md` V13）。
- `path` 是 null（直接輸入）時，位置指輸入的字串本身。

### 7.2 例子

檔案中有一行 `{"k": "𠮷田的帳號:"}`。`𠮷` 是 U+20BB7，在 BMP 以外。`formal` 的冒號開關會標出字串結尾的半形冒號，這個冒號的位置依單位不同：

| 單位 | `column` | `endColumn` |
|---|---|---|
| Unicode code point（本 schema） | 13 | 14 |
| UTF-16 code unit | 14 | 15 |
| UTF-8 位元組 | 24 | 25 |

這個例子就是 ADR 0003 第 3 點要 Phase 1 用來決定單位的「含 BMP 外字元的測試」：三個單位的數字由程式算出並核對過（Phase 1 工作筆記（未公開）`p4-schemas/position_test.py`）。Phase 3 的 AC-13 單元測試在這個例子之上擴充（第 7.5 節）。

### 7.3 理由

- 參考引擎用 Python 標準函式庫（ADR 0004）。Python 的 `str` 以 code point 為索引，引擎內部不必換算。
- BMP 以外的字也只算一欄。UTF-16 把它算兩欄；UTF-8 把一個漢字算三欄。
- S1 原型用 code point，區段不含結尾（ADR 0003 第 3 點）。
- 現有工具中，ast-grep 的欄用 code point，它輸出的 SARIF 2.1.0 宣告 `columnKind: unicodeCodePoints`（`verify/engines-extraction.md` V5）；Vale 的 `Span` 以 rune（也就是 code point）計，1 起算、含結尾（V2）。
- code point 不等於使用者看到的字：組合符號、異體字選擇符與 emoji 序列，一個看到的字會占好幾欄。v0 不處理這一點；要以字形叢集（grapheme cluster）計，得另外加一種單位。

### 7.4 替代方案

| 方案 | 優點 | 缺點 |
|---|---|---|
| Unicode code point（採用） | 與 Python 一致；BMP 以外的字也是一欄；SARIF 2.1.0 有對應的 `columnKind` 值 | LSP 預設 UTF-16（REPORTED，`dossiers/lint-engines.md`），輸出給 LSP 時要換算。SARIF 沒有預設單位，有結果時產出端要宣告 `columnKind`（2.1.0 §3.14.27；2.2 草案 §5.14.27；VERIFIED）。GitHub 是否照 `unicodeCodePoints` 處理：UNKNOWN（第 7.5 節） |
| UTF-16 code unit | LSP 的預設；Babel、oxc、textlint 用它（V4、V5）；GitHub 的 SARIF 文件範例用它 | Python 要另外換算；BMP 以外的字算兩欄 |
| UTF-8 位元組 | 直接對應檔案的位元組，寫回時好算；tree-sitter 的位移與欄都是位元組；第一輪擷取研究的建議（ADR 0003 第 3 點） | 一個漢字算三欄，與編輯器顯示的欄差很多；swc 是 UTF-8＋1，同為位元組也要換算（V5） |
| 同時輸出多種 | 讀取報告的程式各取所需 | 位置欄位加倍，容易混用；AC-13 要的是一種明示的單位 |

### 7.5 換算與輸出

- 內部單位與報告相同。parser 給的是其他單位時，在 parser 的介面換算（ADR 0003 第 3 點）。tree-sitter 的欄是位元組，不能直接當字元欄（V5）。
- 換成 UTF-16：加上該行在這一欄之前的 BMP 以外字元數。換成 UTF-8 位元組：把該行在這一欄之前的文字編碼成 UTF-8 再數。
- CI 格式（ADR 0009；mvp.md 提議放在 Phase 4）：
  - SARIF：2.1.0 與 2.2 草案都規定，處理文字檔而且有結果時，產出端要宣告 `columnKind`；讀取端的單位不同、又要對檔案內容操作時，要自行換算（2.1.0 §3.14.27、2.2 草案 §5.14.27，Phase 0 工作筆記 `clones/agent-ci-integration/oasis-tcs_sarif-spec`）。兩版都沒有預設值；2.1.0 的 schema 只有 `utf16CodeUnits`、`unicodeCodePoints` 兩個值，2.2 草案的內文另加 `bytes`。Phase 0 的 `dossiers/lint-engines.md` 寫 SARIF 預設 UTF-16，與規格不符。GitHub 是否照 `unicodeCodePoints` 處理：UNKNOWN。GitHub 的 SARIF 文件把 endColumn 定為區段之後的那一欄，範例用的是 `utf16CodeUnits`（`verify/integration-evaluation-work/dl/gh-sarif/head_sarif-support.md` 第 200、620 行）。Phase 4 可以換成 UTF-16 並宣告 `utf16CodeUnits`，或在測試 repo 上確認後再決定（O3）。
  - GitHub annotation 的欄用什麼單位：UNKNOWN，Phase 4 確認。
  - GitLab Code Quality：必要的位置欄位只有行號（`location.lines.begin` 或 `location.positions.begin.line`；`verify/integration-evaluation-work/dl/gitlab/code_quality_master.md` 第 182–183 行），不受欄的單位影響。
- Phase 3 的 AC-13 單元測試至少要有：漢字、BMP 以外的字（例如 U+20BB7）、CRLF 與單獨的 CR、檔首的 BOM、JSON 的 `\uXXXX` 跳脫、U+2028。

## 8. 不受信任的字串（AC-14）

報告不放被掃描字串的原文。來自被掃描 repo 或專案宣告的值，都視為不受信任：

| 欄位 | 上限 | 其他限制 |
|---|---|---|
| `path` | 4,096 | 不以 `/` 開頭，不含空的、`.` 或 `..` 路徑段 |
| `key` | 256；超過時截斷，以「…」結尾 | — |
| `suggestion` | 500 | 局部替換，不是整句 |
| `facts` 的值 | 每個 200；最多 32 個事實 | 事實名稱符合 `^[a-z][a-z0-9_]{0,63}$` |
| `exit.errors` | 50 筆，每筆 500 | 可能含路徑 |
| `message` | 500 | 來自規則資料 |
| `locale`、`role`、`fingerprint`、`tool.name` | 由 `pattern` 限定 | 只有 ASCII |

- 上表的字串都不得含控制字元：C0（U+0000–U+001F）、DEL 與 C1（U+007F–U+009F）、U+2028、U+2029，以及雙向控制字元（U+202A–U+202E、U+2066–U+2069）。`path`、`key`、`facts` 的值與 `exit.errors` 中的這些字元，引擎改寫成可見的 `\uXXXX`，改寫後的長度算進上限；`suggestion` 含這些字元時，引擎不提供建議，寫 null。
- 理由：GitHub 的 workflow command 是以 `::` 開頭的一行。toolkit 會把訊息中的 `%`、CR、LF 編碼（`verify/integration-evaluation.md` A5），但讀取報告的程式不一定經過 toolkit。JSON 編碼也會跳脫換行，可是解碼後若原樣印進記錄，欄位中的換行就能另起一行，插入 `::error::` 這類指令。所以 v0 在值本身禁止這些字元。雙向控制字元會讓顯示的文字與實際內容不同。
- 不合格範例 `control-character-in-key.json`（key 含換行與 workflow command 字樣）與 `path-with-dot-dot-segment.json` 示範這兩種限制。
- `path` 只以 `/` 分隔。`\` 與 `:` 在 POSIX 是檔名中合法的字元，引擎改寫控制字元時也會寫出 `\`，所以 schema 不禁止它們。讀取報告的程式不得把 `\` 當成分隔符號，也不得把 `C:` 這類開頭當成磁碟機代號：要把 `path` 當成 repo 根目錄下、以 `/` 分隔的相對路徑解析，解析後仍要在 repo 內。否則在 Windows 上，`..\..\x` 或 `C:/x` 這類值會指到 repo 以外。

## 9. 版本

- 每個檔案帶 schema 版本：報告的 `schemaVersion`，規則資料、profile 與情境事實的 `schema_version`。每一版 schema 只接受自己的版本（`const`）；引擎遇到不認得的版本，以結束碼 2 結束。
- 0.x 期間，四個 schema 共用一個版本號，一起改。現在是 `0.2.0`：0.1.0 加上規則資料的選填欄位 `first_check_only`（第 4.7 節），其他三個 schema 只改版本號。0.1.0 的檔案改 `schema_version` 一個值即符合 0.2.0。
- 第一次公開發布之前（[governance.md](governance.md) 的 TR2 或 TR3），欄位可以調整，不保證相容（ADR 0002「未來遷移成本」）。調整時升版本號，範例與驗證工具一起改。
- 第一次發布起，報告欄位只增不改（AC-03；ADR 0009 第 1 點）：
  - 新增欄位或列舉值：升次版本號。讀取報告的程式遇到不認得的列舉值，要當成未知，不當成錯誤。
  - 刪除或改名欄位、改型別或意思、刪除列舉值、改位置單位：都是破壞性變更，報告不做。ADR 0009 要報告格式維持相容（第 1 點與「未來遷移成本」）；要改，先寫新的 ADR。
- 規則資料與 profile 的 schema，第一次發布起新增欄位不破壞舊資料；破壞性變更要升主版本，並提供轉換工具（ADR 0002「影響與長期維護」）。
- 0.x 期間「升主版本」怎麼標示，以及其餘的相容規則，在 Phase 6 的完整相容性政策中定（governance.md 第 2.1 節第 12 項）。
- 工具與規則資料的版本號怎麼分，見 governance.md 第 5 節第 8 項；schema 不要求兩者相同。兩者都用語意化版本（schema 以 `pattern` 檢查），這是 ADR 0004 第 4 點的提案，跟 D7 一起決定。

## 10. 驗證工具

### 10.1 用法

在 repo 根目錄執行：

```sh
python3 -I tools/validate_schemas.py               # 檢查全部
python3 -I tools/validate_schemas.py --self-test   # 驗證工具自己的測試
python3 -I tools/validate_schemas.py --schema report a.json b.json
python3 -I tools/validate_schemas.py --repo PATH   # 檢查別處的 checkout
```

- 每個檔案印一行，最後在 stderr 印總結。結束碼：0 表示全部符合預期，1 表示有檔案不符合，2 表示用法錯誤。
- 預設檢查：
  - `schemas/NAME.schema.json` 是嚴格的 JSON，而且只用第 10.2 節的子集。
  - `schemas/examples/NAME/valid/*.json` 都通過；`invalid/*.json` 都不通過，而且回報的（關鍵字，位置）恰好是 `expected-failures.json` 列的那一組。manifest 本身也先驗證格式。
  - 每個 schema 至少有一個合格與一個不合格的範例；`schemas/` 下沒有其他檔案。
  - `data/profiles/*.json` 通過 profile schema，`id` 與檔名相同，`extends` 指向 `data/profiles/` 中的基礎 profile。
- 嚴格的 JSON：UTF-8，沒有 BOM；不接受重複的 key、NaN、Infinity、超出 double 範圍的數字、絕對值大於 2^53 − 1 的整數（double 能精確表示的範圍）、超過 200 層的巢狀，以及落單的 surrogate 跳脫。不跟隨符號連結；單檔上限 4 MiB。
- 驗證工具只讀檔案，不匯入、也不執行 repo 中的任何程式。

### 10.2 關鍵字子集

ADR 0004 規定只用標準函式庫，所以不用 `jsonschema` 套件，自己實作 draft 2020-12 的子集：

- 根層：`$schema`（2020-12 的 URI）、`$defs`。
- 註記：`$comment`、`title`、`description`。
- 套用：`$ref`（只限 `#/$defs/NAME`）、`allOf`、`if`、`then`、`else`、`not`、`properties`、`additionalProperties`、`propertyNames`、`items`（所有項目用同一個 schema）、`contains`。
- 斷言：`type`、`enum`、`const`、`required`、`minProperties`、`maxProperties`、`minItems`、`maxItems`、`uniqueItems`、`minLength`、`maxLength`、`pattern`、`minimum`、`maximum`。

其他關鍵字一律當錯誤，例如 `$id`、`oneOf`、`anyOf`、`format`、`default`、`examples`、`patternProperties`、`prefixItems`。這樣沒有關鍵字會被默默略過；拒絕 `examples`，schema 檔中就不會有例句（第 11 節）。

- 布林不是數字；1 等於 1.0；字串長度以 code point 計。
- `pattern` 只用 Python `re` 與 ECMA-262 意思相同的寫法：只用可列印的 ASCII，其他字元寫成 `\uXXXX`；以 `^` 開頭、`$` 結尾，結尾的 `$` 只配對字串的最後（Python 的 `$` 也會配對結尾換行之前）；不用 `.`、`\d`、`\w`、`\s`、`\b`、lookaround、反向參照、旗標與 lazy 量詞。例如 Python 的 `\d` 也配對全形數字，ECMA-262 不會。
- 錯誤以（關鍵字，位置）回報。`then`、`else`、`allOf`、`$ref` 回報裡面失敗的關鍵字；`false` 子 schema 回報套用它的關鍵字；`required` 與 `propertyNames` 回報該屬性自己的位置。這讓每個不合格範例對到一個確定的條件。

### 10.3 測試與交叉核對

- `--self-test` 有 4 組、共 108 個案例：關鍵字 27 個、嚴格 JSON 18 個、`pattern` 子集 38 個、schema 子集 25 個。
- 在 Python 3.11、3.12 與 3.14 上執行過。3.11 與 3.12 用 Docker 的 `python:3.11-slim`、`python:3.12-slim`，`--network none`，repo 以唯讀掛載。
- 在 repo 的副本上故意弄壞檔案，驗證工具都以結束碼 1 抓到：用了 `format` 的 schema、沒有對應 schema 的範例資料夾、manifest 的位置寫錯、manifest 列了但不存在的檔案、重複的 key、沒列進 manifest 的不合格範例、`.DS_Store`、`id` 與檔名不同、延伸兩層的 profile。
- 另用 `jsonschema` 4.19.2 的 `Draft202012Validator` 交叉核對。這個套件不是 repo 的相依套件，只在工作筆記中使用（Phase 1 工作筆記（未公開）`p4-schemas/crosscheck.py`、`p2-context-facts/verify/xcheck_jsonschema.py`）。結果：四個 schema 都通過 2020-12 的 metaschema；合格範例都通過；不合格範例都不通過；`formal.json` 通過。回報的差異只出現在四種情形：`required`、`additionalProperties` 與 `propertyNames`，`jsonschema` 回報上一層物件（`propertyNames` 回報名稱子 schema 中失敗的關鍵字）；`false` 子 schema，`jsonschema` 回報上一層而且沒有關鍵字。本工具都回報屬性自己的位置，以及套用條件的那個關鍵字。

### 10.4 加入新的 schema

- 放入 `schemas/NAME.schema.json`，以及 `schemas/examples/NAME/` 下的 `valid/`、`invalid/` 與 `expected-failures.json`。驗證工具會自動找到它。
- schema 要在第 10.2 節的子集內。要用子集以外的關鍵字，先改驗證工具並補自我測試。
- `REUSE.toml` 已涵蓋 `schemas/*.schema.json`（MIT）與 `schemas/examples/**`（CC BY 4.0），新檔案不用另外標示。

## 11. 授權

- 擁有者於 2026-12-17 確認四份 JSON Schema 檔採 [MIT](../../LICENSES/MIT.txt)，見 [ADR 0012](../adr/0012-licensing.md) 的補記。
- Schema 用 `pattern` 規定規則 ID 格式，不列舉 ID。驗證工具拒絕 `examples` 關鍵字，例句另存於範例檔。授權由 `REUSE.toml` 依路徑標示。
- 範例檔與 `formal.json` 是 CC BY 4.0（文件與規則資料，ADR 0012）。範例中的 `FUX-DEMO-*` 不對應任何規則，不是邊界情形 2 的規則 ID 清單。範例句是為本 schema 寫的原創示意句，不放進評估語料；要放進語料時屬於邊界情形 4，先問擁有者。
- `tools/validate_schemas.py` 是 MIT，檔頭有 SPDX 標籤。`LICENSES/MIT.txt` 與第一批 MIT 檔案（三個 schema 與驗證工具）在同一個變更中加入，內容與根目錄的 `LICENSE` 相同（REUSE 3.3）。

## 12. JSON Schema 表達不了的條件

下列條件由產生或讀取資料的程式負責：

- 報告：
  - `stats` 與 `findings` 的計數相符。
  - 發現的排序與 JSON 的序列化方式固定，報告才會逐位元組相同（AC-01）。
  - `ruleId` 存在於 `ruleData` 指的規則資料中；`ruleData.sha256` 與檔案相符。
  - 發現的 `severity` 不高於規則的 `severity`；`fixClass` 不比規則的 `fix_class` 寬鬆（第 6.2 節的順序）。
  - 發現的 `profileSwitch.value` 與 `profile.switches` 中同一開關的 `value` 相同。
  - 起點不在終點之後；位置在檔案範圍內。
  - `path` 經過符號連結解析後仍在 repo 內；讀取報告的程式照第 8 節解析 `path`。
- 規則資料：
  - 規則 ID 不重複。
  - `first_check_only` 的 ID 存在於 `rules`，同一條規則不出現在兩個組，組內後面規則的 `severity` 不高於前面的（第 4.7 節）。
  - `ci95` 與依 `false_positives`、`opportunities` 算出的 Clopper–Pearson 區間相符；單尾上界另外重算（評估計畫第 10 節）。
  - `positives`、`true_positives` 都有值時，`true_positives` 加 `false_positives` 不超過 `positives`。
  - `measured_on`、`decided_on` 是真的日期。schema 的 `pattern` 擋得掉 13 月或 32 日，擋不掉 2 月 30 日這類日期。
  - 機會來自可散布的臺灣文字，不含內部影子語料（ADR 0005 第 4 點；評估計畫第 2.5 節、第 7 節 (a)）；`undecidable` 數的是規則可能觸發的全部單位。兩者都由 `corpus_id` 對到的紀錄與 prereg 查核。
  - 偵測方式或例外改了，`evidence` 要重新量測。
  - `sources` 的 id 存在於 sources.json；`needs_facts` 的名稱存在於情境事實的 schema。
  - 每條規則至少 5 個正例、5 個反例的單元測試（AC-09）。
- profile：
  - 只延伸一層（驗證工具只查 `data/profiles/`）。
  - 開關的值在 `profile.schema.json`、`rules.schema.json` 與 `report.schema.json` 中相同。

## 13. 擁有者的決定與待決事項

| # | 問題 | 建議 | 期限 |
|---|---|---|---|
| 1 | JSON Schema 檔的授權（ADR 0012 邊界情形 1） | 已確認採 MIT（第 11 節） | 2026-12-17 已決定 |
| 2 | AC-08 與 ADR 0006 第 3 點不一致（第 4.4 節） | AC-08 改成「情境事實沒有宣告時，缺資訊規則不輸出 warning 以上的發現」 | Phase 3 之前 |
| 3 | `--changed` 下「使用者可見字串消失」的發現（AC-12；ADR 0008 第 6 點）屬於哪一層。v0 的五層都不合適：`missing_info` 要有宣告的事實 | 做 `--changed` 時新增一個層的值（例如 `change`），修正類別固定 `human_confirm` | Phase 3 |
| 4 | ADR 0008 第 2 點的排版開關還有標點寬度與刪節號形式，不在 8 個開關內。S1 的 PUNC-001（標點寬度）與 PROF-004（刪節號）就是這兩項（第 4.6 節） | Phase 2 寫 profile 資料時決定要不要加開關 | Phase 2 |
| 5 | error 門檻另外要求 `in_sample` 為 false、`plan_sha256` 有值（本文件對 ADR 0011 第 3 點的讀法），以及 `undecidable` 為 0（評估計畫第 7 節 (a)） | 照 v0 | Phase 2 寫規則資料之前 |
| 6 | T3 的發現最高到 warning（本文件對 ADR 0007 第 3 點「只當建議」的讀法） | 照 v0 | Phase 3 之前 |
| 7 | 專案能不能自訂規則；可以的話，ID 用什麼前綴才不會與 `FUX-` 衝突 | v0 不支援，之後再定 | Phase 4 之前 |
| 8 | rule ID 從什麼時候起不重用（governance.md 第 5 節第 7 項） | 2026-12-17 決定：進入預設分支前指派，已指派的 ID 永不重用（第 6.3 節） | 已決定 |
| 9 | 指紋的計算方式（mvp.md 第 6.8 節） | 做 baseline 時決定；v0 先允許 null | 做 baseline 時 |
| 10 | `evidence` 要不要加入 ADR 0011 第 10 點的其他欄位（語料的授權類別、規則版本、模型 ID） | v0 先放在研究文件，由 `corpus_id` 對到 | 第一條規則升為 error 之前 |
| 11 | 用 S1 的 39 條規則試寫的結果，是否觸發 ADR 0002「試寫時有放不進去的類型」這個重新檢討條件（第 4.6 節） | 沒有觸發：放不進去的只有刪節號開關，原因是開關範圍；`first_check_only` 與事實條件留到 Phase 2。2026-12-17 決定：`first_check_only` 以選填欄位放進 0.2.0，不重審 ADR 0002（ADR 0013） | Phase 2 寫規則資料之前 |

## 14. 情境事實宣告

本節說明 `schemas/context-facts.schema.json`（[評估計畫](internal-eval-plan.md)第 8.2 節）。版本與授權見第 9、11 節。

### 14.1 用途

- 專案用一個 JSON 檔宣告情境事實（ADR 0006 第 3、5 點）。檔名與位置由之後的專案設定決定，v0 不規定。
- 事實描述的是操作的實際行為，不是字串本身：同一個刪除操作的按鈕、確認框與完成提示，對到同一組事實。需求文件 §七 要刪除與不可復原這類說法以實際系統行為為依據，不由 AI 假設（[需求摘要](requirements-summary.md)）。
- 掃描器從程式碼推出的事實用同一個格式輸出，標成 `derived`，當成建議給人確認（ADR 0006 第 6 點的試行；評估計畫第 8.2 節）。

### 14.2 欄位

| 欄位 | 內容 |
|---|---|
| `schema_version` | 固定 `0.2.0`。 |
| `operations` | 操作 id 對操作，至少一個。操作是 UI 字串描述的使用者動作或系統自動進行的處理，也可以是它的一種結果，例如某一種失敗；結果以 `.` 接在操作 id 後面，例如 `upload_file.network_error`。id 用 snake_case，最多 8 段。 |
| 操作的 `facts` | 事實名稱對事實，至少一個（第 14.3 節）。沒有宣告的事實不列出，不寫 null。 |
| `bindings` | UI 字串對操作與角色。用 `key`（語系 key 的全名），或用 `path`（可加 `line`、`column`）選字串，一筆只用一種。只寫 `path` 時，那個檔案中的字串都對到同一個操作。 |
| 對應的 `role` | 宣告的 UI 角色（ADR 0006 第 1 點的第 1 級），或 null（不宣告，由其他來源決定）。 |
| 事實與對應的 `provenance` | `declared` 或 `derived`（第 14.4 節）。 |
| `derived_from` | 只用於 `derived`：程式碼中的位置（`path`、`line`）、訊號名稱，以及掃描器的 `name` 與 `version`。 |
| `description`、`note` | 給人看的說明，最多 500 字。 |

- 位置的單位與報告相同：行與欄都從 1 起算，欄以 Unicode code point 計（第 7 節）。
- 宣告檔可能放在被掃描的 repo 中，字串一律視為不受信任：`key`、`path`、`description`、`note` 不得含控制字元，長度有上限（第 8 節）。

### 14.3 事實表 v0

| 事實 | 值 | 意思 | 依據 |
|---|---|---|---|
| `destructive` | 布林 | 操作會刪除、移除、清空或重設使用者的資料或物件，使用者在產品中不再看得到或用得到原來的內容。系統是否另外保留副本不影響這個值 | mvp.md 第 6.5 節「操作與風險」；需求文件 §七 的刪除確認例子 |
| `reversible` | 布林 | 效果能在產品內復原：復原、從垃圾桶還原、取消封存，或用相反的操作回到原狀而不失去內容。只能靠資料庫、備份或客服的算 false | ADR 0006 第 5 點「是否可復原」；S1 的 `reversible` |
| `cascade` | 布林 | 刪除目標時連帶刪除其他資料（從屬紀錄、附加檔案、關聯項目）。不刪除任何資料的操作為 false | ADR 0006 第 5 點「是否連帶刪除」；S1 的 `deletes_related_data` |
| `auto_renews` | 布林 | 有期限或計費週期的安排到期時，是否不需要使用者動作就自動續期。沒有期限或週期的安排不用這個事實 | Phase 1 工作指示的例子；`experiments/e1-eval.md` §13（語意審查也要知道產品會不會自動續約） |
| `sends_notification` | 布林 | 是否經由目前畫面以外的管道發出訊息：電子郵件、簡訊、推播、作業系統或瀏覽器的通知、產品內的通知匣。同一畫面上的提示不算 | Phase 1 工作指示的例子 |
| `time_limit` | 期間、`none` 或 `variable` | 程式碼對操作或它的結果設下的時間限制，例如驗證碼幾分鐘後失效。`variable` 表示有限制、但長度取決於資料或設定 | Phase 1 工作指示的例子 |
| `retention_period` | 期間、`P0D`、`indefinite` 或 `variable` | 刪除或移除的資料還保留多久才真正刪除。`P0D` 是立即刪除，`indefinite` 是沒有清除排程。只看應用程式的程式碼與設定，不看基礎設施的備份 | Phase 1 工作指示的例子 |
| `retryable` | 布林 | 操作失敗後，不改任何輸入、稍後重做是否可能成功。失敗原因不同時，分開宣告在代表各種失敗的操作上 | ADR 0006 第 5 點「能否重試」；mvp.md 第 6.5 節；`experiments/e1-eval.md` §13（錯誤宣稱系統能力中需要事實的三種之一） |

- 期間只用一個單位的 ISO 8601 寫法，例如 `PT10M`、`P30D`；一天半寫成 `PT36H`。這樣不必解析組合的期間，人也容易比對。`time_limit` 不接受 0；`retention_period` 的 0 只寫成 `P0D`。
- 事實名稱都符合 `rules.schema.json` 的 `fact_name` 與報告的 `factName` 格式，值是布林或字串，報告的 `facts` 可以直接回顯（第 3.2 節）。事實表只定在本 schema；`needs_facts` 的名稱要在表內，由載入規則的程式檢查（第 12 節）。
- 事實表是封閉的，寫錯或未定義的名稱都不合格。新增事實要升次版本號（第 9 節）。
- 「Phase 1 工作指示的例子」指 Phase 1 協調者轉述的擁有者例子（可否復原、自動續約、是否發出通知、時間限制、資料保存）。這些例子目前沒有寫在任何 repo 文件中。

**不放進 v0 的候選。** ADR 0006 第 5 點與 mvp.md 第 6.5 節還列了下列候選。`retryable` 以外都不放，理由如下：

| 候選 | 不放的理由 |
|---|---|
| `fault`、`op_state` | 描述的是某一次失敗或某個狀態，不是操作的行為。S1 的 `fault` 把網路錯誤算成系統的責任，這是判斷，不是程式碼查得到的行為。要加時，可以像 `retryable` 一樣用操作 id 分段表示失敗的種類 |
| `next_step`、`who_can_grant`、`object` | 自由文字。規則只能比對標記詞，E1 已顯示這種比對認不出換句話說（ADR 0006 第 7 點） |
| `has_cta`、`empty_reason`、`request_access`、`on_screen` | 描述的是畫面，不是操作；要有畫面層級的宣告，v0 沒有 |
| `glossary` | 屬於專案的用語設定，不是情境事實；專案設定不在 v0（第 1 節） |
| `risk` | 是對其他事實的判斷，可以由 `destructive`、`reversible`、`cascade` 推得 |

- S1 的情境欄位有別名機制，例如 `deletes_related_data` 對到 `cascade`（ADR 0006「未來遷移成本」）。v0 不收別名，只認正式名稱，別名留給之後的轉換工具；不合格範例 `unknown-fact.json` 示範這一點。

### 14.4 宣告與推出

- `declared`：人宣告的。只有 declared 的對應上、declared 的事實，才算 ADR 0006 第 3 點的「已宣告」，讓需要它的缺少資訊層規則執行（`needs_facts`，第 4.4 節）。
- `derived`：掃描器推出的建議，要附 `derived_from`。引擎把 derived 的事實與對應都當成沒有宣告：不讓缺少資訊層的規則執行，自己也不產生任何發現，所以不會觸發 error。
- 事實是 declared、但字串的對應是 derived 時，也不算宣告：字串屬不屬於這個操作，本身就是推論。
- 人確認建議時，把 `provenance` 改成 `declared`，同時拿掉 `derived_from`（不合格範例 `declared-fact-with-derivation.json`）。
- 報告的 `facts` 只放 declared 的值，沒有宣告時是 null（第 3.2、3.3 節）。derived 的建議怎麼呈現，做引擎時再定（第 14.7 節第 3 項）。

### 14.5 範例

- 合格範例 2 個：`declared-operations.json` 是宣告的操作與對應，含以 `.` 分段的失敗種類、只寫 `path` 的對應，以及不宣告角色的對應；`scanner-suggestions.json` 是掃描器的建議，含人確認後改成 declared 的事實與對應。
- 不合格範例 14 個，每個只違反一個條件：

| 條件 | 不合格範例 |
|---|---|
| 事實表是封閉的，不收 S1 的別名 | `unknown-fact.json` |
| 沒有宣告的事實不列出，不寫 null | `null-fact-value.json` |
| 布林事實的值是布林 | `boolean-fact-as-string.json` |
| derived 要有 `derived_from`，declared 不能有 | `derived-fact-without-location.json`、`declared-fact-with-derivation.json`、`derived-binding-without-location.json` |
| 期間只用一個單位；值在定義的範圍內 | `time-limit-with-two-units.json`、`retention-outside-domain.json` |
| 操作至少有一個事實；操作 id 用 snake_case | `empty-facts.json`、`operation-id-uppercase.json` |
| 對應一定要選字串，而且只用一種方式；寫了 `column` 就要有 `line` | `binding-without-selector.json`、`binding-with-key-and-path.json`、`column-without-line.json` |
| key 不得含控制字元 | `control-character-in-key.json` |

- 範例中的操作、key、路徑與掃描器名稱都是示意，不對應任何真實專案，也不含 UI 例句。

### 14.6 JSON Schema 表達不了的條件

由讀取宣告檔的程式檢查：

- 對應的 `operation` 存在於 `operations`。
- 同一個字串只有一筆對應：`key` 不重複；`path`、`line`、`column` 的組合不重複。只寫 `path` 的對應與更細的對應重疊時怎麼處理，做引擎時定。
- `derived_from` 的路徑存在，行號在檔案範圍內。
- 事實之間的一致性，例如 `destructive` 為 false 卻宣告 `cascade` 為 true。v0 不檢查。

### 14.7 與 CF1 的關係，以及待擁有者決定的事

- CF1 用這個 schema 的事實名稱與值。事實名稱與 schema 欄位的對應、各事實適用的角色與字串、金標指南與掃描器，都在掃描器碰到試行 repo 之前寫進 prereg 並記雜湊（Phase 1 工作筆記（未公開）`p2-context-facts/prereg.md`；評估計畫第 8.2 節）。掃描器輸出的事實與對應都是 `derived`。
- [CF1](../research/experiments/cf1-context-facts-trial.md) 的輸出有 4/5 份通過驗證。另一份的 `operations` 是空物件，不符合至少一個操作的要求。試行依預先登錄保留原輸出計分，詳見 CF1 第 9 節 C3。

下列事項與第 13 節的表一起由擁有者決定：

| # | 問題 | 建議 | 期限 |
|---|---|---|---|
| 1 | 事實表 v0 的 8 個事實是否足夠；第 14.3 節不放的候選何時加入 | 照 v0；依 CF1 的結果與第一批缺少資訊層規則的需要再加，加的時候升次版本號 | Phase 2 寫規則資料之前 |
| 2 | 宣告檔的檔名、位置與載入方式 | 做 CLI 與專案設定時定 | Phase 3 |
| 3 | 引擎怎麼呈現 derived 的建議（報告的新欄位，或另一份清單） | 做引擎時定；一併決定沒有操作時是否省略輸出。在那之前報告只放 declared 的值 | Phase 3 |
