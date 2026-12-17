# ADR 0004：實作語言與發布方式

| 欄位 | 內容 |
|---|---|
| 狀態 | Accepted（2026-12-17）。專案擁有者在 Phase 0 追蹤項目上對 D6 選了協調者的建議。接受的範圍是語言、契約與編譯核心的閘門（見「建議與採用理由」第 1 到 3 點）；發布原則、第一個發布通路與套件名稱仍是提案，跟 D7 一起決定。 |
| 日期 | 2026-12-17（接受）；證據日期 2026-12-16 |
| 決策者 | 專案擁有者 |
| 取代 | 無 |
| 相關 | ADR 0002、0003、0007、0009、0012；需求文件「開發要求」、§八、§十三、§二十；[../planning/decisions-needed.md](../planning/decisions-needed.md) D6、D7 |

## 決策背景

需求文件要求「不預設任何技術棧」，以研究與測試結果決定架構，並把重大架構列為需要專案擁有者確認的事項（§二十）。Phase 0 的原型 S1 用 Python 標準函式庫寫成。ADR 0002 已把規則資料與 JSON Schema 定為與語言無關的契約，所以這裡要決定的是「參考引擎用什麼語言寫、怎麼發到使用者手上」。

## 問題定義

MVP 的參考引擎用哪種語言實作；用哪些通路發布；什麼條件下改寫成編譯型核心。

## 候選方案

### 方案 A：Python 標準函式庫（已採用）

- 優點：
  - S1 原型已經存在：只用 argparse、json、re、sys、collections、pathlib；沒有網路、子行程、`eval` 或 `exec`；輸出決定性（ADR 0003）。
  - 沒有第三方相依，供應鏈的攻擊面小。
  - 速度在 Phase 0 的量測規模內足夠：S1 每個字串約 0.1 毫秒。擷取端以正規表示式基準（`census.py`）在 3 個最大的 repo 上量測，見下表。
  - Python 的 MCP SDK 屬 Tier 1，日後要做 MCP 時不必換語言（ADR 0009）。
- 缺點：
  - 使用者機器上要有 Python。PHP、Swift、Java 團隊不一定有。
  - 標準函式庫沒有 JS、TS、Vue、Svelte、Dart 的 parser。T2 擷取要嘛用正規表示式的近似，要嘛引入第三方 parser（ADR 0007）。tree-sitter-language-pack 2.2.0 的 wheel 是 3.5 MB（解開 9.3 MB），不含 grammar；第一次使用時會下載約 25 MB 的原生 bundle，離線使用要先預抓並鎖定（V6）。
  - Python 端的安裝方式（例如 pipx、uvx）Phase 0 沒有實測。

### 方案 B：Rust 單一執行檔，加 npm 與 PyPI 包裝套件

- 優點：
  - 單一執行檔，不需要執行環境。
  - 前例：typos 1.53.0 在 PyPI 提供 7 個平台的 wheel，執行檔包在 wheel 裡；ast-grep 透過 npm 平台套件發布，G12 下載時核對了 registry 公布的 sha512 integrity；autocorrect 是 Rust 核心加 29 個 pest 文法，另有 Node、Python、Ruby、Java、WASM 與 LSP 套件。
  - 速度：同樣 3 個 repo，ast-grep 0.51.4 是 2.42／0.24／0.41 秒。但它遵守 `.gitignore`、缺少部分 parser、用 2 個執行緒，不能和 `census.py` 直接比（G12）。
- 缺點：
  - 多語言套件會落後核心。autocorrect 的 PyPI 套件停在 2.14.0、Maven 套件停在 2.10.0，核心已是 2.16.3（`dossiers/lint-engines.md`）。
  - 發布自動化與多平台建置要長期投入。
  - 反面例子 zhtw-mcp（E2 §4.1，VERIFIED）：只有一個滾動更新的 `latest` release，每次 push 以 `--clobber` 覆蓋；`SHA256SUMS` 與資產放在一起，沒有簽章或 attestation；版本號一直是 0.1.0；沒有上 crates.io；從原始碼建置要 Rust 1.91，並在建置時下載 OpenCC 字典；Linux 版需要 glibc ≥ 2.39。
  - S1 要重寫。

### 方案 C：TypeScript／Node

- 優點：前端團隊最容易安裝；Babel、oxc 等 JS／TS parser 成熟（MIT）。
- 缺點：
  - 需要 Node。textlint 16 宣告 Node ≥22.12.0（實測 Node 20 也能跑，只有警告；Node 20 已在 2026-04-30 EOL）（V4）。
  - 相依樹大。textlint 的 JSX 外掛在 TypeScript 7 下崩潰，錯誤訊息被吞掉（V4），顯示上游大版本變動會直接打斷工具。
  - 不同 parser 的位移單位不同，要自行轉換（V5）。
  - S1 要重寫。

## 實際證據

### 擷取效能（G18，VERIFIED，`gaps/g12-census.md` §3.8）

在 `--cpus 2 --memory 4g`、無網路的容器內，各跑 3 次取中位數。`census.py` 是單執行緒的正規表示式基準，不是正式的擷取器。

| repo（依實際讀取量排序） | 讀取量 | 中位牆鐘時間 | cgroup 記憶體峰值 |
|---|---|---|---|
| 第 1 大 | 26.3 MB（1,365 檔） | 5.09 秒 | 113 MiB |
| 第 2 大 | 8.9 MB（712 檔） | 3.86 秒 | 423 MiB |
| 第 3 大 | 6.9 MB（616 檔） | 1.20 秒 | 40 MiB |

- 門檻是 G12 代理自訂的「每個 repo ≤ 60 秒且 ≤ 1 GiB」，三個都通過。需求文件沒有給數字。
- 第 2 大的 repo 記憶體較高，是因為工具先把 534,337 筆紀錄全部放在記憶體再寫出；改成串流輸出可以壓低。該 repo 另有 6 個超過 1 MB 的檔案（共 157.6 MB）依規則略過，沒有算進時間。
- 外推（未實測）：以這個吞吐量，60 秒約可讀 140 到 350 MB 的文字。

### 名稱（`verify/licences.md` C14，2026-12-16）

- 2026-12-16 查核時，完全同名的套件、帳號與網域都未被使用；發布前重查。
- 相近名稱很擠：`nagameTW/formosa-humanizer`、npm `formosa-mcp` 與 `@formosa-mcp` scope（約 50 個套件）、Hugging Face 的 OpenFormosa。
- 商標狀態 UNKNOWN：TIPO、USPTO、WIPO 的檢索都需要瀏覽器，Phase 0 沒有查到。

### 供應鏈（第一輪，`dossiers/agent-ci-integration.md`）

reviewdog 的 `action-setup@v1` 在 2025-03-11 被植入會把 secrets 印到 log 的程式（CVE-2025-30154）；內部引用它的其他 action 不論外層怎麼釘版本都受影響。發布用的 action 與內部相依都要以完整 SHA 釘選。

## 建議與採用理由

協調者對 D6 的建議是下面第 1 到 3 點。2026-12-17 專案擁有者選了這個建議，接受的範圍就是這三點。第 4、5 點（發布原則與套件名稱）仍是提案，跟 D7 的商標查詢一起決定。

1. **契約與語言無關**：規則資料與 JSON Schema 是正本（ADR 0002）。任何實作都讀同一份資料、跑同一組範例。
2. **MVP 參考引擎用 Python 標準函式庫**：S1 已經證明這條路可行，而且沒有第三方相依。Phase 0 的效能量測沒有顯示需要編譯型核心。
3. **Phase 3 之後設可量測的門檻**，決定是否寫編譯型核心。要量的三件事：
   - **安裝阻力**：目標團隊是否因為需要 Python 而無法採用（以 G15 的採用訪談或試用回饋判斷）。
   - **速度**：真實的擷取器在大型 repo 上是否超過 G18 的 60 秒或 1 GiB。
   - **擷取需求**：T2 對 JSX、Vue、Svelte、Dart 的擷取，是否非用標準函式庫以外的 parser 不可（ADR 0007）。

   門檻的具體數字由專案擁有者在 Phase 1 確認。
4. **發布原則**（不論語言；提案，跟 D7 一起決定）：
   - 每個版本有不可變的 tag 與 release，不覆蓋既有資產。
   - 附 checksum；能做 attestation 就做。
   - 版本號遵循語意化版本，並寫進輸出報告，讓結果可以追溯到建置。
   - 不在執行期下載程式或資料。
5. **套件名稱**（提案）：發布前先做商標查詢（D7，仍待專案擁有者決定）。絕對不用 `formosa-mcp` 或 `formosa-humanizer`。

### 決定的狀態

| 項目 | 狀態 | 影響 |
|---|---|---|
| 規則資料與 JSON Schema 是與語言無關的契約 | 已決定（2026-12-17，D6） | 任何實作都讀同一份資料、跑同一組範例 |
| MVP 參考引擎的語言 | 已決定（2026-12-17，D6）：Python 標準函式庫。MVP 參考引擎不用 Rust 或 TypeScript | 原型 S1 的做法可以沿用；使用者要有 Python |
| 是否做編譯型核心 | 已決定做法（2026-12-17，D6）：Phase 3 之後依安裝阻力、速度、擷取需求的量測決定 | Phase 3 之後的工作量 |
| 編譯型核心的門檻數字 | 未決定：Phase 1 寫下，由專案擁有者確認 | 閘門怎麼判定 |
| 第一個發布通路 | 未決定。提案，跟 D7 一起決定；選項是 PyPI、npm、單一執行檔、只放原始碼 | 誰能最快試用 |
| 發布前的商標查詢與套件名稱 | 未決定（D7）。自行以瀏覽器查 TIPO 第 9、42 類，或委託專業人士 | 能否用 Formosa UX 為套件名稱 |

## 放棄其他方案的理由

依 D6 的決定（2026-12-17）：

- **方案 B 先不做**：Phase 0 沒有證據顯示速度不夠；多語言套件的落後與發布負擔是確定的成本；S1 要重寫。若門檻成立，三個選項中編譯型的只有 Rust，可以照 typos 的模式（執行檔包進 PyPI wheel 與 npm 平台套件）。
- **方案 C 先不做**：只對前端團隊有利；相依樹與 Node 版本要求是長期成本；位移單位要自行轉換。

## 影響與長期維護

- Python 參考引擎要維持「只用標準函式庫」。要引入第三方 parser 時，另開 ADR 並記錄授權與離線取得方式。
- 規則資料的測試同時是日後第二種實作的相容性測試。
- 發布流程、簽章與版本紀錄要從第一個公開版本開始做。

## 潛在風險

- Python 的安裝阻力比預期大，非 Python 團隊不採用。跡象：試用回饋集中在安裝。
- 用正規表示式近似 T2 擷取，精確率不夠，導致必須引入 parser。
- 日後改寫成編譯核心時，兩種實作的行為出現差異。緩解：同一組範例與迴歸語料。
- 套件名稱的商標衝突在發布後才發現。

## 未來遷移成本

- 規則與 schema 不受影響（ADR 0002）。
- 換語言要重寫擷取、遮罩、位移轉換、輸出與 CLI；CLI 的參數、結束碼與 JSON 報告格式要保持相容。
- 若先發布 PyPI 套件，之後改成執行檔，要維持同名套件的安裝方式（例如把執行檔包進 wheel）。

## 重新檢討的條件

- 專案擁有者決定發布通路與套件名稱（D7）。
- Phase 3 之後的門檻量測有任一項不通過。
- 試用回饋或採用訪談顯示，執行環境是主要的採用障礙。
- 商標查詢結果顯示名稱有衝突。

## 證據來源

Phase 0 工作筆記（未公開）：

- `spikes/e1-rules/README.md`：S1 的相依、速度與決定性。
- `gaps/g12-census.md`：§0.11、§3.8（G18 效能）。
- `verify/engines-extraction.md`：V4、V5、V6。
- `experiments/e2-lexical.md`：§4.1（zhtw-mcp 的發布與版本鎖定）。
- `dossiers/lint-engines.md`：typos 與 autocorrect 的分發方式、套件落後（第一輪，數字未被後續修正）。
- `dossiers/agent-ci-integration.md`：MCP SDK 層級、供應鏈事件。
- `verify/licences.md`：C14（名稱）。

公開文件：

- [../research/licensing.md](../research/licensing.md)（名稱與商標）
- [../planning/decisions-needed.md](../planning/decisions-needed.md)
- [../planning/roadmap.md](../planning/roadmap.md)
