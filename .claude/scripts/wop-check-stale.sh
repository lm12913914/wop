#!/bin/bash
# WOP fingerprint：偵測 principle 變更，事件驅動標記「可能 stale、待重評」的 skills。
#
# 動機：產物（skill/lens/compass commit）依賴 principles；principle 升級後，
#       依賴它的舊產物會「沉默陳舊」——不喊痛卻已劣。需求驅動的懶惰翻新抓不到
#       不冒缺口的沉默陳舊。本工具把它轉成事件信號。
#
# 設計（最小版）：中央存每個 principle 的內容 hash，被呼叫時比對；hash 變了的
#       principle，用 grep 即時推導「哪些 skill 引用它」並列為待重評。
#       事件驅動非 sweep：只在被呼叫（通常於 wop-modifier 改完 principle 後）時跑；
#       只標真的引用了「變更的」principle 的 skill——付出與收穫成正比。
#
# 完整性強度：枚舉依賴型——以「skill 文字是否字面引用 principle 名」為依賴判據，
#       可能漏掉隱式依賴（未具名引用），也可能誤報（提及但不依賴）。
#       更精確版需每產物顯式宣告 principle 依賴（distributed fingerprint，較重）。
#
# 用法：bash .claude/scripts/wop-check-stale.sh   （首次跑＝建立基線，不報 stale）

set -euo pipefail
SKILLS_DIR="$(cd "$(dirname "$0")/../skills" && pwd)"
HASHFILE="$(dirname "$0")/wop-principle-hashes.txt"
TMP="$(mktemp)"
declare -a changed=()

for p in "$SKILLS_DIR"/*-principles/SKILL.md; do
  [ -f "$p" ] || continue
  name="$(basename "$(dirname "$p")")"
  h="$(sha1sum "$p" | cut -d' ' -f1)"
  printf '%s %s\n' "$name" "$h" >> "$TMP"
  if [ -f "$HASHFILE" ]; then
    old="$(awk -v n="$name" '$1==n{print $2}' "$HASHFILE")"
    [ -n "$old" ] && [ "$old" != "$h" ] && changed+=("$name") || true
  fi
done

if [ ! -f "$HASHFILE" ]; then
  echo "[fingerprint] 首次執行：建立 principle hash 基線（無待重評）。"
elif [ "${#changed[@]}" -eq 0 ]; then
  echo "[fingerprint] 無 principle 內容變更，無待重評。"
else
  echo "[fingerprint] 偵測到 ${#changed[@]} 條 principle 變更，受影響 skills（可能 stale，待重評）："
  for c in "${changed[@]}"; do
    base="${c%-principles}"
    echo "  ▸ $c 變更 → 引用它的 skill："
    grep -rlE -e "$c" -e "\b$base\b" "$SKILLS_DIR"/*/SKILL.md 2>/dev/null \
      | grep -v "/$c/SKILL.md" \
      | while read -r f; do echo "      - $(basename "$(dirname "$f")")"; done
  done
  echo "  → 建議：對上列 skill 走 renovate-wop（翻新）或 intake 重評。事件驅動、付出與收穫成正比。"
fi

mv "$TMP" "$HASHFILE"
