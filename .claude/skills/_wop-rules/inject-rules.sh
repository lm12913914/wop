#!/bin/bash
# WOP 行為規則注入 hook（user-global UserPromptSubmit）
# 讀取隨 skill-junction 散佈的 behavioral-rules.md，把累積的行為規則注入每輪 context。
# 由 /wop 的 install-hook.sh 一次性 self-install 到 ~/.claude/settings.json。
RULES="$HOME/.claude/skills/_wop-rules/behavioral-rules.md"
[ -f "$RULES" ] || exit 0
command -v python3 >/dev/null 2>&1 || exit 0
python3 - "$RULES" <<'PY'
import json, sys
# 每條 compass 條目格式：- [scope] 正文 ⟨conf:.. ev:.. probe:.. src:..⟩
# 規則只在「最後一個 --- 分隔線之後」（之前是說明/格式範例，不可誤抓）。
# 注入時剝除 ⟨...⟩ metadata（給 attune 判斷用，不進 context），只送 "- [scope] 正文"。
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()
sep = max((i for i, l in enumerate(lines) if l.strip() == "---"), default=-1)
body = lines[sep + 1:]
rules = [l.split("⟨", 1)[0].rstrip() for l in body if l.startswith("- ")]
if not rules:
    raise SystemExit
ctx = "[WOP 行為規則 — 每輪注入]\n" + "\n".join(rules)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": ctx}}))
PY
