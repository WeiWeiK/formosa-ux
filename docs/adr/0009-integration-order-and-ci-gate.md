# ADR 0009：整合順序；以 CI 為關卡

| 欄位 | 內容 |
|---|---|
| 狀態 | Accepted（2026-12-17）。專案擁有者在 Phase 0 追蹤項目上照提案接受（O4），沒有另選方案，所以接受的是本 ADR 建議的方案 B；並依 D4（先不做外部 LLM 實驗）加註後果。CI 原生格式放在 MVP 還是 Phase 4 仍待決定（O2）。 |
| 日期 | 2026-12-17（接受）；證據日期 2026-12-16 |
| 決策者 | 專案擁有者 |
| 取代 | 無 |
| 相關 | ADR 0002、0003、0004、0007、0008、0011；需求文件 §八、§九、§十三 |

## 決策背景

需求文件 §九 列了 14 種整合方式：通用 Agent Skill、AGENTS.md、CLI、MCP Server、SDK、JSON Schema、結構化規則 API、GitHub Actions、GitLab CI、Pre-commit Hook、SARIF 與 JSON 報告、IDE 外掛、REST API、Playground，並說第一版不必全部完成。§十三 要求把被掃描 repo 的內容視為不受信任。

第一輪依「觸及範圍／維護成本」排出了一個順序（`dossiers/agent-ci-integration.md` §17，該排序是研究者的判斷，不是任何來源的結論）。第二輪重新查證了各 agent 與 CI 的行為（`verify/integration-evaluation.md` A1 到 A7、B、E4、E5）。

## 問題定義

先做哪些整合、依什麼順序；哪一種整合負責「擋下問題」。

## 候選方案

### 方案 A：先做 agent 端（skill、AGENTS.md、MCP），CLI 隨後

- 優點：直接進入 AI 生成流程。
- 缺點：agent 是否載入、是否遵守都無法確認；MCP 的協定剛做過破壞性改版。

### 方案 B：先做 CLI 與 CI，agent 端只做薄的建議性整合（建議，已採用）

- 優點：CI 是唯一能驗證的關卡；所有其他整合都只是呼叫 CLI。
- 缺點：AI 在生成「當下」取得規範的效果較弱，要靠 AGENTS.md 與 skill 補；而它們補了多少，沒有量測（G6 不執行，見下方「D4 的後果」）。

### 方案 C：先做 IDE 外掛（LSP、VS Code 擴充）

- 優點：使用者即時看到提示。
- 缺點：維護面最大（協定、多個編輯器、市集）；對 agent 取得規範幫助有限。

## 實際證據

### agent 的指示與 skill 不是強制（REPORTED，論文；`verify/integration-evaluation.md` B）

| 研究 | 結果 | 限制 |
|---|---|---|
| Gloaguen 等（B1） | context file 整體不提升成功率，推論成本多 20% 以上；檔案中點名的工具每題被呼叫 2.5 次，未點名時少於 0.05 次 | — |
| Lulla 等（B2） | 有 AGENTS.md 時，中位執行時間少 28.64%、輸出 token 少 16.58% | 10 個 repo、124 個 PR，5 頁 workshop 論文 |
| McMillan（B3） | 檔案大小、位置、架構、矛盾指示都沒有可偵測的效果 | 位置與架構的「無效果」只是未拒絕虛無假設 |
| Voria 等（B4） | 54.4% 的指示每次都被遵守，37.3% 從不遵守；「執行 linter」這類指示無法從產出物確認是否做過 | — |
| Guardrails（B5） | 有規則比無規則高 6.9 到 13.8 pp，但各條件之間沒有顯著差異（Cochran's Q p = 0.697）；隨機規則對基線 McNemar p = 0.077 | 58 個任務，單一 agent 與模型 |
| IFScale（B6） | 500 條指示時，最佳模型的準確率 68% | 指示都是最簡單的「包含某關鍵字」 |
| SkillsBench（B7） | 有 skill 時 +16.6 pp；精簡與標準長度的 skill 分別 +19.0、+21.5 pp，「完整文件式」+0.7 pp；模型自己生成的 skill 低於無 skill 基線 | 「完整文件式」那組只有 5 題，各組基線差很多 |
| ContextCov（B10） | 對自己那套檢查的遵守率提高；最終 patch 的乾淨率 30.1% 對 29.2%，幾乎一樣 | 用自己的 oracle 量 |
| Skill-Inject（B11） | 經由 skill 的提示注入，前沿模型的攻擊成功率最高 80% | — |
| Liu 等（B11） | 31,132 個 skill 中 26.1% 至少有一項弱點 | — |

結論方向一致：agent 端的整合可以提高「去執行檢查」的機率，但不能保證，也無法驗證。只有 CI 重跑檢查能當關卡。

### 各 agent 讀哪裡（VERIFIED，2026-12-16，A1 到 A3）

- 讀 `.agents/skills/`：Codex、Gemini CLI（只限受信任的資料夾）、OpenCode、Cline、Copilot（依介面而定）、Cursor／Grok 的 Agents Window、Devin Local、Zed（只限受信任的 worktree）、Junie（只限受信任的專案）。
- Claude Code 只讀 `.claude/skills/`，文件明列不讀 `.agents/` 底下的任何檔案。Grok Build 的 Terminal UI 不讀專案的 `.agents/skills/`。
- Claude Code 讀 AGENTS.md 的條件：v2.1.277 起，只在沒有 CLAUDE.md 時直接讀；有 CLAUDE.md 時要在其中用 `@AGENTS.md` 匯入。官方建議每個 CLAUDE.md 少於 200 行，並說明這些檔案是 context，不是強制設定。
- Codex 從專案根到 cwd 串接 AGENTS.md，預設上限 32 KiB。只有**明確標為 untrusted** 的專案不載入；沒有信任紀錄的專案（例如 CI 或第一次開啟）照常載入。第一輪寫的「未受信任專案都不載入」已被修正。

### skill 描述的預算（E4、E5，VERIFIED）

- Claude Code：預算是 context 的 1%；description 加 `when_to_use` 截在 1,536 字元；超出預算時從「最少被叫用」的 skill 開始拿掉描述。剛安裝的 skill 最先受影響。
- Codex：預算 2%，description 上限 1,024 字元，後備預算 8,000 字元。超出時先以 round-robin 平均截短所有描述；只有連名稱都放不下時才移除全部描述。第一輪寫的「超出就全部移除」已被修正。
- Codex 以「UTF-8 位元組數除以 4」估 token，中文描述每個字的成本約是英文的 3 倍。中文或英文描述哪個比較容易觸發：UNKNOWN（`verify/critic.md` G6）。擁有者決定先不做 G6（D4），這一點會維持 UNKNOWN。
- Agent Skills 規格：name ≤ 64 字元、description ≤ 1,024、compatibility ≤ 500；啟動時約 100 token；SKILL.md 主體建議少於 5,000 token、500 行；規格沒有版本號。

### MCP（A4，VERIFIED）

2026-07-28 修訂是破壞性的：移除 session 與 initialize 握手；伺服器必須實作 `server/discover`；`subscriptions/listen` 取代舊機制；移除 `ping` 與 `logging/setLevel`；tasks 移到擴充；MRTR 取代伺服器主動發出的請求；Roots、Sampling、Logging 標為 deprecated 至少 12 個月；結果要帶 `resultType`。TS SDK 已到 v2.5.0（2026-12-08）。

### CI 格式的限制（VERIFIED）

| 平台 | 限制 | 出處 |
|---|---|---|
| GitHub annotation | 每個 step 每類最多 10 個、每個 job 50 個、每個 run 另有 50 個系統 annotation | A5 |
| GitHub job summary | 每個 step 1 MiB；每個 job 最多顯示 20 個 step 的 summary | A5 |
| GitHub 跳脫 | 訊息編碼 `%`、CR、LF；屬性另編 `:`、`,`；有 `::stop-commands::` 可停用指令處理 | A5 |
| SARIF 上傳 | 只接受 2.1.0；gzip 後 ≤ 10 MB；每檔 20 個 run；每 run 25,000 個 result（只保留最嚴重的 5,000）與 25,000 條規則；每規則 20 個 tag（顯示 10）；每個 result 1,000 個位置（顯示 100） | A6 |
| GitHub code scanning 可用範圍 | 公開 repo，或啟用 Code Security 的 Team／Enterprise 組織 repo | A6 |
| GitLab Code Quality | MR 報告 Free 可用；pipeline 報告 Premium；MR 逐行標示與專案總覽 Ultimate；SARIF 報告只限 Ultimate，結果進漏洞報告 | A7 |
| GitLab MR 比對 | 與目標分支的 baseline pipeline 比較，所以目標分支也要產出報告；沒有 baseline 時的行為 UNKNOWN | A7 |

### textlint 的教訓（V4）

「設定或外掛載入失敗」與「有 lint error」用同一個結束碼，CI 分不出是工具壞了還是文字有問題。

## 建議與採用理由

採用方案 B。依「觸及範圍／維護成本」排序：

1. **CLI 與 JSON 報告**：附 JSON Schema、明確的結束碼（「設定或執行失敗」與「有發現」分開）、`--changed`（只看變更的部分）。其他整合都只是呼叫它。報告格式加版本號，欄位只增不改。
2. **AGENTS.md 片段，15 行以內**：寫何時執行、執行哪個指令、怎麼讀結果，以及幾條禁止事項（例如不得為了消除警告而刪除或隱藏使用者可見文字、不得修改 Formosa 的規則資料、不得未說明理由就加入忽略標記）。不把規則清單寫進 AGENTS.md。已有 CLAUDE.md 的 repo 另外加一行 `@AGENTS.md`。
3. **CI 格式**：
   - GitHub annotation 與 job summary：照 toolkit 規則跳脫；只對變更的行發 annotation，完整統計寫進 job summary。
   - GitLab Code Quality JSON：文件寫明目標分支也要產出報告。
   - SARIF 2.1.0：文件寫明上述上限與「私有 repo 需要付費功能」。
   - 以 baseline 檔記錄既有問題，讓舊 repo 可以先不擋舊問題。
4. **薄的 skill**：只放流程，不放規則；同時放在 `.agents/skills/` 與 `.claude/skills/`。description 短，前面放英文關鍵字，再加中文關鍵字。這是依 E4、E5 的描述預算做的判斷，沒有觸發率的量測。
5. **MCP 延後**：協定剛做過破壞性改版。之後若做，只做 CLI 的薄包裝（本機 stdio、一兩個工具、回傳與 CLI 相同的 JSON），用 Tier 1 SDK。
6. **規則包匯出延後**：Vale、Weblate、Crowdin Enterprise（ADR 0002）。

第一輪排序中的其他項目：pre-commit hook 設定檔（約 10 行，維護成本很低）與 agent hook 範本（只放文件，不自動安裝）可以隨第 3 項之後加入；LSP 與 VS Code 擴充延到更後面；REST API 與線上 Playground 第一版不做，因為要營運伺服器，與離線優先衝突。

本 ADR 只定順序。CI 原生格式放在 MVP 還是 Phase 4，仍待專案擁有者決定（O2）；[mvp.md](../planning/mvp.md) 提議放在 Phase 4。

**CI 是關卡**：

- 只有 CI 重跑的結果可以擋合併。agent 自稱「已經檢查過」不算數。
- agent 端的整合只是建議性的。在不受信任的專案中，agent 可能不載入它們（Gemini CLI、Zed、Junie 有信任閘門），這是預期行為。
- 「使用者可見字串消失」的檢查放在 CI，因為需要基準版本（ADR 0008）。

**D4 的後果**（2026-12-17）：專案擁有者決定先不做外部 LLM 實驗（D4 的選項 (c)），G4、G6、G7 都不執行（ADR 0011）。對本 ADR 的影響：

- skill 與 AGENTS.md 片段只當建議性的整合，沒有效果的量測。文件與 README 不宣稱它們能改善生成品質。
- skill 描述用哪種語言、多長，只能依 E4、E5 的預算證據判斷；觸發率維持 UNKNOWN。
- 路線中沒有語意（LLM）層（ADR 0006、0008）。
- 不為了實驗把專案內容送到其他模型服務（擁有者指派、在 repo 裡工作的開發 agent 不算在內）。只有擁有者重新明確同意時，才重新開啟這些實驗。

**輸出的安全**：

- 報告預設不輸出被掃描字串的原文；需要時只輸出截斷並跳脫的片段。訊息與建議文字來自 Formosa 自己的規則資料。
- GitHub 輸出照 toolkit 規則跳脫；job summary 中的片段放進 code span 並截斷。
- 理由：被掃描的字串可能夾帶指令，回報內容會回流到 agent 的 context（Skill-Inject，攻擊成功率最高 80%）。

## 放棄其他方案的理由

- **方案 A**：無法驗證；MCP 的維護成本高。AGENTS.md 與 skill 仍會做，只是排在 CLI 之後，而且不當關卡。D4 決定不做 G6 之後，也沒有證據顯示先做 agent 端能改善生成品質。
- **方案 C**：維護面最大，延後。

## 影響與長期維護

- 報告的 JSON Schema 是公開契約，要版本化（ADR 0002）。
- 每種 CI 格式都要測試跳脫與上限處理。annotation 上限、CJK 顯示、SARIF 在私人 repo 的行為、GitLab 沒有 baseline 時的行為，要有線上測試 repo 才能實測；是否建立線上測試 repo，仍待專案擁有者決定（O3 未決的部分）。
- skill 與 AGENTS.md 片段是靜態範本，CLI 指令改名時要一起改。各 agent 的載入行為變化很快（2026 年內就有多家改名或改行為），每個大版本都要重測。
- 發布用的 action（若有）要以完整 SHA 釘選內部相依（ADR 0004）。

## 潛在風險

- agent 不觸發 skill，或描述被截掉。緩解：CI 關卡不靠 agent。
- GitHub annotation 上限讓大型 repo 的問題看不到。緩解：只對變更的行發 annotation，完整清單進 job summary 與報告檔。
- 私有 repo 沒有 code scanning 或 GitLab Ultimate，SARIF 用不到。緩解：JSON 報告與 annotation 不需要付費功能。
- 報告把惡意字串帶進 agent 的 context。緩解：預設不輸出原文。
- 論文證據多為預印本、樣本小，未來的研究可能改變對 agent 端整合的評估。

## 未來遷移成本

- CLI 的參數、結束碼與報告格式一旦公開，就要維持相容。
- 新增 MCP 或 LSP 只是多一層包裝，不影響核心。
- 若 agent 生態系改變 skill 的目錄或格式，只要改靜態範本。

## 重新檢討的條件

- 專案擁有者重新明確同意外部 LLM 實驗（D4 目前是不做），而 G6 量到 skill 或 AGENTS.md 對生成品質的效果。
- MCP 規格穩定一個版本週期以上，且有使用者需要不能執行 shell 的 MCP client。
- 主要 agent 改變 skill 或 AGENTS.md 的載入規則。
- GitHub 或 GitLab 改變 annotation、SARIF 或 Code Quality 的限制。

## 證據來源

Phase 0 工作筆記（未公開）：

- `verify/integration-evaluation.md`：A1 到 A7、B1 到 B11、E4、E5。
- `dossiers/agent-ci-integration.md`：§17 的排序與各項內容建議（第一輪；本 ADR 只用未被後續修正的部分）。
- `verify/engines-extraction.md`：V4（textlint 的結束碼）。
- `verify/critic.md`：G6。

公開文件：

- [../planning/roadmap.md](../planning/roadmap.md)
- [../planning/mvp.md](../planning/mvp.md)
- [../research/risks.md](../research/risks.md)
