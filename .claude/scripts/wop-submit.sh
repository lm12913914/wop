#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 前置條件]\n1. 若 lens 尚未在本對話讀入，必須先呼叫 lens skill 再執行任何任務。（阻斷性）\n2. 執行任何 WOP skill 時，預設使用 B-source mode（直接讀取 skill 的 commits 執行）；僅在 user 明確指定 ground-wop 或 A-source mode 時，才改為以 ground-wop 動態生成 commits 的執行模式。"}}'
