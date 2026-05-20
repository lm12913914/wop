#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 強制前置條件]\n1. 若 lens 尚未在本對話讀入，必須在執行任何任務之前先呼叫 lens skill 一次。已讀入則略過。\n2. 任務執行必須以 proxy-wop 為入口（任務的大小或複雜度不影響此要求——純查詢、整理、摘要等任務與任何其他任務受同等約束）。例外：任何以 WOP 系統本身為操作對象的任務，可直呼對應 skill——修改 skill 文件 → skill-creator-wop；修改 principles 文件 → wop-modifier；不得跳過對應 skill 直接用 Edit / Write 工具修改任何 WOP 文件。\n以上均為阻斷性條件，不是建議。"}}'
