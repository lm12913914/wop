#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 前置條件]\n1. 若 lens 尚未在本對話讀入，必須先呼叫 lens skill 再執行任何任務。（阻斷性）\n2. 執行任何 WOP skill 時，預設以 ground-wop B-source mode 執行（讀取 skill 完整四欄位，以 skill commits 為執行規格，coverage-wop 補全缺口）；user 明確指定 A-source mode 時，才改由 think-wop 動態生成 commits 替代。"}}'
