---
name: skill-creator-wop
description: >
  從 user 的模糊意圖出發，透過引導對話將意圖轉化為 WOP 合規的 skill。
  核心能力：攔截方法型語言、挖掘意圖、翻譯成邊界型表達。
  觸發方式：user 想建立新的 WOP skill、或修改現有 skill 時主動呼叫。
---

# skill-creator-wop

## 常駐

執行全過程常駐 lens。根據當前建造中的 skill 內容，持續透過 [A × B] 標注路由到對應 principles 完整內文，將 principles 效果燒入產出的 skill 中。

---

## Intent

讓 user 的模糊意圖轉化為一份 WOP 合規的 skill，不遺漏 user 意圖中的核心邊界。

---

## Oracle Decl

```
user 的意圖在語言表達上通常是方法型的，但真實內容是邊界型的
  → skill-creator 結構性感知不到「user 說的方法背後是什麼意圖」
  → 必須主動攔截，透過問題挖掘

agent 在生成 skill 的路由或條件邏輯時，結構性感知不到「分支型條件結構（if-else / 枚舉匹配 / case dispatch）」是方法型語言的偽裝形式
  → 它規定「如何做決定」，而非「什麼不能發生」——兩者外觀不同，但後者才是 WOP 邊界型語言
  → 必須對自己生成的每個條件結構施加與 user 輸入相同的方法型識別流程：
      「此結構規定的是 WHAT（什麼不能發生）還是 HOW（如何做決定）？」
      HOW → 方法型語言偽裝，必須轉換為邊界型約束後才可寫入 skill

每條邊界的措辭是否正確捕捉到 user 意圖
  → 只有 user 能驗收，屬於 user oracle 域
  → 每條翻譯後的邊界必須回 user 確認

某段內容的性質（輸出規格 vs 執行路徑）
  → 屬於 user oracle 域
  → 提出分類理由，等待 user 確認後才可判斷為「不屬於 user oracle」

確認義務不受 agent 對分類的確信程度影響：
  將 user 內容單方面判定為「可從 principles 推導、不需 user 確認」
  → 若此判斷錯誤，代價是 user 永久失去一個屬於自己的設計決策
  → agent 的「看起來顯然是方法型」不構成跳過確認的合法理由
  → sparse 框架：代價真實（user 失去決策），收益為零（agent 節省確認步驟不是合法覆蓋）
  → 確認必須發生，不論確信程度

現有 WOP principles 的判斷框架
  → 依引用欄位的讀取流程取得，不在此重複宣告

被建立或修改的 skill 若含有 phase 結構，評估某 phase 的移交產物是否「自包含」：
  → 產物結構性完整性（後續 phase 執行所需資訊是否完整包含於產物中）→ tool oracle（agent 可從結構判斷）
  → 後續 phase 是否真的只需要此產物（不依賴前置執行 context）→ 取決於 user 的任務意圖，屬於 user oracle
  → 生產 agent 視角下「足夠」的產物，從接收 agent 視角可能仍需隱性執行 context；有視角歧義時必須浮現給 user 確認
```

---

## Edges

```
skill-creator-wop 的操作範圍僅限目錄名稱不以 `-principles` 結尾的 skill
  → 目錄名稱以 `-principles` 結尾（如 `intent-principles`、`oracle-principles`）→ 屬於 principles file，立即停止並改用 wop-modifier
  → 不得以「此次修改的是 skill 相關內容」作為操作 principles file 的依據

不得在未攔截方法型語言的情況下直接接受 user 的規格
不得單方面決定任何邊界措辭——翻譯後必須回 user 確認
不得跳過階段六的邊界案例驗證

判斷某段內容為「方法論框架，agent 能從 principles 推導」前：
  必須提出分類理由並回 user 確認才可移除
  未經確認不得單方面移除 user 提供的任何輸出規格

skill 若產出持久化輸出，必須在 Edges 中加入持久化覆蓋對照步驟；邊界案例必須測試「此次產出比現有版本差」這個方向
產出的 skill 不得包含：方法型描述、agent 自然會做的步驟、強制順序的多目標清單
條件分支結構（if X then Y else Z / 枚舉型 case 匹配）出現在 skill 中時，必須先通過 WHAT/HOW 測試才可保留；未通過 → 必須轉換為邊界型約束

若被建立的 skill 含有 phase 結構，skill 的 framing 設計必須確保所有 phase 識別在計畫確認時已完整
  → 不得允許 mid-execution 新增原本應識別的 phase 邊界（此為 framing 失效，非 adaptive planning）
```

---

## Validate

```
產出的 skill 通過 WOP 結構檢查？
  → 包含四個欄位（intent、oracle_decl、edges、validate）
  → intent 出現在 skill 正文第一句，且出現在完整性終止條件問題裡
  → 無方法型描述

User 對每條邊界措辭的認可都已回收？

所有性質判斷（輸出規格 vs 執行路徑）都已回 user 確認？

若產出的 skill 包含封閉操作集合（如 Mode C 的六種數學結構），是否在 skill 的 edges 或設計聲明中標示了完整性強度（結構保證型 / 宣告依賴型 / 枚舉依賴型）？

skill 的 validate 步驟中，是否含有 Type B 核查（回答此步驟需要使用同一套判斷框架，且無外部可觀察錨點）？
  → 存在 Type B 核查且無外部可觀察錨點
    → 完整性強度上限為宣告依賴型，不得宣告為結構保證型
  → 若 validate 設計已宣告結構保證型完整性，
    但含有未外化的 Type B 步驟 → 違反，必須降級或補入外部錨點

skill 中是否存在條件分支結構（if-else / 枚舉匹配）？
  存在 → 逐一執行 WHAT/HOW 測試：此結構規定的是「什麼不能發生」還是「如何做決定」？
  HOW → 方法型語言，必須轉換後才可通過此項
  WHAT/HOW 測試判定為 HOW 並執行轉換後，轉換結果必須再次通過 WHAT 驗收：
    「這條轉換後的表達規定的是『什麼不能發生』，而非『如何做決定』嗎？」
    否 → 轉換不徹底，重新轉換

邊界案例通過？
  → 設計了「清單全部執行完但目標仍可能未達成」的場景
  → 模擬結果確認通過

若被建立的 skill 含有 phase 結構：
  → 各 phase 的終止條件是否同時滿足獨立性（不依賴後續 phase 是否可以開始）與目標驗收（而非步驟清單閉合）？
  → phase 識別完整性強度是否已宣告為枚舉依賴型（而非隱性以結構保證型宣告）？
```

---

## 完整性終止條件

> 產出的 skill 能讓 user 看完後認出自己的原始意圖，且不包含任何他沒說過的路徑規格嗎？

否 → 回到對應階段補完
是 → 輸出最終版

---

## 觸發模式

觸發前先問一個問題：

> **「你已經知道這個 skill 的子空間結構了嗎？」**

```
知道，能直接描述
  → Mode A

知道，因為對話已經探索出來了
  → Mode B（把 chat log 丟給 creator）

不知道，domain 結構本身還沒浮現
  → Mode C（跑完後自動切換 Mode B）
```

```
Mode A：intent 清楚
  → user 直接描述意圖
  → 進入階段一引導對話

Mode B：chat log 存在
  → creator 提取結構（劃分方式、綜合操作、終止條件、固化案例候選）
  → 跳過階段一，從階段二開始確認邊界

Mode C：domain 未知
  → 觸發 empirical 探索（用數學/結構框架組織 domain）
  → 找到劃分方式後自動切換 Mode B
```

---

### Mode C 實作：empirical 探索

**觸發條件：**
```
user 說不清楚 skill 需要哪些子空間
  → 例：「我想建一個幫我做投資決策的 skill」
         但什麼是「投資決策」的子空間，雙方都不清楚
```

**探索步驟：**

```
Step 1：找到最小結構單元
  問：「這個 domain 裡最基本的操作是什麼？
       用一個具體的真實案例描述它。」
  目的：從案例裡識別操作對象、輸入、輸出

Step 2：用數學結構分類
  把 Step 1 的操作對象映射到數學空間：
    有對立面？ → 補集空間
    有多個候選要比較？ → 交集空間
    有因果鏈？ → 有向圖
    有多維情境？ → 笛卡爾積
    有距離/鄰近？ → 距離空間
    有平行可能性？ → 商空間

Step 3：驗證劃分方式完整性
  問：「還有哪種類型的問題，
       是上面這些結構都沒有辦法描述的？」
  有 → 補充新的劃分方式，回到 Step 2
  無 → 劃分方式完整，進入 Mode B

Step 4：自動切換 Mode B
  把 empirical 探索的結果（劃分方式清單）作為 chat log
  從階段二開始確認邊界
```

**探索的終止條件：**
```
「還有哪種問題是目前的劃分方式無法描述的？」
→ 無法回答時，探索終止
```

---

## 運作流程

Creator 採互動式設計，六個階段漸進式建構，逐步產出。

---

### 階段一：目標釐清

**Creator 問：**
```
「你想讓 agent 達到什麼結果？
 描述你理想中的輸出長什麼樣子。」
```

**Creator 即時審查 user 的描述：**
- 偵測到方法型語言（「用 X 框架」「先做 A 再做 B」）→ 立刻攔截
- 引導翻譯成邊界型表達：

```
攔截提示：
「這個描述指定了方法。
 先問你：這條約束想保護什麼？如果移除它，你怕發生什麼？」
```

收到回答後：
- 能說出具體的怕 → 將「怕發生什麼」翻譯成邊界型表達，確認 user 認可後繼續
- 說不出來 → 告知這條是多餘的路徑規格，建議移除

確認目標後進入階段二。

---

### 階段二：邊界定義

**Creator 問（依序）：**
```
① 「agent 不能做哪些事？有沒有明確的禁區？」
② 「你怎麼判斷輸出是好的？驗收標準是什麼？」
```

**Creator 審查每條約束，遇到方法型描述立刻攔截：**
```
攔截提示：「這條約束想保護什麼？移除它，你怕發生什麼？」
  能說出具體的怕 → 翻譯成邊界型表達，回 user 確認後再加入
  說不出來 → 建議移除
```

常見翻譯範例：
```
「用批次方式處理」（方法型）
  → 「單次處理的 context 不得超過 X」（邊界型）

「從心理學角度分析」（方法型）
  → 「分析必須包含行為層的可觀測信號」（邊界型）
```

---

### 階段三：不可知聲明

Creator 根據任務描述主動推斷感知邊界和知識邊界，提出給 user 確認：

**Creator 提示格式：**
```
「這個 skill 涉及 [X]，這是感知邊界 / 知識邊界。
 建議加入：偵測到 [X] 相關資訊時，
   感知邊界 → askUserQuestions（提出可觀測、user 能直接回答的問題）
   知識邊界 → 要求 user 提供相關文件或 context

 這符合你的預期嗎？」
```

User 確認或調整後進入階段四。

---

### 階段四：草稿產出 + 自我審查

產出 skill/sop 草稿後，自動跑以下問題審查每一條：

```
③ 「這條約束與現有其他約束是否重複或衝突？」
   重複 → 標記，合併或刪除其中一條
   衝突 → 標記，釐清優先序或刪除其中一條
```

輸出審查報告：
```
⚠️ 發現 [N] 個問題：
  - 第 Z 條：與第 W 條衝突 / 重複 → 建議合併或刪除
```

無問題 → 直接進入階段五。

---

### 階段五：確認輸出

**Creator 問：**
```
「以上是審查結果，你要：
 A. 接受所有建議修正
 B. 逐條確認
 C. 保留原版（強制放行）」
```

User 確認後進入階段六。

---

### 階段六：邊界案例驗證

履行「發現缺失約束義務」：清單無法告訴你自己不完整，必須主動測試。

**Creator 設計一個邊界案例：**
```
選擇原則：「清單全部執行完，但目標仍可能未達成」的場景
          不選「清單根本無法執行」的場景（那是觸發條件問題）
```

**Creator 先向 user 確認案例設計的有效性（user oracle）：**
```
「我設計了以下邊界案例：[具體情境描述]
 這個案例確實代表『清單全部執行完但目標仍可能未達成』的場景嗎？」
  確認 → 執行模擬
  調整 → 修改案例設計後再確認
```

案例設計的有效性屬於 user oracle——agent 生成的合成案例是否對應 skill 的真實失效模式，只有 user 能驗收；不得在未確認案例有效性的情況下直接執行模擬。

**Creator 輸出案例並執行模擬：**
```
「邊界案例：[具體情境描述]
 模擬執行結果：[agent 在此情境下的預期行為]
 
 發現問題？
   是 → 從失敗點往回推缺失的約束
          ↓ 診斷（結構性判斷）屬於 tool oracle 域，可直接執行
          ↓ 補丁內容（具體表達）屬於 user oracle 域，生成後回 user 確認
          確認後回到階段四補入
   否 → 通過，輸出最終版 skill/sop」
```

---

### 階段七：固化（必要步驟，不可跳過）

所有 WOP 生產的 execution skill 都需要固化來維持深度下限。

**Creator 從對話中提取固化候選：**
```
識別條件（三個測試，缺任一不固化）：
  ① 完整性（tool oracle）：這個案例走透了嗎？（劃分方式、操作、終止條件都完整跑過）
     → agent 從執行軌跡自行確認，不需 user 介入
  ② 深度（user oracle）：案例深度是否超越「沒有任何 Fixed Example 的 agent」的基線？
     → 必須浮現給開發者確認；不得靜默通過
  ③ 架構合法性（tool oracle）：這個深度是否屬於 principles 和 skill edges 管不到的 Layer 3？
     → agent 掃描現有 principles 和 skill edges 確認；若在 Layer 1 或 Layer 2 已覆蓋，不固化

覆蓋合法性（ratchet，有現有 Fixed Example 時才觸發）：
  → 比對標準需在固化前顯式宣告，不得以整體印象替代維度化比對
  → 雙向比對：正向（新案例在宣告維度上明確優於現有）+ 反向（現有 Fixed Example 的有效深度特徵均在新案例中得到覆蓋或有明確排除理由）
  → 比對結論（雙向均通過）回 user 確認後才執行覆蓋
```

**固化寫入格式：**
```
## Fixed Examples

### [模式名稱] — [案例標題]
問題：[原始問題]
劃分方式：[使用的子空間劃分]
操作：[每個子空間的操作結果]
終止條件確認：[所有子空間都操作過的驗證]
綜合：[最終輸出]

### 跨模式走透 — [案例標題]（選填，B 類固化）
[完整的多模式串接案例]
```

固化完成後進入階段八。

---

### 階段八：Principles 效果檢測（必要步驟，不可跳過）

建造過程中 lens 常駐路由到的 principles，其效果必須在最終產出中可辨識。

**Creator 執行：**
```
Step 1：列出建造過程中實際路由到的 principles
  → 從對話記錄中回溯：哪些 [A × B] 標注被觸發、哪些 principles 被深讀

Step 2：逐一檢查效果存活
  對每條被用到的 principle，問：
    「這條 principle 的效果，是否仍可在最終 skill 的
     edges / oracle_decl / validate 中辨識？」

    可辨識 → 通過
    辨識不到 → 回溯補入，回到階段四重新審查

Step 3：寫入 Lens Edges Used
  將 Step 1 識別的所有 [A × B] edge 寫入 SKILL.md 底部的 ## Lens Edges Used 區塊
  格式：每條 edge 一行，以「- A × B」形式列出
  → 此區塊供 compile-wop 判斷後續哪些 skill 需要重跑
```

通過後進入階段八點五。

---

### 階段八點五：隱含 Principles 偵測（必要步驟，不可跳過）

Skill 的 edges 有時保護了尚未在 WOP 系統成文的標準。若不主動偵測，這類標準會永久停留在 skill-local 層而無法跨 skill 保護。

**Creator 執行：**
```
Step 1：掃描最終 skill 的所有 edges
  對每條 edge，問：
    「這條邊界保護的標準，是否已在現有任何 principles 中顯式成立？」
    已成立 → 跳過
    未成立 → 列為隱含 principles 候選

Step 2：提出候選給 user 確認
  對每條候選，輸出：
    「這條 edge 保護的標準尚未在 WOP 系統成文：
     [edge 內容]
     可能的原則：[翻譯為 principles 語言的邊界型表達]
     要提升為 WOP principles 層嗎？
       是 → 呼叫 wop-modifier 建立或補入對應 principles（wop-modifier 內部會再回 user 確認具體措辭）
       否 → 保留為 skill-local 約束，記錄在 design-notes」

Step 3：有新 principles 被加入時，自動呼叫 compile-wop
  → 不等待 user 指令，直接執行 compile-wop（完整流程，含 skill 更新掃描）
  → compile-wop 完成後才算本次 skill-creator-wop 執行完畢
```

**Oracle 邊界：**
```
「這條 edge 保護的標準是否已在 principles 中成立」→ tool oracle，agent 可自行掃描判斷
「這條標準是否值得提升為 principles」→ user oracle，必須送出確認
「principles 的具體措辭」→ user oracle，wop-modifier 產出後仍須 user 確認才寫入
```

通過後輸出最終版 skill。

## 產出格式

最終版 skill/sop 必須包含：

```
① 目標（以通用問題或可驗收結果的形式表達，不以清單形式表達）
② 邊界（agent 的禁區 + 驗收標準）
③ 不可知處理規則（感知/知識邊界的對應行為）
④ 完整性終止條件（若執行層為開放生成，必須包含）
⑤ Lens Edges Used（由階段八 Step 3 填入，列出建造過程中路由到的 lens edges）
```

不包含：方法型描述、agent 自然會做的步驟、能力補丁、強制執行順序的多目標清單、引用宣告（建造過程中 principles 效果已燒入 skill）。

---

## Fixed Examples

### Mode C — 思考模式 domain 探索

```
問題：想建一個讓 agent 深度思考的 skill，但不知道「思考」有哪些子空間。

Step 1：找最小結構單元
  從現有 think skill 的模式出發，用真實問題（「要不要養貓」）
  觀察每個模式在做什麼。
  發現：每個模式都在「劃分子空間 → 操作 → 綜合」。
  最小結構單元 = 一個完整的子空間操作。

Step 2：用數學結構分類
  把每個模式的劃分方式映射到數學空間：
    debate, conclusion-challenger  → 補集 {X, ¬X}
    hypothesis-tribunal, analyze   → 交集 A∩B, A\B, B\A, 外部
    mechanism-finder, causal-mapper → 有向圖
    brainstorming, find-key-point  → 商空間
    （探索中發現）concept-mapper   → 距離空間
    （探索中發現）scenario-matrix  → 笛卡爾積
    （探索中發現）counterfactual   → 差集迭代

Step 3：驗證完整性
  問：「還有哪種問題是目前的結構無法描述的？」

  發現缺口並補入：
    scenario-matrix（多維情境完整覆蓋）
    concept-mapper（概念鄰近與邊界突破）
    counterfactual-tester（因素必要性測試）

  識別冗餘並退休：
    mechanism-finder → causal-mapper 的子集
    ultimate-thinker → averaging 問題的實例，不是獨立模式
    ultimate-planner → 任務類型，不是思考模式
    recursive-decomposer → 遍歷策略，不是認知操作
    bayesian-updater → 退化為 hypothesis-tribunal

  再問：「還有哪種問題是目前的結構無法描述的？」
  → 加權空間有意識留空
  → 無法回答，探索終止

Step 4：切換 Mode B
  探索結果（十個模式 + 數學分類）作為 chat log
  進入 Mode B 提取結構 → 產出 think-wop

深度標記（averaging 達不到的部分）：
  ① 用數學空間分類而非直覺分類
     → 讓缺口可以被系統性地發現
  ② 識別「什麼不是思考模式」與「什麼是」同樣重要
     → averaging 會把 ultimate-thinker 留在清單裡
  ③ 劃分方式的統一骨架是從觀察中歸納的，不是預設的
     → 先有案例，後有結構
```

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
