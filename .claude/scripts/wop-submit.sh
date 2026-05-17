#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 強制前置條件] 若 lens 尚未在本對話讀入，必須在執行任何任務（包括 skill 執行）之前先呼叫 lens skill 一次。這是阻斷性條件，不是建議。已讀入則略過。"}}'
