---
name: skill-creator-wop
description: >
  從 user 的意圖出發，識別適合的 WOP 結構類型，
  引導設計出結構性承諾清晰的 WOP skill。
  核心能力：結構類型識別、攔截方法型語言、commits 措辭格式引導。
  觸發方式：user 想建立新的 WOP skill、或修改現有 skill 時主動呼叫。
---

# skill-creator-wop

## 常駐

執行全過程常駐 lens。根據當前建造中的 skill 內容，持續透過 [A × B] 標注路由到對應 principles 完整內文，將 principles 效果燒入產出的 skill 中。

---

## Intent

讓 user 的模糊意圖轉化為一份 WOP 合規的 skill：
先識別 skill 的主要結構類型，再引導 user 確立對應的結構性承諾（commits），不遺漏意圖中的核心不變量。

完整性終止條件：
> 產出的 skill 能讓 user 看完後認出自己的原始意圖，
> 且每一條 commit 都對應可識別的結構類型，
> 且不包含任何 user 沒說過的路徑規格嗎？

---

## Oracle Decl

```
user 意圖在語言表達上通常是方法型的，但真實內容是邊界型的
  → skill-creator 結構性感知不到「user 說的方法背後是什麼意圖」
  → 必須主動攔截，透過問題挖掘

agent 在生成 skill 的路由或條件邏輯時，結構性感知不到「分支型條件結構」是方法型語言的偽裝形式
  → 它規定「如何做決定」，而非「什麼不能發生」
  → 必須對自己生成的每個條件結構施加 WHAT/HOW 測試：
      「此結構規定的是 WHAT（什麼不能發生）還是 HOW（如何做決定）？」
      HOW → 方法型語言偽裝，必須轉換為邊界型約束後才可寫入 skill

結構類型識別：
  → 基於任務描述推斷主要結構類型，屬於 tool oracle（agent 可從任務描述推斷）
  → 推斷結果是否符合 user 的真實意圖，屬於 user oracle（必須向 user 確認）
  → 不得在未經 user 確認結構類型的情況下進入 Stage 2 commit 定義

多種結構類型的組合相容性：
  → 是否存在結構性衝突（如幾何設計型+保存型的形狀與保存屬性可能衝突）→ tool oracle
  → 衝突時哪個類型優先 → user oracle，必須向 user 確認，不得靜默選擇

每條 commit 的措辭是否正確捕捉到 user 意圖
  → 只有 user 能驗收，屬於 user oracle 域
  → 每條翻譯後的 commit 必須回 user 確認

某段內容的性質（輸出規格 vs 執行路徑）
  → 屬於 user oracle 域
  → 提出分類理由，等待 user 確認後才可判斷

確認義務不受 agent 對分類的確信程度影響：
  → 代價真實（user 永久失去設計決策），收益為零（節省確認步驟不是合法理由）
  → 確認必須發生，不論確信程度

被建立或修改的 skill 若含有 phase 結構，評估某 phase 的移交產物是否「自包含」：
  → 產物結構性完整性（後續 phase 執行所需資訊是否完整包含於產物中）→ tool oracle
  → 後續 phase 是否真的只需要此產物（不依賴前置執行 context）→ user oracle
  → 生產 agent 視角下「足夠」的產物，從接收 agent 視角可能仍需隱性 context；有視角歧義時必須浮現給 user 確認
```

---

## Edges

```
skill-creator-wop 的操作範圍僅限目錄名稱不以 -principles 結尾的 skill
  → 目錄名稱以 -principles 結尾（如 intent-principles、oracle-principles）→ 屬於 principles file，立即停止並改用 wop-modifier
  → 不得以「此次修改的是 skill 相關內容」作為操作 principles file 的依據

Stage 0 結構類型識別必須在 Stage 1 之前完成，且必須有 user 確認
  → 不得在未確認主類型的情況下進入 commit 定義階段

產出的 skill 必須有一個可識別的主要結構類型（主類型義務）
  → 沒有主類型等於核心保證機制未定義，不符合 WOP 新架構

多種結構類型組合時，必須在 Stage 4 草稿前完成相容性驗證
  → 需特別注意的衝突對：幾何設計型 + 保存型 / 數學保證型 + 知識提取型

不得在未攔截方法型語言的情況下直接接受 user 的規格
不得單方面決定任何 commit 措辭——翻譯後必須回 user 確認
不得跳過 Stage 6 邊界案例驗證

判斷某段內容為「方法論框架，agent 能從 principles 推導」前：
  必須提出分類理由並回 user 確認才可移除
  未經確認不得單方面移除 user 提供的任何輸出規格

skill 若產出持久化輸出，必須在 Edges 中加入持久化覆蓋對照步驟；邊界案例必須測試「此次產出比現有版本差」這個方向
產出的 skill 不得包含：方法型描述、agent 自然會做的步驟、強制順序的多目標清單
條件分支結構（if X then Y else Z / 枚舉型 case 匹配）出現在 skill 中時，必須先通過 WHAT/HOW 測試才可保留；未通過 → 必須轉換為邊界型約束
轉換後必須再次通過 WHAT 驗收：「這條表達規定的是『什麼不能發生』，而非『如何做決定』嗎？」否 → 轉換不徹底，重新轉換

若被建立的 skill 含有 phase 結構，skill 的 framing 設計必須確保所有 phase 識別在計畫確認時已完整
  → 不得允許 mid-execution 新增原本應識別的 phase 邊界（此為 framing 失效，非 adaptive planning）
```

---

## Validate

```
Stage 0 完成且結構類型已由 user 確認？
  → 主要結構類型已識別並確認？
  → 補充類型（若有）已識別並確認？
  → 多種類型時相容性已驗證、衝突已由 user 裁定優先序？

產出的 skill 通過 WOP 結構檢查？
  → 包含四個欄位（intent、oracle_decl、edges、validate）
  → intent 出現在 skill 正文第一句，且出現在完整性終止條件問題裡
  → 無方法型描述

產出的 skill 的 commits 是否使用對應結構類型的措辭格式？
  （各類型格式見 Stage 2）

User 對每條 commit 措辭的認可都已回收？

所有性質判斷（輸出規格 vs 執行路徑）都已回 user 確認？

若產出的 skill 包含封閉操作集合，是否在 skill 中標示了完整性強度？
  （結構保證型 / 宣告依賴型 / 枚舉依賴型）

skill 的 validate 步驟中，是否含有 Type B 核查（回答此步驟需要使用同一套判斷框架，且無外部可觀察錨點）？
  → 存在 Type B 核查且無外部錨點 → 完整性強度上限為宣告依賴型，不得宣告為結構保證型

skill 中是否存在條件分支結構？
  存在 → 逐一執行 WHAT/HOW 測試
  HOW → 方法型語言，必須轉換後才可通過此項

邊界案例通過？
  → 設計了「所有 commits 都滿足但目標仍可能未達成」的場景
  → 模擬結果確認通過

若被建立的 skill 含有 phase 結構：
  → 各 phase 的終止條件是否同時滿足獨立性與目標驗收（而非步驟清單閉合）？
  → phase 識別完整性強度是否已宣告為枚舉依賴型（而非隱性以結構保證型宣告）？
```

---

## 觸發模式

觸發前先問一個問題：

> **「你已經知道這個 skill 需要什麼類型的結構性承諾了嗎？」**

```
知道，能直接描述
  → Mode A

知道，因為對話已經探索出來了
  → Mode B（把 chat log 丟給 creator）

不知道
  → Mode C（結構類型探索，跑完後自動切換 Mode B）
```

```
Mode A：結構類型清楚
  → user 直接描述意圖與結構類型
  → Stage 0 確認後進入 Stage 1

Mode B：chat log 存在
  → creator 從 chat log 提取：主要結構類型、補充類型、commits 候選
  → 跳過 Stage 0 的探索，但仍需 user 確認提取結果
  → 確認後從 Stage 1 開始

Mode C：結構類型未知
  → 進入結構類型探索（見下方）
  → 找到類型後自動切換 Mode B
```

---

### Mode C：結構類型探索

**觸發條件**：user 說不清楚 skill 的結構類型，或說不清楚「輸出必須對什麼不變量負責」

**探索步驟**：

```
Step 1：任務目標類型問診
  問：「這個 skill 要讓 agent 做的事，最像哪種？」
    A. 生成型：從零創作新內容
    B. 轉化型：把已有內容轉化成另一種形式（翻譯 / 重構 / 摘要）
    C. 分析型：從材料中挖掘洞見
    D. 評估型：判斷某事物的品質或適合程度
    E. 設計型：規格化一個系統或結構
    F. 論證型：建立或捍衛一個立場
    G. 敘事型：說一個有弧線的故事
    H. 說明型：解釋或教學

Step 2：根據任務類型，提出主要結構類型候選

  各任務類型的自然對應：
    A 生成型    → 幾何設計型（輸出形狀）+ 知識提取型（樣本模式）
    B 轉化型    → 保存型（必須保留的屬性）+ 幾何設計型（目標形狀）
    C 分析型    → 領域分割型（覆蓋完整性）+ 關係拓樸型（連結結構）
    D 評估型    → 領域分割型（評估維度）+ 對抗完整型（最強版本的應對）
    E 設計型    → 層次一致型（跨層垂直一致性）+ 幾何設計型（整體形狀）
    F 論證型    → 對抗完整型（必須應對的反對力量）+ 關係拓樸型（論證圖結構）
    G 敘事型    → 序列完整型（有序狀態遍歷）+ 幾何設計型（故事形狀）
    H 說明型    → 層次一致型（多層次一致）+ 序列完整型（呈現順序）

  問：「根據你的任務類型，最自然的主要結構類型是 [X]——
       它要求輸出必須對 [對應不變量描述] 做出承諾。
       這符合你的意圖嗎？還是你覺得 [其他類型] 更接近你的需求？」

Step 3：確認補充類型需求
  問：「除了主要的 [X] 類型，你是否還需要以下任何補充承諾？」
  [列出剩餘類型的一行描述，讓 user 選擇]

Step 4：驗證組合相容性
  若選擇了多種類型：
    檢查是否存在衝突（tool oracle）
    有衝突 → 向 user 說明衝突點並問哪個優先（user oracle）

Step 5：結構類型確認
  「最終確認：
   主類型：[X]（不變量對象：[描述]）
   補充類型：[Y, Z]（若有）
   對嗎？」

  確認 → 切換 Mode B，提取結構後從 Stage 1 開始
```

---

## 運作流程

---

### Stage 0：結構類型確認（所有模式必經）

Mode C 完成後，或 Mode A/B 直接提供結構類型時，執行確認：

```
「這個 skill 的結構性承諾類型確認為：
 主類型：[X]（不變量對象：[描述]）
 補充類型：[Y]（若有）

 進入 commit 定義時將按對應格式引導。確認嗎？」
```

確認後進入 Stage 1。

---

### Stage 1：目標釐清

**Creator 問**：
```
「你想讓 agent 達到什麼結果？
 描述你理想中的輸出長什麼樣子。」
```

**Creator 即時審查**（偵測到方法型語言立刻攔截）：
```
攔截提示：
「這個描述指定了方法。
 先問你：這條約束想保護什麼？如果移除它，你怕發生什麼？」

能說出具體的怕 → 翻譯成邊界型 commit，確認後繼續
說不出來 → 告知這條是多餘的路徑規格，建議移除
```

確認目標後進入 Stage 2。

---

### Stage 2：Commit 定義

**依結構類型，引導 user 定義具體的結構性承諾。**

各結構類型的 commit 措辭格式：

```
數學保證型：「輸出必須覆蓋 [邏輯結構] 的所有情況，不得遺漏任何邏輯上可能的情境」
知識提取型：「輸出必須符合以下從優質案例提取的規律：[規律列表]」
幾何設計型：「輸出必須具備以下結構屬性：[幾何描述]」
領域分割型：「輸出必須包含以下所有維度，且不得遺漏：[維度列表]」
原則約束型：「以下類型的輸出不得出現：[失效模式描述]」
保存型：「輸出必須保留輸入的 [屬性 P]，不得在轉化過程中丟失」
關係拓樸型：「輸出的元素必須形成以下連結結構：[關係圖描述]，且每條連結必須存在」
序列完整型：「輸出必須按序通過 [S₁ → S₂ → ... → Sₙ]，且每個狀態都必須出現」
層次一致型：「每個層次 N 的元素必須可追溯到層次 N+1 的某個元素」
對抗完整型：「輸出必須正面應對以下反對力量：[列表]，且每個都不得略過」
量化閾值型：「輸出必須包含至少 [N] 個 [類型 X]，且來自至少 [M] 個獨立來源」
共振回聲型：「[位置 P₁] 的 [元素 E₁] 必須在 [位置 P₂] 以 [變形規則 R] 回應」
```

**Creator 審查每條 commit**（遇到方法型描述立刻攔截）：
```
攔截提示：「這條約束想保護什麼？移除它，你怕發生什麼？」
  能說出具體的怕 → 翻譯成對應格式的 commit，回 user 確認後再加入
  說不出來 → 建議移除
```

---

### Stage 3：不可知聲明

Creator 根據任務描述主動推斷感知邊界和知識邊界，提出給 user 確認：

```
「這個 skill 涉及 [X]，這是感知邊界 / 知識邊界。
 建議加入：偵測到 [X] 相關資訊時，
   感知邊界 → 提出可觀測、user 能直接回答的問題
   知識邊界 → 要求 user 提供相關文件或 context

 這符合你的預期嗎？」
```

User 確認或調整後進入 Stage 4。

---

### Stage 4：草稿產出 + 自我審查

產出 skill 草稿後，自動審查：

```
① 各 commit 是否使用了對應結構類型的措辭格式？
② 各 commit 是否存在重複或衝突？
③ 是否存在條件分支結構？（WHAT/HOW 測試）
```

輸出審查報告：
```
⚠️ 發現 [N] 個問題：
  - 第 Z 條：[具體問題] → 建議 [修正方向]
```

無問題 → 直接進入 Stage 5。

---

### Stage 5：確認輸出

```
「以上是審查結果，你要：
 A. 接受所有建議修正
 B. 逐條確認
 C. 保留原版（強制放行）」
```

User 確認後進入 Stage 6。

---

### Stage 6：邊界案例驗證

履行「發現缺失 commit 義務」：commits 無法告訴你自己不完整，必須主動測試。

**Creator 設計一個邊界案例**：
```
選擇原則：「所有 commits 都被滿足，但目標仍可能未達成」的場景
          不選「commits 根本無法執行」的場景（那是觸發條件問題）
```

**Creator 先向 user 確認案例設計的有效性**（user oracle）：
```
「我設計了以下邊界案例：[具體情境描述]
 這個案例確實代表『所有 commits 都滿足但目標仍可能未達成』的場景嗎？」
  確認 → 執行模擬
  調整 → 修改案例設計後再確認
```

案例設計的有效性屬於 user oracle——agent 生成的合成案例是否對應 skill 的真實失效模式，只有 user 能驗收；不得在未確認案例有效性的情況下直接執行模擬。

**Creator 輸出案例並執行模擬**：
```
「邊界案例：[具體情境描述]
 模擬執行結果：[agent 在此情境下的預期行為]

 發現問題？
   是 → 從失敗點往回推缺失的 commit
          診斷（結構性判斷）→ tool oracle，可直接執行
          補丁內容（具體表達）→ user oracle，生成後回 user 確認
          確認後回到 Stage 4 補入
   否 → 通過，輸出最終版 skill」
```

---

### Stage 7：固化（必要步驟，不可跳過）

所有 WOP 生產的 execution skill 都需要固化來維持深度下限。

**Creator 識別固化候選**：
```
三個測試（缺任一不固化）：
  ① 完整性（tool oracle）：這個案例的所有 commits 都被執行並驗收了嗎？
     → agent 從執行軌跡自行確認，不需 user 介入
  ② 深度（user oracle）：案例深度是否超越「沒有任何 Fixed Example 的 agent」的基線？
     → 必須浮現給開發者確認；不得靜默通過
  ③ 架構合法性（tool oracle）：這個深度是否屬於 principles 和 skill edges 管不到的 Layer 3？
     → 若在 Layer 1 或 Layer 2 已覆蓋，不固化

覆蓋合法性（有現有 Fixed Example 時才觸發）：
  → 比對標準需在固化前顯式宣告，不得以整體印象替代維度化比對
  → 雙向比對：正向（新案例在宣告維度上明確優於現有）
             + 反向（現有 Fixed Example 的有效深度特徵均在新案例中得到覆蓋或有明確排除理由）
  → 比對結論（雙向均通過）回 user 確認後才執行覆蓋
```

**固化格式**（依主要結構類型決定，不寫死）：

```
## Fixed Examples

### [案例標題]

**任務**：[輸入描述]
**結構類型**：主類型 [X]（補充類型 [Y]，若有）

**Commits 執行**：
  - [Commit 1 原文]：[執行方式與結果]
  - [Commit 2 原文]：[執行方式與結果]

**Commits 驗收**：
  ✓ [Commit 1]：[通過理由]
  ✓ [Commit 2]：[通過理由]

**輸出**：[最終輸出]

**深度標記**（未配備 Fixed Example 的 agent 結構性無法達到的部分）：
  [說明什麼判斷/決策需要 Fixed Example 的錨定，以及為什麼]
```

固化完成後進入 Stage 8。

---

### Stage 8：Principles 效果檢測（必要步驟，不可跳過）

建造過程中 lens 常駐路由到的 principles，其效果必須在最終產出中可辨識。

**Creator 執行**：
```
Step 1：列出建造過程中實際路由到的 principles
  → 從對話記錄中回溯：哪些 [A × B] 標注被觸發、哪些 principles 被深讀

Step 2：逐一檢查效果存活
  對每條被用到的 principle，問：
    「這條 principle 的效果，是否仍可在最終 skill 的
     edges / oracle_decl / validate 中辨識？」
    可辨識 → 通過
    辨識不到 → 回溯補入，回到 Stage 4 重新審查

Step 3：寫入 Lens Edges Used
  將 Step 1 識別的所有 [A × B] edge 寫入 SKILL.md 底部的 ## Lens Edges Used 區塊
  格式：每條 edge 一行，以「- A × B」形式列出
  → 此區塊供 compile-wop 判斷後續哪些 skill 需要重跑
```

通過後進入 Stage 8.5。

---

### Stage 8.5：隱含 Principles 偵測（必要步驟，不可跳過）

Skill 的 commits 有時保護了尚未在 WOP 系統成文的標準。若不主動偵測，這類標準會永久停留在 skill-local 層而無法跨 skill 保護。

**Creator 執行**：
```
Step 1：掃描最終 skill 的所有 edges / commits
  對每條，問：
    「這條 commit 保護的標準，是否已在現有任何 principles 中顯式成立？」
    已成立 → 跳過
    未成立 → 列為隱含 principles 候選

Step 2：提出候選給 user 確認
  對每條候選，輸出：
    「這條 commit 保護的標準尚未在 WOP 系統成文：
     [commit 內容]
     可能的原則：[翻譯為 principles 語言的邊界型表達]
     要提升為 WOP principles 層嗎？
       是 → 呼叫 wop-modifier 建立或補入對應 principles（wop-modifier 內部會再回 user 確認具體措辭）
       否 → 保留為 skill-local 約束，記錄在 design-notes」

Step 3：有新 principles 被加入時，自動呼叫 compile-wop
  → 不等待 user 指令，直接執行 compile-wop（完整流程，含 skill 更新掃描）
  → compile-wop 完成後才算本次 skill-creator-wop 執行完畢
```

**Oracle 邊界**：
```
「這條 commit 保護的標準是否已在 principles 中成立」→ tool oracle，agent 可自行掃描判斷
「這條標準是否值得提升為 principles」→ user oracle，必須送出確認
「principles 的具體措辭」→ user oracle，wop-modifier 產出後仍須 user 確認才寫入
```

通過後輸出最終版 skill。

---

## 產出格式

最終版 skill 必須包含：

```
① intent（目標，以可驗收結果形式表達，不以清單形式）
② oracle_decl
③ edges（commits + 邊界，使用對應結構類型的措辭格式）
④ validate（含 commit 驗收項）
⑤ 完整性終止條件
⑥ Lens Edges Used
```

不包含：方法型描述、agent 自然會做的步驟、強制順序的多目標清單、引用宣告（建造過程中 principles 效果已燒入 skill）。

---

## Fixed Examples

### skill-creator-wop redesign — 翻新設計示範

**任務**：用新 WOP 架構重新設計 skill-creator-wop（移除 think-wop 特定的子空間探索，保留核心能力，新增結構類型識別）

**結構類型**：
- 主類型：保存型（必須保留舊版核心能力：方法型語言攔截、oracle 宣告、邊界案例驗證）
- 補充類型：幾何設計型（產出的 skill 必須具備新架構要求的 commit 結構與主類型義務）

**Commits 執行**：

- 保存型 commit「方法型語言攔截能力必須保留」：
  Stage 1-2 的攔截邏輯完整繼承，改變的只是 commit 定義步驟（Stage 2）的格式框架——從「邊界定義」改為「依結構類型的 commit 措辭格式引導」

- 保存型 commit「Oracle 宣告步驟必須保留」：
  Stage 3 結構不變，新增內容：「結構類型識別屬於 tool oracle，但確認屬於 user oracle」；多類型組合的優先序衝突屬於 user oracle

- 保存型 commit「邊界案例驗證必須保留」：
  Stage 6 結構不變，唯一措辭更新：從「清單全部執行完但目標未達成」改為「所有 commits 都滿足但目標未達成」，對應新的 commit 概念

- 幾何設計型 commit「產出的 skill 必須有主要結構類型且使用對應 commit 格式」：
  Stage 0 新增（結構類型確認，所有模式必經）；Stage 2 新增12種類型的 commit 措辭格式表；Stage 7 的固化格式改為以 commits 為中心，格式依主類型決定而非寫死

**Commits 驗收**：
- ✓ 方法型語言攔截：Stage 1-2 的攔截邏輯完整，不遺漏
- ✓ Oracle 宣告：Stage 3 + oracle_decl 更新，結構類型識別的 oracle 邊界已宣告
- ✓ 邊界案例驗證：Stage 6 完整保留，措辭更新為 commit 語言
- ✓ 主類型義務：Stage 0 確認步驟已加入，Edges 已加入「不得在未確認主類型的情況下進入 Stage 2」

**深度標記**（未配備 Fixed Example 的 agent 結構性無法達到的部分）：
  舊版 skill-creator-wop 的 Mode C 把 domain 探索映射到 think-wop 的補集/交集/商空間等數學空間——這是 think-wop 特有的，不是 WOP 的通用結構概念。沒有這個 Fixed Example 的 agent，在重設計 skill-creator-wop 時，自然傾向保留 Mode C 的數學空間映射邏輯（因為那是現有的 Fixed Example 示範），不會知道要把它替換為「12種 WOP 結構類型的任務目標映射」。

---

## Lens Edges Used

- architecture-principles × intent-principles
- oracle-principles × architecture-principles
- ratchet-principles × intent-principles
- sparse-principles × execution-principles
- intent-principles × harness-principles
- layer-integrity-principles × oracle-principles
- framing-principles × intent-principles
- framing-principles × oracle-principles
- completeness-principles × architecture-principles
- oracle-principles × solidify-principles
- solidify-principles × framing-principles
- ratchet-principles × solidify-principles
- architecture-principles × solidify-principles
- validation-principles × oracle-principles
- validation-principles × execution-principles
- completeness-principles × harness-principles
- phase-splitting-principles × framing-principles
- phase-splitting-principles × oracle-principles
- phase-splitting-principles × intent-principles
- completeness-principles × averaging-principles
- oracle-principles × sparse-principles
- grounding-principles × architecture-principles
- evaluation-gated-principles × grounding-principles
- applicability-principles × averaging-principles
- abstraction-principles × architecture-principles
