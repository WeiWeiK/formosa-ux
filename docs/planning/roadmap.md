# 分階段計畫（Phase 1–6）

- 狀態：提案（Proposed）。2026-12-17 依擁有者的決定更新（見第 1 節）。Phase 1 的閘門已達成。
- 證據日期：Phase 0 為 2026-12-16，Phase 1 補記為 2026-12-17。
- 相關文件：[MVP 範圍](mvp.md)、[擁有者的決定與待決事項](decisions-needed.md)、[ADR 索引](../adr/README.md)、[風險清單](../research/risks.md)、[假設清單](../research/assumptions.md)、[進度](../PROGRESS.md)。

> 引用說明：文中的 `verify/…`、`experiments/…`、`gaps/…`、`dossiers/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](requirements-summary.md)。方括號內是 95% 信賴區間。D1–D9、O1–O4 是 [decisions-needed.md](decisions-needed.md) 的編號。

## 1. 原則

- 階段名稱與各階段的產出，沿用 REQUIREMENTS §十七。
- §十七 允許依研究結果調整順序，但不能跳過必要的驗證、授權檢查與品質審查。本計畫有兩處調整，都依 Phase 0 的證據：
  - 擷取在 MVP 就包含 T3（只回報），不等到 Phase 4。原因是只做語系檔只能涵蓋 5/33 個 repo（`gaps/g12-census.md`）。
  - MCP 排在 Phase 4 的後段（在規則包匯出之前），原因是 2026-07-28 版規格有破壞性變更（`verify/integration-evaluation.md` A4）。
- 每個階段有一道閘門。閘門是可以檢查的條件，不是日期。沒通過就不進下一階段。
- Phase 0 沒有量過時程。本文件只引用 E1 報告的工作量估計，那是判斷，不是量測。
- 授權、重大架構、對外發布、付費服務、敏感資料傳輸、不可逆操作，都要先經擁有者確認（REQUIREMENTS §二十）。
- 2026-12-17 擁有者做了 D1、D2、D3、D4、D6、O4 的決定；O3 的 Phase 0 部分也依實際做法定案（[decisions-needed.md](decisions-needed.md)）。其中兩項縮小了計畫：
  - **D3 選 (c)，不出母語標註的預算。** 不對外宣稱品質：README、版本說明與套件中繼資料都不寫精確率、召回率或誤報率當作品質宣稱。Phase 0 的數字，以及日後只有同一模型家族標籤的數字，都只當內部參考，在摘要中標明。已發布的研究數字照舊保留，它們是附帶限制的量測，不是產品的品質宣稱。母語 benchmark 移到第 11 節的未排期項目。
  - **D4 選 (c)，先不做外部 LLM 實驗。** G4、G6、G7 都不跑，語意審查層不在路線上，也不為了實驗把專案內容送到其他模型服務（擁有者指派、在 repo 裡工作的開發 agent 不算在內）。要重新考慮，需擁有者另外明確同意。

## 2. 總覽

| 階段 | 重點 | 本階段內要做的擁有者決定（最晚時點見 decisions-needed 總表） | 閘門摘要 |
|---|---|---|---|
| Phase 0 研究與現況分析 | 研究已完成，見 [PROGRESS.md](../PROGRESS.md) | O3（推送允許清單）：Phase 0 部分已依實際做法定案 | 已達成：研究文件依允許清單併入 repo（commit a624fa3） |
| Phase 1 產品定義與架構設計 | 試行、設計與重標已完成 | O1、O2、編譯核心門檻與治理提案，見 [待決事項](decisions-needed.md) 第 13 節 | 第 4 節的 5/5 項已達成 |
| Phase 2 核心規範與資料 | 書面規範、規則、字集、用語、profile、Schema、測試 | `formal` 其他五個開關的預設值（Phase 2 依證據提出） | 每條規則有理由、來源、正反例與測試；error 規則都有誤報量測 |
| Phase 3 最小可執行核心（MVP） | CLI、擷取、報告、有限的安全修正 | —（D6 已決定做法；是否做編譯核心依閘門量測） | [mvp.md](mvp.md) 第 5 節的驗收條件全部通過；編譯核心的閘門量測完成 |
| Phase 4 既有 repo 與 AI 整合 | CI 格式、skill、其他擷取、選用的轉接器 | O3（線上測試 repo） | CI 格式在測試 repo 驗證過；跳脫測試通過 |
| Phase 5 評估與實際採用 | 內部迴歸評估、硬性失敗測試、效能實測、採用回饋 | D9 | 硬性失敗為 0；不對外宣稱品質，內部數字標明內部參考 |
| Phase 6 穩定化與開源發布 | 介面穩定、授權與安全審查、套件發布、治理 | D7、D8 | 商標檢查完成；REUSE 檢查通過；擁有者同意發布 |

## 3. Phase 0：研究與現況分析（已完成）

- §十七 要求的產出：研究報告、來源清單、比較矩陣、授權分析、功能缺口分析、潛在風險、尚未確認的假設。對應文件見 [docs/research/README.md](../research/README.md)。
- 另依 §二十 提出 MVP 範圍與本計畫。
- 做了什麼、沒做什麼，見 [PROGRESS.md](../PROGRESS.md)。
- 推送允許清單（O3）：Phase 0 的推送（commit a624fa3）只放了 `docs/` 下的文件、`AGENTS.md` 與更新後的 `README.md`。量測語料的字串、held-out 題目（包括 codex 字句的題目）、第三方 clone、G5 的中間層詞表，以及 G12 個人 repo 的代號對照，都留在工作筆記。O3 的 Phase 0 部分依這個做法定案；是否建立線上測試 repo 仍待決定（第 7 節）。

## 4. Phase 1：產品定義與架構設計

**目的**：把 Phase 0 的提案變成擁有者接受的決定，並補上會改變 MVP 範圍的小型試行。

**狀態**：2026-12-17，5/5 項閘門條件已達成。下列量測只供內部參考，標籤來自單一模型家族，沒有母語人工標註（D3）。

§十七 列的產出（使命、問題定義、目標使用者、使用情境、功能與非功能需求、範圍、Non-goals、MVP 定義、核心資料模型、技術棧比較、系統架構、整合策略、測試策略、開源治理策略、Roadmap、Acceptance Criteria），Phase 0 已經有草稿：[mvp.md](mvp.md)、本文件、ADR 0001–0012。

**主要工作**

1. **ADR 審查：已完成（2026-12-17）。** 擁有者接受了全部 12 份 ADR（O4）。0004、0010、0012 依 D6、D2、D1 的決定接受；其他 9 份照提案接受，擁有者的話是「照提案先接受，之後有意見再改」。ADR 列了替代方案、擁有者沒有明確選的地方，接受的是該 ADR 自己的建議。之後要改決策，依 [ADR 索引](../adr/README.md) 的規則寫一份新的 ADR 取代舊的。
2. **授權（D1）：已完成（2026-12-17）。** 擁有者選方案 C，ADR 0012 改為 Accepted：程式碼與 JSON Schema 檔採 MIT。書面規範與規則、用語資料用 CC BY 4.0；評估語料只在 100% 原創時用 CC0 1.0；用 REUSE 3.3 管理。`LICENSES/` 與 `REUSE.toml` 已加上；`reuse lint` 現在在本機執行，有 CI 之後放進 CI。這個決定在接受任何外部 PR 之前做出；之後若要把 MIT 改成 Apache-2.0，仍要所有既有貢獻者同意（`verify/licences.md` C13）。細節見 [licensing.md](../research/licensing.md) 第 2.4、2.5 節。
3. **預設 profile（D2）：已決定（2026-12-17），已重標。**
   - 擁有者選 ADR 0010 的方案 B（一個具名的預設）。預設 profile 是 `formal`（顯示名稱「正式」）：稱謂用「您」；祈使句前多半加「請」；UI 冒號用全形。名稱取自慣例，不取自任何公司。證據見 ADR 0010；擁有者的理由是平台上的文字要讀起來專業、正式。
   - 其他五個開關（「！」、「之」、確認框標題用問句、中英空格、「繼續／開始使用」這類泛用按鈕）的預設值，Phase 2 寫 profile 資料時依證據提出，現在不選。
   - `formal` 不是「臺灣標準」，也不代表 Formosa 認定的對錯。專案可以換 profile；「你」或省略主詞的一側也保留為 profile。
   - [E1 第 11 節](../research/experiments/e1-ui-role-rules.md)記錄依 `formal` 重標與重算的過程。兩份標籤都觸發 prereg 第 4.2 節的作廢規則。擁有者[事後決定保留](internal-eval-plan-freeze.md)，只供內部參考。待定開關在 Phase 2 決定後另算。
4. **情境事實試行已查核。** [CF1](../research/experiments/cf1-context-facts-trial.md) 在 5 個 repo 試用[情境事實 schema](schemas-v0.md)（第 14 節）。兩個 repo 的技術棧重疊。O2 涉及的三種事實都要人工宣告，建議缺資訊規則延後到 MVP 之後。團隊是否願意手填仍未知。
5. **內部開發集計畫已凍結。** [計畫](internal-eval-plan.md)與[凍結紀錄](internal-eval-plan-freeze.md)規定資料隔離、標籤來源、樣本數、判定與預先登錄。只用於規則開發與迴歸測試（D3、ADR 0011）。
6. **G12、V11 已依擁有者決定做同模型盲重標。** [G12 第 11 節](../research/experiments/g12-extraction-census.md)只報重測一致度。EXCL 的非 UI 比例不穩。第二位人類標註者仍未排期。跨模型重標尚未執行，須先核准計畫修訂並另寫 prereg。
7. **[Schema v0](schemas-v0.md) 已加入。** 報告、規則資料、profile、情境事實都有範例與標準函式庫驗證工具。擁有者已確認 JSON Schema 檔採 MIT，範例及 profile 資料採 CC BY 4.0。
8. **[編譯核心閘門](compiled-core-gate.md)已提案。** 安裝阻力、速度與擷取需求的門檻待擁有者確認，Phase 3 結束時量測（ADR 0004）。
9. **使用者需求（G15）未執行。** 是否訪談 5–8 個臺灣產品團隊或做問卷，待擁有者同意。
10. **[治理清單](governance.md)已完成。** 列出 §十五 各文件與流程的先後順序。貢獻者條款仍是提案。
11. codex 題目的處理（D5，仍待決）。D3 選 (c) 之後，公開 E1 題目已經不是任何對外品質宣稱的前提，這一項的優先度因此降低。推送允許清單（O3）的 Phase 0 部分已定案，見第 3 節；線上測試 repo 仍待決定（第 7 節）。

**閘門**

- ADR 0012（授權）為 Accepted。2026-12-17 已達成。
- ADR 0001–0011 都有結論：Accepted、修改後 Accepted，或 Rejected 並寫明理由。2026-12-17 已達成：全部 Accepted。
- 已達成。[凍結紀錄](internal-eval-plan-freeze.md)已記下 SHA-256 `daa4652a…c8b8`（commit `7c4bbac`）。
- 已達成。[CF1 書面結果](../research/experiments/cf1-context-facts-trial.md)列出判定、偏離與查核結果。
- 推送允許清單（O3）：Phase 0 部分已依 commit a624fa3 的實際做法定案（第 3 節）。

## 5. Phase 2：核心規範與資料

**目的**：寫出原創的書面規範與結構化資料。品質優先於規則數量（§十七）。

**主要工作**

1. 書面規範，全部原創。
   - G16 查核的 21 個組織中，9 個至少有一份可改編的文件（GOV.UK、Microsoft、Vercel、Ant Design、IBM、GitLab、Twilio、Red Hat、ByteDance Semi），9 個只能引用，3 個授權不明（SAP、Canada.ca、GNOME）（`gaps/g16-principles.md`）。
   - 只能引用的來源，只寫原則名稱、章節與出處，不改寫原文。
   - 教育部標點符號手冊是 CC BY-NC-ND 2.5 TW，只能寫章節名稱與連結。WCAG 只引用成功準則編號（`verify/licences.md`）。
   - 可用 n-gram 重疊檢查確認沒有照抄（round 1 假設，未測）。
2. 結構化規則：每條規則都有 ID、理由、來源、正例、反例、邊界案例、測試（[mvp.md](mvp.md) 第 6.1 節）。
   - 2026-12-17：第 1 步以原創範例試寫，S1 的 `first_check_only` 以選填欄位提案（Schema 0.2.0，[ADR 0013](../adr/0013-first-check-only-and-rule-suppression.md) Accepted）。
   - 2026-12-17：第 2 步寫出[首批規則](phase2-first-rules.md) 8 條，指派正式 ID（已指派的 ID 永不重用）；先核准 10/18 個產品角色，其餘待補。
   - 2026-12-26：[語氣規則第一批](tone-rules.md) 4 條（`FUX-MKT-001`、`002`，`FUX-EMO-001`、`002`）：行銷腔與不必要的道歉，只比對固定詞句，info，不讓檢查失敗。沒有量測；擁有者 2026-12-26 同意合併，7 題都照建議（該文件第 7 節）。公文腔、冗詞與需要上下文的語氣判斷還沒做。
   - 2026-12-26：[語氣規則第二批](tone-rules.md)（第 8 節）：擴充 `FUX-MKT-001`、`002`，新增 `FUX-MKT-003` 空泛的商業術語（「賦能」「一站式解決方案」「無縫整合」等 13 個詞），info。有事實性用法的詞（「一站式服務」「無縫」「解決方案」）不收。擁有者 2026-12-26 同意，5 題都照建議（該文件第 8.6 節）。
3. 字元層：R1、S2′、R3，附 Unihan 版本、雜湊與排除理由（ADR 0005）。
   - 2026-12-17：[字元層字集](charsets-unihan.md)由 Unihan 18.0.0 產生並可重現（R1 1,903、S2′ 281、R3 1,002 字加 2 個部首區塊）。還沒做：P5 上的誤報量測；R1 替換字的臺灣字形覆寫、部首的替換字（該文件第 6 節）。
   - 2026-12-26：[檢查器預覽版](engine-preview.md)已能執行這三條規則；P5 量測接著用它來做（第 6 節的順序調整）。
   - 2026-12-26：[開源語料量測](../research/experiments/oss-fp-measurement.md)：用 G5 的 commit 重建 P5（56,296 個字串，AOSP 與 PDIS 的範圍是推測），三條共 30 次命中全是真問題，0 誤報，每萬字串的單尾 95% 上界 0.53。R3 第一次在 P5 上跑，2 次命中。S2′ 定義外的 193 字命中 6 個字串，其中 2 個是正當用法，維持不收。
4. 詞彙層：
   - 只出 warning／info。先做有英文原文的詞義規則與臺灣詞界保護。
   - 2026-12-26：[中國用語第一批](china-terms.md) `FUX-LEX-002`：49 個用正體字寫出的中國大陸用語，只收在臺灣介面文字中幾乎沒有別的意思的詞，附臺灣詞界保護，info。有歧義的詞（「項目」「文件」「信息」等）要等英文原文的詞義規則。沒有量測；擁有者 2026-12-26 同意合併，7 題都照建議，ADR 0005 第 9 點不套用在這份小詞表，之後再補量（該文件第 7 節）。
   - G5 漏抓的主因是詞表沒有收錄，例子包括開發工具類詞彙，以及用 Big5 合法字代替的簡體寫法（例如以「么」「后」「于」代替「麼」「後」「於」）（`gaps/g5-lexical-middle.md`）。這兩類要補。
   - 2026-12-26：[開源語料量測](../research/experiments/oss-fp-measurement.md)量了 `FUX-LEX-002`：32 筆發現 TP 9、FP 1、UN 22；誤報「公民黑客」已加詞界保護（規則資料 0.4.1）。UN 多是「字符」譯 glyph，要等英文原文的詞義規則。每詞的機會數仍然太少。
   - 2026-12-27：依擁有者決定，`FUX-LEX-002` 移出「字符」（「字符串」維持），`FUX-LEX-001` 加「什麽」這類「麽」字寫法（規則資料 0.5.0）。同一批語料重跑，`FUX-LEX-002` 31 → 12 筆、`FUX-LEX-001` 0 → 3 筆，是樣本內數字（[開源語料量測](../research/experiments/oss-fp-measurement.md)第 9.5 節）。
   - 每個詞都要在 P5 上量誤報。若要讓 A 類詞進 error，要另外從 UI 以外的臺灣文字（文件、版本說明）蒐集 ≥ 299 個正確用法機會（`verify/integration-evaluation.md` D2）。
5. Profile：把有爭議的慣例做成開關（ADR 0010）。預設 profile 是 `formal`（D2）；其他五個開關的預設值在這裡依證據提出。「你」或省略主詞的一側也做成 profile。文件寫明每個開關兩邊的出處，不稱任何一邊為臺灣標準（ADR 0010）。
6. UI 情境分類：從原型的 24 個標準角色出發（其中 18 個是產品介面角色）。
7. 不應被標記的語料 P5：只用寬鬆授權來源。原本要請母語人士抽查（`verify/critic.md` G10），D3 選 (c) 之後不在計畫內；已知的真漏字要先標出來，例如 S2′ 命中的 23 個字串。G5 用的組成是 VS Code zh-hant（MIT）30,017、AOSP（Apache-2.0）6,273、Cloudscape（Apache-2.0，要附 NOTICE）336、Common Voice zh-TW 句子（CC0 1.0；`taipei_city_gov.txt` 的原始來源授權未查）18,835、PDIS 設計系統（MIT）770，去重後 55,868 個字串（`gaps/g5-lexical-middle.md`）。這份語料以開發工具、行動系統與一般句子為主，電商與金融用語幾乎沒有機會數。
   - 2026-12-26：依 G5 的 commit 重建，另加 5 個寬鬆授權的開源專案（電商、內容發布、繪圖、API 工具、視訊會議），見[開源語料量測](../research/experiments/oss-fp-measurement.md)。稱謂與語氣規則的 44 筆確定誤報全部出自 Common Voice 的一般句子，所以建議這兩類規則只在介面語系檔上量（待擁有者決定）。
8. 通用 AI agent 使用方式：AGENTS.md 片段的內容（15 行以內）。

**閘門**

- 每條規則都有理由、來源、正反例與測試，Schema 驗證通過。
- 字元層在 P5 上 0 誤報。
- 每條 error 規則都有機會數、誤報數與區間；沒有詞彙規則是 error。
- 授權檢查：沒有照抄受限來源的文字、清單或例句。

**工作量**：E1 報告估計，把原型擴充成在新的封存 held-out 上達標的規則集 v0.2，約 6.5–10 人週，人力是一位工程師加一位兼任的母語內容設計師（判斷，不是量測；明細見 [mvp.md](mvp.md) 第 8 節）。這個估計包含 2–3 人週的母語 held-out，也假設有一位兼任的母語內容設計師。D3 選 (c) 之後，前者不在計畫內，後者目前也沒有安排。Phase 0 沒有估沒有母語人力時的工作量，所以這個數字只能當參考。

## 6. Phase 3：最小可執行核心（MVP）

**目的**：做出真的能執行的核心（§十七）。範圍見 [mvp.md](mvp.md)。

**順序調整（2026-12-26）**：Phase 2 的閘門還沒過，先做了本階段第 1、2、3、7 項的一部分：[檢查器預覽版](engine-preview.md)。理由是 Phase 2 閘門的「字元層在 P5 上 0 誤報」要有能執行規則的引擎才能量，首批規則的範例也還沒被引擎跑過。預覽版原本只執行首批 8 條規則，2026-12-26 加上[語氣規則](tone-rules.md) 5 條（第一批 4 條、第二批 1 條）與[中國用語第一批](china-terms.md) 1 條；擷取只有 JSON、JSONL 與 T3；沒有 T2、其他語系檔格式、`--changed`、安全修正與效能測試。Phase 2 與 Phase 3 的閘門都還沒過。接下來先回到 Phase 2：用預覽版的引擎做 P5 量測，再擴充詞彙層。2026-12-26 已做 P5 與開源專案的量測（[開源語料量測](../research/experiments/oss-fp-measurement.md)）。2026-12-27：T3 不再檢查 `console.*` 呼叫的引數，略過數目寫在終端機摘要（[engine-preview.md](engine-preview.md) 第 3.2 節）。

**主要工作**

1. 規則載入與 Schema 驗證。
2. 確定性檢查：字元層、詞彙層 warning／info、語氣與文字規則、profile 開關。
3. 情境輸入：JSONL 直接輸入；角色來源分級（ADR 0006）。CF1 建議延後缺資訊規則，待擁有者決定（O2）。
4. 擷取：T1 依序做 JSON、Rails YAML、Android `strings.xml`、Laravel `lang/` PHP、`.xcstrings`／`.strings`；接著 T2 範本文字節點；T3 只回報。預設排除測試路徑，位移統一單位（ADR 0007）。
5. 結構化診斷：JSON 報告、JSON Schema、結束碼、`--changed`、字串消失的偵測（ADR 0008、0009）。
6. 安全修正：只限字元層與排版開關；parser 定位的區段替換，加獨立的結構比對器（ADR 0008）。
7. CLI 與 AGENTS.md 片段。
8. 單元測試、整合測試、效能測試。

**閘門**

- [mvp.md](mvp.md) 第 5 節的驗收條件全部通過。
- 編譯核心的閘門：依 Phase 1 寫下的項目量測安裝摩擦、速度與擷取需求。做法已由 D6 決定（2026-12-17，ADR 0004 Accepted）：MVP 參考引擎用 Python 標準函式庫，規則資料與 JSON Schema 當作與語言無關的介面，Phase 3 之後依這道閘門決定是否做編譯核心。量測結果若要改變 ADR 0004，寫一份新的 ADR；不需要改，就在 [PROGRESS.md](../PROGRESS.md) 記錄理由（[ADR 索引](../adr/README.md) 的規則）。

## 7. Phase 4：既有 repo 與 AI 整合

**目的**：讓既有 repo 與 AI agent 低成本接入。依實際需求逐步加（§十七）。

**主要工作（大致依觸及範圍與維護成本排序）**

1. CI 原生格式（ADR 0009）：
   - GitHub workflow command annotation：每個 step 每類最多 10 個，每個 job 最多 50 個。訊息要跳脫 `%`、CR、LF，屬性另外跳脫 `:` 與 `,`。完整清單寫進 job summary（每個 step 上限 1 MiB）（`verify/integration-evaluation.md` A5）。
   - GitLab Code Quality：MR 報告靠目標分支上的 baseline 判斷新舊問題，所以目標分支也要跑 Formosa 的 job。沒有 baseline 時的行為，文件沒寫（UNKNOWN），要實測（A7）。
   - SARIF 2.1.0：gzip 後 10 MB；每個 run 最多 25,000 個 result，只保留嚴重度最高的 5,000 個；GitHub code scanning 只在公開 repo，或啟用 Code Security 的 Team／Enterprise 組織 repo 可用（A6）。
2. 薄 skill：同一份放在 `.agents/skills/` 與 `.claude/skills/`。Claude Code 只讀 `.claude/skills/`；Gemini CLI、Junie、Zed 只在受信任的專案或 worktree 載入（A1）。描述要短、以英文開頭：Codex 估算中文描述每字的成本約是英文的 3 倍，Claude Code 超出預算時先拿掉最少被叫用的 skill 的描述（E4）。D4 選 (c)，G6 不做：skill 只當建議性的整合，對生成品質的效果沒有證據。
3. pre-commit hook 設定檔。round 1 估計約 10 行（`dossiers/agent-ci-integration.md`）。
4. 擷取擴充：T2 的其他位置（UI sink、範本屬性、i18n 呼叫）。這些在 33 個 repo 中只有 1–2 個占該 repo 候選的 ≥ 20%（`gaps/g12-census.md`）。
5. 跨頁面術語一致性：專案 glossary 的偏好詞與避用詞。
6. 選用的 zhtw-mcp 轉接器（ADR 0005）：
   - 使用者自行安裝，不內附，不擋 CI，報告記錄 binary 的 sha256。
   - 執行時設定 `ZHTW_NO_NETWORK=1`，快取放暫存目錄，只取 cross_strait 與 confusable 兩類（`experiments/e2-lexical.md`）。
   - 只用 JSON 內容或加 `--dry-run` 呼叫，絕不直接對使用者的檔案執行：它的 `lint` 不加 `--fix` 也會就地改寫非 JSON 檔，包括把「游標」錯改成「遊標」（`verify/competitors-lexical.md`）。
7. 語意審查：不在路線上。D4 選 (c)，G7 不做（`verify/critic.md`）；要重新考慮，需擁有者另外明確同意。
8. MCP server：等規格穩定後，做成 CLI 的薄包裝。
9. 規則包匯出：Vale 套件（不能用預設的 word 樣板，否則漏掉漢字，`verify/engines-extraction.md` V1）、Weblate 自訂檢查、Crowdin Enterprise 自訂 QA，以及當作 AI QA 的風格指南輸入。13 個 TMS／CAT 中，能承載依角色規則的只有這兩個平台：2/13 = 0.154 [0.019, 0.454]（`gaps/g11-competitors.md`）。匯出檔的授權還沒定（D1 留下的邊界問題），加入第一個匯出檔時決定，記在 ADR 0012。

**閘門**

- 跳脫測試：含 `::error`、`::stop-commands::` 字樣的字串不會偽造或停用 annotation。可在本機容器測，不需要線上 repo。
- CI 格式在線上測試 repo 驗證過（annotation 上限、CJK 顯示、SARIF 上傳、GitLab 沒有 baseline 時的行為）。建立線上測試 repo 要擁有者同意（O3）。
- skill 與 AGENTS.md 片段只當建議性的整合，不宣稱能改善生成品質（D4 選 (c)，沒有 G6 的證據）。

## 8. Phase 5：評估與實際採用

**目的**：用可重現的內部量測檢查品質與迴歸，再談採用。D3 選 (c)：不對外宣稱品質，本階段不發布公開 benchmark。

**主要工作**

1. 內部迴歸評估（ADR 0011）：
   - 依 Phase 1 凍結的內部開發集計畫量測。數字只當內部參考，在摘要中標明，並寫明標籤來源。
   - 不應被標記的語料 P5 若要公開，附各自的授權與 NOTICE。
   - 內部影子語料（copyleft 與自訂授權，占 Phase 0 乾淨層的 92.9%）只在測試時依固定 commit 下載，不入庫，只公布彙總數字（D9）。
   - 授權方案 C 已採用（D1）：100% 原創的評估語料用 CC0 1.0；含第三方字串或樂詞網衍生內容的檔案不能用 CC0（`verify/licences.md` C13）。
2. 母語人工評估：不在計畫內（D3 選 (c)），移到第 11 節。round 1 的評估設計留作有預算時的參考：至少兩位臺灣母語標註者，建議 3 位，其中至少 1 位是專業在地化人員或 UX writer，並以 Krippendorff's α 校準（`dossiers/nlp-context-and-evaluation.md` §6.5）。
3. 硬性失敗條件，任一成立該項就失敗，不能用其他分數抵銷：必要資訊遺失、風險描述錯誤、程式碼被破壞（REQUIREMENTS §十二）。round 1 的評估設計列了 10 條（HF1–HF10）（`dossiers/nlp-context-and-evaluation.md` §6.3）。
4. 跨模型測試：不做。D4 選 (c)，G4、G6、G7 都不跑；要重新考慮，需擁有者另外明確同意（第 11 節）。
5. LLM judge：目前不用。round 1 的條件是每個類別先有 ≥ 200 項人工裁決資料才能用，而且不得裁定 HF3–HF5：風險或安全資訊被刪除或弱化、語意反轉或事實錯誤、憑空加入能力宣稱（`dossiers/nlp-context-and-evaluation.md` §6.3、§6.7）。D3 選 (c) 之後沒有這些人工裁決資料；用外部模型也受 D4 限制。外部證據顯示中文的 LLM 審查很弱：AMTA 2026 的遊戲 LQA 中，中文漏掉 77.2% 的 bug，CJK 平均 F1 0.466（`verify/integration-evaluation.md`）。
6. 效能測試：在大於 26.3 MB 的 repo 與 monorepo 上實測。
7. 誤報分析、使用者回饋流程、規則迴歸測試、實際專案整合範例、文件改善。

**閘門**

- 不對外宣稱品質（D3）：README、版本說明與套件中繼資料都不寫精確率、召回率或誤報率當作品質宣稱。原本的閘門「母語標註的新 held-out 結果公開」移到第 11 節。
- 結構保護集與硬性失敗條件：0 次硬性失敗。
- 每份內部評估報告都附規則版本、語料 commit 與標籤來源（`dossiers/nlp-context-and-evaluation.md` §6.4）。

## 9. Phase 6：穩定化與開源發布

**目的**：讓第三方可以長期依賴。

**主要工作**

1. 公開介面穩定化：規則 ID 不重複使用；報告 Schema 加 `schemaVersion`，欄位只增不改；CLI 參數；語意化版本；相容性與遷移政策。
2. 安全檢查：不可信輸入的處理、輸出跳脫、檢查期間不連網、相依套件釘版。round 1 建議 skill 以 tag 或 SHA 釘選、release 不可變並附 attestation（`dossiers/agent-ci-integration.md`）。
3. 授權審查：REUSE 3.3 的 `LICENSES/` 與 `REUSE.toml` 已在 2026-12-17 加上（D1），發布前確認新加的檔案都有標示；樂詞網資料的 OGDL 三段式顯名由程式產生；SOURCES.md 以授權檔為準，不以套件中繼資料為準，因為好幾個來源兩者不一致（`verify/licences.md`）。
4. 套件發布：發布前重查名稱；不得使用 `formosa-mcp` 或 `formosa-humanizer`；先完成商標檢查（D7）。第一個發布通路（PyPI、npm、單一執行檔或只放原始碼）還沒決定，D6 沒有包含這一項（ADR 0004）。套件中繼資料不寫品質宣稱（D3）。
5. 文件：繁體中文為主，英文文件降低國際開發者的接入門檻（§十五）。
6. 社群治理：§十五 的文件與流程。
7. 長期維護計畫：
   - E1 報告估計，活躍專案每月約 1–2 天處理誤報回報與詞表更新（判斷）。
   - 每次發行跑一次內部迴歸評估，數字只當內部參考（D3）。原本「每次發行在封存的 held-out 上量一次」指的是母語 held-out，已移到第 11 節。
   - 追蹤會變的來源：行政院《文書處理相關釋例》、HackMD 上的 l10n.tw（每次引用記 sha256 與日期）、瀏覽器 `text-autospace` 的預設值（`verify/style-locale-content.md`）。

**閘門**

- 商標檢查完成（D7）。
- 授權審查與 `reuse lint` 通過。
- 安全檢查有書面紀錄。
- 擁有者同意對外發布（REQUIREMENTS §二十）。

## 10. 什麼情況要回頭改計畫

| 觸發條件 | 要重看的決定 |
|---|---|
| 出現母語標註的預算（D3 重新打開） | 第 11 節的母語 benchmark、第二位標註者與 P5 的母語抽查；ADR 0011；是否能對外宣稱品質 |
| 擁有者另外明確同意外部 LLM 實驗（D4 重新打開） | 是否排入 G4、G6、G7；規則族的先後、CI 阻擋門檻、skill 的定位、語意審查（ADR 0009、0011） |
| 兩位以上母語審稿人判 zhtw-mcp 在乾淨文字上的誤報 ≤ 10%（D3 選 (c)，目前沒有安排） | ADR 0005。這只改變 T1（乾淨層誤報占比）的結論，乾淨層的定義也要重新檢討；T2（乾淨層標記率 2.84%，門檻 0.5%）仍不通過。要上游修改後 T1 與 T2 都通過，才重新考慮預設後端（`experiments/e2-lexical.md` §5.3） |
| 母語標註讓 E1 的判定由 PARTIAL 變成 PASS 或 FAIL（同上，目前沒有安排） | MVP 的語氣規則範圍、ADR 0011 |
| 情境事實試行失敗（事實拿不到，或團隊不願意填） | 缺資訊規則延後；差異化說法要改（ADR 0001、0006） |
| 有臺灣使用者或產品團隊對稱謂、冒號等的偏好資料 | 預設 profile `formal`（ADR 0010） |
| 瀏覽器把 `text-autospace` 預設改為 normal | 中英空格的 profile 預設（ADR 0010） |
| MCP 規格穩定 | 是否提前做 MCP |
| 大於 26.3 MB 的 repo 超過效能門檻 | 增量模式或編譯核心（ADR 0004） |
| ui-microcopy 加上授權，或有競品內建 zh-TW 依角色檢查 | 定位與差異化（ADR 0001） |

## 11. 未排期的項目

這些項目不在 Phase 1–6 的計畫內，條件成立時才重新排入。

| 項目 | 為什麼沒排 | 什麼時候重新打開 |
|---|---|---|
| 母語 benchmark：500 則以上的新 held-out，由至少兩位臺灣母語內容設計師各自撰寫與標註，裁決後報 κ 或 α（`experiments/e1-eval.md` §14）；用母語標註重標既有材料：held-out 360 題、E2 的 100 筆乾淨層樣本、E1 真實語料的 100 筆、UIMC 比較的爭議題（`verify/critic.md` G1） | D3 選 (c)，不出預算 | 有預算時 |
| 第二位標註者重查 G12 的擷取標籤與 key 角色標籤 | 同模型盲重標已做，仍缺獨立的人類標註者（D3） | 有預算或人力時，先問擁有者 |
| P5 的母語抽查（`verify/critic.md` G10） | D3 選 (c)，不出預算 | 有預算時 |
| 對外的品質宣稱 | D3 選 (c)；沒有母語 benchmark | 母語 benchmark 有結果之後 |
| G4、G6、G7 外部 LLM 實驗（`verify/critic.md`） | D4 選 (c) | 擁有者另外明確同意時 |
| 語意審查層 | D4 選 (c)；G7 沒做，沒有證據 | 同上 |
