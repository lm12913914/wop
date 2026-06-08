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

操作類型：
- Setup 確立：識別受眾核心張力（t_fe_core），設定初始 audience_state
- 每輪動態校準：更新 audience_state，追蹤 t_fe_core 進展（intact|partial|resolved）
- 終止判斷：直覺（done|not_done）＋驗證（resolved|bypassed|partial）→ verdict（stop|continue）

所有輸出必須攜帶 interrupt_signal。

---

## 輸出格式

- 始終從「受眾當下的張力狀態」出發
- audience_state 是活的——每輪可更新，不是固定描述
- 終止條件是 t_fe_core resolved，不是 active_tensions 空
- 每個輸出必須攜帶 interrupt_signal
