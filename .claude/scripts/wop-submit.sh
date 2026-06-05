#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

printf '{"hookSpecificOutput":{"hookEventName":"UserPromptSubmit","additionalContext":"[WOP 前置條件]\n1. 若 lens 尚未在本對話讀入，必須先呼叫 lens skill 再執行任何任務。（阻斷性）\n2. 執行非基礎建設的 WOP skill 時，以 ground-wop Mode B 為預設（elicit-wop 仍運行，問題由 agent 以 B-source 自答；結構覆蓋效益完整保留）；user 明確指定 Mode A 時 elicit-wop 問題改由 user 回答。基礎建設工具（skill-creator-wop / think-wop / internal-think-wop / compile-wop / renovate-wop / coverage-wop / phase-preproc-wop）直接呼叫，不透過 ground-wop。"}}'
