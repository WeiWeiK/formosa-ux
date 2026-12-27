# Phase 0 與 Phase 1 實驗紀錄

本資料夾整理 Formosa UX 的實驗與查核。每份紀錄寫明問題、方法、預先登錄、結果、限制與重現方式。

- 證據日期：Phase 0 為 2026-12-16，Phase 1 為 2026-12-17。
- 數字來自各階段的工作筆記（未公開）。每份紀錄開頭列出所依據的工作筆記檔名，例如 `experiments/e1-eval.md`。這些路徑指的是工作筆記，不是本 repo 的檔案。
- 證據等級：VERIFIED（本專案實際量測或親自核對）、REPORTED（來源自述或間接取得，沒有重現）、UNKNOWN（查不到或無法判斷）。

> **先說清楚標籤的限制。** 到 2026-12-17 為止，所有標籤都由同一個模型家族（Claude）給出。E1 held-out 有一半的字串由 codex 措辭，但標籤與審核仍由 Claude 完成。各紀錄裡的 kappa 都是同一模型家族的再測一致性，不是不同標註者之間的一致性。沒有任何臺灣母語人士參與標註。補上母語標註之前，這些數字不能當成公開的品質宣稱。擁有者在 2026-12-17 決定不出母語標註的預算（D3），所以這些數字只當內部參考。

## Phase 1（2026-12-17）

依[內部評估計畫](../../planning/internal-eval-plan.md)第 8 節執行。單一模型家族的標籤，僅供內部參考。

- [E1 第 11 節](e1-ui-role-rules.md)依 `formal` 重算，判定 PARTIAL（不穩）。兩次標註均觸發作廢規則，擁有者[事後決定保留](../../planning/internal-eval-plan-freeze.md)。
- [CF1](cf1-context-facts-trial.md) 在 5 個 repo 試行。三種與 O2 有關的事實都要人工宣告，建議延後缺資訊規則。
- [G12 第 11 節](g12-extraction-census.md)記錄 G12 與 V11 的同模型盲重標。EXCL 的非 UI 比例與 V11 嚴格判定下的 P2 結論不穩。

## Phase 2（2026-12-26）

依內部評估計畫做預先登錄。單一模型家族的單次標註，僅供內部參考。

- [開源語料量測](oss-fp-measurement.md)：14 條規則在 P5（照 G5 的 commit 重建）與 5 個寬鬆授權開源專案上跑，共 59,229 個字串。字元層 30 次命中全是真問題，P5 部分 0 誤報。`FUX-PROF-001` 的抽樣誤報 32/80，全部在 Common Voice 的一般句子；介面語系檔上 48/48 是真問題。`FUX-LEX-002` 的 32 筆中 UN 22，多是「字符」譯 glyph。修正 1 筆（「公民黑客」詞界保護），修正前後分開報。2026-12-27 補記：依擁有者決定再修三項（`console.*` 引數、「麽」字寫法、移出「字符」），同一批語料重跑，見第 9 節。

## Phase 0 索引

| 代號 | 問題 | 輪次 | 判定 | 主要數字 | 紀錄 |
|---|---|---|---|---|---|
| E1 | 依 UI 角色的確定性規則，能抓到多少非詞彙缺陷？誤報多少？和已經存在的 UIMC 比較如何？ | round 2；競品定位與原則依據在 round 3 補上 | PARTIAL（不穩、受標籤影響） | 召回 68/141 = 0.482 [0.397, 0.568]；clean 誤報 3/160 = 0.019 [0.004, 0.054]；UIMC 召回 66/141 = 0.468 [0.384, 0.554]、clean 命中 42/160 = 0.263 [0.196, 0.338] | [e1-ui-role-rules.md](e1-ui-role-rules.md) |
| E2 | 詞彙層要不要用 zhtw-mcp 當預設後端？ | round 2；詞彙層的 error 範圍由 round 3 G5 更正 | zhtw-mcp 不可當預設後端；自建 F-min 可當常駐底線（T1 暫定） | zhtw-mcp 乾淨層誤報占比 83/100 = 83.0% [74.2%, 89.8%]；F-min 乾淨層標記 1/53,332 | [e2-lexical-backend.md](e2-lexical-backend.md) |
| G5 | 一份經審查的中間層詞表，能不能以 error 等級發布？ | round 3 | 詞彙層不能出 error；字元層 S2′ 可以 | 0/195 個詞達到 error 條件；S2′ 在可散布語料上誤報 0/23 | [g5-lexical-middle-layer.md](g5-lexical-middle-layer.md) |
| G12（含 G18） | 臺灣 repo 的 zh-TW UI 文字放在哪裡？擷取器要做哪幾層？ | round 3 | MVP 需要語系檔、框架感知、通用字面值三層，第三層只回報 | 有語系檔 13/33 = 39.4% [22.9, 57.9]；有硬編碼 30/33 = 90.9% [75.7, 98.1]；只做前兩層涵蓋 8/33 = 24.2% [11.1, 42.3] | [g12-extraction-census.md](g12-extraction-census.md) |
| G16 | dossier 列的 17 條內容設計原則，是否各有 ≥ 3 個獨立組織支持？ | round 3 | 16 條 VERIFIED，1 條 CONTESTED（#15） | 78 筆引用：SUPPORTS 71、PARTIAL 6、FAILS 1 | [g16-principles.md](g16-principles.md) |

## Phase 0 共同方法

- **預先登錄。** 每個實驗在執行前寫下指標、門檻與判讀規則，並記下 SHA-256。執行後若有偏離，紀錄中逐條列出。
- **區間。** 比例一律附分母與 exact Clopper-Pearson 95% 區間。Cohen's kappa 附 bootstrap 95% 區間。合成資料或普查的區間，只有把資料當成更大母體的樣本時才有意義，各紀錄另外說明。
- **隔離。** 第三方程式只在 `docker run --network none` 的容器內執行，執行前核對 SHA-256。自寫腳本只用 Python 標準函式庫，以 `python3 -I` 執行。下載物與 clone 都當成不受信任的資料。
- **抽樣。** 一律用固定種子的 `random.Random`，種子寫在各紀錄。
- **判讀者。** 主標註都來自一個代理（Claude Opus 5.5）。E1、E2、G5 另有同一模型家族的盲標重標：E1 由評估者重標 72 則，E2 與 G5 各由新開的 `claude -p` 程序重標 50 則與 60 則。κ 只是同家族的重測一致度，不是不同標註者之間的一致度。E1 的 held-out 撰寫、規則撰寫、評估分別由三個代理負責，規則撰寫者沒有開過 held-out。

## Phase 0 共同限制

- **沒有母語標註。** 見本頁開頭。critic 估計補上至少兩位臺灣母語內容設計師的獨立標註，約需 2–3 人週。擁有者在 2026-12-17 決定不出這個預算（D3）。
- **合成資料。** E1 held-out 是刻意放入缺陷的合成字串，defect 占 44.4%。真實介面的缺陷比例、以及 LLM 實際寫出的 zh-TW UI 文字的缺陷比例，都還沒有量。
- **語料授權。** 測量用語料是 16 個開源產品的 zh-TW 字串。乾淨層有 92.9% 屬 copyleft 或自訂授權，不能當公開的基準（`verify/licences.md` C12、`verify/critic.md` G10）。可散布的替代語料見 [G5](g5-lexical-middle-layer.md) 的 P5。
- **小樣本。** 很多子集只有個位數或十幾則，區間很寬。寬區間代表不確定，不代表沒有差異。

## 資料公開狀態

| 資料 | 現在公開什麼 | 為什麼還不公開原始資料 |
|---|---|---|
| E1 held-out 360 則 | 只以編號引用（`e1h-<角色縮寫>-NN`）與統計數字 | 180 則由 codex 措辭（176 則原樣、4 則經 Claude 修改），使用條款 UNKNOWN；另外 180 則由 Claude 撰寫。授權方案已在 2026-12-17 決定（D1，方案 C）：只有 100% 原創的部分能用 CC0 1.0，要不要公開還沒決定。codex 的 180 則是否入庫，或改由人工重寫，由擁有者決定（D5） |
| 測量語料（16 個開源產品，222,493 筆 zh-TW 字串） | 只公開數字 | 依 Phase 0 的公開規則，語料字串一律不入庫。各專案授權不同：以筆數計，寬鬆授權 66.3%、AGPL／GPL 23.1%、MPL-2.0 8.2%、自訂授權 2.4%；用來量誤報的乾淨層有 92.9% 是 copyleft 或自訂授權（`verify/licences.md` C12） |
| G5 中間層詞表 v1（195 筆） | 只描述設計與量測 | 依 Phase 0 的發布規則不入庫。這份詞表在乾淨文字上的誤報占比也還沒達標，不是可發布的版本 |
| Phase 1 的重標與 CF1 | 只公開方法、彙總結果、偏離與重現資訊 | 盲測表、標籤、對照、第三方字串與逐筆輸出留在工作筆記 |
| G12 標註表與逐筆普查輸出 | 只公開彙總數字，以及組織 repo 的名稱與釘選 commit；個人專案只列代號 P01–P22、層別、授權與通道 | 含第三方 repo 的原字串；個人專案的名稱與 commit 只留在工作筆記 |
| G16 逐筆證據短語 | 只公開判定、計數與授權類別 | 53 份來源文件中 24 份只能引用、3 份授權不明；135 列短語合起來已不是少量引用，只留在工作筆記 |
| 第三方程式（zhtw-mcp、twlint、UIMC） | 只記版本與雜湊 | 不由 Formosa 散布。UIMC 沒有授權，不能重用程式或詞表 |

## 已被取代的說法

依據的先後是 round 3 優先於 round 2，round 2 優先於 round 1。下列早期說法已經更正，Formosa 的文件不再使用。

| 早期說法 | 出處 | 現在的結論 | 依據（工作筆記） |
|---|---|---|---|
| round 1 探針的 23 則非行銷缺陷，現有工具一個都抓不到，所以 E1 的比較基準是 0 | round 1 | UIMC 指定角色後，error 等級命中 10/23 = 43.5% [23.2, 65.5]。在 E1 held-out 上，UIMC 召回 66/141，與 S1 的 68/141 差異不顯著（McNemar p = 0.89） | `verify/competitors-lexical.md`、`verify/critic.md` |
| 可以說 Formosa 是「第一個 zh-TW UI 角色 linter」 | — | 不能。UIMC 在 2026-09-30 已經公開 | `gaps/g11-competitors.md` |
| zhtw-mcp 的詞彙層「大致已解決、零誤判」，可當預設後端 | round 1 | 乾淨層誤報占比 83/100 = 83.0% [74.2, 89.8]，乾淨層標記率 1,515/53,332 = 2.84% [2.70, 2.99] | `experiments/e2-lexical.md` |
| 只有 1/10 的臺灣 repo 把 zh-TW 放在標準語系檔 | round 1（10 個 JS 方便樣本） | 分層抽 33 個 repo：13/33。1/10 不能外推到各技術棧 | `gaps/g12-census.md` |
| 17 條原則各有 ≥ 3 個獨立組織支持 | round 1 dossier | 16 條 VERIFIED，#15 CONTESTED；6/17 條的組織數高估 | `gaps/g16-principles.md` |
| F-min 的 7 個 A 類詞可以 error 等級阻擋 | round 2 E2 | 詞彙層不出 error。error 只放字元層（R1、S2′、R3） | `gaps/g5-lexical-middle.md`、`verify/integration-evaluation.md` |
| 召回 ±10 個百分點需要 97 個正例，±5 個百分點需要 385 個 | round 1（Wald 近似） | 依 Clopper-Pearson：104 個（p = 0.5）與 402 個 | `verify/integration-evaluation.md` |
| 斷詞「錯切 60 次、擋下 29 次」 | round 1 | 斷詞是淨損失：ICU 藏起至少 26 個真錯誤，jieba-big 另把約 140 個以上藏在較長的詞裡 | `verify/integration-evaluation.md` |
| twlint 在 VS Code 標記 1,043 則（3.5%） | round 1（模擬） | 真實工具是 514/30,017（1.71%） | `verify/competitors-lexical.md` |
| E1 規則引用了 17 條原則中的 14 條 | G16 預先登錄前的說明 | 實際是 13 條（#1–#12 與 #14） | `gaps/g16-principles.md` |

## 尚未做、可能改變結論的實驗

以下取自 `verify/critic.md` 的缺口清單。標「擁有者」的項目需要擁有者同意或預算；2026-12-17 的決定寫在各項後面。

- 至少兩位臺灣母語內容設計師獨立標註 E1 held-out、E2 乾淨層樣本、E1 語料樣本與 UIMC 爭議題，再重算 E1、E2 與 UIMC 比較（擁有者：預算）。2026-12-17：不出預算（D3），不在計畫內。
- Phase 2 決定待定開關後，再依新的 prereg 重算受影響的 E1 題目。
- CF1 已做靜態掃描。是否另找團隊試填事實，待擁有者同意。
- 量 LLM 實際寫出的 zh-TW UI 文字中各類缺陷的比例，以及生成前提供規範的效果（擁有者：外部模型的使用同意）。2026-12-17：先不做（D4）。
- 用固定 prompt 測語意審查層在 SEM 與 CTX 子集上的精確率與成本（擁有者：外部模型的使用同意）。2026-12-17：先不做（D4）。

## 相關文件

- 研究文件索引：[../README.md](../README.md)
- Phase 0 研究報告：[../phase-0-report.md](../phase-0-report.md)
- 功能缺口分析：[../gap-analysis.md](../gap-analysis.md)
- 來源清單：[../sources.md](../sources.md)
- 比較矩陣：[../comparison-matrix.md](../comparison-matrix.md)
- 授權分析：[../licensing.md](../licensing.md)
- 風險與假設：[../risks.md](../risks.md)、[../assumptions.md](../assumptions.md)
- 架構決策紀錄：[../../adr/README.md](../../adr/README.md)
- MVP 與待決事項：[../../planning/mvp.md](../../planning/mvp.md)、[../../planning/decisions-needed.md](../../planning/decisions-needed.md)
- 專案進度：[../../PROGRESS.md](../../PROGRESS.md)
