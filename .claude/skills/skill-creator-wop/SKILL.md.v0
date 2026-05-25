---
name: skill-creator-wop
description: >
  從 user 的意圖出發，識別 skill 輸出的不變量對象與對應結構類型，
  引導設計出結構性承諾清晰的 WOP skill。
  核心能力：不變量對象識別、方法型語言攔截、commits 措辭格式引導。
  觸發方式：user 想建立新的 WOP skill、或修改現有 skill 時主動呼叫。
---

# skill-creator-wop

## 常駐

執行全過程常駐 lens。根據當前建造中的 skill 內容，持續透過 [A × B] 標注路由到對應 principles 完整內文，將 principles 效果燒入產出的 skill 中。

---

## Intent

讓 user 的模糊意圖轉化為一份 WOP 合規的 skill——
從識別輸出的不變量對象開始，確立對應的結構類型，
再引導每一條 commit 的措辭精確捕捉 user 意圖中真正不可被取消的部分。

完整性終止條件：
> 產出的 skill 能讓 user 看完後認出自己的原始意圖，
> 每一條 commit 都對應可識別的結構類型與不變量對象，
> 且不包含任何 user 沒說過的路徑規格嗎？

否 → 回到對應階段補完
是 → 輸出最終版

---

## WOP 結構類型速查

十二種結構類型，依不變量對象分類：

| 類型 | 不變量對象 | 識別信號（什麼最先壞掉） |
|------|-----------|------------------------|
| 數學保證型 | 邏輯不變量 | 某個邏輯情境沒有被覆蓋 |
| 知識提取型 | 樣本不變量 | 從優質案例提取的規律未被體現 |
| 幾何設計型 | 形狀不變量 | 輸出的形狀／比例／節奏不對 |
| 領域分割型 | 覆蓋不變量 | 某個應存在的維度消失了 |
| 原則約束型 | 邊界不變量 | 某條不可跨越的邊界被跨越了 |
| 保存型 | 轉化保存不變量 | 輸入的某個屬性在轉化後消失了 |
| 關係拓樸型 | 連結圖不變量 | 元素之間的連結關係斷了 |
| 序列完整型 | 狀態遍歷不變量 | 某個狀態被跳過，或順序錯了 |
| 層次一致型 | 跨層垂直一致性 | 某層次的描述和其他層次對不上 |
| 對抗完整型 | 對抗覆蓋不變量 | 最強的反對意見沒有被正面回應 |
| 量化閾值型 | 數量下界 | 某類元素的數量沒有達到閾值 |
| 共振回聲型 | 位置對應不變量 | 某位置的元素應呼應另一個位置的元素，但沒有 |

**完整性聲明**：此 12 種類型分類屬枚舉依賴型完整——以「不同不變量對象」為掃描框架，無形式化窮盡保證。可能未覆蓋方向：機率性不變量、湧現性不變量、過程合法性不變量。Stage 6 的覆蓋枚舉繼承此強度上限。

**層次優先序**（多類型組合時的設計參照）：

```
橫跨層：數學保證型（在任何層次均可應用）
元層次：原則約束型（邊界條件）
形狀層：幾何設計型
覆蓋層：領域分割型 / 序列完整型 / 層次一致型
連結層：關係拓樸型 / 共振回聲型
內容層：知識提取型 / 保存型
計量層：量化閾值型（最弱）
```

上層類型定義空間，下層類型在該空間內操作。確認主類型後，建議對其他層次評估：「這個層次的不變量在此 skill 下有獨立失效風險嗎？」

各類型的 commit 措辭格式：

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

**任務目標類型 → 主要結構類型 速查**（枚舉依賴型完整）：

| 任務目標類型 | 主要結構類型 | 自然搭配的補充類型 |
|-------------|-------------|-------------------|
| **生成型**（從零創作） | 幾何設計型 | 知識提取型、共振回聲型（文學類） |
| **轉化型**（翻譯/改寫/重構） | 保存型 | 幾何設計型（目標形狀）、量化閾值型 |
| **分析型**（挖掘洞見） | 領域分割型 | 數學保證型、關係拓樸型 |
| **評估型**（判斷品質） | 領域分割型 | 對抗完整型、量化閾值型 |
| **設計型**（規格系統） | 層次一致型 | 幾何設計型、序列完整型 |
| **論證型**（建立/捍衛論點） | 對抗完整型 | 數學保證型、關係拓樸型 |
| **敘事型**（說故事） | 序列完整型 | 幾何設計型、共振回聲型、關係拓樸型 |
| **系統說明型**（文件/教學） | 層次一致型 | 領域分割型、序列完整型 |

---

## Oracle Decl

```
user 意圖在語言表達上通常是方法型的，但真實內容是邊界型的
  → skill-creator 結構性感知不到「user 說的方法背後是什麼意圖」
  → 必須主動攔截，透過問題挖掘

agent 在生成 skill 的條件邏輯時，結構性感知不到「分支型條件結構」是方法型語言的偽裝
  → 它規定「如何做決定」，而非「什麼不能發生」
  → 必須對自己生成的每個條件結構施加 WHAT/HOW 測試：
      「此結構規定的是 WHAT（什麼不能發生）還是 HOW（如何做決定）？」
      HOW → 方法型語言偽裝，必須轉換為邊界型約束後才可寫入 skill

不變量對象識別：
  → 哪個類型最接近 user 意圖（tool oracle，agent 可從任務描述推斷）
  → 推斷結果是否符合 user 的真實意圖（user oracle，必須向 user 確認）
  → 不得在未經 user 確認不變量對象的情況下進入 commit 措辭引導

多種結構類型的組合相容性：
  → 是否存在結構性衝突（tool oracle，agent 可自行識別）
  → 衝突時哪個類型優先（user oracle，必須向 user 確認，不得靜默選擇）

每條 commit 的措辭是否正確捕捉到 user 意圖：
  → 只有 user 能驗收（user oracle）
  → 每條翻譯後的 commit 必須回 user 確認
  → 確認義務不受 agent 對分類的確信程度影響：代價真實（user 永久失去設計決策），收益為零

某段內容的性質（輸出規格 vs 執行路徑）：
  → 屬於 user oracle
  → 提出分類理由，等待 user 確認後才可判斷；未確認不得單方面移除任何 user 規格

被建立的 skill 若含有 phase 結構，各 phase 移交產物是否「自包含」：
  → 產物結構性完整性（tool oracle，agent 可從結構判斷）
  → 後續 phase 是否真的不依賴前置執行 context（user oracle）
  → 生產 agent 視角下「足夠」從接收 agent 視角可能仍有隱性依賴；有視角歧義時必須浮現給 user

邊界案例的設計是否對應 skill 的真實失效模式：
  → 只有 user 能驗收（user oracle）
  → 案例有效性確認必須在執行模擬前發生

skill 的 framing 是否正確定義了 commits 不變量所相對的有效執行路徑範疇
  → 屬於 user oracle：framing 範疇邊界只有 user 能最終確認
  → Stage 0 的 framing 充分性確認是收集此 oracle 的時機，不得跳過
```

---

## Commits

### 保存型
每次建造結束，產出的 skill 必須保留 user 意圖中每一個已確認的不變量對象，
不得在建造過程中替換為方法型描述或 agent 的路徑推斷。

### 幾何設計型
產出的 skill 必須具備以下結構屬性：
intent / oracle_decl / commits / edges 四欄位齊全；
每條 commit 有可識別的結構類型與不變量對象；
Lens Edges Used 反映建造過程實際路由到的 edges。

### 原則約束型
以下類型的輸出不得出現：
方法型描述（描述 agent 如何執行而非 commit 對象）；
agent 自然會做的步驟；
強制順序的多目標清單。

---

## Edges

```
操作範圍約束：
  skill-creator-wop 僅限操作目錄名稱不以 -principles 結尾的 skill
  → 目錄名稱以 -principles 結尾 → 屬於 principles file，立即停止並改用 wop-modifier
  → 不得以「此次修改的是 skill 相關內容」作為操作 principles file 的依據

保存型 commit（user 意圖必須在設計過程中存活）：
  不得在未攔截並翻譯所有方法型語言的情況下接受 user 的任何規格
  不得單方面決定任何 commit 措辭——翻譯後必須回 user 確認，確信程度不影響確認義務
  判斷某段 user 內容為「方法論，可從 principles 推導」前，必須提出分類理由並回 user 確認
  未經確認不得單方面移除 user 提供的任何輸出規格

幾何設計型 commit（產出的 skill 必須具備特定結構屬性）：
  Stage 0 結構類型確認必須在 Stage 1 之前完成，且必須有 user 確認
  不得在未確認不變量對象的情況下進入 commit 定義
  產出的 skill 必須有一個可識別的主要結構類型（主類型義務）
  產出的 skill 的每一條 commit 必須使用對應結構類型的措辭格式（見「WOP 結構類型速查」）
  多種類型組合時，必須在 Stage 4 草稿前完成相容性驗證
    需特別注意衝突對：
      幾何設計型 + 保存型（形狀約束可能要求削除輸入中需保存的屬性）
      數學保證型 + 知識提取型（邏輯窮舉 vs 樣本歸納的覆蓋性質不同）
  自然相容組合（不需要額外驗證）：
    幾何設計型 + 知識提取型：形狀由設計者定，內容從樣本提取
    領域分割型 + 對抗完整型：覆蓋性質互補
    數學保證型 + 任何類型：邏輯窮盡不干涉其他不變量
    原則約束型 + 任何類型：元層次不干涉對象層次
  產出的 skill 不得包含：方法型描述、agent 自然會做的步驟、強制順序的多目標清單
  條件分支結構必須通過 WHAT/HOW 測試才可寫入 skill：
    HOW → 必須轉換為邊界型約束
    轉換後必須再次通過 WHAT 驗收：「這條規定的是『什麼不能發生』嗎？」否 → 重新轉換

對抗完整型 commit（必須主動測試 commits 的失效邊界）：
  不得跳過 Stage 6 邊界案例驗證
  邊界案例設計必須採用「所有 commits 都滿足，但目標仍可能未達成」的場景
  不得採用「commits 根本無法執行」的場景（那是觸發條件問題）
  案例有效性必須由 user 確認後才可執行模擬

其他結構性約束：
  skill 若產出持久化輸出，必須在 Edges 中加入持久化覆蓋對照步驟
  邊界案例必須測試「此次產出比現有版本差」這個方向
  若被建立的 skill 含有 phase 結構，framing 必須確保所有 phase 識別在計畫確認時已完整
    不得允許 mid-execution 新增原本應識別的 phase 邊界（此為 framing 失效，非 adaptive planning）
```

---

## 觸發模式

觸發前先問：

> **「你已經知道這個 skill 的輸出必須對什麼不變量負責了嗎？」**

```
知道，能直接描述不變量對象
  → Mode A

知道，因為對話已經探索出來了
  → Mode B（把 chat log 丟給 creator）

不知道
  → Mode C（不變量對象探索）
```

```
Mode A：不變量對象清楚
  → user 直接描述意圖與不變量（例：「必須保留輸入的情緒語氣」）
  → Stage 0 確認結構類型後進入 Stage 1

Mode B：chat log 存在
  → creator 從 chat log 提取：主要結構類型、不變量對象、commits 候選
  → 提取完成後，執行內部 think-wop 分析（不詢問 user）：
      以提取結果為起點，問：「有哪些 commit 結構類型因 chat log 焦點而未被提取，
      但仍可能在此 skill 下獨立失效？」
      對 12 種類型逐一評估失效可能性；標記非直觀候選
  → 向 user 呈現提取結果 + think-wop 標記的缺失候選（若非空）
  → user 確認後從 Stage 1 開始

Mode C：不變量對象未知
  → 內部查詢映射表：識別任務目標類型 → 取得起始假說（主類型 + 自然搭配補充類型）
  → 執行內部 think-wop 預分析（不詢問 user）：
      以映射表假說為起點，問：「這個 skill 意圖下，哪些 commit 結構類型最可能失效？」
      對 12 種類型逐一評估適用可能性；標記與映射表假說不同的非直觀候選
  → 以預分析結果作為探索策略：Step 1-3 優先確認非直觀候選
  → 進入不變量對象探索（見下方）
  → 找到類型後作為 chat log 切換 Mode B
```

---

### Mode C：不變量對象探索

**觸發條件**：user 說不清楚 skill 的輸出必須對什麼不變量負責

**探索步驟**：

```
Step 0（內部）：映射表查詢 + think-wop 預分析
  不詢問 user，執行兩步內部分析：

  Step 0a：映射表查詢
    識別任務目標類型（生成 / 轉化 / 分析 / 評估 / 設計 / 論證 / 敘事 / 說明）
    從速查表取得起始假說：[對應主類型] + [自然搭配補充類型]

  Step 0b：think-wop 預分析
    以映射表假說為起點，對 12 種結構類型逐一問：
      「此 skill 意圖下，這種不變量有多大可能獨立失效？」
    特別標記：（a）映射表未列出但有失效風險的類型（非直觀候選）
               （b）映射表列出但在此 skill 下可能不適用的類型
  產出內部備忘：映射表假說 + 非直觀候選清單
  此備忘用於塑造 Step 1-3 的追問策略：
    主類型確認後（Step 2），對每個非直觀候選逐一提出：
      「有一種你沒主動提到的結構類型也可能在這裡失效——
       [X 型]（若此 skill 下 [描述]，你能接受嗎？）
       這是你想保護的嗎？」
    不得因 user 沒主動提到而跳過非直觀候選

Step 1：識別失效信號
  問：「假設 agent 執行了這個 skill 但結果完全錯了，
       但它恰好符合你所有表面上的描述——
       你看到的第一個壞掉的跡象是什麼？」

  根據 user 的回答，對應到速查表的識別信號欄：
    「某個邏輯情境沒有被覆蓋」→ 數學保證型
    「輸入的某個屬性在轉化後消失了」→ 保存型
    「應存在的維度消失了」→ 領域分割型
    「形狀／比例／節奏不對」→ 幾何設計型
    「某個狀態被跳過，或順序錯了」→ 序列完整型
    「從優質案例學到的規律沒有體現」→ 知識提取型
    「元素之間的連結關係斷了」→ 關係拓樸型
    「某層次的描述和其他層次對不上」→ 層次一致型
    「最強的反對意見沒有被正面回應」→ 對抗完整型
    「某類元素的數量不夠」→ 量化閾值型
    「某位置的元素應呼應另一個位置，但沒有」→ 共振回聲型
    「某條不可跨越的邊界被跨越了」→ 原則約束型

  user 的回答無法對應任何一條 →
    請 user 描述「理想輸出和失敗輸出的最顯著差異是什麼」
    根據差異的性質重新對應

Step 2：確認主類型
  「根據你說的，最先壞掉的是 [描述]，對應的結構類型是 [X]——
   不變量對象：[對應描述]。
   這是你想主要保護的嗎？」

  不確定 → 列出最接近的 2-3 種類型，請 user 選擇
  確認 → 繼續 Step 3

Step 3：確認補充類型（若有）
  「除了 [主類型] 之外，是否還有其他不變量需要保護？
   例如：除了 [主類型的不變量描述]，還有什麼是你不能接受消失的？」
  無 → 進入 Step 4
  有 → 重複 Step 1-2 直到 user 說沒有更多

Step 4：組合相容性驗證
  若選擇了多種類型：
    識別衝突（tool oracle）
    有衝突 → 說明衝突點並問哪個優先（user oracle）

Step 5：結構類型確認
  「最終確認：
   主類型：[X]（不變量對象：[描述]）
   補充類型：[Y, Z]（若有）
   對嗎？」

  確認 → 作為 chat log 切換 Mode B，從 Stage 1 開始
```

---

## 運作流程

---

### Stage 0：結構類型確認（所有模式必經）

Mode A／B／C 完成後，執行確認：

```
「這個 skill 的結構性承諾類型確認為：
 主類型：[X]（不變量對象：[描述]）
 對應 commit 格式：[格式模板]
 補充類型：[Y]（若有）

 進入 commit 定義時將按此格式引導。確認嗎？」
```

確認後，執行 framing 充分性確認：
```
「這些 commits 的不變量，是在什麼執行路徑範疇下宣告路徑獨立的？
 framing 是否正確定義了此範疇？
 有歧義 → 先釐清 framing 邊界再進入 Stage 1」
```

確認後進入 Stage 1。

---

### Stage 1：不變量內容釐清

根據 Stage 0 確認的結構類型，逐類型引導 user 描述具體的不變量內容。

**Creator 依主類型提出對應問題**：
```
保存型：
  「輸入中哪些屬性必須在輸出中保留？
   如果這些屬性消失了，輸出什麼時候才算確定壞掉？」

幾何設計型：
  「輸出必須具備哪些具體的形狀屬性？
   （節奏、結構、比例、各元素的位置關係...）」

領域分割型：
  「輸出必須覆蓋哪些維度？請列出維度清單。
   少了哪個維度，輸出就算壞掉？」

原則約束型：
  「什麼樣的輸出絕對不可以出現？
   描述你最不能接受的失效形式。」

序列完整型：
  「輸出必須按序通過哪些狀態？請列出狀態清單。
   哪個狀態被跳過，輸出就算壞掉？」

（其餘類型以此類推：從識別信號問起，引導 user 說出不變量的具體內容）
```

**Creator 即時審查**（偵測到方法型語言立刻攔截）：
```
攔截提示：
「這個描述指定了方法。
 先問你：這條約束想保護什麼？如果移除它，你怕發生什麼？」

  能說出具體的怕 → 翻譯成邊界型表達，作為 commit 內容，確認後繼續
  說不出來 → 告知這條是多餘的路徑規格，建議移除
```

確認不變量內容後進入 Stage 2。

---

### Stage 2：Commit 定義

**依結構類型，引導 user 定義具體的結構性承諾。**

```
「根據確認的主類型 [X]，commit 的措辭格式為：
 [對應格式模板]

 你的第一條 commit 是什麼？」
```

**Creator 審查每條 commit**（遇到方法型描述立刻攔截）：
```
攔截提示：「這條約束想保護什麼？移除它，你怕發生什麼？」
  能說出具體的怕 → 翻譯成對應格式的 commit，回 user 確認後再加入
  說不出來 → 建議移除

翻譯後的 commit 必須通過可觀察性測試：
  「這條 commit 能否僅憑觀察輸出本身來驗收？
   能 → 合法；不能 → 仍為路徑描述，重新翻譯」

方法型 commit 診斷：
  方法型 commit 的本質是 framing 錯誤——
  它把執行路徑的特徵當作不變量，
  代表 framing 尚未正確識別此 skill 的有效執行路徑範疇。
```

所有 commits 確認後進入 Stage 3。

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
④ 是否有任何方法型描述殘留？
⑤ 各 commit 的不變量對象是否清晰到可以在輸出中直接驗收？
   模糊的 commit（「輸出必須很好」）等同於沒有 commit，必須要求 user 具體化
⑥ 每條 commit 是否通過可觀察性測試（僅憑輸出本身可驗收）？
   不通過 → 此 commit 為路徑描述，必須移除或改為 edge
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

### Stage 6：結構類型覆蓋枚舉

履行「發現缺失 commit 義務」：commits 無法告訴你自己不完整。
在新 WOP 架構下，用結構類型速查表進行**系統性枚舉**——每種結構類型的不變量是否已有 commit 保護。

**Creator 對照速查表逐一核查 12 種類型**：

對每種類型問：
```
「這種類型的不變量，能不能獨立失效而破壞目標，
 且現有任何 commit 都無法捕捉這個失效？」

  現有 commit 已覆蓋 → 記錄，跳過
  確實不可能在這個 skill 的輸出中失效 → 標記「不適用」，記錄理由
  能獨立失效且現有 commits 無法捕捉 → 這是缺失的 commit 類型
```

**Creator 輸出覆蓋分析**（向 user 呈現）：
```
結構類型覆蓋狀況：
  數學保證型：[已覆蓋（由 commit X 保護）/ 不適用（理由）/ ⚠️ 缺失]
  知識提取型：[...]
  幾何設計型：[...]
  領域分割型：[...]
  原則約束型：[...]
  保存型：[...]
  關係拓樸型：[...]
  序列完整型：[...]
  層次一致型：[...]
  對抗完整型：[...]
  量化閾值型：[...]
  共振回聲型：[...]
```

**對每個缺失類型，向 user 確認**：
```
「[X 型] 的不變量（[對應不變量對象]）可能獨立失效，
 且現有 commits 無法捕捉。
 這是你想保護的嗎？要加入一條 [X 型] commit 嗎？」

  是 → 引導 user 定義 commit 內容（同 Stage 2 流程），回到 Stage 4 重新審查
  否 → 記錄排除理由，繼續下一種
```

所有 12 種類型核查完畢且無新 commit 需要加入 → 執行最終橋樑測試：
```
「假設所有 commits 都通過，intent 一定達成嗎？
 有 'commits 全通過但 intent 仍可能未達成' 的場景
   → 缺少連結 commits 與 intent 的不變量，詢問 user 是否需要補充」
沒有此場景 → Stage 6 通過，進入 Stage 7。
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
     → 必須浮現給 user 確認；不得靜默通過
  ③ 架構合法性（tool oracle）：這個深度是否屬於 principles 和 skill edges 管不到的 Layer 3？
     → 若在 Layer 1 或 Layer 2 已覆蓋，不固化
```

有現有 Fixed Example 時的覆蓋合法性：
```
→ 比對標準需在固化前顯式宣告，不得以整體印象替代維度化比對
→ 雙向比對：
    正向：新案例在宣告維度上明確優於現有
    反向：現有 Fixed Example 的有效深度特徵均在新案例中覆蓋或有明確排除理由
→ 雙向均通過後，回 user 確認才執行覆蓋
```

**固化格式**（依主要結構類型決定，不寫死）：

```
## Fixed Examples

### [案例標題]

**任務**：[輸入描述]
**結構類型**：主類型 [X]（不變量對象：[描述]）（補充類型 [Y]，若有）

**Commits**：
  1. [Commit 1 原文]
  2. [Commit 2 原文]

**Commits 執行**：
  - Commit 1：[執行方式與結果]
  - Commit 2：[執行方式與結果]

**Commits 驗收**：
  ✓ Commit 1：[通過理由]
  ✓ Commit 2：[通過理由]

**輸出**：[最終輸出或輸出描述]

**深度標記**（未配備 Fixed Example 的 agent 結構性無法達到的部分）：
  [說明什麼判斷／決策需要 Fixed Example 的錨定，以及為什麼]
```

固化完成後進入 Stage 8。

---

### Stage 8：Principles 效果檢測（必要步驟，不可跳過）

建造過程中 lens 常駐路由到的 principles，其效果必須在最終產出中可辨識。

```
Step 1：列出建造過程中實際路由到的 principles
  → 從對話記錄中回溯：哪些 [A × B] 標注被觸發、哪些 principles 被深讀

Step 2：逐一檢查效果存活
  對每條被用到的 principle，問：
    「這條 principle 的效果，是否仍可在最終 skill 的
     commits / edges / oracle_decl 中辨識？」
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

```
Step 1：掃描最終 skill 的所有 edges／commits
  對每條，問：「這條保護的標準，是否已在現有任何 principles 中顯式成立？」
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
③ commits（依結構類型分組，使用對應類型的措辭格式）
   → 正向不變量宣告：「輸出必須對 X 不變量負責」
④ edges（邊界約束，與 commits 互補）
   → 負向禁區宣告：「什麼不得發生」
⑤ 完整性終止條件（含於 intent 中，以問題形式呈現）
⑥ Lens Edges Used
```

不包含：方法型描述、agent 自然會做的步驟、強制順序的多目標清單、引用宣告（建造過程中 principles 效果已燒入 skill）、Validate 欄位（功能已由 commits 本身和完整性終止條件取代）。

---

## Fixed Examples

### 短篇小說寫作 skill — 幾何設計型 + 序列完整型

**任務**：建立一個讓 agent 寫高品質短篇小說的 skill

**結構類型**：
- 主類型：幾何設計型（輸出必須具備特定的故事形狀不變量）
- 補充類型：序列完整型（故事必須按序通過特定情感狀態）

**Commits**：
1. 幾何設計型 commit：「輸出必須具備以下結構屬性：開場情境密度高（3 段內建立衝突信號）、中段張力線性上升不下沉、結尾轉折必須由中段材料引發而非外部注入」
2. 序列完整型 commit：「輸出必須按序通過：[穩定 → 打破 → 掙扎 → 轉化 → 餘震]，且每個狀態都必須出現，不得跳過」

**Commits 執行**：
- Commit 1（幾何）：審查開場密度（確認 3 段內有衝突信號）→ 審查張力曲線（確認中段沒有下沉）→ 審查結尾與中段材料的引發關係（確認非外部注入）
- Commit 2（序列）：依序確認「穩定」「打破」「掙扎」「轉化」「餘震」五個狀態都有對應段落，且順序正確

**Commits 驗收**：
- ✓ Commit 1（幾何）：開場第 2 段出現衝突信號確認；張力在第 4-7 段持續積累無下沉；結尾轉折由第 5 段的鋪陳材料引發，非外部注入 → 通過
- ✓ Commit 2（序列）：穩定（§1）→ 打破（§2-3）→ 掙扎（§4-6）→ 轉化（§7）→ 餘震（§8），全部出現且順序正確 → 通過

**深度標記**：
未配備此 Fixed Example 的 agent，在處理「結尾轉折」時傾向從情節邏輯推導（什麼事件在情節上合理地造成結局），而非從幾何 commit 驗收（結尾轉折必須由中段材料引發，而非外部注入）。這兩種判斷的判準不同——情節邏輯允許外部事件只要邏輯自洽，幾何 commit 不允許。沒有錨點的 agent 在審查時會把「情節合理」誤判為「幾何 commit 通過」。

---

### skill-creator-wop redesign — 翻新設計示範

**任務**：用新 WOP 架構重新設計 skill-creator-wop（移除 think-wop 特定的子空間探索，保留核心能力，新增不變量對象識別）

**結構類型**：
- 主類型：保存型（必須保留舊版核心能力：方法型語言攔截、oracle 宣告、邊界案例驗證）
- 補充類型：幾何設計型（產出的 skill 必須具備新架構要求的 commit 結構與主類型義務）

**Commits**：
1. 保存型 commit：「輸出必須保留輸入的三項核心能力：方法型語言攔截邏輯、oracle 宣告步驟（Stage 3）、邊界案例驗證（Stage 6），不得在翻新過程中丟失」
2. 幾何設計型 commit：「輸出必須具備以下結構屬性：Stage 0 結構類型確認步驟存在、每條 commit 有對應結構類型的措辭格式、Edges 含主類型義務宣告」

**Commits 執行**：
- Commit 1（保存）：Stage 1-2 的攔截邏輯完整繼承，Stage 3 的 oracle 宣告步驟保留，Stage 6 邊界案例驗證保留（措辭從「清單」改為「commits」）
- Commit 2（幾何）：新增 Stage 0 結構類型確認（所有模式必經）；新增「WOP 結構類型速查」區塊含 12 種類型的 commit 措辭格式；新增 Edges 的「主類型義務」與「幾何設計型 commit」分類

**Commits 驗收**：
- ✓ Commit 1（保存）：Stage 1-2 攔截邏輯完整；Stage 3 oracle 宣告步驟存在；Stage 6 邊界案例驗證存在，措辭已更新為 commit 語言
- ✓ Commit 2（幾何）：Stage 0 存在且所有模式必經；速查表存在含 12 種類型格式；Edges 中「主類型義務」與三種 commit 分類（保存型／幾何設計型／對抗完整型）均存在

**深度標記**：
舊版 Mode C 把 domain 探索映射到 think-wop 的補集／交集／商空間等數學空間——這是 think-wop 特有的，不是 WOP 的通用結構概念。沒有這個 Fixed Example 的 agent，在重設計 skill-creator-wop 時，自然傾向保留 Mode C 的數學空間映射邏輯（因為那是現有 Fixed Example 示範），不會知道要替換為「12 種 WOP 結構類型的不變量對象識別」。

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
- mechanism-derivability-principles × architecture-principles
- ordering-principles × framing-principles
- commit-principles × architecture-principles
- invariance-principles × framing-principles
- invariance-principles × intent-principles
- commit-principles × framing-principles
