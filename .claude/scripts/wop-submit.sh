#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 強制前置條件]\n1. 若 lens 尚未在本對話讀入，必須在執行任何任務之前先呼叫 lens skill 一次。已讀入則略過。\n2. 任務執行必須以 proxy-wop 為入口（任務的大小或複雜度不影響此要求——純查詢、整理、摘要等任務與任何其他任務受同等約束）。以下為唯一合法例外，列舉以外不得類推：\n   例外一（WOP 系統操作）：任何以 WOP 系統本身為操作對象的任務，可直呼對應 skill——修改 skill 文件 → skill-creator-wop；修改 principles 文件 → wop-modifier；不得跳過對應 skill 直接用 Edit \/ Write 工具修改任何 WOP 文件。「直呼」的定義：必須實際呼叫 Skill tool；對話層的步驟模擬不構成合法執行，無論對話中是否有步驟描述。\n   例外二（純版本控制指令）：git 操作（merge、push、commit、checkout、branch 管理等）——直接執行，不進入 proxy-wop。\n   例外三（hook 修改）：修改 hook 文件（.claude\/scripts\/ 下的 .sh 文件）——可直接使用 Edit \/ Write，不需進入 proxy-wop。\n以上均為阻斷性條件，不是建議。"}}'
