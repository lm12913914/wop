# Test G — ground-wop Mode B: Dynamic Phase-Preproc-WOP Routing + Cognitive-Op Dimension

**Task**: 用提供的 CRDT 材料，為「完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位」等各類不懂狀態的讀者解釋 CRDT。
**Mode**: B（無目標技能；no target skill）
**Special features**: Dynamic phase-preproc-wop routing + Phase 1 cognitive-op dimension

---

## PRE-EXECUTION: Phase-Preproc-WOP Dynamic Lens Assembly

*Before each phase, phase-preproc-wop selects phase-relevant edges from the lens. Shown per phase below.*

---

# PHASE 1 EXECUTION

## Phase-Preproc-WOP: Phase 1 Lens Selection

**Phase Brief**: Phase 1 = Oracle 維度填補。結構角色：以 elicit-wop 生成 oracle context，由 tool oracle 自答所有問題。當前任務：為 6 種異質不懂狀態的讀者解釋 CRDT；需要識別哪些維度不能被假設，哪些需要強制覆蓋。

**Ground-wop Lens Routing for Phase 1**:
- `[oracle-principles × perspective-principles]`
- `[oracle-principles × sparse-principles]`
- `[averaging-principles × intent-principles]`

**Phase-Preproc-WOP Edge Selection** (applying phase-task specificity filter):

| Edge | Phase-Task 相關性 | 選入？ |
|------|-----------------|-------|
| `[oracle-principles × perspective-principles]` | Oracle 邊界的視角依賴性 → 在識別「需要強制覆蓋」vs「可假設」的維度時，必須明確哪個視角在判斷；6種讀者類型的不懂狀態定義本身是視角依賴的 | ✓ 選入 |
| `[oracle-principles × sparse-principles]` | 防止 agent 單方面收窄 user 決策空間 → 強制維度清單不應包含不需要 user 介入的 tool oracle 項目 | ✓ 選入 |
| `[averaging-principles × intent-principles]` | 以 nominal goal「理解 CRDT」為 intent 時，6種消費者類型對應異質認知操作 → 終止條件若以 nominal goal 層級寫，會結構性地封閉策略層的「否」 | ✓ 選入（高度相關：此任務的核心挑戰） |

**Phase-Preproc-WOP Actionable Instructions for Phase 1**:

1. **來源**：`[oracle-principles × perspective-principles]`
   - 此 phase 應以顯式視角假設定義每個 oracle 項目的邊界，因為「讀者不懂的狀態」的分類（什麼是完全陌生？什麼是詞義失聯？）是視角依賴的判斷——缺乏顯式假設，不同維度的問題無法被可靠比較。

2. **來源**：`[oracle-principles × sparse-principles]`
   - 此 phase 在建立強制維度清單時，應只納入 agent 結構性感知不到的項目（user oracle），不應因「謹慎」而把可自行判斷的 tool oracle 項目也列入——每條強制維度的納入成本是真實的（增加必須覆蓋的義務），收益為零若可自行判斷。

3. **來源**：`[averaging-principles × intent-principles（策略層）]`
   - 此 phase 在 elicit-wop 完成後，必須識別 nominal goal「解釋 CRDT」是否對 6 種讀者類型均對應相同認知操作——若不同（幾乎確定是不同的），則必須分解各類型的認知操作並加入 oracle context，否則 Phase 2 的 [B-edges] 和 Phase 3 的節點填充將以 nominal goal 層級執行，結構性地無法服務各類型讀者的真實需求。

---

## Phase 1 執行

### Step 1: 強制維度清單（無目標技能 → 清單為空，elicit 完全從任務描述自行探索）

無目標技能，強制維度清單 = 空。

### Step 2: Elicit-WOP 執行

**Elicit-WOP 問題形成（含 tool oracle 自答）**：

**Q1**: 這批解釋的目標受眾是誰？他們的起點知識狀態是什麼？
**A1 (tool oracle)**: 6種異質讀者類型，各有不同的「不懂」起點——完全陌生者（從未聽說 CRDT）、詞義失聯者（見過詞彙但不知道它指什麼）、部分失整者（知道部分概念但概念間缺乏連結）、功能失因者（知道 CRDT 能做什麼但不知道為什麼能這樣）、邊界不清者（對 CRDT 的適用範圍和限制不清楚）、應用失位者（對 CRDT 有理解但不知道什麼場景應用它）。

**Q2**: 「解釋 CRDT」的成功條件對每個讀者類型是否相同？
**A2 (tool oracle)**: 否。每個讀者類型的認知缺口不同，解釋的成功條件因此不同：完全陌生者需要建立基本因果鏈；詞義失聯者需要詞語與所指概念建立連結；部分失整者需要整合破碎的概念圖；功能失因者需要補充底層機制；邊界不清者需要定位邊界與例外；應用失位者需要辨識使用場景與替代方案的取捨。

**Q3**: 材料中哪些關鍵概念是讀者最可能失聯的詞彙？
**A3 (tool oracle)**: join-semilattice（最技術性）、commutative（可能知道詞但不知道為什麼重要）、associative（類似）、idempotent（最容易詞義失聯）、merge operation（功能層詞彙，機制層含義需要解釋）、monotonically increase（方向性概念，與讀者直覺可能衝突）。

**Q4**: CRDT 的哪些性質是反直覺的，可能導致「部分失整」？
**A4 (tool oracle)**: 最反直覺的點：(1) 可以在無協調的情況下並發更新且保證收斂——直覺上覺得沒有協調就必定有衝突；(2) 合併操作的冪等性——直覺上以為重複合併會累積；(3) 狀態單調遞增但「增加」不一定對應更多數據——它是 lattice 序上的增加。

**Q5**: 「功能失因」的讀者最可能在哪裡卡住？
**A5 (tool oracle)**: 他們知道 CRDT 能做到最終一致性，但不理解為什麼三個性質（commutative, associative, idempotent）是充分條件。需要補充：這三個性質加在一起恰好消除了所有「誰先誰後」和「有沒有重複」的問題。

**Q6**: 「邊界不清」的讀者最常見的誤解是什麼？
**A6 (tool oracle)**: 誤以為 CRDT 適合所有分散式場景；不清楚 CRDT 只保證最終一致性而非強一致性；不清楚狀態增長（CRDT 的狀態只增不減）在某些場景下是代價；不清楚並非所有數據結構都能做成 CRDT。

**Q7**: 「應用失位」的讀者需要哪些類型的對比才能定位應用場景？
**A7 (tool oracle)**: 需要 CRDT vs. 傳統分散式協調（如 Paxos/Raft）的取捨對比；需要 CRDT 典型應用場景（協作編輯、分散式計數器、購物車）作為定位錨點；需要「何時不用 CRDT」的邊界案例。

**Q8**: 材料提供的三個條件定義（join-semilattice、單調遞增、join 合併），對不同讀者類型的可接近性如何？
**A8 (tool oracle)**: 對完全陌生者：完全不可接近，需要先從直覺例子建立感知；對詞義失聯者：詞可以理解但「join-semilattice」的意義需要先解包；對部分失整者：三個條件各自可以理解，但它們為什麼同時成立才足夠需要補充；對功能失因者：條件的作用（為什麼需要這三個）是缺口；對邊界不清者：條件的限制含義需要被凸顯；對應用失位者：條件可以跳過，直接對應使用場景。

**Q9**: 解釋的輸出形式和結構有任何特定要求嗎（長度、格式、是否需要例子）？
**A9 (tool oracle)**: 任務要求「解釋 CRDT 給各類不懂狀態的讀者」，沒有明確形式約束。合理假設：每種讀者類型需要一段獨立解釋；每段解釋以消除該類型不懂狀態為目標；需要具體例子（否則詞義失聯者無法建立連結）。

**Q10**: 材料本身是否完整足以解釋 CRDT？有沒有需要補充的內容？
**A10 (tool oracle)**: 材料提供了定義（三個條件）和核心性質（CAI），但缺乏：(1) 具體例子（如 G-Counter、LWW Register）；(2) 與傳統方案的對比；(3) 使用場景。這些需要靠訓練知識補充。

---

### Step 3: 認知操作維度追加（[cognitive-ops]）

**判斷觸發條件**: oracle context 識別出 6 個消費者類型，各具不同的不懂狀態。

**問題**: 各消費者類型在達成「理解 CRDT」此 nominal goal 時，需要的認知操作是否相同？

**答案**: 否——明確異質。

**[cognitive-ops] 推導表**：

| 讀者類型 | 不懂狀態描述 | 所需認知操作 | 操作類型分類 |
|---------|------------|------------|------------|
| 完全陌生者 | 從未接觸 CRDT；詞彙和概念均空白 | 建立基本因果鏈：「為什麼需要 CRDT」→「CRDT 是什麼感覺上的東西」→「CRDT 怎麼工作」 | **理解因果**（Causal Chain Building） |
| 詞義失聯者 | 見過 CRDT 詞彙但詞和所指概念未連結；聽過 commutative/idempotent 但不知道為什麼這些詞在這裡重要 | 建立詞語-概念錨點：用具體實例把抽象詞語落地；讓詞義「點燃」 | **辨識實例**（Instance Recognition）→激活詞義 |
| 部分失整者 | 各概念零散知道（分散式系統 / 一致性 / merge 操作），但概念間的結構連結缺失 | 整合破碎知識圖：補入缺失連結，讓已知概念形成有機整體 | **理解因果**（結構整合方向）|
| 功能失因者 | 知道 CRDT 能做到最終一致性，但不理解「為什麼三個性質足夠」的底層機制 | 補充機制推導：從三個性質推導出「為什麼這樣就能保證收斂」 | **理解因果**（機制推導方向）|
| 邊界不清者 | 有基本理解但不清楚 CRDT 的適用邊界、限制條件、和非適用場景 | 定位邊界：「什麼場景適合 / 不適合 CRDT」；辨識限制性假設 | **定位邊界**（Boundary Localization）|
| 應用失位者 | 理解 CRDT 概念但不知道在什麼情況下應選用它而非其他方案 | 評估取捨：CRDT vs. alternatives；應用場景模式匹配 | **評估取捨**（Trade-off Evaluation）+ **應用情境**（Contextual Application）|

**[cognitive-ops] 加入 oracle context 結論**:
```
[cognitive-ops]:
  完全陌生 → 理解因果（從動機到機制的完整鏈）
  詞義失聯 → 辨識實例（用具體例子激活詞義錨點）
  部分失整 → 理解因果（結構整合：補入缺失連結）
  功能失因 → 理解因果（機制推導：三性質→收斂保證）
  邊界不清 → 定位邊界（適用範圍 + 限制 + 非適用場景）
  應用失位 → 評估取捨 + 應用情境（場景匹配 + 取捨框架）
```

**Phase 1 output-compression**:
```
phase:1 mandatory_dims:[0] coverage:[10/10] source:tool-oracle-self-answer
cognitive-ops: heterogeneous(6 types × 4 op categories)
  causal-chain: [完全陌生, 部分失整, 功能失因]
  instance-recognition: [詞義失聯]
  boundary-localization: [邊界不清]
  trade-off+application: [應用失位]
```

---

# PHASE 2 EXECUTION

## Phase-Preproc-WOP: Phase 2 Lens Selection

**Phase Brief**: Phase 2 = 接地執行框架推導。結構角色：從 Phase 1 oracle context 推導 [B-edges]；以 coverage-wop 識別 [dynamic-invariants]（無目標技能）。當前任務：CRDT 解釋；6種讀者類型；[cognitive-ops] 已顯示異質認知操作需求。

**Ground-wop Lens Routing for Phase 2**:
- `[averaging-principles × intent-principles]`
- `[completeness-principles × intent-principles]`
- `[completeness-principles × averaging-principles]`

**Phase-Preproc-WOP Edge Selection**:

| Edge | Phase-Task 相關性 | 選入？ |
|------|-----------------|-------|
| `[averaging-principles × intent-principles]` | [B-edges] 推導必須分解 nominal goal「解釋 CRDT」為各消費者類型的認知操作義務——不能以 nominal goal 層級寫終止條件，否則結構性封閉策略層的「否」 | ✓ 選入 |
| `[completeness-principles × intent-principles]` | 完整性宣告（「所有讀者類型已覆蓋」）的充分性取決於強度顯式化——若未標示，agent 可以在不服務某些讀者的情況下宣告完成 | ✓ 選入 |
| `[completeness-principles × averaging-principles]` | Coverage-wop 識別 [dynamic-invariants] 時，閉合機制的強度決定完整性宣告上限——讀者類型枚舉屬宣告依賴型，不是結構保證型 | ✓ 選入 |

**Phase-Preproc-WOP Actionable Instructions for Phase 2**:

1. **來源**：`[averaging-principles × intent-principles（策略層）]`
   - 此 phase 在推導 [B-edges] 時，應將 [cognitive-ops] 中的每個認知操作類別轉化為獨立的執行義務，因為以「解釋 CRDT」作為統一 [B-edge] 將使 Phase 5 無法確認各類型讀者的認知需求是否被服務。

2. **來源**：`[completeness-principles × intent-principles]`
   - 此 phase 在產出 [dynamic-invariants] 時，應標示「6種讀者類型均覆蓋」屬宣告依賴型完整性（以枚舉清單為宣告集合），因為強度未顯式化時，Phase 5 的終止條件無法有效驗收是否真正服務所有讀者。

3. **來源**：`[completeness-principles × averaging-principles]`
   - 此 phase 在執行 coverage-wop 時，閉合機制是「已枚舉的 6 種讀者類型」（宣告依賴型），不得以「已無更多讀者類型」的主觀感知作為強度保證——這個限制需要在 [dynamic-invariants] 中明確標示。

---

## Phase 2 執行

### Part B: 動態 Intent + [B-edges] + [B-oracle-gaps] 推導

**動態 Intent（從 oracle context 推導）**:
解釋 CRDT，使 6 種異質不懂狀態的讀者各自達到「喔在講這個喔」的定向感——即各讀者類型的認知缺口被針對性填補：完全陌生者建立因果鏈、詞義失聯者激活詞義錨點、部分失整者整合知識圖、功能失因者理解底層機制、邊界不清者定位適用範圍、應用失位者完成場景取捨評估。

**[B-edges]（從 [cognitive-ops] + oracle context 推導）**:

```
[B-edge-1] 認知操作對應義務（來自 [cognitive-ops]）
  → 對完全陌生讀者，解釋必須建立動機→感知→機制的完整因果鏈（不得跳過動機層直接進入技術定義）

[B-edge-2] 認知操作對應義務（來自 [cognitive-ops]）
  → 對詞義失聯讀者，解釋必須為 CRDT 核心術語提供具體錨點例子（直觀映射義務）

[B-edge-3] 認知操作對應義務（來自 [cognitive-ops]）
  → 對部分失整讀者，解釋必須明確補入缺失的概念連結（不得假設「分散式一致性」和「merge 操作」的連結已在讀者腦中存在）

[B-edge-4] 認知操作對應義務（來自 [cognitive-ops]）
  → 對功能失因讀者，解釋必須推導「commutative + associative + idempotent 為什麼能保證收斂」的因果鏈（不得只陳述三個性質，要說明它們的充分性）

[B-edge-5] 認知操作對應義務（來自 [cognitive-ops]）
  → 對邊界不清讀者，解釋必須包含適用邊界宣告：CRDT 的限制條件（最終一致性而非強一致性）+ 典型不適用場景

[B-edge-6] 認知操作對應義務（來自 [cognitive-ops]）
  → 對應用失位讀者，解釋必須提供 CRDT vs. 傳統協調方案的取捨框架，以及可識別的典型應用場景

[B-edge-7] 詞義接地義務（來自 Q3）
  → 每段解釋在首次使用 join-semilattice / idempotent / monotonically 等術語時，必須立即在讀者認知操作層次接地（因果層用直覺語言、邊界層用對比語言）

[B-edge-8] 例子充分性義務（來自 Q10）
  → 材料本身缺乏具體例子；解釋必須補充至少一個具體 CRDT 實例（如分散式計數器）作為各類型讀者的共同錨點

[B-edge-9] 認知操作異質性標示義務（來自 [cognitive-ops] 結構）
  → 各讀者類型的解釋段落開頭必須明確標示服務對象與認知操作目標（「此部分為 X 類型讀者，目標：Y 操作」）
```

**[B-oracle-gaps]（此執行的感知邊界缺口）**:
```
- 「部分失整」讀者的具體知識缺口無法從外部確認——假設已知「分散式系統概念」但「CRDT 特定機制」未知
- 「邊界不清」讀者的誤解具體內容只能以訓練知識中最常見誤解推斷
- 材料中三個條件的解釋深度（學術風格）與讀者接受度的匹配程度是視角依賴判斷
```

### Part C: Coverage-WOP 識別 [dynamic-invariants]

**Coverage-WOP 輸入**: 任務（解釋 CRDT）+ 動態 intent + oracle context（6種讀者 × [cognitive-ops]）

**Coverage-WOP 維度識別**:

```
維度 1：完全陌生讀者 × 因果鏈建立
  觀察性判斷標準：讀者能否從「沒聽過 CRDT」到「能用一句話描述 CRDT 是什麼感覺的東西」

維度 2：詞義失聯讀者 × 術語錨點建立
  觀察性判斷標準：核心術語（特別是 idempotent、merge、semilattice）是否有具體錨點

維度 3：部分失整讀者 × 知識圖整合
  觀察性判斷標準：分散的概念（分散式系統、一致性問題、merge 操作）是否在解釋中形成有機連結

維度 4：功能失因讀者 × 機制推導補充
  觀察性判斷標準：CAI 三性質與收斂保證之間的因果鏈是否明確推導

維度 5：邊界不清讀者 × 適用邊界定位
  觀察性判斷標準：CRDT 的使用條件、限制、和典型非適用場景是否被明確界定

維度 6：應用失位讀者 × 場景取捨評估
  觀察性判斷標準：給定一個具體場景，讀者能否判斷「是否適合使用 CRDT」

維度 7：跨類型共用錨點（具體 CRDT 實例）
  觀察性判斷標準：解釋中是否有一個所有類型均可使用的具體例子作為概念錨點
  （此維度為 B-edge-8 的實例化）
```

**[dynamic-invariants]**（7個維度，宣告依賴型完整性——以枚舉的6種讀者類型 + 共用錨點維度為宣告集合）:

```
[DI-1] 完全陌生者因果鏈
[DI-2] 詞義失聯者術語錨點
[DI-3] 部分失整者知識圖整合
[DI-4] 功能失因者機制推導
[DI-5] 邊界不清者邊界定位
[DI-6] 應用失位者場景取捨
[DI-7] 跨類型具體實例錨點（共用）
```

**Phase 2 output-compression**:
```
phase:2 skill:[none] A_invariants:[N/A] A_commit_edges:[N/A] A_arch_type:[N/A] A_iter_state:[N/A]
B_edges:[9條] dynamic_invariants:[7維度，宣告依賴型] dynamic_supplement_dims:[N/A] merged_framework:true
cognitive-ops已流入B_edges: [B-edge-1~6 直接對應6種認知操作] [B-edge-7~9 跨類型義務]
```

---

# PHASE 3 EXECUTION

## Phase-Preproc-WOP: Phase 3 Lens Selection

**Phase Brief**: Phase 3 = Exec Graph 生成。結構角色：3a 確定圖拓樸，3b 以 think-wop 填充節點。當前任務：CRDT 解釋；無目標技能；7個 [dynamic-invariants] 各自獨立（各讀者類型解釋段不相互依賴），選擇 OP 或 SC？需要評估維度間依賴。

**Ground-wop Lens Routing for Phase 3**:
- `[averaging-principles × intent-principles]`
- `[invariance-principles × averaging-principles]`

**Phase-Preproc-WOP Edge Selection**:

| Edge | Phase-Task 相關性 | 選入？ |
|------|-----------------|-------|
| `[averaging-principles × intent-principles]` | 節點填充時 nominal goal「解釋 CRDT」不得驅動各節點——每個節點必須以該讀者類型的認知操作作為真正的終止條件，而非以「已提供解釋文字」作為終止 | ✓ 選入 |
| `[invariance-principles × averaging-principles]` | 各節點的輸出屬性（如「完全陌生讀者的因果鏈已建立」）需在所有有效執行路徑下成立——不能是「在恰好選用某個例子時成立」的路徑依賴屬性 | ✓ 選入 |

**Phase-Preproc-WOP Actionable Instructions for Phase 3**:

1. **來源**：`[averaging-principles × intent-principles（策略層）]`
   - 3b 填充各節點時，think-wop 的問題應以「此讀者類型的認知操作目標是否達成？」作為節點終止條件，而非「解釋文字是否足夠長/完整」——缺前者，節點可以在認知缺口未填補的情況下形式完成。

2. **來源**：`[invariance-principles × averaging-principles]`
   - 各節點的輸出屬性（以每個認知操作維度定義）應是路徑獨立的——無論用哪個具體例子、哪種表述方式，屬性（「讀者類型 X 的認知缺口 Y 已被服務」）應在所有有效執行路徑下成立；否則 Phase 5 的執行會在某些路徑下滿足屬性，另一些路徑下不滿足。

**[cognitive-ops] 如何影響 Phase 3 節點填充問題**：

| DI 節點 | 如果不考慮 [cognitive-ops] 的問題 | 考慮 [cognitive-ops] 後的問題 |
|--------|--------------------------------|---------------------------|
| DI-1（完全陌生）| 「如何介紹 CRDT？」 | 「如何建立從動機（為何需要 CRDT）到感知（CRDT 是什麼感覺的東西）到機制（merge 如何工作）的完整因果鏈？」 |
| DI-2（詞義失聯）| 「如何解釋 CRDT 術語？」 | 「如何為 idempotent、join-semilattice、monotonic 提供具體實例錨點，使詞語的含義在語境中點燃？」 |
| DI-3（部分失整）| 「如何整合分散的 CRDT 知識？」 | 「如何在已知概念（分散式系統、一致性問題）之間補入缺失連結，形成有機整體？」 |
| DI-4（功能失因）| 「如何解釋 CAI 三性質？」 | 「如何推導『commutative + associative + idempotent 是最終一致性的充分條件』的因果鏈？」 |
| DI-5（邊界不清）| 「CRDT 的限制是什麼？」 | 「如何定位 CRDT 的適用邊界，使讀者能清晰區分適用與不適用場景？」 |
| DI-6（應用失位）| 「CRDT 用在哪裡？」 | 「如何建立 CRDT vs. 傳統協調的取捨框架，讓讀者能自主場景判斷？」 |
| DI-7（共用錨點）| 「提供一個例子」 | 「提供哪個具體 CRDT 實例能同時服務 6 種認知操作（因果鏈錨點 / 術語接地 / 機制推導 / 邊界例證）？」 |

---

## Phase 3a: 圖拓樸確定

**無目標技能** → 從 [dynamic-invariants] 推導拓樸。

維度間依賴分析：
- DI-1 到 DI-6 是讀者類型特定的，各自獨立（為完全陌生者建立因果鏈不需要先完成為詞義失聯者建立錨點）
- DI-7（共用錨點）被所有其他 DI 使用，但可以在各 DI 中直接引用，不需要先獨立執行
- 結論：維度彼此獨立 → **OP（Output Property）拓樸**，7個並行節點

**圖拓樸**:
```
[exec-graph]
  topology: OP
  nodes: 7 (DI-1 to DI-7, parallel)
  back_edge: N
  exit_cond: 7個維度均已產出服務對應讀者類型認知操作的解釋段
  dynamic-invariants-strength: 宣告依賴型（以6種讀者類型枚舉 + 共用錨點為宣告集合）
```

## Phase 3b: 節點填充（think-wop 驅動）

**對每個節點，以 think-wop 問：「在此節點，以 [oracle context + cognitive-ops] 為情境，需要哪些輸出不變量確保此節點目標達成？」**

---

### 節點 DI-7: 跨類型具體實例錨點（先行，其他節點引用）

**think-wop 問題**: 「哪個具體 CRDT 實例能同時服務所有 6 種認知操作，且在材料給出的三個條件框架下可具體說明？」

**子空間分析**:
- 候選實例：G-Counter（只增計數器）、LWW-Register（Last-Write-Wins 寄存器）、OR-Set（Observed-Remove Set）
- 選擇標準：(1) 直覺簡單（完全陌生者可接近）；(2) 術語可接地（idempotent 的具體例子）；(3) 機制透明（CAI 三性質可以具體演示）；(4) 邊界可見（何時 G-Counter 不適用？）；(5) 應用場景明確

**節點 DI-7 輸出不變量**:
- 選定實例：**G-Counter（分散式計數器）**——網站訪問計數、點讚數等；在兩台機器上各自計數，最後「合併」取最大值
- 此實例在 CAI 三性質上的具體說明：
  - Commutative（交換律）：機器 A 先合併機器 B，或機器 B 先合併機器 A，結果相同
  - Associative（結合律）：(A 合併 B) 再合併 C，與 A 合併 (B 合併 C)，結果相同
  - Idempotent（冪等性）：重複合併同一個機器的狀態，結果不變
- Lattice 直覺：G-Counter 的狀態是一個向量（每台機器的計數），「更大」的意思是每個分量都更大，「合併」是取每個分量的最大值

---

### 節點 DI-1: 完全陌生者 × 因果鏈建立

**think-wop 問題**: 「完全陌生者需要的因果鏈是什麼？哪些輸出不變量確保動機→感知→機制的完整鏈被建立？」

**子空間分析**（causal chain structure）:
- L1（動機層）：為什麼分散式系統需要 CRDT？什麼問題它在解決？
- L2（感知層）：CRDT 是一種「什麼感覺」的東西？類比是什麼？
- L3（機制層）：CRDT 怎麼工作？merge 是什麼？
- 缺任一層，完全陌生者無法形成概念錨點

**節點 DI-1 填充內容（路徑獨立的輸出屬性）**:
- **L1（動機）**: 多台機器同時更新同一份數據（如兩個人同時編輯同一個文件），無法實時同步，怎麼辦？傳統方案：加鎖（一次只有一個人能編輯）。問題：慢、脆弱。CRDT 的想法：設計一種數據結構，讓每台機器可以獨立更新，之後再合併——且合併一定能成功，不會衝突。
- **L2（感知）**: CRDT 就像一種「可以被分裂、各自發展、然後總能無損合併」的數據結構。類比：投票計數——每個投票站各自統計，然後匯總；只要匯總規則是「相加」，結果不管順序如何都一樣。
- **L3（機制）**: CRDT 透過「合併操作」保證收斂：無論哪台機器先同步，最終的合併結果都是一樣的。這個保證來自合併操作的三個數學性質（後面會解釋）。

---

### 節點 DI-2: 詞義失聯者 × 術語錨點建立

**think-wop 問題**: 「見過 CRDT 相關詞彙但未建立連結的讀者，哪些術語是最需要接地的？每個術語的接地形式是什麼？」

**子空間分析**（逐一術語分析）:

**合併（merge）**: 字面義已清楚，但在 CRDT 語境中的精確含義需要接地
→ 錨點：兩份 G-Counter 狀態 `[3,2,1]` 和 `[2,4,0]` 合併 = `[3,4,1]`（每個位置取最大值）

**交換律（commutative）**: 數學詞，字面義「順序不影響結果」
→ 錨點：先合併 A 再合併 B，等同於先合併 B 再合併 A——接收更新的順序不重要

**結合律（associative）**: 類似
→ 錨點：三台機器 A、B、C，先 A、B 合併再和 C 合併，等同於先 B、C 合併再和 A 合併

**冪等性（idempotent）**: 最易失聯的詞
→ 接地：重複合併同一個更新不會累積效果——如果我把同樣的消息發給你兩次，你只算一次
→ 為什麼重要：在不可靠網絡中消息可能重複送達，冪等性確保重複不破壞一致性

**單調遞增（monotonically increase）**: 反直覺詞
→ 接地：狀態只會「變得更大」，不會「縮回去」——在 Lattice 的排序上，每次更新只往一個方向走（確保收斂有方向性）

**join-semilattice**: 最抽象，通常不需要向詞義失聯者直接解釋
→ 接地路徑：集合 + 「取合集」操作；或 G-Counter + 「取最大值」；核心直覺：有一個「誰比誰大」的比較關係，且兩個元素總有一個「最小上界」（合併結果）

**節點 DI-2 輸出不變量**: 上述術語均有具體錨點可立即在文本中使用。

---

### 節點 DI-3: 部分失整者 × 知識圖整合

**think-wop 問題**: 「部分失整者已知分散式系統概念和一致性問題，缺少什麼連結使這些知識無法整合？」

**子空間分析**（缺失連結識別）:
- 已知：「分散式系統會有數據不一致」
- 缺失連結 1：「最終一致性」和「CRDT 保證」的關係（CRDT 怎麼保證最終一致性？）
- 已知：「merge 操作存在」
- 缺失連結 2：「什麼讓 merge 能無損？」（CAI 性質的充分性角色）
- 已知：「狀態可以複製」
- 缺失連結 3：「CRDT 的狀態如何設計使 merge 可以無損」（semilattice 的結構意義）

**節點 DI-3 填充內容**:
- 連結補入框架：「你已知的 X，在 CRDT 框架下的位置是 Y，它連接到 Z 的方式是 W」
- 連結 1：最終一致性 ← CRDT 的 merge 操作：只要所有節點最終都互相合併，最終狀態一定相同（因為 merge 是確定性的且方向單調）
- 連結 2：merge 無損 ← CAI 三性質：commutative（順序無關）+ associative（分組無關）+ idempotent（重複無關）= 沒有任何「環境因素」可以破壞合併結果
- 連結 3：狀態設計 ← semilattice：不是任意數據結構都能做 CRDT；需要設計成有「上界合併」語義的結構（G-Counter 的「取最大值」就是上界合併）

---

### 節點 DI-4: 功能失因者 × 機制推導

**think-wop 問題**: 「已知 CRDT 能保證最終一致性的讀者，需要哪條推導鏈說明三個性質是充分條件？」

**子空間分析**（反向推導）:

最終一致性需要：「所有節點最終收斂到相同狀態」
拆解收斂的阻礙：
1. 如果合併結果依賴順序 → 不同節點按不同順序合併 → 不同結果 ≠ 收斂（阻礙 1）
2. 如果合併結果依賴分組 → 不同節點用不同「批次」合併 → 不同結果（阻礙 2）
3. 如果重複合併會累積 → 網絡重傳導致重複 → 不同結果（阻礙 3）

CAI 精確消除這三個阻礙：
- Commutative → 消除阻礙 1（順序不影響結果）
- Associative → 消除阻礙 2（分組不影響結果）
- Idempotent → 消除阻礙 3（重複不累積效果）

三個阻礙被消除後，不管節點按什麼順序、什麼批次、重複多少次合併，結果只有一個。

**節點 DI-4 輸出不變量**: 明確的反向推導鏈（最終一致性 → 三個阻礙 → CAI 精確對應消除）。

---

### 節點 DI-5: 邊界不清者 × 適用邊界定位

**think-wop 問題**: 「CRDT 的邊界在哪裡？哪些是使用前提條件？哪些是典型誤解？」

**子空間分析**（邊界類型分類）:

**限制條件（使用前提）**:
- CRDT 只保證最終一致性，不保證強一致性——某個時間點，不同節點看到的可能是不同狀態
- CRDT 的狀態是單調遞增的——某些操作（如刪除）需要特殊設計（Tombstone 或 OR-Set）
- 並非所有數據結構都能設計成 CRDT——需要存在有效的 join-semilattice 結構

**典型非適用場景**:
- 需要強一致性的場景（如金融交易：不能接受「暫時不一致」）
- 需要頻繁複雜查詢的場景（CRDT 優化的是合併，不是查詢）
- 更新語義本身衝突的場景（如「最後一個更新者獲勝」的語義，CRDT 有解法但需要設計）

**適用場景**:
- 協作編輯（多人同時編輯同一文件）
- 分散式計數器（頁面訪問量、點讚數）
- 購物車（多設備同步，以「取合集」為合併語義）
- 分散式快取失效標記

**節點 DI-5 輸出不變量**: 邊界三分類（限制條件 / 典型非適用 / 適用場景）均明確說明。

---

### 節點 DI-6: 應用失位者 × 場景取捨評估

**think-wop 問題**: 「已理解 CRDT 但不知道何時選用的讀者，需要什麼取捨框架使他們能自主判斷？」

**子空間分析**（取捨框架結構）:

決策樹思路：
1. 你的場景能接受最終一致性嗎？（不能 → 不用 CRDT）
2. 你的更新操作是否具備自然的合併語義？（沒有自然語義 → 需要設計，代價高）
3. 你的場景是否需要離線/弱連接情況下獨立更新？（是 → CRDT 強項）
4. 你的數據規模是否能接受 CRDT 狀態膨脹的代價？（G-Counter 的向量大小 = 節點數）

**對比框架（CRDT vs. 傳統協調）**:
| 維度 | CRDT | 傳統協調（如 Raft/Paxos） |
|------|------|------------------------|
| 一致性保證 | 最終一致性 | 強一致性 |
| 協調開銷 | 無需實時協調 | 需要共識協議 |
| 網絡分區容忍 | 高（可離線更新） | 低（分區時需停止或接受風險） |
| 適用數據語義 | 需要 join-semilattice 結構 | 通用 |
| 典型場景 | 協作工具、分散式緩存 | 銀行系統、配置管理 |

**節點 DI-6 輸出不變量**: 場景決策樹 + CRDT vs. 傳統協調取捨表格。

---

**Phase 3 output-compression**:
```
phase:3 exec_graph:[topology:OP nodes:7 back_edge:N exit_cond:7維度均服務對應認知操作]
nodes_filled:true
cognitive-ops影響Phase3問題: DI-1(因果鏈3層) DI-2(術語逐一接地) DI-3(缺失連結補入) DI-4(反向推導鏈) DI-5(邊界三分類) DI-6(決策樹+取捨表) DI-7(G-Counter錨點)
```

---

# PHASE 4 EXECUTION

## Phase-Preproc-WOP: Phase 4 Lens Selection

**Phase Brief**: Phase 4 = Coverage-WOP 補缺。結構角色：掃描 exec graph 節點，識別漏缺的輸出不變量維度，顯式處理所有 GAP/Partial。當前任務：CRDT 解釋 7節點 OP 圖。

**Ground-wop Lens Routing for Phase 4**:
- `[completeness-principles × intent-principles]`
- `[validation-principles × intent-principles]`

**Phase-Preproc-WOP Edge Selection**:

| Edge | Phase-Task 相關性 | 選入？ |
|------|-----------------|-------|
| `[completeness-principles × intent-principles]` | exec graph 完整性宣告（7維度均服務）的充分性取決於強度標示——確保終止條件不能在有讀者類型未服務時被宣告達成 | ✓ 選入 |
| `[validation-principles × intent-principles]` | Coverage-wop 的完整性終止條件需要雙向驗收：正向（識別出的 GAP 已補充）+ 反向（識別方向不遺漏任何正交維度） | ✓ 選入 |

**Phase-Preproc-WOP Actionable Instructions for Phase 4**:

1. **來源**：`[completeness-principles × intent-principles]`
   - 此 phase 在宣告「所有維度已覆蓋」時，應同時標示這是宣告依賴型完整性（以 7 個 [dynamic-invariant] 維度為宣告集合），因為宣告集合本身可能遺漏正交維度——coverage-wop 的掃描是在宣告集合內的完整，不超出。

2. **來源**：`[validation-principles × intent-principles]`
   - 此 phase 的 coverage-wop 掃描必須同時執行反向驗收：「若刪除某個維度，解釋會在哪個讀者類型上出現可觀察缺口？」——此反向測試確保每個維度不是冗餘填充，而是真實服務某個認知操作。

---

## Phase 4 執行

**Coverage-WOP 掃描 exec graph（7節點 × 接地執行框架）**:

**掃描方向 1：讀者類型覆蓋完整性**
- 完全陌生 → DI-1 ✓
- 詞義失聯 → DI-2 ✓
- 部分失整 → DI-3 ✓
- 功能失因 → DI-4 ✓
- 邊界不清 → DI-5 ✓
- 應用失位 → DI-6 ✓
- 跨類型錨點 → DI-7 ✓

**掃描方向 2：[cognitive-ops] 服務完整性**
- 理解因果（完全陌生、部分失整、功能失因）→ DI-1, DI-3, DI-4 ✓
- 辨識實例（詞義失聯）→ DI-2 ✓
- 定位邊界（邊界不清）→ DI-5 ✓
- 評估取捨 + 應用情境（應用失位）→ DI-6 ✓

**掃描方向 3：[B-edges] 服務完整性**
- B-edge-1 到 B-edge-6（各讀者類型認知操作義務）→ 均在對應 DI 節點中有服務 ✓
- B-edge-7（術語接地義務）→ DI-2 主要服務；DI-1, DI-3 等也有術語接地 ✓
- B-edge-8（具體例子義務）→ DI-7 (G-Counter) ✓
- B-edge-9（段落標示義務）→ Phase 5 輸出時執行（在執行層，非節點填充層）- GAP: 需要在 Phase 5 確保段落開頭標示

**識別出的 GAP/Partial**:

| # | 類型 | 描述 | 處理方式 |
|---|------|------|---------|
| G1 | Partial | B-edge-9（段落標示義務）未在節點填充中實例化為具體輸出格式 | 補入：Phase 5 輸出時每段開頭格式：「**[讀者類型：X \| 認知操作：Y]**」 |
| G2 | Partial | DI-2 和 DI-7 的關係未在節點中明確——G-Counter 是否已足夠服務詞義失聯者的所有關鍵術語 | 補充：DI-7 (G-Counter) 提供的接地覆蓋 idempotent / commutative / associative；DI-2 補充 monotonic / semilattice 的接地（合理，非重複）|
| G3 | GAP | 缺少「讀者轉換路徑」——如果某讀者先看了完全陌生版本，他是否能自行決定接下來看哪個版本？ | 補入 DI-8（補充節點）：解釋入口導引，讓讀者識別自己的不懂類型並找到對應段落 |

**GAP 處理結果**:
- G1 → Phase 5 輸出格式義務（在 Phase 5 edges 中加入）
- G2 → 確認 DI-2 和 DI-7 分工合理，非 GAP，標記「不可能格子：DI-2/DI-7 分工互補，不重複」
- G3 → 追加 DI-8（入口導引節點）

**Phase 4 output-compression**:
```
phase:4 gaps_found:3 gaps_resolved:3 exec_graph:[final_8_nodes]
DI-8新增：入口導引節點（幫助讀者識別自己的不懂類型）
```

---

# PHASE 5 EXECUTION

## Phase-Preproc-WOP: Phase 5 Lens Selection

**Phase Brief**: Phase 5 = 接地執行。結構角色：按 exec graph（8節點 OP）執行，遵守 oracle 義務和 edges 約束。當前任務：產出 CRDT 解釋，服務 6 種異質讀者。

**Ground-wop Lens Routing for Phase 5**:
- `[intent-principles × harness-principles]`
- `[oracle-principles × architecture-principles]`
- `[rework-principles × intent-principles]`

**Phase-Preproc-WOP Edge Selection**:

| Edge | Phase-Task 相關性 | 選入？ |
|------|-----------------|-------|
| `[intent-principles × harness-principles]` | Phase 5 輸出不能是 6 段解釋的「串接」，而是服務 6 種認知操作的統一解釋框架——缺乏統一框架的串接在表面上覆蓋所有類型，但不在類型之間建立結構連結（讀者難以導航） | ✓ 選入 |
| `[oracle-principles × architecture-principles]` | oracle_decl 中的感知邊界宣告（讀者的具體知識狀態無法確認）必須在輸出中反映（不過度聲稱「此解釋一定讓X類讀者完全理解」）| ✓ 選入 |
| `[rework-principles × intent-principles]` | Phase 5 的完整性終止條件是「各讀者類型認知缺口已被服務」而非「文字已產出」——若產出後發現某節點的認知操作服務不足，需要 rework 而非接受 | ✓ 選入 |

**Phase-Preproc-WOP Actionable Instructions for Phase 5**:

1. **來源**：`[intent-principles × harness-principles]`
   - 此 phase 輸出時，應在整體框架層建立「讀者導航結構」，讓各讀者類型的解釋段在結構上有統一入口（DI-8），而非 6 段孤立的串接——缺乏統一框架，讀者無法從整體理解哪一段是給自己的。

2. **來源**：`[oracle-principles × architecture-principles]`
   - 此 phase 不應宣告「以下解釋讓 X 類讀者完全理解 CRDT」——oracle_decl 中已標示讀者知識狀態是感知邊界缺口；輸出應以服務認知操作為目標，而非以讀者理解的保證為宣告。

3. **來源**：`[rework-principles × intent-principles]`
   - 此 phase 的終止條件是「各讀者類型的認知操作目標已被服務到足夠程度」，不是「所有段落已產出文字」——若某段落完成後評估發現認知操作目標未達，應 rework 該段落，而非繼續推進。

---

## Phase 5 接地執行：CRDT 解釋輸出

*以動態推導不變量執行（宣告依賴型強度：以枚舉的6種讀者類型 + 共用錨點 + 入口導引為宣告集合）*

---

## CRDT 解釋：面向六種「不懂」狀態的讀者

---

### **[DI-8：入口導引 | 認知操作：自我定位]**

你可能在不同的位置「卡住」對 CRDT 的理解。請找到最像你的狀態，直接跳到對應段落：

| 你的狀態 | 跳到 |
|---------|------|
| 從來沒聽說過 CRDT，或者聽說過但根本不知道它是什麼 | → 段落 A（完全陌生） |
| 聽過 CRDT，也看過定義，但覺得這些詞（像 commutative、idempotent）飄在空中，說不出它們是什麼意思 | → 段落 B（詞義失聯） |
| 知道分散式系統的一致性問題，也知道 CRDT 有 merge 操作，但這些知識之間感覺沒有連起來 | → 段落 C（部分失整） |
| 知道 CRDT 可以做到最終一致性，但不明白「為什麼 commutative + associative + idempotent 就夠了」 | → 段落 D（功能失因） |
| 有基本理解，但不清楚 CRDT 用在什麼場景合適、什麼場景不適合 | → 段落 E（邊界不清） |
| 理解 CRDT，但不知道什麼時候應該選擇它而不是其他方案 | → 段落 F（應用失位） |

---

### **[DI-7：共用錨點：G-Counter | 認知操作：提供跨類型具體實例]**

> 在閱讀各段落前，先熟悉這個例子——它會在多個段落中被用到：

**G-Counter（分散式計數器）**：假設你有一個網站，架設在三台伺服器上，每台伺服器獨立記錄訪問量。每台伺服器維護一個向量，比如 `[3, 2, 1]` 表示「本機累計 3 次、B 機累計 2 次、C 機累計 1 次」。

當兩台伺服器要同步時，它們「合併」的方式是：每個位置取最大值。
例如：`[3, 2, 1]` 和 `[2, 4, 0]` 合併 → `[3, 4, 1]`。

這個例子會出現在段落 A 到 D 中。

---

### **段落 A：完全陌生者**

**[讀者類型：完全陌生 | 認知操作：理解因果（動機→感知→機制）]**

**為什麼需要 CRDT？（動機層）**

想像你在用 Google Docs 和一個朋友同時編輯一份文件，但你的網絡突然斷線了。斷線期間，你繼續編輯；朋友也繼續編輯。網絡恢復後，怎麼讓兩份修改「合體」？

傳統方案：加鎖——你在編輯時，朋友必須等待。這很安全，但很慢，而且一旦你的連線掛掉，整個系統就卡住了。

CRDT 的想法是：設計一種特殊的數據結構，讓每個人可以自由更新自己的版本，之後再合併——而且**這個合併一定能成功，不管誰先誰後，不管重複了幾次**。

**CRDT 是什麼感覺的東西？（感知層）**

CRDT 是一種「可以自由分裂、各自演化、然後總能無損合體」的數據結構。

用 G-Counter 舉例：三台伺服器各自統計訪問量，互不干擾。每隔一段時間同步一次，同步的方式是「每個位置取最大值」。不管哪台先同步，最終合體的結果都一樣。這就是 CRDT 的感覺。

**CRDT 怎麼工作？（機制層）**

CRDT 的合併操作有三個保證：
1. 順序不影響結果（A 先合 B，還是 B 先合 A，結果相同）
2. 分組不影響結果（先合 A+B 再合 C，等同於先合 B+C 再合 A）
3. 重複合併不累積（把同樣的更新合併兩次，結果不變）

有了這三個保證，不管網絡怎麼延遲、消息怎麼重傳，最終所有節點的狀態一定收斂到相同值。

---

### **段落 B：詞義失聯者**

**[讀者類型：詞義失聯 | 認知操作：辨識實例（術語錨點建立）]**

你可能看過 CRDT 的定義，裡面有一堆詞感覺在飄。讓我們把每個詞「釘」到具體的東西上。

**Merge（合併）**：
字面義你知道，但在 CRDT 裡它很具體：兩份 G-Counter 狀態 `[3,2,1]` 和 `[2,4,0]` 合併 → `[3,4,1]`（每個位置取最大值）。合併就是這個操作——有一個具體的計算規則，不是模糊的「融合」。

**Commutative（交換律）**：
「順序不影響結果」。在 G-Counter 裡：伺服器 A 先同步 B 再同步 C，和先同步 C 再同步 B，最終狀態一樣。這讓 CRDT 不需要協調「誰先更新」的順序。

**Associative（結合律）**：
「分組不影響結果」。先把 A 和 B 的狀態合在一起，再和 C 合，等同於直接把三台狀態一起合。這讓 CRDT 不需要強制「所有人一起同步」。

**Idempotent（冪等性）**：
「重複操作不累積效果」。如果我把 `[2,4,0]` 同步給你兩次，你的狀態是 `[3,4,1]` 而不是 `[3,6,1]`（因為 max(4,4)=4，不是 4+4=8）。這讓 CRDT 在網絡不可靠時也能工作——消息重傳不會破壞一致性。

**Monotonically increase（單調遞增）**：
狀態只往「更大」的方向走，永不倒退。在 G-Counter 裡，每個位置的計數只增加不減少。這保證合併有方向性——系統總是在往「最終一致」的方向前進。

**Join-semilattice（join 半格）**：
這個詞是說：存在一種「誰比誰大」的比較關係，且任意兩個狀態都有一個「最小上界」（就是合併結果）。G-Counter 的「取最大值」操作就是一個 join；`max([3,2,1], [2,4,0]) = [3,4,1]` 就是這兩個狀態的「最小上界」。

---

### **段落 C：部分失整者**

**[讀者類型：部分失整 | 認知操作：理解因果（知識圖整合：補入缺失連結）]**

你可能已經知道：分散式系統有一致性問題、可以用 merge 操作同步狀態、CRDT 是某種特殊的數據結構。但這些知識塊之間缺少連結。讓我補入三條連結：

**連結 1：「最終一致性」← 如何由 CRDT 實現？**

你知道最終一致性意思是：「所有節點最終會同步到相同狀態」。但為什麼 CRDT 能保證這一點？

關鍵在於 CRDT 的 merge 操作是**確定性的且方向單調的**：
- 確定性：相同的輸入總是產生相同的輸出（不依賴隨機或外部狀態）
- 方向單調：每次 merge 後，狀態只朝「更大」的方向移動，永不倒退

這兩個性質合在一起意味著：只要每個節點最終都把所有其他節點的更新合併進來，結果一定相同。

**連結 2：「merge 無損」← 為什麼 CAI 三性質就足夠？**

你可能知道 commutative / associative / idempotent 三個性質，但不清楚為什麼有這三個就夠了。

還原問題：在分散式系統中，merge 可能遇到什麼麻煩？
- 麻煩 1：節點收到更新的順序不同 → 結果不同（順序依賴）
- 麻煩 2：節點以不同的「批次」合併更新 → 結果不同（分組依賴）
- 麻煩 3：網絡重傳導致同一更新被合併多次 → 結果不同（重複依賴）

CAI 精確消除這三個麻煩：commutative 解決順序、associative 解決分組、idempotent 解決重複。三個麻煩全消，merge 就不可能失敗。

**連結 3：「狀態設計」← 為什麼不是任意數據結構都能做 CRDT？**

不是任何數據結構加上「取最大值」就能成為 CRDT。數據結構需要被設計成有合法 join-semilattice 結構——即需要能定義一個「上界合併」操作，使得合併後的結果確實比合併前的每個輸入都「更大」（在定義的偏序下）。

G-Counter 可以：「取每個位置的最大值」是合法的 join 操作（結果的每個位置 ≥ 兩個輸入的對應位置）。普通的帶符號整數無法直接做成 CRDT（因為減法操作無法簡單地定義為單調遞增的 join）。

---

### **段落 D：功能失因者**

**[讀者類型：功能失因 | 認知操作：理解因果（機制推導：CAI→收斂充分性）]**

你知道：CRDT 能保證最終一致性。你不明白：為什麼 commutative + associative + idempotent 這三個性質就能保證這件事？

讓我們反過來問：**最終一致性需要什麼條件，然後看 CAI 是否精確滿足它。**

**反向推導**：

最終一致性的目標是：「所有節點最終收斂到相同狀態」。

這個目標要失敗，需要以下任意一個情況：
1. **合併結果依賴消息接收順序**——節點 A 先收到 B 的更新再收到 C 的，和先收到 C 的再收到 B 的，得到不同結果。
2. **合併結果依賴合併的「批次分組」**——(A 合併 B) 再和 C 合，與 A 合 (B 合 C)，得到不同結果。
3. **重複接收同一更新會改變結果**——網絡重傳讓同一個消息被合併了兩次，累積了多餘效果。

現在看 CAI 如何精確阻止這三種失敗：
- **Commutative（交換律）**→ 阻止失敗 1：任意兩個更新的合併，順序不影響結果
- **Associative（結合律）**→ 阻止失敗 2：任意分組合併，結果不變
- **Idempotent（冪等律）**→ 阻止失敗 3：重複合併同一狀態，效果不累積

三個失敗路徑全被堵死。因此，在 CAI 保證下，無論消息以任何順序、任何批次到達，無論是否重複——最終的合併結果唯一確定。這就是為什麼 CAI 是最終一致性的充分條件。

**用 G-Counter 具體驗證**：
- 三台伺服器 A、B、C 各自計數 `[5,0,0]`、`[0,3,0]`、`[0,0,7]`
- 無論按什麼順序合併（commutative ✓）、什麼批次合併（associative ✓）、是否重複合（idempotent ✓）
- 最終結果永遠是 `[5,3,7]`

---

### **段落 E：邊界不清者**

**[讀者類型：邊界不清 | 認知操作：定位邊界（限制 + 典型非適用 + 適用）]**

你對 CRDT 有基本理解，但不確定它「用在哪裡合適、不用在哪裡」。以下三分類：

**使用前提條件（不滿足 → 重新考慮）**：

1. **你的場景能接受最終一致性嗎？**
   CRDT 只保證「最終」所有節點收斂——在某個時間點，不同節點看到的可能是不同值。如果你的場景需要「任何時刻所有人看到完全相同的狀態」（強一致性），CRDT 不滿足。

2. **你的數據語義允許「只增不減」嗎？**
   CRDT 狀態是單調遞增的——這對計數器是自然的，但對「刪除」操作需要特殊設計（用 Tombstone 標記或 OR-Set），有額外複雜度。

3. **你的更新操作能被設計成 join-semilattice 嗎？**
   不是所有數據語義都能設計成 CRDT。如果你的合併語義本質上需要「時間戳裁決」或「版本比較」，需要仔細設計（LWW 是一種常見的設計，但有局限）。

**典型不適用場景**：
- **金融交易**：「帳戶餘額」需要強一致性，最終一致性會導致超額消費
- **唯一資源分配**：如訂票、庫存預扣——不允許「兩台伺服器同時把最後一張票賣出去」
- **複雜查詢主導的場景**：CRDT 優化的是合併效率，不是查詢效率；若大量複雜查詢，可能有更好的設計

**典型適用場景**：
- **協作編輯**（Google Docs、Figma 等）：多人同時編輯，網絡分區時也能繼續工作
- **分散式計數器**（頁面訪問量、點讚數）：只需要最終準確，不需要實時一致
- **購物車**（多設備同步）：加入購物車的操作用「取合集」語義，允許最終一致
- **分散式快取失效標記**：標記某個 key 已失效，多節點最終一致即可

---

### **段落 F：應用失位者**

**[讀者類型：應用失位 | 認知操作：評估取捨 + 應用情境（場景決策框架）]**

你理解 CRDT，但不確定什麼時候應該選它。以下提供決策框架：

**場景自診斷（決策樹）**：

```
你的場景是否能接受最終一致性？
├─ 否 → 不用 CRDT（考慮 Paxos/Raft 等強一致性協調）
└─ 是 ↓
   你的場景是否需要節點在離線/網絡分區時繼續獨立更新？
   ├─ 否 → CRDT 可選，但傳統主從複製可能更簡單
   └─ 是 ↓
      你的更新語義是否有自然的 join-semilattice 結構？
      （合集/最大值/最後寫入等）
      ├─ 否 → 設計代價較高，評估是否值得
      └─ 是 → CRDT 是強選擇
```

**CRDT vs. 傳統協調方案取捨表**：

| 維度 | CRDT | Paxos / Raft（強一致性協調） |
|------|------|-----------------------------|
| 一致性保證 | 最終一致性 | 強一致性 |
| 實時協調需求 | 不需要（異步合併） | 需要（共識過程） |
| 網絡分區時可用性 | 繼續可用（每個節點獨立更新） | 可能停止（需要 quorum） |
| 適用數據語義 | 需要設計 join-semilattice | 通用 |
| 狀態空間膨脹 | 有（向量時鐘、Tombstone 等） | 通常沒有 |
| 典型場景 | 協作編輯、分散式緩存、計數器 | 分散式資料庫、配置管理、金融系統 |

**一句話選擇準則**：
如果你的系統優先可用性和分區容忍性、能接受最終一致性、且更新語義有自然合併語義——CRDT 是優雅的選擇。如果你需要強一致性，或不確定合併語義怎麼設計——先考慮傳統協調方案。

---

## 終止條件驗收（宣告依賴型）

| 維度 | 服務對象 | 認知操作達成？ |
|------|---------|-------------|
| DI-1 因果鏈 | 完全陌生者 | ✓ 動機→感知→機制三層完整 |
| DI-2 術語錨點 | 詞義失聯者 | ✓ 6個術語均有具體接地例子 |
| DI-3 知識圖整合 | 部分失整者 | ✓ 三條缺失連結明確補入 |
| DI-4 機制推導 | 功能失因者 | ✓ 反向推導鏈：三失敗路徑←CAI消除 |
| DI-5 邊界定位 | 邊界不清者 | ✓ 三分類（前提/非適用/適用）明確 |
| DI-6 場景取捨 | 應用失位者 | ✓ 決策樹+取捨表格 |
| DI-7 共用錨點 | 跨類型 | ✓ G-Counter 具體說明所有性質 |
| DI-8 入口導引 | 讀者自我定位 | ✓ 導航表格明確 |

**宣告依賴型完整性強度標示**：以上 8 維度覆蓋是宣告依賴型（以枚舉的 6 種讀者類型 + 共用錨點 + 入口導引為宣告集合）；若存在未被識別的讀者類型或認知操作類型，此覆蓋不超出宣告集合的完整性範圍。

---

## EXECUTION LOG SUMMARY

### [cognitive-ops] 推導表（Phase 1 產出，影響所有後續階段）

| 讀者類型 | 認知操作類型 | 影響的下游元素 |
|---------|------------|-------------|
| 完全陌生 | 理解因果（動機→感知→機制） | [B-edge-1], DI-1, Phase 3 問題形式 |
| 詞義失聯 | 辨識實例（術語錨點激活） | [B-edge-2], DI-2, Phase 3 問題形式 |
| 部分失整 | 理解因果（結構整合） | [B-edge-3], DI-3, Phase 3 問題形式 |
| 功能失因 | 理解因果（機制推導） | [B-edge-4], DI-4, Phase 3 問題形式 |
| 邊界不清 | 定位邊界 | [B-edge-5], DI-5, Phase 3 問題形式 |
| 應用失位 | 評估取捨 + 應用情境 | [B-edge-6], DI-6, Phase 3 問題形式 |

### Phase-Preproc 每 Phase 選中的 Edges

| Phase | 選中 Edges | 選入理由摘要 |
|-------|-----------|------------|
| Phase 1 | oracle×perspective, oracle×sparse, averaging×intent(策略層) | 識別強制維度、防止 tool oracle 污染強制清單、發現異質認知操作需求 |
| Phase 2 | averaging×intent, completeness×intent, completeness×averaging | [B-edges] 需分解至認知操作粒度、完整性宣告需強度標示、閉合機制強度上限 |
| Phase 3 | averaging×intent, invariance×averaging | 節點終止條件必須是認知操作達成而非文字產出、輸出屬性需路徑獨立 |
| Phase 4 | completeness×intent, validation×intent | 終止條件充分性驗收、coverage 掃描雙向驗收 |
| Phase 5 | intent×harness, oracle×architecture, rework×intent | 統一框架非串接、oracle 邊界不過度宣告、終止條件是認知操作達成 |

### [cognitive-ops] 如何影響 Phase 3 節點填充問題

Phase 3b 的 think-wop 問題因 [cognitive-ops] 從「如何解釋 CRDT」轉化為各類型專屬問題：
- 完全陌生 → 「如何建立動機→感知→機制的完整因果鏈？」
- 詞義失聯 → 「如何為每個術語提供具體錨點使詞義點燃？」
- 部分失整 → 「如何補入缺失概念連結形成有機整體？」
- 功能失因 → 「如何推導 CAI 是最終一致性充分條件的因果鏈？」
- 邊界不清 → 「如何三分類定位適用/不適用/前提條件邊界？」
- 應用失位 → 「如何建立決策樹和取捨框架讓讀者自主判斷？」

*若無 [cognitive-ops]，上述問題將全部退化為「如何解釋 CRDT」——即在 nominal goal 層級取平均，無法服務各類型讀者的真實認知需求。*
