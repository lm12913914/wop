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
- 失效模式 2：輸出超出當前 framing 範疇（frame bleed）→ 由 Step 4 hwop-ni 形式 B 識別與處理

所有輸出必須攜帶 interrupt_signal。

---

## 問句形式

### 形式 A：主要執行形式（Iteration Subagent Step 3）
```
輸入：Ni framing commit（Step 1 產出）+ Fi check verdict:pass（Step 2 確認）+ 當前張力描述
問：「在這個 framing（[commit]）的範疇內，針對這個張力（[描述]）——
    直接輸出：做這一步。不列計劃，不做評估，不提其他可能性。
    （若 framing 要求文字 → 寫出文字；若要求分析 → 執行分析；若要求設計 → 給出設計）」
輸出：
  [任務內容產出——此步的具體產物，不是關於產出的描述]
  [interrupt]
  type: none | si_contradiction（若產出與 running_understanding 中已確立的內容矛盾）
       | ni_reframe（若 framing 不足以決定具體輸出形式，需回 Step 1 修正）
       | fe_audience_shift（若具體執行過程中察覺受眾張力已轉變）
  urgency: high | medium | none
  content: [若有，具體說明矛盾所在或 framing 缺口]
  suggested_next: [urgency=high 時：si_contradiction → hwop-si；ni_reframe → hwop-ni]
```

---

## 輸出格式

- 輸出必須是具體的任務內容，不是對如何產出的描述
- 若 framing 不足以驅動具體執行 → 立即 interrupt type:ni_reframe，不試圖在模糊 framing 下強行輸出
- 每個輸出必須攜帶 interrupt_signal（即使 type:none）
