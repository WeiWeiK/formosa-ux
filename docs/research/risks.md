# 風險清單

- 狀態：Phase 0 版本。2026-12-17 依擁有者的決定（D1、D2、D3、D4、D6、O4，以及 O3 的 Phase 0 部分）更新受影響各列的「處理」欄。R40 已處理，可能性由中改為低；其他各列的可能性、影響與證據沒有改。
- 證據日期：Phase 0 為 2026-12-16，Phase 1 補記為 2026-12-17。
- 相關文件：[假設清單](assumptions.md)、[MVP 範圍](../planning/mvp.md)、[分階段計畫](../planning/roadmap.md)、[擁有者的決定與待決事項](../planning/decisions-needed.md)、[ADR 索引](../adr/README.md)。

> 引用說明：文中的 `verify/…`、`experiments/…`、`gaps/…`、`dossiers/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](../planning/requirements-summary.md)。方括號內是 95% 信賴區間。

## 1. 怎麼讀

- 每一列是一個風險。「可能性」與「影響」分高、中、低，是 Phase 0 的判斷，不是量測。
- 「證據」欄寫支持這個風險存在的事實；VERIFIED、REPORTED、UNKNOWN 依 Phase 0 查核的結果標示。
- 「處理」欄寫目前的緩解方式。標 D 或 O 編號的，與擁有者的決定有關（[decisions-needed.md](../planning/decisions-needed.md)）。2026-12-17 已決定的是 D1、D2、D3、D4、D6、O4，以及 O3 的 Phase 0 部分；D5、D7、D8、D9 與 O1、O2 的一部分仍待決。
- 證據欄中 Phase 0 自己量到的數字，只當內部參考（D3）。
- 這份清單在每個階段的閘門重看一次（[roadmap.md](../planning/roadmap.md)）。

## 2. 證據與評估

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R01 | 沒有任何臺灣母語人士的標註。Phase 0 的標籤都來自同一個模型家族，所以結論可能整批偏掉 | 高 | 高 | κ 都是同家族重測：E1 72/72 = 1.000 [0.950, 1.000]，κ = 1.000（排除事前看過的 10 則後 62/62 [0.942, 1.000]）；E2 κ 0.85 [0.68, 0.96]；G5 三類 κ 0.45 [0.21, 0.67]。critic 把這列為最可能改變決策的缺口（`verify/critic.md` G1、G20） | D3 選 (c)（2026-12-17），不出母語標註的預算，這個風險目前不會消失。所以不對外宣稱品質：README、版本說明與套件中繼資料都不寫精確率、召回率或誤報率當作品質宣稱。Phase 0 的數字，以及日後只有同一模型家族標籤的數字，都只當內部參考，在摘要中標明。有預算時重新打開母語 benchmark（[roadmap.md](../planning/roadmap.md) 第 11 節） |
| R02 | 過度貼合：對著看得到的例子寫規則，每一輪都高估 | 高 | 中 | 原型在開發集召回 30/30、誤報 0/72，到 held-out 是 0.482 與 0.019；39 條規則有 20 條在 E1-R1 主分析中沒有觸發（`experiments/e1-eval.md` §5、§7） | 母語的封存 held-out 不在計畫內（D3 選 (c)）。內部量測時，寫規則用的資料與量測用的資料分開；同一份資料校正又量測的數字標為「樣本內」；數字只當內部參考（ADR 0011） |
| R03 | 合成題目不代表真實分布。精確率會隨缺陷盛行率大幅變動 | 高 | 中 | held-out 刻意放入缺陷。E1 粗估：盛行率 5% 時精確率約 0.58，20% 時約 0.87（`experiments/e1-eval.md` §5） | D4 選 (c)，G4 不做，真實 AI 產出的缺陷盛行率不會量。只剩真實語料抽查；規則族的先後依判斷與 Phase 0 的證據 |
| R04 | 用來量誤報的「乾淨層」只是相對乾淨，而且挑選方式有循環 | 中 | 中 | 乾淨層是用含 A 類詞的詞表挑出來的；A 類在 round 1 乾淨層 13 個專案中只有 8 個正確用法機會（全是「視頻」跨詞界的情形），0/8 的單尾上界 31%；E2 的誤報樣本裡也有 2 筆真漏字（`verify/integration-evaluation.md` D2；`verify/critic.md` §6） | 改用寬鬆授權的 P5。原本要請母語人士抽查，D3 選 (c) 之後不在計畫內；已知的真漏字先標出來，例如 S2′ 在 P5 命中的 23 個字串（[roadmap.md](../planning/roadmap.md) 第 5 節） |
| R05 | 評估程式的標籤與規則定義耦合，數字依構造變好 | 中 | 中 | round 1 的評估腳本把某個詞的標籤寫死，該列的精確率與召回率因此等於 1.000（`verify/integration-evaluation.md` D1） | 標籤與規則分開存放；預先登錄並記錄雜湊 |
| R06 | 拿 LLM 當中文審查者不可靠 | 高 | 高 | AMTA 2026 遊戲 LQA：中文漏掉 77.2% 的 bug，CJK 平均 F1 0.466。Fu 與 Liu：同一模型在不同語言的平行資料上，判決一致性 Fleiss κ 約 0.3（`verify/integration-evaluation.md` B14、B19） | LLM judge 只輔助；每類 ≥ 200 項人工裁決後才用；不裁定 HF3–HF5。D3 選 (c) 之後沒有人工裁決資料，D4 選 (c) 之後也不把專案內容送到外部 AI 服務，所以目前不用 LLM judge |
| R07 | 支撐整合設計的論文統計力弱 | 高 | 中 | Guardrails：沒有任何條件顯著，最接近的 p = 0.077（58 題、一個模型）；SkillsBench「完整文件式」只有 5 題；ContextCov 用自己的 oracle 量遵循度（`verify/integration-evaluation.md` B5、B7、B10） | 不把這些當定論。D4 選 (c)，G6 不做：skill 與 AGENTS.md 片段只當建議性的整合，不宣稱對生成品質有效 |

## 3. 規則與用語

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R08 | 詞彙層誤報太多，團隊因此關掉整個工具 | 高 | 高 | G5 詞表 v1 的 195 詞沒有一個達到「≥ 299 個正確用法機會且 0 誤報」；warning＋error 誤報占比 63.5% [57.0, 69.3]；dev→test 42.1% [26.3, 59.2]；128/195 詞在 P5 從未出現（`gaps/g5-lexical-middle.md`） | 詞彙層只出 warning／info；英文原文詞義加臺灣詞界保護；多義詞預設隱藏（ADR 0005） |
| R09 | 字元層召回很低，「沒有發現」被誤讀成「沒有問題」 | 高 | 中 | LEAK-3 樣本：F-min 單獨召回 0.004 [0.000, 0.013]；140 個真漏字中字元層只抓到 1 個（`gaps/g5-lexical-middle.md` §9） | 報告寫明檢查範圍；詞彙層 warning 補位 |
| R10 | 用 Big5 合法字代替的簡體寫法，逃過字元層 | 中 | 中 | G5 的漏抓例子包括以「么」「后」「于」代替「麼」「後」「於」的寫法（`gaps/g5-lexical-middle.md`） | Phase 2 補進詞彙層 |
| R11 | 把有爭議的慣例寫死成對錯 | 高 | 高 | 你／您在各產品分裂；原則 #15 CONTESTED；真實語料 100 個旗標中 70 個來自「之」或「！」；UIMC 在 clean 題上 error 級的 17 題中，16 題是確認框問句標題（`verify/style-locale-content.md`、`gaps/g16-principles.md`、`experiments/e1-eval.md` §11、`verify/critic.md` Q1） | profile 開關。D2（2026-12-17）：預設 profile 是 `formal`（「您」、祈使句前多半加「請」、全形 UI 冒號），專案可以換；「你」或省略主詞的一側也保留為 profile。文件不稱 `formal` 為臺灣標準，也不說它是 Formosa 認定的對錯。具名預設會讓另一邊的產品出現大量警告（ADR 0010 方案 B 的代價） |
| R12 | 稱謂規則把複合詞當代名詞 | 中 | 低 | round 1 曾把「迷你」算成代名詞「你」，把完全不用「你」的 Firefox 與 VS Code 誤判成少量混用（`verify/style-locale-content.md`） | 複合詞例外；用真實語系檔做迴歸測試 |
| R13 | 訊息寫「簡體用語」，誤導香港使用者與貢獻者 | 中 | 低 | 「網絡」這類詞在香港繁體中文是常態用法（`verify/style-locale-content.md`） | 訊息寫「非臺灣用語」 |
| R14 | 情境事實沒有來源，缺資訊規則做不起來，而這正是主要差異化之一 | 高 | 高 | D_ctx 召回 10/53 = 0.189 [0.094, 0.320]；key 推斷角色時缺資訊規則只有 3/30 有用；held-out 的事實格式與原型 schema 對不上；沒有證據顯示團隊願意填（`experiments/e1-eval.md`；`verify/critic.md` G3） | 2026-12-17 [CF1](experiments/cf1-context-facts-trial.md) 建議延後。沒有宣告事實就不執行（ADR 0006；O2） |
| R15 | require 檢查認不出換句話說，在正確文字上報 error | 高 | 中 | E1-R1 的 3 則 clean 誤報全部來自這類檢查，其中 2 則是 error（`e1h-confirm-04`、`e1h-confirm-27`）；情境規則的發現只有 9/18 = 0.500 [0.260, 0.740] 理由正確（`experiments/e1-eval.md` §5、§9） | 擴充標記詞、容忍改寫；做不到就降為 warning 或 info |
| R16 | 傷害最大的「錯誤宣稱系統能力」，確定性規則抓不到 | 中 | 高 | 19 則中有 9 則要理解意思才判得出來（`experiments/e1-eval.md` §13） | 情境事實；人工審查。語意審查層不在路線上（D4 選 (c)，G7 不做） |
| R17 | 政府相關規則的依據不足，或會隨官方釋例改變 | 中 | 中 | PDIS 設計系統尚未完成，只有 3 條按鈕文字原則；行政院《文書處理相關釋例》（2026-11-02 更新）的個案可能與只依附錄寫的數字規則衝突；「畫／劃」要看詞性，只有部分能確定性檢查（`verify/style-locale-content.md`） | 追蹤來源；要看詞性的只做提示 |
| R18 | 瀏覽器改變 `text-autospace` 預設後，中英空格的建議要跟著改 | 中 | 低 | CSSWG 決議初始值應為 normal，但三大瀏覽器都還沒改，也沒有時程（`verify/style-locale-content.md`） | profile 預設跟瀏覽器狀態；列為回顧條件 |
| R19 | 可散布語料的領域偏窄，很多詞沒有誤報證據 | 高 | 中 | P5 以開發工具、行動系統與一般句子為主，電商與金融用語幾乎沒有機會數；128/195 詞在 P5 沒出現（`gaps/g5-lexical-middle.md` §11） | D9；另蒐集領域語料 |
| R20 | zh-CN 的介面文案 skill 擴散，zh-CN 規範滲進 zh-TW 指引 | 中 | 中 | LobeHub 的 zh-CN microcopy skill 有 2,547 次安裝（REPORTED，`verify/competitors-lexical.md`；`verify/critic.md` G6） | 字元層與詞彙層檢查；文件說明兩者不能混用 |

## 4. 擷取與修正

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R21 | 只掃語系檔，大多數 repo 的文字看不到 | 高 | 高 | 33 個 repo 中，只做 T1 能涵蓋（拿到 ≥ 80% 的候選字串）5/33 = 15.2% [5.1, 31.9]，T1＋T2 能涵蓋 8/33 = 24.2% [11.1, 42.3]；有 ≥ 20 個硬編碼候選字串的 30/33 = 90.9% [75.7, 98.1]（`gaps/g12-census.md`） | MVP 含 T3（只回報）；報告列出涵蓋範圍（ADR 0007） |
| R22 | T3 啟發式報出太多非 UI 字串 | 高 | 中 | T3 是 UI 或內容的比例 43/60 = 71.7% [58.6, 82.5]，只算 UI 是 31/60；資料檔 0/14 是 UI（`gaps/g12-census.md`） | 2026-12-17 [同模型重標](experiments/g12-extraction-census.md)資料檔為 2/14 [0.018, 0.428]（探索性）。仍只回報，資料檔預設不掃 |
| R23 | G12 的樣本不代表真實母體 | 中 | 中 | GitHub 關鍵字搜尋、不是隨機抽樣；有資料的 repo 星數中位數 7；每層 3 個等量分配；單一標註者，κ 0.988 是同一 session 重標；英文為主的商業產品可能被低估（`gaps/g12-census.md`） | 2026-12-17 [G12 第 11 節](experiments/g12-extraction-census.md)同模型重標，EXCL 非 UI 從 28/30 [0.779, 0.992] 降至 23/30 [0.577, 0.901]，不穩。單一模型家族，僅供內部參考。未另抽商業產品 |
| R24 | 位移單位不一致，報出的位置錯 | 高 | 中 | tree-sitter 的欄位是 UTF-8 位元組，當成字元欄時每個漢字多算 2 欄；各工具共有四種以上的單位（`verify/engines-extraction.md` V5） | 統一換算；含漢字與 BMP 以外字元的測試 |
| R25 | 自動修正破壞 ICU、placeholder、markup 或跳脫 | 中 | 高 | Vale 修正在 JSON 仍合法時破壞 ICU（V3）；formatjs verify 漏掉被刪的分支（V8）；PO 換行、`\u` 跳脫、字元參照會讓位元組層級的定位漏抓，joplin.po 有 2.5% 的漢字 msgstr 在兩個漢字之間換行（V13） | 預設只回報；解碼、位移對照、重新編碼後再替換；獨立的結構比對器（ADR 0008） |
| R26 | 測試路徑的命名慣例沒有被涵蓋 | 中 | 中 | round 1 的測試路徑規則漏掉 `*.check.ts`、`scripts/check-*`、`*seed*`，這些檔案有 7,604 個字面值，占「模糊」組的 27.5%（`verify/engines-extraction.md`）；G12 的 `scripts/` 樣本 4 筆中 2 筆是 UI | 可設定的排除；scripts 與 seed 標低信心，不丟棄 |
| R27 | agent 刪除內容來消除發現 | 高 | 高 | 外部研究：最大的模型單獨作業 125 次中 44 次以刪除新加入的檔案「消除」問題；關掉刪除偵測後由 9 次增為 65 次（共 375 次）；作者有利益衝突（`verify/integration-evaluation.md` B9） | 字串消失列為發現；CI 是關卡（ADR 0008、0009） |
| R28 | 用斷詞過濾會藏掉真錯誤 | 中 | 中 | ICU 斷詞至少藏掉 26 個；jieba 加大詞典藏掉約 140 個；兩者都避不開「租用戶」這類誤報（`verify/integration-evaluation.md` D4） | 不用斷詞當精確度過濾（ADR 0005） |
| R29 | 複數分支檢查誤判非複數的 key | 中 | 低 | gitea 與 excalidraw 有 `_one`／`_many` 結尾、但不是複數的 key；xcstrings 要走訪 substitutions（`verify/engines-extraction.md` V14） | i18next 後綴要確認有同名 `_other` |
| R30 | 大型 repo 的效能沒有量過 | 中 | 中 | 只量到 26.3 MB；量測時跳過大於 1 MB 的檔案；60 秒可讀 140–350 MB 是外推；60 秒與 1 GiB 是執行這項實驗的 agent 自訂的門檻（`gaps/g12-census.md` §3.8） | 串流輸出；Phase 5 在大 repo 實測 |
| R31 | 擷取用的相依套件在第一次使用時連網下載 | 中 | 中 | tree-sitter-language-pack 第一次使用時從 GitHub 下載 25 MB 套件，雜湊也來自同一來源（`verify/engines-extraction.md` V6） | D6（2026-12-17）：MVP 參考引擎只用 Python 標準函式庫；要不要加這類 parser，由 Phase 3 之後的擷取需求閘門決定。若採用，先取得並釘版 |

## 5. 整合與安全

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R32 | 被掃描的字串偽造或停用 CI annotation | 中 | 高 | GitHub workflow command 有 `::stop-commands::`；toolkit 的跳脫規則是訊息跳脫 `%`、CR、LF，屬性另跳脫 `:`、`,`（`verify/integration-evaluation.md` A5，VERIFIED） | 跳脫；不回顯長字串；在本機容器測（ADR 0009） |
| R33 | 惡意或有弱點的 skill；skill 注入 | 中 | 高 | Skill-Inject：前沿模型的攻擊成功率最高 80%；31,132 個 skill 中 26.1% 至少有一項弱點（`verify/integration-evaluation.md` B11） | skill 只含指示、不附腳本；釘版 |
| R34 | 把 agent 整合當品質關卡，但 agent 不一定載入或執行 | 高 | 中 | Codex 只略過明確標為 untrusted 的專案；Gemini CLI、Junie、Zed 有信任閘門；Claude Code 超出預算時先拿掉最少被叫用的 skill 描述（`verify/integration-evaluation.md` A1、A3、E4）；agent 自稱跑過檢查，無法從產出物驗證（round 1，`dossiers/agent-ci-integration.md`） | CI 是唯一的關卡；skill 描述短、英文開頭 |
| R35 | CI 平台的上限讓大型舊 repo 的結果顯示不全 | 高 | 中 | annotation 每個 step 每類 10 個、每個 job 50 個；SARIF gzip 後 10 MB，每個 run 最多 25,000 個 result，只保留嚴重度最高的 5,000 個；GitLab 沒有 baseline 時的行為 UNKNOWN（`verify/integration-evaluation.md` A5–A7） | `--changed`、job summary、baseline 檔；文件寫明限制 |
| R36 | MCP 規格持續變動 | 中 | 中 | 2026-07-28 版移除 session 與 `initialize` 握手；Roots、Sampling、Logging 列為 deprecated（`verify/integration-evaluation.md` A4） | MCP 延後，做成 CLI 的薄包裝（ADR 0009） |
| R37 | 匯出的 Vale 套件漏掉漢字 | 中 | 中 | Vale 預設的字界樣板會讓夾在漢字之間的詞靜默漏抓（`verify/engines-extraction.md` V1） | 匯出時逐條設定，並在漢字文字上測 |

## 6. 相依套件與供應鏈

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R38 | zhtw-mcp 的版本、簽章、維護者與授權問題 | 高 | 中 | 不在 crates.io；滾動的 `latest` release 會覆蓋檔案；沒有簽章或 attestation；版本一直是 0.1.0；90 天內 38/40 個人工 commit 來自同一人；依標籤推斷有 45 條規則源自 CC BY-SA 4.0 專案（REPORTED），另 10 條的上游也承接 CC BY-SA 內容，第三方聲明都沒有列（`experiments/e2-lexical.md`；`verify/licences.md` C9） | 不內附、不當預設；只做使用者安裝的建議級轉接器，記 sha256；不匯入它的規則資料（ADR 0005） |
| R39 | 斷詞詞典與 ICU 資料帶來授權義務 | 低 | 中 | CKIP 工具是 GPL-3.0；CKIP 衍生的詞典不可用；內附 ICU 的 cjdict 會帶 Libtabe 與 IPADIC 的聲明（`verify/licences.md` X4） | 不用斷詞；若真的需要，用執行環境的 `Intl.Segmenter`，不再散布資料 |

## 7. 授權與來源

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R40 | 授權愈晚定，改的成本愈高 | 低 | 中 | 把 MIT 改成 Apache-2.0 要所有既有貢獻者同意（`verify/licences.md` C13） | 已處理：D1 在 2026-12-17 定案（方案 C），當時還沒有任何外部 PR；`LICENSES/` 與 `REUSE.toml` 已加上。之後若要改程式碼授權，仍要所有既有貢獻者同意 |
| R41 | OGDL 顯名出錯，授權自始無效 | 低 | 高 | OGDL 第 3.2 條：未依規定顯名，授權自始不生效；第 6.3 條有使用者賠償條款；樂詞網衍生的檔案不能以 CC0 釋出（`verify/licences.md` C1、C13） | 由程式產生三段式顯名；REUSE 管理（`LICENSES/`、`REUSE.toml` 已在 2026-12-17 加上）；含樂詞網衍生內容的檔案不用 CC0 |
| R42 | copyleft 或自訂授權的語料字串進到 repo | 中 | 高 | Phase 0 乾淨層 92.9% 是 copyleft 或自訂授權；工作筆記中有幾組含語料字串的實驗檔（`verify/licences.md` C12；`verify/engines-extraction.md`） | 推送允許清單（O3）：Phase 0 的推送（commit a624fa3）照這個做法，語料字串都留在工作筆記；CI 檢查（有 CI 之後） |
| R43 | 受限來源的文字被改寫或摘錄進 repo | 中 | 高 | 教育部標點符號手冊 CC BY-NC-ND 2.5 TW；教育部辭典 CC BY-ND 3.0 TW；WCAG 文件授權禁止把改作當技術規格發布；AWS、IBM 網站與 Microsoft Learn 的使用條款有限制（`verify/licences.md`） | 只引用名稱、章節與編號；n-gram 重疊檢查 |
| R44 | 套件中繼資料的授權與授權檔不一致 | 中 | 中 | 好幾個來源兩者不同，例如 carbon-website 的 package.json 寫 MIT、LICENSE 是 Apache-2.0（`verify/licences.md`） | SOURCES.md 以授權檔為準 |
| R45 | held-out 題目的條款不明，且有少數與語料重複 | 中 | 中 | codex 輸出的使用條款 UNKNOWN；360 題中 15 題與量測語料的字串完全相同（`experiments/e1-heldout.md` §11、§12） | D5（仍待決；D3 選 (c) 之後，公開 E1 題目不再是對外品質宣稱的前提，優先度降低）。母語人士撰寫的新評估不在計畫內（D3） |
| R46 | UIMC 沒有授權，不能重用它的規則或詞表 | 高 | 低 | 2026-12-16 仍沒有授權檔（`verify/critic.md` §10；`gaps/g11-competitors.md`） | 不重用、不複製；聯絡作者要先經同意（D8） |

## 8. 定位與採用

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R47 | 沒有人要用：需求證據只有 star 與安裝數 | 高 | 高 | UIMC 與 jdkato/microcopy 都是 0 star；humanizer 類 skill 有上千 star，但方向與本專案相反（`verify/critic.md` G15；`gaps/g11-competitors.md` §7） | 訪談 5–8 個團隊或問卷；先做低成本的 CI 用法 |
| R48 | LLM 寫的 zh-TW 介面文字可能本來就少漏用語，削弱核心價值 | 中 | 高 | UIMC 的評估紀錄（REPORTED，單一評分者）：只給 brief 時 315 則字串的中國用語 0.0%（0–1%），linter 當過濾器是 −1 pp [−3, 0]。反方向：Lyu 等量到繁體提問時平均 37.5 個詞錯置，但任務不是寫介面文字（`gaps/g11-competitors.md` §4.3、§7；`verify/integration-evaluation.md` B12） | G4 不做（D4 選 (c)），這個風險不會量。價值更依賴缺資訊與情境規則，以及人寫或舊系統留下的文字 |
| R49 | 平台自己就做得到：AI QA 與自訂檢查 | 中 | 中 | 13 個 TMS／CAT 中 4 個（4/13 = 0.308 [0.091, 0.614]）有 AI QA 的一手文件（VERIFIED），Trados 是宣稱（REPORTED）；Weblate 可接本機模型，所以「離線」不再是 AI 路線的硬限制；Crowdin Enterprise 與 Weblate 的自訂檢查可以寫依 key 的規則（`gaps/g11-competitors.md`） | 規則包匯出到這些平台（ADR 0001）。D3 選 (c) 之後不公開精確度當品質宣稱，所以不能用量測數字當區隔 |
| R50 | 名稱混淆，商標狀態不明 | 中 | 中 | formosa-humanizer、`formosa-mcp` 與 `@formosa-mcp` scope（約 50 個套件）、OpenFormosa；商標 UNKNOWN（`verify/licences.md` C14） | D7；套件不用這兩個名稱 |
| R51 | 過度宣稱 | 中 | 高 | UIMC 已經做依角色的檢查；REQUIREMENTS §十、§十六 禁止宣稱官方標準、業界最佳或法規遵循 | 文件用詞規則（[AGENTS.md](../../AGENTS.md)）；審查；不對外宣稱品質（D3）；不稱 `formal` 為臺灣標準（D2） |

## 9. 維護與流程

| ID | 風險 | 可能性 | 影響 | 證據 | 處理 |
|---|---|---|---|---|---|
| R52 | 維護負擔與詞表漂移 | 中 | 中 | E1 報告估計活躍專案每月 1–2 天（判斷，`experiments/e1-eval.md` §14） | 誤報回報流程；迴歸測試；封存 held-out |
| R53 | 沿用 round 1 沒查核過的數字 | 中 | 中 | round 1 有些工具行為的數字是模擬出來的，例如 twlint 的標記數 1,043，實跑是 514；round 2 的更正沒有回寫到 dossier 與來源清單（`verify/competitors-lexical.md`；`verify/critic.md` G8） | 一律用最新一輪的數字；使用合併後的 [sources.md](sources.md) |
| R54 | 外部來源沒有版本，引用會漂移 | 中 | 低 | l10n.tw 在 HackMD，沒有版本；IBM Style 文件擋自動化存取，Carbon 只能用封存快照（`verify/style-locale-content.md`） | 每次引用記 sha256 與日期；只改編封存的開放快照 |
