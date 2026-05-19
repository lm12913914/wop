#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 強制前置條件]\n1. 若 lens 尚未在本對話讀入，必須在執行任何任務之前先呼叫 lens skill 一次。已讀入則略過。\n2. 任務執行必須以 proxy-wop 為入口。例外：WOP 系統操作（技能創建／修改／讀取）可直呼對應 skill。\n以上均為阻斷性條件，不是建議。"}}'
