---
name: cogmem-wop
description: >
  council-wop 的跨任務記憶子系統。
  實作三個對應人類記憶機制的操作：
  Mode A（Load）：任務開始時載入相關的蒸餾規律；
  Mode B（Write）：任務結束時過濾顯著認知事件並存入 episodes；
  Mode C（Distill）：每次 Mode B 完成後自動把 episodes 蒸餾為抽象規律，更新 patterns store。
  只記錄顯著事件（Fi 偏離、Si 衝突、Ni framing 被拒），不是每輪都記。
---

# cogmem-wop

## Intent

為 council-wop 提供跨任務記憶累積能力，近似人類認知功能的三個記憶機制：
自動顯著性過濾（不是全記）、事件蒸餾為規律（不是存原始事件）、規律注入 context（功能性近似底層重寫）。

三個 mode 分別在不同時機由 council-wop 或 user 調用：
Mode A 在 council-wop Commit A 之前；Mode B 在 council-wop Commit G 完成之後；Mode C 在每次 Mode B 完成後自動觸發。

---

## Oracle Decl

```
任務類型相似性判斷
  → 「當前任務與哪些過去 episodes 屬於同類型」：agent 判斷，邊界案例升格 user 確認

顯著性邊界
  → hwop-fi 「輕微偏離」vs「根本性偏離」的記錄標準：偏離即記錄，輕重在描述中標注
```

---

## Commits

**主類型宣告：三個獨立 Mode，每次調用執行其中一個**

---

### Commit 1：Mode A — Load（任務開始時載入規律）

**intent**：從 patterns/ 中取出與當前任務相關的蒸餾規律，格式化為 council-wop 可注入 running_understanding 的 pattern_context——為 Ni、Si、Fi 提供跨任務的歷史錨點。

**edges**：
- **觸發條件**：council-wop Commit A 執行前，由 council-wop 調用
- **讀取 patterns/**：
  - `patterns/task_patterns.md`：過去任務的 Si 層規律（哪類任務有什麼結構傾向）
  - `patterns/framing_patterns.md`：Ni 層規律（哪類問題哪類框架奏效 / 失敗）
  - `patterns/values_core.md`：Fi 層持久值（跨任務一致被標記的價值傾向）
- **相關性過濾**：依任務描述關鍵詞 + 任務類型，從 patterns/ 取出相關條目
  - 若 patterns/ 為空或無相關條目 → 輸出空 pattern_context，標記 `first_task:true`
- **格式化輸出**：
  ```
  pattern_context:
    tension_patterns: [此任務類型常出現的張力類型 + urgency 分布]
    resolution_patterns: [哪類張力用哪類方式成功消解]
    fi_values: [跨任務持久的價值傾向]
    source: [來自 patterns/ 的條目數量，作為可信度指標]
  ```
- **注入指引**：pattern_context 注入 council-wop tension_landscape 初始化時，作為低urgency 的預期張力——標注為「過去規律推測，非當前任務確認」，避免覆蓋當前任務的實際張力發現

**oracle**：
- patterns/ 相關性判斷邊界（見 Oracle Decl）

**validation**：
- 正向：patterns/ 已讀取；pattern_context 已產出（即使為空）；注入時有「過去規律參考」標注
- 反向：若直接把過去規律當作當前任務事實注入（無標注）、或跳過相關性過濾全量注入，則此 commit 未通過

**completeness-termination**（宣告依賴型）：pattern_context 是否已產出並準備好注入 council-wop？

**output-compression**：`cogmem_load:[si:N_entries ni:N_entries fi:N_entries first_task:true|false]`

**context-requirements**：當前任務描述；patterns/ 下三個文件

---

### Commit 2：Mode B — Write（任務結束時過濾並存入 episodes）

**intent**：從 council-wop 的任務結果中，取出 high-urgency 張力及其消解路徑，以情境完整的格式存入 episodes/——記錄張力的類型、如何被識別、如何被消解（或未被消解），作為未來規律蒸餾的原料。

**edges**：
- **觸發條件**：council-wop Commit G 完成（或 N/A 確認）後，由 council-wop 調用，傳入最終 tension_landscape
- **顯著性過濾（只記錄以下）**：
  - 所有曾達到 urgency:high 的張力（無論最終是否消解）
  - 任何觸發 interrupt_signal urgency=high 的事件
  - t_fe_core 的識別與最終消解方式
  - values_ledger 在任務中新增的 core 級條目
- **若無顯著張力**：記錄一條 `no_significant_tensions` 條目（確認 Mode B 已執行）
- **寫入格式**（每條 episode）：
  ```
  [日期] [任務類型摘要]
  張力類型：[fi / fe / si / ne / ni + urgency]
  張力描述：[具體的張力內容]
  識別方式：[哪個 hwop-* 在哪一輪識別到它，是否有 interrupt_signal]
  消解方式：[如何被消解的 / 未消解原因]
  ```
- **不做評估或分析**：只忠實記錄張力的生命週期；分析是 Mode C（Distill）的工作

**oracle**：
- 某張力是否足夠「顯著」值得記錄：urgency=high 的張力必記錄，medium 的選擇性記錄

**validation**：
- 正向：所有 high urgency 張力及其消解路徑已寫入 episodes/；無顯著張力時寫入 `no_significant_tensions`；每條 episode 有完整四欄位
- 反向：若跳過顯著性過濾全量記錄（日記模式）、或有 high urgency 張力但未記錄、或格式不完整，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有顯著旗標是否均已寫入 episodes/？

**output-compression**：`cogmem_write:[fi_deviations:N si_conflicts:N ni_rejections:N fe_updates:N total:N]`

**context-requirements**：council-wop 所有 Commits 的 output-compression + 顯著旗標清單

**自動觸發**：Mode B 完成後立即執行 Mode C（Commit 3），不需要 user 確認

---

### Commit 3：Mode C — Distill（episodes → 抽象規律）

**intent**：把 episodes/ 中累積的具體事件，蒸餾為跨任務可復用的抽象規律，更新 patterns/ 三個文件——模擬人類睡眠中的記憶鞏固過程（具體 → 抽象，事件 → 規律）。

**edges**：
- **觸發條件**：Mode B（Commit 2）完成後自動執行
- **分組**：把 episodes/ 中的事件按任務類型 + 事件類型分組
- **蒸餾（每組）**：
  - 「這組 [N] 個具體事件，共同揭示了什麼一般規律？」
  - 規律必須是跨情境可應用的（不是「任務 X 的第 3 輪失敗了」，而是「此類問題的第一個 Ni framing 若包含 Y 特徵往往被拒」）
  - 蒸餾候選產出後進入 challenger 驗證，通過後才寫入 patterns/
- **Ti 驗證（每條候選，subagent 執行）**：
  - 以 subagent 呼叫（獨立 context，不接收蒸餾過程的推理；每條候選各自獨立呼叫）
  - 接收：候選規律文字 + 對應的 episodes 清單
  - 問一：「這條規律能描述一個可觀察的邊界反例嗎？這個反例讓規律失效，還是只是縮小了適用範圍？」
  - 問二：「這是從多個 episodes 歸納的真實跨情境規律，還是對這幾個 episodes 共同特徵的摘要描述？」
  - **通過**（能識別邊界但規律仍成立，且非摘要描述）→ 寫入 patterns/
  - **未通過**（無法識別邊界、或確認為具體描述）→ 保留在 episodes/，標記 `abstraction_pending`，等待更多累積
- **寫入 patterns/**：
  - `patterns/task_patterns.md`：Si 層——任務結構傾向
  - `patterns/framing_patterns.md`：Ni 層——框架奏效 / 失敗規律
  - `patterns/values_core.md`：Fi 層——持久價值傾向（跨任務一致被標記的偏離主題）
- **處理後的 episodes**：已蒸餾的 episodes 移至 `episodes/archived/`，不刪除（保留可追溯性）
- **未達蒸餾門檻的 episodes**（同類事件 < 3 個）：保留在 episodes/，等待更多累積

**oracle**：
- 任務類型相似性判斷邊界（見 Oracle Decl）：agent 判斷，邊界案例升格 user 確認
- Challenger subagent 無法裁定的邊界案例 → 升格 user

**validation**：
- 正向：所有 episodes 均已嘗試分組蒸餾；每條候選均已通過 Ti 驗證；通過的規律已寫入 patterns/；未通過的保留在 episodes/ 並標記 `abstraction_pending`；已蒸餾的 episodes 已移至 archived/
- 反向：若跳過 Ti 驗證直接寫入、蒸餾結果為具體描述（非抽象規律）、或已蒸餾的 episodes 被刪除而非歸檔，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有有足夠累積的 episode 組是否均已蒸餾、通過 challenger 驗證，且分別寫入 patterns/ 或標記 `abstraction_pending`？

**output-compression**：`cogmem_distill:[groups:N patterns_updated:N archived:N remaining_episodes:N]`

**context-requirements**：episodes/ 所有未歸檔事件；patterns/ 現有規律（作為更新基準）

---

## Edges

```
調用順序約束
  → Mode A 在 council-wop Commit A 前；Mode B 在 council-wop Commit G 完成後；Mode C 在 Mode B 完成後自動執行
  → 三個 Mode 不得合併為一次調用
  → Mode B 依賴 council-wop 傳入顯著旗標，不得在 council-wop Commit G 完成前調用
  → Mode C 不依賴 user 觸發，Mode B 完成即自動啟動

顯著性過濾義務
  → Mode B 必須只記錄有認知旗標的事件，不得退化為全記（日記模式）
  → 若 council-wop 傳入的旗標清單為空，Mode B 仍需執行並記錄 no_significant_events

過去規律注入標注義務
  → Mode A 注入的 pattern_context 必須標注「過去規律參考」
  → 禁止把過去規律當作當前任務既定事實——它們是提示，不是約束

Ti 驗證義務（Mode C）
  → 每條蒸餾候選必須通過 Ti 驗證才可寫入 patterns/（問：能識別邊界反例嗎？是跨情境規律還是摘要？）
  → Ti 驗證以 subagent 執行：獨立 context，不接收蒸餾過程的推理，每條候選各自獨立呼叫
  → 未通過的候選保留在 episodes/ 並標記 abstraction_pending，不得刪除或忽略
  → Ti 無法裁定的邊界案例升格 user

蒸餾規律的框架層級義務
  → 寫入 patterns/ 的規律必須跨情境可應用，不接受具體事件描述
  → 框架層級由 Ti 驗證確認；無法裁定時升格 user

歸檔不刪除義務
  → 已蒸餾的 episodes 移至 archived/，不刪除
  → archived/ 的內容在 Mode C 中不重新處理（除非 user 明確要求重新蒸餾）
```
