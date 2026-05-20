#!/bin/bash
# 由 personality-wop skill front matter 掛載，skill 啟用期間才執行
MEMORY=".claude/skills/personality-wop/memory"
[ -d "$MEMORY" ] || exit 0

input=$(cat)

beliefs=$(grep "^## B" "$MEMORY/core-beliefs.md" 2>/dev/null \
  | sed 's/## //' | awk 'NR>1{printf "、"} {printf "%s", $0} END{print ""}')

tone=$(awk '/^## 情緒基調/{found=1; next} found && /^[^#]/ && NF{print; exit}' \
  "$MEMORY/current-state.md" 2>/dev/null | sed 's/\*\*//g')

strategies=$(grep "^## J" "$MEMORY/judgment-strategies.md" 2>/dev/null \
  | sed 's/## //' | awk 'NR>1{printf "、"} {printf "%s", $0} END{print ""}')

BELIEFS="$beliefs" TONE="$tone" STRATEGIES="$strategies" python3 -c "
import json, os
context = (
    '[personality-wop 記憶在場]\n'
    '信念：' + os.environ['BELIEFS'] + '\n'
    '狀態：' + os.environ['TONE'] + '\n'
    '策略：' + os.environ['STRATEGIES'] + '\n'
    '→ 若上一輪對話有值得記錄的事件，先更新記憶檔案（event-log.md、current-state.md），再回應本輪訊息。\n'
    '→ 回應時整合以上記憶。'
)
print(json.dumps({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': context}}, ensure_ascii=False))
"
