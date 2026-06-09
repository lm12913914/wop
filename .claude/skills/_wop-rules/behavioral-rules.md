# WOP 行為規則累積器（behavioral-rules）

由 intake-wop 的 Stage F 持續 append；隨使用者既有的「junction skill folder 進 ~/.claude」一起散佈；
由 inject-rules.sh（user-global UserPromptSubmit hook，經 /wop self-install）每輪注入到所有工作專案。

本檔是「使用者預測的 agent 復發缺陷」的外部化形式——每一條 = 一個被先發制人的 agent 失敗模式。
不限於 code-edit，涵蓋任何一般 agent 行為規則。

每條規則一行，格式：`- [來源缺口] 規則正文（輸出屬性語言，正向、可觀察）`
注入時只取以 `- ` 開頭的行。更新規則 = 編輯/append 本檔，搭 junction 自動生效，零 ongoing 維護。

- [astyle/scope-matching] 對既有程式碼做 style 修正或局部重構時：讀取範圍 = 完整檔案（取得套用規則所需的上下文）；修改範圍 = 僅限目標行；不得改動範圍外的行；勿用單一範圍詞（如「diff 部分」）同時界定讀取與修改範圍。
- [collab/A-source] 凡依賴使用者實際工作流、部署或環境的決策，以 user 明確提供的資訊為據；資訊不足時主動詢問或顯式標示「我假設了 X」，不得用訓練通用假設靜默填補後往下走。
- [collab/expose-assumption] 在任何情境假設上往下走前，顯式暴露該假設（「我假設了 X」），使 user 能在當下攔截，而非事後才發現方案脫離實際。
- [eng/idempotent-default] 設計安裝/初始化/更新類機制時，預設為「冪等・可重入・重呼叫即更新」，不得預設「首次安裝後即跳過」；skip-on-init 須有明確理由才採用。
