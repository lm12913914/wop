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

## 輸出格式

- 每次執行必須輸出 ledger_updates（即使為空，明確標注 no_update:true）
- 新的 fi-type tensions 回傳給呼叫方加入 tension_landscape active_tensions
- 每個輸出必須攜帶 interrupt_signal
- core 值被觸犯 → urgency=high，建議立即修正 framing
- preference 值被觸犯 → urgency=medium，記錄後決定是否繼續
