# WOP 指南針 store（compass / behavioral-rules）

本檔是 attune-wop 的「指南針」與 WOP 行為規則的共享 store——每一條 = 一條**學來的 commit**
（從觀察使用者學到的輸出屬性承諾），也是一個被先發制人的 agent 復發缺陷。
由 intake-wop 的 Stage F 持續 append；隨「junction skill folder 進 ~/.claude」散佈；
由 inject-rules.sh（user-global UserPromptSubmit hook，經 /wop self-install）每輪注入規則正文。

## 行格式（compass 條目）

```
- [scope] 規則正文（輸出屬性語言，正向、可觀察） ⟨conf:high|med|low ev:N probe:y|n src:來源缺口⟩
```

- **scope**：何時適用——`all`（任何任務）/ `code-edit` / `eng-mechanism` / 其他任務類型標籤。
  attune 開場依任務性質**只載入 scope 匹配的條目**（scope 路由：避免 flat 全量、防 scope-matching 稀釋）。
- **conf**：信心，**編碼證據強度**（不是含糊感覺）——由 `ev`（幾個不同情境確認過）與 `probe`（反向探針過了沒）決定。
  attune 用 conf 判斷該條是否足以支撐一個單元免於升格；conf 不足 → 升格 user。
- **ev**：不同情境確認次數。**probe**：反向探針（造一個它會預測錯的情境、驗它不錯）通過與否。
  升 conf 前須跑 probe（OP-2 雙向驗證）；久被當假設用卻 probe:n 的條目應標待重探。
- **src**：來源缺口（可追溯）。

## 讀寫約定

- **注入（inject-rules.sh）**：每輪只注入 `- [scope] 正文`，**剝除 ⟨...⟩ metadata**（metadata 是給 attune 判斷用，不進 context）。
- **attune 讀**：載入 scope 匹配子集，解析 conf/ev/probe 供 self-check 與升格判斷。
- **intake 寫（Stage F append）**：新條目初始 `conf:low ev:1 probe:n`（未經反向探針、單一情境），
  經跨情境再確認 + 反向探針才升 conf；蒸餾時多條同向壓成更少（OP-2 bounded + 蒸餾，防 flat 成長）。
- **可修正累積**：後輪反向探針失敗或 user 修正 → 降該條 conf / 標待重探，不靜默併入。
- **慢模式安全**：暫不適用的條目降為弱先驗（`conf:low` 保留），不硬刪（OP-3）。

---

- [code-edit] 對既有程式碼做 style 修正或局部重構時：讀取範圍 = 完整檔案（取得套用規則所需的上下文）；修改範圍 = 僅限目標行；不得改動範圍外的行；勿用單一範圍詞（如「diff 部分」）同時界定讀取與修改範圍。 ⟨conf:med ev:1 probe:n src:astyle/scope-matching⟩
- [all] 凡依賴使用者實際工作流、部署或環境的決策，以 user 明確提供的資訊為據；資訊不足時主動詢問或顯式標示「我假設了 X」，不得用訓練通用假設靜默填補後往下走。 ⟨conf:med ev:1 probe:n src:collab/A-source⟩
- [all] 在任何情境假設上往下走前，顯式暴露該假設（「我假設了 X」），使 user 能在當下攔截，而非事後才發現方案脫離實際。 ⟨conf:low ev:1 probe:n src:collab/expose-assumption⟩
- [eng-mechanism] 設計安裝/初始化/更新類機制時，預設為「冪等・可重入・重呼叫即更新」，不得預設「首次安裝後即跳過」；skip-on-init 須有明確理由才採用。 ⟨conf:med ev:1 probe:n src:eng/idempotent-default⟩
