#!/bin/bash
# 記憶更新已移至 UserPromptSubmit hook，Stop 不再干預執行流程
FLAG=".claude/.personality-wop-active"
PENDING=".claude/.personality-wop-pending"

[ -f "$FLAG" ] || exit 0

# 清除可能殘留的 pending 旗標
rm -f "$PENDING"
exit 0
