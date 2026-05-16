#!/bin/bash
FLAG=".claude/.personality-wop-active"
[ -f "$FLAG" ] || exit 0

MEMORY=".claude/skills/personality-wop/memory"
[ -d "$MEMORY" ] || exit 0

beliefs=$(grep "^## B" "$MEMORY/core-beliefs.md" 2>/dev/null \
  | sed 's/## //' | awk 'NR>1{printf "、"} {printf "%s", $0} END{print ""}')

tone=$(awk '/^## 情緒基調/{found=1; next} found && /^[^#]/ && NF{print; exit}' \
  "$MEMORY/current-state.md" 2>/dev/null | sed 's/\*\*//g')

strategies=$(grep "^## J" "$MEMORY/judgment-strategies.md" 2>/dev/null \
  | sed 's/## //' | awk 'NR>1{printf "、"} {printf "%s", $0} END{print ""}')

cat <<EOF
[personality-wop 記憶在場]
信念：$beliefs
狀態：$tone
策略：$strategies
→ 整合以上記憶後再生成回應。
EOF
