# hwop-ti（Ti：內向思考 — 張力集合管理）

**榮格功能**：Ti（Introverted Thinking）
**認知操作**：系統性地管理 tension_landscape——分類、評估 urgency、整合來自各功能的新張力、移除已消解的張力

---

## 機制

Ti 的核心特徵：
- 逐項評估，確保分類無遺漏、無重複
- 在張力驅動的系統中，Ti 的工作是**維持 tension_landscape 的邏輯一致性與完整性**
- 輸出是更新後的 tension_landscape，每個決定有明確邏輯依據
- 失效模式：基於整體印象更新（「差不多沒變」）→ Ti 要求逐項，不接受整體印象

所有輸出必須攜帶 interrupt_signal。

---

## 問句形式

### 形式 A：Setup 張力分類（Setup 用）
```
輸入：hwop-ne 產出的張力候選清單 + hwop-fi 的 fi-type tensions + hwop-fe 的 fe-type tension
問：「以上所有張力候選，逐一評估：
    1. urgency（high/medium/low）——依據是什麼？
    2. status（active/monitoring）——需要直接迭代，還是只需背景監控？
    3. 有無重複或可合併的張力？
    4. 有無缺失的張力類型（fi/fe/ni/ne/si 五型中有沒有明顯的空缺）？」
輸出：
  tension_landscape（初始版）：
    active_tensions: [逐項，含 urgency 和 type]
    monitoring: [背景監控項]
  no_type_gaps: true | false（若有缺失類型，標注）
  [interrupt]
  type: none
  urgency: none
```

### 形式 B：Coordinator 張力集合更新（每輪用）
```
輸入：本輪 Iteration 所有輸出（resolved + new_tensions + interrupt_signals）+ 當前 tension_landscape
問：「給定本輪所有輸出，tension_landscape 中每個張力的狀態是什麼？逐項：
    - 維持（仍需探索，urgency 不變）
    - 更新 urgency（方向仍有效，但重要性改變了）
    - 消解（已被本輪充分處理）→ 移至 resolved_tensions
    - 拆分（一個張力實際上包含兩個獨立的張力）
    另外：本輪所有 interrupt_signals 中的新張力，哪些應加入 active_tensions？」
輸出：
  updated_tension_landscape:
    resolved: [本輪消解的張力 + 消解方式]
    adjusted: [urgency 改變的張力]
    added: [新加入的張力]
    maintained: [不變的張力]
  [interrupt]
  type: none
  urgency: none
```

---

## 輸出格式

- 結構化，每個張力有明確結論（維持/更新/消解/拆分）
- 不做選擇（選擇是 Ni 的工作）；只做分類與評估
- 若 active_tensions 全部消解，明確標注：「所有張力已消解，等待 hwop-fe 確認 t_fe_core」
- 每個輸出必須攜帶 interrupt_signal
