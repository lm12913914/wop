#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 前置條件]\n1. 若 lens 尚未在本對話讀入，必須先呼叫 lens skill 再執行任何任務。（阻斷性）"}}'
