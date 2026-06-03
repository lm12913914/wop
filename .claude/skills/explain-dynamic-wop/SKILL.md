---
name: explain-dynamic-wop
description: >
  對任何材料，結合 A-source 資訊表（由 elicit-wop 提供），透過 think-wop 動態識別
  活躼困惑類型與執行框架，再以 coverage-wop 掃描覆蓋缺口，使呼叫者達到「喔在講這個喔」
  的定向感。前置：需搭配 elicit-wop 完成 A-source 資訊表。
---

# explain-dynamic-wop

## Intent

結合 A-source 資訊表（由 elicit-wop 提供），以 think-wop 動態生成任務特定的執行框架——識別活躼困惑類型、切入方式與優先序，以 coverage-wop 掃描框架覆蓋缺口，最後在完整 A-source context 下執行解釋——使呼叫者達到「喔在講這個喔」的定向感。

與 explain-wop 的差異：explain-wop 的 commits 為預設固定框架（六種困惑類型逐一判斷），適用於 B-source context；explain-dynamic-wop 的執行框架在執行時由 think-wop 從 A-source 資訊表動態生成，再由 coverage-wop 補完缺口後才執行。

完整性終止條件：
> 呼叫者讀完輸出後，是否達到「喔在講這個喔」的定向感——
> A-source 資訊表中的讀者需求維度均被回應，且整合段落提供了一個能讓所有部分同時就位的主幹框架？
> 否 → 回到 coverage-wop 重新掃描，或回到動態框架重新生成
> 是 → 輸出完成

---

## Oracle Decl

```
呼叫者實際的困惑位置
  → agent 從材料 + A-source 表推斷的活躼困惑類型，可能與呼叫者實際卡住的地方不符
  → 推斷活躼類型是 tool oracle（從材料結構 + A-source 背景可判斷）
  → 呼叫者的實際困惑分佈只有呼叫者自己知道（user oracle）

材料的完整性
  → 讀入的材料可能是節選，存在 agent 感知不到的上下文
  → 材料是否「足夠」，agent 無法從材料本身確認

定向感是否真正達到
  → 呼叫者讀完輸出後是否拿到「喔在講這個喔」的感受，只有呼叫者自己知道
  → agent 無法從輸出本身驗收定向感的達成

整合主幹的貼切度
  → agent 找到的主幹框架在呼叫者的認知空間裡是否成立
  → 只有呼叫者知道框架是否真正讓所有部分同時掛上

think-wop 框架品質
  → think-wop 生成的動態執行框架是否正確識別了呼叫者需要的核心困惑類型與切入方式
  → agent 無法自我驗證框架是否對應呼叫者真實需求；最終確認屬 user oracle

coverage-wop 掃描完整性
  → coverage-wop 識別的覆蓋缺口依賴其感知邊界，可能遺漏某些讀者需求維度
  → 缺口識別屬枚舉依賴型，感知邊界外的遺漏無法自我偵測
```

---

## Commits

**架構類型：Sequential Chain（順序鏈型）**

explain-dynamic-wop 有 3 個執行階段，各階段有明確的狀態依賴：think-wop 框架生成（活躼類型 + 執行結構）→ coverage-wop 缺口掃描（框架補完）→ 執行解釋（A-source 全 context 下的實質輸出）。框架在前，缺口補完在中，執行在後。

---

### Commit 1：動態框架生成（think-wop 執行）

**intent**：呼叫 think-wop，以 A-source 資訊表 + 材料 + 六種困惑類型定義為 context，生成任務特定的動態執行框架——識別活躼困惑類型、各類型的切入方式、執行優先序，以及是否需要串接多個子空間操作——為 Commit 2 提供框架結構作為 coverage 掃描的輸入。

**edges**：
- think-wop 呼叫前置條件：A-source 資訊表必須已完成（由 elicit-wop 確認 A-source 充分）；未完成資訊表即執行 think-wop → 等同於在 B-source context 下操作，失效
- think-wop framing 義務：呼叫時必須提供：
  (1) 完整 A-source 資訊表（讀者背景、當前問題、決策 context 等 A-source 項目）
  (2) 原始材料
  (3) 六種困惑類型定義（完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位）
  以上三項缺任一，think-wop 的框架生成無法以 A-source context 為準
- think-wop 輸出解讀：框架輸出必須識別下列要素：
  (1) 活躼困惑類型清單（各類型 + 對應切入方式）
  (2) 執行優先序（哪些類型先回應，哪些後回應）
  (3) 串接結構（若需要多個子空間操作，明確串接路徑）
- think-wop 的輸出是初始框架，不是最終執行結構；框架在 Commit 2 的 coverage-wop 掃描後才定案

**oracle**：
- think-wop 框架是否正確識別了 A-source context 下的關鍵困惑類型：agent 執行呼叫（tool oracle），框架是否真正切中需求屬 user oracle
- A-source 資訊表的充分性：資訊表是否涵蓋了 think-wop 需要的所有讀者 context 維度，只有 user 能確認

**validation**：
- 正向：think-wop 已以 A-source 資訊表 + 材料 + 六種困惑類型定義完整呼叫；輸出框架包含活躼困惑類型清單 + 切入方式 + 執行優先序；串接結構（若有）已識別
- 反向：若 think-wop 在缺少 A-source 資訊表的情況下執行；或輸出框架未包含困惑類型與切入方式的對應關係；或框架無執行優先序說明，則此 commit 未通過

**completeness-termination**（宣告依賴型）：think-wop 是否已以完整三項 context 呼叫，且輸出框架是否包含活躼困惑類型 + 切入方式 + 執行優先序？

**output-compression**：`active_types:[困惑類型清單] approaches:[各類型切入] priority:[序列] chain:[串接路徑|N/A]`

**context-requirements**：N/A（chain 起點；輸入為 elicit-wop 完成的 A-source 資訊表 + 原始材料）

---

### Commit 2：覆蓋缺口掃描（coverage-wop 執行）

**intent**：呼叫 coverage-wop，以 Commit 1 的動態框架為現有 commits 清單，識別 A-source 資訊表中未被框架覆蓋的讀者需求維度——所有缺口維度已確認（補入框架或附不適用理由），框架結構已定案，為 Commit 3 提供完整執行清單。

**edges**：
- coverage-wop 呼叫協議：
  (1) 現有 commits 清單 = Commit 1 輸出的動態框架（活躼類型 + 切入方式 + 優先序）
  (2) 任務描述 = A-source 資訊表中的讀者需求維度（目標、背景、決策 context）
  (3) coverage-wop 掃描的「維度」= 讀者需要被回應的資訊需求軸（不限於困惑類型分類）
- 缺口處理義務：coverage-wop 識別的每個 GAP 格子必須顯式處理：
  - 確認為真實缺口 → 補入 Commit 3 的執行清單中作為附加段落
  - 確認為不適用 → 附理由記錄（例：A-source 表顯示讀者不需要此維度）
- 無論補入或排除，每個缺口均需顯式記錄，不得靜默略過
- coverage-wop 完成後，合併框架（Commit 1 優先序 + 補充維度）形成 Commit 3 的執行清單

**oracle**：
- coverage-wop 識別的維度是否完整涵蓋了 A-source 資訊表描述的讀者需求：agent 掃描為 tool oracle，維度完整性最終在 user
- 某 GAP 維度是否真實需要補入，還是框架語義已隱含覆蓋：user oracle

**validation**：
- 正向：coverage-wop 以完整兩項 context 呼叫（Commit 1 框架 + A-source 需求維度）；所有 GAP 格子均有顯式處理結論；合併後執行清單已產出
- 反向：若 coverage-wop 未呼叫、有 GAP 格子靜默略過、或執行清單未整合補充維度，則此 commit 未通過

**completeness-termination**（宣告依賴型）：coverage-wop 是否已完成，所有 GAP/Partial 格子是否均有顯式處理，且合併執行清單是否已產出？

**output-compression**：`gaps_found:[N] gaps_resolved:[N] added_dims:[清單或none] final_exec_list:[段落清單+優先序]`

**context-requirements**：Commit 1 output-compression（active_types + approaches + priority + chain）；A-source 資訊表（讀者需求維度）

---

### Commit 3：執行解釋（A-source 全 context 下）

**intent**：按 Commit 2 定案的執行清單，在 A-source 資訊表全 context 下執行解釋——每個段落對應一個活躼困惑類型或補充維度，整合主幹讓所有部分同時就位——輸出讓呼叫者達到「喔在講這個喔」的定向感。

**edges**：
- 各段落的產出規格（各困惑類型的達成路徑）：
    - 完全陌生 → 從已知域到材料域建立類比橋接
    - 詞義失聯 → 在材料語境中重新定義術語語義，錨定材料中的具體用法
    - 部分失整 → 呈現各部分共享的結構主幹，主幹必須能同時解釋所有部分的存在
    - 功能失因 → 呈現設計邏輯或機制原理，必須回答「為何這樣而非其他方式」
    - 邊界不清 → 給出正向案例 + 反向邊界案例
    - 應用失位 → 給出具體的真實使用場景，具名到可操作的行動層級
    - coverage-wop 補充維度 → 按各維度的讀者需求性質決定產出形式（不強制套用六類達成路徑）
- 整合主幹規格：
    - 必須從各段落核心命題中抽取，不得另行假設
    - 主幹命題必須在移除任一段落後仍能獨立成立
    - 禁止串接型整合（列表並排各類型結論）
- A-source 全 context 使用義務：執行時必須以 A-source 資訊表中的讀者背景、決策 context、實際問題為準；不得以 B-source 預設值（一般讀者、通用解釋框架）替代 A-source context
- 術語邊界繼承：對呼叫者輸出時，不得暴露系統內部術語（困惑類型名稱、oracle gap、A-source / B-source、think-wop、coverage-wop 等）
- oracle gap 標注：活躼但材料無法回答的類型，具名缺失信息並區分缺口類型（材料節選缺口 vs 概念缺口）
- 每個定向感段落必須獨立自足，不得包含對其他段落的交叉引用

**oracle**：
- 定向感是否真正達到——只有呼叫者自己知道
- 整合主幹的貼切度——agent 找到的主幹框架是否真正讓所有部分同時就位，只有呼叫者知道
- A-source 資訊表是否充分捕捉了呼叫者的實際需求，影響輸出的精準度

**validation**：
- 正向：執行清單中所有段落均已產出；整合主幹為單一主幹命題（非串接列表）且可追溯到各段落核心命題；A-source context 在各段落中可辨識（非通用解釋）；術語邊界已遵守
- 反向：若有段落缺失、整合主幹為並排列表、輸出使用 B-source 通用框架未反映 A-source context、或系統術語對呼叫者可見，則此 commit 未通過

**completeness-termination**（宣告依賴型）：執行清單中所有段落是否均已產出，整合主幹是否為主幹命題（非串接列表），且 A-source context 是否在輸出中可辨識？

**output-compression**：N/A（chain 終點；最終輸出為面向呼叫者的完整解釋文本）

**context-requirements**：Commit 2 output-compression（gaps_resolved + final_exec_list）；完整 A-source 資訊表（讀者背景、決策 context、實際問題）；原始材料

---

## Edges

```
前置條件
  → 執行前必須已有 elicit-wop 完成且確認充分的 A-source 資訊表
  → 資訊表未確認充分則不可進入 Commit 1；應先呼叫 elicit-wop 完成資訊蒐集

六類困惑類型的定義錨點
（domain-specific，agent 不能從 principles 推導）

  完全陌生
    → 呼叫者沒有任何認知基礎：連「這是什麼類的事情」都不知道
    → 達成定向感：找到類比橋接（從已知域到材料域的映射）

  詞義失聯
    → 詞看得懂，但在材料語境中的語義與已知語義失聯
    → 達成定向感：在材料語境中重新定義詞義

  部分失整
    → 理解各部分，但各部分之間的結構關係不清楚，拼不成整體
    → 達成定向感：呈現各部分共享的結構主幹

  功能失因
    → 知道「是什麼」但不知道「為何如此設計」或「如何運作」
    → 達成定向感：呈現設計邏輯或機制原理

  邊界不清
    → 不知道概念在哪些情況成立、哪些不成立
    → 達成定向感：給出正向案例 + 反向邊界案例

  應用失位
    → 理解了概念，但不知道在什麼真實場景中使用
    → 達成定向感：給出具體的真實使用場景

---

執行序列約束

  A-source 資訊表確認前不可呼叫 think-wop
    → think-wop 必須在 A-source 充分的 context 下執行
    → 在 B-source context 下執行 think-wop，等同回到 explain-wop 的預設框架，失去動態生成的核心價值

  think-wop 框架生成必須在 coverage-wop 之前完成
    → coverage-wop 的掃描對象是 think-wop 的框架輸出
    → 沒有框架就沒有可掃描的 commits 清單

  coverage-wop 完成前不得進入執行階段
    → 缺口未掃描即執行，等同跳過覆蓋驗證，失效

---

禁區邊界

  串接型整合
    → 整合段落中出現列表並排各類型結論；形式上有整合語氣但結論仍並排
    → 禁止，需找到讓所有類型同時掛上的主幹命題

  靜默略過不活躍類型
    → 不活躼的類型必須有顯式記錄
    → 靜默略過讓呼叫者無法確認 agent 是否掃描過此類型

  定向感段落之間的交叉依賴
    → 某類型段落中出現「如前所述」「結合上文」等指向其他段落的表達
    → 禁止：每類型段落必須在獨立閱讀下自足

  oracle gap 的含糊化
    → 「部分資訊可能需要進一步查閱」等含糊表達不構成 oracle gap 標注
    → oracle gap 標注必須具名哪類困惑的哪種信息缺失

  B-source 替代
    → 執行時使用通用讀者假設、一般性解釋框架替代 A-source 資訊表的具體 context
    → 禁止：A-source context 必須在輸出中可辨識

---

術語邊界

  對呼叫者輸出時，不得出現系統內部標籤：
    → 「完全陌生」「詞義失聯」等類型名稱屬於內部分類標籤，用實質描述替代
    → 「oracle gap」「A-source」「B-source」「think-wop」「coverage-wop」等系統術語不對呼叫者輸出

  輸出的思考實質不受術語邊界影響：
    → 類比橋接、機制原理、邊界案例、真實場景等內容是思考實質，完整保留
```
