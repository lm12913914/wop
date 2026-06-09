#!/bin/bash
# WOP 行為規則注入 hook（user-global UserPromptSubmit）
# 讀取隨 skill-junction 散佈的 behavioral-rules.md，把累積的行為規則注入每輪 context。
# 由 /wop 的 install-hook.sh 一次性 self-install 到 ~/.claude/settings.json。
RULES="$HOME/.claude/skills/_wop-rules/behavioral-rules.md"
[ -f "$RULES" ] || exit 0
command -v python3 >/dev/null 2>&1 || exit 0
python3 - "$RULES" <<'PY'
import json, sys
rules = [l.rstrip("\n") for l in open(sys.argv[1], encoding="utf-8") if l.startswith("- ")]
if not rules:
    raise SystemExit
ctx = "[WOP 行為規則 — 每輪注入]\n" + "\n".join(rules)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": ctx}}))
PY
