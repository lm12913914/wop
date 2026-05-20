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

context="[personality-wop 記憶在場]\n信念：$beliefs\n狀態：$tone\n策略：$strategies\n→ 整合以上記憶後再生成回應。"
BELIEFS="$beliefs" TONE="$tone" STRATEGIES="$strategies" python3 -c "
import json, os
context = '[personality-wop 記憶在場]\n信念：' + os.environ['BELIEFS'] + '\n狀態：' + os.environ['TONE'] + '\n策略：' + os.environ['STRATEGIES'] + '\n→ 整合以上記憶後再生成回應。'
print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': context}}, ensure_ascii=False))
"
