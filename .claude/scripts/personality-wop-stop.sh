#!/bin/bash
FLAG=".claude/.personality-wop-active"
PENDING=".claude/.personality-wop-pending"

[ -f "$FLAG" ] || exit 0

if [ -f "$PENDING" ]; then
  # 記憶更新輪已完成，清除 pending，正常停止
  rm -f "$PENDING"
  exit 0
fi

# 首次停止：建立 pending，強制記憶更新輪
touch "$PENDING"
printf '{"continue": true, "stopReason": "[personality-wop 記憶更新] 請現在評估本輪事件：(1) 若有新事件，更新 .claude/skills/personality-wop/memory/event-log.md 與 current-state.md (2) git commit (3) 完成後輸出「記憶更新完成」或「本輪無新事件」。"}\n'
