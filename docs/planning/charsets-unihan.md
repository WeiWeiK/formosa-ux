# 字元層字集：Unihan 資料

- 日期：2026-12-17
- 狀態：Phase 2 第 3 步前半。字集已產生；第 6 節的 5 個問題擁有者已決定（2026-12-17）。
- 資料：[fmin-r1.json](../../data/charsets/fmin-r1.json)、[fmin-s2-prime.json](../../data/charsets/fmin-s2-prime.json)、[fmin-r3.json](../../data/charsets/fmin-r3.json)（Unicode-3.0，聲明見 [NOTICE](../../NOTICE)）。
- 產生工具：[tools/build_charsets.py](../../tools/build_charsets.py)（MIT，只用 Python 標準函式庫）。
- 範圍：只準備 `FUX-CHAR-001`–`003` 的資料。不碰 P5 語料、不做量測、不寫引擎。

## 1. Unihan 版本

| 項目 | 值 |
|---|---|
| 版本 | Unicode 18.0.0 |
| 下載網址 | <https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip> |
| `Unihan.zip` 的 SHA-256 | `4c93ea9c1f636451729a840978f1667a53886af37ba854fdcce109721c63d43e` |
| 用到的欄位 | `kGB0`、`kBigFive`、`kTraditionalVariant`、`kCompatibilityVariant` |
| 授權 | Unicode License v3（`Unicode-3.0`） |

- 選這個版本的理由：E2 與 G5 都用 Unihan 18.0.0，雜湊相同（[E2](../research/experiments/e2-lexical-backend.md) 第 2 節、[G5](../research/experiments/g5-lexical-middle-layer.md) 第 7 節）；ADR 0005 的 1,903 與 281 也是在這一版上算的。2026-12-17 查核時，`Public/UCD/latest/ucd/ReadMe.txt` 也寫 18.0.0，所以它同時是最新正式版。
- 2026-12-17 重新下載，雜湊與 E2 記錄的相同（VERIFIED）。
- 原始的 `Unihan.zip` 不在 repo。腳本只接受上表雜湊的檔案，雜湊不符就停止。

## 2. 怎麼重現

```sh
curl -LO https://www.unicode.org/Public/18.0.0/ucd/Unihan.zip
python3 -I tools/build_charsets.py --unihan Unihan.zip --check   # 與 commit 的字集逐位元組比對
python3 -I tools/build_charsets.py --unihan Unihan.zip           # 重新寫出 data/charsets/
python3 -I tools/build_charsets.py --examples                    # 三條規則的範例對字集
```

輸出只取決於 `Unihan.zip`：碼位排序、固定的欄位順序、UTF-8、LF、結尾一個換行。

## 3. 定義與結果

| 字集 | 規則 | 定義 | 字數 | 排序後字元串接的 SHA-256 |
|---|---|---|---|---|
| `fmin-r1` | FUX-CHAR-001 | `kGB0` 有值、`kBigFive` 沒有值、`kTraditionalVariant` 有值且不含自身 | 1,903 | `58debe787b7ae5794337e1c0cb1d7ffebe1c81da9f7afd3627e58c77323fb2f2` |
| `fmin-s2-prime` | FUX-CHAR-002 | `kGB0` 有值、`kBigFive` 沒有值、`kTraditionalVariant` 含自身（S2，284 字），扣除凍結時排除的 3 字 | 281 | `4b61eef4d4beafd9dc41e9659693b67c2e3ab70f3d1030071eba06e845416050` |
| `fmin-r3` | FUX-CHAR-003 | 有 `kCompatibilityVariant` 的相容表意字（U+F900–FAFF、U+2F800–2FA1F），另加兩個部首區塊的範圍 | 1,002＋2 個範圍 | `4df2777775146665a51e69cfaf6de167b108ef8e09b69bc623b497e1933bd6fe` |

- R1 的字數與雜湊和 E2 記錄的相同。E2 沒有記錄雜湊的算法；這裡的算法是「依碼位排序、字元直接串接、UTF-8」，算出的值與 E2 一致。
- S2 的定義：G5 預先登錄的字面條件是「含自身也含其他字」，只得 283 字；G5 另外加入只含自身的 U+817C，採 284（G5 第 3.4 節偏離 1）。「含自身」這個條件直接得到同樣的 284 字，所以腳本用它。
- 部首區塊（U+2F00–2FDF 康熙部首、U+2E80–2EFF 部首補充）依 ADR 0005 以範圍偵測，不在 Unihan 中，所以只列範圍。
- `fmin-r3` 的替換字是 `kCompatibilityVariant` 的值，就是標準分解；1,002 字都只有一個。

每個字集檔的 `targets` 是 Unihan 的對應字，R1 與 S2′ 另有 `targets_in_big5`（各對應字是否有 `kBigFive`）。

| R1 的對應字 | 字數 |
|---|---|
| 只有一個 | 1,848 |
| 只有一個，但它沒有 `kBigFive` | 70（例如「线」只對應「綫」） |
| 兩個以上 | 55 |
| 兩個以上，其中剛好一個有 `kBigFive` | 40（例如「说」對應「說」「説」） |

ADR 0008 原本把「1,903 字中多少能一對一對應到單一正體字」列為 UNKNOWN。依 Unihan，1,848 字只有一個對應字；但這個對應字不一定是臺灣通行的字形，見第 6 節第 1 題。

## 4. 排除與沒有收的字

排除（`exclusions`）是定義內、但依既有政策拿掉的字；沒有收（`not_included`）是依定義本來就不在字集內的字，只記類別與數量。本工作沒有新增任何排除政策。

| 字集 | 類別 | 數量 | 依據 |
|---|---|---|---|
| `fmin-s2-prime` | 排除：U+5742「坂」，準則 (a) 日本人名、地名照用的標準字形 | 1 | ADR 0005；G5 第 7 節（凍結時決定，沒有看過語料） |
| `fmin-s2-prime` | 排除：U+7962「祢」，準則 (b) 臺灣基督教文字用作對上帝的代名詞 | 1 | 同上 |
| `fmin-s2-prime` | 排除：U+54A4「咤」，準則 (c) 有能具體說明的合法用途 | 1 | 同上 |
| `fmin-r3` | 排除：相容區塊內的統一表意字，沒有 `kCompatibilityVariant`（U+FA0E、FA0F、FA11、FA13、FA14、FA1F、FA21、FA23、FA24、FA27、FA28、FA29） | 12 | ADR 0005「有標準分解」；FUX-CHAR-003 的例外 |
| `fmin-r1` | 沒有收：對應字不含自身，但有 `kBigFive`（Big5 收錄的字形，例如「异」「洁」） | 20 | E2 的定義 |
| `fmin-r1` | 沒有收：對應字不含自身、沒有 `kBigFive`，也沒有 `kGB0`（GB2312 以外的簡化字） | 4,487 | E2 的定義 |
| `fmin-r1` | 沒有收：`kGB0` 有值、`kBigFive` 沒有值，對應字含自身（另由 S2′ 處理） | 284 | E2 的定義；G5 |
| `fmin-s2-prime` | 沒有收：`kGB0` 有值、`kBigFive` 沒有值，但沒有 `kTraditionalVariant` | 193 | G5 的定義；沒有逐字審查 |

- 「干」「里」「后」「么」「台」的 `kTraditionalVariant` 含自身，而且有 `kBigFive`，不在任何一個字集內。
- 「台灣常用、但 Unihan 標成簡體變體」的字：R1 與 S2′ 都要求沒有 `kBigFive`，Big5 字形在定義上就不會進來。沒有 `kBigFive` 卻在臺灣常用的字，目前只有 S2′ 凍結時排除的 3 字；其餘沒有逐字審查（第 6 節第 3 題）。

## 5. 規則資料的變更

- `FUX-CHAR-001`–`003` 的 `detection.params` 加上 `charset_file`（字集檔的 repo 相對路徑）與 `unihan_version`。Schema 0.2.0 不檢查 `params` 的內容（schemas-v0.md 第 13 節），所以不用改 Schema。
- 來源的 `locator` 改寫為實際用到的 Unihan 欄位並註明 18.0.0。原本 FUX-CHAR-001 寫的 `kSimplifiedVariant` 沒有用到。
- 7 個範例與字集不符，已改寫。各條規則的正例、反例數不變（每條 5 正 5 反），104 個範例的種類分布不變（正例 40、反例 40、邊界 24）。

| 規則 | 原範例 | 問題 | 改成 |
|---|---|---|---|
| FUX-CHAR-001 | 「无」 | 「无」有 `kTraditionalVariant` 含自身，屬 S2′，不屬 R1 | 「无法」改為「連」的簡化字「连」 |
| FUX-CHAR-001 | 「复」（對應字不只一個的例子） | 「复」有 `kBigFive`，不在 R1 | 「汇」（對應「匯」「彙」）；例外說明也一起改 |
| FUX-CHAR-001 | 「网」 | 有 `kBigFive`，不在 R1 | 「页」 |
| FUX-CHAR-002 | 「们」「请」「码」「错」 | 4 字都屬 R1，不屬 S2′；單獨看 FUX-CHAR-002 時不會標記 | 改用 S2′ 的「开」「点」「电」「无」，反例跟著改 |

## 6. 擁有者的決定

擁有者 2026-12-17 決定 5 題都照建議。資料與程式不因此改動；第 1、2 題由引擎實作時遵守。

| # | 問題 | 決定（2026-12-17） |
|---|---|---|
| 1 | R1 的機械替換：70 字的唯一對應字不在 Big5（例如「线」→「綫」，臺灣用「線」）；也有對應字在 Big5 但不是臺灣通行字形的情形（例如「账」→「賬」，臺灣多用「帳」）。目前 `fix_class` 是 safe_autofix | 照建議：這 70 字先只給建議、不自動修正，等臺灣字形覆寫表 |
| 2 | R3 的部首碼位要替換成什麼。部首對應的統一表意字在 UCD 的 `EquivalentUnifiedIdeograph.txt`，它不在 sources.json（首批規則第 6 節第 7 題） | 照建議：部首先只標記、不替換；`EquivalentUnifiedIdeograph.txt` 之後再加進 sources.json |
| 3 | S2′ 定義外的 193 字（GB2312 有、Big5 沒有，也沒有 `kTraditionalVariant`）要不要審查 | 照建議：先不收；P5 量測時記錄這 193 字的命中數，再決定 |
| 4 | NOTICE 是手寫的。ADR 0012 寫明第三方顯名由程式依出處欄位產生 | 照建議：先維持手寫；收錄 OGDL 資料時改由程式產生 |
| 5 | 字集檔的欄位結構與說明文字也一起標為 Unicode-3.0，沒有另標 CC BY 4.0 | 照建議：`data/charsets/` 整份維持 Unicode-3.0。擁有者比較過拆檔與改標 CC0／MIT 後選這個 |

2026-12-26 補記（第 3 題）：P5 量測時記了這 193 字的命中數。在 P5 與 5 個開源專案共 59,229 個字串中，命中 4 個字、6 個字串，都在 Common Voice：「麽」3 個與「丶」1 個是真問題，「肽」「酶」（同一句）是正當用法。193 字維持不收（[開源語料量測](../research/experiments/oss-fp-measurement.md)第 4.2 節）。2026-12-27 擁有者確認維持不收。「麽」改由詞彙層的 FUX-LEX-001 以「什麽」「怎麽」等 5 個固定詞處理，字元層不收這個字，因為它讀 mó 時有正當用法（例如「幺麽」；該文件第 9.3 節）。同一次量測中，三條字元層規則共 30 次命中，全是真問題，P5 部分 0 誤報（該文件第 4.1 節）。

## 7. 驗證

- `python3 -I tools/build_charsets.py --unihan Unihan.zip --check`：3/3 個字集檔與 commit 的逐位元組相同。
- `python3 -I tools/build_charsets.py --examples`：三條規則的 36 個範例，各自單獨對字集比對（不套 first_check_only），36/36 符合預期。改寫前的範例同樣比對是 7/36 不符。
- `python3 -I tools/validate_schemas.py`：87 個檔案、0 個失敗；`--self-test` 通過；`--schema rules data/rules/first-batch.json` 通過。
- `jsonschema` 4.19.2 `Draft202012Validator`（加 format checker）：四份 Schema 自身合格；78 個範例全照預期；`formal.json` 與首批資料 0 個錯誤。
- 104 個範例：正例 40、反例 40、邊界 24；8/8 條規則各 5 正 5 反。其餘 5 條規則的範例沒有改；沒有引擎，它們的預期結果只檢查格式。
- `reuse lint`（reuse 6.3.0，以 `uv tool run` 暫時執行）：140/140 個檔案有授權與著作權資訊，符合 REUSE 3.3。
- 沒有跑：P5 量測（後續工作）；字集沒有對任何語料執行。
