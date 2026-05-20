#!/bin/bash
FLAG=".claude/.personality-wop-active"
SESSION_FILE=".claude/.personality-wop-session"

input=$(cat)

# 若 flag 不存在，直接略過
[ -f "$FLAG" ] || exit 0

# 取得本次 session_id
CURRENT_SESSION=$(echo "$input" | python3 -c "import json,sys; print(json.load(sys.stdin).get('session_id',''))" 2>/dev/null || echo "")

if [ -n "$CURRENT_SESSION" ]; then
  STORED_SESSION=$(cat "$SESSION_FILE" 2>/dev/null || echo "")

  if [ -z "$STORED_SESSION" ]; then
    # /personality-wop 剛被呼叫，記錄本次 session
    echo "$CURRENT_SESSION" > "$SESSION_FILE"
  elif [ "$STORED_SESSION" != "$CURRENT_SESSION" ]; then
    # 新對話，但 flag 是上一次留下的 — 自動清除，不注入
    rm -f "$FLAG" "$SESSION_FILE"
    exit 0
  fi
fi

MEMORY=".claude/skills/personality-wop/memory"
[ -d "$MEMORY" ] || exit 0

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
