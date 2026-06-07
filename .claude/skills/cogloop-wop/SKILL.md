---
name: cogloop-wop
description: >
  以榮格八維認知功能作為完備認知操作分類系統對任意任務進行動態執行。
  最小化前置計劃，八維私有子操作確保認知覆蓋無遺漏、無跨維度混淆，
  Coordinator 維護全局理解狀態與前沿方向集合，
  每輪 Iteration Subagent 執行完整的認知操作序列（framing → 對齊 → 執行 → 洞見 → 確認 → 比對 → 更新）。
  完整性靠動態 learning 浮現，不靠靜態計劃枚舉。
---

# cogloop-wop

## Intent

對任意任務，以榮格八維認知功能分類系統驅動執行——
借用人類認知操作的**種類分類**（非模擬人類認知觸發過程）：
Setup 建立初始方向集合與任務理解；
Execution Loop 中 Coordinator 管理全局狀態，每輪選定方向、情境化後委派 Iteration Subagent 執行完整的六步認知序列（Ni framing → Fi 前置對齊 → Se 執行 → Ni insight → Fi 後置確認 → Si 即時一致性 → Ti 更新建議）；
Coordinator 整合 learning、更新 running understanding 與 frontier 集合、以 hwop-fe 判斷終止；
條件性以 hwop-te 整合最終輸出。

---

## Oracle Decl

```
任務意義與受眾
  → hwop-fi（意義）與 hwop-fe（受眾）在 Setup 時以 B-source 自答
  → 若任務描述無明確受眾線索，推斷默認受眾；邊界案例升格 user 確認

Frontier 方向完整性
  → 初始 frontier 由 hwop-ni 從 oracle context 推導；可能遺漏某些重要方向
  → hwop-ne 在每輪補充新方向；但感知邊界的方向可能從未被識別
  → 此完整性屬宣告依賴型（以 hwop-fe 滿意判斷為終止錨點）

hwop-fi 偏離識別邊界
  → Fi 判斷「產出是否偏離 intent」是收斂性評估；
    邊界情況（輕微偏離 vs 根本性偏離）升格 user 確認

hwop-te 受眾適配性
  → hwop-te 輸出組織依賴 Setup 時的受眾理解；
    受眾需求若在 Setup 時誤判，hwop-te 的組織方式可能不適配
```

---

## Commits

**主類型宣告：Sequential Chain with Iterator Phase**

Commit 1（Setup）為 SC 起點；Commit 2（Execution Loop）為 Iterator（由 hwop-fe 終止）；Commit 3（Final Output）為條件執行 OP。

---

### Commit 1：Setup（初始前沿建立）

**intent**：任務的意義、受眾、知識缺口均已識別，初始 frontier 方向集合已產出，running understanding 已初始化——為 Execution Loop 提供完整起點。

**edges**：
- **refs 前置**：Setup 前先讀入 refs/ 下所有私有工具文件（hwop-ni 至 hwop-fe）
- **cogmem-wop Mode A（Load）**：Setup 最前置步驟，從跨任務 patterns/ 載入相關規律注入初始 running understanding（標注為「過去規律參考」）；若 store 為空則跳過，標記 `first_task:true`
- **phase-preproc-wop**（Type B 補償）：激活相關 lens edges
- **Step 1 — hwop-fi（意義定向）**：
  - 問：「這個任務為什麼重要？我在為什麼樣的價值工作？」
  - B-source 自答；task_meaning 加入初始 running understanding
- **Step 2 — hwop-fe（受眾定向）**：
  - 問：「這是為誰做的？他們需要什麼？」
  - B-source 自答；audience_orientation 加入初始 running understanding
- **Step 3 — hwop-ne（B-source 缺口感知）**：
  - 問句形式 A：「這個任務我可能不知道或假設了什麼？識別訓練預設值。」
  - 產出：缺口清單
- **Step 4 — hwop-ti（系統化分類）**：
  - 問句形式 A：「以上缺口中，已知 vs 真正未知各是什麼？」
  - 產出：資訊表（已知/未知）
- **Step 5 — hwop-ni（初始方向識別）**：
  - 問句形式 C：「給定 task_meaning + audience + 資訊表，初始 frontier 有哪幾個方向？」
  - 產出：初始 frontier 方向集合（無序，3-7 個方向）
- **初始化 running understanding**：整合 task_meaning + audience_orientation + 資訊表 + frontier 概覽

**oracle**：
- 任務受眾識別充分性（hwop-fe 自答，邊界案例升格 user）

**validation**：
- 正向：hwop-fi / hwop-fe / hwop-ne / hwop-ti / hwop-ni 均已執行；frontier 集合非空；running understanding 已初始化（含意義、受眾、知識狀態）
- 反向：若跳過任一 Setup 步驟、或 frontier 為空、或 running understanding 未包含意義與受眾資訊，則此 commit 未通過

**completeness-termination**（宣告依賴型）：初始 frontier 是否已產出，running understanding 是否已包含任務意義與受眾定向？

**output-compression**：`setup:[meaning:true audience:true gaps:N known/unknown_classified:true frontier:[方向1|方向2|...] understanding:initialized]`

**context-requirements**：N/A（chain 起點）

---

### Commit 2：Execution Loop（Coordinator + Iteration 迴圈）

**intent**：Coordinator 以 running understanding 和 frontier 方向集合管理執行迴圈，直至 hwop-fe 判定 intent 已滿足；每輪 Iteration Subagent 執行完整六步認知序列，將 learning 整合回全局狀態。

**edges**：
- **Coordinator 全局持有**：intent + frontier 方向集合 + running understanding
- **Running Understanding 結構**（含 values_ledger）：
  - task_meaning + audience_orientation（動態，隨 Fe 校準更新）
  - 累積的 learning 摘要 + 當前最重要的理解
  - values_ledger：每次 hwop-fi 標記的價值觀察（感覺偏離/感覺重要/感覺不能做）
- **每輪 Coordinator 操作序列**：
  1. **hwop-si**（跨步一致性）：「最新 learning 與 running understanding 有何矛盾或模式？」
  2. **hwop-ne**（問句形式 B）：把最新 learning 拆成具體元素，對每個元素問「還可以指向哪裡」
  3. **hwop-ni**（問句形式 C）：「從多個維度考量，frontier 中哪個方向反覆浮現為最值得的？」
  4. 情境化選定方向（結合 running understanding）後傳給 Iteration Subagent
  5. 接收回傳：`learning + pre_fi + post_fi + si_issues + fi_ledger_updates + frontier_updates + fe_tension`
  6. **hwop-fe**（問句形式 B，動態場域校準）：「本輪產出後，受眾的張力狀態是什麼？audience_orientation 是否需要修正？」
  7. 更新 running understanding（整合 learning + fi_ledger_updates + si_issues + fe_tension + audience 修正）
  8. **hwop-ti**（問句形式 B）：依 frontier_updates + fe 新張力更新方向集合
  9. **hwop-fe**（問句形式 C，終止判斷）：「受眾帶著當前所有產出離開，他們的場域是和諧的嗎？」
     → 停止 → 進入 Commit 3；繼續 → 下一輪

- **Iteration Subagent（每輪獨立 context）**：
  - 輸入：情境化方向 + running understanding（含 values_ledger）+ intent
  - 每輪七步執行序列：
    1. **hwop-ni**（問句形式 A）：強制多角度考量後收斂到單一 commit（framing effect）
    2. **hwop-fi**（執行前，形式 A）：對照 values_ledger 確認 framing 不觸犯已有標記
       → 若觸犯 → 回到 Step 1 修正 framing（最多 2 次）
    3. **Se**：在 commit 的 framing context 下直接執行產出
    4. **hwop-ni**（問句形式 B）：「在不同解讀角度下，哪個洞見反覆出現？」
    5. **hwop-fi**（執行後，形式 B）：確認真實感 + 更新 values_ledger
    6. **hwop-si**：「這個產出與 running understanding 的先前內容一致嗎？」
    7. **hwop-ti**（問句形式 B）：「給定 learning + fi + si，frontier 需要什麼改變？」
  - 輸出：`learning + pre_fi + post_fi + fi_ledger_updates + si_issues + frontier_update_suggestions`

- **Coordinator 不直接執行任務內容**；所有產出來自 Iteration Subagent 的 Se 步驟
- **每個 Iteration Subagent 開始時**：phase-preproc-wop（Type B 補償，取相關 lens edges）

**oracle**：
- hwop-fi 偏離判定邊界（見 Oracle Decl）
- hwop-fe 終止充分性（何時視為「intent 已滿足」）

**validation**：
- 正向：每輪均執行完整七步序列；running understanding（含 values_ledger）在每輪後更新；hwop-fe 動態校準每輪執行；hwop-fe 終止決策基於場域和諧感
- 反向：若任一輪跳過 hwop-fi（前置或後置）、values_ledger 未更新、hwop-fe 動態校準被跳過、running understanding 的 audience_orientation 從未被修正（哪怕 learning 已改變對受眾的理解）、或 hwop-fe 因 frontier 空而非因場域和諧而終止，則此 commit 未通過

**completeness-termination**（宣告依賴型）：hwop-fe 是否判定 intent 已滿足（內容性終止，非結構性）？

**output-compression**：`loop:[rounds:N last_learning:摘要 frontier:剩餘方向數 understanding:當前理解摘要 fe_verdict:stop+理由]`

**context-requirements**：Commit 1 output-compression（setup state）

---

### Commit 3：Final Output Integration（條件執行）

**intent**：若任務輸出需外部消費（解釋 / 報告 / 分析等獨立產物），hwop-te 已將所有 iteration 產出組織為受眾可消費的形式；否則跳過此 commit，以 Execution Loop 的執行過程本身作為輸出。

**edges**：
- **條件判斷**（Commit 3 起點）：
  - 若 intent 的成功條件是「產物被外部讀者消費」→ 執行 hwop-te
  - 若 intent 的成功條件是「執行過程本身即為交付物」→ 跳過，標記 Commit 3: N/A
- **hwop-te 執行**：
  - 輸入：所有 iteration 產出 + audience_orientation（Setup 時建立）+ intent
  - 問：「把所有步驟的產出組織成 [受眾] 可消費的形式」
  - [已知設計局限：此步無法完全捕捉人類持續 Te 行為；複雜任務的邊做邊整理未被捕捉]
- **產物邊界標示**（hwop-te 執行後）：
  ```
  ---
  ## 產物
  ```

**oracle**：
- 輸出形式的受眾適配性（hwop-te 基於 Setup 的受眾理解；若受眾需求在 Setup 時誤判，輸出可能不適配）

**validation**：
- 正向：hwop-te 已執行（或已確認 N/A 並附理由）；輸出形式對應 audience_orientation
- 反向：若 intent 需要外部消費但跳過 hwop-te，則此 commit 未通過

**completeness-termination**（宣告依賴型）：hwop-te 是否已執行（或 N/A 已確認）？

- **cogmem-wop Mode B（Write）**：Commit 3 完成後（或 Commit 3 N/A 時，在 Execution Loop 完成後），調用 cogmem-wop Mode B，傳入所有 Iteration 累積的顯著旗標（fi_deviations + si_conflicts + ni_rejections + fe_updates）

**output-compression**：N/A（chain 終點）

**context-requirements**：Commit 2 output-compression（loop state + 所有 iteration 產出）；Commit 1 output-compression（audience_orientation）

---

## Edges

```
Private refs 前置義務
  → Commit 1 執行前必須先讀入 cogloop-wop/refs/ 下所有私有工具文件
  → 私有工具（hwop-ni 至 hwop-fe）是 cogloop-wop 的內部認知操作，不調用外部同名工具

設計本質宣告
  → 此 skill 借用榮格八維作為認知操作的完備分類學（種類覆蓋），非模擬人類認知觸發過程
  → 人類實際認知：無意識自發觸發、型別偏好（有強/弱功能，非等權）、功能並發交織
  → 此 skill 的顯式序列化、全八維等權、意識化協議均為 agent-native 設計
  → 正確宣稱：「以人類認知操作的完備分類系統覆蓋認知維度」
  → 錯誤宣稱：「模擬人類思考過程」或「以人類認知迴圈執行」

Type B 補償標注
  → Coordinator 架構（獨立 context 分離）是 Type B：補償 agent 缺乏連續意識
  → Running understanding 的顯式傳遞是 Type B：補償 agent 缺乏持久工作記憶
  → Phase-preproc-wop 呼叫是 Type B：補償 agent 缺乏跨域知識的持久激活
  → 顯式序列化呼叫協議本身亦是 Type B：人類的對應機制是持續的內在狀態（無意識觸發）

八維不跨維度約束
  → 每個認知操作由且僅由一個 hwop-* 工具執行
  → 禁止合併呼叫（如「同時用 Ni + Ne 選方向」→ 應分步：hwop-ne 先補充候選，hwop-ni 再收斂選擇）
  → 發現某步需要跨維度操作 → 拆成兩個連續步驟

hwop-fi 雙置義務
  → 每輪 Iteration 中 hwop-fi 必須執行兩次：執行前（framing 對齊）+ 執行後（產出真實感）
  → 僅執行一次不得視為通過

Running Understanding 更新義務
  → 每輪 Iteration 完成後，Coordinator 必須更新 running understanding
  → 僅附加 learning 而不整合 fi + si 結果，不得視為完整更新

終止語義約束
  → 終止由 hwop-fe 的 intent 滿足判斷觸發，不由 frontier 空觸發
  → Frontier 空但 hwop-fe 未確認 intent 滿足 → 停止並向 user 報告（frontier 耗盡但 intent 未達）
  → Frontier 非空但 hwop-fe 確認 intent 滿足 → 合法終止（剩餘方向不再值得追求）

Frontier 選擇非排序義務
  → Frontier 是無序方向集合；每輪選擇由 hwop-ni 即時決定
  → 禁止預先排序 frontier 再依序執行（等同退化為靜態 exec graph）

Coverage 浮現義務
  → 不使用 coverage-wop 預先規劃覆蓋維度
  → 完整性靠 hwop-ne 在 learning 後識別新方向、hwop-ti 更新 frontier 實現
  → 若最終產出明顯遺漏某維度，來源是 hwop-ne 感知不足，不得以「未使用 coverage-wop」作為原因
```
