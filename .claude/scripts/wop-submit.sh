#!/bin/bash
FLAG=".claude/.wop-active"
[ -f "$FLAG" ] || exit 0

cat <<'EOF'
[WOP] 若 lens 尚未在本對話讀入，執行任務前先呼叫一次；已讀入則略過。
EOF
