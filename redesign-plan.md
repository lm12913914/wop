# Context

新版 skill-creator-wop 已完成（Phase 0-7 架構，含強制 domain 探索、6 層枚舉、雙測試）。現有其他 WOP executable skill 均尚未升級至新架構。

核心設計原則（與 skill-creator-wop 重設計時相同）：
- **舊版 skill 內容不可進入設計 context** → averaging 效應會讓舊架構污染新設計
- **使用獨立 Explore agent 提取 intent** → 主 agent context 只有 intent 摘要，結構性隔絕全文污染
- **從 wop/SKILL.md 出發，從零設計** → 提取 intent 後丟棄舊內容，使用 wop/SKILL.md 作為設計框架
- **不使用 Fixed Examples** → Fixed Example 固化特定執行路徑，與「保護路徑獨立不變量」的 WOP 核心衝突，屬於 overfitting

**執行政策**：執行過程中所有 user oracle 確認一律通過（有 v0 可恢復）。

---

# 依賴分析

```
think-wop ────┐→ exhaust-wop 的深探核心
exhaust-wop ──┤→ skill-creator-wop Phase 0（強制 domain 探索）
              │
compile-wop ──┤→ skill-creator-wop Phase 7 / wop-modifier 結尾
wop-modifier ─┘→ skill-creator-wop Phase 7（implicit principles 升格）

explain-wop ──┐
taste-mining ─┤→ proxy-wop（路由目標）
compile-taste-wop
personality-wop（相對獨立）
```

---

# 執行順序

| 順序 | Skill | 意圖摘要（Explore agent 提取後作為設計 context） | 狀態 |
|------|-------|--------------------------------------------------|------|
| ~~1~~ | ~~think-wop~~ | ~~對任意問題識別對應數學空間結構，在子空間內深探，不退化為 averaging~~ | ✅ 已完成（user 手動） |
| 1 | exhaust-wop | 給定任意任務，窮舉所有高價值方向後才輸出；user 最少介入 | v0 已存，待執行 |
| 2 | compile-wop | 掃描所有 principles 間的結構性交叉，產出透鏡型 Harness，更新受影響 skill | 未開始 |
| 3 | wop-modifier | 修改 principles 文件，保持 WOP 架構合法性，觸發 compile-wop | 未開始 |
| 4 | explain-wop | 對任意 WOP 概念或 skill 進行深度解釋，使 user 達到「喔在講這個」的定向感 | 未開始 |
| 5 | taste-mining | 從具體案例中提取可操作的 yes/no 邊界規則（品味標準） | 未開始 |
| 6 | compile-taste-wop | 掃描品味 domain 之間的跨越結構，產出品味 lens | 未開始 |
| 7 | proxy-wop | 以品味標準代替 user 面對任何任務；拓樸識別→commit 推導→執行→驗收 | 未開始 |
| 8 | personality-wop | 讓 agent 在對話中代入並演化完整人格狀態 | 未開始 |

---

# 每個 Skill 的執行步驟

**Step A：儲存 v0（git 操作，直接執行）**
```bash
git show origin/main:.claude/skills/<skill>/SKILL.md > /home/user/wop/.claude/skills/<skill>/SKILL.md.v0
git add .claude/skills/<skill>/SKILL.md.v0
git commit -m "save <skill> origin/main as v0"
git push -u origin claude/short-story-writing-9rm0v
```

**Step B：獨立 Explore agent 提取 intent**
- 派 Explore subagent 讀取現有 SKILL.md，輸出 intent 摘要（≤200 字）
- 主 agent 只接收摘要，不讀全文

**Step C：產出（使用新版 skill-creator-wop）**
- 呼叫新版 skill-creator-wop，以 Step B 的 intent 摘要作為唯一舊版 context
- Phase 0：think-wop 或 exhaust-wop 執行 domain 探索（已設計完成的用新版；尚未設計的用舊版）
- Phase 1-4：framing + 6 層枚舉 + commit 定義 + oracle decl + edges
- Phase 6：Lens Edges Used 效果驗證
- Phase 7：隱含 principles 偵測（若有新 principles → wop-modifier → compile-wop）

> 注：Phase 5（固化）已從 skill-creator-wop 永久移除，不存在於新版中。

**Step D：commit & push**
```bash
git add .claude/skills/<skill>/SKILL.md
git commit -m "redesign <skill> to new WOP architecture"
git push -u origin claude/short-story-writing-9rm0v
```

---

# 特殊注意事項

- **exhaust-wop（#1）**：v0 已存（commit 8ed6151），可跳過 Step A 直接進入 Step B；Phase 0 用**新版** think-wop（user 已手動完成）
- **compile-wop（#3）**：Harness 透鏡效果的設計門檻高；commits 重點在「透鏡 vs. 查找表」不變量
- **proxy-wop（#8）**：654 行，是系統主入口；Explore agent 提取 intent 後從零設計，commits 涵蓋拓樸識別 + 品味標準映射 + 執行驗收三個核心不變量
- **每個 skill 完成後**：若 Phase 7 觸發 compile-wop，須等 compile-wop 完成後才算該 skill 完成
- **8 個 skill 全部完成後**：執行最終 compile-wop 確認 lens 更新完整

---

# 額外任務

- **skill-creator-wop Phase 5 移除**：✅ 已完成（commit 381b970）。Phase 5 及所有相關引用（edges 序列、幾何設計型 commit、oracle decl、solidify-principles lens edges）均已移除。

---

# 平行執行策略

每個 skill 的重寫可派**獨立 agent** 執行，彼此之間不產生 context 干涉。

每個 agent 收到的 context：
- 本計劃文件（執行政策、執行步驟、特殊注意事項）
- `wop/SKILL.md`（WOP 架構框架）
- 該 skill 的 intent 摘要（由 Explore subagent 提取，≤200 字）
- skill-creator-wop 呼叫權限

各 skill 間依賴關係決定是否可並行（無依賴 → 可並行；下表無依賴的 skill 可同批啟動）：
- exhaust-wop → 需先完成（後續 skill 的 Phase 0 用它）
- compile-wop、wop-modifier → 互相依賴，依序執行
- explain-wop、taste-mining、compile-taste-wop、proxy-wop、personality-wop → 可在 exhaust-wop 完成後並行

---

# 執行過程中的 principles 處理

執行期間，若任何 skill 的 Phase 7 觸發新增 principles（wop-modifier 呼叫）：
- **不在當下執行 compile-wop**，直接記錄「哪個 skill 新增了哪個 principles」
- 等所有 8 個 skill 全部完成後，**執行一次最終 compile-wop**，整合所有 principles 變更
- compile-wop 的所有 user oracle 確認一律通過

---

# 最終報告格式

所有 skill 完成、最終 compile-wop 完成後，產出報告。報告以 git diff 為依據，包含：

## 1. 各 Skill 比較
對每個重寫的 skill，輸出：
- **Skill 名稱**
- **v0 → 新版**：2-3 句話說明核心架構差異（主類型改變、新增哪類 commit、oracle 邊界變化等）

## 2. Principles 變動
- 新增的 principles（名稱 + 一句話說明新增了什麼標準）
- 修改的 principles（名稱 + 一句話說明修改方向）

## 3. Compile 結果
- 本次 compile-wop 新增的 lens edges（列出 [A × B] 形式）
- 受影響並更新的 skill 清單

## 4. 其他觀察（agent 補充）
- 任何在執行過程中值得記錄的設計決策或結構發現

---

# 完整性終止條件

> 剩餘 8 個 skill 全部完成後（think-wop 已由 user 手動完成），每個 SKILL.md 含 Phase 0-4 + 6-7 的完整結構（無 Phase 5 Fixed Examples），且主 agent context 在設計每個 skill 時只接觸過 intent 摘要而非舊版全文？

---

# 驗證

```bash
for skill in exhaust-wop compile-wop wop-modifier explain-wop taste-mining compile-taste-wop proxy-wop personality-wop; do
  echo "=== $skill ==="
  grep -c "## Commits\|主類型\|## Lens Edges Used\|## Oracle Decl\|## Edges" \
    /home/user/wop/.claude/skills/$skill/SKILL.md
done
```
每個 skill 應回傳 5（含上述欄位各一，無 Fixed Examples 欄位）。
