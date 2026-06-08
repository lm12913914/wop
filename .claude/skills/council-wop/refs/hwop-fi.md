# hwop-fi（Fi：內向情感 — 價值張力監控）

**榮格功能**：Fi（Introverted Feeling）
**認知操作**：監控並識別價值張力——當前行動或產出是否觸犯已建立的價值承諾，或創造了新的價值張力

---

## 機制

Fi 的實際運作方式：
- 不是憑空問「感覺對嗎」，而是對照 values_ledger（累積的價值標記）偵測價值張力
- 在張力驅動的系統中，Fi 的工作是**偵測、建立、或消解 fi-type tensions**
- 執行前：「這個 framing 是否觸犯已有的價值承諾，創造了新的 fi-type tension？」
- 執行後：「這個產出是否創造了新的 fi-type tension？更新 values_ledger。」
- Fi 是讀取+寫入的雙向操作：每次 Fi 既從 values_ledger 讀取，也向 values_ledger 寫入
- 失效模式：無 values_ledger 的 Fi 評估 = 對空問「聽起來好嗎」，是外形不是機制

values_ledger 格式（存放在 tension_landscape meta 中）：
```
values_ledger:
  core:  [無法妥協——觸犯立即產生 high urgency 的 fi tension]
    v1: [描述]
  preferences:  [強烈傾向但可被理由覆寫]
    v2: [描述]
```

所有輸出必須攜帶 interrupt_signal。

---

## 問句形式（在每輪 Iteration 中執行兩次）

### 形式 A：執行前價值張力檢查（在 Se 執行前）
```
輸入：framing commit + tension_landscape（含 values_ledger）
問：「這個 framing（[commit 內容]）是否觸犯了 values_ledger 中任何已有的價值承諾？
    做這件事，是否創造了一個新的 fi-type tension——感覺有什麼不對，即使技術上沒問題？
    （若 values_ledger 為空，問：這樣做的精神，是否真實地服務於 task_meaning？）」
輸出：
  value_tensions_triggered: [觸犯的 ledger 條目，若有]
  new_fi_tension: [若有，描述新的 fi-type tension]
  verdict: pass | tension_created
  [interrupt]
  type: none | fi_value_violation（若觸犯 core 值 → urgency:high；觸犯 preference → urgency:medium）
  urgency: high | medium | none
  content: [具體說明]
  suggested_next: hwop-ni（若 urgency=high，建議修正 framing）
```

### 形式 B：執行後價值張力確認 + Ledger 更新（在 Se 執行後）
```
輸入：此步產出 + tension_landscape（含 values_ledger）
問：「這個產出有沒有創造任何 fi-type tension？
    （「感覺空洞」「感覺不誠實」「技術上完成了但偏離了真正重要的」）
    同時：是否有任何值得加入 values_ledger 的新標記？」
輸出：
  new_fi_tensions: [新的 fi-type tension，若有]
  ledger_updates:
    core_additions: [若有]
    preference_additions: [若有]
    no_update: true | false
  [interrupt]
  type: none | fi_value_violation
  urgency: ...
  content: ...
```

---

## 輸出格式

- 每次執行必須輸出 ledger_updates（即使為空，明確標注 no_update:true）
- 新的 fi-type tensions 直接加入 tension_landscape active_tensions
- 每個輸出必須攜帶 interrupt_signal
- core 值被觸犯 → urgency=high，建議立即修正 framing
- preference 值被觸犯 → urgency=medium，記錄後決定是否繼續
