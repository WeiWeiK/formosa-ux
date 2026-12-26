# Phase 2 首批規則

- 日期：2026-12-17
- 狀態：擁有者已審閱（2026-12-17），決定見第 6 節。規則 ID 是正式 ID（第 2.3 節）。
- 資料：[data/rules/first-batch.json](../../data/rules/first-batch.json)（CC BY 4.0，`REUSE.toml`）。
- 範圍：擁有者核准的首批範圍。沿用 Schema 0.2.0，只收「角色已明確宣告、政策已定、來源授權清楚」的規則。不寫引擎、不做量測、不處理 Unihan 與 P5 的資料準備。

## 1. 怎麼挑

一條候選規則要同時符合三點才入選：

1. 政策已定：依據是 Accepted 的 ADR，或擁有者已決定的事項（D2 等）。
2. 角色：規則不讀角色（`roles` 為 null），或只在角色已宣告時執行（`min_role_source: declared`、`when_role_unknown: skip`）。
3. 來源：`sources` 只用 [sources.json](../research/sources.json) 已有的 id。例句全部原創，不取自量測語料。

嚴重度依 ADR 0005：字元層可以是 error；詞彙層最高 warning。profile 層沒有量測，依 Schema 的 error 門檻（第 4.4 節）最高 warning。

## 2. 入選規則（8 條）

| ID | 一句話 | 層 | 嚴重度 | 修正 | 依據 |
|---|---|---|---|---|---|
| FUX-CHAR-001 | 簡體專用字（F-min R1） | character | error | safe_autofix（多對一時給建議） | ADR 0005 第 1 點；ADR 0008 |
| FUX-CHAR-002 | GB2312 有、Big5 沒有的字（S2′，281 字） | character | error | suggest | ADR 0005 第 1 點 |
| FUX-CHAR-003 | 相容表意字與部首碼位（F-min R3） | character | error | safe_autofix | ADR 0005 第 1 點；ADR 0008 |
| FUX-LEX-001 | 用「么」「后」「于」寫出的簡化字形詞，附臺灣詞界保護 | lexical | warning | suggest | ADR 0005 第 2 點；roadmap Phase 2 第 4 項 |
| FUX-PROF-001 | 稱謂依 `address` 開關（formal：您），排除「迷你」 | profile | warning | suggest | ADR 0010 第 2、6 點；D2 |
| FUX-PROF-002 | 指示句前的「請」依 `please` 開關，只看已宣告的錯誤與驗證訊息 | profile | info | suggest | ADR 0010 第 2、3 點；D2 |
| FUX-PROF-003 | 已宣告標籤末尾的冒號寬度（含數字後） | profile | warning | suggest | ADR 0010 第 2 點；D2 |
| FUX-PROF-004 | 中文字後的冒號寬度，不分角色 | profile | warning | safe_autofix | ADR 0010 第 2 點；ADR 0008 |

每條都有理由、來源、正例、反例、邊界案例，以及帶預期結果（`expect`，部分加 `severity`）的範例。每條至少 5 個正例、5 個反例（AC-09）。範例共 104 個：正例 40、反例 40、邊界 24。

### 2.1 first_check_only（ADR 0013）

| 組 | 順序 | 嚴重度 | 理由 |
|---|---|---|---|
| 1 | FUX-CHAR-001 → FUX-CHAR-002 | error → error | R1 與 S2′ 有重疊，同一個字不報兩次 |
| 2 | FUX-PROF-003 → FUX-PROF-004 | warning → warning | 已宣告的標籤「姓名:」兩條都會命中，只保留較具體的標籤規則 |

兩組的嚴重度都不遞增。已知代價：組的作用範圍是整個字串（ADR 0013 第 2 點）。同一個字串同時有 R1 字與另一個只在 S2′ 的字時，S2′ 的發現要等 R1 的字修掉後才出現。

### 2.2 寫法上的取捨

- FUX-PROF-002 只看 `error_message` 與 `inline_validation` 兩種角色、固定的 7 個句首動詞，嚴重度 info。理由：formal 定的是「多半加」，依據是 Microsoft 指南與擁有者偏好，沒有產品量測（ADR 0010 第 3 點）。按鈕、選單不加「請」。
- FUX-PROF-001 的 `omit` 值標記明寫的「你」與「您」。ADR 0010 沒有定義 omit 的檢查方式，這是本文件的讀法，見第 6 節。
- FUX-LEX-001 的詞界保護只用自編清單。樂詞網臺灣欄能不能當可接受用法的權威仍待決定（O1），所以沒有用。
- FUX-CHAR-001 到 003 只定行為。字集資料（Unihan 版本、雜湊、排除理由）在第 3 步準備，見[字元層字集](charsets-unihan.md)；`detection.params` 的 `charset_file` 指向 `data/charsets/` 下的檔案。第 3 步也改寫了 7 個與字集不符的範例（該文件第 5 節）。
- 角色名稱用 E1 held-out 的名稱（第 4 節）。Schema 範例中的 `label`、`error`、`confirm` 只是示意，沒有沿用。

### 2.3 規則 ID

- 擁有者決定（2026-12-17）：正式 ID 在進入預設分支前指派；**已指派的 ID 永不重用**，規則廢止時保留 ID 並標記 `deprecated`（ADR 0002 第 3 點）。這個時點只適用正式的規則與用語資料；`FUX-DEMO-*` 保留給 Schema 範例，不算。
- 規則族縮寫：`CHAR`（字元層）、`LEX`（詞彙層）、`PROF`（profile 開關）。依 schemas-v0.md 第 6.3 節，縮寫分配後不改；規則換 `category` 時 ID 照舊。
- 本批原本暫編為 `FUX-DEMO-013` 到 `020`，只存在於未合併的分支，對照見 PR 說明。暫編 ID 不再使用。

## 3. 沒有入選的候選

| 候選 | 為什麼不寫成規則 | 擋在哪裡 |
|---|---|---|
| 缺少資訊的規則（不可復原、連帶刪除、能否重試等，S1 的 13 條） | 是否進 MVP 未定；CF1 建議延後 | O2 |
| 語氣、公文腔、行銷誇飾等角色層規則（S1 的 EMO、MKT、OFF、RED） | 只有原型與合成題的量測，沒有 ADR 定政策；角色清單也未定 | 第 4 節；需要新的提案。2026-12-26 補記：行銷腔與道歉的第一批見 [tone-rules.md](tone-rules.md) |
| 「！」、「之」、確認框標題問句、中英空格、泛用按鈕 | formal 的預設值待決 | ADR 0010 第 4 點，第 5 節 |
| 標點寬度（問號、驚嘆號、逗號等）、刪節號形式 | 不在 8 個開關內，要不要加開關未定 | schemas-v0.md 第 13 節第 4 項 |
| 全形英數、零寬字元、雙向控制字元 | ADR 0010 提到共同核心有「異常碼位等」，但沒有定範圍與嚴重度；S1 的全形英數是 warning | 需要擁有者確認範圍 |
| 同一專案內混用你／您（S1 CONS-001） | 跨字串一致性要引擎支援，ADR 0010 列為後續 | Phase 3 |
| 中國大陸用語詞表（G5 的 195 詞） | 詞表不進 repo；v2 要先在 P5 上重量（ADR 0005 第 9 點） | 用語資料工作。2026-12-26 補記：另寫了一份自編的小詞表（49 詞，info），與 G5 詞表無關，見 [china-terms.md](china-terms.md) |
| A 類詞（R2） | 不能當 error；當 warning 也要先做詞義規則或詞界保護 | ADR 0005 第 5 點 |

## 4. 角色詞彙

S1 原型有 24 個標準角色，其中 18 個是產品介面角色（ADR 0006）。完整的角色表在 Phase 0 工作筆記 `spikes/e1-rules/README.md`，不在 repo。擁有者 2026-12-17 先核准下列 10 個產品角色，其餘 8 個**待補**；`user_content`、`code` 是 repo 內能確定的非產品角色：

| 角色 | 類型 | 出處 |
|---|---|---|
| `button`、`page_title`、`navigation`、`form_label_help`、`inline_validation`、`error_message`、`success_toast`、`empty_state`、`destructive_confirm`、`permission_denied` | 產品介面角色（10/18） | [E1](../research/experiments/e1-ui-role-rules.md) 第 3.1 節；S1 接受 held-out 的角色原樣傳入（第 3.4 節 R1） |
| `user_content`、`code` | 非產品角色，永不檢查（2/6） | E1 第 3.3 節 |
| `marketing_copy`、`legal_text` | 非產品角色，語氣規則不執行，其他規則照常（2/6；2026-12-26 補上） | 擁有者決定（[tone-rules.md](tone-rules.md) 第 7 節第 2 題）；名稱是本專案取的，見 [china-terms.md](china-terms.md) 第 3.5 節 |

- 待補：另外 8 個產品角色與 4 個非產品角色，repo 中沒有名稱，之後補上。2026-12-26 補記：非產品角色補上 2 個，還有 2 個待補。
- 這 10 個名稱是 S1 的正式名稱還是別名，repo 中查不到（S1 有 243 個別名）。
- 本文件只用其中 4 個：`error_message`、`inline_validation`、`form_label_help`、`button`（最後一個只出現在邊界範例）。

## 5. formal 的五個待決開關

`data/profiles/formal.json` 沒有改：三個已定開關照舊，五個仍是 `pending`。擁有者 2026-12-17 決定**不採用下表的建議值**，五個開關維持未定。下表只保留出處與當時的建議，供日後決定時參考。

| 開關 | 標記一側的出處 | 允許一側的出處 | 建議（未採用，未定） | 理由與代價 |
|---|---|---|---|---|
| `exclamation` | S1 的 EMO-003（Phase 0 原型，不在 sources.json） | 8 個乾淨專案中 431 個字串使用（E1；sources.json 有各語料的 id，但 repo 沒有逐專案的分布） | `flag` | 與擁有者「專業、正式」的理由一致。代價：既有產品會出現大量發現；E1 建議不要預設開啟 |
| `zhi` | S1 的 OFF-002 | 8 個乾淨專案中 412 個字串使用，其中 Mastodon（`corpus-mastodon`）293 個；Mastodon 也是以「您」為主的產品 | `allow` | 「之」常見於正式語體，與 formal 的方向不衝突；標記它會讓以「您」為主的產品大量出現發現 |
| `confirm_title_question` | UIMC（`ui-microcopy`，沒有授權檔，只引用） | S1 不標記；UIMC 自己的文件與程式也不一致（ADR 0010） | `allow` | UIMC 在乾淨題上 17 個 error 有 16 個是問句標題，標記側在乾淨資料上誤報多 |
| `cjk_latin_space` | —（中英之間不加空格） | 加空格：第一輪比較的六份規範中四份明文要求（ADR 0010）；教育部手冊（`moe-punctuation-handbook`）與行政院手冊（`ey-document-manual-appendices`）沒有規定 | `require` | 主要瀏覽器的預設仍是 `no-autospace`（`mdn-browser-compat-data`、`w3c-css-text-4`），不加空格時畫面上沒有間距。瀏覽器改預設時要重議（風險 R18） |
| `generic_cta` | GOV.UK（`govuk-service-manual-ui-writing`） | Apple（`apple-hig-writing`） | `allow` | G16 #6 的子句是 CONTESTED，S1 也沒有這條規則 |

- 「四份明文要求」是哪四份，repo 只記數量，沒有逐份列出（ADR 0010 引用 Phase 0 工作筆記）。決定前若要逐份核對，需要擁有者提供 `verify/style-locale-content.md`。
- 上表的數字都來自 Phase 0 與 Phase 1，標籤出自單一模型家族，只當內部參考（D3）。

## 6. 擁有者的決定與待決事項

擁有者的決定（2026-12-17）：

| # | 問題 | 決定 |
|---|---|---|
| 1 | 角色詞彙 | 先核准第 4 節的 10 個產品角色；其餘 8 個待補 |
| 2 | formal 的五個開關 | 維持 pending，不採第 5 節的建議值 |
| 3 | R1 與 S2′ 放同一個 first_check_only 組 | 照本文件 |
| 4 | `please` 的適用範圍 | 照建議：2 個角色、7 個句首動詞、info |
| 5 | 正式 ID 的時點 | 進入預設分支前指派，已指派的 ID 永不重用（第 2.3 節） |

仍待決定（擁有者指示維持待決，本文件不替擁有者定）：

| # | 問題 | 建議 |
|---|---|---|
| 6 | `address` 的 `omit` 值怎麼檢查 | 標記明寫的「你」與「您」（FUX-PROF-001 目前的寫法） |
| 7 | R3 的部首對照依據的 Unicode 資料（`EquivalentUnifiedIdeograph.txt`）不在 sources.json | 由字集資料工作加入來源條目。2026-12-17 補記：第 3 步沒有加，部首先只標記、不替換，見[字元層字集](charsets-unihan.md)第 6 節第 2 題 |
| 8 | 標點寬度與刪節號要不要加開關（schemas-v0.md 第 13 節第 4 項） | 先不加；標點寬度另寫一份提案 |
| 9 | 共同核心的「異常碼位」範圍（全形英數、零寬字元、雙向控制字元）與嚴重度 | 需要另寫提案 |
| 10 | O1：樂詞網臺灣欄的地位 | 決定前，詞界保護只用自編清單（FUX-LEX-001 的做法） |

## 7. 驗證

- `python3 -I tools/validate_schemas.py`：87 個檔案、0 個失敗；`--self-test` 通過。
- `python3 -I tools/validate_schemas.py --schema rules data/rules/first-batch.json`：通過。
- `jsonschema` 4.19.2 `Draft202012Validator`（加 format checker）：四份 schema 自身合格；合格範例全數通過、不合格範例全數被拒，共 78 個；`formal.json` 與首批資料 0 個錯誤。
- 新增 2 個不合格範例，失敗位置與 `expected-failures.json` 一致：`safe-autofix-on-lexical-layer.json`、`address-without-omit-value.json`。
- 跨檔檢查（一次性的腳本，沒有放進 repo）：35 個來源引用都在 sources.json；profile 開關都在 `formal.json`；範例的開關值都在規則的值內；first_check_only 的 ID 都存在、不跨組重複、嚴重度不遞增；詞彙層沒有 error。
- AC-09：8/8 條規則都有至少 5 個正例、5 個反例（腳本計數）。
- 變異測試：把首批資料改壞 10 種（詞彙層改 error、profile 層無量測改 error、詞彙層與 `address` 用 safe_autofix、字元層加 profile、單一 ID 的組、沒有 pass 範例、正例預期 pass、冒號少一個值、讀角色卻沒有角色欄位），10/10 被 Schema 拒絕。
- 沒有跑：`reuse lint`（環境沒有安裝 reuse）；範例的 `expect` 沒有引擎可以執行，只檢查格式。

## 8. 已知限制

- 範例的預期結果還沒有被任何引擎執行過。Phase 3 的引擎要以這些範例做自我測試。
- `detection.params` 的格式還沒定（Schema 不檢查），本文件的參數名稱是暫定的。
- 沒有量測。字元層的 error 依據是 ADR 0005 的 Phase 0 數字，分母小。
