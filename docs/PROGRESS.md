# 專案進度

- 最後更新：2026-12-27
- 目前狀態：Phase 2 進行中，閘門還沒過。Phase 1 的 5/5 項閘門條件已達成（[路線圖](planning/roadmap.md)第 4 節）。2026-12-26 先做了 Phase 3 的一部分：[檢查器預覽版](planning/engine-preview.md)，執行首批 8 條規則，2026-12-26 加上語氣規則 5 條與中國用語 1 條，可從 git 安裝，未發布。這不是 MVP：mvp.md 第 5 節的驗收條件只有一部分做到（該文件第 5 節）。
- 下一步：請擁有者決定 O1、O2 與其他提案，見[待決事項](planning/decisions-needed.md)第 13 節。Phase 2 第 1 步已合併（Schema 0.2.0，[ADR 0013](adr/0013-first-check-only-and-rule-suppression.md)）。第 2 步：[首批規則](planning/phase2-first-rules.md) 8 條（`FUX-CHAR-001`–`003`、`FUX-LEX-001`、`FUX-PROF-001`–`004`），擁有者已審閱；8 個產品角色待補，formal 五個開關仍 pending（該文件第 6 節）。第 3 步前半：[字元層字集](planning/charsets-unihan.md)由 Unihan 18.0.0 產生（R1 1,903、S2′ 281、R3 1,002 字加 2 個部首區塊），5 個問題擁有者已決定，都照建議（該文件第 6 節）。下一步是第 3 步後半：用預覽版的引擎在 P5 上量字元層誤報，再做詞彙層資料，另開 PR。預覽版的 3 個技術選擇，擁有者 2026-12-26 照建議決定（[engine-preview.md](planning/engine-preview.md) 第 8 節）。同日擁有者選了語氣規則當下一步：[語氣規則第一批](planning/tone-rules.md) 4 條（行銷腔 2 條、道歉 2 條，info），擁有者同日同意合併，7 題都照建議（該文件第 7 節）。接著選了中國用語：[中國用語第一批](planning/china-terms.md) `FUX-LEX-002`，49 個用正體字寫出的中國大陸用語，info，附臺灣詞界保護；擁有者同日同意合併，7 題都照建議（該文件第 7 節）。再來是[語氣規則第二批](planning/tone-rules.md)（該文件第 8 節）：擴充 `FUX-MKT-001`、`002`，新增 `FUX-MKT-003`（空泛的商業術語，例如「賦能」「一站式解決方案」），info；擁有者同日同意，5 題都照建議（第 8.6 節）。之後擁有者選了拿其他專案量誤報：[開源語料量測](research/experiments/oss-fp-measurement.md)在重建的 P5 與 5 個開源專案上跑 14 條規則，字元層 0 誤報；5 個問題待擁有者決定（該文件第 7 節）。

> 引用說明：文中的 `verify/…`、`experiments/…`、`gaps/…`、`dossiers/…`、`spikes/…`，以及專案需求文件 REQUIREMENTS，都是 Phase 0 工作筆記（未公開），不在本 repo。REQUIREMENTS 各節的摘要見 [requirements-summary.md](planning/requirements-summary.md)。方括號內是 95% 信賴區間。

## 1. 現況

Phase 0 做了三輪研究，再做一次綜合，把結論寫進本 repo 的 `docs/`：研究報告、來源清單、比較矩陣、授權分析、缺口分析、風險清單、假設清單、12 份 ADR、MVP 提案與分階段計畫。這些文件在 commit a624fa3 推送到 origin 的 `phase-0-research` 分支。

2026-12-17，擁有者在 Phase 0 追蹤項目上回覆了幾項決定（見 1.1）。12 份 ADR 都改為 Accepted。依 D1 新增了 [`LICENSES/`](../LICENSES/) 與 [`REUSE.toml`](../REUSE.toml)。

擁有者在同日同意開始 Phase 1。內部評估計畫先凍結，再做 E1、CF1 與 G12／V11。原型、題目、標籤、掃描器與計分輸出都留在未公開的工作筆記。

所有量測的標籤都來自同一個模型家族（Claude，加上由 Claude 審核的 codex 字句），沒有臺灣母語人士參與。κ 是同家族的重測一致度，不是不同標註者之間的一致度。D3 選了不出預算，所以這些數字只當內部參考，不是產品品質宣稱。下面的數字都要這樣讀。

### 1.1 擁有者的決定（2026-12-17）

| 編號 | 決定 | 對工作的影響 |
|---|---|---|
| D1 授權 | 方案 C：程式碼與 JSON Schema 檔採 MIT。文件、書面規範、規則與用語資料 CC BY 4.0；100% 原創的評估語料 CC0 1.0；第三方資料保留原授權；用 REUSE 3.3 管理 | `docs/`、`README.md`、`AGENTS.md` 標為 CC BY 4.0。新路徑在加入時才寫進 `REUSE.toml`。`LICENSES/` 只放有檔案使用的授權全文，目前有 CC BY 4.0 與 MIT |
| D2 預設 profile | ADR 0010 方案 B，預設「正式」（`formal`）：稱謂用「您」、祈使句前多半加「請」、UI 冒號用全形 | 不稱它為臺灣標準；專案可以換 profile。另外五個開關的預設值在 Phase 2 附證據提出 |
| D3 母語標註 | (c) 不出預算 | 不做公開的品質宣稱；數字只當內部參考；Phase 1 的評估計畫改成內部開發集的計畫；母語 benchmark 沒有排程 |
| D4 外部 LLM 實驗 | (c) 先不做 | G4、G6、G7 不做；路線中沒有語意層；skill 與 AGENTS.md 只當建議；不為了實驗把專案內容送到其他模型服務或付費 API（擁有者指派、在 repo 裡工作的開發 agent 不算在內） |
| D6 實作語言 | 照協調者建議 | 規則資料與 JSON Schema 是契約；MVP 參考引擎只用 Python 標準函式庫；Phase 3 之後依閘門決定是否加編譯核心 |
| O3 推送允許清單 | Phase 0 依實際做法定案 | commit a624fa3 只放了 36 個檔案；第 5 節列的內容留在工作筆記 |
| O4 ADR 的接受 | 12 份 ADR 都 Accepted | 之後要改，依 [ADR 索引](adr/README.md) 寫新的 ADR 取代舊的 |

#### 1.1.1 Phase 1 結果與限制（2026-12-17）

- [E1 第 11 節](research/experiments/e1-ui-role-rules.md)依 `formal` 重算，判定仍是 PARTIAL（不穩），與 UIMC 的比較仍不確定。兩次標註都讀回自己的輸出，觸發作廢規則。擁有者[事後決定保留兩份標籤](planning/internal-eval-plan-freeze.md)，結果只供內部參考。
- [CF1](research/experiments/cf1-context-facts-trial.md) 的 5 個 repo 有 2 個同屬 Vue 層。依預先登錄保留兩者。O2 涉及的三種事實都須人工宣告，建議缺資訊規則延後。試行完成後依 ADR 0006 重新檢討，仍應由人宣告事實，無須改 ADR。有一份掃描輸出的 `operations` 是空物件，未通過 schema，留待 Phase 3 決定輸出方式。
- [G12 第 11 節](research/experiments/g12-extraction-census.md)依擁有者決定做 G12 與 V11 同模型盲重標。EXCL 的非 UI 比例不穩，讀 ADR 0007 的排除路徑與 T3 子類型證據時要對照重標結果。仍維持 T3 只回報、資料檔預設關閉，seed 與 migration 不靜默排除。
- 三項量測各自記錄曝光情形，整合時才彙整為未公開工作筆記 `exposure.md`。往後的 prereg 應引用量測前的全專案紀錄與雜湊。部分盲標指示全文未留存，無法事後補驗。
- [Schema v0](planning/schemas-v0.md) 涵蓋報告、規則、profile 與情境事實。`formal` 有 3/8 個開關已定，另 5 個待 Phase 2。編譯核心門檻與治理清單已提案。

### 1.2 還沒決定的事

| 編號 | 內容 | 最晚何時 |
|---|---|---|
| D5 | codex 字句的 176＋4 題能否入庫。D3 之後優先順序降低 | 想公開 E1 題目之前 |
| D7 | 商標檢查 | Phase 6 發布套件之前 |
| D8 | 對外聯絡，每一次都先經擁有者同意 | 不急 |
| D9 | 是否保留內部 copyleft 影子語料 | Phase 5 之前 |
| O1 | 樂詞網臺灣欄能否當「可接受用法」的權威（分層與 zhtw-mcp 轉接器已隨 ADR 0005 接受） | Phase 1 |
| O2 | 缺資訊規則是否進 MVP（看 Phase 1 的情境事實試行）；CI 原生格式放在 MVP 還是 Phase 4 | Phase 1 |

已決定的項目中，還有幾個細節沒定：

- D1：規則 ID 清單、匯出檔及規範與語料共用的例句，等各類檔案首次加入時再定授權，記在 ADR 0012。貢獻者條款建議採 DCO 1.1 加 CC0 原創聲明，待確認。
- D2：「！」、「之」、確認框標題用問句、中英之間空格、「繼續／開始使用」這五個開關的預設值，Phase 2 提出。
- D6：第一個發布通路、發布原則與套件名稱仍是提案，跟 D7 一起決定；編譯核心閘門的具體數字在 Phase 1 由擁有者確認（ADR 0004）。
- O3：是否建立線上測試 repo，要在 Phase 4 的 CI 格式實測之前決定。

細節見 [decisions-needed.md](planning/decisions-needed.md)。

## 2. Phase 0 做了什麼

### 2.1 第 1 輪：9 個研究主題

- 主題：臺灣繁中風格、術語資料、中文 linter 與直接競品、lint 引擎、擷取與修正、agent 與 CI 整合、國際內容設計原則、在地格式與排版與無障礙、NLP 情境與評估。
- 每個主題一份 dossier，9 份來源 JSON 共 469 筆。來源中的證據共 1,315 條：VERIFIED 1,216、REPORTED 60、UNKNOWN 39（`verify/critic.md` §2.1）。
- round 1 的許多數字後來被第 2、3 輪更正。引用時一律用最新一輪的數字（`verify/critic.md` G8）。

### 2.2 第 2 輪：查核與實驗

- 5 份對抗式查核：授權、競品與用語、引擎與擷取、整合與評估、風格與在地內容（`verify/`）。
- E1：UI 角色規則原型 S1（39 條規則，只用 Python 標準函式庫）、360 題合成 held-out、評估。判定 PARTIAL。
- E2：用語後端比較。zhtw-mcp 不可當預設後端。
- critic：完整性批判。列出缺口 G1–G20 與只有擁有者能決定的 12 件事；補做 UIMC 與 S1 的比較（Q1）、F-min 在 held-out 上的表現（Q2）。

### 2.3 第 3 輪：補缺口

- G5／G17：中間層用語詞表的設計與量測。
- G11：TMS／CAT 的 QA、擴充市集、PyPI、Chrome 商店與 UIMC。
- G12／G18：33 個臺灣 repo 的擷取普查與效能。
- G16：17 條內容設計原則逐條回到原文查核。

### 2.4 綜合

把三輪結果整理成 repo 內的文件，清單見第 7 節。各輪說法不同時，依「第 3 輪 > 第 2 輪 > 第 1 輪」取最新的量測。

## 3. 主要結論

詳見 [Phase 0 研究報告](research/phase-0-report.md)。以下只列會影響下一步的幾點。這些數字是單一模型家族標籤下的內部研究量測，不是產品品質宣稱（D3）。

1. **定位**：離線、確定性、開放授權的 zh-TW 產品介面文字品質層。不能宣稱「第一個」：KoukeNeko/ui-microcopy（UIMC）在 2026-09-30 建立，已經做依角色的檢查，但沒有授權檔。13 個 TMS／CAT 中，內建 zh-TW 專屬檢查的 0/13 [0.000, 0.247]，依角色檢查的 0/13；有 AI QA 一手文件的 4/13 = 0.308 [0.091, 0.614]，要連網、要付費，結果不具確定性（Weblate 可接本機模型）（`gaps/g11-competitors.md`）。
2. **規則原型（E1）**：非詞彙缺陷召回 68/141 = 0.482 [0.397, 0.568]，clean 誤報 3/160 = 0.019 [0.004, 0.054]，判定 PARTIAL（不穩、受標籤影響）。語氣類召回 58/88 = 0.659 [0.550, 0.757]；情緒、公文腔、行銷規則標記的 53 則全是缺陷。需要情境事實的只抓到 10/53。需要理解意思的占 12/141，但 19 則錯誤宣稱能力中有 9 則屬於這類（`experiments/e1-eval.md`）。
3. **與 UIMC 比較**：召回 66/141 對 68/141，差異不顯著（McNemar p = 0.89；預先登錄判讀：不確定）；clean 命中 42/160 對 3/160。但 UIMC 在 clean 上 error 級的 17 題中有 16 題是確認框問句標題，屬於慣例之爭。這個開關的預設值要到 Phase 2 才提出（D2），所以差距怎麼解讀仍未定（`verify/critic.md` Q1）。
4. **用語層**：zhtw-mcp 在乾淨層的旗標中誤報占 83/100 = 83.0% [74.2, 89.8]，不能當預設後端（`experiments/e2-lexical.md`）。error 只放字元層：F-min R1 1,903 字、S2′ 281 字、R3；R1 與 S2′ 在可散布語料 P5（55,868 個字串）上 0 誤報，25 次命中全是真漏字（R1 2、S2′ 23）；R3 沒有在 P5 上執行，在 E2 的 16 個專案語料中 0 次命中，所以它的 0 誤報沒有資訊量。詞彙層只出 warning／info：G5 詞表 195 詞中沒有一個達到 ≥ 299 個正確用法機會且 0 誤報（`gaps/g5-lexical-middle.md`）。
5. **擷取**：33 個 repo 中，有 ≥ 20 個 zh-TW 值的語系檔的 13/33 = 39.4% [22.9, 57.9]，有 ≥ 20 個硬編碼候選字串的 30/33 = 90.9% [75.7, 98.1]；只做語系檔只能涵蓋 5/33 = 15.2% [5.1, 31.9]。所以 MVP 也要有只回報的通用字面值啟發式。PO、ARB、XLIFF、`.properties`、TOML 都是 0/33。效能在 ≤ 26.3 MB 的 repo 上不需要增量模式（`gaps/g12-census.md`）。
6. **引擎**：自己做小核心，規則資料加 JSON Schema 是單一事實來源；不以 Vale 或 textlint 為必要相依套件（`verify/engines-extraction.md`）。擁有者決定 MVP 參考引擎只用 Python 標準函式庫（D6，ADR 0004）。
7. **整合**：先做 CLI 加 JSON 報告，再做 15 行以內的 AGENTS.md 片段、CI 格式、skill；MCP 延後。CI 是關卡，agent 整合只是建議（`verify/integration-evaluation.md`）。外部 LLM 實驗不做（D4），所以 skill 與 AGENTS.md 片段對生成品質的效果沒有證據。
8. **授權**：擁有者選了方案 C（D1）：程式碼與 JSON Schema 檔採 MIT。文件、書面規範、規則與用語資料 CC BY 4.0；100% 原創的語料 CC0 1.0。用 REUSE 3.3 管理。Phase 0 量誤報用的乾淨層 92.9% 是 copyleft 或自訂授權，不能公開（`verify/licences.md`）。
9. **原則**：17 條內容設計原則中 16 條 VERIFIED；#15「以第二人稱稱呼使用者」CONTESTED（`gaps/g16-principles.md`）。有爭議的慣例做成 profile 開關。擁有者選的預設 profile 是「正式」（D2），專案可以換。
10. **名稱**：2026-12-16 查核時，完全同名的套件、帳號與網域都未被使用，發布前要重查；相近名稱很擠；商標狀態 UNKNOWN（`verify/licences.md` C14）。

## 4. critic 缺口的處理狀態

| 缺口 | 內容 | 狀態 | 去向 |
|---|---|---|---|
| G1 | 沒有母語標註 | 暫不處理：D3 選了不出預算；有預算時重新開啟 | D3 |
| G2 | 預設風格 profile 未定 | 部分處理：D2 選了預設「正式」（稱謂、「請」、冒號）；另外五個開關的預設值在 Phase 2 提出 | D2、Phase 2 |
| G3 | 情境事實沒有來源 | CF1 已查核，建議延後缺資訊規則 | O2 |
| G4 | 真實 AI 產出的缺陷分布 | 暫不處理：D4 選了先不做 | D4 |
| G5 | 中間層用語詞表 | 第 3 輪已量測：詞彙層不能出 error | ADR 0005 |
| G6 | 生成前指引的效果 | 暫不處理：D4 選了先不做；skill 與 AGENTS.md 只當建議 | D4 |
| G7 | 語意（LLM）層 | 暫不處理：D4 選了先不做；路線中沒有語意層 | D4 |
| G8 | 第 2 輪更正沒有回寫 | 部分處理：綜合文件改用最新數字，合併來源清單見 [sources.md](research/sources.md)；工作筆記中的 dossier 沒有改 | — |
| G9 | Phase 0 交付物沒有整併 | 本次綜合處理 | 本 repo 的 `docs/` |
| G10 | 評估語料的授權與純度 | 部分處理：G5 組了寬鬆授權的 P5；D1 定了語料授權（100% 原創才用 CC0）；母語抽查沒有預算（D3）；codex 題目待決定 | D5、Phase 2 |
| G11 | 競品類別沒有查 | 第 3 輪已處理 | ADR 0001 |
| G12 | 擷取的證據樣本太小 | 既有樣本已做同模型盲重標，仍缺獨立標註 | [G12 第 11 節](research/experiments/g12-extraction-census.md) |
| G13 | 兩個 key 角色數字的意義不同 | 本次文件寫明 | [假設清單](research/assumptions.md) A19、A20 |
| G14 | 自動修正的品質沒有評估 | 未處理；MVP 只做有限的修正 | ADR 0008 |
| G15 | 採用需求只有 star | 未處理 | 擁有者安排訪談或問卷 |
| G16 | 原則沒有全部查核 | 第 3 輪已處理 | — |
| G17 | F-min 的召回 | 第 3 輪部分處理：S2′ 已量，0 誤報；A 類詞 ≥ 299 個機會仍未蒐集 | Phase 2 |
| G18 | 大型 repo 效能 | 第 3 輪已處理，只到 26.3 MB | Phase 5 |
| G19 | 其他 profile 與格式 | 未處理 | Phase 1、2 |
| G20 | 方法上的瑕疵 | 暫不處理：補法要母語標註與新的 held-out，D3 選了不出預算 | D3 |

## 5. 沒有放進 repo 的東西

這些留在 Phase 0 工作筆記，原因寫在括號裡。Phase 0 的推送（commit a624fa3）照這個原則只放了 36 個檔案，O3 的推送允許清單就以這個做法定案：

- 第三方 clone、下載的網頁與檔案（第三方內容）。
- 量測語料與含語料字串的標註檔（多為 copyleft 或自訂授權）。
- E1 的 360 題 held-out（180 題 codex 字句的條款 UNKNOWN，見 D5；Claude 撰寫的 180 題要不要公開沒有決定）。
- G5 的 195 筆中間層詞表（發布規則：只描述設計與量測）。
- UIMC 的程式複本（沒有授權）。
- G12 個人專案代號（P01–P22）與實際 repo 的對照（個人專案不在 repo 中列名）。
- 原型 S1、各實驗的腳本與輸出、各輪的結果 JSON、專案需求文件。

實驗的重現方式見 [實驗紀錄](research/experiments/README.md)。

## 6. 下一步

0. 開源語料量測：擁有者 2026-12-27 決定了第 7 節的 5 題，三項修正已做（[oss-fp-measurement.md](research/experiments/oss-fp-measurement.md) 第 9 節）。還沒做：`logger.info` 這類其他紀錄工具的判斷；JSON 報告加略過數目要改報告 Schema；「字符」作 character 的用法要等英文原文的詞義規則。
1. 順序調整（2026-12-26）：路線圖要 Phase 2 閘門過了才進 Phase 3。字元層在 P5 上的誤報量測需要能執行規則的引擎，首批規則的範例也還沒被引擎跑過，所以先做了[檢查器預覽版](planning/engine-preview.md)。P5 量測已做（見第 0 項）；接下來是詞彙層擴充，另開 PR。Phase 2 與 MVP 都還沒完成：Phase 2 閘門還要每條規則都有測試與證據欄位，error 規則要有機會數。
2. 請擁有者決定 O1、O2、編譯核心門檻與 G15，並依[待決事項](planning/decisions-needed.md)第 13 節安排治理與 Schema 問題。Phase 2 寫規則前先處理規則 ID 與證據欄位。
3. Phase 2 依證據提出其餘五個開關的預設值，再另寫 prereg 重算。新的盲標要把工作目錄與凍結輸出分開。
4. 跨模型重標須經擁有者核准計畫修訂並另寫 prereg。本次未做。母語標註與外部 LLM 實驗仍未排期。

## 7. 文件地圖

| 文件 | 內容 |
|---|---|
| [README.md](../README.md) | 專案簡介與文件入口 |
| [AGENTS.md](../AGENTS.md) | 給 agent 的工作規則 |
| [LICENSE](../LICENSE)、[LICENSES/](../LICENSES/)、[REUSE.toml](../REUSE.toml) | 授權全文與各路徑的授權標示 |
| [docs/research/README.md](research/README.md) | 研究文件索引 |
| [docs/research/phase-0-report.md](research/phase-0-report.md) | Phase 0 研究報告 |
| [docs/research/gap-analysis.md](research/gap-analysis.md) | 功能缺口分析 |
| [docs/research/sources.md](research/sources.md)、[sources.json](research/sources.json) | 來源清單 |
| [docs/research/comparison-matrix.md](research/comparison-matrix.md) | 比較矩陣 |
| [docs/research/licensing.md](research/licensing.md) | 授權分析 |
| [docs/research/risks.md](research/risks.md) | 風險清單 |
| [docs/research/assumptions.md](research/assumptions.md) | 假設清單 |
| [docs/research/experiments/README.md](research/experiments/README.md) | 各實驗的紀錄 |
| [docs/adr/README.md](adr/README.md) | ADR 索引（12 份都已 Accepted） |
| [docs/planning/mvp.md](planning/mvp.md) | MVP 範圍、驗收條件、資料模型草圖 |
| [docs/planning/roadmap.md](planning/roadmap.md) | Phase 1–6 與閘門 |
| [docs/planning/decisions-needed.md](planning/decisions-needed.md) | 擁有者的決定與待決事項 |
| [內部評估計畫](planning/internal-eval-plan.md)、[凍結紀錄](planning/internal-eval-plan-freeze.md) | 計畫版本、雜湊與偏離補記 |
| [Schema v0](planning/schemas-v0.md)、[schemas/](../schemas/)、[預設 profile](../data/profiles/formal.json)、[驗證工具](../tools/validate_schemas.py) | 資料格式、範例與檢查方式 |
| [首批規則](planning/phase2-first-rules.md)、[規則資料](../data/rules/first-batch.json) | Phase 2 第 2 步：8 條正式 ID 規則、角色詞彙、待決開關的雙方出處 |
| [字元層字集](planning/charsets-unihan.md)、[data/charsets/](../data/charsets/)、[產生工具](../tools/build_charsets.py)、[NOTICE](../NOTICE) | Phase 2 第 3 步前半：Unihan 版本、雜湊、定義、排除與重現方式 |
| [檢查器預覽版](planning/engine-preview.md)、[src/formosa_ux/](../src/formosa_ux/)、[tests/](../tests/)、[pyproject.toml](../pyproject.toml)、[CI](../.github/workflows/ci.yml) | Phase 3 提前的一部分：14 條規則的引擎、CLI、安裝方式、驗證與限制 |
| [語氣規則](planning/tone-rules.md) | 行銷腔與不必要的道歉 5 條：來源與本專案自己的判斷、`pattern` 參數、之後再做的項目、擁有者的決定；第二批（第 8 節）的空泛商業術語、刻意不收的詞與待決問題 |
| [開源語料量測](research/experiments/oss-fp-measurement.md) | 14 條規則在重建的 P5 與 5 個開源專案上的誤報：語料與 commit、抽樣與分隔、每條規則的 TP／FP／UN、修正前後、限制與待決問題 |
| [中國用語第一批](planning/china-terms.md) | 用正體字寫出的中國大陸用語 49 個：詞表與詞界保護、刻意不收的詞與原因、`marketing_copy` 與 `legal_text` 兩個角色、待決問題 |
| [編譯核心閘門](planning/compiled-core-gate.md)、[治理清單](planning/governance.md) | 待確認的門檻、文件與貢獻流程 |
| [docs/planning/requirements-summary.md](planning/requirements-summary.md) | 專案需求文件各節的摘要與對應文件 |

## 8. 怎麼接手

給下一個 agent 或開發者：

1. 先讀 [AGENTS.md](../AGENTS.md)，再讀本文件。
2. 看 [ADR 索引](adr/README.md)。12 份 ADR 都在 2026-12-17 改為 Accepted。要改變決策，寫新的 ADR 取代舊的，不直接改已接受的決策內容。
3. 對照 [decisions-needed.md](planning/decisions-needed.md)。被未決事項擋住的工作不要先做。
4. 開始前列出可能影響的模組與文件，寫下可驗證的完成條件，選最小的做法。
5. 需要 Phase 0 或 Phase 1 的原始資料時，向擁有者索取；引用時寫檔名，不寫本機路徑。
6. 新增的檔案不在 [`REUSE.toml`](../REUSE.toml) 已列的路徑內時，在同一個變更裡標示授權：寫進 `REUSE.toml`，或加檔頭的 SPDX 標籤（D1、ADR 0012）。用到 `LICENSES/` 裡還沒有的授權時，一起放入該授權全文。
7. 做完後：跑相關測試（有程式之後）；檢查規則與架構是否一致、有沒有過度設計、有沒有授權或安全問題；更新本文件的「最後更新」「目前狀態」「下一步」與第 9 節，並更新 roadmap；需要改變決策時寫新的 ADR；寫清楚已完成、未完成、已知限制、技術債與下一步。

## 9. 變更紀錄

- 2026-12-16：建立本文件，記錄 Phase 0 的綜合結果。
- 2026-12-17：依 Phase 0 文件審查修正數字、區間、用詞與交叉引用；新增 [requirements-summary.md](planning/requirements-summary.md)。證據日期仍是 2026-12-16。
- 2026-12-17：記錄擁有者的決定（D1、D2、D3、D4、D6、O4，以及 O3 的 Phase 0 部分）。12 份 ADR 改為 Accepted；新增 `LICENSES/` 與 `REUSE.toml`；README、AGENTS.md、規劃文件（含 [decisions-needed.md](planning/decisions-needed.md)）與研究文件跟著更新。
- 2026-12-17：整合 Phase 1。核對凍結計畫與 CF1，記錄 E1 的事後例外及 G12 重標的限制，更新閘門、待決事項與文件地圖。
- 2026-12-17：擁有者確認 JSON Schema 檔採 MIT。已補記 [ADR 0012](adr/0012-licensing.md)，更新授權對照與待決事項。Schema 範例與 profile 資料仍採 CC BY 4.0。
- 2026-12-17：Phase 2 第 1 步。四個 Schema 升為 0.2.0，規則資料加選填的 `first_check_only`；新增 ADR 0013（同日由擁有者改為 Accepted）與原創範例（`FUX-DEMO-*`，含標籤冒號原型）。沒有量測，沒有引擎。
- 2026-12-17：Phase 2 第 2 步。新增 `data/rules/first-batch.json`（`FUX-CHAR-001`–`003`、`FUX-LEX-001`、`FUX-PROF-001`–`004`，每條至少 5 正 5 反：字元層 3 條 error、詞彙層 1 條 warning、profile 層 4 條 warning／info，兩個 first_check_only 組）與[說明](planning/phase2-first-rules.md)；新增 2 個不合格範例。formal 不變。擁有者決定：已指派的規則 ID 永不重用；先核准 10 個產品角色；R1 與 S2′ 同組；`please` 照建議。沒有量測，沒有引擎；`reuse lint` 未執行（環境沒有安裝）。
- 2026-12-17：Phase 2 第 3 步前半。新增 `tools/build_charsets.py` 與 `data/charsets/` 三份字集（Unihan 18.0.0，SHA-256 `4c93ea9c…3d43e`；R1 1,903、S2′ 281、R3 1,002），`LICENSES/Unicode-3.0.txt` 與 `NOTICE`；三條字元層規則改引用字集檔，7 個與字集不符的範例改寫（[說明](planning/charsets-unihan.md)）。重跑結果與 commit 逐位元組相同；`reuse lint` 通過。沒有量測，沒有引擎。
- 2026-12-26：順序調整，先做 Phase 3 的一部分：[檢查器預覽版](planning/engine-preview.md)。新增 `src/formosa_ux/`（Python 標準函式庫，載入首批 8 條規則、字集與 `formal`）、`formosa-ux check` 與 `self-test` 指令、`.formosa-ux.json` 設定檔、行內忽略、`pyproject.toml`（可用 uvx／pipx 從 git 安裝，未發布）、39 個單元測試與 GitHub Actions CI。104/104 個範例符合 `expect`。規則資料沒有改；FUX-CHAR-002 一個範例的說明有誤，列在該文件第 6 節。Phase 2 閘門與 MVP 都還沒完成；P5 量測與詞彙擴充另開 PR。
- 2026-12-26：記錄擁有者對預覽版 3 個技術選擇的決定，都照建議：hatchling 不算 ADR 0004 的其他套件；T3 最高 warning；目錄中不支援的 zh-TW 語系檔讓整次檢查失敗（[engine-preview.md](planning/engine-preview.md) 第 8 節、[待決事項](planning/decisions-needed.md)第 13 節）。
- 2026-12-26：[語氣規則第一批](planning/tone-rules.md)。規則資料升為 0.2.0，加 `FUX-MKT-001`、`FUX-MKT-002`、`FUX-EMO-001`、`FUX-EMO-002`（info，64 個範例）與 first_check_only 組 `FUX-EMO-001 → FUX-EMO-002`；引擎加字面比對的 `pattern` 偵測（不用正規表示式）。168/168 個範例符合；單元測試 45 個。沒有量測；在擁有者的兩個未公開專案上試跑過，結果只回報給擁有者。
- 2026-12-26：記錄擁有者對語氣規則第一批的決定：同意合併，7 題都照建議（[tone-rules.md](planning/tone-rules.md) 第 7 節、[待決事項](planning/decisions-needed.md)第 13 節）。
- 2026-12-26：[中國用語第一批](planning/china-terms.md)。規則資料升為 0.3.0，加 `FUX-LEX-002`（詞彙層，info，49 個詞、32 個詞界保護詞、30 個範例）；`term` 偵測加 `skip_quoted`。依擁有者的決定補上非產品角色 `marketing_copy`、`legal_text`，宣告後語氣規則不執行（語氣規則加 2 個範例）。200/200 個範例符合；單元測試 49 個。詞表自編，選詞後用 OpenCC TWPhrases 交叉核對，沒有複製；沒有量測；在擁有者的兩個未公開專案上試跑過，結果只回報給擁有者。
- 2026-12-26：記錄擁有者對中國用語第一批的決定：同意合併，7 題都照建議；ADR 0005 第 9 點不套用在這份只提示的小詞表，之後再補量（[china-terms.md](planning/china-terms.md) 第 7 節、[待決事項](planning/decisions-needed.md)第 13 節）。
- 2026-12-26：[語氣規則第二批](planning/tone-rules.md)（第 8 節）。規則資料升為 0.4.0。`FUX-MKT-001` 加 18 個詞（例如「劃時代」「引領未來」「駕馭未來」「您的最佳選擇」），`FUX-MKT-002` 加 6 個（例如「輕鬆駕馭」「一手掌握」），新增 `FUX-MKT-003` 空泛的商業術語 13 個詞（例如「賦能」「一站式解決方案」「無縫整合」），三條都是 info。「一站式服務」「無縫」「解決方案」單獨出現等有事實性用法的詞不收。範例加 89 個，289/289 個符合；單元測試 50 個。詞表自編，沒有量測；在擁有者的兩個未公開專案上試跑過，結果只回報給擁有者。
- 2026-12-26：記錄擁有者對語氣規則第二批的決定：5 題都照建議（[tone-rules.md](planning/tone-rules.md) 第 8.6 節、[待決事項](planning/decisions-needed.md)第 13 節）。
- 2026-12-26：[開源語料量測](research/experiments/oss-fp-measurement.md)。用 G5 的 commit 重建 P5，另加 Saleor、Ghost、Excalidraw、Hoppscotch、Jitsi Meet（都是寬鬆授權），共 59,229 個去重字串，跑 14 條規則，先做 prereg，以種子 20261226 分 dev 與 test。字元層 30 次命中全是真問題，P5 部分 0 誤報（每萬字串單尾上界 0.53）。`FUX-PROF-001` 抽樣 32/80 是誤報，全在 Common Voice 的一般句子；`FUX-LEX-002` 32 筆中 TP 9、FP 1、UN 22。依 dev 修正 1 筆：`FUX-LEX-002` 加詞界保護「公民黑客」，規則資料升為 0.4.1，範例 290 個，單元測試照舊 50 個（擴充 1 個）。修正前後分開報。單一模型家族的單次標註，只當內部參考。在擁有者的一個未公開專案上也跑過，結果只回報給擁有者。
- 2026-12-27：記錄擁有者對開源語料量測 5 題的決定，並修三個問題（[oss-fp-measurement.md](research/experiments/oss-fp-measurement.md) 第 9 節）。(1) T3 不檢查 `console.log`、`console.error` 等呼叫的引數，略過的數目寫在終端機摘要；`alert`、`toast`、`throw new Error` 照常檢查。(2) 規則資料升為 0.5.0：`FUX-LEX-001` 加「什麽」「怎麽」「那麽」「這麽」「多麽」，warning；「幺麽」這類讀 mó 的用法不報。(3) `FUX-LEX-002` 移出「字符」，「字符串」維持。稱謂與語氣規則以後只在介面語系檔上量，記成[凍結紀錄](planning/internal-eval-plan-freeze.md)的一筆修訂。範例 297/297 符合；單元測試 55 個。同一批語料重跑：`FUX-LEX-001` 0 → 3 筆（都是 TP），`FUX-LEX-002` 31 → 12 筆（少掉的 19 筆都是「字符」，原本標 UN）；修正是看過這批資料後定的，數字是樣本內。在擁有者的一個未公開專案上也重跑過，結果只回報給擁有者。
