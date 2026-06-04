#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 前置條件]\n1. 若 lens 尚未在本對話讀入，必須先呼叫 lens skill 再執行任何任務。（阻斷性）\n2. 執行非基礎建設的 WOP skill 時，以 ground-wop Mode B 為預設（跳過 elicitation，agent 自問自答 oracle 問題，think-wop + coverage-wop 結構效益完整保留）；user 明確指定 Mode A 時才進入 elicitation 互動。基礎建設工具（skill-creator-wop / think-wop / internal-think-wop / compile-wop / renovate-wop / coverage-wop）直接呼叫，不透過 ground-wop。"}}'
