#!/bin/bash
# 冪等安裝/更新 WOP 行為規則注入 hook 到 user-global settings.json。
# 由 /wop 初始化每次呼叫時執行——冪等，故「重新呼叫 /wop 即更新 hook」，
# 即使先前已初始化過也會把 hook 註冊更新為最新。
SETTINGS="$HOME/.claude/settings.json"
INJECT="$HOME/.claude/skills/_wop-rules/inject-rules.sh"
command -v python3 >/dev/null 2>&1 || { echo "[wop] 需要 python3 才能安裝行為規則 hook"; exit 1; }
mkdir -p "$HOME/.claude"
python3 - "$SETTINGS" "$INJECT" <<'PY'
import json, sys, os
settings_path, inject = sys.argv[1], sys.argv[2]
cmd = 'bash "%s"' % inject
try:
    with open(settings_path, encoding="utf-8") as f:
        data = json.load(f)
except Exception:
    data = {}
hooks = data.setdefault("hooks", {})
ups = hooks.setdefault("UserPromptSubmit", [])

def is_ours(entry):
    return any("inject-rules.sh" in h.get("command", "") for h in entry.get("hooks", []))

# 先移除舊的 wop-rules 注入項，再加上最新項 → 達成「更新」（冪等）
ups[:] = [e for e in ups if not is_ours(e)]
ups.append({"hooks": [{"type": "command", "command": cmd}]})

with open(settings_path, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
print("[wop] 行為規則注入 hook 已安裝/更新至", settings_path)
PY
