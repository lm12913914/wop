---
name: dual-cogloop-wop
description: >
  雙代理人框架辯論層，包裝 cogloop-wop。
  在「應該做什麼」型任務中，先由 ENTJ 代理人建立框架，INTP 代理人挑戰框架邏輯，
  必要時加入 ENFJ 或 INFP 補覆 Fe/Fi 盲點，框架確定後才進入 cogloop-wop 執行。
  核心機制：ENTJ 的 Ni 傾向早收斂 ↔ INTP 的 Ne 阻止過早鎖定——
  這個對立張力本身就是框架驗證的驅動力。
  觸發時機：任務的問題定義本身不確定（「應不應該做 X」「X 是什麼問題」），
  而非執行路徑清楚的「怎麼做 X」型任務。
---

# dual-cogloop-wop

## Intent

單一代理人執行任務時，所有自查（hwop-si/fi/ni）都在同一個初始框架內運行——
若框架本身就錯了，框架內的自查不會觸發 interrupt，agent 會在錯誤方向上越走越深。

dual-cogloop-wop 在 cogloop-wop 執行前加入一個框架辯論層：
ENTJ 代理人（Te+Ni+Se+Fi）傾向早鎖定框架推進執行；
INTP 代理人（Ti+Ne+Si+Fe）持續生成替代框架阻止過早鎖定。
這兩種認知取向的結構性對立，比任何單一代理人的自查都更能捕捉框架層級的錯誤。

框架確定後，cogloop-wop 的 tension_landscape 以協商後的 t_fe_core 初始化，執行照常進行。

---

## 認知角色定義

**ENTJ 角色（Te + Ni + Se + Fi）**：
- 傾向：收斂，早鎖定，推進執行
- 工作：建立 t_fe_core；用 Te 邏輯防守框架；用 Ni 看整體圖景
- 盲點：可能錯誤地自信——Ni 給出的「整體圖景感」不能區分「真的看到全局」和「忽略了某些角度」

**INTP 角色（Ti + Ne + Si + Fe）**：
- 傾向：開口，生成替代，阻止收斂
- 工作：Ne 展開替代框架 → Ti 過濾出有邏輯缺口的挑戰 → 只提交驗證過的挑戰
- 盲點：可能永遠找到新替代框架而無法終止；Fe 是劣勢功能，關係/人的維度容易表淺

**共同盲點（Fe/Fi 雙弱）**：
ENTJ 的 Fi 是第四功能，INTP 的 Fe 是第四功能。
「誰真正有這個張力？」「這個方向是否服務真實價值？」兩個角色都問得表淺。
若任務的利害關係人結構複雜或核心是價值判斷 → 加入 Agent C（ENFJ 或 INFP）。

---

## Oracle Decl

```
框架不確定性邊界
  → 「這個任務是否屬於框架不確定型」：邊界案例升格 user，不得 agent 自行宣告「不需要辯論」

INTP 的 Ti 驗證充分性
  → 「這條 Ne 替代框架是否揭示了邏輯缺口」：Ti 是 agent oracle；充分性由 Ti 判斷，user 只在 ENTJ 和 INTP 無法收斂時介入

ENTJ 的 Te 防守邏輯完整性
  → 「ENTJ 的防守在 Ti 看來是否邏輯完整」：INTP 的 Ti 是 oracle；agent 判斷，user 不介入（除非升格）

協商失敗升格
  → 兩輪後仍未收斂的挑戰：user oracle，agent 不得自行裁定哪一方正確

Agent C 觸發充分性
  → 「這個任務是否需要 ENFJ/INFP 的 Fe/Fi 覆蓋」：agent 識別候選，user 確認
```

---

## Commits

**主類型宣告：Sequential Chain with Conditional Branches**

---

### Commit A：框架不確定性偵測

**intent**：已判斷當前任務是否屬於「框架不確定型」——問題定義本身可以有多種框架，且框架選擇會根本影響執行方向；若非此類型，已路由至標準 cogloop-wop。

**edges**：
- 偵測方式：
  - 任務描述含「應該/要不要/值不值得/是否/哪個方向」等框架選擇語義 → 框架不確定型
  - 任務描述的問題定義清楚，只有執行路徑未定（「怎麼做 X」型）→ 路由 cogloop-wop
  - 邊界案例 → 升格 user 確認
- 若偵測為非框架不確定型：標記 `frame_uncertainty:false`，退出 dual-cogloop-wop，改執行 cogloop-wop

**oracle**：框架不確定性邊界（見 Oracle Decl）

**validation**：
- 正向：已明確輸出 `frame_uncertainty:true|false`；若 false，已路由 cogloop-wop
- 反向：若在 frame_uncertainty:false 的情況下繼續執行後續 Commits，則此 commit 未通過

**completeness-termination**（宣告依賴型）：frame_uncertainty 是否已明確判定？

**output-compression**：`frame_check:[uncertainty:true|false route:dual|cogloop]`

**context-requirements**：任務描述

---

### Commit B：ENTJ 框架建立

**intent**：以 ENTJ 認知角色（Te+Ni+Se+Fi），已從任務描述收斂出單一 t_fe_core 和初始框架結構——不是多個選項，而是一個明確的「這就是問題所在」判斷，配以 Te 支撐的理由。

**edges**：
- 讀入 refs/agent-entj.md
- ENTJ 角色操作序列：
  1. **Ni**：「給定任務描述，最核心的一個框架是什麼？問題的本質是什麼？」→ 收斂到單一框架
  2. **Te**：「這個框架的依據是什麼？它在外部標準上是合理的嗎？」→ 建立防守基礎
  3. 產出：`entj_frame { t_fe_core, reasoning, key_assumptions }`
- **單一框架義務**：ENTJ 不得輸出「可能是 A 或 B」；如果 Ni 無法收斂，標記為 `ni_unable_to_converge` 並升格 user

**oracle**：N/A（ENTJ 框架是 INTP 的輸入，不需要 user 確認）

**validation**：
- 正向：t_fe_core 是單一清楚的陳述；有 Te-based reasoning；key_assumptions 已列出
- 反向：若 t_fe_core 含「可能是...或...」、reasoning 缺失、或 key_assumptions 為空，則此 commit 未通過

**completeness-termination**（宣告依賴型）：entj_frame 是否已產出且為單一收斂框架？

**output-compression**：`entj_frame:[t_fe_core:摘要 assumptions:N reasoning:ready]`

**context-requirements**：Commit A output-compression；任務描述

---

### Commit C：INTP 框架挑戰

**intent**：以 INTP 認知角色（Ti+Ne+Si+Fe），已從 ENTJ 框架生成替代框架清單，並以 Ti 過濾出真正揭示邏輯缺口的挑戰——只提交 Ti 驗證過的挑戰，不提交所有 Ne 產出。

**edges**：
- 讀入 refs/agent-intp.md
- INTP 角色操作序列：
  1. **Ne**：「ENTJ 的框架假設了哪些前提？如果這些前提不成立，問題會是什麼樣的？有哪些替代框架？」→ 展開替代框架清單（不過濾，全部列出）
  2. **Ti**：「這些替代框架中，哪些揭示了 ENTJ 框架的實際邏輯缺口？評估每個的邏輯成立條件。」→ 過濾，只保留 Ti 確認有邏輯基礎的挑戰
  3. **Si**：「ENTJ 的框架是否與此類問題的既有理解或領域規律有矛盾？」→ 加入任何 Si 衝突
  4. 產出：`intp_challenges [Ti 驗證清單]`
- 若清單為空（Ti 確認所有替代框架均不成立）：標記 `challenges:none`，框架直接進入確認

**oracle**：INTP 的 Ti 驗證充分性（見 Oracle Decl）

**validation**：
- 正向：Ne 產出已完整展開；Ti 過濾已執行；提交給 ENTJ 的只有 Ti 驗證過的挑戰
- 反向：若 Ne 展開不完整（少於 3 個替代框架嘗試）、或 Ti 過濾未執行直接提交所有 Ne 產出，則此 commit 未通過

**completeness-termination**（宣告依賴型）：intp_challenges 是否已產出（包含空集的確認）？

**output-compression**：`intp_challenges:[count:N ne_generated:M ti_validated:N si_flags:K]`

**context-requirements**：Commit B output-compression（entj_frame）

---

### Commit D：框架協商

**intent**：ENTJ 已對每條 INTP 的 Ti 驗證挑戰做相關性分類（frame-relevant / execution-level），INTP 的 Ti 已驗證分類是否邏輯成立；frame-relevant 的挑戰均已解決或升格，execution-level 的挑戰已延後至 cogloop-wop tension_landscape，框架已確定。

**edges**：
- 若 `challenges:none` → 跳過，標記 Commit D: N/A，框架直接確定
- 協商序列（每條挑戰，獨立追蹤）：
  1. **ENTJ 相關性分類（Ni 判斷）**：
     - `frame-relevant`：「這條挑戰如果未解決，t_fe_core 本身就是錯的」→ 必須在框架確定前處理
     - `execution-level`：「這是真實的邏輯問題，但屬於如何執行的問題，不影響問題定義本身」→ 延後進入 cogloop-wop tension_landscape
  2. **INTP Ti 驗證分類**：「ENTJ 的分類邏輯上成立嗎？這條挑戰真的不需要改變 t_fe_core 就能處理嗎？」
     - 同意分類 → 執行下一步
     - 不同意分類（認為此挑戰確實需要改變 t_fe_core）→ 挑戰維持 frame-relevant，進入步驟 3
  3. **frame-relevant 挑戰的協商**：ENTJ 回應（接受修改 t_fe_core / Te 防守）→ INTP Ti 審查防守邏輯完整性
     - 防守邏輯完整 → 挑戰已解決
     - 防守仍有邏輯缺口且無法在此任務範圍內解決 → 升格**該條挑戰**給 user
- **終止條件**：所有挑戰均已分類，且 INTP Ti 同意分類；frame-relevant 挑戰均已解決或升格；execution-level 挑戰已記錄待移入 tension_landscape
- **框架修改義務**：ENTJ 每次接受 frame-relevant 挑戰後，更新 `entj_frame.t_fe_core`；不得「接受但不修改」

**oracle**：協商失敗升格（見 Oracle Decl）

**validation**：
- 正向：每條挑戰均有 ENTJ 相關性分類 + INTP Ti 驗證；frame-relevant 挑戰均已解決或升格；execution-level 挑戰已記錄；最終 t_fe_core 已更新
- 反向：若有挑戰未分類、Ti 驗證分類被跳過、ENTJ 用「execution-level」規避所有挑戰（而 INTP Ti 未審查）、或 ENTJ 接受挑戰但 t_fe_core 未更新，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有 Ti 驗證挑戰是否均已分類（frame-relevant / execution-level），且分類是否均經 INTP Ti 驗證，且 frame-relevant 挑戰是否均已解決或升格？

**output-compression**：`negotiation:[rounds:N resolved:N escalated:N final_t_fe_core:摘要]`

**context-requirements**：Commit B output-compression；Commit C output-compression

---

### Commit E：Fe/Fi 補查（條件執行）

**intent**：若任務涉及複雜利害關係人結構或核心是價值判斷，已加入 ENFJ（Fe 主導）或 INFP（Fi 主導）角色對已協商框架做補查；否則跳過並標記 Commit E: N/A。

**edges**：
- 觸發條件（任一成立即觸發）：
  - 任務涉及多個利害關係人，且 Commit D 的框架對「誰的張力」未明確定義 → ENFJ
  - 任務的核心是價值選擇（而非效率/邏輯問題），且 Commit D 的框架未回應「這個方向是否真實服務應有的價值」 → INFP
- **ENFJ 角色**（Fe+Ni+Se+Ti）補查問：
  - 「框架定義的受眾是否是真正有這個張力的人？有沒有利害關係人被排除在外？」
  - 產出：`fe_check { actual_audience_tension, missing_stakeholders }`
- **INFP 角色**（Fi+Ne+Si+Te）補查問：
  - 「這個框架是否在解決真正的問題，還是一個代理指標？解決它是否會製造更深的問題？」
  - 產出：`fi_check { authenticity_assessment, downstream_risks }`
- 補查結果若揭示框架需修正 → 回到 Commit D（最多一次回流）

**oracle**：Agent C 觸發充分性（見 Oracle Decl）

**validation**：
- 正向：觸發條件已評估；若觸發，相應角色已執行補查；補查結論已整合到框架（或明確記錄「框架不需修改」）
- 反向：若觸發條件成立但跳過補查，則此 commit 未通過

**completeness-termination**（宣告依賴型）：Fe/Fi 補查是否已執行或明確標記 N/A？

**output-compression**：`fe_fi_check:[triggered:true|false type:enfj|infp|none result:修改|確認|n/a]`

**context-requirements**：Commit D output-compression（final_t_fe_core）

---

### Commit F：cogloop-wop 執行（含 INTP 監控）

**intent**：以協商確定的 t_fe_core 初始化 tension_landscape，執行 cogloop-wop 三個 Commits；INTP 角色在每次 Coordinator 的重大 Ni reframe 時做一次 Si 一致性 spot-check。

**edges**：
- **框架注入義務**：cogloop-wop 的 Commit 1 不重新推導 t_fe_core；直接使用 Commit D（或 E）確定的 t_fe_core 初始化 meta.audience_state
- **INTP spot-check 觸發條件**（在 cogloop-wop Coordinator 每輪結束時評估）：
  - 發生重大 Ni reframe（hwop-ni 的 interrupt_signal urgency=high） → INTP 角色執行 Si check：「新框架是否與協商確定的 t_fe_core 一致？」
  - 執行結果出現框架建立時未預期的矛盾 → INTP 角色執行 Ti check：「協商框架的邏輯完整性是否仍然成立？」
- **Spot-check 不干擾正常執行**：若 Si/Ti check 無問題，繼續；若有問題，作為新的 ni-type tension 加入 tension_landscape
- **執行本體**：cogloop-wop Commits 1-3（完整執行）

**oracle**：cogloop-wop 的 oracle（見 cogloop-wop Oracle Decl）

**validation**：
- 正向：cogloop-wop 使用了協商後的 t_fe_core；INTP spot-check 在觸發條件成立時執行；cogloop-wop Commits 1-3 完整執行
- 反向：若 cogloop-wop 重新推導 t_fe_core（忽略協商結果）、或 spot-check 觸發條件成立但未執行，則此 commit 未通過

**completeness-termination**（宣告依賴型）：cogloop-wop 三個 Commits 是否已完整執行？

**output-compression**：N/A（chain 終點；輸出為 cogloop-wop 的最終產物）

**context-requirements**：Commit D output-compression（final_t_fe_core）；Commit E output-compression

---

## Edges

```
觸發條件前置義務
  → 必須在任何框架辯論前執行 Commit A（框架不確定性偵測）
  → 若偵測為「怎麼做型」任務，禁止執行後續 Commits，直接路由 cogloop-wop
  → 跳過 Commit A 直接進入 Commit B 是禁止的

ENTJ 單一框架義務
  → Commit B 的輸出必須是單一收斂的 t_fe_core，不接受「A 或 B」型輸出
  → 若 Ni 無法收斂 → 標記 ni_unable_to_converge，升格 user

INTP Ti 過濾義務
  → Ne 展開後必須執行 Ti 過濾才能提交挑戰
  → 禁止把所有 Ne 替代框架直接提交給 ENTJ（即使 agent 主觀認為都值得考慮）
  → Ti 過濾後為空是合法結果，不代表 INTP 失職

協商終止義務
  → Commit D 不設硬性輪數上限；終止條件是「所有挑戰均已分類且 INTP Ti 同意分類，且 frame-relevant 挑戰均已解決或升格」
  → ENTJ 的相關性分類（frame-relevant / execution-level）是 Ni 判斷，不是規避機制——INTP 的 Ti 必須驗證每個分類的邏輯成立性
  → 升格條件是「某條 frame-relevant 挑戰多輪後 Ti 仍確認邏輯缺口存在且無法在此任務範圍內解決」——升格的是該條挑戰，不是整批辯論
  → execution-level 挑戰不在 Commit D 內解決；記錄後移入 cogloop-wop 的 tension_landscape 作為 ne-type 或 si-type 張力

框架注入義務
  → cogloop-wop 的 t_fe_core 來自協商結果，不得在執行中重新推導
  → 若執行過程中 INTP spot-check 發現框架問題，作為 tension 加入 tension_landscape，不得繞過已確立的框架

共同盲點宣告義務
  → ENTJ 和 INTP 的 Fe/Fi 均為第四功能（劣勢）
  → 涉及「誰真正有這個張力」或「是否服務真實價值」的判斷，不得僅靠這兩個角色自查
  → 若未觸發 Commit E 但任務顯然涉及複雜利害關係人 → 標記為已知盲點，向 user 揭露

設計本質宣告
  → 「ENTJ 角色」和「INTP 角色」是同一個 agent 採取不同認知取向，不是真正分離的執行體
  → ENTJ 模式：先 Ni 收斂，後 Te 防守，拒絕多選項
  → INTP 模式：先 Ne 展開，後 Ti 過濾，拒絕收斂
  → 認知取向的切換必須明確，不得在同一步驟混用（如：「ENTJ 提出三個可能的框架...」是禁止的）
```
