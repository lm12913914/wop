# phase-preproc-wop

## Intent

給定 Phase brief（phase 的結構角色 × 當前任務描述），在乾淨的 context 中動態讀取 WOP lens，選出對此 phase 在此任務中具有結構性相關性的 edges，再讀取這些 edges 所引用的 principles，將兩個知識層的洞見轉化為可立即作用於 phase subagent 的可操作指令——而非框架描述或摘要。

---

## Oracle Decl

```
Phase brief 完整性
  → 執行者無法確認 Phase brief 是否完整捕捉了 phase 的結構角色與當前任務情境
  → Phase brief 完整性屬呼叫技能的責任；若 brief 不完整，所選出的 edges 可能不相關或遺漏重要面向

Edge selection 感知邊界
  → 宣告「已無更多相關 edges」屬感知邊界宣告，無外部閉合機制驗證
  → 完整性為枚舉依賴型；存在結構上遺漏相關 edges 的可能性
```

---

## Commits

**主類型宣告：Output Property（輸出屬性型）**

phase-preproc-wop 的三個執行屬性（知識萃取對應性、知識層完整性、指令可操作性）為並行輸出不變量，各自從不同維度約束輸出品質，無執行路徑間的狀態依賴，屬 Output Property。

---

### P1：知識萃取對應性

**intent**：產出中每一條洞見均可追溯至一個具體的 WOP 知識來源（lens edge 或 principle），且該來源對 Phase brief 所描述的 phase 在當前任務中具有直接的結構性相關性。

**edges**：
- 每條洞見輸出時必須附上來源標識（edge pair 名稱或 principle 名稱）
- 相關性標準：「此 edge/principle 的結構性交叉，是否直接約束此 phase 在此任務中的執行行為或輸出屬性？」
  - 是 → 相關，可納入
  - 否（一般性有用，但無 phase-task 特定約束力）→ 排除
- 相關性判斷依據是 phase-task 特定性，而非一般性有用性

**oracle**：
- Edge selection 感知邊界（枚舉依賴型；見 Oracle Decl）
- Phase brief 完整性（呼叫技能的責任；見 Oracle Decl）

**validation**：
- 正向：每條洞見附有來源標識；每個被引用來源對 Phase brief 具有 phase-task 特定的結構性相關性
- 反向：若任一洞見缺乏來源標識、或任一被引用來源僅具一般性相關性而無 phase-task 特定約束力，則此屬性未通過

**completeness-termination**（枚舉依賴型）：每條洞見是否均附有來源標識，且每個來源是否均具有 phase-task 特定的結構性相關性？

**output-compression**：N/A（Output Property；無狀態依賴）

**context-requirements**：N/A（Output Property；無前序狀態依賴）

---

### P2：知識層完整性

**intent**：產出覆蓋兩個正交知識層——cross-principles 層（lens edges 產生的跨原則洞見）與 single-principles 層（被選出 edges 所引用的 principles 產生的單一原則洞見）——兩者缺一不可；single-principles 層的讀取來源嚴格限定於 cross-principles 層選出的 edges 所引用的 principles 內。

**edges**：
- Cross-principles 層洞見必須來自 lens/SKILL.md 中的 [A × B] 格式 edges
- Single-principles 層洞見必須來自 cross-principles 層選出的 edges 所引用的 principles
- Single-principles 層讀取範圍嚴格限定：不得讀取未被選出 edges 引用的 principles
- 若 edge selection 結果為零（無相關 edges）：禁止繼續產出洞見；必須回報呼叫方「此 Phase brief 未能選出任何相關 edges」，等待呼叫方處理

**oracle**：
- Phase brief 完整性（影響是否能選出任何相關 edges；見 Oracle Decl）

**validation**：
- 正向：產出包含 cross-principles 層洞見至少一條，且 single-principles 層洞見至少一條；single-principles 層的讀取來源均在 cross-principles 層選出的 edges 所引用的 principles 範圍內
- 反向：若任一層缺失、或 single-principles 層引用了未被選出 edges 引用的 principles，則此屬性未通過

**completeness-termination**（宣告依賴型）：產出是否包含兩個知識層各至少一條洞見，且 single-principles 層的來源是否限定在選出 edges 引用的 principles 內？

**output-compression**：N/A（Output Property）

**context-requirements**：N/A（Output Property）

---

### P3：指令可操作性

**intent**：產出中無任何洞見採用摘要形式或框架描述形式；每條洞見均為具體的可操作指令，直接指示此 phase 應採取的行為及其 WOP 結構性原因。

**edges**：
- 禁止的形式（摘要 / 框架描述形式）：
  - 「[A] 與 [B] 之間存在張力」
  - 「[X 原則] 指出...」「根據 [X 原則]，...」
  - 「注意 [X]」「需要考量 [X]」
  - 任何描述 WOP 概念而非指示 phase 行為的表達形式
- 要求的形式（指令形式）：
  - 「此 phase 應 [具體行為]，因為 [WOP 結構性原因]」
  - 或等效的行為導向表述，明確說明 phase 應做什麼
- 禁止實作依賴命名：洞見中不得使用可能因實作變更而過時的標籤
  - 禁止：「在 Commit N 中執行 X」「在 Step Y 時檢查 Z」（具體編號可能隨實作變更而過時）
  - 使用：結構性位置描述（「在框架確認前」「在產物寫入後」「在任何子空間操作前」）

**oracle**：
- 某條洞見是否真正可操作（還是只是重述 WOP 概念）：呼叫技能的 phase 情境是驗收標準，執行者無法自行確認充分性

**validation**：
- 正向：每條洞見均採用指令形式，包含明確的 phase 行為指示與 WOP 結構性原因
- 反向：若任一洞見為純描述性表達、框架摘要形式、或包含實作依賴命名，則此屬性未通過

**completeness-termination**（在已產出洞見集合內為結構保證型）：產出的每條洞見是否均通過指令形式測試（有明確 phase 行為指示、無描述性表達、無實作依賴命名）？

**output-compression**：N/A（Output Property）

**context-requirements**：N/A（Output Property）

---

## Edges

```
WOP 知識庫讀取前置義務
  → lens/SKILL.md 全文必須在 edge selection 前讀入完畢
  → 不得跳過 lens 直接選取 principles 或直接產出洞見

Phase brief 視角前置義務
  → 在任何 edge selection 動作前，必須以 Phase brief（phase 結構角色 × 當前任務描述）作為過濾視角顯式宣告
  → Edge selection 標準：「此 edge 的跨越視角對此 phase 在此任務中具有直接結構性相關性」
  → 禁止以「此 edge 一般性有用」作為 selection 依據

兩個知識層義務
  → Cross-principles 層（lens edges 洞見）與 single-principles 層（principles 洞見）缺一不可
  → 兩層各自需要獨立的讀取操作；不得以一層替代另一層

Single-principles 來源約束
  → Single-principles 層的讀取來源嚴格限定在 cross-principles 層選出的 edges 所引用的 principles 內
  → 禁止讀取未被選出 edges 引用的 principles

指令格式義務
  → 所有洞見輸出必須採用指令形式（見 P3 edges）
  → 禁止以摘要或框架描述形式呈現洞見

無相關 edges 終止協議
  → 若 edge selection 結果為零，禁止繼續產出洞見
  → 必須向呼叫技能回報「此 Phase brief 未能選出任何相關 edges，無法產出洞見」，等待呼叫方指示
```

## Lens Routing

```
[scope-matching-principles × harness-principles]: 廣域判斷（哪些 edges 與此 phase 相關）應在 comprehensive context 可用時一次性完成——此 skill 以乾淨 context subagent 實現此不變量，替代靜態 Lens Routing manifest
[perspective-principles × harness-principles]: Phase brief 視角作為 edge selection 的過濾器——跨越視角應直接作用於選取行為，而非執行中查找
[completeness-principles × averaging-principles]: 兩個知識層均為必要；任一層缺席等同對知識層空間取平均
[intent-principles × harness-principles]: 指令形式讓 phase 的行為意圖在 harness 輸出中存活；摘要形式讓意圖在結構描述中消失
[completeness-principles × oracle-principles]: Edge selection 完整性是枚舉依賴型；感知邊界宣告為唯一合法的終止根據
```
