# 分階段計畫（Phase 1–6）

- 狀態：提案（Proposed）。
- 證據日期：2026-12-16。
- 相關文件：[MVP 範圍](mvp.md)、[待擁有者決定的事](decisions-needed.md)、[ADR 索引](../adr/README.md)、[風險清單](../research/risks.md)、[假設清單](../research/assumptions.md)、[進度](../PROGRESS.md)。

> 引用說明：文中的 `verify/…`、`experiments/…`、`gaps/…`、`dossiers/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](requirements-summary.md)。方括號內是 95% 信賴區間。D1–D9、O1–O4 是 [decisions-needed.md](decisions-needed.md) 的編號。

## 1. 原則

- 階段名稱與各階段的產出，沿用 REQUIREMENTS §十七。
- §十七 允許依研究結果調整順序，但不能跳過必要的驗證、授權檢查與品質審查。本計畫有兩處調整，都依 Phase 0 的證據：
  - 擷取在 MVP 就包含 T3（只回報），不等到 Phase 4。原因是只做語系檔只能涵蓋 5/33 個 repo（`gaps/g12-census.md`）。
  - MCP 排在 Phase 4 的後段（在規則包匯出之前），原因是 2026-07-28 版規格有破壞性變更（`verify/integration-evaluation.md` A4）。
- 每個階段有一道閘門。閘門是可以檢查的條件，不是日期。沒通過就不進下一階段。
- Phase 0 沒有量過時程。本文件只引用 E1 報告的工作量估計，那是判斷，不是量測。
- 授權、重大架構、對外發布、付費服務、敏感資料傳輸、不可逆操作，都要先經擁有者確認（REQUIREMENTS §二十）。

## 2. 總覽

| 階段 | 重點 | 本階段內要做的擁有者決定（最晚時點見 decisions-needed 總表） | 閘門摘要 |
|---|---|---|---|
| Phase 0 研究與現況分析 | 研究已完成，見 [PROGRESS.md](../PROGRESS.md) | O3（推送允許清單） | O3 已決定；研究文件依允許清單併入 repo |
| Phase 1 產品定義與架構設計 | ADR 定案、情境事實試行、評估計畫預先登錄 | D1、D2、D3、D5、D6、O1、O2、O4 | 授權 ADR 為 Accepted；ADR 0001–0011 有結論；評估計畫凍結；事實試行有書面結果 |
| Phase 2 核心規範與資料 | 書面規範、規則、字集、用語、profile、Schema、測試 | D2、D3 | 每條規則有理由、來源、正反例與測試；error 規則都有誤報量測 |
| Phase 3 最小可執行核心（MVP） | CLI、擷取、報告、有限的安全修正 | D6 | [mvp.md](mvp.md) 第 5 節的驗收條件全部通過；編譯核心的閘門量測完成 |
| Phase 4 既有 repo 與 AI 整合 | CI 格式、skill、其他擷取、選用的轉接器與語意審查 | D4、O3（線上測試 repo） | CI 格式在測試 repo 驗證過；跳脫測試通過 |
| Phase 5 評估與實際採用 | 公開 benchmark、母語評估、跨模型測試 | D3、D4、D9 | 母語標註結果公開；硬性失敗為 0 |
| Phase 6 穩定化與開源發布 | 介面穩定、授權與安全審查、套件發布、治理 | D7、D8 | 商標檢查完成；REUSE 檢查通過；擁有者同意發布 |

## 3. Phase 0：研究與現況分析（已完成）

- §十七 要求的產出：研究報告、來源清單、比較矩陣、授權分析、功能缺口分析、潛在風險、尚未確認的假設。對應文件見 [docs/research/README.md](../research/README.md)。
- 另依 §二十 提出 MVP 範圍與本計畫。
- 做了什麼、沒做什麼，見 [PROGRESS.md](../PROGRESS.md)。

## 4. Phase 1：產品定義與架構設計

**目的**：把 Phase 0 的提案變成擁有者接受的決定，並補上會改變 MVP 範圍的小型試行。

§十七 列的產出（使命、問題定義、目標使用者、使用情境、功能與非功能需求、範圍、Non-goals、MVP 定義、核心資料模型、技術棧比較、系統架構、整合策略、測試策略、開源治理策略、Roadmap、Acceptance Criteria），Phase 0 已經有草稿：[mvp.md](mvp.md)、本文件、ADR 0001–0012。

**主要工作**

1. 擁有者審 ADR 0001–0012：接受、修改或否決，並寫下理由。
2. 授權（D1）。要在接受第一個外部 PR 之前定案。之後若把 MIT 改成 Apache-2.0，需要所有既有貢獻者同意（`verify/licences.md` C13）。
3. 預設 profile（D2）。決定後重標受影響的題目（`verify/critic.md` G2）。
4. 情境事實 schema v0 與試行（`verify/critic.md` G3）：
   - 選 3–5 個不同技術棧的真實 repo，試著從元件 props、設計系統元件、API 名稱推出事實，量涵蓋率與精確度；
   - 或定出標註格式，找 1–2 個團隊試填。
   - 結果決定缺資訊規則是否進 MVP（O2）。
5. 評估計畫預先登錄（ADR 0011）：
   - 新 held-out 的規格：500 則以上，至少兩位臺灣母語內容設計師各自撰寫與標註，裁決後報 κ 或 α（`experiments/e1-eval.md` §14）。依 D3 的預算。
   - 門檻、樣本數、封存方式。每類召回要報 ±10pp，至少 104 個正例；每條規則宣稱誤報率 ≤ 1%，要 299 個正確用法機會且 0 誤報（`verify/integration-evaluation.md` C1、C2）。
   - 評估程式的標籤要與規則定義分開。round 1 的評估腳本曾把某個詞的標籤寫死，讓該列的精確率與召回率依構造等於 1.000（`verify/integration-evaluation.md` D1）。
6. 第二位標註者盲標重查 G12 的擷取標籤與 key 角色標籤。目前都只有一位標註者，κ 不是不同標註者之間的一致度（`gaps/g12-census.md`、`verify/engines-extraction.md`）。
7. 報告 JSON Schema v0 與規則資料 Schema v0（[mvp.md](mvp.md) 第 6 節）。
8. 寫下 Phase 3 結束時「是否做編譯核心」的量測項目與門檻：安裝摩擦、速度、擷取需求（ADR 0004）。
9. 使用者需求：擁有者同意的話，訪談 5–8 個臺灣產品團隊，或做一份簡短問卷（`verify/critic.md` G15）。
10. 開源治理策略：列出 §十五 的文件與流程（CONTRIBUTING、CODE_OF_CONDUCT、GOVERNANCE、SECURITY、SOURCES、CHANGELOG、ROADMAP、RFC、規則與術語提案、誤報回報、版本更新、相容性政策），決定 Phase 6 前要先有哪些。
11. codex 題目的處理（D5）。推送允許清單（O3）在 Phase 0 文件入庫前就要決定，見第 2 節 Phase 0 的閘門。

**閘門**

- ADR 0012（授權）為 Accepted。
- ADR 0001–0011 都有結論：Accepted、修改後 Accepted，或 Rejected 並寫明理由。
- 評估計畫凍結並記錄雜湊。
- 情境事實試行有書面結果。
- 推送允許清單（O3）已在 Phase 0 文件入庫前定案。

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
5. Profile：把有爭議的慣例做成開關（ADR 0010）。
6. UI 情境分類：從原型的 24 個標準角色出發（其中 18 個是產品介面角色）。
7. 不應被標記的語料 P5：只用寬鬆授權來源，請母語人士抽查（`verify/critic.md` G10）。G5 用的組成是 VS Code zh-hant（MIT）30,017、AOSP（Apache-2.0）6,273、Cloudscape（Apache-2.0，要附 NOTICE）336、Common Voice zh-TW 句子（CC0 1.0；`taipei_city_gov.txt` 的原始來源授權未查）18,835、PDIS 設計系統（MIT）770，去重後 55,868 個字串（`gaps/g5-lexical-middle.md`）。這份語料以開發工具、行動系統與一般句子為主，電商與金融用語幾乎沒有機會數。
8. 通用 AI agent 使用方式：AGENTS.md 片段的內容（15 行以內）。

**閘門**

- 每條規則都有理由、來源、正反例與測試，Schema 驗證通過。
- 字元層在 P5 上 0 誤報。
- 每條 error 規則都有機會數、誤報數與區間；沒有詞彙規則是 error。
- 授權檢查：沒有照抄受限來源的文字、清單或例句。

**工作量**：E1 報告估計，把原型擴充成在新的封存 held-out 上達標的規則集 v0.2，約 6.5–10 人週，人力是一位工程師加一位兼任的母語內容設計師（判斷，不是量測；明細見 [mvp.md](mvp.md) 第 8 節）。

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
- 編譯核心的閘門：依 Phase 1 寫下的項目量測安裝摩擦、速度與擷取需求，結果寫進 ADR 0004 的更新。協調者的建議是 MVP 參考引擎用 Python 標準函式庫，規則資料與 JSON Schema 當作與語言無關的介面，Phase 3 之後再依這道閘門決定是否做編譯核心。

## 7. Phase 4：既有 repo 與 AI 整合

**目的**：讓既有 repo 與 AI agent 低成本接入。依實際需求逐步加（§十七）。

**主要工作（大致依觸及範圍與維護成本排序）**

1. CI 原生格式（ADR 0009）：
   - GitHub workflow command annotation：每個 step 每類最多 10 個，每個 job 最多 50 個。訊息要跳脫 `%`、CR、LF，屬性另外跳脫 `:` 與 `,`。完整清單寫進 job summary（每個 step 上限 1 MiB）（`verify/integration-evaluation.md` A5）。
   - GitLab Code Quality：MR 報告靠目標分支上的 baseline 判斷新舊問題，所以目標分支也要跑 Formosa 的 job。沒有 baseline 時的行為，文件沒寫（UNKNOWN），要實測（A7）。
   - SARIF 2.1.0：gzip 後 10 MB；每個 run 最多 25,000 個 result，只保留嚴重度最高的 5,000 個；GitHub code scanning 只在公開 repo，或啟用 Code Security 的 Team／Enterprise 組織 repo 可用（A6）。
2. 薄 skill：同一份放在 `.agents/skills/` 與 `.claude/skills/`。Claude Code 只讀 `.claude/skills/`；Gemini CLI、Junie、Zed 只在受信任的專案或 worktree 載入（A1）。描述要短、以英文開頭：Codex 估算中文描述每字的成本約是英文的 3 倍，Claude Code 超出預算時先拿掉最少被叫用的 skill 的描述（E4）。
3. pre-commit hook 設定檔。round 1 估計約 10 行（`dossiers/agent-ci-integration.md`）。
4. 擷取擴充：T2 的其他位置（UI sink、範本屬性、i18n 呼叫）。這些在 33 個 repo 中只有 1–2 個占該 repo 候選的 ≥ 20%（`gaps/g12-census.md`）。
5. 跨頁面術語一致性：專案 glossary 的偏好詞與避用詞。
6. 選用的 zhtw-mcp 轉接器（ADR 0005）：
   - 使用者自行安裝，不內附，不擋 CI，報告記錄 binary 的 sha256。
   - 執行時設定 `ZHTW_NO_NETWORK=1`，快取放暫存目錄，只取 cross_strait 與 confusable 兩類（`experiments/e2-lexical.md`）。
   - 只用 JSON 內容或加 `--dry-run` 呼叫，絕不直接對使用者的檔案執行：它的 `lint` 不加 `--fix` 也會就地改寫非 JSON 檔，包括把「游標」錯改成「遊標」（`verify/competitors-lexical.md`）。
7. 選用的語意審查：只在擁有者同意（D4）之後，先做 G7 實驗（`verify/critic.md`）。
8. MCP server：等規格穩定後，做成 CLI 的薄包裝。
9. 規則包匯出：Vale 套件（不能用預設的 word 樣板，否則漏掉漢字，`verify/engines-extraction.md` V1）、Weblate 自訂檢查、Crowdin Enterprise 自訂 QA，以及當作 AI QA 的風格指南輸入。13 個 TMS／CAT 中，能承載依角色規則的只有這兩個平台：2/13 = 0.154 [0.019, 0.454]（`gaps/g11-competitors.md`）。

**閘門**

- 跳脫測試：含 `::error`、`::stop-commands::` 字樣的字串不會偽造或停用 annotation。可在本機容器測，不需要線上 repo。
- CI 格式在線上測試 repo 驗證過（annotation 上限、CJK 顯示、SARIF 上傳、GitLab 沒有 baseline 時的行為）。建立線上測試 repo 要擁有者同意（O3）。
- skill 若沒做 G6 實驗，只能當建議性的整合，不宣稱能改善生成品質。

## 8. Phase 5：評估與實際採用

**目的**：用可重現、由人判斷的證據說明品質，再談採用。

**主要工作**

1. 公開 benchmark（ADR 0011）：
   - 新 held-out 由母語內容設計師撰寫與標註，原創。若採授權方案 C，100% 原創的語料可用 CC0 1.0；含樂詞網衍生內容的檔案不能用 CC0（`verify/licences.md` C13）。
   - 不應被標記的語料 P5 公開時附各自的授權與 NOTICE。
   - 內部影子語料（copyleft 與自訂授權，占 Phase 0 乾淨層的 92.9%）只在測試時依固定 commit 下載，不入庫，只公布彙總數字（D9）。
2. 人工評估流程：至少兩位臺灣母語標註者。round 1 的評估設計建議 3 位，其中至少 1 位是專業在地化人員或 UX writer，並以 Krippendorff's α 校準（`dossiers/nlp-context-and-evaluation.md` §6.5）。
3. 硬性失敗條件，任一成立該項就失敗，不能用其他分數抵銷：必要資訊遺失、風險描述錯誤、程式碼被破壞（REQUIREMENTS §十二）。round 1 的評估設計列了 10 條（HF1–HF10）（`dossiers/nlp-context-and-evaluation.md` §6.3）。
4. 跨模型測試（D4）：
   - G4：至少 3 個模型（含本機開放權重模型），≥ 400 則、10 個角色的字串，由母語人士標註，量各類缺陷的盛行率。
   - G6：3 個模型 × 10 個角色 × 30 份規格，比較有無 skill 與 AGENTS.md。
   - G7：2 個本機模型加 1 個 API 模型，跑語意與情境子集（`verify/critic.md`）。
5. LLM judge 只能輔助。每個類別先有 ≥ 200 項人工裁決資料才能用，而且不得裁定 HF3–HF5：風險或安全資訊被刪除或弱化、語意反轉或事實錯誤、憑空加入能力宣稱（`dossiers/nlp-context-and-evaluation.md` §6.3、§6.7）。外部證據顯示中文的 LLM 審查很弱：AMTA 2026 的遊戲 LQA 中，中文漏掉 77.2% 的 bug，CJK 平均 F1 0.466（`verify/integration-evaluation.md`）。
6. 效能測試：在大於 26.3 MB 的 repo 與 monorepo 上實測。
7. 誤報分析、使用者回饋流程、規則回歸測試、實際專案整合範例、文件改善。

**閘門**

- 母語標註的新 held-out 結果公開，附 κ 或 α 與各類別的區間。在此之前不對外宣稱品質。
- 結構保護集與硬性失敗條件：0 次硬性失敗。
- 每份評估報告都附規則版本、語料 commit；有模型時另附模型 ID、提示雜湊、temperature、seed（`dossiers/nlp-context-and-evaluation.md` §6.4）。

## 9. Phase 6：穩定化與開源發布

**目的**：讓第三方可以長期依賴。

**主要工作**

1. 公開介面穩定化：規則 ID 不重複使用；報告 Schema 加 `schemaVersion`，欄位只增不改；CLI 參數；語意化版本；相容性與遷移政策。
2. 安全檢查：不可信輸入的處理、輸出跳脫、檢查期間不連網、相依套件釘版。round 1 建議 skill 以 tag 或 SHA 釘選、release 不可變並附 attestation（`dossiers/agent-ci-integration.md`）。
3. 授權審查：REUSE 3.3（`LICENSES/`、`REUSE.toml`）；樂詞網資料的 OGDL 三段式顯名由程式產生；SOURCES.md 以授權檔為準，不以套件中繼資料為準，因為好幾個來源兩者不一致（`verify/licences.md`）。
4. 套件發布：發布前重查名稱；不得使用 `formosa-mcp` 或 `formosa-humanizer`；先完成商標檢查（D7）。
5. 文件：繁體中文為主，英文文件降低國際開發者的接入門檻（§十五）。
6. 社群治理：§十五 的文件與流程。
7. 長期維護計畫：
   - E1 報告估計，活躍專案每月約 1–2 天處理誤報回報與詞表更新（判斷）。
   - 每次發行在封存的 held-out 上量一次。
   - 追蹤會變的來源：行政院《文書處理相關釋例》、HackMD 上的 l10n.tw（每次引用記 sha256 與日期）、瀏覽器 `text-autospace` 的預設值（`verify/style-locale-content.md`）。

**閘門**

- 商標檢查完成（D7）。
- 授權審查與 `reuse lint` 通過。
- 安全檢查有書面紀錄。
- 擁有者同意對外發布（REQUIREMENTS §二十）。

## 10. 什麼情況要回頭改計畫

| 觸發條件 | 要重看的決定 |
|---|---|
| 兩位以上母語審稿人判 zhtw-mcp 在乾淨文字上的誤報 ≤ 10% | ADR 0005。這只改變 T1（乾淨層誤報占比）的結論，乾淨層的定義也要重新檢討；T2（乾淨層標記率 2.84%，門檻 0.5%）仍不通過。要上游修改後 T1 與 T2 都通過，才重新考慮預設後端（`experiments/e2-lexical.md` §5.3） |
| 母語標註讓 E1 的判定由 PARTIAL 變成 PASS 或 FAIL | MVP 的語氣規則範圍、ADR 0011 |
| 情境事實試行失敗（事實拿不到，或團隊不願意填） | 缺資訊規則延後；差異化說法要改（ADR 0001、0006） |
| G4 顯示 LLM 產出的 zh-TW 介面文字很少漏用語 | 規則族的先後、CI 阻擋門檻 |
| 瀏覽器把 `text-autospace` 預設改為 normal | 中英空格的 profile 預設（ADR 0010） |
| MCP 規格穩定 | 是否提前做 MCP |
| 大於 26.3 MB 的 repo 超過效能門檻 | 增量模式或編譯核心（ADR 0004） |
| ui-microcopy 加上授權，或有競品內建 zh-TW 依角色檢查 | 定位與差異化（ADR 0001） |
