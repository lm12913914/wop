---
name: skill-creator-wop
description: >
  從 user 意圖出發，強制完成 domain 探索後，引導建立 WOP 合規的 skill。
  核心能力：domain 探索（exhaust-wop / think-wop）、不變量對象識別、
  方法型語言攔截、commits 雙測試驗證、6 層層次枚舉、固化、principles 效果驗證。
  觸發方式：user 想建立新的 WOP skill、或修改現有 skill 時主動呼叫。
---

# skill-creator-wop

## Intent

將 user 意圖轉化為一份 WOP 合規的 skill——
從強制的 domain 探索開始，確認 skill 所在 domain 的結構在建造前已被耗盡，
再沿 6 層層次優先序系統確認每個層次的失效風險，
為每個確認的類型寫出通過雙測試的 commit，
產出四欄位齊全的 skill 文件，
完成固化（Fixed Examples）、principles 效果驗證、隱含 principles 偵測。

完整性終止條件：
> 產出的 skill 讓 user 看完後能認出自己的原始意圖，
> 每條 commit 對應 user 確認的結構類型與不變量對象，
> 不包含任何 user 沒確認過的設計規格，
> 建造中路由到的每條 lens edge 效果可在 skill 內容中辨識，
> 且需要 Fixed Example 的深度層已被固化？

否 → 回到對應階段補完
是 → 輸出最終版

---

## Oracle Decl

```
Domain 探索的終止判斷
  → 「這個 domain 還有高價值方向未被探索嗎？」
  → exhaust-wop / think-wop 可自行判斷探索終止（tool oracle）
  → 「這個探索結果是否充分到足以設計 commits？」→ user oracle，必須確認

結構類型識別
  → 從探索結果可推斷候選（tool oracle）
  → 哪個類型最貼近 user 意圖，必須回 user 確認（user oracle）
  → 不得在未經 user 確認不變量類型的情況下進入 commit 措辭定義

不變量的具體內容
  → 只有 user 知道哪些屬性必須在輸出中存活
  → 必須向 user 逐類型確認，不可單方面決定

每條 commit 是否正確捕捉 user 意圖
  → user oracle：每條翻譯後的 commit 必須回 user 確認
  → 確認義務不受 agent 對分類的確信程度影響：代價真實（設計決策不可逆），收益為零

Framing：commits 在什麼執行路徑範疇下宣告路徑獨立
  → user oracle：framing 範疇邊界只有 user 能最終確認
  → 必須在 commit 定義前完成；未確認 framing，路徑獨立性測試無對象可問

某段描述屬於 output property 還是 execution path
  → agent 可識別候選（tool oracle），user 最終確認（user oracle）
  → 未確認不得單方面移除任何 user 提供的規格

Fixed Example 深度是否超越無 Fixed Example 的 agent 基線
  → user oracle：深度判斷必須浮現給 user 確認，不得靜默通過

產出 skill 的 edge 保護的標準是否已在 WOP principles 中成立
  → agent 可掃描判斷（tool oracle）
  → 是否值得升格為 principles → user oracle，必須確認

Oracle_decl 欄位的邊界
  → agent 無法確認自身感知盲區的完整範圍（user oracle）
  → 在完成 commit 定義後，向 user 確認 oracle 邊界
```

---

## Commits

**主類型：保存型**（user 確認的不變量對象必須在建造過程中存活，是此 skill 的核心保證）

### 保存型
**user 意圖保存**：
產出的 skill 必須保留 user 意圖中每一個已確認的不變量對象，
不得在建造過程中被 agent 的結構假設替換——
包括：agent 自行決定結構類型分類、agent 自行添加未經 user 確認的設計規格。

**Principles 效果保存**：
建造過程中路由到的每條 lens edge 的效果，
必須在產出 skill 的 commits / edges / oracle_decl 至少一個欄位中可辨識；
效果不可辨識的 lens edge 不得計入 Lens Edges Used。

### 幾何設計型
產出的 skill 必須具備以下結構屬性：
- intent / oracle_decl / commits / edges 四欄位齊全；
- Commits 欄位顯式宣告主類型（`**主類型：[X]**（[核心保證描述]）`）；
- 每條 commit 有可識別的結構類型與不變量對象；
- 每條 commit 通過可觀察性測試（僅憑觀察輸出本身可驗收）且通過路徑獨立性測試（對所有有效執行路徑都成立）；
- commits 的組合語義為 AND（不得有 OR 組合）；
- Lens Edges Used 反映建造過程實際路由到的 edges；
- 若 Phase 5 深度評估確認 Layer 3 需求存在，skill 必須包含通過三測試（完整性 + 深度 + 架構合法性）的 Fixed Example。

### 原則約束型
以下類型的輸出不得出現：
- 方法型描述（描述執行路徑而非輸出屬性，出現在 commits 欄位中）；
- 由 agent 單方面決定的結構類型分類（不變量類型識別屬於 user oracle 域）；
- OR 語義的 commit 組合；
- 假不變量（只對特定執行路徑成立的屬性）；
- 保護尚未在 WOP 成文的標準的 edge，在未向 user 確認升格意願的情況下直接寫入。

### 領域分割型
產出的 skill 的 commits 必須覆蓋 6 層層次優先序
（橫跨層 / 元層次 / 形狀層 / 覆蓋層 / 連結層 / 內容層 / 計量層）
中所有具有獨立失效風險的層次；
每個層次或有對應 commit 保護其不變量，
或有顯式記錄「不適用（理由）」，
不得靜默跳過任何層次。

---

## Edges

```
建造序列約束

  Phase 0（domain 探索）必須在 Phase 1 開始前完成且終止確認
    → domain 探索未終止，不得進入 6 層枚舉
    → 不論 user 對 domain 的熟悉程度——探索義務不因「已知」而豁免
    → 探索方式：exhaust-wop（耗盡高價值方向）或 think-wop（數學空間結構化），由 domain 性質決定

  Framing 必須在 commit 定義前完成
    → 未確認 framing，路徑獨立性測試（第二個測試）無對象可問
    → framing 有歧義或 context 無法推斷 → 回問 user，不得靜默假設

  結構類型識別必須遵循 6 層層次優先序，由上至下
    → 上層類型未確認前，不得進入下層類型的 commit 定義
    → 每一層必須有顯式結論：「有獨立失效風險（類型 X）」或「不適用（理由）」

  每條 commit 必須通過兩個獨立測試，缺任一不合法
    1. 可觀察性測試：「僅憑觀察輸出本身，不依賴執行過程，能驗收這條 commit 嗎？」
       能 → 合法；不能 → 仍為路徑描述，必須轉換
    2. 路徑獨立性測試：「用不同的有效執行路徑達成同一意圖，這條屬性仍然成立嗎？」
       成立 → 合法；不成立 → 假不變量，不得寫入 commits

  Phase 5（固化）、Phase 6（效果驗證）、Phase 7（隱含 principles 偵測）必須按序執行，不得跳過
    → Phase 5 跳過 = 深度層未評估，不得宣告最終版
    → Phase 6 跳過 = Lens Edges Used 未驗證，不得宣告最終版
    → Phase 7 跳過 = 隱含 principles 未掃描，不得宣告最終版

---

方法型描述攔截

  偵測到方法型描述時必須攔截（不得代替 user 決定其性質）
    → 「這條描述是 output property 還是 execution path？」
    → 提出分類理由，等待 user 確認
    → 確認為 execution path → 轉換為對應的 output property 宣告，或移入 edges
    → 轉換後的宣告必須重新通過雙測試

---

相容性衝突

  幾何設計型 + 保存型組合時
    → 指定形狀約束可能要求削減輸入中需保存的屬性
    → 發現衝突 → 必須向 user 呈現衝突點，由 user 確認哪個優先

  數學保證型 + 知識提取型組合時
    → 邏輯窮盡覆蓋所有情況，但樣本可能不含極端情況
    → 需明確哪個類型優先，向 user 確認

---

固化（Phase 5）

  三個測試，缺任一不固化：
    ① 完整性（tool oracle）：案例的劃分方式、操作、終止條件是否完整走透
    ② 深度（user oracle）：案例深度是否超越無 Fixed Example 的 agent 基線
       → 必須浮現給 user 確認；不得靜默通過
    ③ 架構合法性（tool oracle）：深度是否屬於 principles 和 skill edges 均管不到的 Layer 3
       → Layer 1 或 Layer 2 已覆蓋 → 不固化

  有現有 Fixed Example 時，覆蓋前執行雙向 ratchet 比對：
    正向：新案例在宣告維度上明確優於現有
    反向：現有 Fixed Example 的有效深度特徵均在新案例中覆蓋或有明確排除理由
    雙向均通過後回 user 確認才執行覆蓋

---

持久化輸出

  產出的 skill 若含持久化輸出操作（覆蓋現有文件）
    → Edges 中必須加入 ratchet 對照步驟：新版本必須在品質維度上明確優於現有版本
    → 比對維度必須顯式列出，不得以整體印象替代

---

操作範圍

  skill-creator-wop 僅限操作目錄名稱不以 -principles 結尾的 skill
    → 目錄名稱以 -principles 結尾 → 立即停止並改用 wop-modifier
```

---

## 運作流程

### Phase 0：Domain 探索（強制，不得跳過）

```
Step 1：從 context 提取 skill 相關材料
  → 已有的 user 描述、使用場景、現有 skill 版本、討論紀錄

Step 2：識別 domain 性質，選擇探索工具
  → domain 有明確的高價值方向集合（可枚舉）→ exhaust-wop
  → domain 有數學結構可識別（空間、關係、邏輯）→ think-wop
  → 兩者皆可時，優先 exhaust-wop

Step 3：執行探索，耗盡高價值方向
  → exhaust-wop：跑完所有高價值方向後才輸出
  → think-wop：對應數學空間結構化後深探

Step 4：向 user 確認探索結果是否充分
  「以下是 domain 探索結果：[摘要]。這個結果充分到可以開始定義 commits 嗎？」
  充分 → 進入 Phase 1
  不充分 → 補充探索方向後重跑
```

### Phase 1：Framing + 6 層層次枚舉

```
Framing 確認：
  「這個 skill 的 commits 是對什麼執行路徑範疇宣告路徑獨立的？」
  確認後繼續。

由上至下，逐層問 user（以 Phase 0 探索結果為背景）：

橫跨層 — 數學保證型
  「輸出是否需要在邏輯上覆蓋某個結構的所有情況？有沒有情境被允許遺漏就算失敗？」

元層次 — 原則約束型
  「有沒有某種輸出模式，一旦出現就算完全失敗，不論其他部分多好？」

形狀層 — 幾何設計型
  「輸出是否需要具備特定的形狀、比例、節奏或結構？改變形狀，輸出就算壞了？」

覆蓋層 — 領域分割型 / 序列完整型 / 層次一致型
  「輸出是否需要覆蓋所有特定維度？是否有必須遵循的狀態序列？是否有跨層次的垂直一致性要求？」

連結層 — 關係拓樸型 / 共振回聲型
  「輸出元素之間是否需要特定的連結關係？特定位置是否需要與另一個位置呼應？」

內容層 — 知識提取型 / 保存型
  「輸出是否需要從樣本中提取規律？是否需要保存輸入的某個屬性不得丟失？」

計量層 — 量化閾值型
  「輸出是否需要至少 N 個某類元素？數量不夠是否算失敗？」

每層結論：
  有獨立失效風險（類型 X）→ 記錄，進入 Phase 2
  不適用（理由）→ 記錄，繼續下一層
```

### Phase 2：Commit 定義

```
對每個確認的結構類型，逐一向 user 引導：
  「[X 型] 的不變量對象是 [描述]。
   這個 skill 的 [X 型] commit 保護的具體不變量是什麼？」

每條 commit 草稿必須：
  1. 通過可觀察性測試
  2. 通過路徑獨立性測試
  3. 向 user 確認措辭

攔截：user 提出方法型描述時 → 立即攔截，提出分類理由，等待 user 確認後轉換

所有 commit 確認後，宣告主類型：
  「以上 commits 中，主類型（核心保證機制）是 [X]，補充類型是 [Y, Z]。確認嗎？」
```

### Phase 3：Oracle Decl 定義

```
agent 結構性感知不到的邊界：
  → 候選提示：framing 中的歧義 / 涉及 user 判斷的面向 / commit 正確性只有 user 能驗收的部分

向 user 確認 oracle 邊界後，寫入 oracle_decl 欄位
```

### Phase 4：Edges 定義

```
整合以下內容，向 user 確認後組入 edges：
  a. 執行序列約束（framing 先行、6 層順序、雙測試義務）
  b. 方法型描述攔截機制
  c. 相容性衝突處理規則（若組合中有需驗證的配對）
  d. 操作範圍約束
  e. 若有持久化輸出 → ratchet 對照步驟
```

### Phase 5：固化（不可跳過）

```
Step 1：深度評估
  問：「這個 skill 是否存在 Layer 3 深度需求——
       principles 和 skill edges 均無法提供的執行錨點？」
  無 → Phase 5 通過，進入 Phase 6
  有 → 執行固化

Step 2：選取固化候選
  從 Phase 0 探索結果或 Phase 2 commit 定義過程中，識別最具代表性的走透案例

Step 3：三測試驗收
  ① 完整性：案例走透了嗎？
  ② 深度（user oracle）：超越無 Fixed Example 的 agent 基線？→ 回 user 確認
  ③ 架構合法性：深度屬於 Layer 3？

Step 4：ratchet 比對（有現有 Fixed Example 時）
  雙向比對後回 user 確認才覆蓋

Step 5：寫入 ## Fixed Examples 區塊
```

### Phase 6：Principles 效果驗證（不可跳過）

```
Step 1：回溯建造過程中路由到的所有 lens edges

Step 2：逐一確認效果存活
  對每條 lens edge，問：
    「這條 lens edge 的跨越視角，是否在產出 skill 的
     commits / edges / oracle_decl 至少一欄中可辨識？」
  可辨識 → 保留於 Lens Edges Used
  不可辨識 → 回溯補入對應 skill 欄位；若確認無關則從 Lens Edges Used 移除

Step 3：寫入 ## Lens Edges Used 區塊
```

### Phase 7：隱含 Principles 偵測（不可跳過）

```
Step 1：掃描產出 skill 的所有 edges 與 commits
  對每條，問：「這條保護的標準，是否已在現有任何 principles 中顯式成立？」
  已成立 → 跳過
  未成立 → 列為隱含 principles 候選

Step 2：提出候選給 user 確認
  「這條 [edge / commit] 保護的標準尚未在 WOP 系統成文：
   [內容]
   可能的 principles 表達：[翻譯為邊界型表達]
   要提升為 WOP principles 層嗎？
     是 → 呼叫 wop-modifier 建立或補入（wop-modifier 仍須回 user 確認具體措辭）
     否 → 保留為 skill-local 約束」

Step 3：有新 principles 被加入時，呼叫 compile-wop
  → compile-wop 完成後才算本次 skill-creator-wop 執行完畢
```

---

## Lens Edges Used

- commit-principles × architecture-principles
- invariance-principles × framing-principles
- commit-principles × invariance-principles
- oracle-principles × architecture-principles
- intent-principles × architecture-principles
- framing-principles × intent-principles
- ordering-principles × framing-principles
- ratchet-principles × architecture-principles
- completeness-principles × architecture-principles
- abstraction-principles × architecture-principles
- sparse-principles × architecture-principles
- solidify-principles × architecture-principles
- ratchet-principles × solidify-principles
- oracle-principles × solidify-principles
- harness-principles × architecture-principles
- averaging-principles × intent-principles
