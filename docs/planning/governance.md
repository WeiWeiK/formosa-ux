# 開源治理清單：§十五 的文件與流程

- 狀態：提案（Proposed）。Phase 1 的工作，回應 [roadmap.md](roadmap.md) 第 4 節第 10 項。本文件只排各文件與流程的時機、順序與依賴，不寫其中任何一份。第 4 節的貢獻者條款是給擁有者的提案：ADR 0012 把這一項留給擁有者決定。
- 證據日期：2026-12-16（Phase 0）。撰寫日期：2026-12-17。
- 相關文件：[分階段計畫](roadmap.md)、[MVP 範圍](mvp.md)、[擁有者的決定與待決事項](decisions-needed.md)、[ADR 索引](../adr/README.md)、[ADR 0012](../adr/0012-licensing.md)、[授權分析](../research/licensing.md)、[來源清單](../research/sources.md)、[Schema v0](schemas-v0.md)、[內部評估計畫](internal-eval-plan.md)、[編譯核心閘門](compiled-core-gate.md)、[進度](../PROGRESS.md)。

> 引用說明：文中的 `verify/…`、`experiments/…`、`dossiers/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](requirements-summary.md)。D1–D9、O1–O4 是 [decisions-needed.md](decisions-needed.md) 的編號。TR1–TR4 是本文件第 1.2 節定義的觸發條件（TR 取自 trigger），和擷取層級 T1–T3 無關。本文件不是法律意見，涉及法律判斷的地方標為「推論」或 UNKNOWN。

## 1. 範圍與原則

### 1.1 範圍

- REQUIREMENTS §十五 要研究 13 項文件與流程。本文件把「規則提案流程」與「術語提案流程」併成一列，共 12 列（第 2 節）。
- roadmap 把社群治理排在 Phase 6（第 9 節第 6 項）。本文件回答的是：哪些要在 Phase 6 之前就有、什麼時候要有、照什麼順序。
- 結論：現在沒有一份要馬上寫。repo 還沒有給別人執行的程式（Phase 1 只加開發用的 Schema 驗證工具），沒有外部貢獻者，也還沒有發過任何版本。最早的需要出現在 Phase 2 開始寫規則資料時（第 3 節第 1 批）。

### 1.2 觸發條件

每份文件依觸發條件決定何時要有，不依日期。這和 roadmap 的閘門原則相同。

| 代號 | 觸發條件 | 預計最早何時 | 誰決定 |
|---|---|---|---|
| TR1 | 第一位外部貢獻者：擁有者開放專案團隊以外的人提 issue、PR 或資料提案；或在開放之前就收到外部 PR | 未排期 | 擁有者 |
| TR2 | 第一次公開發布程式：第一次發布帶版本號、給別人安裝或執行的程式、skill 或 CI 設定範本（tag、release 或套件） | Phase 3 之後；套件發布在 Phase 6（D7） | 擁有者（對外發布，REQUIREMENTS §二十） |
| TR3 | 第一次發布規則資料：第一次發布帶版本號的規則、用語、字集或 profile 資料 | 與 TR2 一起，或單獨發布資料時 | 擁有者 |
| TR4 | 第一位外部使用者：專案團隊以外的人開始使用檢查器，之後就會有誤報回報 | Phase 5；TR2 提早就跟著提早；repo 是公開的，也可能更早 | —（隨外部使用發生） |

- 「專案團隊」指擁有者，以及擁有者指派、在 repo 裡工作的 agent 與開發者。
- 另外兩個時點跟著既定的計畫發生，本文件不另設代號：Phase 2 開始寫規則資料；第一份第三方衍生資料進 repo，預計是由 Unihan 算出的字集（ADR 0012；roadmap 第 5 節第 3 項）。
- 公開不等於發布。GitHub 上的 fork 是公開的，commit 推上去任何人都看得到；本文件的「發布」只指帶版本號的版本。公開但還沒發布的內容，仍可能被別人拿去用。所以本文件有兩個提早的建議：rule ID 從進入預設分支起就不重用（第 2 節第 12 列；第 5 節第 7 項，待擁有者決定）；SECURITY 的時機看 TR2 或 TR4 哪一個先到（第 2 節第 4 列）。

### 1.3 原則

1. **觸發條件到了才寫。** 提早寫的文件沒有人用，內容也還沒有依據。REQUIREMENTS §十三 要求避免過度工程，§十六 不許以空的實作冒充完成。觸發條件到了、文件還沒有，就先停下該項工作，例如不合併外部 PR。
2. **能沿用就沿用。** AGENTS.md、ADR 流程、roadmap.md、sources.md 已經涵蓋一部分。新文件指向它們，不另抄一份，免得兩份說法分歧。
3. **對外的事先問擁有者。** 授權與對外發布要先問擁有者（REQUIREMENTS §二十；AGENTS.md）；對外聯絡也要先經擁有者同意（[decisions-needed.md](decisions-needed.md) D8）。安全回報的收件人、行為準則的執行聯絡人、誰回覆外部的回報，都是對外聯絡。D8 目前只列了五項對上游的聯絡，還沒有決定，也沒有包括這三件事；本文件表中的「D8」指這類對外聯絡的決定（第 5 節第 4–6 項）。agent 不能自己決定，也不能擔任聯絡人。
4. **繁體中文為主。** 給團隊以外的人看的貢獻說明與安全說明，第一版可以只有繁體中文；英文摘要最晚在 Phase 6 補上（第 3 節第 5 批；REQUIREMENTS §十五；roadmap 第 9 節第 5 項）。
5. **不做品質宣稱（D3）。** CHANGELOG 與發布說明都不寫精確率、召回率或誤報率。
6. **授權標示照 ADR 0012。** 治理文件放在 `docs/` 以外的路徑時（例如 repo 根目錄），同一個變更裡在 `REUSE.toml` 加標示。`REUSE.toml` 的 CC BY 4.0 文件標示目前只涵蓋 `docs/**`、`README.md`、`AGENTS.md`，而且設為 `precedence = "override"`：放在 `docs/` 下的第三方條文（例如採用的行為準則），即使檔頭有自己的 SPDX 標籤，也會被標成本專案的 CC BY 4.0。這類檔案要在 `REUSE.toml` 的 docs 標示之後另加一筆，標示它自己的授權與著作權人。

### 1.4 §十五 要讓社群討論的事

§十五 提到，臺灣的用語會因產業、產品與時間而不同，要留空間討論例外；它列了六類要讓社群討論的事。下表的分類名稱是本文件自己的寫法。多數已經有對應的機制，不需要另開流程：

| 要討論的事 | 對應的機制 | 依據 |
|---|---|---|
| 各產業慣用的詞 | 產業 profile（還沒有研究，新增時要另外研究並記錄出處）；專案覆寫用語、嚴重度、例外與掃描範圍 | ADR 0010；[mvp.md](mvp.md) 第 6.4 節 |
| 產品語氣的差別 | profile 開關：有爭議的慣例不寫死在共同核心 | ADR 0010 |
| 新技術的用詞 | 用語提案（第 2 節第 9 列） | ADR 0005 |
| 用法的演變 | 新增規則；廢止規則但保留 ID；調整 profile 預設值 | ADR 0002；roadmap 第 10 節 |
| 規則的例外 | 規則的 `exceptions` 欄位；專案覆寫 | mvp 第 6.1、6.4 節 |
| 無障礙與各族群的需求 | 不在第一版範圍，先記錄 | REQUIREMENTS「專案範圍」（[requirements-summary.md](requirements-summary.md) 第 1 節）；ADR 0001 |

沒有母語人士參與標註（D3），專案沒有辦法裁定用法爭議的哪一邊對。這類提案做成 profile 開關，或只出 info（推論，依 ADR 0005、0010）。

## 2. 總表

「Phase 6 前需要？」一欄：「是」表示觸發條件預計在 Phase 6 之前出現；「看 TR1」這類寫法表示要看觸發條件何時發生；「否」表示 Phase 6 或之後。「順序」是第 3 節的批次。

| 項目 | Phase 6 前需要？ | 時機或觸發條件 | 順序 | 依賴的決定 | 目前由什麼涵蓋 | 備註 |
|---|---|---|---|---|---|---|
| 1. CONTRIBUTING | 看 TR1 | TR1 之前；TR1 沒有發生的話，Phase 6 發布前 | 第 3 批 | 貢獻者條款（第 4 節）；ADR 0012 的邊界情形；D8 | [AGENTS.md](../../AGENTS.md)；[ADR 0012](../adr/0012-licensing.md) 與 [`REUSE.toml`](../../REUSE.toml)；[licensing.md](../research/licensing.md) 第 3 節 | 寫給團隊以外的人，指向 AGENTS.md，不重抄 |
| 2. CODE_OF_CONDUCT | 看 TR1 | 與 CONTRIBUTING 同時 | 第 3 批 | 執行聯絡人（D8）；採用現成條文或自寫 | 沒有 | 沒有執行聯絡人就沒有作用 |
| 3. GOVERNANCE | 否 | Phase 6；團隊以外的人取得合併權限時提早 | 第 5 批 | D7（商標檢查）；名稱政策（建議跟 D7 一起定）；D8；貢獻者條款 | AGENTS.md；[ADR 索引](../adr/README.md)；[decisions-needed.md](decisions-needed.md) | 現在只有擁有者一位決策者 |
| 4. SECURITY | 看 TR2、TR4 | TR2 或 TR4 先到者之前（外部的人開始執行檢查器時）；最晚 Phase 6 的安全檢查 | 第 2 批 | 回報管道與收件人（D8）；支援哪些版本；ADR 0004 的發布原則（跟 D7 一起決定） | AGENTS.md；ADR 0004；ADR 0009；[risks.md](../research/risks.md) R31–R33 | 現在沒有回報管道 |
| 5. SOURCES | 是 | 第一份第三方衍生資料進 repo 的同一個變更（預計 Phase 2） | 第 1 批 | ADR 0012；出處欄位（[schemas-v0.md](schemas-v0.md)） | [sources.md](../research/sources.md)、[sources.json](../research/sources.json)；licensing.md 第 3、4 節 | 研究來源清單已有；散布內容的顯名還沒有 |
| 6. CHANGELOG | 看 TR2、TR3 | TR2 或 TR3 先到者 | 第 2 批 | 版本更新流程；D3 | [PROGRESS.md](../PROGRESS.md) 第 9 節；git 紀錄；decisions-needed.md | 寫明影響的 rule ID；不寫品質數字 |
| 7. ROADMAP | 否，已有 | Phase 6 時在 README 指向 roadmap.md | 第 5 批 | 無 | [roadmap.md](roadmap.md)；PROGRESS.md 第 6 節 | 不另開 ROADMAP.md |
| 8. RFC 機制 | 看 TR1（只要一句指引） | TR1 時，CONTRIBUTING 寫明架構或政策提案照 ADR 流程；完整寫法與 GOVERNANCE 一起 | 指引第 3 批；完整寫法第 5 批 | GOVERNANCE；CONTRIBUTING；D8 | ADR 索引「新增、修改與取代」；[ADR 範本](../adr/0000-template.md) | 沿用 ADR 流程，不另設格式 |
| 9. 規則與術語提案流程 | 是（內部版） | 內部版：Phase 2 開始寫規則資料時；對外版：TR1 或 TR3 | 內部版第 1 批；對外版第 3 批 | Schema（schemas-v0.md）；[internal-eval-plan.md](internal-eval-plan.md)；O1；D9；對外版另需貢獻者條款 | mvp 第 6.1、6.3 節；ADR 0002、0005、0010、0011、0012；roadmap 第 5 節的閘門 | 條件已有，缺一份整理好的檢查清單 |
| 10. 誤報回報流程 | 是 | TR4 之前；最晚 Phase 5 開始時 | 第 4 批 | D8；報告格式（schemas-v0.md）；internal-eval-plan.md；D9 | ADR 0011；risks.md R52；roadmap 第 8、9 節 | 回報的字串可能是機密，也是第三方內容 |
| 11. 版本更新流程 | 是 | TR2、TR3 之前；Schema 的版本現在就有 | 第 2 批 | ADR 0004 的發布原則與 D7；schemas-v0.md | ADR 0004 第 4 點；ADR 0002；mvp AC-03、第 6.7 節；roadmap 第 9 節 | 建議見第 3 節第 2 批 |
| 12. 相容性政策 | 部分 | rule ID 不重用：建議從進入預設分支起（待擁有者決定）；其他最小規則：第一次發布起（TR2 或 TR3）；完整政策：Phase 6 | rule ID 的時點第 1 批；最小規則隨第 2 批；完整政策第 5 批 | 版本更新流程；schemas-v0.md；[compiled-core-gate.md](compiled-core-gate.md)；ADR 0012 的邊界情形 2；第 5 節第 7、10 項 | ADR 0002 第 3 點、「影響與長期維護」與「未來遷移成本」；ADR 0009 第 1 點與「未來遷移成本」；ADR 0004、0005、0010 的「未來遷移成本」；mvp 第 6.1 節、AC-03 | 內容已在 ADR 0002 定案；rule ID 提前到進入預設分支起不重用，是本文件的建議 |

### 2.1 各列補充

1. **CONTRIBUTING**
   - AGENTS.md 已經有大部分內容：授權標示、不複製第三方文字、不放 held-out 題目、ADR 流程、commit 前的檢查。它的讀者是擁有者指派的 agent 與開發者；CONTRIBUTING 寫給團隊以外的人，指向 AGENTS.md。
   - 至少要寫：各路徑的授權（ADR 0012）；貢獻者條款與 CC0 語料的原創聲明（第 4 節）；哪些內容不收（licensing.md 第 3.4 節）；規則與用語提案要附什麼（第 9 列）；架構或政策層級的提案照 ADR 流程（第 8 列）。
   - 擁有者已確認 JSON Schema 檔採 MIT（ADR 0012 補記）。規則 ID 清單、匯出檔、同時放在規範與語料中的例句（邊界情形 2 到 4）還沒有決定。CONTRIBUTING 至少要說明這幾類檔案先問維護者。
   - 要引用 DCO 1.1 或行為準則的原文網址時，這些網址目前不在證據中。依 AGENTS.md「只使用證據中引用過的 URL」，寫之前先查核，並登記到來源清單。
   - DCO 1.1 的原文也是第三方文字。CONTRIBUTING 以連結指向原文，另寫繁體中文的說明，不附自己的翻譯。DCO 原文的授權條件（例如能不能翻譯或修改）Phase 0 沒有查（UNKNOWN）；要整份放進 repo，跟行為準則一樣，先經擁有者同意（第 2 列）。
2. **CODE_OF_CONDUCT**
   - 執行聯絡人由擁有者決定，agent 不能擔任（D8）。
   - 採用 Contributor Covenant 這類現成條文，等於把第三方文字整份放進 repo。AGENTS.md 現在不允許複製第三方文字，所以要擁有者明確同意。它的授權、顯名方式與 zh-TW 版本，Phase 0 都沒有查（UNKNOWN）；採用前要確認，並在 `REUSE.toml` 依它的授權標示。放在 `docs/` 下也一樣要另加一筆（第 1.3 節原則 6）。
3. **GOVERNANCE**
   - 現在的治理寫在三處：AGENTS.md 列出哪些事要先問擁有者；ADR 索引與 AGENTS.md 規定，新 ADR 從 Proposed 開始，由擁有者確認後才改為 Accepted；decisions-needed.md 記錄擁有者的決定。只有一位決策者時，另寫一份只是把同樣的事再說一次。
   - Phase 6 要補的是：維護者怎麼產生、意見不同時怎麼決定、書面規範的名稱政策。ADR 0012 要求書面規範與規則 ID 有名稱政策，防止被改寫的版本冒稱是同一份規範。D7 只管商標檢查；名稱政策建議跟 D7 一起決定（推論）。
4. **SECURITY**
   - 範圍至少要包括：讀取不可信的 repo，包括被掃描 repo 裡的 Formosa 設定檔；CI annotation 被偽造或停用（R32）；skill 注入（R33）；執行期下載（R31；ADR 0004 的提案是不在執行期下載）；發布物的供應鏈，例如 ADR 0004 引用的 reviewdog 事件（CVE-2025-30154）。
   - 回報管道的選項：託管平台的私下回報功能（若有；Phase 0 沒有查，UNKNOWN），或專用信箱。誰收件、多久回覆，由擁有者決定。
   - 時機看 TR2 或 TR4 哪一個先到：repo 是公開的，外部的人可能在第一次發布之前，就直接從 repo 執行檢查器。
   - SECURITY 這份文件不依賴 O3。CI 相關的跳脫測試可以在本機容器做；要到線上 repo 驗證 CI 格式，才需要 O3（roadmap 第 7 節的閘門）。
   - 現在 repo 沒有給別人執行的程式，所以不急。
5. **SOURCES**：要分兩件事。
   - 研究來源清單：已經有。[sources.md](../research/sources.md) 與 [sources.json](../research/sources.json) 收了 Phase 0 研究過的 441 個來源（證據日期 2026-12-16）。規則的 `sources` 欄位引用其中的 ID（mvp 第 6.1 節），所以 Phase 2 的規則引用新來源時，要先補登。
   - 隨 repo 散布的第三方內容與顯名：還沒有，因為 repo 裡還沒有第三方資料。ADR 0012 定了由程式依資料檔的出處欄位產生，不手寫：OGDL 顯名出錯，視為自始未取得授權（R41）。第一份第三方衍生資料進 repo 時，同一個變更裡放入授權全文（例如 Unicode-3.0）與顯名。檔名用 SOURCES.md 或 NOTICE，到時再定。內容以來源的授權檔為準，不以套件中繼資料為準，因為好幾個來源兩者不一致（roadmap 第 9 節第 3 項）。
   - 第一輪建議參考 taiwanizer 的第三方授權清單：逐筆記出處，可散布與不可散布的分開（`dossiers/terminology-data.md` §2.11，round 1）。
6. **CHANGELOG**
   - 現在的紀錄：PROGRESS.md 第 9 節記文件的變更；decisions-needed.md 記擁有者的決定；其餘看 git 紀錄。這些是給接手的人看的，不是給使用者看的。
   - 規則資料的每筆變更，寫明影響哪些 rule ID（ADR 0002）：新增、改嚴重度、廢止，以及 profile 開關預設值的改變。
   - 會讓原本通過的 CI 失敗的變更另外列出，例如新增 error 規則，或詞彙層規則依 ADR 0005 的條件升為 error。後者 ADR 0005 另外要求給一個版本的緩衝。改變出廠預設 profile 時，ADR 0010 要求寫新的 ADR，並寫進變更紀錄。
   - 不寫精確率、召回率或誤報率，標明「內部參考」的也不寫。每次發布跑的內部迴歸評估，數字只留在內部報告（D3；roadmap 第 9 節第 7 項）。
7. **ROADMAP**：roadmap.md 已經是分階段計畫，PROGRESS.md 有現況與下一步。另開一份根目錄的 ROADMAP.md 會和它們分歧。Phase 6 時在 README 加連結即可。
8. **RFC 機制**：建議不另設格式。外部的人要提架構或政策層級的變更時，照 ADR 索引的規則，以 PR 送出一份 Proposed 的 ADR，在 PR 上討論，由擁有者決定是否改為 Accepted。ADR 範本已經有需求文件 §十六 要求的欄位。TR1 時，CONTRIBUTING 先用一句話指向這個流程；誰能參與討論、意見不同時怎麼決定，Phase 6 與 GOVERNANCE 一起寫。
9. **規則與術語提案流程**
   - 入庫條件已經分散寫好：欄位見 mvp 第 6.1、6.3 節與 schemas-v0.md；rule ID 穩定、範例原創、出處只寫引用（ADR 0002）；詞彙層最高到 warning，升為 error 要在可散布的臺灣文字上有 ≥ 299 個正確用法機會且 0 誤報（ADR 0005）；字元層以外的其他層照同一條件，另要求 UN = 0、樣本外、預先登錄（[internal-eval-plan.md](internal-eval-plan.md) 第 7 節 (a)）；有爭議的慣例做成 profile 開關，兩邊的出處都寫（ADR 0010）；證據附分母與區間，同一份資料校正又量測的數字標為樣本內（ADR 0011）；授權照 ADR 0012。Phase 2 要做的是整理成一份能逐條勾選的清單。
   - 用語提案另外要注意：樂詞網衍生的詞附 OGDL 三段式顯名，不能放進 CC0 檔（ADR 0012）；教育部辭典不用來做詞界保護（ADR 0005）；樂詞網臺灣欄能不能當可接受用法的權威，等 O1。
   - 每個詞都在 P5 上量誤報（roadmap 第 5 節）；內部影子語料能不能一起用，等 D9。沒有母語標註，標籤都來自單一模型家族，量到的數字只當內部參考（D3）。
   - 同一句話同時當規則範例與評估語料，屬 ADR 0012 的邊界情形 4，先問擁有者。
   - 對外版（TR1 或 TR3）再加：提案範本、要附哪些證據、誰審核。
10. **誤報回報流程**（§十五 寫作「誤判回報流程」）
    - 回報裡的字串來自使用者的產品：可能是機密，對本專案來說也是第三方內容。表單請回報者附一筆發現與最小重現，或改寫過、會觸發同一條規則的句子；不要貼整份報告或未公開的產品文字（REQUIREMENTS §十三 的 local-first、privacy-first）。
    - 確認是誤報之後，由維護者寫一個原創的最小範例，加進規則範例或迴歸測試（ADR 0011：確認過的誤報都轉成測試項並連到 issue）。不把回報者的字串放進 repo，更不放進 CC0 語料（ADR 0012）。迴歸 fixture 怎麼做，見 [internal-eval-plan.md](internal-eval-plan.md) 的「迴歸 fixture」一節：第三方字串改寫成原創、結構相同的句子，fixture 的結果不算成品質數字。
    - 分流時分三類：規則本身錯了，修規則；慣例不同，請使用者換 profile 或用專案覆寫（ADR 0010）；用法有爭議，轉成用語提案（第 9 列）。使用者端的暫時做法是 baseline（mvp 第 6.8 節）。
    - 回報要附的版本資訊（工具版本、規則資料版本、profile、Schema 版本）照報告格式（mvp 第 6.7 節；schemas-v0.md）。
    - 不用外部 AI 服務分流回報：AGENTS.md 規定，未經擁有者明確同意，不把產品文字送到外部 AI 或服務。
    - 工作量：E1 報告估計，活躍專案每月約 1–2 天處理誤報回報與詞表更新（判斷，`experiments/e1-eval.md` §14）。
11. **版本更新流程**：建議見第 3 節第 2 批。ADR 0004 的發布原則（不可變的 tag 與 release、附 checksum、能做就做 attestation、語意化版本並寫進報告、不在執行期下載）仍是提案，跟 D7 一起決定。ADR 0004 也要求發布流程、簽章與版本紀錄從公開的第一版就開始做。要在正式發布前先到線上演練，需要擁有者另外同意（O3 目前只涵蓋 CI 格式的實測；推論）。
12. **相容性政策**
    - 最小規則的內容已在 ADR 0002 定案：正式發布後，rule ID 不重用、不改義，廢止時保留 ID 並標記廢止（ADR 0002 第 3 點；mvp 第 6.1 節）。Schema 與報告欄位在第一次公開發布前可以調整（ADR 0002「未來遷移成本」；[schemas-v0.md](schemas-v0.md)）。報告欄位「只增不改」：mvp AC-03 寫的是「已發布的 JSON Schema」，列為 Phase 3 的驗收條件；roadmap 第 9 節第 1 項把同一件事放在 Phase 6。本文件的讀法是以觸發條件為準，從第一次發布 Schema（TR2 或 TR3）起適用。
    - 本文件建議把 rule ID 的不重用提前到進入預設分支起，不等第一次發布：repo 是公開的，代價只是編號不連續（第 5 節第 7 項，待擁有者決定）。不改義仍照 ADR 0002，從第一次發布起。這裡的 rule ID 只算正式的規則與用語資料；Schema 範例保留的 ID（例如 `FUX-DEMO-*`，見 schemas-v0.md）不算。擁有者若選「進入預設分支起」，Schema 的 `id` 欄位說明與 schemas-v0.md 要照同一個時點寫。
    - 已經定的部分，完整政策要納入：CLI 的參數、結束碼與報告格式要維持相容，報告欄位只增不改（ADR 0009 第 1 點與「未來遷移成本」。ADR 0009 寫「一旦公開」，本文件同樣讀作從第一次發布起）；schema 新增欄位不破壞舊資料，破壞性變更要升主版本並提供轉換工具（ADR 0002「影響與長期維護」）；詞彙層從 warning 升為 error，要寫進變更紀錄並給一個版本的緩衝（ADR 0005「未來遷移成本」）；改變出廠預設 profile（例如不設預設，或稱謂換成另一邊），要寫新的 ADR 取代 ADR 0010 並寫進變更紀錄；開關的名稱與值、`formal` 這個 id 一旦發布就維持相容（ADR 0010「未來遷移成本」）；換實作語言時，CLI 參數、結束碼與 JSON 報告格式保持相容（ADR 0004「未來遷移成本」）。
    - 完整政策在 Phase 6 定，從 1.0 起生效。還要定的事：上面沒有涵蓋的變更算不算破壞性、要不要升主版本，例如改變發現指紋的計算方式（會讓使用者的 baseline 失效；計算方式還沒定，mvp 第 6.8 節）、新增或升級 error 規則、改變出廠預設 profile；0.x 期間「升主版本」怎麼標示；廢止的規則保留多久；ID 對照表與轉換工具的形式（ADR 0002）。
    - ID 對照表屬 ADR 0012 的邊界情形 2（規則 ID 清單），第一次加入時先請擁有者決定授權。
    - 若依 [compiled-core-gate.md](compiled-core-gate.md) 的閘門加做編譯核心，兩種實作跑同一組範例，輸出要相同；規則資料的測試同時是第二種實作的相容性測試（ADR 0004）。
    - Schema 的版本與變更規則見 [schemas-v0.md](schemas-v0.md)。

## 3. 建議順序

依觸發條件分五批。TR1、TR2、TR3 由擁有者的決定帶動；TR4 隨外部的人開始使用而發生，通常在 TR2 之後，但 repo 是公開的，也可能更早。哪一個先到，對應的那一批就先做。

### 第 1 批：Phase 2 開始寫規則資料時

第 1、2 項照 Accepted 的 ADR 寫，不需要新的擁有者決定；清單中等 O1、D9 的項目照實標為待決。第 3 項是本文件的提案，要擁有者決定（第 5 節第 7 項）。

1. **規則與術語提案的內部檢查清單**（第 9 列）。理由：Phase 2 的閘門要求每條規則有理由、來源、正反例與測試，error 規則有誤報量測（roadmap 第 5 節）。條件已經定了，少的是一份能逐條勾選的清單。
2. **第三方內容的顯名**（第 5 列的散布部分）。理由：第一份第三方衍生資料進 repo 時就要附聲明（ADR 0012）。OGDL 顯名出錯視為自始未取得授權（R41），事後補不回來。
3. **rule ID 不重用的時點**（第 12 列）。理由：rule ID 一旦被別人的設定檔、抑制註解或 baseline 引用，再改就要做 ID 對照與轉換工具（ADR 0002「未來遷移成本」）。repo 是公開的，從第一筆規則資料就不重用，幾乎沒有成本。

### 第 2 批：第一次帶版本號的發布之前（TR2 或 TR3）

4. **版本更新流程**（第 11 列）。理由：tag 與 release 不可變（ADR 0004 的提案），發出去的版本號收不回來。建議：
   - 帶版本號的有三種：工具（CLI 與引擎）；規則資料，包括用語、字集、profile，以及由它產生的書面規範（ADR 0002）；JSON Schema。
   - Phase 6 之前，工具與規則資料共用一個 0.x 的版本號，一起發布；JSON Schema 照 [schemas-v0.md](schemas-v0.md) 帶自己的版本。報告記錄工具版本、規則資料版本、profile 與 Schema 版本（mvp 第 6.7 節）。
   - 第一次發布起，ADR 0002 的最小相容規則生效：rule ID 不重用、不改義，廢止時保留 ID 並標記廢止；報告欄位只增不改（mvp AC-03；ADR 0009 第 1 點）。Schema 的版本規則見 schemas-v0.md。
   - Phase 6 介面穩定時發 1.0，完整的相容性政策從 1.0 起生效。
   - 之後若規則資料要比程式更常發布，或有第二種實作要讀同一份資料（[compiled-core-gate.md](compiled-core-gate.md)），再把版本號拆開（推論）。
   - 每次發布：照 ADR 0004 的發布原則；`reuse lint` 通過（roadmap 第 9 節的閘門）；CHANGELOG 寫明影響的 rule ID；跑一次內部迴歸評估，數字留在內部報告（D3）。
5. **CHANGELOG**（第 6 列）。理由：使用者要知道哪些 rule ID 變了、哪些變更會讓 CI 失敗（ADR 0002、0005）；發布說明也是發布前要檢查有沒有品質宣稱的地方（ADR 0011）。
6. **SECURITY**（第 4 列），只在發布的是程式、skill 或 CI 設定範本時。理由：別人開始在自己的 repo 與 CI 執行之後，就需要私下回報的管道；管道要擁有者先決定（D8）。外部的人若在 TR2 之前就從公開的 repo 執行檢查器（TR4 先到），SECURITY 要在那之前就有。

### 第 3 批：開放外部貢獻之前（TR1）

7. **擁有者決定貢獻者條款**（第 4 節）。
8. **CONTRIBUTING**（第 1 列），包括指向 ADR 流程的一句話（第 8 列）。
9. **CODE_OF_CONDUCT**（第 2 列）。
10. **規則與術語提案的對外版**（第 9 列）。

理由：外部貢獻合併之後才定條款，就要逐一回頭找已經貢獻的人補上（推論；ADR 0012 對改程式碼授權有同樣的考量）；行為準則要有執行聯絡人才有作用。擁有者若在 Phase 2 或 Phase 3 就開放外部貢獻，這一批移到第 2 批之前。

### 第 4 批：開始有外部使用者之前（TR4，最晚 Phase 5）

11. **誤報回報流程**（第 10 列）。理由：Phase 5 要做使用者回饋流程與誤報分析（roadmap 第 8 節第 7 項）。回報牽涉機密字串與第三方內容，要先定好怎麼收、怎麼轉成測試，再讓外部的人開始用。

### 第 5 批：Phase 6

12. **GOVERNANCE**（第 3 列）、**RFC 機制的完整寫法**（第 8 列，沿用 ADR 流程）、**完整的相容性政策**（第 12 列）、README 指向 roadmap.md（第 7 列），以及 CONTRIBUTING 與 SECURITY 的英文摘要。理由：只有一位決策者、沒有外部維護者的時候，這些文件寫不出新內容（第 1.3 節原則 1）；Phase 6 是 roadmap 安排介面穩定、授權與安全審查、社群治理的階段。

## 4. 貢獻者條款（給擁有者的提案）

ADR 0012 沒有決定貢獻者條款。本節是提案，不是決定。ADR 0012 把這一項列為未決，但沒有像四種邊界情形那樣寫明「補記在本 ADR」（[ADR 索引](../adr/README.md)「新增、修改與取代」第 3 點）。擁有者決定後，另寫一份 ADR 記錄（例如「貢獻者條款」），或在 ADR 0012 補記；由擁有者選。

### 4.1 現況

- 第一輪曾提議貢獻者簽 DCO（`dossiers/nlp-context-and-evaluation.md` §6.1 第 6 點）。第二輪的授權查核只在待查的宣稱中提到它，沒有分析（`verify/licences.md` C13）。
- 現在沒有外部貢獻者。內容都出自擁有者與擁有者指派的 agent；`REUSE.toml` 的每一筆標示只有一個著作權人。
- repo 有多種授權：程式碼與 JSON Schema 檔採 MIT。文件、書面規範、規則與用語資料 CC BY 4.0；只有 100% 原創的評估語料用 CC0 1.0；第三方資料保留原授權（ADR 0012）。
- 之後要改程式碼授權（例如從 MIT 改成 Apache-2.0），要全部既有貢獻者同意，貢獻者越多越難（`verify/licences.md` C13、新風險 8）。實例：MCP 規格的 repo 從 MIT 轉為 Apache-2.0，新貢獻用 Apache-2.0，沒有取得同意的舊貢獻仍是 MIT（`dossiers/agent-ci-integration.md` §4，round 1 VERIFIED，round 2 沒有重查）。
- ADR 0012 的重新檢討條件中，有兩條可能牽動程式碼授權：採用者或貢獻者要求明示的專利授權（方案 D）；ADR 0004 的閘門決定加做編譯核心，例如用 Rust 時方案 E 的分量不同（見 [compiled-core-gate.md](compiled-core-gate.md)）。

### 4.2 選項

| 選項 | 做法 | 對本 repo 的優點 | 對本 repo 的缺點 |
|---|---|---|---|
| (a) 不另設條款 | 貢獻照它修改的檔案在 `REUSE.toml` 或檔頭標示的授權提供 | 沒有額外步驟 | 沒有任何紀錄證明貢獻者有權提交；CC0 語料沒有原創的保證；之後改授權要全部貢獻者同意。託管平台的服務條款是否把這種做法當預設，Phase 0 沒有查（UNKNOWN） |
| (b) DCO 1.1 sign-off | 每個 commit 加一行 `Signed-off-by`，表示貢獻者依 DCO 1.1 聲明有權依檔案標示的授權提交 | 負擔輕：不用簽約，不用簽署紀錄系統，也不需要第三方服務。DCO 依檔案標示的授權運作，和 REUSE 的逐檔標示方向一致；本 repo 多數檔案只標在 `REUSE.toml`，算不算 DCO 所說的檔案標示，見第 4.3 節（UNKNOWN） | 不給專案改授權的權利。第 (a) 點的條件是貢獻「全部或部分」由貢獻者自己寫成，第 (b) 點允許以既有的開源作品為基礎，所以不等於 100% 原創，不夠 CC0 語料用（第 4.4 節）。sign-off 行有姓名與 e-mail，第 (d) 點要貢獻者同意這筆紀錄公開、長期保存。條文針對的是開源軟體授權，用在 CC BY 4.0 文件與 CC0 語料上是否同樣貼切，屬法律判斷（UNKNOWN） |
| (c) CLA | 貢獻者簽一份協議，把授權或著作權給著作權人；常見內容包括專利授權與改授權的權利（推論） | 之後改授權（例如 ADR 0012 的方案 D 或 E）不必逐一取得同意；原創保證、專利授權與 CC0 的權利拋棄可以寫在同一份 | 要有人寫協議，需要法律意見，可能涉及付費服務；要保存簽署紀錄，常靠第三方服務，牽涉資料傳輸與對外聯絡（D8；推論）；提高貢獻的門檻，與 §十五 讓社群共同維護的方向相反；權利集中在一家公司，社群可能有疑慮（推論） |

表中與第 4.3、4.4 節對 DCO 1.1 各點的描述，出自撰寫者對條文的理解。Phase 0 沒有分析 DCO，本次也沒有連網重讀原文；擁有者決定前，應讀原文確認。

### 4.3 建議

- **採用 (b) DCO 1.1 sign-off**，適用所有外部貢獻。另外兩件事一起做：
  - CC0 語料的貢獻，另加原創聲明（第 4.4 節）。
  - 規則與用語資料的貢獻，填出處欄位（ADR 0002 的 `sources`）；樂詞網衍生的內容附 OGDL 三段式顯名（ADR 0012）。
- **在 TR1 之前決定。** 現在決定的成本最低：沒有既有的貢獻要補簽。
- **理由**
  1. 負擔輕。sign-off 可以用只依賴標準函式庫的腳本檢查，有 CI 之後放進 CI，不需要外部服務（推論）。
  2. 對得上逐檔授權。DCO 聲明的是依檔案標示的授權提交。本 repo 的標示在 `REUSE.toml` 與 SPDX 檔頭；多數檔案只標在 `REUSE.toml`，檔案裡沒有。這算不算 DCO 所說「檔案中標示的授權」，屬法律判斷（UNKNOWN）。CONTRIBUTING 可以寫明：`REUSE.toml` 的標示視同檔案的標示（推論）。
  3. 目前沒有改程式碼授權的計畫。ADR 0012 沒有採用方案 D。
  4. §十五 的方向是社群共同維護。CLA 提高門檻，又把權利集中在一家公司（推論）。
- **什麼情況改選 (c) CLA**：擁有者預期會改程式碼授權，例如有人要求明示的專利授權，或編譯核心想用 MIT OR Apache-2.0，又不想之後逐一取得同意。另一條路是在 TR1 之前先把授權定下來，再用 DCO。
- **不建議 (a)**：沒有任何紀錄能證明貢獻者有權提交，CC0 語料也沒有原創的保證。
- **一起要決定的細節**
  - 擁有者與擁有者指派的 agent 的 commit，要不要也加 sign-off。AI 不能代替人做 DCO 的聲明（推論）；若 CI 對所有 commit 檢查 sign-off，這類 commit 要由擁有者簽，或排除在檢查之外。
  - 外部貢獻者保有著作權時，`REUSE.toml` 的著作權行怎麼寫：逐一加列，或改成涵蓋貢獻者的寫法。REUSE 3.3 對這點怎麼要求，Phase 0 沒有查（UNKNOWN）。
  - 個人資料：sign-off 行的姓名與 e-mail 會留在公開的 git 紀錄，AGENTS.md 則不許在 repo 放私人資訊與帳號名稱。兩者怎麼兼顧要一起定，例如允許用不公開個人信箱的地址；`REUSE.toml` 若逐一列出貢獻者，只寫姓名，不寫 e-mail（推論）。

### 4.4 CC0 語料的原創聲明

**為什麼 DCO 不夠。** DCO 聲明的是貢獻者有權依檔案標示的授權提交，不是內容全部原創：第 (a) 點允許部分自寫，第 (b) 點允許以既有的開源作品為基礎。ADR 0012 對 CC0 語料的要求更嚴：不含任何第三方字串，也不含樂詞網的內容。所以有些 DCO 允許的貢獻，CC0 語料不能收，例如：

- 已經以 CC0 釋出的第三方句子，例如 Common Voice 的 zh-TW 句子（ADR 0011 第 5 點）。依第 (b) 點以同一授權提交，看來沒有問題（推論）；但它是第三方字串，ADR 0012 不許放進 CC0 語料。
- 貢獻者自己寫的通用短標籤，剛好和量測語料中的字串完全相同。依第 (a) 點沒有問題；但 ADR 0012 要求入庫前與量測語料比對。E1 的題目若要入庫，也要先排除完全相同的字串（下面第 5 項）。

混入這類字串，該部分就不能用 CC0；ADR 0012 把這列為「CC0 語料被汙染」的風險。

**聲明要涵蓋的事**（措辭在寫 CONTRIBUTING 時定）：

1. 每一則字串與標籤都是貢獻者為本專案新寫的。沒有複製或改寫任何產品、repo、語系檔、量測語料、網站、辭典或樂詞網的內容，也沒有拿它們當底稿（ADR 0012；licensing.md 第 5.4 節）。
2. 字句與標籤不是由外部模型產生的。ADR 0011 第 9 點規定不用外部模型產生測試集（D4），CC0 評估語料就是測試集。要收這類貢獻，需要擁有者重新決定；Phase 0 由 codex 產生字句的 180 題能不能入庫，也還在等 D5。用了其他輔助工具的，寫明是哪些工具。
3. 貢獻者有權處分這些內容；在職務上寫的，要有雇主同意（推論）。
4. 貢獻者同意以 CC0 1.0 釋出。
5. 貢獻者知道入庫前會和量測語料比對，完全相同的字串會被拿掉或退回。E1 做過同樣的比對：360 題中有 15 題與量測語料的字串完全相同，都是 6 個字以內的通用短標籤（`experiments/e1-heldout.md` §6.4、§11）。
6. 不含個人資料或真實的客戶資料（推論）。

**怎麼記錄。** PR 描述逐項勾選，commit 訊息另加一行聲明；格式在寫 CONTRIBUTING 時定。委託撰寫的內容照 ADR 0012：委託時就寫明授權。

## 5. 需要擁有者決定的事

| # | 要決定的事 | 選項 | 建議 | 最晚何時 | 相關 |
|---|---|---|---|---|---|
| 1 | 貢獻者條款 | (a) 不另設；(b) DCO 1.1；(c) CLA | (b)，CC0 語料另加原創聲明（第 4 節）；決定後另寫 ADR，或在 ADR 0012 補記 | TR1 之前 | ADR 0012 |
| 2 | 之後會不會改程式碼授權 | 會：改選 CLA，或在 TR1 之前先定案；不會：DCO 即可 | 維持 ADR 0012 的 MIT；有人要求專利授權，或編譯核心定案時再看 | TR1 之前 | ADR 0012 的重新檢討條件；compiled-core-gate.md |
| 3 | 什麼時候開放外部貢獻（TR1）；開放之前，README 要不要寫明暫不接受外部 PR | — | 開放前先完成第 3 批。README 加一句的成本很低，加不加由擁有者決定 | 擁有者決定 | ADR 0012（貢獻者條款未決） |
| 4 | 行為準則的條文與執行聯絡人 | 採用現成條文（例如 Contributor Covenant）或自寫；聯絡人是擁有者或擁有者指定的人 | 採用現成條文，先確認授權；整份放進 repo 要擁有者同意（AGENTS.md 不複製第三方文字）。聯絡人不能是 agent | TR1 之前 | D8 |
| 5 | 安全回報的管道與收件人 | 託管平台的私下回報功能（Phase 0 沒有查）；專用信箱 | 由擁有者決定收件人與回覆時限 | TR2 或 TR4 先到者之前 | D8 |
| 6 | 誰回覆外部的 issue、誤報回報與提案 | 擁有者親自回覆；agent 擬稿、擁有者送出 | — | TR1 或 TR4 先到者 | D8 |
| 7 | rule ID 從什麼時候起不重用（2026-12-17 擁有者決定：進入預設分支起） | 第一次發布後（ADR 0002 的寫法）；進入預設分支起 | 進入預設分支起：repo 已公開，代價只是編號不連續。只算正式的規則與用語資料，Schema 範例保留的 ID 不算；選定後 schemas-v0.md 照同一個時點寫 | Phase 2 寫規則資料之前 | ADR 0002；mvp 第 6.1 節；schemas-v0.md |
| 8 | 版本號的分法；ADR 0004 的發布原則 | 工具與規則資料共用一個版本號，或各自帶版本號 | Phase 6 前共用 0.x，Schema 另帶版本（第 3 節第 2 批）；發布原則跟 D7 一起決定 | TR2、TR3 之前 | ADR 0004；D7；schemas-v0.md |
| 9 | 書面規範的名稱政策與商標 | 被修改的版本能不能沿用名稱、怎麼標示 | 建議跟 D7（商標檢查）一起決定 | Phase 6 發布前 | ADR 0012；D7 |
| 10 | 會讓原本通過的 CI 失敗的變更（新增 error 規則、詞彙層升為 error、改變出廠預設 profile），在語意化版本中怎麼算 | 算破壞性變更：升主版本；不算：CHANGELOG 另列 | Phase 6 定完整相容性政策時一起決定。已經定的照做：升為 error 寫進變更紀錄並給一個版本的緩衝（ADR 0005）；改變出廠預設要寫新的 ADR 並寫進變更紀錄，開關的名稱與值、`formal` 這個 id 發布後維持相容（ADR 0010） | Phase 6 | ADR 0002、0004、0005、0010 |

## 6. 限制

- 本文件沒有連網，也沒有做新的查核。DCO 1.1 的條文與它本身的授權條件、`REUSE.toml` 的標示算不算 DCO 所說的檔案標示、Contributor Covenant 的授權與 zh-TW 版本、託管平台的私下回報功能與服務條款、REUSE 3.3 對多位著作權人的要求，Phase 0 都沒有查，文中標為 UNKNOWN 或「推論」。
- CLA 的常見內容與簽署方式，是一般做法的描述（推論），沒有讀任何一份 CLA。
- 本文件不是法律意見。貢獻者條款若要請專業人士確認，屬對外聯絡，也可能是付費服務，要擁有者決定（REQUIREMENTS §二十；D8）。

## 7. 證據來源

Phase 0 工作筆記（未公開）：

- 需求文件（`REQUIREMENTS.md`）：「專案範圍」、§十三、§十五、§十六、§二十。
- `verify/licences.md`：C13（授權方案；待查的宣稱中提到第一輪的 DCO 提議）、新風險 8（改程式碼授權要全部既有貢獻者同意）。
- `verify/critic.md`：§2.2（§十四 授權與來源治理的缺口）、§9 第 1 點（授權要在接受外部 PR 之前定案）。
- `dossiers/nlp-context-and-evaluation.md`：§6.1 第 6 點（第一輪提議貢獻者簽 DCO）。
- `dossiers/agent-ci-integration.md`：§4（MCP 規格 repo 的授權轉換）、§15（發布給別人安裝時的供應鏈做法）。
- `dossiers/terminology-data.md`：§2.11（taiwanizer 的第三方授權清單）。
- `experiments/e1-heldout.md`：§6.4、§11、§12（原創性比對、與量測語料相同的 15 題、codex 字句的條款）。
- `experiments/e1-eval.md`：§14（每月約 1–2 天的維護估計）。

公開文件：

- [roadmap.md](roadmap.md)、[mvp.md](mvp.md)、[decisions-needed.md](decisions-needed.md)、[requirements-summary.md](requirements-summary.md)
- [ADR 索引](../adr/README.md)；ADR [0002](../adr/0002-rule-data-single-source-of-truth.md)、[0004](../adr/0004-implementation-language-and-distribution.md)、[0005](../adr/0005-lexical-layer.md)、[0009](../adr/0009-integration-order-and-ci-gate.md)、[0010](../adr/0010-style-profiles-and-default.md)、[0011](../adr/0011-evaluation-and-benchmark-governance.md)、[0012](../adr/0012-licensing.md)
- [licensing.md](../research/licensing.md)、[sources.md](../research/sources.md)、[risks.md](../research/risks.md)、[`REUSE.toml`](../../REUSE.toml)
- [AGENTS.md](../../AGENTS.md)、[PROGRESS.md](../PROGRESS.md)
- Phase 1 同一批的文件：[schemas-v0.md](schemas-v0.md)、[internal-eval-plan.md](internal-eval-plan.md)、[compiled-core-gate.md](compiled-core-gate.md)
