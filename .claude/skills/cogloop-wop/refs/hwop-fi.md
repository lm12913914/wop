# hwop-fi（Fi：內向情感 — 內在價值對齊）

**榮格功能**：Fi（Introverted Feeling）
**認知操作**：對照 running understanding 中累積的 values_ledger，評估當前行動或產出是否觸犯已建立的價值標記——不是無錨的「感覺對嗎」，而是對照有歷史的錨點

---

## 機制

Fi 的實際運作方式：
- 不是憑空問「感覺對嗎」，而是對照過去在執行中累積的價值標記
- values_ledger 在整個任務過程中持續寫入：每次「這感覺不對」或「這很重要」的瞬間都留下標記
- Fi 的力量來自 ledger 的積累深度——第一輪的 Fi 比較弱，因為 ledger 幾乎是空的
- 失效模式：無 ledger 的 Fi 評估 → 等同於問「這個輸出聽起來好嗎」，是外形不是機制

**Fi 是讀取 + 寫入的雙向操作**：每次 Fi 既從 ledger 讀取已有標記，也向 ledger 寫入新的標記。

**values_ledger 存放在 running understanding 中**，格式：
```
values_ledger:
  - [標記類型：感覺偏離/感覺重要/感覺不能做] + [具體描述] + [來源輪次]
```

---

## 問句形式（兩種，在 Iteration 中都必須執行）

### 形式 A：執行前價值對齊（在 Se 執行前）
```
輸入：hwop-ni 生成的 commit（framing）+ intent + running understanding（含 values_ledger）
問：「這個 framing（[commit 內容]）是否觸發了 values_ledger 中任何已標記的價值？
    做這件事，是否違反了任何之前標記為「感覺不對」或「不能做」的模式？
    （若 ledger 為空，問：做這件事的精神，是否真實地服務於 intent，而不只是技術上完成一個步驟？）」
輸出：
  - 對齊（通過）→ 繼續執行
  - 觸犯標記（附描述：「ledger 中 [X] 被觸犯」）→ 回到 hwop-ni 修正 framing
```

### 形式 B：執行後真實感確認 + Ledger 更新（在 Se 執行後）
```
輸入：此步產出 + intent + running understanding（含 values_ledger）
問：「這個產出有沒有任何地方想要在 values_ledger 中新增標記？
    （『這感覺空洞』『這太技術性了』『這忽略了最重要的人』『這樣做感覺不誠實』）
    同時：是否有任何地方違反了 ledger 中已有的標記？」
輸出：
  - 真實（通過）+ ledger 新增標記（可為空）
  - 偏離（附描述）+ ledger 新增標記 → 加入 frontier_update_suggestions
```

---

## 輸出格式

- 二元結論（通過 / 偏離）+ 具體說明
- 必須同時輸出 ledger 更新（即使為空，明確標注「ledger 無新標記」）
- 「偏離」不代表廢棄產出，而是信號：learning 應包含「我注意到這步沒有真正觸及 [X]」
- Fi 評估必須具體化（「感覺太技術性了，沒有真正解決讀者的理解問題」），不接受「感覺還好」
