---
name: dual-cogloop-wop
description: >
  雙代理人框架辯論層，包裝 cogloop-wop。
  在「應該做什麼」型任務中，先選定合適的 executor + challenger 認知搭配，
  由 executor 建立框架、challenger 挑戰框架，框架確定後才進入 cogloop-wop 執行。
  搭配根據任務的框架錯誤類型動態選擇，不設固定預設。
  觸發時機：任務的問題定義本身不確定（「應不應該做 X」「X 是什麼問題」），
  而非執行路徑清楚的「怎麼做 X」型任務。
---

# dual-cogloop-wop

## Intent

單一代理人執行任務時，所有自查（hwop-si/fi/ni）都在同一個初始框架內運行——
若框架本身就錯了，框架內的自查不會觸發 interrupt，agent 會在錯誤方向上越走越深。

dual-cogloop-wop 在 cogloop-wop 執行前加入框架辯論層：
executor 角色傾向收斂並鎖定框架；challenger 角色從不同認知角度阻止過早鎖定。
兩者的結構性對立比任何單一代理人的自查都更能捕捉框架層級的錯誤。

搭配選擇不是固定的——任務的框架錯誤類型決定哪個 executor+challenger 組合最有效。
框架確定後，cogloop-wop 的 tension_landscape 以協商後的 t_fe_core 初始化，執行照常進行。

---

## 可用角色目錄

**Executor 角色（傾向收斂，推進框架）：**

- **ENTJ（Te+Ni+Se+Fi）**：效率/結果驅動型執行者。Te 組織外部目標，Ni 收斂到整體圖景。適合「如何達成可衡量結果」型框架。
- **INTJ（Ni+Te+Fi+Se）**：願景/策略驅動型執行者。Ni 主導，深度收斂到長遠模式。適合「我們在建立什麼方向」型框架。

**Challenger 角色（傾向開口，挑戰框架）：**

- **INTP（Ti+Ne+Si+Fe）**：邏輯/結構挑戰者。Ti 驗證邏輯完整性，Ne 生成替代框架。適合挑戰「邏輯框架是否選對了」。
- **INFP（Fi+Ne+Si+Te）**：價值/真實性挑戰者。Fi 偵測方向是否真實，Ne 生成替代視角。適合挑戰「方向是否值得追求」。
- **ENFJ（Fe+Ni+Se+Ti）**：利害關係人挑戰者。Fe 感知誰有張力，Ni 看到關係模式。適合挑戰「服務對象是否正確」。

---

## 搭配選擇邏輯

```
合法搭配（每對在四個功能域的取向完全相反）：

  邏輯/結構框架選錯  → ENTJ + INTP
    適用：框架的問題是推論有缺口、前提不成立、定義不清

  方向真實性/價值    → INTJ + INFP
    適用：框架邏輯上成立，但方向本身是否值得追求、是否是代理指標

  服務對象/利害關係人 → ENTJ + ENFJ
    適用：框架可能服務了錯誤的受眾，或有關鍵利害關係人被排除

  戰略願景深度       → INTJ + INTP
    適用：框架缺乏長遠的結構性洞察，需要深度邏輯挑戰

  用戶在場（討論模式）→ agent 扮演用戶認知集合的互補型（executor 角色）
    用戶本身即 challenger；不需要獨立的 challenger agent
    補充：若搭配後仍有盲點域，加入 Commit E 補查

錯誤類型不清楚或多種並存 → ENTJ + INTP（最寬邏輯覆蓋）+ 標記 Commit E 補查需求
```

---

## Oracle Decl

```
框架不確定性邊界
  → 「這個任務是否屬於框架不確定型」：邊界案例升格 user，不得 agent 自行宣告「不需要辯論」

搭配選擇充分性
  → 「選定的搭配是否對應當前任務的主要框架錯誤類型」：agent 判斷，邊界案例升格 user 確認
  → 「用戶是否正在扮演 challenger 角色（討論模式）」：agent 從互動模式偵測，不確定時升格 user

Challenger 的挑戰驗證
  → 「challenger 的挑戰是否基於其主導功能的有效輸出」：由 challenger 的主導功能自行判斷
  → user 只在 executor 和 challenger 無法收斂時介入

Executor 的分類邏輯
  → 「challenger 的挑戰屬於 frame-relevant 還是 execution-level」：executor 的 Ni 判斷；challenger 驗證分類邏輯成立性

協商失敗升格
  → 某條 frame-relevant 挑戰無法在任務範圍內解決：user oracle，agent 不得自行裁定

剩餘盲點補查觸發
  → 「選定搭配後是否仍有未覆蓋的功能盲點值得補查」：agent 識別，user 確認
```

---

## Commits

**主類型宣告：Sequential Chain with Conditional Branches**

---

### Commit A：框架不確定性偵測 + 搭配選擇

**intent**：已判斷任務是否屬於框架不確定型；若是，已依框架錯誤類型選定 executor+challenger 搭配（或確認用戶在場而採單 executor 模式），為後續辯論層提供角色基礎。

**edges**：
- **Sub-step 1：框架不確定性偵測**
  - 任務描述含「應該/要不要/值不值得/是否/哪個方向」等框架選擇語義 → 框架不確定型
  - 任務描述的問題定義清楚，只有執行路徑未定（「怎麼做 X」型）→ 路由 cogloop-wop，退出
  - 邊界案例 → 升格 user 確認
- **Sub-step 2：搭配選擇（框架不確定型才執行）**
  - 偵測用戶是否正在扮演 challenger（討論模式）：
    - 是 → agent 取用戶認知集合的互補型為 executor；記錄 `mode:user_present`；跳過獨立 challenger agent
    - 否 → 繼續框架錯誤類型偵測
  - 偵測主要框架錯誤類型（從任務描述語義判斷）：
    - 邏輯/結構 → ENTJ + INTP
    - 價值/真實性 → INTJ + INFP
    - 利害關係人 → ENTJ + ENFJ
    - 戰略願景 → INTJ + INTP
    - 不清楚/多種 → ENTJ + INTP + 標記 `commit_e_needed:true`
  - 邊界案例升格 user 確認搭配選擇
  - 產出：`pairing { executor, challenger, mode, error_type, commit_e_needed }`

**oracle**：框架不確定性邊界；搭配選擇充分性（見 Oracle Decl）

**validation**：
- 正向：已明確輸出 frame_uncertainty；若 false 已路由 cogloop-wop；若 true 已產出 pairing 且每個欄位有明確值
- 反向：若 frame_uncertainty:false 仍繼續辯論層、或 frame_uncertainty:true 但未選定搭配即進入 Commit B，則此 commit 未通過

**completeness-termination**（宣告依賴型）：frame_uncertainty 是否已判定，且若為 true，pairing 是否已選定？

**output-compression**：`frame_check:[uncertainty:true|false] pairing:[executor:X challenger:Y mode:solo|user_present error_type:Z commit_e_needed:true|false]`

**context-requirements**：任務描述；用戶互動模式（若存在）

---

### Commit B：Executor 框架建立

**intent**：以 Commit A 選定的 executor 認知角色，已從任務描述收斂出單一 t_fe_core 和初始框架結構——不是多個選項，而是一個明確的「這就是問題所在」判斷，配以 executor 主導功能支撐的理由。

**edges**：
- 讀入對應的 `refs/agent-{executor}.md`
- executor 角色操作序列（依功能棧，主導功能先）：
  - ENTJ：Ni 收斂框架 → Te 建立外部依據
  - INTJ：Ni 深度收斂 → Te 結構化論述
  - （用戶在場模式）：agent 以用戶互補型執行，以對話中已浮現的資訊為輸入
- 產出：`executor_frame { t_fe_core, reasoning, key_assumptions }`
- **單一框架義務**：executor 不得輸出「可能是 A 或 B」；若主導功能無法收斂，標記 `converge_failed` 並升格 user

**oracle**：N/A（executor 框架是 challenger 的輸入，不需要 user 確認）

**validation**：
- 正向：t_fe_core 是單一清楚的陳述；有主導功能支撐的 reasoning；key_assumptions 已列出
- 反向：若 t_fe_core 含「可能是...或...」、reasoning 缺失、key_assumptions 為空，則此 commit 未通過

**completeness-termination**（宣告依賴型）：executor_frame 是否已產出且為單一收斂框架？

**output-compression**：`executor_frame:[role:X t_fe_core:摘要 assumptions:N]`

**context-requirements**：Commit A output-compression（pairing）；任務描述

---

### Commit C：Challenger 框架挑戰

**intent**：以 Commit A 選定的 challenger 認知角色，已從 executor 框架生成挑戰，並以 challenger 的主導功能過濾出真正有效的挑戰——只提交主導功能驗證過的挑戰，不提交所有探索產出。

**edges**：
- 若 `mode:user_present` → 跳過，標記 Commit C: N/A（用戶扮演 challenger，此步不執行）
- 讀入對應的 `refs/agent-{challenger}.md`
- challenger 角色操作序列（依功能棧）：
  - INTP：Ne 展開替代框架（不過濾）→ Ti 過濾出邏輯缺口 → Si 補充歷史矛盾
  - INFP：Ne 展開替代視角 → Fi 過濾出真實性問題 → Si 補充價值歷史
  - ENFJ：Fe 掃描利害關係人視角 → Ni 識別關係模式 → Ti 驗證邏輯成立性
- **過濾義務**：展開後必須以主導功能（Ti/Fi/Fe）過濾；過濾後為空是合法結果
- 產出：`challenger_challenges [主導功能驗證清單]`
- 若清單為空：標記 `challenges:none`

**oracle**：Challenger 的挑戰驗證（見 Oracle Decl）

**validation**：
- 正向：展開已完整（至少 3 個不同角度嘗試）；主導功能過濾已執行；提交的只有主導功能驗證過的挑戰
- 反向：若展開不完整、過濾未執行直接提交所有探索產出，則此 commit 未通過

**completeness-termination**（宣告依賴型）：challenger_challenges 是否已產出（包含空集的確認）？

**output-compression**：`challenger_challenges:[role:Y count:N generated:M validated:N]`

**context-requirements**：Commit B output-compression（executor_frame）

---

### Commit D：框架協商

**intent**：Executor 已對每條挑戰做相關性分類（frame-relevant / execution-level），Challenger 的主導功能已驗證分類是否邏輯成立；frame-relevant 的挑戰均已解決或升格，execution-level 的挑戰已延後至 cogloop-wop tension_landscape，框架已確定。

**edges**：
- 若 `challenges:none` 或 `mode:user_present` → 跳過，標記 Commit D: N/A（框架直接確定 or 用戶已即時協商）
- 協商序列（每條挑戰，獨立追蹤）：
  1. **Executor 相關性分類（主導 Ni 判斷）**：
     - `frame-relevant`：「這條挑戰如果未解決，t_fe_core 本身就是錯的」
     - `execution-level`：「這是真實的問題，但屬於執行層，不影響問題定義」→ 延後進入 tension_landscape
  2. **Challenger 主導功能驗證分類**：「Executor 的分類在我的主導功能看來邏輯成立嗎？」
     - 同意 → 執行下一步
     - 不同意 → 挑戰維持 frame-relevant
  3. **frame-relevant 挑戰的協商**：Executor 回應（接受修改 t_fe_core / 主導功能防守）→ Challenger 主導功能審查防守
     - 審查通過 → 挑戰已解決
     - 審查不通過且無法在任務範圍內解決 → 升格**該條挑戰**給 user
- **終止條件**：所有挑戰均已分類且 Challenger 同意分類；frame-relevant 挑戰均已解決或升格；execution-level 挑戰已記錄
- **框架修改義務**：Executor 每次接受 frame-relevant 挑戰後，更新 `executor_frame.t_fe_core`

**oracle**：Executor 的分類邏輯；協商失敗升格（見 Oracle Decl）

**validation**：
- 正向：每條挑戰均有 Executor 分類 + Challenger 驗證；frame-relevant 挑戰均已解決或升格；execution-level 已記錄；t_fe_core 已更新
- 反向：若有挑戰未分類、Challenger 驗證被跳過、Executor 以 execution-level 規避所有挑戰（未被驗證）、或接受後 t_fe_core 未更新，則此 commit 未通過

**completeness-termination**（宣告依賴型）：所有挑戰是否均已分類、驗證、且 frame-relevant 挑戰均已解決或升格？

**output-compression**：`negotiation:[rounds:N resolved:N escalated:N final_t_fe_core:摘要]`

**context-requirements**：Commit B output-compression；Commit C output-compression

---

### Commit E：剩餘盲點補查（條件執行）

**intent**：若選定搭配在協商後仍有未覆蓋的功能盲點，且任務在該盲點域有已知風險，已加入對應補查角色執行補查；否則跳過並標記 Commit E: N/A。

**edges**：
- 觸發條件（任一成立即觸發）：
  - Commit A 標記 `commit_e_needed:true` → 執行盲點評估
  - 協商後框架對「誰有這個張力」仍未明確，且選定搭配無 Fe-dominant 角色 → 加入 ENFJ 補查
  - 協商後框架未回應「方向是否真實」，且選定搭配無 Fi-dominant 角色 → 加入 INFP 補查
- 補查角色讀入對應 refs 文件，執行補查問句（見各角色 refs）
- 補查結果若揭示框架需修正 → 回到 Commit D（最多一次回流）
- 若選定搭配已覆蓋所有相關盲點 → 標記 Commit E: N/A（不強制執行）

**oracle**：剩餘盲點補查觸發（見 Oracle Decl）

**validation**：
- 正向：觸發條件已評估；若觸發，補查已執行；補查結論已整合或明確記錄「框架不需修改」
- 反向：若觸發條件成立但跳過補查，則此 commit 未通過

**completeness-termination**（宣告依賴型）：盲點補查是否已執行或明確標記 N/A？

**output-compression**：`blind_spot_check:[triggered:true|false roles:[清單] result:修改|確認|n/a]`

**context-requirements**：Commit D output-compression；Commit A output-compression（pairing）

---

### Commit F：cogloop-wop 執行（含 Challenger 監控）

**intent**：以協商確定的 t_fe_core 初始化 tension_landscape，執行 cogloop-wop 三個 Commits；Challenger 角色（若存在）在每次 Coordinator 的重大 Ni reframe 時做一次一致性 spot-check。

**edges**：
- **框架注入義務**：cogloop-wop 的 Commit 1 直接使用 Commit D（或 E）確定的 t_fe_core，不重新推導
- **Challenger spot-check 觸發條件**（在 cogloop-wop Coordinator 每輪結束時評估）：
  - 發生重大 Ni reframe（interrupt_signal urgency=high）→ Challenger 主導功能 check：「新框架是否與協商確定的 t_fe_core 一致？」
  - 執行結果出現框架建立時未預期的矛盾 → Challenger 主導功能 check：「協商框架的核心前提是否仍然成立？」
- **Spot-check 不干擾正常執行**：無問題則繼續；有問題則作為新張力加入 tension_landscape
- 若 `mode:user_present`：用戶本身持續扮演 challenger，spot-check 由用戶的自然互動完成，不另行執行
- **執行本體**：cogloop-wop Commits 1-3（完整執行）

**oracle**：cogloop-wop 的 oracle（見 cogloop-wop Oracle Decl）

**validation**：
- 正向：cogloop-wop 使用了協商後的 t_fe_core；Spot-check 在觸發條件成立時執行；cogloop-wop Commits 1-3 完整執行
- 反向：若 cogloop-wop 重新推導 t_fe_core、或 spot-check 觸發條件成立但未執行，則此 commit 未通過

**completeness-termination**（宣告依賴型）：cogloop-wop 三個 Commits 是否已完整執行？

**output-compression**：N/A（chain 終點；輸出為 cogloop-wop 的最終產物）

**context-requirements**：Commit D output-compression（final_t_fe_core）；Commit E output-compression

---

## Edges

```
觸發條件前置義務
  → 必須在任何框架辯論前執行 Commit A（包含搭配選擇）
  → 若偵測為「怎麼做型」任務，禁止執行後續 Commits，直接路由 cogloop-wop
  → 搭配未選定即進入 Commit B 是禁止的

無預設搭配義務
  → 不存在「預設搭配」；每次執行必須從任務特性動態選定
  → ENTJ+INTP 是錯誤類型不清楚時的覆蓋選擇，不是預設

Executor 單一框架義務
  → Commit B 的輸出必須是單一收斂的 t_fe_core，不接受「A 或 B」型輸出
  → 若主導功能無法收斂 → 標記 converge_failed，升格 user

Challenger 主導功能過濾義務
  → 展開後必須以 challenger 的主導功能過濾才能提交挑戰
  → 禁止把所有探索產出直接提交（即使 agent 主觀認為都值得考慮）
  → 過濾後為空是合法結果，不代表 challenger 失職

協商終止義務
  → Commit D 不設硬性輪數上限；終止條件是「所有挑戰均已分類且 Challenger 同意分類，且 frame-relevant 挑戰均已解決或升格」
  → Executor 的相關性分類（frame-relevant / execution-level）是 Ni 判斷，不是規避機制——Challenger 的主導功能必須驗證每個分類的邏輯成立性
  → 升格條件是「某條 frame-relevant 挑戰多輪後仍無法解決」——升格的是該條挑戰，不是整批辯論
  → execution-level 挑戰不在 Commit D 內解決；記錄後移入 cogloop-wop 的 tension_landscape

框架注入義務
  → cogloop-wop 的 t_fe_core 來自協商結果，不得在執行中重新推導
  → 若執行過程中 Challenger spot-check 發現框架問題，作為 tension 加入 tension_landscape，不得繞過已確立的框架

用戶在場模式義務
  → 偵測到用戶扮演 challenger 時（討論模式），Commits C 和 D 標記 N/A
  → Agent 在此模式下只執行 executor 角色，不執行獨立 challenger
  → Commit E 補查的觸發條件仍然適用（用戶的認知盲點可能與所選搭配的盲點重疊）

設計本質宣告
  → 各角色是同一個 agent 採取不同認知取向，不是真正分離的執行體
  → 角色切換必須明確：executor 模式拒絕多選項；challenger 模式拒絕收斂
  → 不得在同一步驟混用角色取向（如「ENTJ 提出三個可能的框架」是禁止的）
```
