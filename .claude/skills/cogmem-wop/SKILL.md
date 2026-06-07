---
name: cogmem-wop
description: >
  cogloop-wop 的跨任務記憶子系統。
  實作三個對應人類記憶機制的操作：
  Mode A（Load）：任務開始時載入相關的蒸餾規律；
  Mode B（Write）：任務結束時過濾顯著認知事件並存入 episodes；
  Mode C（Distill）：定期把 episodes 蒸餾為抽象規律，更新 patterns store。
  只記錄顯著事件（Fi 偏離、Si 衝突、Ni framing 被拒），不是每輪都記。
---

# cogmem-wop

## Intent

為 cogloop-wop 提供跨任務記憶累積能力，近似人類認知功能的三個記憶機制：
自動顯著性過濾（不是全記）、事件蒸餾為規律（不是存原始事件）、規律注入 context（功能性近似底層重寫）。

三個 mode 分別在不同時機由 cogloop-wop 或 user 調用：
Mode A 在 cogloop-wop Setup 之前；Mode B 在 cogloop-wop 完成之後；Mode C 定期由 user 觸發。

---

## Oracle Decl

```
任務類型相似性判斷
  → 「當前任務與哪些過去 episodes 屬於同類型」：agent 判斷，邊界案例升格 user 確認

蒸餾規律的準確性
  → 「從這些 episodes 提取的規律是否準確」：agent 產出候選，user 確認後才寫入 patterns/

Distill 觸發時機
  → 何時執行 Distill（Mode C）：user 決定，agent 不自動觸發

顯著性邊界
  → hwop-fi 「輕微偏離」vs「根本性偏離」的記錄標準：偏離即記錄，輕重在描述中標注
```

---

## Commits

**主類型宣告：三個獨立 Mode，每次調用執行其中一個**

---

### Commit 1：Mode A — Load（任務開始時載入規律）

**intent**：從 patterns/ 中取出與當前任務相關的蒸餾規律，格式化為 cogloop-wop 可注入 running_understanding 的 pattern_context——為 Ni、Si、Fi 提供跨任務的歷史錨點。

**edges**：
- **觸發條件**：cogloop-wop Commit 1（Setup）執行前，由 cogloop-wop 調用
- **讀取 patterns/**：
  - `patterns/task_patterns.md`：過去任務的 Si 層規律（哪類任務有什麼結構傾向）
  - `patterns/framing_patterns.md`：Ni 層規律（哪類問題哪類框架奏效 / 失敗）
  - `patterns/values_core.md`：Fi 層持久值（跨任務一致被標記的價值傾向）
- **相關性過濾**：依任務描述關鍵詞 + 任務類型，從 patterns/ 取出相關條目
  - 若 patterns/ 為空或無相關條目 → 輸出空 pattern_context，標記 `first_task:true`
- **格式化輸出**：
  ```
  pattern_context:
    si_patterns: [相關的任務結構規律，可為空]
    ni_patterns: [相關的框架奏效 / 失敗規律，可為空]
    fi_values:   [跨任務持久的價值傾向，可為空]
    source: [來自 patterns/ 的條目數量，作為可信度指標]
  ```
- **注入指引**：pattern_context 注入 cogloop-wop running_understanding 初始化時，需標注為「過去規律參考，非當前任務事實」——避免錨定偏差覆蓋當前任務的新發現

**oracle**：
- patterns/ 相關性判斷邊界（見 Oracle Decl）

**validation**：
- 正向：patterns/ 已讀取；pattern_context 已產出（即使為空）；注入時有「過去規律參考」標注
- 反向：若直接把過去規律當作當前任務事實注入（無標注）、或跳過相關性過濾全量注入，則此 commit 未通過

**completeness-termination**（宣告依賴型）：pattern_context 是否已產出並準備好注入 cogloop-wop？

**output-compression**：`cogmem_load:[si:N_entries ni:N_entries fi:N_entries first_task:true|false]`

**context-requirements**：當前任務描述；patterns/ 下三個文件

---

### Commit 2：Mode B — Write（任務結束時過濾並存入 episodes）

**intent**：從 cogloop-wop 的任務結果中，只取出顯著認知事件（Fi 偏離、Si 衝突、Ni framing 被拒），以情境完整的格式存入 episodes/——不記錄例行輸出，只記錄有認知旗標的事件。

**edges**：
- **觸發條件**：cogloop-wop 所有 Commits 完成後，由 cogloop-wop 調用，傳入任務摘要 + 所有顯著旗標
- **顯著性過濾（只記錄以下）**：
  - Fi 偏離：hwop-fi 返回「偏離」的任何實例（前置或後置），含描述
  - Si 衝突：hwop-si 識別的矛盾，含具體對立的兩個理解
  - Ni framing 被拒：hwop-fi 前置返回「觸犯 ledger 標記」的 framing，含被拒原因
  - Fe 張力更新：audience_orientation 在任務中途發生顯著修正的記錄
- **若無顯著事件**：記錄一條 `no_significant_events` 條目（確認 Mode B 已執行）；不寫入空文件
- **寫入格式**（每條 episode）：
  ```
  [日期] [任務類型摘要]
  事件類型：[Fi偏離 / Si衝突 / Ni被拒 / Fe修正]
  具體描述：[發生了什麼，涉及哪個方向]
  認知旗標：[為什麼這是顯著的，不是「感覺不太對」而是「[具體原因]」]
  ```
- **不做評估或分析**：只忠實記錄；分析是 Mode C（Distill）的工作

**oracle**：
- 某事件是否足夠「顯著」值得記錄：偏離即記錄（不設最低門檻），輕重在描述中標注

**validation**：
- 正向：所有顯著旗標均已寫入 episodes/；無顯著事件時寫入 `no_significant_events`；每條 episode 有格式完整的四欄位
- 反向：若跳過顯著性過濾全量記錄（日記模式）、或有顯著旗標但未記錄、或格式不完整，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有顯著旗標是否均已寫入 episodes/？

**output-compression**：`cogmem_write:[fi_deviations:N si_conflicts:N ni_rejections:N fe_updates:N total:N]`

**context-requirements**：cogloop-wop 所有 Commits 的 output-compression + 顯著旗標清單

---

### Commit 3：Mode C — Distill（episodes → 抽象規律）

**intent**：把 episodes/ 中累積的具體事件，蒸餾為跨任務可復用的抽象規律，更新 patterns/ 三個文件——模擬人類睡眠中的記憶鞏固過程（具體 → 抽象，事件 → 規律）。

**edges**：
- **觸發條件**：user 明確觸發（不自動執行）；建議在累積 5-10 個任務後觸發
- **分組**：把 episodes/ 中的事件按任務類型 + 事件類型分組
- **蒸餾（每組）**：
  - 「這組 [N] 個具體事件，共同揭示了什麼一般規律？」
  - 規律必須是跨情境可應用的（不是「任務 X 的第 3 輪失敗了」，而是「此類問題的第一個 Ni framing 若包含 Y 特徵往往被拒」）
  - 蒸餾候選由 agent 產出，**提交 user 確認後才寫入 patterns/**
- **寫入 patterns/**：
  - `patterns/task_patterns.md`：Si 層——任務結構傾向
  - `patterns/framing_patterns.md`：Ni 層——框架奏效 / 失敗規律
  - `patterns/values_core.md`：Fi 層——持久價值傾向（跨任務一致被標記的偏離主題）
- **處理後的 episodes**：已蒸餾的 episodes 移至 `episodes/archived/`，不刪除（保留可追溯性）
- **未達蒸餾門檻的 episodes**（同類事件 < 3 個）：保留在 episodes/，等待更多累積

**oracle**：
- 蒸餾規律的準確性（見 Oracle Decl）：agent 產出候選，user 確認後寫入
- 某規律是否真正跨情境可用，還是只是對特定任務的描述：user 確認

**validation**：
- 正向：所有 episodes 均已嘗試分組蒸餾；蒸餾候選已提交 user 確認；user 確認的規律已寫入 patterns/；已處理的 episodes 已移至 archived/
- 反向：若跳過 user 確認直接寫入規律、或蒸餾結果仍是具體事件描述（非抽象規律）、或已蒸餾的 episodes 被刪除而非歸檔，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有有足夠累積的 episode 組是否均已蒸餾並經 user 確認？

**output-compression**：`cogmem_distill:[groups:N patterns_updated:N archived:N remaining_episodes:N]`

**context-requirements**：episodes/ 所有未歸檔事件；patterns/ 現有規律（作為更新基準）

---

## Edges

```
調用順序約束
  → Mode A 在 cogloop-wop Setup 前；Mode B 在 cogloop-wop 完成後；Mode C 獨立觸發
  → 三個 Mode 不得合併為一次調用
  → Mode B 依賴 cogloop-wop 傳入顯著旗標，不得在 cogloop-wop 完成前調用

顯著性過濾義務
  → Mode B 必須只記錄有認知旗標的事件，不得退化為全記（日記模式）
  → 若 cogloop-wop 傳入的旗標清單為空，Mode B 仍需執行並記錄 no_significant_events

過去規律注入標注義務
  → Mode A 注入的 pattern_context 必須標注「過去規律參考」
  → 禁止把過去規律當作當前任務既定事實——它們是提示，不是約束

Distill 非自動義務
  → Mode C 不得在 Mode B 完成後自動觸發
  → 只在 user 明確請求時執行

蒸餾規律的框架層級義務
  → 寫入 patterns/ 的規律必須跨情境可應用，不接受具體事件描述
  → 框架層級判斷由 agent 識別候選，user 最終確認

歸檔不刪除義務
  → 已蒸餾的 episodes 移至 archived/，不刪除
  → archived/ 的內容在 Mode C 中不重新處理（除非 user 明確要求重新蒸餾）
```
