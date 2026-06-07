---
name: cogloop-wop
description: >
  以榮格八維認知功能作為完備認知操作分類系統對任意任務進行動態執行。
  主要狀態為 tension_landscape（張力景觀）：認知活動的驅動力是消解未解決的張力，而非累積知識。
  每個認知操作的輸出攜帶 interrupt_signal；高 urgency 信號動態改變執行路徑，模擬人類認知的並發觸發。
  Coordinator 管理 tension_landscape，每輪 Iteration Subagent 針對一個選定張力進行消解。
---

# cogloop-wop

## Intent

對任意任務，以張力驅動的認知迴圈執行——
不是「做任務並累積理解」，而是「被未解決的東西驅動，直到它們被消解」。

Setup 初始化 tension_landscape；Execution Loop 中 Coordinator 管理張力集合、選定最核心的張力委派 Iteration Subagent 消解；終止條件是受眾的核心張力被化解，而非步驟完成。

---

## Primary State：tension_landscape

```
== tension_landscape ==

[meta]
task_meaning: [Fi 確立——這任務重要因為...]
audience_state: [Fe 維護——受眾目前帶著...，需要...才能感覺解決了]
values_ledger: [Fi 跨步累積——[v1: 價值傾向描述], [v2: ...]]

[active_tensions]
t1 [fi, urgency:high] [具體張力描述]
t2 [ne, urgency:medium] [具體張力描述]
t3 [si, urgency:low] [具體張力描述]

[resolved_tensions]
t0 [fe, resolved:round_N] [被消解的張力] → [如何消解的]

[monitoring]
[持續監控的背景張力，不需要直接迭代，但若被觸犯立即升格 active]
```

**張力類型**：
- `fi`：價值張力（做這件事是否真實/誠實/有意義）
- `fe`：受眾張力（受眾的核心需求是否被滿足）
- `ni`：框架張力（當前框架是否抓到最核心的東西）
- `ne`：探索張力（有沒有沒注意到的重要角度）
- `si`：連貫張力（新發現與已建立的東西是否矛盾）
- `te`：輸出張力（產出是否能被受眾有效消費）

---

## interrupt_signal

每個 hwop-* 操作的輸出末尾必須攜帶：

```
[interrupt]
type: none | fi_value_violation | ne_new_tension | ni_reframe | si_contradiction | fe_audience_shift
urgency: high | medium | none
content: [若有，是什麼]
suggested_next: [若有，建議插入哪個 hwop-*]
```

urgency=high → 當前序列中下一步改為 suggested_next（而非計劃中的下一步）；完成後繼續原序列。

---

## Oracle Decl

```
張力重要性排序
  → 「哪個張力現在最值得處理」：hwop-ni 判斷，有歧義時升格 user

受眾核心張力識別
  → 「受眾帶來的最根本需求是什麼」：hwop-fe B-source 自答，邊界案例升格 user

終止充分性
  → 「受眾核心張力是否真正化解，還是只是被繞過」
  → 直接調用：user oracle
  → 被 council-wop 包裹：由 challenger continue_verdict + coordinator hwop-fe 雙重機制接管；user oracle 降為雙重機制仍無法收斂時的最終升格條件

interrupt_signal 處理邊界
  → urgency=medium 的 interrupt 是否也需要即時處理：agent 判斷，可選擇記錄後繼續
```

---

## Commits

**主類型宣告：Sequential Chain with Iterator Phase**

---

### Commit 1：Tension Initialization（張力初始化）

**intent**：tension_landscape 已從任務描述初始化——包含 Fi 的價值張力、Fe 的受眾張力、Ne 識別的未知張力，以及 hwop-ni 選定的第一個目標張力——為 Execution Loop 提供被驅動的起點，而非知識清單。

**edges**：
- **refs 前置**：讀入 refs/ 下所有私有工具文件
- **cogmem-wop Mode A（Load）**：從 patterns/ 載入此任務類型的預期張力，注入 tension_landscape 初始 active_tensions（urgency:low，標注為「過去規律推測」）
- **phase-preproc-wop**（Type B 補償）
- **Step 1 — hwop-fi（價值張力確立）**：
  - 問：「這個任務，做它讓你感到什麼價值上的張力？為什麼它重要？做它如果做得不誠實，會違反什麼？」
  - 產出：task_meaning + 初始 fi-type tensions（加入 active_tensions）+ 初始 values_ledger 條目
  - 攜帶 interrupt_signal
- **Step 2 — hwop-fe（受眾張力確立）**：
  - 問：「受眾帶著什麼問題或緊張感過來？他們的核心張力是什麼？如果任務結束他們還帶著這個，就代表失敗了。」
  - 產出：audience_state + 初始 fe-type tension（加入 active_tensions）
  - 攜帶 interrupt_signal
- **Step 3 — hwop-ne（未知張力識別）**：
  - 問：「看著這個任務，什麼張力、缺口或隱患立刻浮現？有什麼可能是錯的，而你不知道？」
  - 產出：ne-type tensions（加入 active_tensions）
  - 攜帶 interrupt_signal
- **Step 4 — hwop-ti（張力集合分類）**：
  - 問：「以上所有張力，urgency 各是什麼？有哪些是 active、哪些只需 monitoring？」
  - 產出：分類後的 tension_landscape（每個張力有 urgency 標注）
- **Step 5 — hwop-ni（初始目標張力選定）**：
  - 問：「給定整個 tension_landscape，哪個張力現在最核心——解決它最能讓其他張力鬆動？」
  - 產出：第一個目標張力（標注為「當前要處理的」）
  - 攜帶 interrupt_signal
- **Interrupt 處理**：若任何步驟產生 urgency=high interrupt → 立即插入 suggested_next 步驟後再繼續

**oracle**：受眾核心張力識別充分性（見 Oracle Decl）

**validation**：
- 正向：tension_landscape 包含 fi/fe/ne 三類張力；urgency 已標注；第一個目標張力已選定
- 反向：若 tension_landscape 只有方向清單（無張力描述）、urgency 未標注、或無 fi/fe 張力，則此 commit 未通過

**completeness-termination**（宣告依賴型）：tension_landscape 是否已初始化，且包含至少一個 high-urgency 張力？

**output-compression**：`init:[tensions:N fi:N fe:N ne:N urgency_dist:high/med/low=X/Y/Z first_target:t_id]`

**context-requirements**：N/A（chain 起點）

---

### Commit 2：Tension Resolution Loop（張力消解迴圈）

**intent**：Coordinator 以 tension_landscape 管理迴圈——每輪選定最核心的未解決張力，委派 Iteration Subagent 消解；Iteration 中每個認知操作均攜帶 interrupt_signal，高urgency 信號動態插入步驟；終止由 hwop-fe 判定受眾核心張力化解，而非步驟完成。

**edges**：

**Coordinator 全局持有**：tension_landscape（含 meta + active + resolved + monitoring）

**每輪 Coordinator 操作序列**：
1. **張力景觀審視**：active_tensions 中 urgency 分布？有無需要立即處理的 high urgency 張力？
2. **hwop-ne**（問句形式 B）[Type B — 被 council 包裹時，此步由 Challenger Subagent 的 new_tension 輸出承擔]：「上輪消解後，有沒有新的張力浮現？有什麼之前沒注意到的？」
   → 新張力加入 active_tensions
3. **hwop-ni**（問句形式 C）[Type B — 被 council 包裹時，此步由 Executor Subagent brief call 承擔]：「給定整個 tension_landscape，哪個張力現在最核心？」
   → 選定目標張力 + 攜帶 interrupt_signal
4. 情境化目標張力後傳給 Iteration Subagent
5. 接收回傳：`resolved_tensions + new_tensions + interrupt_signals`
6. 處理所有 high urgency interrupt_signals（插入相應 hwop-* 步驟）
7. **hwop-fe**（問句形式 B）[Type B — 被 council 包裹時，此步由 Executor Subagent brief call 的 stop_verdict 承擔]：「本輪消解後，受眾的張力狀態是什麼？audience_state 需要更新嗎？」
   → 更新 meta.audience_state；新受眾張力加入 active_tensions
8. **hwop-ti**（問句形式 B）：「更新 tension_landscape：哪些張力已解決？哪些需調整 urgency？哪些是新的？」
9. **hwop-fe**（問句形式 C，終止判斷）[Type B — 被 council 包裹時，由 executor stop_verdict + challenger continue_verdict 雙重機制取代]：「受眾的核心張力（t_fe_core）是否已化解？受眾帶著現在的產出離開，他們的核心緊張感消失了嗎？」
   → 化解 → 進入 Commit 3；未化解 → 下一輪

**Iteration Subagent（每輪獨立 context）**：
- 輸入：目標張力 + tension_landscape 摘要 + task_meaning + audience_state

執行序列（動態，因 interrupt 可變）：
```
Step 1: hwop-ni（形式A）
  → 「給定這個張力，什麼單一 framing 最能抓住它的核心？」
  → commit + interrupt_signal
  → [若 urgency=high → 立即執行 suggested_next，完成後繼續 Step 2]

Step 2: hwop-fi（前置，形式A）
  → 「這個 framing 是否創造了價值張力？是否觸犯 values_ledger？」
  → value tension check + interrupt_signal
  → [若 urgency=high → 回到 Step 1 修正 framing]

Step 3: Se（執行）
  → 在 framing context 下直接產出
  → execution output + interrupt_signal
  → [若 urgency=high → 立即執行 suggested_next 後繼續 Step 4]

Step 4: hwop-ni（形式B）
  → 「這步揭示了什麼？目標張力是否被消解、澄清、還是分裂成更細的張力？」
  → tension resolution assessment + interrupt_signal

Step 5: hwop-fi（後置，形式B）
  → 「這個產出是否創造了新的價值張力？更新 values_ledger。」
  → value tension update + interrupt_signal

Step 6: hwop-si（形式B）
  → 「這個產出與已消解的張力是否一致？是否製造了新的連貫張力？」
  → coherence check + new si-type tensions + interrupt_signal

Step 7: hwop-ti（張力更新建議）
  → 「給定本輪所有輸出和 interrupt_signals，tension_landscape 需要什麼改變？」
  → resolved + new + urgency changes
```

輸出：`resolved_tensions + new_tensions + interrupt_signals + fi_ledger_updates`

- **每個 Iteration Subagent 開始時**：phase-preproc-wop（Type B 補償）
- **Coordinator 不直接產出任務內容**；所有產出來自 Iteration Subagent 的 Se 步驟

**oracle**：
- 受眾核心張力化解充分性（見 Oracle Decl）
- interrupt urgency=medium 是否即時處理（見 Oracle Decl）

**validation**：
- 正向：每輪 Coordinator 執行完整序列；每輪 Iteration Subagent 的每個步驟均攜帶 interrupt_signal；high urgency interrupt 均被處理；終止由 hwop-fe 的受眾張力消解判斷，不由 active_tensions 空判斷
- 反向：若任何步驟的 interrupt_signal 被省略、high urgency interrupt 被忽略、或 tension_landscape 未在每輪後更新，則此 commit 未通過

**completeness-termination**（宣告依賴型）：hwop-fe 是否確認受眾核心張力已化解？

**output-compression**：`loop:[rounds:N resolved:N active_remaining:N fe_verdict:stop+理由]`

**context-requirements**：Commit 1 output-compression

---

### Commit 3：Final Output Integration（條件執行）

**intent**：若任務輸出需外部消費，hwop-te 已依 audience_state（動態更新版）組織所有 iteration 產出；否則跳過，以迴圈執行過程本身作為輸出。

**edges**：
- **cogmem-wop Mode B（Write）**：Commit 3 執行後（或 N/A 確認後），傳入本次所有高urgency 張力及其消解路徑，寫入 episodes
- **條件判斷**：
  - 若 intent 的成功條件是「產物被外部讀者消費」→ 執行 hwop-te
  - 否則 → 跳過，標記 Commit 3: N/A
- **hwop-te 執行**：
  - 輸入：所有 iteration 產出 + meta.audience_state（最終狀態）+ task_meaning
  - 問：「把所有產出組織成能讓受眾核心張力不再存在的形式——他們讀完後，那個張力應該已經消失了」
  - [已知設計局限：此步無法完全捕捉執行中的持續 Te]
- **產物邊界標示**：
  ```
  ---
  ## 產物
  ```

**oracle**：輸出形式受眾適配性

**validation**：
- 正向：hwop-te 已執行（或 N/A 確認）；cogmem Mode B 已執行
- 反向：若跳過 cogmem Mode B、或有外部消費需求但跳過 hwop-te，則此 commit 未通過

**completeness-termination**（宣告依賴型）：hwop-te 是否已執行（或 N/A 確認），cogmem Mode B 是否已執行？

**output-compression**：N/A（chain 終點）

**context-requirements**：Commit 2 output-compression + 所有 iteration 產出 + meta.audience_state

---

## Edges

```
設計本質宣告
  → 此 skill 借用榮格八維功能作為認知操作的完備分類學（種類，非過程）
  → 顯式序列化、全八維等權、意識化協議均為 agent-native 設計
  → tension_landscape 是對人類張力驅動認知的結構性近似；interrupt_signal 是對並發觸發的序列性近似

Type B 補償標注
  → Coordinator 架構：補償 agent 缺乏連續意識
  → tension_landscape 的顯式維護：補償 agent 缺乏持久工作記憶
  → interrupt_signal 的顯式欄位：補償 agent 無法真正並發（人類的對應機制是真實的並發觸發）
  → phase-preproc-wop：補償 agent 缺乏跨域知識的持久激活
  → Commit 2 coordinator 的 hwop-ne / hwop-ni / hwop-fe：補償單一 agent 缺乏認知角色分離
    （被 council-wop 包裹時，這三個操作由 Challenger/Executor Subagent 承擔，本機制退為備用）

interrupt_signal 執行義務
  → 每個 hwop-* 操作必須攜帶 interrupt_signal（即使 type:none）
  → urgency=high 必須立即處理，不得推遲到下一個計劃步驟
  → urgency=medium 可選擇記錄後繼續，但必須傳回 Coordinator

張力驅動終止義務
  → 終止由 hwop-fe 確認受眾核心張力化解，不由 active_tensions 空觸發
  → active_tensions 為空但受眾核心張力未化解 → 停止並向 user 報告（張力耗盡但核心需求未達）
  → active_tensions 非空但受眾核心張力已化解 → 合法終止（剩餘張力不再值得追求）

hwop-fi 雙置義務
  → 每輪 Iteration 中 hwop-fi 必須執行兩次（前置 + 後置）
  → 兩次均須更新 values_ledger（即使無新標記，明確標注「ledger 無更新」）

八維不跨維度約束
  → 每個認知操作由且僅由一個 hwop-* 工具執行
  → 禁止合併呼叫；需要跨維度時拆成兩個連續步驟

Private refs 前置義務
  → Commit 1 前必須讀入 cogloop-wop/refs/ 下所有私有工具文件
  → 私有工具是 cogloop-wop 的內部認知操作，不調用外部同名工具
```
