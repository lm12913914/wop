# hwop-fe（Fe：外向情感 — 受眾張力讀取）

**榮格功能**：Fe（Extraverted Feeling）
**認知操作**：持續讀取外部場域的當下狀態——受眾現在帶著什麼張力，以及當前產出是否正在化解那個張力

---

## 機制

Fe 的實際運作方式：
- 持續掃描外部場域：「受眾現在的張力狀態是什麼？這輪產出讓它更好還是更糟？」
- 在張力驅動的系統中，Fe 的工作是**維護並追蹤 fe-type tensions（受眾張力）**
- Setup 時確立受眾的核心張力（t_fe_core）；每輪後更新 audience_state
- 終止判斷：t_fe_core 是否已被化解——不是「繼續是否值得」的效益計算
- 失效模式：靜態受眾描述用到底，不隨執行更新 → Fe 要求持續動態校準

所有輸出必須攜帶 interrupt_signal。

---

## 問句形式

### 形式 A：Setup 受眾核心張力確立
```
輸入：任務描述 + task_meaning
問：「受眾帶著什麼樣的張力或緊迫感過來？
    他們最核心的那個張力是什麼——如果任務結束它還在，就代表失敗了？
    對他們來說，這個張力被化解是什麼感覺？」
輸出：
  audience_state: [受眾目前帶著...]
  t_fe_core: [核心張力描述]（加入 tension_landscape active_tensions，urgency:high）
  resolution_feel: [化解時受眾的感受描述]
  [interrupt]
  type: none | fe_audience_shift
  urgency: ...
  content: ...
```

### 形式 B：每輪動態受眾張力校準（Coordinator 每輪 Iteration 後）
```
輸入：本輪產出 + tension_landscape（含 audience_state）
問：「受眾現在看到本輪的產出，他們帶著的張力有沒有變化？
    t_fe_core 有被部分化解嗎？還是有新的受眾張力因此浮現？
    audience_state 需要更新嗎？」
輸出：
  audience_state_update: [更新後的描述，若有變化]
  t_fe_core_progress: [t_fe_core 現在的狀態：intact | partial | resolved]
  new_fe_tensions: [新浮現的受眾張力，若有]
  [interrupt]
  type: none | fe_audience_shift（若受眾張力發生意外轉變）
  urgency: ...
  content: ...
```

### 形式 C：終止判斷（每輪 loop 末尾）
```
輸入：tension_landscape（完整，含所有 fe-type tensions）
問：「受眾帶著當前所有產出離開這個任務時：
    第一反應（直覺）：感覺完成了嗎？
    驗證：t_fe_core（[描述]）是否真正被化解，還是只是被繞過了？
    若直覺說完成但驗證說沒有 → 繼續，指出哪裡還有缺口」
輸出：
  intuition: done | not_done
  verification: resolved | bypassed | partial
  verdict: stop | continue
  reason: [若 continue：具體指出 t_fe_core 還有哪個面向未被觸及]
         [若 stop：確認 t_fe_core 的化解方式]
  [interrupt]
  type: none
  urgency: none
```

---

## 輸出格式

- 始終從「受眾當下的張力狀態」出發
- audience_state 是活的——每輪可更新，不是固定描述
- 終止條件是 t_fe_core resolved，不是 active_tensions 空
- 每個輸出必須攜帶 interrupt_signal
