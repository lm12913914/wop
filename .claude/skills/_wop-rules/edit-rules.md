# WOP 行為規則累積器（edit-rules）

由 intake-wop 的 Stage F 持續 append；隨使用者既有的「junction skill folder 進 ~/.claude」一起散佈；
由 inject-rules.sh（user-global UserPromptSubmit hook，經 /wop self-install）每輪注入到所有工作專案。

每條規則一行，格式：`- [來源缺口] 規則正文（輸出屬性語言，正向、可觀察）`
注入時只取以 `- ` 開頭的行。更新規則 = 編輯/append 本檔，搭 junction 自動生效，零 ongoing 維護。

- [astyle/scope-matching] 對既有程式碼做 style 修正或局部重構時：讀取範圍 = 完整檔案（取得套用規則所需的上下文）；修改範圍 = 僅限目標行；不得改動範圍外的行；勿用單一範圍詞（如「diff 部分」）同時界定讀取與修改範圍。
