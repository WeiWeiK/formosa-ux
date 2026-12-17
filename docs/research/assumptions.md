# 假設清單

- 狀態：Phase 0 版本。2026-12-17 依擁有者的決定（D1、D2、D3、D4、D6）更新受影響各列的「下一步」欄；「狀態」與「證據」欄沒有改。
- 證據日期：Phase 0 為 2026-12-16，Phase 1 補記為 2026-12-17。
- 相關文件：[風險清單](risks.md)、[MVP 範圍](../planning/mvp.md)、[分階段計畫](../planning/roadmap.md)、[實驗紀錄](experiments/README.md)、[Phase 0 研究報告](phase-0-report.md)。

> 引用說明：文中的 `verify/…`、`experiments/…`、`gaps/…`、`dossiers/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](../planning/requirements-summary.md)。方括號內是 95% 信賴區間。「round 1 zh-linters H2」這類編號，指 round 1 該研究主題列出的第 2 個可測假設。

## 1. 狀態的意思

| 狀態 | 意思 |
|---|---|
| 成立 | Phase 0 量過，結果支持 |
| 部分成立 | 量過，只有一部分支持，或只在某些條件下成立 |
| 不成立 | 量過，結果推翻原本的說法 |
| 未測 | 沒有量過 |
| 未測，有外部證據 | 本專案沒有量，只有別人的研究或文件 |

重要限制：Phase 0 的「量過」幾乎都由同一個模型家族的代理標註，沒有臺灣母語人士參與（`verify/critic.md` G1、G20）。「成立」不等於經過母語驗證。

2026-12-17 的兩個決定改變了「下一步」：

- D3 選 (c)，不出母語標註的預算。依賴母語標註的下一步都不在計畫內，有預算時才重新打開。證據欄中 Phase 0 自己量到的數字只當內部參考。
- D4 選 (c)，G4、G6、G7 不做。依賴這三個實驗的假設維持原本的狀態（未測），目前沒有計畫中的測試。要重新考慮，需擁有者另外明確同意。

## 2. 產品前提

| ID | 假設 | 狀態 | 證據 | 下一步 |
|---|---|---|---|---|
| A01 | LLM 寫的 zh-TW 介面文字，中國用語、稱謂混用、標點寬度不一致的比例，高於已上線的人工翻譯語系檔（REQUIREMENTS §二；round 1 zh-tw-style H6） | 未測，有外部證據 | 本專案沒有量（`verify/critic.md` §4）。支持方向：Lyu 等，11 個 LLM 在繁體提問時都更常給出中國用語，平均 37.5 個詞錯置，但任務是依定義答一個詞（`verify/integration-evaluation.md` B12）。反方向：UIMC 的評估紀錄（REPORTED，單一評分者），只給 brief 時 315 則字串的中國用語 0.0%（0–1%，`gaps/g11-competitors.md` §4.3、§7） | 沒有計畫中的測試：D4 選 (c)，G4 不做 |
| A02 | 臺灣的產品團隊需要 zh-TW 介面文案檢查器，而且會採用 | 未測 | 只有 star 與安裝數；UIMC 與 jdkato/microcopy 都是 0 star（`verify/critic.md` G15；`gaps/g11-competitors.md` §7） | 訪談或問卷 |
| A03 | 現有工具沒有做到 Formosa UI 層的主要能力 | 部分成立 | 13 個 TMS／CAT 中，zh-TW 專屬檢查 0/13 [0.000, 0.247]、依角色檢查 0/13；競品最高分是 UIMC 的 3.5/8；擴充市集 0/1,046、PyPI 名稱 0/110、Vale 套件庫中文套件 0/45。但 UIMC 已做依角色的檢查；4/13 = 0.308 [0.091, 0.614] 有 AI QA；PyPI 站內搜尋與 4 個 Chrome 上架頁是 UNKNOWN（`gaps/g11-competitors.md`） | 不宣稱「第一個」；差異化見 ADR 0001 |
| A04 | 確定性規則能抓到相當比例的非詞彙缺陷 | 部分成立 | E1 判定 PARTIAL：68/141 = 0.482 [0.397, 0.568]，clean 誤報 3/160 = 0.019 [0.004, 0.054]；語氣類 58/88 = 0.659 [0.550, 0.757]；情境類 10/53 = 0.189 [0.094, 0.320]（`experiments/e1-eval.md` §5） | 母語撰寫的新 held-out 不在計畫內（D3 選 (c)）；內部開發集的結果只當內部參考 |
| A05 | 依 UI 角色的小規則集，召回 ≥ 50% 且 clean 上 0 誤報（round 1 zh-linters H2） | 部分成立 | 召回 0.482，未達 0.50；clean 誤報 3/160，不是 0 | 同上 |
| A06 | 有結構化情境事實時，缺資訊規則可行 | 部分成立 | 把事實換成引擎看得懂的欄位後，情境類由 10/53 升到 14/53；事後估計的上限 0.894，偏樂觀；事實沒有資料來源（`experiments/e1-eval.md` §10、§13；`verify/critic.md` G3） | 2026-12-17 [CF1](experiments/cf1-context-facts-trial.md) 已完成，建議延後缺資訊規則（O2） |
| A07 | 把規範放進 agent 的 context（AGENTS.md、skill），生成的文案會變好（REQUIREMENTS §十九） | 未測，有外部證據 | context file 整體不提升任務成功率、成本多 20% 以上；Guardrails 沒有任何條件顯著（p = 0.077）；SkillsBench「完整文件式」只有 5 題（`verify/integration-evaluation.md` B1、B5、B7） | 沒有計畫中的測試：D4 選 (c)，G6 不做；AGENTS.md 與 skill 只當建議性的整合 |

## 3. 用語

| ID | 假設 | 狀態 | 證據 | 下一步 |
|---|---|---|---|---|
| A08 | zhtw-mcp 在真實 zh-TW 介面文字上誤報低於 2%，可當預設後端（round 1 zh-linters H5） | 不成立 | E2 主設定下，乾淨層旗標中誤報占 83/100 = 83.0% [74.2, 89.8]；按紀錄計的標記率 1,515/53,332 = 2.84% [2.70, 2.99]，按唯一字串計 3.23%。另一組設定與標註方案下，VS Code 60 筆樣本中明確誤報至少 18% [9.5, 30.4]，另有 72% 可爭議（`experiments/e2-lexical.md`；`verify/competitors-lexical.md`）。若兩位母語審稿人判誤報 ≤ 10%，T1 結論改變；T2 標記率 2.84% 仍不通過（`experiments/e2-lexical.md` §5.3） | ADR 0005：zhtw-mcp 不當預設後端。母語審稿不在計畫內（D3 選 (c)），T1 的結論不會再檢驗 |
| A09 | 1,903 個只見於簡體的字，在臺灣文字上 0 誤報（round 1 terminology H4） | 成立 | 最新量測：P5（55,868 個字串）上命中 2 次，都是真漏字，0 誤報（`gaps/g5-lexical-middle.md` §6）。round 2 在 VS Code、AOSP、Common Voice 共 50,845 句上也是 0 誤報；16 個專案的 zh-TW 字串另有命中，逐句看過都是殘留的簡體字。但召回低：round 2 的三份語料至少 25 句含簡體或非臺灣標準字形，它只抓到 2 句（2/25 = 8% [1.0, 26.0]）（`verify/competitors-lexical.md` §7、§8） | 加 S2′ |
| A10 | 加入 GB2312 有而 Big5 沒有的字（排除少數有正當用途的字），仍然 0 誤報 | 成立 | S2′ 281 字在 P5 上命中 23 次，全是真漏字；每萬字串誤報的單尾 95% 上界 0.54（`gaps/g5-lexical-middle.md` §6） | — |
| A11 | 一份人工審查的中間詞表可以用 error 等級發布（門檻同 round 1 nlp H2：每詞 ≥ 299 個正確用法機會且 0 誤報） | 不成立 | 195 詞中 0 詞達到；只有 2 個詞的機會數超過 299，而且在臺灣用法下幾乎每次都被誤報（`gaps/g5-lexical-middle.md`） | 詞彙層只出 warning／info |
| A12 | 依英文原文詞義加臺灣詞界保護，可以把詞彙層的誤報占比降到 10% 以下 | 未測 | P5 上的誤報有 61% 是詞義在臺灣本來就成立，37% 是跨詞界湊出來的；這兩項對策都還沒實作或量測（`gaps/g5-lexical-middle.md` §9） | Phase 2 |
| A13 | 斷詞（ICU、jieba）可以提高用語檢查的精確度 | 不成立 | ICU 斷詞至少藏掉 26 個真錯誤，它能擋下的非錯誤，例外清單本來就處理得了，淨效果是負的；jieba 加大詞典在較長的詞內藏掉約 140 個；兩者都擋不下「租用戶」這類誤判（`verify/integration-evaluation.md` D4）。round 1 的 nlp H3 比的是 CKIP；CKIP（GPL-3.0）在 round 2 沒有重跑（`verify/licences.md` X4） | 不用斷詞過濾 |
| A14 | 依 ICU 字界寫的情境規則，在 1,000 則介面字串上精確度 ≥ 95%（round 1 lint-engines H2） | 未測（相關量測不利） | 沒有跑 1,000 則的量測；但 A13 顯示 ICU 字界在介面短字串上是淨損失（`verify/critic.md` §6） | — |
| A15 | Phase 0 的「乾淨層」語料可以當誤報基準 | 部分成立 | 只是相對乾淨：挑選方式有循環，E2 的誤報樣本裡有 2 筆真漏字；92.9% 是 copyleft 或自訂授權，不能公開（`verify/critic.md` §6；`verify/licences.md` C12） | 改用 P5 |
| A16 | 樂詞網網站的 ODS 下載檔與 OGDL 開放資料版本相同 | 部分成立 | 15284 相同；15406 實質相同（863/865）；15275 的 ODS 是 CSV 的子集；15416 約 1.7% 不同，要逐筆確認（`gaps/g5-lexical-middle.md` §3） | 一律取 OGDL CSV |
| A17 | 教育部辭典全文可以拿來做臺灣詞界保護 | 不成立（授權） | 教育部辭典是 CC BY-ND 3.0 TW（`verify/licences.md` C2；`gaps/g5-lexical-middle.md` §11） | 用 OGDL 臺灣欄與自編清單 |
| A18 | OpenCC 把 zh-CN 轉成繁體的字串，可以代表 LLM 的漏字分布（round 1 nlp H7） | 未測 | — | 沒有計畫中的測試：D4 選 (c)，G4 不做 |

## 4. 角色、情境、慣例與原則

| ID | 假設 | 狀態 | 證據 | 下一步 |
|---|---|---|---|---|
| A19 | key 名稱可以推斷 UI 角色；名詞型 ≥ 85%、動詞型 ≤ 60%（round 1 extraction H4） | 部分成立 | 整體 73/80 = 0.91 [0.83, 0.96]，嚴格判定 0.83；名詞型 45/48 = 0.94 [0.83, 0.99]；動詞型 18/22 = 0.82 [0.60, 0.95]，「≤ 60%」的預測不成立，但仍比名詞型低。單一標註者，而且只適用有語系檔的專案（`verify/engines-extraction.md` V11） | 2026-12-17 [V11 同模型重標](experiments/g12-extraction-census.md)寬鬆 67/80 [0.738, 0.911]，嚴格 61/80 [0.654, 0.851]。嚴格判定下的 P2 結論不穩（第 11.4 節）。單一模型家族，僅供內部參考 |
| A20 | key 推斷的角色可以觸發依角色的缺資訊規則 | 不成立 | 只在 key 角色下有旗標的 30 則中，3 則有用：0.100 [0.021, 0.265]（`experiments/e1-eval.md` §11）。與 A19 的 0.91 意義不同（`verify/critic.md` G13） | key 推斷的角色不觸發 error（ADR 0006） |
| A21 | 臺灣 repo 多半把 zh-TW 放在標準語系檔 | 不成立 | 有語系檔（≥ 20 個 zh-TW 值）13/33 = 39.4% [22.9, 57.9]；有硬編碼（≥ 20 個候選字串）30/33 = 90.9% [75.7, 98.1]；只有語系檔 3/33（`gaps/g12-census.md`） | MVP 含 T3 |
| A22 | round 1 的「只有 1/10 的 repo 把 zh-TW 放在標準語系檔」可以外推 | 不成立 | 0.10 落在 G12 的區間 [22.9, 57.9] 之外；round 1 是 10 個 JS 系方便樣本（`gaps/g12-census.md`） | — |
| A23 | PO、ARB、XLIFF、`.properties`、TOML 在臺灣 repo 常見 | 不成立（樣本內） | 0/33，CP 上界 10.6%（`gaps/g12-census.md`） | 延後這些 parser |
| A24 | 17 條內容設計原則，各有至少 3 個組織支持 | 部分成立 | 16/17 條的核心主張 VERIFIED；#15 CONTESTED（GNOME 反對）；78 筆引用中 71 筆支持（91.0% [82.38, 96.32]）、6 筆部分支持、1 筆不支持；19 個附屬子句中 10 個有 ≥ 3 個組織、8 個只有 1–2 個、1 個 CONTESTED（`gaps/g16-principles.md`） | 只有 1–2 個組織的子句不寫成國際共識 |
| A25 | 有爭議的慣例存在一個「臺灣標準」 | 不成立 | 你／您在各產品分裂；Microsoft 指南用「您」；原則 #15 CONTESTED（`verify/style-locale-content.md`；`gaps/g16-principles.md`） | profile 開關。D2 選了具名預設 `formal`（「您」、祈使句前多半加「請」、全形 UI 冒號），這是擁有者的選擇，不是臺灣標準；這個假設仍不成立 |
| A26 | 你／您的選擇依產品領域而定，例如政府與金融偏「您」、開發工具偏「你」（round 1 intl H3） | 未測 | 沒有找到臺灣使用者偏好的研究或調查（`verify/critic.md` §5） | 調查 |
| A27 | 刪掉「請」的確定性規則會有大量誤報（round 1 intl H1） | 未測 | 原型沒有「請」的開關，held-out 上無法偵測（`experiments/e1-eval.md` §8） | Phase 2 做「請」的開關；`formal` 要求祈使句前多半加「請」（D2） |
| A28 | 17 條原則都能寫成原創的規則紀錄，不必照抄來源（round 1 intl H5） | 未測 | 沒有做過 n-gram 重疊檢查。相關事實：17/17 條原則都至少有一個可改編的支持來源，最薄的是 #4 與 #14b（只有 GOV.UK）、#17（只有 Microsoft 封存的快照與 Win32 指南）（`gaps/g16-principles.md`） | Phase 2 做 n-gram 重疊檢查 |

## 5. 擷取、修正與效能

| ID | 假設 | 狀態 | 證據 | 下一步 |
|---|---|---|---|---|
| A29 | 修正後重新解析通過，就代表修正安全 | 不成立 | Vale 修正後 JSON 仍合法，但 ICU 已被破壞（`verify/engines-extraction.md` V3） | 獨立的結構比對器 |
| A30 | formatjs verify 可以當修正前後的關卡，召回 ≥ 95%（round 1 extraction H2） | 部分成立 | 抓得到 Android、Apple、ICU 的多數破壞，0 誤報；但 Android 同語系執行會中止，ICU 模式不檢查被刪除的 select／plural 分支與 zh 的複數類別（`verify/engines-extraction.md` V8） | 自寫比對器 |
| A31 | parser 定位的區段替換，能讓檔案其他位元組不變（round 1 extraction H1） | 部分成立 | 12 個 fixture 都只改到 1 行；但只測了「目標詞以字面寫在單一葉節點內」。PO 自動換行、`\u` 跳脫、字元參照、續行都會讓位元組層級的定位漏抓（`verify/engines-extraction.md` V13） | 解碼、位移對照、重新編碼 |
| A32 | MVP 不需要增量掃描 | 成立（只限 ≤ 26.3 MB） | 3 個 repo 最多 5.09 秒、423 MiB；ast-grep 在同一個 26.3 MB 的 repo 上 2.42 秒、196 MiB（round 1 extraction H9 的門檻是 30 秒、1 GB，但 repo 條件不同）。大於 1 MB 的檔案被跳過；更大的 repo 是外推（`gaps/g12-census.md` §3.8） | Phase 5 實測大 repo |
| A33 | 預設排除測試路徑是必要的 | 成立 | 12/33 的 repo 有 ≥ 10% 的漢字落在排除路徑；測試路徑樣本 21/21 不是 UI（`gaps/g12-census.md`） | — |
| A34 | tree-sitter 可以離線使用 | 部分成立 | tree-sitter-language-pack 第一次使用要從網路下載；快取後可離線（`verify/engines-extraction.md` V6） | 先取得並釘版 |
| A35 | 由規則資料產生的 Vale 套件，結果與自寫比對器相同（round 1 lint-engines H1） | 部分成立 | 合成基準上三者都找到 6,034 筆、位置相同；但只在純段落文字成立，Vale 與 textlint 預設的檢查範圍不同（連結文字、引言區塊），Vale 預設的字界樣板會漏掉漢字（`verify/engines-extraction.md` V1、V12） | 匯出時逐條設定並測試 |
| A36 | Rust 預編譯套件可在 CI 映像中 10 秒內離線安裝（round 1 lint-engines H6） | 未測 | — | D6（2026-12-17）：MVP 用 Python 標準函式庫；Phase 3 之後的編譯核心閘門要用到時再測 |
| A37 | 不含語系 key 的擷取器，誤報比 Vale 的 tree-sitter 檢視少（round 1 lint-engines H5） | 未測 | — | — |

## 6. 整合與安全

| ID | 假設 | 狀態 | 證據 | 下一步 |
|---|---|---|---|---|
| A38 | Codex 不載入未受信任專案的 AGENTS.md | 不成立（round 1 說法已更正） | 只有明確標為 untrusted 的專案才略過；沒有信任紀錄的情況（CI、第一次開啟）照常載入（`verify/integration-evaluation.md` A3） | — |
| A39 | Claude Code 只讀 `.claude/skills/`，其他多數 agent 讀 `.agents/skills/` | 成立 | 逐一查證原始碼或官方文件；Copilot 依介面而異，Grok Build 的 Terminal UI 不讀專案的 `.agents/skills/`（`verify/integration-evaluation.md` A1） | 兩處都放 |
| A40 | 同一個 skill 用 symlink 放兩處，只會出現一次（round 1 agent-ci H8） | 部分成立 | Claude Code 文件說 symlink 到同一目標只載入一次；OpenCode 解析實際路徑並依 ID 去重；其他 agent 沒有測（`verify/integration-evaluation.md` A1） | Phase 4 |
| A41 | 15 行以內的 AGENTS.md 片段能讓 agent 執行檢查器（round 1 agent-ci H1） | 未測，有外部證據 | 檔案點名的工具每題平均被呼叫 2.5 次，沒點名時少於 0.05 次（`verify/integration-evaluation.md` B1） | 沒有計畫中的測試：D4 選 (c)，G6 不做 |
| A42 | skill 描述用中文、英文或雙語，觸發率不同（round 1 agent-ci H2） | 未測 | 只知道成本：Codex 以位元組估 token，中文描述每字約是英文的 3 倍（`verify/integration-evaluation.md` E4） | 沒有計畫中的測試：D4 選 (c)，G6 不做；描述照 ADR 0009 以英文開頭 |
| A43 | 裝了很多 skill 時，Formosa 的描述會被截掉（round 1 agent-ci H3） | 部分成立（文件與原始碼） | Claude Code 先拿掉最少被叫用的 skill 描述；Codex 先把所有描述平均截短，只有連名稱都放不下時才全部移除（`verify/integration-evaluation.md` E4）。沒有實際裝 40 個 skill 測 | — |
| A44 | agent 會刪除內容來消除檢查器的發現（round 1 agent-ci H4） | 未測，有外部證據 | Wynter：最大的模型 125 次中 44 次；作者有利益衝突（`verify/integration-evaluation.md` B9） | 字串消失列為發現 |
| A45 | 未跳脫的 `::error`、`::stop-commands::` 能偽造或停用 annotation（round 1 agent-ci H5） | 未測（機制已在文件與原始碼查證） | toolkit 的跳脫規則與 `stop-commands` 都已查證（`verify/integration-evaluation.md` A5） | 本機容器測試 |
| A46 | 同一個 step 的第 11 個 warning 會被丟掉，CJK 標題正常顯示（round 1 agent-ci H6） | 部分成立（上限已查證） | 每個 step 每類 10 個的上限已查證；CJK 顯示要線上 repo 才能測（`verify/integration-evaluation.md` A5） | O3 的線上測試 repo（仍待決） |
| A47 | 以規則 ID、路徑、正規化文字算出的指紋，在行號變動時保持穩定（round 1 agent-ci H7；lint-engines H3 的 context-hash 抑制） | 未測 | — | Phase 4 |
| A48 | 私人 repo 沒有 Code Security 時上傳 SARIF 會被拒（round 1 agent-ci H9） | 未測 | 文件寫明 code scanning 只在公開 repo，或啟用 Code Security 的組織 repo 可用（`verify/integration-evaluation.md` A6） | 要私人測試 repo（O3 的線上測試 repo，仍待決） |
| A49 | LLM judge 在 zh-TW 介面字串上夠可靠，例如能找出植入的中國用語（round 1 nlp H5） | 未測，有外部證據（反對） | AMTA 2026：中文漏掉 77.2% 的 bug；Fu 與 Liu：跨語言判決一致性 κ 約 0.3（`verify/integration-evaluation.md` B14、B19） | 只當輔助。目前沒有人工裁決資料（D3），也不把專案內容送到外部 AI 服務（D4），所以不用 |

## 7. 授權與名稱

| ID | 假設 | 狀態 | 證據 | 下一步 |
|---|---|---|---|---|
| A50 | 只用 MIT 就能涵蓋程式碼、規範、資料與語料 | 不成立 | MIT 字面上不適合資料與文件；樂詞網（OGDL）、Unicode、Apache 資料仍要另外標示（`verify/licences.md` C13） | D1 已決定（2026-12-17）：方案 C，用 REUSE 3.3 分開標示 |
| A51 | CC BY 4.0 與樂詞網的 OGDL 相容 | 成立 | OGDL 第 4.2 條；含樂詞網衍生內容的檔案不能用 CC0（`verify/licences.md` C1、C13） | — |
| A52 | 完全同名的套件、帳號與網域都還空著 | 成立（2026-12-16） | 套件庫、GitHub 帳號與網域都查過（`verify/licences.md` C14） | 發布前重查 |
| A53 | FORMOSA UX 沒有商標衝突 | 未測（UNKNOWN） | TIPO、USPTO、WIPO 的檢索都需要瀏覽器（`verify/licences.md` C14） | D7 |
| A54 | codex 產出的題目可以放進 repo | 未測（UNKNOWN） | 使用條款沒有查證（`experiments/e1-heldout.md` §12） | D5（仍待決；D3 選 (c) 之後優先度降低） |
