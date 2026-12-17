# MVP 範圍提案

- 狀態：提案（Proposed）。2026-12-17 依擁有者的決定（D1、D2、D3、D4、D6、O4）更新，見 [decisions-needed.md](decisions-needed.md)。仍待決的事項在文中註明，例如 O2。
- 證據日期：Phase 0 為 2026-12-16，Phase 1 補記為 2026-12-17。
- 相關文件：[分階段計畫](roadmap.md)、[ADR 索引](../adr/README.md)、[Phase 0 研究報告](../research/phase-0-report.md)、[實驗紀錄](../research/experiments/README.md)、[風險清單](../research/risks.md)、[假設清單](../research/assumptions.md)。

> 引用說明：文中的 `verify/…`、`experiments/…`、`gaps/…`、`dossiers/…`、`spikes/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](requirements-summary.md)。方括號內是 95% 信賴區間，計算方式依各實驗報告，多數是 Clopper-Pearson 精確區間。「ADR 0005」這類編號見 [ADR 索引](../adr/README.md)。標籤都出自單一模型家族，量測數字只當內部參考（D3），不是產品的品質宣稱。

## 1. 這份文件的用途

- REQUIREMENTS §二十 要求 Phase 0 結束時提出 MVP 範圍與分階段計畫。本文件寫 MVP 的範圍、不做的事、驗收條件與資料模型草圖。
- MVP 對應 REQUIREMENTS §十七 的 Phase 3「最小可執行核心」。Phase 1、2 是它的前置工作，見 [roadmap.md](roadmap.md)。
- 這是提案，不是決定。ADR 0001–0012 已在 2026-12-17 全部 Accepted（O4）。本文件的範圍邊界（O2）只有一部分隨 ADR 0001、0009 接受；缺資訊規則是否進 MVP、CI 原生格式放在哪個階段仍待決，Phase 1 結束前都可以改。

## 2. 目標

MVP 是一個離線、確定性的檢查器。它讀使用者可見的 zh-TW 產品介面文字，依穩定的規則 ID 回報問題，結果可以在 CI 當關卡。

MVP 要證明三件事：

1. 規則資料（YAML 或 JSON，加 JSON Schema）可以當單一事實來源。引擎、AGENTS.md 片段與日後的匯出都讀同一份資料（ADR 0002、0003）。
2. 會擋 CI 的 error 級發現，在可散布的臺灣文字上幾乎沒有誤報（ADR 0005）。
3. 不用 AI 的團隊與 AI agent，都能用同一個 CLI 與同一份 JSON 報告接入（ADR 0009）。

MVP 不證明召回夠高。Phase 0 的召回與精確度數字，標籤都來自同一個模型家族（Claude，加上由 Claude 審核的 codex 字句），κ 是同家族的重測一致度，不是不同標註者之間的一致度。D3 選 (c)，不出母語標註的預算，所以這些數字，以及日後只有同一模型家族標籤的數字，都只當內部參考，不當對外的品質宣稱。見第 7 節。

## 3. 目標使用者（假設，未驗證）

- 把 zh-TW 文字放在語系檔或程式碼中的開發團隊，想在 CI 擋下明確的問題。
- 會修改使用者可見文字的 AI coding agent，經由 AGENTS.md 片段（日後也包括 skill）呼叫 CLI。

這兩群人是否需要這個工具，Phase 0 沒有直接證據。採用需求的證據只有 star 與安裝數，沒有做過訪談（`verify/critic.md` G15）。詳見 [假設清單](../research/assumptions.md)。

## 4. 範圍

### 4.1 MVP 包含

| 項目 | MVP 內容 | 主要證據 | ADR |
|---|---|---|---|
| 規則資料 | 規則、字集、用語、profile 都存成 YAML 或 JSON，用 JSON Schema 驗證。規則 ID 穩定，格式如原型的 `FUX-EMO-003`。 | 原型 S1 有 39 條規則（35 條缺陷規則，加 4 個預設關閉的 `FUX-PROF-*` 開關），規則 1,119 行 YAML，引擎 832 行（`spikes/e1-rules/README.md`、`experiments/e1-eval.md` §14）。比對本身不難：60 行的比對器、Vale、textlint 在同一份基準上都找到 6,034 筆（`verify/engines-extraction.md` V12）。 | 0002、0003 |
| 參考引擎 | Python 標準函式庫，沒有第三方相依（D6，2026-12-17 決定）。規則資料與 JSON Schema 是與語言無關的介面；Phase 3 之後依量測的閘門（安裝摩擦、速度、擷取需求）決定是否加編譯核心。 | 原型只用標準函式庫，不連網、沒有亂數，同一輸入的輸出逐位元組相同（`spikes/e1-rules/README.md`）。 | 0004 |
| 字元層用語（error） | F-min R1（1,903 個只見於簡體的 Unihan 字）、S2′（281 個 GB2312 有而 Big5 沒有的字，已排除「坂」「祢」「咤」）、R3（相容表意字與部首）。 | R1 與 S2′ 在可散布語料 P5（55,868 個去重字串）上命中 25 次（R1 2、S2′ 23），全是真漏字，誤報 0。以字串計，每萬字串誤報的單尾 95% 上界約 0.54（`gaps/g5-lexical-middle.md` §6、§9）。R3 沒有在 P5 上執行；在 E2 的 16 個專案語料中 0 次命中（`experiments/e2-lexical.md`），所以「0 誤報」對 R3 沒有資訊量。 | 0005 |
| 詞彙層用語（warning／info） | 只出 warning 或 info，不擋 CI。有英文原文可判斷詞義、而且有「臺灣詞界保護」時才出 warning。多義詞（例如「項目」「文件」「程序」「登錄」「數據」「對象」）是 info，預設不顯示。 | G5 詞表 v1 的 195 詞，沒有一個達到「≥ 299 個正確用法機會且 0 誤報」。warning＋error 旗標的誤報占比 63.5% [57.0, 69.3]（加權 157.4/248）；以 dev 校正、在 test 上量，仍有 42.1% [26.3, 59.2]（16/38）（`gaps/g5-lexical-middle.md`）。F-min 的 R2（7 個 A 類詞）也是詞，不放 error：A 類在 round 1 乾淨層的 13 個專案中，正確用法機會只有 8 個（全是「視頻」跨詞界的情形），0/8 的單尾上界是 31.2%（`verify/integration-evaluation.md` D2）。 | 0005 |
| 語氣與文字規則 | 先放在 held-out 上量過精確度的規則族：情緒（含不必要的道歉、客套、感嘆）、公文腔、行銷。冗詞等其他規則族，要先在 P5 與內部開發集上量過（D3 選 (c) 之後，母語的新 held-out 不在計畫內）。 | 情緒、公文腔、行銷三類規則在 held-out 上標記 53 則，全是缺陷：53/53 = 1.000 [0.933, 1.000]。D_tone 召回 58/88 = 0.659 [0.550, 0.757]（`experiments/e1-eval.md` §1、§5、§7）。依 held-out 類別計的類別對齊精確率較低（例如不必要敬語類 14/42 = 0.333 [0.196, 0.495]），主要因為 held-out 的類別劃分比引擎細（`experiments/e1-eval.md` §7）。 | 0001 |
| 角色 | 角色來源分四級：宣告的中繼資料 > 框架或元件屬性 > key 名稱 > 啟發式。由 key 或啟發式推斷的角色不得觸發 error。 | key 角色的寬鬆精確度為 73/80 [0.828, 0.964]（`verify/engines-extraction.md` V11），[同模型重標](../research/experiments/g12-extraction-census.md)為 67/80 [0.738, 0.911]。但缺資訊規則套在 key 推斷的角色上，30 則只有 3 則有用：0.100 [0.021, 0.265]（`experiments/e1-eval.md` §11）。兩個數字的意義不同（`verify/critic.md` G13）。 | 0006 |
| Profile 開關 | 有爭議的慣例做成開關：你／您／省略稱謂、「請」、冒號全形或半形、「！」、「之」、確認框標題能否用問句、中英之間空格、「繼續／開始使用」。預設 profile 是 `formal`（顯示名稱「正式」，D2，2026-12-17）：稱謂用「您」，祈使句前多半加「請」，UI 冒號用全形。其他五個開關的預設值在 Phase 2 依證據提出。專案可以換 profile，「你」或省略主詞的一側也有 profile。`formal` 不是臺灣標準，也不代表 Formosa 認定的對錯。 | 原則 #15（以第二人稱稱呼使用者）被 GNOME 反對，判為 CONTESTED（`gaps/g16-principles.md`）。「你／您」在各產品之間分裂（`verify/style-locale-content.md`）。真實語料抽樣的 100 個旗標中，70 個只由「之」或「！」標出（`experiments/e1-eval.md` §11）。`formal` 這組設定的證據見 ADR 0010：Firefox、VS Code、GNOME、Mastodon、Element 以「您」為主；Microsoft 的繁中風格指南用「您」、祈使動詞前多數情況加「請」，但 UI 冒號用半形；13 個量測產品中 11 個以全形冒號為主。 | 0010 |
| 擷取 | T1 語系檔 parser，依序：JSON（巢狀，含瀏覽器擴充的 messages 檔）、Rails YAML、Android `strings.xml`、Laravel `lang/` PHP、`.xcstrings`／`.strings`。接著是 T2 範本文字節點。T3 通用字面值啟發式只回報。另接受 JSONL 直接輸入（字串、角色、情境），原型就是這樣用。 | 33 個 repo（11 層：10 種技術棧，加政府與公民科技）中，有語系檔（≥ 20 個 zh-TW 值）的 13/33 = 39.4% [22.9, 57.9]，有硬編碼（≥ 20 個候選字串）的 30/33 = 90.9% [75.7, 98.1]。只做 T1 能涵蓋的 repo 是 5/33 = 15.2% [5.1, 31.9]，T1＋T2 是 8/33 = 24.2% [11.1, 42.3]（拿到該 repo ≥ 80% 的 zh-TW 候選字串才算涵蓋）。依預先登錄的判讀規則，MVP 也需要 T3，而且只回報（`gaps/g12-census.md`）。 | 0007 |
| 路徑與內容排除 | 預設排除測試與 fixture 路徑。scripts 與 seed 標為低信心，不丟棄。註解略過。資料檔預設不掃。 | 12/33 = 36.4% [20.4, 54.9] 的 repo 有 ≥ 10% 的非註解漢字字面值落在測試、scripts、seed 等路徑。測試路徑抽到 21 筆，全部不是 UI；`scripts/` 抽到 4 筆，2 筆是 UI。程式碼與範本中的漢字有 31.0%（35,736/115,141；repo 叢集 bootstrap 95% 區間 15.2–35.8%）在註解裡。資料檔中屬 UI 的有 0/14 [0.000, 0.232]，[同模型重標](../research/experiments/g12-extraction-census.md)為 2/14 [0.018, 0.428]（探索性）。 | 0007 |
| 位移 | 報告以 Unicode code point 計欄（AC-13）。 | 各工具的單位不同：tree-sitter 用 UTF-8 位元組（欄位也是）、swc 用 UTF-8 位元組加 1、Babel／oxc／textlint 用 UTF-16、ast-grep 的欄位用 code point、Vale 用 rune（`verify/engines-extraction.md` V5）。 | 0007 |
| 修正 | 預設只回報。安全自動修正只限字元層用語與排版開關，而且要明確啟用。寫回時用 parser 定位的區段替換，再用獨立的 placeholder／markup 比對器檢查。不做整句改寫。 | Vale `fix --apply` 在 JSON 仍然合法的情況下破壞 ICU：把 plural 參數的逗號改成全形，把 `{user}` 改名（V3）。formatjs verify 不檢查 ICU JSON 的 select／plural 分支是否被刪減；zh-TW 不該有的 `one` 分支只在 Android 模式檢查；Android 的 `<xliff:g>` 被拿掉也抓不到（V8）。所以「重新解析通過」不能當安全關卡。原型目前還不產生修正文字。 | 0008 |
| 字串消失 | 比對變更時，基準版本有、新版本沒有的使用者可見字串，列為發現。 | 外部檢查器研究：最大的模型單獨作業 125 次中，有 44 次以刪除新加入的檔案來「消除」問題；關掉刪除偵測後，刪除次數由 9 增為 65（共 375 次）。作者任職於受測檢查器的公司，有利益衝突（`verify/integration-evaluation.md` B9）。 | 0008 |
| CLI 與報告 | CLI 輸出 JSON 報告，附 JSON Schema 與結束碼，支援 `--changed`（只看變更）。報告不回顯長的不可信字串；需要回顯時截斷並跳脫。 | 任何 CI 都能用結束碼與 JSON 接入（`dossiers/agent-ci-integration.md` §17）。 | 0009 |
| AGENTS.md 片段 | 15 行以內：何時執行、執行哪個指令、怎麼讀結果，加幾條禁止事項（例如不得為了消除警告而刪除使用者可見文字）。不放規則清單。 | context file 整體不提升任務成功率，推論成本多 20% 以上；但檔案點名的工具每題平均被呼叫 2.5 次，沒點名時少於 0.05 次（Gloaguen 等，`verify/integration-evaluation.md` B1）。 | 0009 |

### 4.2 看 Phase 1 結果才決定的項目

| 項目 | 條件 | 證據 |
|---|---|---|
| 缺資訊規則（依情境事實） | [CF1](../research/experiments/cf1-context-facts-trial.md) 的三種操作事實都要人工宣告，建議延後到 MVP 之後，待擁有者決定（O2）。若納入，只用已宣告的事實。 | D_ctx 召回只有 10/53 = 0.189 [0.094, 0.320]；把事實換成引擎看得懂的欄位後（E1-R4）是 14/53 = 0.264 [0.153, 0.403]。情境規則的發現只有 9/18 = 0.500 [0.260, 0.740] 理由正確。E1-R1 的 3 則 clean 誤報全部來自情境規則，其中 2 則是 error（`e1h-confirm-04`、`e1h-confirm-27`），原因是 require 檢查的標記詞表太窄，認不出換句話說（`experiments/e1-eval.md` §5、§8、§13）。團隊願不願意手填仍未知。 |
| CI 原生格式與 skill | 整合順序是 CLI、AGENTS.md 片段、CI 格式（GitHub annotation、GitLab Code Quality、SARIF 2.1.0）、skill（ADR 0009，2026-12-17 照提案接受）。本提案把 CI 格式與 skill 放在 Phase 4。要提前放進 MVP，由擁有者決定（O2）。 | 「先做 skill 還是先做引擎」列在 `verify/critic.md` §9 第 8 項。skill 與 AGENTS.md 對生成品質的效果沒有測過（G6）；D4 選 (c)，G6 不做，所以 skill 只當建議性的整合。 |

### 4.3 MVP 不做的事（Non-goals）

- 不是 humanizer、簡繁轉換器、翻譯工具、prompt 集合或設計系統（ADR 0001）。
- 核心不用 LLM。語意審查層不在 MVP，也不在路線上：Phase 0 沒有測（`verify/critic.md` G7），D4 選 (c)，G7 不做。要重新考慮，需擁有者另外明確同意。
- 不做整句改寫（ADR 0008）。
- 詞彙層不出 error（ADR 0005）。
- 不用斷詞當精確度過濾。ICU 斷詞至少藏掉 26 個真錯誤：「文檔」被切成「文／檔」（13 個）、「默認為」被切成「默／認為」（9 個），以及包在較長詞內的「文件夾」（4 個）。jieba 加大詞典在較長的詞內藏掉約 140 個（`verify/integration-evaluation.md` D4）。
- 不內附 zhtw-mcp，也不把它當預設後端。日後最多是使用者自行安裝、只提供建議的轉接器（ADR 0005）。
- 不以 Vale 或 textlint 為必要相依套件。日後可以從同一份規則資料產生 Vale 套件（ADR 0003）。
- 不做 PO、ARB、XLIFF、`.properties`、TOML 的 parser：33 個 repo 中 0 個用它們存 zh-TW，CP 上界 10.6%（`gaps/g12-census.md`）。
- 不做增量掃描（效能數字見 AC-16）。
- 不做 MCP server：2026-07-28 版規格有破壞性變更（`verify/integration-evaluation.md` A4）。
- 不做 IDE 外掛、REST API、Playground。REQUIREMENTS §九 列了這些，也說第一版不必全做。
- 不做產業 profile（金融、醫療、電商等）：Phase 0 沒有研究（`verify/critic.md` G19）。
- 不宣稱是「第一個 zh-TW UI 角色檢查器」：KoukeNeko/ui-microcopy 在 2026-09-30 建立，已經做依角色的檢查（沒有授權檔）。也不宣稱是官方標準或業界標準（REQUIREMENTS §十六）。
- 不宣稱語言品質檢查等於法規遵循或專業審核（REQUIREMENTS §十）。
- 不發布召回、精確度或誤報率的品質宣稱（D3 選 (c)；ADR 0011）：README、版本說明與套件中繼資料都不寫。母語標註的新 held-out 不在計畫內，在它有結果之前都是這樣。

## 5. 驗收條件

除非另外註明，量測都在無網路容器內執行，規則資料、profile 與語料都固定版本並記錄雜湊。

### 5.1 不依賴擁有者決定的條件

| ID | 條件 | 怎麼量 | 依據 |
|---|---|---|---|
| AC-01 | 確定性：同一輸入、同一規則版本、同一 profile，輸出逐位元組相同。 | 同一輸入跑兩次，比對報告雜湊。 | 原型已做到；硬性失敗條件 HF10（`dossiers/nlp-context-and-evaluation.md` §6.3）。 |
| AC-02 | 離線：檢查期間不連網，不需要 API key。 | 在無網路容器內跑全部測試。 | REQUIREMENTS §八、§十三。 |
| AC-03 | 規則資料與報告都通過已發布的 JSON Schema。報告帶 `schemaVersion`，欄位只增不改。 | Schema 驗證測試。 | `dossiers/agent-ci-integration.md` §17（設計提案）。 |
| AC-04 | 結束碼分得出三種狀況：沒有阻擋級發現、有阻擋級發現、設定或輸入或規則載入錯誤。規則載入失敗絕不當成通過。 | 故意弄壞規則檔與輸入檔。 | textlint 的外掛失敗時印「No rules found」並以 1 結束，與真的 lint 錯誤分不出來；加 `--output-file` 時一律以 0 結束（`verify/engines-extraction.md` V4）。原型遇到壞的輸入行以 2 結束。 |
| AC-05 | 字元層在 P5 上 0 誤報。 | 每次發行前在 P5 重跑；出現新誤報就先處理。 | `gaps/g5-lexical-middle.md` §6。 |
| AC-06 | 沒有詞彙規則是 error，除非該詞在可散布的臺灣文字上有 ≥ 299 個正確用法機會且 0 誤報（每機會誤報率單尾 95% 上界 ≤ 1%）。 | 每條 error 規則附機會數與區間。 | `verify/integration-evaluation.md` C1；`gaps/g5-lexical-middle.md`。 |
| AC-07 | 只由 key 推斷角色的字串，不產生 error 級發現。 | fixture 測試。 | 第 4.1 節「角色」。 |
| AC-08 | 沒有宣告情境事實時，缺資訊規則不輸出任何發現。 | fixture 測試。未經佐證的系統行為宣稱是否另報 info，待依 ADR 0006 第 3 點釐清（[Schema v0](schemas-v0.md) 第 13 節）。 | `experiments/e1-eval.md` §13；`verify/critic.md` G3。 |
| AC-09 | 每條規則都有 ID、標題、理由、來源、正例與反例；每條規則至少有 5 個正例、5 個反例的單元測試。 | Schema 驗證加測試數量檢查。 | REQUIREMENTS §六；`dossiers/nlp-context-and-evaluation.md` §6.2。 |
| AC-10 | 自動修正在結構保護集上 0 破壞。這組測試由範本產生，≥ 1,000 項，涵蓋 ICU plural／select、`{name}`、`%s`、`%1$s`、`{{x}}`、HTML、Markdown 連結、跳脫字元、換行。0/1,000 時的上界約 0.3%。 | 比對修正前後的 placeholder 多重集合、ICU 分支與 markup 結構。 | REQUIREMENTS §十一、§十二；HF1、HF2、HF9（`dossiers/nlp-context-and-evaluation.md` §6.3）。 |
| AC-11 | 結構比對不通過就不寫回。寫回只動被修正的區段，檔案其他位元組不變。 | 寫回測試，包含需要跳脫的替換、PO 的換行、JSON 與 YAML 的 `\u` 跳脫。 | V3、V8、V13（joplin.po 有 2.5% 的漢字 msgstr 在兩個漢字之間換行）。 |
| AC-12 | `--changed` 模式下，被刪除的使用者可見字串列為發現。 | 刪除 fixture。 | `verify/integration-evaluation.md` B9。 |
| AC-13 | [Schema v0](schemas-v0.md) 第 7 節已定欄位單位為 Unicode code point，行號與欄號從 1 起算，終點不含在內。含漢字與 BMP 以外字元的測試都通過。 | 單元測試。 | `verify/engines-extraction.md` V5。 |
| AC-14 | 報告不回顯長的不可信字串；需要回顯時截斷並跳脫。 | 含控制字元與 workflow command 字樣的 fixture。 | `verify/integration-evaluation.md` A5。 |
| AC-15 | 預設排除與低信心標記如第 4.1 節，專案可以改設定。 | fixture repo。 | `gaps/g12-census.md`。 |
| AC-16 | 效能：2 CPU、4 GiB 的無網路容器內，對實際讀取文字量 ≤ 26.3 MB 的 repo，端到端牆鐘時間 ≤ 60 秒，記憶體峰值 ≤ 1 GiB。 | 固定版本的 repo 各跑 3 次取中位數。 | Phase 0 的普查腳本（以正規式為主）在 3 個 repo 上最多用了 5.09 秒（26.3 MB 的 repo）與 423 MiB（另一個 8.9 MB 的 repo）。60 秒與 1 GiB 是執行這項實驗的 agent 自訂的門檻，[編譯核心閘門](compiled-core-gate.md)列出待確認的提案。量測時跳過了大於 1 MB 的單一檔案（`gaps/g12-census.md` §3.8）。 |
| AC-17 | repo 內沒有 copyleft 或自訂授權語料的字串，沒有授權不明的規則或詞表。`reuse lint` 通過（授權方案 C 已採用，D1）。 | `reuse lint` 現在在本機執行；有 CI 之後放進 CI。 | `verify/licences.md` C12、C13。 |

### 5.2 受擁有者決定影響的條件

| ID | 條件 | 依據 |
|---|---|---|
| AC-18 | 不在計畫內（D3 選 (c)，2026-12-17）。原本的條件：在母語內容設計師撰寫並標註的新 held-out 上，達到預先登錄的門檻，起點沿用 E1 的門檻（非詞彙缺陷召回 ≥ 0.50、clean 誤報率 ≤ 0.05、profile 題上 0 個 error 級發現），新 held-out 封存，每次發行只量一次。有預算時與母語 benchmark 一起重新打開（[roadmap.md](roadmap.md) 第 11 節）。內部開發集是寫規則時用的資料，在上面量到的數字會偏高（原型在開發集召回 30/30，到 held-out 是 0.482，見第 7 節），不能代替這一條。 | `experiments/e1-eval.md` §0.5、§14。 |
| AC-19 | 不在計畫內（D3 選 (c)），理由同 AC-18。原本的條件：每個報出召回的類別至少有 104 個正例，才能報 ±10pp（p = 0.5 的最壞情況）。內部開發集報召回時仍照這個樣本數規劃，結果只當內部參考。 | `verify/integration-evaluation.md` C2。 |
| AC-20 | profile 開關在依所選 profile 撰寫的 clean 文字上 0 次觸發。預設 profile 是 `formal`（D2，2026-12-17）。原型在 clean 題上是 0/160 [0.000, 0.023]，但那些題目依 E1 held-out 的參考風格（「你」或省略、全形冒號）撰寫，不是 `formal`。標籤沒有母語標註，結果只當內部參考（D3）。 | `experiments/e1-eval.md` §8。 |

## 6. 資料模型草圖

以下保留 Phase 0 草圖，供追溯設計。報告、規則、profile 與情境事實以 [Schema v0](schemas-v0.md) 為準，與草圖的差異見第 6.4、14 節。草圖合併了原型的欄位（`spikes/e1-rules/README.md`）、REQUIREMENTS §六 要求的規則屬性、E1 報告列的情境事實候選（`experiments/e1-eval.md` §14），以及 round 1 的報告欄位提案（`dossiers/agent-ci-integration.md` §17）。標「草案」的欄位是本文件為了落實 ADR 而加的，還沒有實作過。

### 6.1 規則（rule）

| 欄位 | 說明 | 出處 |
|---|---|---|
| `id` | 穩定且唯一，例如 `FUX-<類別>-<三位數>`。發布後不重複使用。 | REQUIREMENTS §六；原型 |
| `title`、`description`、`rationale` | 名稱、描述、設計理由。原創文字。 | §六 |
| `category` | 規則族，例如情緒、公文腔、行銷、用語、標點、確認、權限。 | 原型 |
| `severity` | `error`、`warning`、`info`。 | 原型 |
| `roles` | 適用的 UI 角色。原型有 24 個標準角色，其中 18 個是產品介面角色。 | 原型 |
| `when_role_unknown` | 角色未知時關閉、降級或照跑。 | 原型；E1-R3 顯示要逐條設定 |
| `min_role_source` | 草案。觸發所需的最低角色來源等級；error 規則不接受只由 key 推斷的角色。 | ADR 0006 |
| `detection` | 偵測方式：pattern、residue、require、context_residue、glossary、profile。 | 原型 |
| `needs_facts` | 需要哪些情境事實；缺少時不執行。 | 原型的 `needs_context`；ADR 0006 |
| `exceptions` | 例外與不適用情境。 | §六 |
| `examples` | 正例、反例、邊界案例，全部原創。 | §六 |
| `sources` | 依據的原則與來源 ID，對應 [sources.md](../research/sources.md)。 | §六 |
| `autofix` | 草案。`none`、`safe`（只限字元層與排版開關）、`suggest`。 | 原型的 `can_autofix`；ADR 0008 |
| `needs_review` | 草案。是否需要語意或人工審查。路線上沒有語意審查層（D4），所以目前指人工審查。 | §六 |
| `profile` | 只用於 profile 開關：所屬維度與各個值。 | ADR 0010 |
| `since`、`deprecated` | 版本資訊。 | §六 |
| `evidence` | 草案。量測摘要：語料版本、機會數、誤報數、區間、日期。 | ADR 0011 |

### 6.2 字集（charset）

| 欄位 | 說明 |
|---|---|
| `id` | 暫定 `fmin-r1`、`s2-prime`、`fmin-r3`。只用 ASCII，不用 ′，也避免和 E1 的執行設定 E1-R1–E1-R4 混淆。 |
| `source` | Unihan 版本與雜湊（G5 用 Unihan 18.0.0）。 |
| `exclusions` | 排除字與理由。例如「坂」在日本人名與地名中照用。 |
| `severity` | `error`。 |
| `license` | Unicode-3.0，再散布要附聲明（`verify/licences.md` C8）。 |

### 6.3 用語（term）

| 欄位 | 說明 |
|---|---|
| `id` | 穩定 ID。 |
| `avoid`、`prefer` | 要提醒的寫法與建議寫法。 |
| `source_sense` | 觸發所需的英文原文詞義。例如「文件」只在原文是 file 時提醒（`gaps/g5-lexical-middle.md` §9）。沒有原文時，只能是 info 或「建議審閱」。 |
| `boundary_protect` | 臺灣較長詞的保護清單：命中落在這些詞裡就不報。不得取自教育部辭典全文（CC BY-ND 3.0 TW）。 |
| `severity`、`hidden_by_default` | `warning` 或 `info`；多義詞預設隱藏。 |
| `evidence` | P5 上的機會數、誤報數與區間。 |
| `provenance` | 來源與授權。樂詞網資料取自 OGDL CSV，依 OGDL-Taiwan-1.0 三段式顯名，不能以 CC0 釋出（`verify/licences.md` C1、C13；`gaps/g5-lexical-middle.md` §3）。 |

### 6.4 Profile

| 欄位 | 說明 |
|---|---|
| `id`、`name` | 例如 `formal`／「正式」，或專案自訂的名稱。以慣例命名，不用公司名稱（ADR 0010）。 |
| `switches` | 各維度的值：稱謂、「請」、冒號寬度、「！」、「之」、確認框問句標題、中英空格、「繼續／開始使用」。 |
| `default` | `formal`（D2，2026-12-17）。專案可以宣告其他 profile。`formal` 中其他五個開關的值在 Phase 2 依證據提出。 |
| 專案覆寫 | 術語、嚴重度、例外、掃描與排除範圍（REQUIREMENTS §十）。 |

### 6.5 情境事實（候選欄位，Phase 1 設計並試行）

- 角色：`role`、`role_source`（declared、framework、key、heuristic）、`component`。
- 操作與風險：`reversible`、`cascade`（是否連帶刪除相關資料）、`destructive`、`risk`。
- 錯誤與狀態：`fault`、`retryable`、`next_step`、`op_state`。
- 權限：`has_cta`、`who_can_grant`、`request_access`。
- 空狀態：`empty_reason`。
- 畫面與術語：`object`、`on_screen`（同畫面的標題與內文）、`glossary`（偏好詞與避用詞）。

[情境事實 schema](schemas-v0.md) 第 14.3 節列出實際採用的欄位。CF1 的 8 種事實都需要人工宣告，還沒有證據顯示團隊願意填（`verify/critic.md` G3）。held-out 的事實格式與原型的 schema 對不上（`experiments/e1-eval.md` §13）。

### 6.6 擷取出的字串（extracted string）

| 欄位 | 說明 |
|---|---|
| `path`、`key`、`locale` | 位置與語系。 |
| `value` | 解碼後的文字。 |
| `tier` | `T1`、`T2`、`T3`。 |
| `format` | 例如 json、rails-yaml、android-xml、laravel-php、xcstrings、strings、template、literal、jsonl。 |
| `role`、`role_source`、`confidence` | 角色、來源等級、信心。 |
| `low_confidence_reason` | 例如位於 scripts 或 seed 路徑。 |
| `span` | 起訖位置與單位，另存解碼前後的位移對照（`verify/engines-extraction.md` V13）。 |
| `placeholders` | placeholder 多重集合，修正前後比對用。 |

### 6.7 發現（finding）與報告（report）

- finding：`ruleId`、`severity`、`path`、`line`、`column`、`endLine`、`endColumn`（單位明示）、`message`（zh-TW）、`suggestion`（可為 null）、`needsHumanReview`、`fingerprint`、`roleSource`。round 1 的提案是所有欄位必填、可為 null，不用 `oneOf`。
- 訊息用詞：寫「非臺灣用語」，不寫「簡體用語」。「網絡」這類詞在香港繁體中文是常態用法（`verify/style-locale-content.md`）。
- report：`schemaVersion`、工具版本、規則資料版本、profile、輸入摘要（檔案數、各 tier 字串數、排除數）、`findings`、統計、結束狀態。

### 6.8 基準（baseline）

- 記錄既有發現的指紋，讓舊 repo 可以零阻擋導入，只擋新問題（`dossiers/agent-ci-integration.md` §17）。
- 指紋的計算方式未定。GitLab 指紋（規則 ID、路徑、正規化文字）與 context-hash 抑制都還沒測過，見 [假設清單](../research/assumptions.md)。

## 7. 已知限制

- **召回沒有可靠數字。** E1 的判定是 PARTIAL（不穩、受標籤影響）：非詞彙缺陷召回 68/141 = 0.482 [0.397, 0.568]，clean 誤報 3/160 = 0.019 [0.004, 0.054]。排除撰寫者自己列出的 34 則爭議題後是 PASS。題目是合成的，標籤來自同一模型家族（`experiments/e1-eval.md` §5）。D3 選 (c)，母語 held-out 不在計畫內，所以短期內也不會有可以對外使用的召回數字。
- **過度貼合。** 原型在開發集上召回 30/30、誤報 0/72，到 held-out 變成 0.482 與 0.019。39 條規則中有 20 條在 E1-R1 主分析中沒有觸發（`experiments/e1-eval.md` §5、§7）。
- **語意剩餘。** 需要理解意思的漏判占非詞彙缺陷的 12/141 = 0.085 [0.045, 0.144]，但 19 則「錯誤宣稱系統能力」中有 9 則屬於這類，是傷害最大的一類。MVP 抓不到。
- **字元層召回很低。** LEAK-3 樣本上，F-min 單獨的召回是 0.004 [0.000, 0.013]；F-min 加中間詞表 v1（warning＋error）是 0.296 [0.207, 0.399]，屬暫定（`gaps/g5-lexical-middle.md`）。「沒有發現」不等於「沒有問題」。
- **T3 精確度不高。** T3 候選是 UI 或內容的比例是 43/60 = 71.7% [58.6, 82.5]，只算 UI 是 31/60（`gaps/g12-census.md`）。所以 T3 只回報。
- **預設 profile 剛定，題目還沒重標。** 預設是 `formal`（D2，2026-12-17），但 Phase 0 的 held-out 依另一套參考風格（「你」或省略、全形冒號）標註。什麼算 clean、誤報率多少，都隨 profile 改變；依 `formal` 重標與重算之前，Phase 0 的 clean 誤報數字不代表 `formal` 下的結果（`verify/critic.md` G2）。
- **效能只在小 repo 量過。** 最大 26.3 MB。60 秒可讀 140–350 MB 是外推，沒有實測（`gaps/g12-census.md` §3.8）。

其他風險見 [risks.md](../research/risks.md)。

## 8. 工作量

Phase 0 只有一份工作量估計，是判斷，不是量測（`experiments/e1-eval.md` §14）。範圍是把原型擴充成在新的封存 held-out 上達到預先登錄門檻的規則集 v0.2，人力是一位工程師加一位兼任的母語內容設計師：

| 工作 | 估計 |
|---|---|
| 補詞表與句型（每條新句型都要在語料上檢查誤報） | 1.5–2.5 人週 |
| 情境事實 schema、文件、驗證器、轉接範例 | 1–2 人週 |
| require 檢查容忍換句話說，或降為 warning／info | 0.5–1 人週 |
| 角色政策（未知角色時逐條關閉、降級或照跑；角色改從元件或程式碼取得） | 1 人週 |
| profile 開關 | 0.5 人週 |
| 新 held-out：500 則以上，至少兩位母語內容設計師各自標註、裁決、報 κ | 2–3 人週 |
| 合計 | 約 6.5–10 人週 |

- 表中沒有擷取、CLI 與 CI 輸出的工作；報告也明說不含語意審查層與中國用語（用語層）。Phase 0 沒有估這些。
- D3 選 (c)：表中的新 held-out（2–3 人週）不在計畫內。估計假設的兼任母語內容設計師，目前也沒有安排。所以合計不能直接拿來排程。Phase 0 沒有估沒有母語人力時的工作量。
- 維護：同一份報告估計，活躍的專案每月約 1–2 天處理誤報回報與詞表更新。
