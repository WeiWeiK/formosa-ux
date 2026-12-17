# G16：17 條內容設計原則的逐條查核

| 項目 | 內容 |
|---|---|
| 證據日期 | 2026-12-16 |
| 輪次 | round 3（G16）。round 2 只抽查過其中 5 條 |
| 判定 | **「17 條原則各有 ≥ 3 個獨立組織支持」不成立，要改寫成實際數字。** 核心主張 16 條 VERIFIED、1 條 CONTESTED（#15，GNOME 反對）、0 條 FEWER。dossier 有 6/17 條高估了組織數。E1 規則引用的 13 條，核心主張全部 VERIFIED；要改的只有出處與說明文字 |
| 證據 | Phase 0 工作筆記（未公開）：`gaps/g16-principles.md`、`gaps/g16-principles.json`；相關的 `verify/style-locale-content.md`（§11）、`verify/critic.md` |

> **判讀只有一位。** 78 筆引用全由一個代理（Claude Opus 5.5）打開與判定，沒有第二位評分者。PARTIAL 與 SUPPORTS 的邊界可能有人不同意（第 9 節）。
>
> **本文不引用原文。** 原則用 Formosa 自己的話寫成。工作筆記中每筆證據附有一段原文短語，用來逐字核對；本文不收錄這些短語，只列判定、計數、授權類別與 locator 類型。

## 1. 問題

round 1 的國際內容設計 dossier 說：「至少有 3 個獨立組織支持的原則有 17 條」。E1 規則的依據欄引用其中 13 條。round 2 只抽查了 5 條，其中 #16 的 SAP 出處不成立。本實驗把 17 條的每一個出處重新打開，回答：

1. 每筆引用是否真的支持該原則的核心主張？
2. 每條原則實際有幾個獨立組織支持？有沒有組織明文反對？
3. 每個來源的授權允許 Formosa 做什麼：改寫、只能引用，還是不明？
4. 每條原則能不能原樣用在 zh-TW？

## 2. 摘要

| 指標 | 結果 |
|---|---|
| M1 引用判定（78 筆） | SUPPORTS 71/78 = 91.0% [82.38%, 96.32%]；PARTIAL 6/78 = 7.7% [2.88%, 15.99%]；FAILS 1/78 = 1.3% [0.03%, 6.94%]；UNREACHABLE 0/78 |
| 失敗率（不含同日擷取檔） | 0/77 [0.00%, 4.68%] |
| 非 SUPPORTS 比例（事後） | 7/78 = 9.0% [3.68%, 17.62%] |
| M2 原則標籤 | VERIFIED 16/17 = 94.1% [71.31%, 99.85%]；CONTESTED 1/17 = 5.9% [0.15%, 28.69%]；FEWER 0/17 [0.00%, 19.51%] |
| dossier 高估組織數 | 6/17 = 35.3% [14.21%, 61.67%]（#10、#11、#12、#13、#16、#17） |
| 剛好 3 個組織、沒有任何「另見」墊底 | 2/17 = 11.8% [1.46%, 36.44%]（#12、#16） |
| M4 locator 缺陷 | 4/78 = 5.1% [1.41%, 12.61%] |
| 附屬子句（19 項） | VERIFIED 10/19 = 52.6% [28.86%, 75.55%]；FEWER 8/19 = 42.1% [20.25%, 66.50%]；CONTESTED 1/19 = 5.3% [0.13%, 26.03%] |
| M5 授權（53 份文件） | adaptable 26 = 49.1% [35.06%, 63.16%]；citation-only 24 = 45.3% [31.56%, 59.55%]；unknown 3 = 5.7% [1.18%, 15.66%] |
| 每條原則至少一個 adaptable 來源 | 17/17 [80.49%, 100%] |
| M6 zh-TW 可轉移性（推論） | unchanged 11/17 = 64.7% [38.33%, 85.79%]；adapt 5/17 = 29.4% [10.31%, 55.96%]；n/a 1/17 = 5.9% [0.15%, 28.69%] |

區間是 Clopper-Pearson 95%。這些區間把 78 筆引用當成 dossier 撰寫過程的樣本；就這份 dossier 本身而言，78 筆是全數普查。

## 3. 預先登錄與方法

### 3.1 時間與範圍

- 預先登錄在 2026-12-16 20:15:11 UTC 寫入並算出 SHA-256 `1eabc1b444ccc848fa6d78a742ffd81e7cd29f0b2db85196241808fb106ba6d8`，在打開任何來源頁面之前。第一個來源在 20:15:39 下載，查核在 20:58 結束。
- 範圍：dossier 原則表「支持來源」欄的每個（原則、組織）配對，共 77 筆；加上 round 2 為 #16 補上的 Canada.ca，共 78 筆。
- 每筆記錄：含錨點的 URL（repo 來源另附釘選 commit 與行號）、查核日期、頁面修改日期（若有）、頁面授權、至多一段短語（英文 ≤ 12 字、中文 ≤ 20 字，不抄規則清單）、判定。

### 3.2 判定規則（事前寫定）

**單筆引用。**

| 判定 | 定義 |
|---|---|
| SUPPORTS | 頁面有明文指引，內容與核心主張相同，且適用於該原則涵蓋的至少一種 UI 情境 |
| PARTIAL | 只支持附屬子句；或只有範例隱含、沒有明文規則；或講相關但不同的主張。不計入支持數 |
| FAILS | 頁面打得開，也找到被引用或相關的段落，但沒有支持核心主張的內容 |
| UNREACHABLE | 404、403、需要登入、只能 JS 渲染且沒有擷取檔可讀。歸為 UNKNOWN |

locator 缺陷另外記錄，與支持與否分開：URL 打不開、行號或錨點對不到、頁面已搬家。

**原則層級。** 計數有兩種：N_org（以組織名稱計）與 N_group（同一企業集團算一個）。事先列出的合併是 IBM＋Red Hat、Microsoft＋GitHub、Intuit＋Mailchimp，要先在原始資料上確認所有權。

| 標籤 | 定義 |
|---|---|
| CONTESTED | 至少一個組織的頁面經打開確認，對同一情境明文建議相反做法。不論支持數多少 |
| VERIFIED | 不是 CONTESTED，且 N_group ≥ 3（只算 SUPPORTS） |
| FEWER | 不是 CONTESTED，且 N_group < 3 |

反對的分級：OPPOSES（同一情境建議相反做法，使原則成為 CONTESTED）；ALLOWS-EXCEPTION（明文允許在某個具名情況下例外，只記範圍註記）；ALTERNATIVE（用別的方式避開該情境，只記錄）。

**授權類別**（以被引用頁面的文字為準，不看程式碼授權）：

| 類別 | 定義 |
|---|---|
| adaptable | 允許改寫、翻譯與再散布（含商業），條件只有標示出處或保留聲明。例如 MIT、Apache-2.0、CC BY 4.0、OGL v3.0、CC0 |
| adaptable-copyleft | 允許改寫，但有相同方式分享條件（例如 CC BY-SA）。與 MIT 散布有衝突 |
| citation-only | 所有權利保留、找不到授權聲明、用途受限，或只限非商業。只能引用原則與短語，不能改寫原文 |
| unknown | 打不開授權或條款頁 |

**zh-TW 可轉移性**（推論，由代理判斷）：unchanged（判準不依賴英文文法、拼寫、標點字形或英語文化慣例，只需重寫範例）；adapt（精神可用，但判準要改，例如改用中文字數、全形標點，或先做 zh-TW 才有的選擇）；n/a（處理的問題在 zh-TW 目標語 UI 文字中不存在）。

**判讀規則**（量測後不改）：

| 規則 | 內容 |
|---|---|
| R1 | 17 條全部 VERIFIED，「17 條各有 ≥ 3 個獨立組織支持」才成立；否則改寫成實際數字並列出例外 |
| R2 | E1 規則引用的原則若為 FEWER，該規則的依據不得寫成「國際共識」，也不得只憑此設為預設開啟的 error |
| R3 | E1 規則引用的原則若為 CONTESTED，該規則要做成 profile 可關閉，並列出反對的組織 |
| R4 | 失敗率的區間上界 ≥ 10%，日後的標準與規則文件只能引用判為 SUPPORTS 的出處 |
| R5 | 可轉移性為 n/a 的原則，不得當作 zh-TW 檢查規則的依據 |
| R6 | 沒有 adaptable 來源的原則，Formosa 只能用自己撰寫的文字表達，來源清單只列 URL |

**補位與反對證據。** 某條原則查完後 N_group < 3 時，一定要找替代組織（先找 dossier 矩陣已列的其他來源，#14 另加 W3C），每條最多 3 次 WebSearch，替代組織必須打開原文並判為 SUPPORTS 才計入。每條最多 2 次 WebSearch 找反向指引；dossier 已提到的反例與事先列出的候選都要親自打開。

### 3.3 存取方式

- 112 次抓取都記在工作筆記的清單中（日期、HTTP 狀態、最終網址、位元組數、SHA-256）。
- 網頁用 curl 抓取，再用代理自寫的標準函式庫腳本轉成文字，以 `python3 -I` 執行。GitHub 用唯讀的 `gh api` 讀預設分支 HEAD 並記下 commit；GitLab 用公開 API。
- 只能 JS 渲染的網站改讀資料端點：Apple HIG 的 DocC JSON、Material 3 的內容 JSON、Stripe 與 Cloudscape 的 `.md` 端點、Atlassian 的 `llms` 文字檔。
- 沒有執行任何第三方程式，也沒有用瀏覽器。WebFetch 的輸出經過模型改寫，只當找頁面的線索，不當 VERIFIED 證據。
- 打不開的：SAP 的頁面回 403，改讀 round 2 同日留下的擷取檔，標為 capture；GNOME HIG 的原始碼 repo 回 406，授權未知；Canada.ca 條款頁連線失敗，相關說法記為 REPORTED。
- 證據檢查：`ledger.py` 把 135 列證據中的每段短語與存下的原文逐字比對（只正規化空白與引號），全部找到；95 個「檔案與行號」形式的 locator 也逐一確認。

### 3.4 套用規則時的判讀慣例

1. 連言的核心主張只講到一半的，算 PARTIAL。例如 #10 要求「說明為什麼是空的」與「給下一步」，只講下一步的頁面是 PARTIAL。
2. #14 拆成兩個並列核心：14a（不只靠感官特徵指示操作）與 14b（連結文字要能單獨理解），各自計數，原則狀態取較差者。每筆引用依 dossier locator 指的那一半判定。
3. 在同一情境「建議」相反做法才算 OPPOSES；只在具名情況「允許」算例外。
4. 已被取代的指引不算組織目前的立場。
5. 位於「該公司專用、非通用指引」一節的條目仍照計；拿掉這些條目，受影響的四條原則也都還有 ≥ 3 個組織。
6. 頁面沒有授權聲明、而管轄的條款或授權檔打不開，記 unknown；頁面沒有聲明、也找不到條款或開放授權，依著作權預設記 citation-only。
7. 標籤只用「引用＋補位」計數。打開頁面時順手讀到的其他組織記為「另見」，只當穩健性參考；沒有任何一條核心主張的標籤需要靠「另見」。

### 3.5 與預先登錄的差異

- 指標與判讀規則都沒有改。
- 預先登錄的前言寫「E1 引用其中 14 條」，實際是 13 條（#1–#12 與 #14）。這段文字在雜湊範圍內，所以不改原檔，只在報告中更正，不影響任何指標。
- 事後另報非 SUPPORTS 比例，以及附屬子句「含另見」的版本，都不參與判讀。
- 找反對證據的 WebSearch 只用在 #3、#4、#15（各 1 次）；事先列出的反例與候選全部打開了。
- 作業疏失：一次統計腳本的輸出被誤寫到工作區外，內容只有該腳本的輸出，約一分鐘內發現並刪除。

## 4. 結果

### 4.1 PARTIAL、FAILS 與 locator 缺陷

- 6 筆 PARTIAL：Apple #10、ByteDance Semi #10、Vercel #11、Red Hat #12、AWS #13、GNOME #17。
- 1 筆 FAILS：SAP #16（與 round 2 的結論相同）。
- 4 筆 locator 缺陷：#2 Adobe 的錨點指到沒有相關內容的小節；#5 Google 的網址少了一段路徑；#14 Atlassian 指向另一個檔案；#17 Microsoft 指向索引頁。另有幾筆不算缺陷但出處要更新（頁面的 canonical 已改、線上頁已移除只剩封存 repo、行號偏移）。

### 4.2 組織數與集團合併

- 事先列出的集團合併都已在原始資料上確認（Red Hat 屬 IBM 集團；Mailchimp 的母公司是 Intuit）。主要計數中，合併沒有讓任何數字變少，所以 N_org = N_group。GitHub 沒有被引用。
- 高估的 6 條：#10（6 → 4）、#11（7 → 6）、#12（4 → 3）、#13（5 → 4）、#16（dossier 原列 3 個只有 2 個成立，加 Canada.ca 為 3）、#17（5 → 4）。原因是把只有範例、只講一半或只講附屬子句的頁面算成支持（6 筆 PARTIAL），加上 SAP 那 1 筆 FAILS。
- 兩條靠補位才到 3 個組織：#14a 原本只有 GOV.UK 與 Twilio，補上 W3C（WCAG 2.2 成功準則 1.3.3）與 Microsoft；#16 靠 Canada.ca 補位。
- #12 與 #16 剛好 3 個組織、沒有「另見」墊底。只要其中一個出處改版，就會掉到 FEWER。

### 4.3 附屬子句

| # | 附屬子句 | 狀態 | 支持組織數（引用＋補位） | 註記 |
|---|---|---|---|---|
| 1a | 必要時說明原因 | VERIFIED | 4 | |
| 1b | 訊息放在問題旁邊 | VERIFIED | 3 | |
| 3 | 驗證錯誤不道歉 | VERIFIED | 3 | 只有 GOV.UK 直接寫到驗證錯誤，另 2 個是由較大類別推導 |
| 4 | 避免過度熱情 | FEWER | 2 | 加上「另見」為 VERIFIED |
| 6-ok | 不用泛用的 OK | FEWER | 2 | Apple 允許純資訊提示用 OK；加上「另見」為 VERIFIED |
| 6-flow | 不用 Continue、Get started | **CONTESTED** | 2 | Apple、GOV.UK 反對 |
| 7 | 維護術語表或詞彙清單 | FEWER | 2 | |
| 8 | 重要資訊放前面 | VERIFIED | 5 | |
| 10a | 說明資料何時出現 | VERIFIED | 3 | |
| 10b | 依類型分開處理 | VERIFIED | 4 | |
| 11a | 可復原者優先提供 Undo | FEWER | 1 | |
| 11b | 不可逆才確認 | VERIFIED | 6 | |
| 11c | 高風險要輸入名稱 | FEWER | 2 | |
| 12 | 不要偽裝成一般錯誤或驗證錯誤 | FEWER | 1 | |
| 15 | 不同時用第一與第二人稱指稱使用者（改寫後） | VERIFIED | 4 | 原寫法改寫，因為有組織明文讓服務自稱「我們」、稱使用者「你」 |
| 16-desc | 欄名說明內容 | VERIFIED | 3 | |
| 16-short | 欄名簡短 | FEWER | 1 | |
| 17a | 短句 | VERIFIED | 4 | |
| 17b | 不要跨控制項拼句 | FEWER | 2 | |

加上「另見」後：VERIFIED 12/19 = 63.2% [38.36%, 83.71%]、FEWER 6/19 = 31.6% [12.58%, 56.55%]、CONTESTED 1/19。

### 4.4 授權

- 以文件計（78 筆引用用到 53 份文件）：見第 2 節。
- 以組織計（21 個）：

| 類別 | 組織數 | 組織 |
|---|---|---|
| 至少有一份 adaptable 文件 | 9/21 = 42.9% [21.82%, 65.98%] | GOV.UK、Microsoft、Vercel、Ant Design、IBM、GitLab、Twilio、Red Hat、ByteDance Semi |
| 只有 citation-only | 9/21 = 42.9% [21.82%, 65.98%] | AWS、Adobe、Apple、Atlassian、Google、Intuit、Mailchimp、Shopify、Stripe |
| unknown | 3/21 = 14.3% [3.05%, 36.34%] | SAP、Canada.ca、GNOME |

- 最薄的是 #4 與 #14b（可改寫的來源只有 GOV.UK）、#17（只有 Microsoft 已封存的 CC BY 快照與 Win32 指南）。
- 一個組織在不同文件可以有不同類別。例如 Microsoft 的封存快照與 Win32 指南是 CC BY 4.0，但線上版只能引用（第 8 節）。

## 5. 17 條原則總表

### 5.1 標籤、組織數與影響

核心主張是 Formosa 依 G16 預先登錄的寫法，不是任何來源的原文。「組織數」是 dossier 宣稱 → 本次 N_org／N_group（只算引用與補位中的 SUPPORTS）。

| # | 核心主張 | 標籤 | 組織數 | PARTIAL／FAILS | 反對、例外、替代 | zh-TW | E1 規則 |
|---|---|---|---|---|---|---|---|
| 1 | 錯誤訊息要說明發生了什麼，以及怎麼修正或下一步 | VERIFIED | 6 → 6／6 | — | — | unchanged | ERR-001、ERR-002、ERR-004、VAL-001 |
| 2 | 錯誤訊息不責怪使用者 | VERIFIED | 3 → 3／3 | — | — | unchanged | ERR-003 |
| 3 | 只有嚴重或系統造成的問題才道歉 | VERIFIED | 4 → 4／4 | — | — | adapt | EMO-006 |
| 4 | 錯誤或嚴肅情境不用感嘆詞、俏皮話或幽默 | VERIFIED | 3 → 3／3 | — | Canva 例外 | adapt | EMO-001、002、003、004、005、008，ERR-002 |
| 5 | 少用驚嘆號 | VERIFIED | 3 → 3／3 | — | — | adapt | EMO-003 |
| 6 | 按鈕標籤用具體動詞描述動作結果 | VERIFIED（附屬子句 6-flow CONTESTED） | 5 → 5／5 | — | Apple、Microsoft 例外；6-flow 有 Apple、GOV.UK 反對 | adapt | MKT-002、CONF-001、CONF-005 |
| 7 | 同一概念只用同一個詞 | VERIFIED | 5 → 5／5 | — | — | unchanged | TERM-001 |
| 8 | 精簡，刪掉不增加意義的字 | VERIFIED | 5 → 5／5 | — | — | unchanged | EMO-007、MKT-001、OFF-002、RED-003 |
| 9 | 不重複畫面上已有的資訊 | VERIFIED | 5 → 5／5 | — | — | unchanged | RED-001、RED-004 |
| 10 | 空狀態說明為什麼是空的，並給下一步 | VERIFIED | 6 → 4／4 | Apple P、ByteDance Semi P | — | unchanged | EMPTY-001 |
| 11 | 破壞性操作的處理方式依嚴重度或可否復原而定 | VERIFIED | 7 → 6／6 | Vercel P | — | unchanged | CONF-001、002、004、005 |
| 12 | 權限不足時說明原因或取得權限的途徑 | VERIFIED（剛好 3） | 4 → 3／3 | Red Hat P | GitLab 替代（直接隱藏功能） | unchanged | PERM-001、PERM-002 |
| 13 | 依嚴重度或後果選擇訊息元件 | VERIFIED | 5 → 4／4 | AWS P | — | unchanged | 無 |
| 14a | 不只靠形狀、顏色、位置等感官特徵指示操作 | VERIFIED（靠補位） | 4（整條）→ 4／4 | Apple P、Atlassian P | — | unchanged | RED-002 |
| 14b | 連結文字要能單獨理解 | VERIFIED | 4（整條）→ 3／3 | W3C P | — | unchanged | RED-002 |
| 15 | 直接以第二人稱稱呼使用者 | **CONTESTED** | 4 → 4／4 | — | GNOME 反對；Microsoft 例外 | adapt | 無（支持 PROF-001 不設預設值） |
| 16 | 表格要有標題或 caption | VERIFIED（剛好 3） | 3 → 3／3 | SAP F | — | unchanged | 無 |
| 17 | 為翻譯而寫：避免慣用語、俚語與文化梗 | VERIFIED | 5 → 4／4 | GNOME P | — | n/a | 無 |

### 5.2 支持組織的授權類別

以組織計：該組織在這條原則的 SUPPORTS 證據中，只要有一份文件是 adaptable，就算 adaptable。這一欄由本文依 `gaps/g16-principles.json` 計算。「可改寫的支持來源」含「另見」的組織，取自 G16 的最終表。

| # | 支持組織 | adaptable／citation-only／unknown | 可改寫的支持來源（含另見） |
|---|---|---|---|
| 1 | Adobe、Apple、Intuit、Microsoft、Shopify、Vercel | 2／4／0 | GOV.UK、GitLab、Microsoft、Red Hat、Twilio、Vercel |
| 2 | Adobe、Ant Design、Apple | 1／2／0 | Ant Design、Microsoft、Red Hat、Twilio |
| 3 | Adobe、Ant Design、GOV.UK、Microsoft | 3／1／0 | Ant Design、GOV.UK、Microsoft、Twilio |
| 4 | Apple、GOV.UK、Google | 1／2／0 | GOV.UK |
| 5 | Ant Design、Google、Mailchimp | 1／2／0 | Ant Design、Microsoft |
| 6 | Apple、GOV.UK、IBM、Stripe、Vercel | 3／2／0 | GOV.UK、GitLab、IBM、Microsoft、Vercel |
| 7 | Ant Design、Apple、GitLab、Shopify、Vercel | 3／2／0 | Ant Design、GitLab、Vercel |
| 8 | Ant Design、Apple、GOV.UK、Google、Microsoft | 3／2／0 | Ant Design、GOV.UK、Microsoft |
| 9 | Apple、ByteDance Semi、Google、Microsoft、Shopify | 2／3／0 | ByteDance Semi、GitLab、Microsoft |
| 10 | GitLab、IBM、Intuit、Stripe | 2／2／0 | GitLab、IBM |
| 11 | AWS、Apple、GitLab、IBM、Intuit、Microsoft | 3／3／0 | GitLab、IBM、Microsoft |
| 12 | GOV.UK、IBM、Twilio | 3／0／0 | GOV.UK、IBM、Twilio |
| 13 | Adobe、Atlassian、GitLab、IBM | 2／2／0 | GitLab、IBM、Twilio |
| 14a | GOV.UK、Microsoft、Twilio、W3C | 2／2／0 | GOV.UK、Twilio |
| 14b | Apple、Atlassian、GOV.UK | 1／2／0 | GOV.UK |
| 15 | Ant Design、Canada.ca、Google、Vercel | 2／1／1 | Ant Design、GOV.UK、Vercel |
| 16 | Canada.ca、GOV.UK、IBM | 2／0／1 | GOV.UK、IBM |
| 17 | Google、Mailchimp、Microsoft、Shopify | 1／3／0 | Microsoft |

### 5.3 可轉移性的理由（代理的推論，未用語料驗證）

| # | 判斷 | 理由（摘述） |
|---|---|---|
| 3 | adapt | 英文來源的門檻是「嚴重」，Ant Design 的門檻是「系統造成」，zh-TW 要先定一種；「不好意思」在英文沒有對應詞，地位要另訂 |
| 4 | adapt | 中文的俏皮多半來自語氣詞、波浪號與顏文字，英文來源沒有這一類；感嘆詞清單也要換成中文 |
| 5 | adapt | 標點改為全形；zh-TW 譯文常把英文驚嘆號改成句號，門檻要另訂 |
| 6 | adapt | 中文按鈕是動詞＋受詞、通常 2–4 字；「確定」在 zh-TW 對話框很常見，例外情境要用中文詞另列 |
| 15 | adapt | zh-TW 要先在「你」「您」與省略主詞之間選擇（profile）；中文 UI 常省略主詞，GNOME 的中性視角反而接近 zh-TW 常態 |
| 17 | n/a | 核心處理的是原文的可譯性，zh-TW 作為目標語時不存在；17b（字串拼接、占位符語序）屬原文與程式的 i18n 檢查，不是 zh-TW 文字規則 |
| 其餘 11 條 | unchanged | 判準與英文文法、標點字形無關，只需重寫範例；若規則要設字數門檻，必須改用中文字數 |

## 6. 判讀規則的套用

- **R1 觸發**：#15 是 CONTESTED，所以「17 條原則各有 ≥ 3 個獨立組織支持」要改寫。建議改成：17 條原則經逐條回到原文查核（2026-12-16），16 條的核心主張各有至少 3 個獨立組織明文支持（同集團算一個）；#15 有 4 個組織支持、GNOME 反對，標為 CONTESTED；#14a 與 #16 要換掉或補上出處才達到 3 個；附屬子句 19 項中 10 項有 ≥ 3 個組織、8 項只有 1–2 個、1 項有組織反對。
- dossier 的兩個例子也要改：「只有系統造成的嚴重問題才道歉」把兩種門檻合成一種，應寫成「不是每個錯誤都道歉，只在嚴重或系統造成時道歉」；「按鈕用具體動詞，不用 OK」的後半只有 2 個引用組織，而且有組織允許純資訊提示用 OK，應寫成「按鈕用具體動詞；OK 只留給純資訊的提示」。
- **R2 沒有觸發**：E1 引用的 13 條原則，核心主張沒有 FEWER。依同樣的精神，FEWER 的附屬子句（例如「維護術語表」「Undo 優先」「輸入名稱」「不要偽裝成一般錯誤」「欄名簡短」「不要跨控制項拼句」）不要在規則文件寫成國際共識。
- **R3 沒有觸發**：E1 沒有引用 #15。附屬子句 6-flow 是 CONTESTED，但 E1 目前沒有在一般情境擋「繼續」「開始使用」的規則（CONF-005 只在破壞性、不可逆或高風險情境檢查；MKT-002 檢查的是行銷式號召）。日後若新增這類規則，要做成 profile 可關閉，並列出 Apple 與 GOV.UK。
- **R4 沒有觸發**：失敗率區間上界 6.94% < 10%。但 PARTIAL 有 6 筆、locator 缺陷有 4 筆，非 SUPPORTS 比例的上界是 17.62%，所以仍建議日後的標準與規則文件只引用判為 SUPPORTS 的出處。這是建議，不是 R4 的結果。
- **R5**：#17 是 n/a，不得當作 zh-TW 檢查規則的依據。E1 沒有引用它。
- **R6 沒有觸發**：17 條都有 adaptable 來源。但改寫時只能取材自 adaptable 的那些文件（5.2 最後一欄），其餘只能引用原則與短語。

## 7. 對 E1 規則與 profile 的影響

- **E1 規則集確認。** 13 條被引用的原則核心都 VERIFIED，不需要降級、改成 profile 或移除任何規則。要改的只有依據欄與說明的措辭：
  - 移除 PARTIAL 的組織：#10 的 Apple、ByteDance Semi；#11 的 Vercel；#12 的 Red Hat。
  - 修正 locator：#2、#5、#14。
  - #14a 補上 W3C 成功準則 1.3.3 與 Microsoft 的無障礙寫作頁。
  - PERM-001、PERM-002 依據的 #12 只剛好 3 個組織；「不要偽裝成一般錯誤」只有 GOV.UK 明文。
  - 「驗證錯誤不道歉」只有 GOV.UK 明文，另 2 個是推導。
  - TERM-001：「維護術語表」不要寫成國際共識。
- **CONF-005 與 Win32 的例外衝突。** Win32 指南允許在具體標籤不可行時，確認框用 Yes／No 按鈕。CONF-005 擋「是」時，規則文件要記下這個例外。
- **EMO-005 要保留真正里程碑的祝賀。** Google（Material 3）允許祝賀時用驚嘆號，Atlassian 允許慶祝成功。
- **稱謂不設預設值。** #15 CONTESTED，加上 zh-TW 本來就要在「你」「您」與省略之間選擇，支持 PROF-001 把稱謂做成 profile、不設預設值並保留「省略」選項。預設 profile 是擁有者決策：2026-12-17 擁有者選了具名預設 `formal`（稱謂用「您」），「你」與省略仍以 profile 提供（見 [decisions-needed.md](../../planning/decisions-needed.md) D2）。
- **#17 不能當 zh-TW 規則的依據。** 17b（字串拼接、占位符語序）適合放在另一類「原文與程式的 i18n 檢查」，但它也只有 Microsoft 與 GNOME 兩個組織。

## 8. 授權註記（給 ADR 的來源清單）

- **Microsoft Style Guide**：GitHub 上的 CC BY 4.0 版已封存（最後推送 2024-11-13）；線上版改由 Microsoft Learn 發布，使用條款只准個人、非商業使用，不得修改。兩版內容已經分歧：封存快照有一句與 #4 方向相反的建議，線上版已刪除。可以改寫的只有快照，改寫前要逐段對照線上版，避免帶進已撤回的指引。
- **Win32 UX guidelines**：CC BY 4.0，可改寫；內容多為舊版 Windows 桌面情境。
- **Carbon**：封存 repo 為 Apache-2.0，可改寫；線上網站只能引用。
- **Mailchimp**：CC BY-NC 4.0，依本實驗的分類屬 citation-only。
- **Polaris**：MIT 文字加上只限與 Shopify 整合用途的條款，Formosa 無法符合，屬 citation-only。
- **Atlassian**：ADS 授權（2025-03-13）禁止修改、翻譯與散布，屬 citation-only。
- **W3C WCAG 2.2**：W3C Document License 允許照原樣複製；衍生作品只限軟體與其文件。Formosa 的標準若屬技術規格，就只能引用。
- **Canada.ca**：條款頁抓不到，授權 unknown。REPORTED：只允許非商業重製。若屬實即為 citation-only。
- **GNOME HIG**：頁面沒有授權聲明，原始碼 repo 打不開，授權 unknown。
- **OWASP Authorization Cheat Sheet**：CC BY-SA 4.0（adaptable-copyleft），只用作 #12 的範圍註記。
- **Canva**：所有權利保留，只用作 #4 的例外註記。
- 可改寫的文字集中在 GOV.UK、Win32、Carbon 封存 repo、GitLab Pajamas、Twilio Paste、Ant Design、ByteDance Semi、Vercel 與 Microsoft 封存快照。授權的整體處理見 [授權分析](../licensing.md)。

## 9. 限制

- **單一代理判讀**，沒有第二位評分者。最接近邊界的有四筆（Google #4 的範圍是通知而不限錯誤訊息；Atlassian #13 主要依訊息類型選元件；Apple #11 只說可復原的動作不要跳提示；Ant Design #15 並用「你」「我」）。若這四筆都改成 PARTIAL，#4 會掉到 FEWER（「另見」的 Intuit 可補回），其餘三條仍 ≥ 3。
- **獨立性只處理了所有權**，沒有處理思想來源。#14 的支持者多半源自 WCAG；GOV.UK 與 Canada.ca 都屬政府白話寫作傳統。
- **反對證據的搜尋有限**：WebSearch 只做了 3 次，只查英文與中文來源。「沒找到反對」不等於沒有反對。
- **有 4 個組織不是直接讀 HTML**，而是讀資料端點（Apple、Google、Stripe、Cloudscape）。Material 3 的分頁網址是由路由表推得，內容本身已由 JSON 確認。
- **SAP 用的是 round 2 留下的同日擷取檔**。拿掉這筆，失敗率是 0/77。
- **很多頁面沒有可讀的修改日期**；repo 來源以檔案最後一次 commit 的日期代替。
- **可轉移性是推論**，沒有用臺灣語料驗證。#3 的「不好意思」、#4 的語氣詞與波浪號都需要語料才能定門檻。
- **信賴區間**把 78 筆當成樣本；就 dossier 本身而言是普查。

## 10. 重現

- **腳本**（工作筆記 `gaps/g16-principles/scripts/`，未公開）：`fetch.sh`、`gh_get.sh`、`gl_get.sh`（抓取）；`h2t.py`、`docc2t.py`、`m3json2t.py`（轉文字）；`ledger.py`（逐字核對短語與 locator）。全部只用標準函式庫，以 `python3 -I` 執行。重現核對：`python3 -I gaps/g16-principles/scripts/ledger.py`。
- **機器可讀輸出**：`gaps/g16-principles.json`（135 列證據、63 個來源、17 條原則的標籤、附屬子句、可轉移性、授權與 E1 影響；每個比例都附分母與 95% 區間）。
- **釘選的 repo 來源**（2026-12-16 讀取預設分支 HEAD）：

| repo | commit | 狀態 | 授權（依本實驗確認） |
|---|---|---|---|
| alphagov/govuk-design-system | `0b37362dfa172a7b010b364c9f2c1ff613f989ba` | 使用中 | MIT（網站內容 OGL v3.0） |
| MicrosoftDocs/microsoft-style-guide | `c6945c32294e845a84b192a094fb1b7c2c452a6a` | 已封存（最後推送 2024-11-13） | CC BY 4.0 |
| MicrosoftDocs/win32 | `bc82a65f74ef2c4f2f44a3d7db5f7cfebfdc3583` | 使用中 | CC BY 4.0 |
| vercel-labs/web-interface-guidelines | `434b7f91364665f2f733b310ec54809bf8f37937` | 使用中 | MIT |
| ant-design/ant-design | `a86ff32721e55be887963433224368abf4d11664` | 使用中 | MIT |
| mailchimp/content-style-guide | `c369d8287c21446e86c35dddac6fbd4fdb97b863` | 最後推送 2022-05-04 | CC BY-NC 4.0 |
| Shopify/polaris-react-archive | `3f7954ae42fabf26d63cee68c23ceebfd7ef0972` | 已封存 | MIT 文字加上限 Shopify 用途條款 |
| carbon-design-system/carbon-website | `5e9cd1da43c32d3d3b991dc947b427f674da61a8` | 已封存 | Apache-2.0 |
| twilio-labs/paste | `080ab853ecbe94008f8337c68d917d4e1f637d85` | 使用中 | MIT |
| patternfly/patternfly-org | `b4be610ba336d336a2e502740b95e46cdcdf7935` | 使用中 | MIT |
| DouyinFE/semi-design | `7db305200a2b0fd2b20f0559819f2fa55631e2ba` | 使用中 | MIT |
| design.gitlab.com（GitLab Pajamas） | `67e43cbd6de3087521a25c56b93280ca1b1b5f84` | 使用中 | MIT |

- **dossier 原本沒有、這次新用到的主要來源**：

| 來源 | URL | 授權類別 | 用途 |
|---|---|---|---|
| W3C WCAG 2.2，成功準則 1.3.3 | <https://www.w3.org/TR/WCAG22/#sensory-characteristics> | citation-only | #14a 補位 |
| Microsoft Style Guide〈Writing for all abilities〉 | <https://learn.microsoft.com/en-us/style-guide/accessibility/writing-all-abilities> | citation-only | #14a 補位 |
| GNOME HIG〈Writing Style〉 | <https://developer.gnome.org/hig/guidelines/writing-style.html#general-style> | unknown | #15 的反對證據 |
| GOV.UK Design System 問題頁 | <https://design-system.service.gov.uk/patterns/question-pages/> | adaptable（repo MIT） | 附屬子句 6-flow 的反對證據 |
| Canva Apps 錯誤訊息指南 | <https://www.canva.dev/docs/apps/design-guidelines/errors/> | citation-only | #4 的例外 |
| OWASP Authorization Cheat Sheet | <https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html> | adaptable-copyleft | #12 的範圍註記 |

- **為什麼資料不公開。** 證據 JSON 每列附一段原文短語，135 列合起來已不是「少量引用」，而且其中多數來源是 citation-only 或授權不明。所以本文不公開短語，只公開判定、計數、授權類別與來源。公開 JSON 前，要先移除短語欄或逐列審查。

## 11. 相關文件

- [實驗紀錄索引](README.md)
- [E1：UI 角色規則](e1-ui-role-rules.md)（規則依據欄的更正）
- [授權分析](../licensing.md)、[來源清單](../sources.md)
- [架構決策紀錄](../../adr/README.md)（授權與預設 profile）
- [待決事項](../../planning/decisions-needed.md)
