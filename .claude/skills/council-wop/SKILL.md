---
name: council-wop
description: >
  完整版認知執行系統。框架辯論（Commits A-E）+ 張力驅動執行（Commit F）+ 輸出整合與記憶（Commit G）。
  多個認知角色以 subagent 形式運行，coordinator 純粹負責狀態管理與角色編排，自身不執行角色認知。
  框架辯論確定 t_fe_core；執行期間每輪由 executor subagent 做張力選擇與終止判斷，
  challenger subagent 做認知制衡；Iteration Subagent（七步 hwop-* 序列）執行消解。
  搭配基於四功能域完全對立原則動態選擇，框架確定為集體決策。
  框架需辯論或複雜度高時使用；Iteration Subagent（七步 hwop-* 序列）為內建執行引擎。
  觸發時機：（1）任務的問題定義本身不確定（「應不應該做 X」「X 是什麼問題」）；
  或（2）框架雖清楚，但執行過程的每輪判斷影響大、需要持續結構性認知制衡的複雜任務。
---

# council-wop

## Intent

單一認知角色在錯誤框架內無法察覺框架本身的問題——
若框架就是錯的，框架內的 interrupt_signal 不會觸發，agent 沿著錯誤方向越走越深。

council-wop 以持續的結構性認知制衡解決這個盲點：

- **框架階段（Commits A-E）**：executor 收斂框架，challenger 阻止過早鎖定。兩者的 Ni↔Ne 對立本身是驗證機制。
- **執行階段（Commit F）**：executor + challenger subagent 每輪協同——executor 選張力並判斷終止，challenger 做主導功能 check，新發現的問題作為張力加入 tension_landscape。
- **整合階段（Commit G）**：hwop-te 組織外部輸出，cogmem 寫入 episode 並自動蒸餾。

**Subagent 架構的意義**：每個角色以獨立 subagent 呼叫，coordinator 保持純粹的狀態整合與角色編排，自身不執行角色認知。
- Executor subagent 在建立框架時不知道 challenger 會說什麼（防止錨定效應）
- Challenger subagent 只看結論，不看 executor 的思考過程（保持批判獨立性）
- Coordinator 整合輸出、管理狀態、決定下一步

---

## 可用角色目錄

**理論基礎：四功能域完全對立原則**  
每個 executor 有一個四個功能域取向完全相反的 challenger——在所有認知維度（N/S/T/F 的內外取向）都形成最大制衡。

**Executor 角色（主導功能傾向收斂，推進框架）：**

- **ENTJ（Te>Ni>Se>Fi）**：效率/結果驅動型。Te 組織外部目標，Ni 收斂整體圖景。適合「如何達成可衡量結果」型框架。完全對立 challenger：INTP。
- **INTJ（Ni>Te>Fi>Se）**：戰略願景型。Ni 主導，深度收斂到長遠結構。適合「我們在建立什麼方向」型框架。完全對立 challenger：ENTP。
- **INFJ（Ni>Fe>Ti>Se）**：意義/關係型。Ni 收斂到有意義的方向，Fe 確保方向服務關係與人。適合「這件事對誰有意義、為什麼重要」型框架。完全對立 challenger：ENFP。

**Challenger 角色（主導功能傾向開口，持續制衡）：**

- **INTP（Ti>Ne>Si>Fe）**：邏輯完整性挑戰者。Ti 驗證邏輯，Ne 生成替代框架。ENTJ 的四域完全對立型。
- **ENTP（Ne>Ti>Fe>Si）**：最大可能性挑戰者。Ne 主導展開，Ti 過濾有效缺口。INTJ 的四域完全對立型；比 INTP 更激進地開口。
- **ENFP（Ne>Fi>Te>Si）**：可能性＋價值挑戰者。Ne 展開可能性，Fi 過濾價值真實性。INFJ 的四域完全對立型。
- **INFP（Fi>Ne>Si>Te）**：價值真實性挑戰者。Fi 偵測方向是否真實，Ne 生成替代視角。ENFJ 的四域完全對立型；也作為補查角色使用。
- **ENFJ（Fe>Ni>Se>Ti）**：利害關係人挑戰者。Fe 感知誰有張力，Ni 看到關係模式。次優搭配角色；也作為補查角色使用。

**補查角色（Commit E 條件觸發）：**

- **INFP**（同上）：Fi 盲點補查——方向真實性，是否在解代理問題。
- **ENFJ**（同上）：Fe 盲點補查——利害關係人，誰被隱形了。
- **ISFJ（Si>Fe>Ti>Ne）**：Si 盲點補查——歷史一致性，此類問題以前怎麼了、有什麼前車之鑑。

---

## 搭配選擇邏輯

```
Step 1：依框架性質選 Executor

  「如何達成可衡量結果」型       → ENTJ
  「應該往什麼長遠方向走」型      → INTJ
  「這件事對誰有意義、為何重要」型 → INFJ
  框架性質不清楚                → 觸發 Step 1b（多 executor 比較決定型別）

Step 2：選 Challenger（優先選四域完全對立型）

  ENTJ executor → 首選 INTP（四域完全對立）
  INTJ executor → 首選 ENTP（四域完全對立）
  INFJ executor → 首選 ENFP（四域完全對立）

  次優搭配（三域對立，適合特定錯誤類型）：
    ENTJ + ENFJ   （需要利害關係人角度）
    ENTJ + INFP   （需要價值真實性角度）
    INTJ + INTP   （需要最嚴格邏輯過濾，而非最大展開）
    INTJ + INFP   （需要價值真實性角度）
    INFJ + INTP   （需要邏輯結構完整性挑戰）

Step 3：評估補查需求（Commit E 觸發條件）

  搭配缺乏 Fe 且有利害關係人問題 → 加入 ENFJ
  搭配缺乏 Fi 且有價值真實性問題 → 加入 INFP
  搭配缺乏 Si 且有歷史一致性需求 → 加入 ISFJ

用戶在場（討論模式）：
  用戶本身即 challenger；agent 取用戶認知集合的互補型為 executor
  不需要獨立的 challenger subagent；Commit F 循環由用戶互動完成

錯誤類型不清楚或多種並存 → ENTJ + INTP + 標記 commit_e_needed:true
```

---

## Oracle Decl

```
搭配選擇充分性
  → 「選定的搭配是否對應當前任務的主要框架錯誤類型」：agent 判斷，邊界案例升格 user 確認
  → 「用戶是否正在扮演 challenger（討論模式）」：agent 從互動模式偵測，不確定時升格 user

Subagent 輸出有效性
  → 「Executor subagent 返回的框架是否為單一收斂框架」：coordinator 判斷；若含多選項，重新呼叫
  → 「Challenger subagent 的挑戰是否基於主導功能有效輸出」：challenger subagent 自行責任；coordinator 不覆蓋

Executor 的分類邏輯
  → 「challenger 的挑戰屬於 frame-relevant 還是 execution-level」：executor subagent 判斷；challenger subagent 驗證分類邏輯成立性

協商失敗升格
  → 某條 frame-relevant 挑戰無法在任務範圍內解決：user oracle，agent 不得自行裁定

Commit F frame_threatened 升格
  → 執行中 challenger 偵測到 t_fe_core 受威脅，且 executor + challenger 重新協商後仍無法解決：user oracle

剩餘盲點補查觸發
  → 「選定搭配後是否仍有未覆蓋的功能盲點值得補查」：agent 識別，user 確認

張力重要性排序
  → 「哪個張力現在最值得處理」：Commit F 中由 Executor Subagent brief call 的 Ni 操作判斷（返回 next_tension）；有歧義時 Executor 說明選擇理由，必要時升格 user

受眾核心張力識別
  → 「受眾帶來的最根本需求是什麼」：從 t_fe_core（辯論產物）推斷，由 audience_state 動態維護；Commit F 的 hwop-fe 每輪更新；邊界案例升格 user

終止充分性
  → 「受眾核心張力是否真正化解，還是只是被繞過」：由 executor stop_verdict + challenger continue_verdict 雙重機制判斷；雙方均為 stop 才終止；仍無法收斂時升格 user
```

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

## Primary State：running_understanding

```
== running_understanding ==
[insights]    各輪 hwop-ni（Ni 洞見評估）的洞見累積——「這步揭示了什麼」（Si 比對基準）
[outputs]     各輪 Se 產出全文——不壓縮（hwop-te 整合素材）
```

每輪 Coordinator Step 6 更新：Iteration Subagent 返回的 hwop-ni 洞見評估輸出（ni_insights）→ 累積入 [insights]；Se 產出全文（se_outputs）→ 累積入 [outputs]。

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

## Commits

**主類型宣告：Sequential Chain with Subagent Calls + Conditional Branches**

---

### Commit A：搭配選擇 + 執行前置

**intent**：Council-wop 被呼叫即代表框架辯論已確定需要執行；此 commit 選定 executor+challenger 搭配，並通過 subagent pre-call 建立執行前置 context（[task-cognitive-frame] + [oracle-gaps]），以及載入 cogmem 過去規律。Sub-step 1（搭配選擇）由 coordinator 直接執行；Sub-steps 2-3 委派對應 subagent 執行，不得 coordinator 自答。

**edges**：
- **Coordinator 前置**：以獨立 subagent 呼叫 phase-preproc-wop，分三次預取各角色 lens edges：
  - phase-preproc-wop（council-wop coordinator brief）→ [coord-lens-edges]（coordinator 自身操作用）
  - phase-preproc-wop（executor 角色 brief）→ [exec-lens-edges]（注入整個執行期間所有 executor subagent）
  - phase-preproc-wop（challenger 角色 brief）→ [chall-lens-edges]（注入整個執行期間所有 challenger subagent）
- **Sub-step 1：搭配選擇**
  - 偵測用戶是否正在扮演 challenger（討論模式）：對話中有表達立場/框架/推回 → mode:user_present
  - 否 → 偵測主要框架錯誤類型（從任務描述語義判斷）並選定搭配
  - 搭配型別不清楚 → 自動觸發 Sub-step 1b（多 executor 比較決定型別），不升格 user
  - 產出：`pairing { executor, challenger, mode, error_type, commit_e_needed }`
- **Sub-step 1b：多 Executor 型別比較（搭配型別不清楚時自動觸發；型別清楚時跳過）**
  - Coordinator 同時呼叫兩個 executor subagents（如 ENTJ + INTJ，或 INTJ + INFJ）
  - 每個 subagent 獨立接收 `role_ref + task_description + intent + [exec-lens-edges]`；返回各自的 t_fe_core
  - Coordinator 比較兩份框架，選定與任務語義更吻合的型別作為主 executor
  - 副 executor 的洞見補充進 key_assumptions，供 challenger 攻擊
- **Sub-step 2：任務認知框架識別（pairing 選完後）**
  - 呼叫 **Executor Subagent**（Commit A 專用 pre-call）
  - 接收：`role_ref + task_description + [exec-lens-edges]`；不接收 challenger 資訊或任何挑戰
  - Ni 操作：「此任務的認知類型是什麼？執行成功時 receiver 發生了什麼認知事件？此類框架辯論通常在哪裡失效？」
  - 返回：`[task-cognitive-frame] { type, success_event, failure_mode }`
  - 意義：給所有 executor（含 Commit D 驗證型）一個共同的「成功長什麼樣」基準，使 argument_chains 的 premise 在認知層次上對齊
- **Sub-step 2.5：過去規律載入（[task-cognitive-frame] 完成後）**
  - cogmem-wop Mode A（Load）：以 `[task-cognitive-frame].type` 為任務類型過濾條件，從 patterns/ 載入相關規律
  - 產出：`pattern_context`（標注「過去規律推測，非當前任務確認」）
  - 意義：辯論（Commits B-E）和執行（Commit F）均可參考過去同類任務的歷史錨點；Sub-step 3 的缺口識別亦可從 pattern_context 的已知缺口類型獲益
- **Sub-step 3：知識缺口識別（[task-cognitive-frame] + pattern_context 完成後）**
  - 呼叫 **Challenger Subagent**（Commit A 專用 pre-call）
  - 接收：`role_ref + task_description + [task-cognitive-frame] + [chall-lens-edges]`；不接收 executor 思考過程
  - Ne 操作：「針對此任務類型，有哪些可能被假設的缺口？哪些若不成立，框架選擇方向會改變？」
  - 返回：`[oracle-gaps]`（可為空集合）
  - 意義：讓 Commit B executor 在建立 argument_chains 時知道哪些維度存在缺口，confidence 標注更誠實；讓 Commit C challenger 的審查優先攻擊缺口維度

**oracle**：搭配選擇充分性（見 Oracle Decl）

**validation**：
- 正向：pairing 已產出（每個欄位有明確值）；[task-cognitive-frame] 已由 executor subagent pre-call 產出（含任務類型、成功認知事件、失效模式）；cogmem Mode A 已執行；[oracle-gaps] 已由 challenger subagent pre-call 產出（含空集確認）
- 反向：若未完成 Sub-steps 1-3 即進入 Commit B、或 Sub-steps 2-3 由 coordinator 自答而非 subagent 執行，則此 commit 未通過

**completeness-termination**（宣告依賴型）：pairing / [task-cognitive-frame] / [oracle-gaps] 是否均已產出？

**output-compression**：`pairing:[executor:X challenger:Y mode:solo|user_present error_type:Z commit_e_needed:true|false] task_cognitive_frame:[type:X success_event:Y failure_mode:Z] oracle_gaps:[N條|none]`

**context-requirements**：任務描述；用戶互動模式（若存在）；patterns/（cogmem Mode A 讀取）

---

### Commit B：Executor Subagent 框架建立

**intent**：Coordinator 已呼叫 Executor Subagent，並收到單一收斂的 t_fe_core 和初始框架結構——不是多個選項，而是一個明確的「這就是問題所在」判斷，配以 executor 主導功能支撐的理由。

**Subagent 呼叫規格**：
- 呼叫對象：Commit A 選定的 executor 角色（refs/agent-{executor}.md）
- Subagent 接收：`role_ref + task_description + intent + [task-cognitive-frame] + [oracle-gaps] + [exec-lens-edges]`
- **不接收**：任何挑戰、其他角色的觀點、或 challenger 的存在（防止錨定）
- Subagent 返回：`{ t_fe_core, argument_chains: [{ premise, inference, conclusion, confidence: "strong|medium|weak" }], key_assumptions }`

**Coordinator 義務**：
- 驗證返回是否為單一框架；若含「可能是 A 或 B」→ 重新呼叫 subagent
- 若 subagent 標記 `converge_failed` → 升格 user，不繼續
- `argument_chains` 不得為空——每個核心論點都需要建立邏輯鏈，供 challenger 直接攻擊

**用戶在場模式**：executor subagent 以對話中已浮現的資訊為主要輸入，補充 task_description

**oracle**：Subagent 輸出有效性（見 Oracle Decl）

**validation**：
- 正向：t_fe_core 是單一清楚的陳述；argument_chains 每條有 premise/inference/conclusion/confidence 四欄；key_assumptions 已列出
- 反向：若 t_fe_core 含「可能是...或...」、argument_chains 缺失或為空、key_assumptions 為空，或 coordinator 未驗證即繼續，則此 commit 未通過

**completeness-termination**（宣告依賴型）：executor_frame 是否已產出且為單一收斂框架？

**output-compression**：`executor_frame:[role:X t_fe_core:摘要 assumptions:N]`

**context-requirements**：Commit A output-compression（pairing）；任務描述

---

### Commit C：Challenger Subagent 框架挑戰

**intent**：Coordinator 已呼叫 Challenger Subagent，並收到主導功能驗證過的挑戰清單（可為空集合）。

**Subagent 呼叫規格**：
- 呼叫對象：Commit A 選定的 challenger 角色（refs/agent-{challenger}.md）
- Subagent 接收：`role_ref + executor_frame（t_fe_core + argument_chains + key_assumptions）+ [chall-lens-edges]`
- **不接收**：executor 的思考過程（只看結論，保持批判獨立性）；其他角色觀點
- Subagent 操作（依功能棧，見各 refs）：
  - INTP：argument_chains 逐條邏輯審查（Ti 先行）→ Ne 展開替代框架 → Ti 過濾邏輯缺口 → Si 補充歷史矛盾
  - ENTP：argument_chains 逐條審查（Ne 視角）→ Ne 全展開替代框架 → Ti 過濾有效缺口
  - ENFP：argument_chains 前提真實性審查（Fi 視角）→ Ne 展開排除的可能性 → Fi 過濾價值問題
  - INFP：argument_chains 前提真實性審查（Fi 視角）→ Ne 展開替代視角 → Fi 過濾真實性問題
  - ENFJ：Fe 掃描利害關係人 → Ni 識別關係模式 → Ti 驗證邏輯成立性
- Subagent 返回：`{ validated_challenges: [...] }`（空陣列為合法結果）

**Coordinator 義務**：若 `mode:user_present` → 跳過，標記 Commit C: N/A

**oracle**：Subagent 輸出有效性（見 Oracle Decl）

**validation**：
- 正向：challenger subagent 已呼叫；返回的挑戰已通過主導功能過濾（包含空集確認）
- 反向：若跳過主導功能過濾步驟、或直接提交所有展開產出，則此 commit 未通過

**completeness-termination**（宣告依賴型）：challenger_challenges 是否已產出（包含空集的確認）？

**output-compression**：`challenger_challenges:[role:Y count:N]`

**context-requirements**：Commit B output-compression（executor_frame）

---

### Commit D：框架協商（多輪 Subagent 呼叫）

**intent**：Coordinator 已對每條挑戰完成分類驗證循環（executor subagent 分類 → challenger subagent 驗證）；frame-relevant 挑戰均已解決或升格；execution-level 挑戰已記錄備移入 tension_landscape。

**Coordinator 每條挑戰的操作循環**：
1. 呼叫 **Executor Subagent**（相關性分類 + 防守）
   - 接收：`role_ref + 該條挑戰 + current_t_fe_core + [exec-lens-edges]`
   - 返回：`{ classification: frame-relevant|execution-level, defense }`
2. 呼叫 **Challenger Subagent**（驗證分類 + 審查防守）
   - 接收：`role_ref + 該條挑戰 + executor 的 classification + defense + [chall-lens-edges]`
   - 返回：`{ classification_agreed: bool, defense_accepted: bool }`
3. **Coordinator 整合**：
   - classification_agreed:false → 挑戰維持 frame-relevant
   - defense_accepted:true → 挑戰已解決，更新 t_fe_core（若 executor 接受修改）
   - defense_accepted:false → 回到步驟 1（下一輪）
   - 多輪後 challenger 仍不接受 → 升格 user（該條挑戰，不是整批辯論）

**框架穩定性驗證（所有挑戰完成分類驗證後執行）**：
- Coordinator 呼叫同型別的全新 Executor Subagent（驗證型，與辯論中 executor 完全獨立）
  - 接收：`role_ref + task_description + intent + [task-cognitive-frame] + [oracle-gaps] + [exec-lens-edges]`（**不接收**辯論歷史、current t_fe_core 或任何挑戰內容）
  - 返回：`{ t_fe_core: string }`（獨立從零收斂）
- Coordinator 比較辯論後 t_fe_core 與驗證型輸出：
  - **收斂**（核心方向一致）→ Ni 穩定性確認，鎖定 t_fe_core
  - **部分偏離**（方向相近但細節不同）→ 差異點加入張力清單，補充最多一輪協商後鎖定
  - **實質分歧**（核心框架方向不同）→ 差異作為新挑戰，回到分類驗證循環

**終止條件**：所有挑戰均已完成分類驗證循環；frame-relevant 挑戰均已解決或升格；execution-level 挑戰已記錄；同型別驗證型 executor 已確認 Ni 收斂（框架穩定性已驗證）

**Coordinator 義務**：若 `challenges:none` 或 `mode:user_present` → 跳過，標記 Commit D: N/A

**oracle**：Executor 的分類邏輯；協商失敗升格（見 Oracle Decl）

**validation**：
- 正向：每條挑戰有完整的分類驗證循環；frame-relevant 均已解決或升格；t_fe_core 更新已同步；驗證型 executor 已呼叫且完成收斂比較
- 反向：若任一挑戰跳過分類驗證、executor 以 execution-level 規避所有挑戰但未被 challenger 驗證、接受後 t_fe_core 未更新、或驗證型 executor 未呼叫即宣告鎖定，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有挑戰是否均已完成分類驗證循環，且 frame-relevant 均已解決或升格，且驗證型 executor 已確認 Ni 收斂？

**output-compression**：`negotiation:[rounds:N resolved:M escalated:K final_t_fe_core:摘要]`

**context-requirements**：Commit B output-compression；Commit C output-compression

---

### Commit E：剩餘盲點補查（條件 Subagent 呼叫）

**intent**：若選定搭配在協商後仍有未覆蓋的功能盲點且任務在該盲點域有已知風險，coordinator 已呼叫對應補查 subagent 執行補查；否則跳過並標記 Commit E: N/A。

**Coordinator 前置（Commit E）**：按觸發角色分別以 phase-preproc-wop（補查角色 brief）預取 [supp-lens-edges]

**Subagent 呼叫規格**（各補查角色）：
- ENFJ subagent 接收：`role_ref + final_t_fe_core + task_description + [supp-lens-edges]`；返回：`fe_check { actual_audience, missing_stakeholders, framework_impact, needs_framework_revision }`
- INFP subagent 接收：`role_ref + final_t_fe_core + task_description + [supp-lens-edges]`；返回：`fi_check { authenticity_assessment, downstream_risks, deeper_need, needs_framework_revision }`
- ISFJ subagent 接收：`role_ref + final_t_fe_core + task_description + [supp-lens-edges]`；返回：`si_check { historical_precedents, pattern_conflicts, community_impact, needs_framework_revision }`

**觸發條件**（任一成立）：
- Commit A 標記 `commit_e_needed:true`
- 協商後框架對「誰有這個張力」仍未明確，且選定搭配無 Fe-dominant 角色 → 呼叫 ENFJ
- 協商後框架未回應「方向是否真實」，且選定搭配無 Fi-dominant 角色 → 呼叫 INFP
- 協商後框架對「歷史先例與一致性」仍未處理，且選定搭配無 Si-dominant 角色 → 呼叫 ISFJ

**回流機制**：補查結果若標記 `needs_framework_revision:true` → coordinator 重新呼叫 executor + challenger subagents（最多一次回流）

**oracle**：剩餘盲點補查觸發（見 Oracle Decl）

**validation**：
- 正向：觸發條件已評估；若觸發，補查 subagent 已呼叫；結果已整合
- 反向：若觸發條件成立但跳過補查，則此 commit 未通過

**completeness-termination**（宣告依賴型）：盲點補查是否已執行或明確標記 N/A？

**output-compression**：`blind_spot_check:[triggered:true|false roles:[清單] result:修改|確認|n/a]`

**context-requirements**：Commit D output-compression；Commit A output-compression（pairing）

---

### Commit F：Paired Cogloop 執行

**intent**：Coordinator 以辯論產物初始化 tension_landscape（一次性），然後執行張力消解迴圈；每輪由 Executor Subagent 做張力選擇與終止判斷，Iteration Subagent 執行消解，Challenger Subagent 做認知制衡；Coordinator 自身只執行機械性狀態整合（hwop-si / hwop-ti，Type B 補償），不執行任何角色認知。

**Tension Landscape 初始化（迴圈開始前執行一次，從辯論產物直接推導）**：

```
meta：
  task_meaning：從 [task-cognitive-frame].success_event 推導——「成功時 receiver 的認知狀態變化」
  audience_state：從 t_fe_core 識別——「誰帶著這個張力，目前的狀態是什麼」
  values_ledger：空（由 Iteration Subagent 的 hwop-fi 後置步驟累積）

active_tensions（初始集合）：
  主張力（fe-type, urgency:high）：t_fe_core 直接轉換為受眾核心張力
  已知缺口張力（ne-type, urgency:medium）：從 oracle_gaps 各條目轉換
  執行層張力（urgency:medium）：從 Commit D 的 execution-level 挑戰清單轉換
  歷史推測張力（urgency:low）：從 pattern_context 注入（標注「過去規律推測，非當前確認」）

注意：不執行獨立的 hwop-fi / hwop-fe 初始化步驟——辯論階段已通過 executor + challenger
      完成了框架定向；tension_landscape 從辯論產物直接推導，不重複建立。
```

**Coordinator 循環（每輪）**：

```
1. hwop-si（Type B 補償）：跨步一致性比對
   問：「最新 learning（本輪 Iteration 返回）與 running_understanding.insights 有何矛盾？
       先前確立了什麼——這輪揭示了 not-[A] 嗎？比對整個 insights 歷史，不只是上一輪。」
   → 識別出的矛盾直接格式化為 si-type tension，加入 tension_landscape

2. 呼叫 Executor Subagent（張力選擇 + 終止判斷，每輪 brief call）
   接收：role_ref + tension_landscape + running_understanding + t_fe_core + [challenger_priority_note（若有）] + [exec-lens-edges]
   返回：{ next_tension: string, stop_verdict: "continue|stop" }
   [Ni 操作：選出下一個張力（若 challenger 有 priority_note → 必須明確參照，採用或說明為何不採用）；
    並判斷繼續執行是否仍在服務 t_fe_core 的核心需求]

3. 呼叫 Iteration Subagent（每輪獨立 context）
   接收：next_tension + running_understanding + t_fe_core + task_meaning + audience_state + values_ledger + context_summary
   （context_summary = tension_landscape 的 resolved_tensions + monitoring；不含 active_tensions；
    hwop-* 在 Iteration context 中以此代替完整 tension_landscape）
   
   執行序列（動態，因 interrupt 可變；每步均攜帶 interrupt_signal）：
   Step 1: hwop-ni（Ni 收斂 framing）
     問：「給定這個張力（[next_tension]），什麼單一 framing 最能讓這個張力被理解和消解？
         先逼出多角度（至少 3 個），再收斂到交叉點；
         輸出一個單一命題，讓我可以基於它直接執行——不是方向清單。」
     輸出：ni_commit（單一 framing 命題）+ interrupt_signal
     → [urgency=high → 立即執行 suggested_next，完成後繼續 Step 2]
   Step 2: hwop-fi（前置 Fi 價值 check）
     問：「這個 framing（[ni_commit]）是否觸犯了 values_ledger 中的任何價值承諾，或可能創造新的 fi-type tension？」
     輸出：verdict:pass|block + ledger_updates（即使為空，標注 no_update:true）+ interrupt_signal
     → [urgency=high → 回到 Step 1 修正 framing]
   Step 3: hwop-se（Se 具體執行）
     問：「在這個 framing（[ni_commit]）的範疇內，針對這個張力（[next_tension]）——
         直接輸出：做這一步。不列計劃，不做評估，不提其他可能性。
         （若 framing 要求文字 → 寫出文字；若要求分析 → 執行分析；若要求設計 → 給出設計）」
     輸出：[任務內容產出——此步的具體產物，不是關於產出的描述] + interrupt_signal
     → [urgency=high → 立即執行 suggested_next 後繼續 Step 4]
   Step 4: hwop-ni（Ni 洞見評估）
     問：「這一步具體揭示了什麼？
         張力是否已被消解（如何消解）？
         還是澄清了張力的形狀（現在是什麼形狀）？
         還是揭示了一個更核心的張力需要 reframe（是什麼）？
         以『這步揭示了 [X]』形式輸出——單一洞見命題，不是清單。」
     輸出：insight（「這步揭示了 [X]」）+ tension_status:resolved|clarified|reframe_needed + interrupt_signal
   Step 5: hwop-fi（後置 Fi + ledger 更新）
     問：「這個產出是否觸犯了 values_ledger 中的任何價值承諾，或創造了新的 fi-type tension？更新 values_ledger。」
     輸出：ledger_updates（即使為空，標注 no_update:true）+ new_fi_tensions（可為空）+ interrupt_signal
   Step 6: hwop-si（Si 連貫性比對）
     問：「這個產出與 running_understanding.insights 中已確立的理解是否有矛盾？
         先前確立了什麼——此步是否揭示了 not-[A]？
         比對整個 insights 歷史，不只是上一輪。」
     輸出：若有矛盾：「先前確立了 [A]，此步揭示 [not-A]」格式化為 si-type tension + interrupt_signal；
           若無：consistent:true + interrupt_signal
   Step 7: hwop-ti（Ti 張力集合更新）
     問：「給定本輪所有輸出和 interrupt_signals，逐項評估：
         哪些張力已被消解（移除）？
         哪些新張力需要加入（含 Step 5 的 new_fi_tensions + Step 6 的 si 矛盾）？
         哪些現有張力的 urgency 需要調整？
         不接受整體印象——每項有明確邏輯依據。」
     輸出：tension_landscape 更新建議（含每項理由）+ interrupt_signal
   
   每個 Iteration Subagent 開始時：讀入 council-wop/refs/hwop-*.md（全部 hwop 工具規格）+ phase-preproc-wop（Type B 補償）
   返回：resolved_tensions + new_tensions + interrupt_signals + fi_ledger_updates + ni_insights + se_outputs

4. 呼叫 Challenger Subagent（每輪，不可跳過）
   接收：role_ref + learning（= Iteration Subagent 的完整返回）+ t_fe_core + running_understanding + tension_landscape + [chall-lens-edges]
   返回：{ status: pass|new_tension|frame_threatened, details, priority_note?: string, continue_verdict: "continue|stop" }
   [若 mode:user_present → 此步由用戶互動自然完成，不呼叫 subagent]

5. Coordinator 整合 check_result：
   - pass         → 繼續正常流程
   - new_tension  → 將 details 作為新張力加入 tension_landscape（此為 Ne 展開職責，由 challenger 承擔）
   - frame_threatened → 呼叫 Executor Subagent 重評估（接收：role_ref + t_fe_core + 威脅描述）
                        → 呼叫 Challenger Subagent 驗證（接收：role_ref + 新評估 + 威脅）
                        → 解決：更新 t_fe_core 繼續
                        → 未解決：升格 user（見 Oracle Decl）

6. 更新 running_understanding（追加 ni_insights 至 [insights]；追加 se_outputs 至 [outputs]）

7. hwop-ti（Type B 補償）：更新 tension_landscape
   問：「給定本輪所有輸出（Iteration 返回 + Challenger check）和 interrupt_signals，逐項評估：
       哪些張力已被消解（移除）？
       哪些新張力需要加入（含 Challenger 的 new_tension + Iteration 的 new_tensions）？
       哪些現有張力的 urgency 需要調整？
       不接受整體印象——每項有明確邏輯依據。」
   操作：應用 fi_ledger_updates 至 meta.values_ledger；更新 tension_landscape

8. 終止判斷（雙重同意機制）：
   → executor stop_verdict:stop AND challenger continue_verdict:stop → 終止
   → 任一方為 continue → 繼續下一輪
   → executor stop_verdict:stop 但 challenger continue_verdict:continue → 必須再跑一輪（challenger 優先）
```

**框架注入義務**：Iteration Subagent 的 t_fe_core 來自協商結果，不得重新推導

**oracle**：Commit F frame_threatened 升格（見 Oracle Decl）；Iteration Subagent 的 interrupt urgency=medium 是否即時處理（agent 判斷）

**validation**：
- 正向：tension_landscape 已從辯論產物初始化（含 meta.task_meaning / meta.audience_state / 主張力 / oracle gap 張力 / execution-level 張力）；Iteration Subagent 使用了協商後的 t_fe_core；每輪均呼叫 Executor Subagent（brief call）和 Challenger Subagent（user_present 模式除外）；challenger 接收了 tension_landscape；frame_threatened 觸發時已執行重評估；終止時 executor stop_verdict 和 challenger continue_verdict 雙方均為 stop
- 反向：若跳過 tension_landscape 初始化直接進入迴圈、任一輪跳過 Executor Subagent brief call、跳過 Challenger Subagent 呼叫、Iteration Subagent 重新推導 t_fe_core、executor stop_verdict:stop 但未確認 challenger continue_verdict:stop 即終止、或 executor brief call 忽略 challenger priority_note 而未說明理由，則此 commit 未通過

**completeness-termination**（宣告依賴型）：終止時，executor stop_verdict 和 challenger continue_verdict 是否均為 stop？所有未解決張力是否均已處理或升格？

**output-compression**：`loop:[rounds:N resolved:N active_remaining:N executor_stop:stop challenger_stop:stop]`

**context-requirements**：Commit D output-compression（final_t_fe_core + execution-level 挑戰清單）；Commit E output-compression；Commit A output-compression（oracle_gaps + pattern_context + [task-cognitive-frame]）

---

### Commit G：輸出整合與記憶寫入（條件執行）

**intent**：若任務輸出需外部消費，hwop-te 已依 audience_state（最終狀態）組織所有 iteration 產出；無論是否執行 hwop-te，cogmem Mode B 已寫入本次高 urgency 張力及其消解路徑，cogmem Mode C 已自動觸發蒸餾。

**edges**：
- **條件判斷**：
  - 若 intent 的成功條件是「產物被外部讀者消費」→ 執行 hwop-te
  - 否則 → 跳過 hwop-te，標記 N/A
- **hwop-te 執行（條件觸發）**：
  - 輸入：所有 iteration 產出 + running_understanding（最終）+ t_fe_core + task_meaning
  - 問：「把以上所有內容（[所有 iteration 產出]）組織成讓受眾的核心張力（[t_fe_core]）不再存在的形式：
        什麼應該放前面？（受眾最需要先看到什麼才能開始化解張力）
        什麼可以省略或合併？（對化解受眾張力沒有貢獻的執行細節）
        用什麼結構最能讓受眾在讀完時感覺那個張力消失了？」
  - [已知設計局限：此步無法完全捕捉執行中的持續 Te]
- **呼叫 cogmem-wop skill（Mode B：Write）**：以 Skill tool call 執行，傳入本次所有高 urgency 張力及其消解路徑 + tension_landscape.meta.values_ledger 的 core 級新增條目；無論 hwop-te 是否執行，此呼叫均必須發生（描述它不等於執行它）
- **cogmem-wop Mode C（Distill）**：Mode B 的 Skill call 完成後自動觸發（由 cogmem-wop 內部機制處理，coordinator 不需額外呼叫）
- **產物邊界標示**（若 hwop-te 執行）：
  ```
  ---
  ## 產物
  ```

**oracle**：輸出形式受眾適配性（依 tension_landscape.meta.audience_state 判斷）

**validation**：
- 正向：hwop-te 已執行（或 N/A 確認）；cogmem Mode B 已執行；cogmem Mode C 已自動觸發
- 反向：若跳過 cogmem Mode B、或有外部消費需求但跳過 hwop-te，則此 commit 未通過

**completeness-termination**（宣告依賴型）：hwop-te 是否已執行（或 N/A 確認），cogmem Mode B 是否已執行？

**output-compression**：N/A（chain 終點）

**context-requirements**：Commit F output-compression + 所有 iteration 產出 + running_understanding（最終狀態）

---

## Edges

```
Lens 激活義務
  → 不得以「coordinator 已讀入 lens」替代各 subagent 的個別呼叫——subagent 以獨立 context 運行，coordinator 的 lens 不傳遞

搭配選定前置義務
  → 必須在任何框架辯論前執行 Commit A（搭配選擇 + 前置 context 建立）
  → 搭配未選定即進入 Commit B 是禁止的
  → council-wop 被呼叫即代表框架辯論已確定需要執行；skill 自身不做路由決定

無預設搭配義務
  → 不存在「預設搭配」；每次執行必須從任務特性動態選定
  → ENTJ+INTP 是錯誤類型不清楚時的覆蓋選擇，不是預設

Subagent 隔離義務
  → Executor subagent 在 Commit B 呼叫時不得接收任何 challenger 相關資訊
  → Challenger subagent 只接收 executor 的結論輸出，不接收思考過程
  → Iteration subagent 不接收 challenger 的評論（保持執行焦點）
  → Coordinator 是唯一整合跨角色資訊的實體

Executor 單一框架義務
  → Commit B 的 executor subagent 輸出必須是單一收斂的 t_fe_core
  → Coordinator 若收到多選項輸出，必須重新呼叫，不得自行整合為平均值

Challenger 主導功能過濾義務
  → Challenger subagent 在 Commit C 提交的挑戰必須已通過主導功能過濾
  → Coordinator 不得繞過此過濾直接採納 subagent 的所有探索產出
  → 過濾後空集是合法結果

Commit F 每輪 Challenger 義務
  → Challenger Subagent 必須在每輪 Iteration Subagent 返回後呼叫，不得跳過
  → 唯一例外：mode:user_present（用戶扮演 challenger，由互動自然完成）
  → 不得以「這輪看起來沒問題」替代實際呼叫

協商終止義務
  → Commit D 不設硬性輪數上限；終止條件是「所有挑戰均已分類且 Challenger 同意分類，且 frame-relevant 挑戰均已解決或升格」
  → Executor 的 execution-level 分類必須得到 Challenger 驗證；不得作為規避機制使用

框架注入義務
  → Commit F 的 Iteration Subagent 使用的 t_fe_core 來自協商結果
  → 執行過程中 frame_threatened → 更新 t_fe_core 繼續，不得靜默繞過

記憶寫入義務
  → Commit G 的 cogmem Mode B + Mode C 無論 hwop-te 是否執行，均必須完成
  → hwop-te 是條件執行（依輸出是否需外部消費決定）；cogmem 寫入是無條件義務

用戶在場模式義務
  → mode:user_present 時，Commits C、D 標記 N/A；Commit F 的 Challenger check 由用戶互動完成
  → Commit E 補查觸發條件仍然適用（用戶的認知盲點可能與搭配盲點重疊）

設計本質宣告
  → Coordinator 是純粹的狀態整合與角色編排實體，自身不執行任何角色認知（Ni 收斂、Ne 展開、Fe 判斷等）
  → 各角色以 subagent 形式實現，角色的認知操作在 subagent 的獨立 context 中執行
  → Commit F coordinator 層的 hwop-si（一致性比對）和 hwop-ti（張力集合更新）是機械性 Type B 補償操作
  → 張力選擇（Ni）和終止判斷（Fe 取向）均由 Executor Subagent brief call 承擔
  → 新張力探索（Ne 取向）由 Challenger Subagent 的 new_tension 輸出承擔
  → coordinator 不得自行執行上述判斷型操作
  → 此 skill 借用榮格八維功能作為認知操作的完備分類學（種類，非過程）
  → 顯式序列化、全八維等權、意識化協議均為 agent-native 設計
  → tension_landscape 是對人類張力驅動認知的結構性近似；interrupt_signal 是對並發觸發的序列性近似
  → MBTI 人格子系統是 hwop-* 函數依人格主導棧排序的具名實例；Iteration Subagent 是 hwop-* 函數依任務因果邏輯排序的通用引擎；兩者底層工具相同，排序原則不同

Type B 補償標注
  → Coordinator 架構：補償 agent 缺乏連續意識
  → tension_landscape 的顯式維護：補償 agent 缺乏持久工作記憶
  → interrupt_signal 的顯式欄位：補償 agent 無法真正並發（人類的對應機制是真實的並發觸發）
  → phase-preproc-wop：補償 agent 缺乏跨域知識的持久激活
  → Commit F 中 Executor Subagent brief call / Challenger Subagent：補償單一 agent 缺乏認知角色分離

interrupt_signal 執行義務
  → 每個 hwop-* 操作必須攜帶 interrupt_signal（即使 type:none）
  → urgency=high 必須立即處理，不得推遲到下一個計劃步驟
  → urgency=medium 可選擇記錄後繼續，但必須傳回 Coordinator

張力驅動終止義務
  → 終止由 executor stop_verdict + challenger continue_verdict 雙重機制判斷，不由 active_tensions 空觸發
  → active_tensions 為空但終止條件未達 → 停止並向 user 報告（張力耗盡但核心需求未達）
  → active_tensions 非空但終止條件已達 → 合法終止（剩餘張力不再值得追求）

hwop-fi 雙置義務
  → 每輪 Iteration 中 hwop-fi 必須執行兩次（前置 Step 2 + 後置 Step 5）
  → 兩次均須更新 values_ledger（即使無新標記，明確標注「ledger 無更新」）

八維不跨維度約束
  → 每個認知操作由且僅由一個 hwop-* 工具執行
  → 禁止合併呼叫；需要跨維度時拆成兩個連續步驟
```
