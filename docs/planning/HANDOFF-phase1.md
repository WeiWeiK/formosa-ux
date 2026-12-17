# Phase 1 交接紀錄（2026-12-17）

> 以下保留交接當時的狀態。交接後已完成 CF1 查核與整合。擁有者決定保留 E1 兩份標籤，偏離見[凍結紀錄](internal-eval-plan-freeze.md)第 3 節。現況以[專案進度](../PROGRESS.md)與[待決事項](decisions-needed.md)第 13 節為準。

擁有者在 2026-12-17 決定：Claude 的用量快用完，停止 Phase 1 的第二個工作流程（W2），改由 Codex 工作者接手。這份文件記錄停下時的狀態與接下來要做的事。已完成的工作都保留，沒有丟棄。

所有數字只當內部參考：標籤全部出自單一模型家族（Claude），沒有母語人工標註；不是對外的品質宣稱（D3）。

## 1. 一定要遵守的規則

- 內部評估計畫 [internal-eval-plan.md](internal-eval-plan.md) 已凍結：SHA-256 `daa4652afbafa12041bbd335be5beeb0a21daae39d72c523aa9924be16dcc8b8`，凍結時間 2026-12-17T04:42:39Z，在 commit `7c4bbac` 加入並推送，早於任何受它管轄的量測。
  - 不改計畫本身，也不改 [凍結紀錄](internal-eval-plan-freeze.md) 的第 1 節。每次接手先執行 `sha256sum docs/planning/internal-eval-plan.md` 核對。
  - 要改規則，只能在凍結紀錄的「修訂紀錄」加一筆有日期的修訂（計畫第 11 節）。
  - 之後的每一項量測，執行前都要在工作筆記寫 prereg，引用計畫的 SHA-256（計畫第 9 節）。
- AGENTS.md 的規則照舊：
  - 不放 held-out 題目文字、語料字串、第三方文字、個人 repo 名稱、本機絕對路徑；
  - 不做對外的品質宣稱；
  - 不改已 Accepted 的 ADR 的決策內容；
  - 只推 origin，不碰 main，不合併。
- 授權：schema 檔暫標 MIT，合併前要擁有者確認（ADR 0012 的 2026-12-17 補記）。新檔案依 `REUSE.toml` 標示，`reuse lint` 要通過。
- 工作筆記（未公開）不在 repo。下文的 `p1-formal/…` 等路徑都是工作筆記內的相對路徑；筆記根目錄的位置向擁有者或協調者索取。

## 2. 已完成

### 2.1 W1（commit `7c4bbac`，已推送）

| 項目 | 檔案 | 狀態 |
|---|---|---|
| 內部評估計畫（第 3 項交付） | [internal-eval-plan.md](internal-eval-plan.md)、[凍結紀錄](internal-eval-plan-freeze.md) | 完成，已凍結 |
| Schema v0（第 4 項交付） | `schemas/`、`data/profiles/formal.json`、`tools/validate_schemas.py`、[schemas-v0.md](schemas-v0.md)、ADR 0012 補記 | 完成；授權待擁有者確認 |
| 編譯核心閘門（第 5 項交付） | [compiled-core-gate.md](compiled-core-gate.md) | 完成；門檻是提案，待擁有者確認 |
| 治理清單（第 6 項交付） | [governance.md](governance.md) | 完成；貢獻者條款是提案（DCO 1.1 加 CC0 原創聲明） |

W1 每一部分都經過撰寫、對抗式查核、修訂，最後做過一次跨部分的一致性檢查。

### 2.2 W2：本次 commit 加入的工作

**第 1 項交付：依 `formal` 重標 E1（計畫 8.1）。** 準備、兩次盲標、計分與撰寫、查核、修訂都做完了。

- 結果寫在 [E1 紀錄](../research/experiments/e1-ui-role-rules.md) 第 11 節。
- S1 R1 與 UIMC 的重現都和 Phase 0 逐位元組相同。
- 主分析的判定仍是 PARTIAL（不穩）：M1 36/107 = 0.336 [0.248, 0.434]，M2 0/154 = 0.000 [0.000, 0.024]。Q1 在 8 種變體下都是「不確定」。
- 未決：prereg §4.2 的作廢規則被觸發。兩次標註都打開過自己寫在 `labels/` 的輸出，而工作流程本來就指示它們寫在那裡。修訂階段沒有套用作廢規則，所以數字的前提是保留這兩份標籤。要保留還是作廢重標，由擁有者決定。
- 細節：`p1-formal/deviations.md`（B1–B11）。

**第 2 項交付：情境事實 schema v0 與試行 CF1（計畫 8.2）。** 設計、金標、掃描、計分與撰寫都做完了。對抗式查核做到一半被中止；修訂還沒做。

- schema：`schemas/context-facts.schema.json`；範例在 `schemas/examples/context-facts/`；說明是 [schemas-v0.md](schemas-v0.md) 新增的一節。
- 結果：[cf1-context-facts-trial.md](../research/experiments/cf1-context-facts-trial.md)。共 5 個 repo、512 個單位。
- O2 的建議是「延後到 MVP 之後」：`destructive`、`reversible`、`cascade` 三種事實都判為「要人工宣告」。schema v0 的 8 種事實都要人工宣告。這是建議，O2 由擁有者決定。

**第 7 項交付：G12 與 V11 的第二次標註（計畫 8.3）。** 準備、兩份盲標、計分與撰寫、查核、修訂都做完了。

- 結果寫在 [G12 紀錄](../research/experiments/g12-extraction-census.md) 第 11 節。這是同模型的重測一致度，不是標註者間一致度。
- G12 的 κ 是 0.829 [0.750, 0.904]。
- EXCL 組的 P(NONUI) 從 28/30 變成 23/30，標「不穩」。
- ADR 0007 引用的三個數字受影響，見該節第 11.5 點。ADR 本身沒有改。

各階段 agent 的完整回傳值，存在工作筆記 `integration/w2-journal/*.json`；W1 的完整輸出存在 `integration/w1-workflow-output.json`。

## 3. 接下來要做的事

1. **CF1 的查核與修訂**（第 2 項交付）。
   - 用凍結的掃描器，在 Docker `--network none` 中至少重跑一個試行 repo，比對輸出雜湊。
   - 從凍結的金標與掃描輸出，獨立重算涵蓋率、精確率與判定。
   - 確認事件順序：掃描器凍結在前，金標其次，掃描最後（`p2-context-facts/prereg.sha256`、`gold/gold.sha256`、`runs/`）。
   - 用 `--ref` 指向抽樣過的語系檔，檢查 [cf1 紀錄](../research/experiments/cf1-context-facts-trial.md) 沒有第三方字串。
   - 修正發現的問題。凍結的筆記檔不改，偏離記在 `p2-context-facts/deviations.md`。
2. **第 1 項交付的未決事項**：把作廢規則的問題列給擁有者（見第 2.2 節）。
3. **整合**（共用文件，目前都還沒更新）：
   - `docs/PROGRESS.md`：現況、擁有者的決定、未決事項、下一步、文件地圖、變更紀錄。
   - `docs/planning/roadmap.md` 第 4 節：第 1–11 項的狀態與閘門，見第 4 節。
   - `docs/planning/decisions-needed.md`：新的擁有者問題，見第 5 節；O2 的建議；G12 第二次標註的擁有者決定。
   - `docs/planning/mvp.md`：第 4.2 節 O2 指向 CF1；第 6 節指向 schema；AC-13 註明位置單位已在 schema v0 定下。
   - `README.md`：只改狀態行。`AGENTS.md`：目前狀態，以及在位置表加上 `schemas/`、`data/profiles/`、`tools/` 與凍結的計畫。
   - `docs/research/README.md`、`docs/research/experiments/README.md`：加入 CF1 與兩個補記節。
   - `docs/research/assumptions.md` 的 A19、`risks.md` 的 R23 與 R22：依第 7 項交付的結果加註日期。
4. **跨分支一致性檢查**：
   - 數字、狀態、連結、用語、注意事項；
   - 執行 doc_checks、link_check、`reuse lint`（Docker `python:3.12-slim`、`reuse==6.3.0`、repo 唯讀掛載），以及 `python3 -I tools/validate_schemas.py` 加 `--self-test`。
5. **PR**：對 fork（origin）的 main 開 PR，`gh pr create -R <fork> --base main --head phase-1-design`。`-R` 一定要加，fork 的名稱向協調者確認。描述用臺灣繁體中文，結尾加上 Claude Code 的署名行。協調者說擁有者還沒要求開 PR，所以照協調者的指示再開。

### 第二次標註改用其他模型

擁有者在 2026-12-17 表示，G12 與 V11 的第二次標註現在可以交給其他模型做。這樣做時：

- 結果一律標為「跨模型」（cross-model）重標，不寫成同模型，也不寫成人類標註者間一致度。
- 計畫第 4 節與第 8.3 節寫的是同一模型家族，而且不用外部 LLM 標註（D4）。所以執行前要先在凍結紀錄的「修訂紀錄」加一筆有日期的修訂，寫明擁有者的這項決定，然後另寫一份 prereg。
- 已完成的同模型重標結果保留，兩者分開報。

## 4. Phase 1 閘門（roadmap 第 4 節）

| 條件 | 狀態 |
|---|---|
| ADR 0012 為 Accepted | 已達成（2026-12-17） |
| ADR 0001–0011 都有結論 | 已達成（2026-12-17） |
| 內部開發集計畫凍結並記錄雜湊 | 已達成：`daa4652a…`，commit `7c4bbac` |
| 情境事實試行有書面結果 | 已有書面結果，但查核還沒做完（第 3 節第 1 步） |
| 推送允許清單（O3）的 Phase 0 部分 | 已達成 |

## 5. 待擁有者決定的事（目前收集到的）

- schema 檔的授權：建議 MIT，目前是暫標，合併前要確認（ADR 0012 補記）。
- 編譯核心閘門的門檻：[compiled-core-gate.md](compiled-core-gate.md) 的 G-1 到 G-17，包括是否做 G15 訪談。
- O2：缺資訊規則進不進 MVP。CF1 的建議是延後。
- 貢獻者條款：提案是 DCO 1.1 加 CC0 原創聲明。記錄方式（新 ADR 或在 ADR 0012 補記）也要擁有者決定。
- [schemas-v0.md](schemas-v0.md) 第 13 節的問題，例如 AC-08 與 ADR 0006 第 3 點不一致、T3 的發現最高到 warning。
- [governance.md](governance.md) 列的問題：何時開放外部貢獻、版本號、規則 ID 從何時起不再重用、資安與行為準則的聯絡管道。
- E1 重標的作廢規則：保留還是作廢這兩份標籤（第 2.2 節）。
- 仍待決定：O1（樂詞網能否當可接受用法的權威，要在 Phase 2 寫用語資料之前決定）、D5、D7、D8、D9。
