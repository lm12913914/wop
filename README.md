# WOP — Warrant Output Properties

一套以「結構性承諾」取代「導航步驟」的 AI Agent skill 設計架構。

核心主張：**commits** 只宣告輸出必須具備的結構屬性，不描述執行路徑；**edges** 可以包含執行路徑，但只有 agent 讀入 principles 後仍無法推導的部分才合法——能推導的是耦合，應移除。

---

## 為什麼需要 WOP

傳統 skill / prompt 設計有兩個失效模式：

**路徑規格化**：把每一步都寫死。LLM 能力進步後，這些規格不只多餘，還會成為阻力。

**清單取代目標**：把任務拆成步驟清單，但清單本身無法告訴你自己不完整——缺失的約束永遠不會自己浮現。

WOP 的解法：commits 宣告「輸出必須是什麼形狀」，不寫「每步怎麼走」的導航指令。edges 可以有執行路徑，條件是 agent 讀入 principles 後推導不出來——推導得出就是耦合，應從 skill 移除。終止條件對應 intent，不對應步驟清單。

**一個意料之外的觀察**：完整運行的 WOP 系統在結構上等價於一個 agent——lens 是 system prompt、proxy-wop 是 orchestrator、taste-standards 是記憶、skill 系統是工具集。但這個架構從來不是被設計出來的：WOP 從「怎麼寫出好約束」這個問題出發，跟著原則走到底，memory、routing、orchestration 自然從第一性原理裡長出來。這說明 agent 的核心組件不是設計選擇，而是足夠嚴格的約束系統的必然結果。與手寫 agent 的根本差異：WOP 的路由是推斷的，不是 hardcoded 的——新增 skill 不需要修改 orchestrator。

---

## 三層架構

```
Layer 1 — Principles（外骨骼）
  定義合法標準、防止結構性失效

Layer 2 — Skills（操作編碼）
  編碼 domain-specific 執行邊界：劃分方式 + 綜合操作 + 終止條件

Layer 3 — Fixed Examples（深度錨點）
  住在 skill 內部的高品質走透案例，補 Layer 1/2 管不到的深度層
```

---

## Skill 結構

每個 WOP 合規的 skill 包含四個欄位：

```
intent      → 以可驗收結果表達，不以清單表達
oracle_decl → agent 執行時結構性感知不到的事
edges       → domain-specific 約束（禁區邊界 + 不可從 principles 推導的執行路徑）
commits     → 對輸出不變量的結構性承諾（正向宣告，依結構類型分組）
```

---

## Skills 同步

此 repo 是所有 skill 的**唯一正本 (source of truth)**。

```
.claude/skills/<name>/SKILL.md   ← skill 內文（name 須與資料夾名稱一致）
scripts/sync_skills.py           ← 推送至 claude.ai 的同步腳本（stdlib only）
.claude/skills/.skill-ids.json   ← skill 名 → Claude skill_id（自動生成）
```

### 三個同步目標

| 同步目標 | 機制 | 操作方式 |
|---|---|---|
| **Claude Code**（此工作區） | `.claude/skills` 自動讀取 | `git pull` |
| **GitHub repo** | 此 repo 本身 | `git add / commit / push` |
| **Claude chat**（claude.ai） | Skills API（與 git 無連動） | `python scripts/sync_skills.py push` |

> Skills API 讀取時只返回 metadata，skill 內文無法從 claude.ai 下載。
> 「取入」永遠是「把檔案放進此 repo」的方向。

### 常用指令

```bash
# 將現有 skill 資料夾或 zip 取入 repo
python scripts/sync_skills.py import ~/some/skill-folder
python scripts/sync_skills.py import ./bundle.zip --name my-skill

# 推送至 claude.ai（初次自動 create，之後自動建新版本）
export ANTHROPIC_API_KEY=sk-...
python scripts/sync_skills.py push           # 全部 skills
python scripts/sync_skills.py push my-skill  # 單一 skill

# 查看 claude.ai 上的 skill 清單（metadata）
python scripts/sync_skills.py list

# 建立 symlink 至 ~/.claude/skills，供所有本地專案使用
python scripts/sync_skills.py link
```

典型流程：`import` → `git commit && push` → `python scripts/sync_skills.py push`

---

## 任務執行入口：proxy-wop

所有任務執行以 `proxy-wop` 為強制入口。UserPromptSubmit hook 在每輪開始時自動注入此要求。

**例外：** 任何以 WOP 系統本身為操作對象的任務（修改／讀取 skill、principles、hooks、CLAUDE.md 等 WOP 架構組件）可直呼對應 skill。

```
任意任務
  │
  └── proxy-wop（強制入口）
        │
        ├── 讀入品味 lens → 識別相關 domain → 充分性檢查
        │
        ├── 有 WOP skill + 品味標準 → 向你提出三選一（A / B / C）
        ├── 只有 WOP skill          → 提計畫 → 執行
        ├── 只有品味標準            → 合成 temp-skill → 提計畫 → 執行
        ├── 兩者皆無                → 詢問是否先建立標準
        │
        └── 執行後詢問補充案例 → 更新標準 → 更新品味 lens
```

---

## 品味標準系統

WOP 提供一套以**你自己的判斷標準**代替你執行任意任務的機制。proxy-wop 執行時自動讀入相關 domain 標準並套用。

```
.claude/taste-standards/
  ├── {domain}.md     ← 各領域的品味邊界型標準（taste-mining 產出）
  ├── lens.md         ← 跨 domain cross-proposition（compile-taste-wop 產出）
  └── .lens-manifest.json
```

**跨 domain 組合：** 品味 lens 的 cross-proposition（如 `[code-review × writing]`）在任務需要時作為獨立標準進入執行計畫，而非只是兩份標準的並列引用。

**尚無品味標準時：** proxy-wop 詢問是否先建立標準（`/taste-mining`），或直接依 agent 判斷執行並記錄此維度未覆蓋。這是設計預期行為，目的是系統性地暴露未覆蓋的 domain，引導品味標準庫成長。

---

## 如何開始

**WOP skill 設計工具：**

| 目標 | 呼叫 |
|---|---|
| 建立新 skill 或修改現有 skill | `/skill-creator-wop` |
| 修改現有 principles | `/wop-modifier` |
| 重新 compile Harness（lens） | `/compile-wop` |
| 了解 WOP 系統 | `/wop` |

**品味標準工具：**

| 目標 | 呼叫 |
|---|---|
| 以品味標準代替你執行任務 | `/proxy-wop` |
| 提取某領域的品味標準 | `/taste-mining` |
| 編譯跨 domain 品味 lens | `/compile-taste-wop` |
