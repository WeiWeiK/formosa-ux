# 分階段計畫（Phase 1–6）

- 狀態：提案（Proposed）。2026-12-17 依擁有者的決定更新（見第 1 節）。Phase 1 還沒開始，等擁有者通知才開始。
- 證據日期：2026-12-16。決定日期：2026-12-17。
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
| Phase 1 產品定義與架構設計 | 情境事實試行、內部開發集計畫、Schema v0。還沒開始，等擁有者說開始 | 已決定（2026-12-17）：D1、D2、D3、D6、O4。仍待決：D5；O1 的一部分（樂詞網臺灣欄能否當可接受用法的權威）；O2 的一部分（缺資訊規則是否進 MVP、CI 原生格式放在哪個階段） | ADR 0012 為 Accepted、全部 ADR 有結論（2026-12-17 已達成）；內部開發集計畫凍結；事實試行有書面結果 |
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

**狀態**：還沒開始，等擁有者通知才開始（2026-12-17）。下面第 1、2 項，以及第 3 項的決定，是擁有者在 2026-12-17 做的；其他項目都還沒動。

§十七 列的產出（使命、問題定義、目標使用者、使用情境、功能與非功能需求、範圍、Non-goals、MVP 定義、核心資料模型、技術棧比較、系統架構、整合策略、測試策略、開源治理策略、Roadmap、Acceptance Criteria），Phase 0 已經有草稿：[mvp.md](mvp.md)、本文件、ADR 0001–0012。

**主要工作**

1. **ADR 審查：已完成（2026-12-17）。** 擁有者接受了全部 12 份 ADR（O4）。0004、0010、0012 依 D6、D2、D1 的決定接受；其他 9 份照提案接受，擁有者的話是「照提案先接受，之後有意見再改」。ADR 列了替代方案、擁有者沒有明確選的地方，接受的是該 ADR 自己的建議。之後要改決策，依 [ADR 索引](../adr/README.md) 的規則寫一份新的 ADR 取代舊的。
2. **授權（D1）：已完成（2026-12-17）。** 擁有者選方案 C，ADR 0012 改為 Accepted：程式碼維持 MIT；書面規範與規則、用語資料用 CC BY 4.0；評估語料只在 100% 原創時用 CC0 1.0；用 REUSE 3.3 管理。`LICENSES/` 與 `REUSE.toml` 已加上；`reuse lint` 現在在本機執行，有 CI 之後放進 CI。這個決定在接受任何外部 PR 之前做出；之後若要把 MIT 改成 Apache-2.0，仍要所有既有貢獻者同意（`verify/licences.md` C13）。細節見 [licensing.md](../research/licensing.md) 第 2.4、2.5 節。
3. **預設 profile（D2）：已決定（2026-12-17），重標還沒做。**
   - 擁有者選 ADR 0010 的方案 B（一個具名的預設）。預設 profile 是 `formal`（顯示名稱「正式」）：稱謂用「您」；祈使句前多半加「請」；UI 冒號用全形。名稱取自慣例，不取自任何公司。證據見 ADR 0010；擁有者的理由是平台上的文字要讀起來專業、正式。
   - 其他五個開關（「！」、「之」、確認框標題用問句、中英空格、「繼續／開始使用」這類泛用按鈕）的預設值，Phase 2 寫 profile 資料時依證據提出，現在不選。
   - `formal` 不是「臺灣標準」，也不代表 Formosa 認定的對錯。專案可以換 profile；「你」或省略主詞的一側也保留為 profile。
   - 待做：依 `formal` 重標 held-out 中依 profile 而定的 40 題與受影響的正確題，再用模型標籤重算 E1 與 UIMC 的比較。結果只供內部參考（D3；`verify/critic.md` G2）。其中中英間距的 18 題與 UIMC 標記的 16 題問句標題，要等 Phase 2 提出對應開關的預設值（ADR 0010）。
4. 情境事實 schema v0 與試行（`verify/critic.md` G3）：
   - 選 3–5 個不同技術棧的真實 repo，試著從元件 props、設計系統元件、API 名稱推出事實，量涵蓋率與精確度；
   - 或定出標註格式，找 1–2 個團隊試填。
   - 結果決定缺資訊規則是否進 MVP（O2）。
5. 內部開發集計畫（ADR 0011）。D3 選 (c) 之後，原本的評估計畫改成這一項：
   - 用途只限迴歸測試與規則開發。量出來的數字只當內部參考，在摘要中標明，不寫成對外的品質宣稱。
   - 每個數字寫明標籤來源。沒有母語標註者，標籤會來自同一個模型家族，κ 只是重測一致度。
   - 寫規則用的資料與量測用的資料分開；用同一份資料校正又量測的數字標為「樣本內」（ADR 0011）。
   - 樣本數照 ADR 0011 的表規劃，用在內部判斷，例如規則能不能升為 error。每類召回要報 ±10pp，至少 104 個正例；某條規則的誤報率要說 ≤ 1%，要 299 個正確用法機會且 0 誤報（`verify/integration-evaluation.md` C1、C2）。
   - 評估程式的標籤要與規則定義分開。round 1 的評估腳本曾把某個詞的標籤寫死，讓該列的精確率與召回率依構造等於 1.000（`verify/integration-evaluation.md` D1）。
   - 母語撰寫與標註的新 held-out（500 則以上，至少兩位臺灣母語內容設計師，`experiments/e1-eval.md` §14）不在計畫內，移到第 11 節。
6. **第二位標註者重查：先不排。** 原本要請第二位標註者盲標重查 G12 的擷取標籤與 key 角色標籤。這要另一位人類標註者。D3 只決定了母語標註的預算，沒有提到這一項；比照 D3 選 (c)，先不排，要做時先問擁有者（推論）。用同一模型家族再標一次，量到的仍是重測一致度，不能取代第二位標註者。所以 G12 的這些標籤仍只有一位標註者，κ 不是不同標註者之間的一致度，相關數字只當內部參考（`gaps/g12-census.md`、`verify/engines-extraction.md`）。這一項列在第 11 節的未排期項目。
7. 報告 JSON Schema v0 與規則資料 Schema v0（[mvp.md](mvp.md) 第 6 節）。JSON Schema 檔的授權還沒定（D1 留下的邊界問題）；第一個 Schema 檔加進 repo 時決定，記在 ADR 0012。
8. 寫下 Phase 3 結束時「是否做編譯核心」的量測項目與門檻：安裝摩擦、速度、擷取需求（ADR 0004）。D6 已採用這個做法（2026-12-17）；門檻的數字由擁有者在這一步確認（ADR 0004）。
9. 使用者需求：擁有者同意的話，訪談 5–8 個臺灣產品團隊，或做一份簡短問卷（`verify/critic.md` G15）。
10. 開源治理策略：列出 §十五 的文件與流程（CONTRIBUTING、CODE_OF_CONDUCT、GOVERNANCE、SECURITY、SOURCES、CHANGELOG、ROADMAP、RFC、規則與術語提案、誤報回報、版本更新、相容性政策），決定 Phase 6 前要先有哪些。
11. codex 題目的處理（D5，仍待決）。D3 選 (c) 之後，公開 E1 題目已經不是任何對外品質宣稱的前提，這一項的優先度因此降低。推送允許清單（O3）的 Phase 0 部分已定案，見第 3 節；線上測試 repo 仍待決定（第 7 節）。

**閘門**

- ADR 0012（授權）為 Accepted。2026-12-17 已達成。
- ADR 0001–0011 都有結論：Accepted、修改後 Accepted，或 Rejected 並寫明理由。2026-12-17 已達成：全部 Accepted。
- 內部開發集計畫凍結並記錄雜湊。原本的「評估計畫凍結」假設有母語標註的新 held-out，D3 選 (c) 之後改成這一條。
- 情境事實試行有書面結果。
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
3. 字元層：R1、S2′、R3，附 Unihan 版本、雜湊與排除理由（ADR 0005）。
4. 詞彙層：
   - 只出 warning／info。先做有英文原文的詞義規則與臺灣詞界保護。
   - G5 漏抓的主因是詞表沒有收錄，例子包括開發工具類詞彙，以及用 Big5 合法字代替的簡體寫法（例如以「么」「后」「于」代替「麼」「後」「於」）（`gaps/g5-lexical-middle.md`）。這兩類要補。
   - 每個詞都要在 P5 上量誤報。若要讓 A 類詞進 error，要另外從 UI 以外的臺灣文字（文件、版本說明）蒐集 ≥ 299 個正確用法機會（`verify/integration-evaluation.md` D2）。
5. Profile：把有爭議的慣例做成開關（ADR 0010）。預設 profile 是 `formal`（D2）；其他五個開關的預設值在這裡依證據提出。「你」或省略主詞的一側也做成 profile。文件寫明每個開關兩邊的出處，不稱任何一邊為臺灣標準（ADR 0010）。
6. UI 情境分類：從原型的 24 個標準角色出發（其中 18 個是產品介面角色）。
7. 不應被標記的語料 P5：只用寬鬆授權來源。原本要請母語人士抽查（`verify/critic.md` G10），D3 選 (c) 之後不在計畫內；已知的真漏字要先標出來，例如 S2′ 命中的 23 個字串。G5 用的組成是 VS Code zh-hant（MIT）30,017、AOSP（Apache-2.0）6,273、Cloudscape（Apache-2.0，要附 NOTICE）336、Common Voice zh-TW 句子（CC0 1.0；`taipei_city_gov.txt` 的原始來源授權未查）18,835、PDIS 設計系統（MIT）770，去重後 55,868 個字串（`gaps/g5-lexical-middle.md`）。這份語料以開發工具、行動系統與一般句子為主，電商與金融用語幾乎沒有機會數。
8. 通用 AI agent 使用方式：AGENTS.md 片段的內容（15 行以內）。

**閘門**

- 每條規則都有理由、來源、正反例與測試，Schema 驗證通過。
- 字元層在 P5 上 0 誤報。
- 每條 error 規則都有機會數、誤報數與區間；沒有詞彙規則是 error。
- 授權檢查：沒有照抄受限來源的文字、清單或例句。

**工作量**：E1 報告估計，把原型擴充成在新的封存 held-out 上達標的規則集 v0.2，約 6.5–10 人週，人力是一位工程師加一位兼任的母語內容設計師（判斷，不是量測；明細見 [mvp.md](mvp.md) 第 8 節）。這個估計包含 2–3 人週的母語 held-out，也假設有一位兼任的母語內容設計師。D3 選 (c) 之後，前者不在計畫內，後者目前也沒有安排。Phase 0 沒有估沒有母語人力時的工作量，所以這個數字只能當參考。

## 6. Phase 3：最小可執行核心（MVP）

**目的**：做出真的能執行的核心（§十七）。範圍見 [mvp.md](mvp.md)。

**主要工作**

1. 規則載入與 Schema 驗證。
2. 確定性檢查：字元層、詞彙層 warning／info、語氣與文字規則、profile 開關。
3. 情境輸入：JSONL 直接輸入；角色來源分級（ADR 0006）。缺資訊規則是否在內，依 Phase 1 試行的結果。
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
| 第二位標註者重查 G12 的擷取標籤與 key 角色標籤 | 要另一位人類標註者；比照 D3 先不排（推論，擁有者沒有另外決定） | 有預算或人力時，先問擁有者 |
| P5 的母語抽查（`verify/critic.md` G10） | D3 選 (c)，不出預算 | 有預算時 |
| 對外的品質宣稱 | D3 選 (c)；沒有母語 benchmark | 母語 benchmark 有結果之後 |
| G4、G6、G7 外部 LLM 實驗（`verify/critic.md`） | D4 選 (c) | 擁有者另外明確同意時 |
| 語意審查層 | D4 選 (c)；G7 沒做，沒有證據 | 同上 |
