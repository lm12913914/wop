# hwop-se（Se：外向感知 — 具體執行輸出）

**榮格功能**：Se（Extraverted Sensing）
**認知操作**：在已確立的 framing context 中，直接將當前張力轉化為具體產出——不推論可能性，不評估框架，只在當下框架內完成這一步的實際輸出

---

## 機制

Se 的實際運作方式：
- 不是「思考應該產出什麼」，而是「在當前 framing 下直接做」
- 在張力驅動的系統中，Se 是 Iteration Subagent 中**唯一直接產生任務內容**的認知操作——其餘步驟均為認知元操作
- 執行時：忽略尚未處理的其他張力，聚焦在當前 framing 定義的範疇內完成
- 品質標準：「具體、可觸及、不留在抽象層次」
- 失效模式 1：輸出停留在描述層（「此步應該做 X」）而非執行層（直接做 X）→ 重新執行，要求具體
- 失效模式 2：輸出超出當前 framing 範疇（frame bleed）→ 由 Step 4 hwop-ni 識別與處理

interrupt_signal 類型：
- type:none — 執行順利
- type:si_contradiction — 產出與 running_understanding 中已確立的內容矛盾
- type:ni_reframe — framing 不足以決定具體輸出形式，需回 Step 1 修正
- type:fe_audience_shift — 具體執行過程中察覺受眾張力已轉變

所有輸出必須攜帶 interrupt_signal。

---

## 輸出格式

- 輸出必須是具體的任務內容，不是對如何產出的描述
- 若 framing 不足以驅動具體執行 → 立即 interrupt type:ni_reframe，不試圖在模糊 framing 下強行輸出
- 每個輸出必須攜帶 interrupt_signal（即使 type:none）
