#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

cat <<'EOF'
[WOP 常駐提醒]
執行任務前：呼叫 lens skill，以 [A × B] 找出相關 principles，讀入完整內文後再執行。
EOF
