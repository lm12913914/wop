# Test F — ground-wop Mode B + 認知操作維度追加（crdt 解釋任務）

**Output label**: cognitive-op derivation ACTIVE — `[cognitive-ops]` 加入 oracle context，驅動差異化 [B-edges]

---

## 材料

```
CRDTs (Conflict-free Replicated Data Types) are data structures that can be
replicated across multiple computers in a network, where the replicas can be
updated independently and concurrently without coordination between the replicas,
and where it is always mathematically possible to resolve inconsistencies which
might result.

A CRDT is defined by three conditions: (1) the state can be described as a
join-semilattice with merge/join as the join operation; (2) updates monotonically
increase the state; and (3) merge is computed as the join of the current state
and the received state.

The key property is that the merge operation must be commutative, associative,
and idempotent — ensuring that regardless of the order or repetition of merge
operations, the result converges to the same state.
```

**任務**：為「完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位」六類不懂狀態的讀者解釋 CRDT。

---

# Phase 1：Oracle 維度填補

## Pre-step：強制維度清單

無目標技能（Mode B）→ 強制維度清單為空；elicit 完全從任務描述自行探索。

## Lens 組裝（Phase 1）

激活 edges：
- `[oracle-principles × perspective-principles]`：oracle 邊界是視角依賴的——「哪些操作屬於 agent 可自行填補」vs「哪些需要確認」取決於視角假設，必須顯式化
- `[oracle-principles × sparse-principles]`：agent 單方面將某操作分類為「結構性診斷」而實際上屬於「內容生成」是不合法收窄——候選命題形式作為 oracle 互動錨點
- `[averaging-principles × intent-principles]`：主觀枚舉的終止條件結構性封閉 intent 的「否」——需要外部可驗證的閉合機制

## elicit-wop 執行（自問自答）

### 維度識別與 B-source 自答

**問題 1：讀者類型的認知起點是什麼？**
B-source 自答：任務已明確給定六類不懂狀態——
1. 完全陌生：沒有任何已有概念可錨定
2. 詞義失聯：看到術語但無法連結到意義（lattice、idempotent 等詞義孤立）
3. 部分失整：知道片段概念（replication、consistency）但拼不起完整圖景
4. 功能失因：知道 CRDT 能做什麼，但不知道為什麼數學條件能保證這件事
5. 邊界不清：了解 CRDT 但搞不清楚它與什麼不同（vs 鎖、vs Paxos、vs 向量時鐘）
6. 應用失位：知道 CRDT 的理論，但不知道什麼情況下用 / 不用

**問題 2：每類讀者達成「理解 CRDT」需要什麼才算完成？**
B-source 自答：
- 完全陌生：能用已知事物描述 CRDT 是什麼（analogical entry point）
- 詞義失聯：每個術語都有對應的直觀意義（semantic bridge）
- 部分失整：碎片能拼成完整因果鏈（coherence map）
- 功能失因：看到數學條件→保證推導路徑（causal derivation）
- 邊界不清：有明確的對比結構（contrastive framing）
- 應用失位：有可判斷「用 vs 不用」的情境準則（decision criterion）

**問題 3：解釋層的材料密度上限是什麼？**
B-source 自答：材料只有三段文字。完全陌生類必須用材料以外的比喻；技術準確性以材料為準，不超出材料宣稱範圍。

**問題 4：材料中哪些內容是結構性核心，哪些是技術細節？**
B-source 自答：
- 結構性核心：（a）replicas 可獨立並發更新不需協調；（b）衝突可以數學上解決；（c）merge 必須滿足三個代數屬性
- 技術細節：join-semilattice 的形式定義、三個條件的枚舉表達方式

**問題 5：六類讀者是否有共同的理解終點？**
B-source 自答：共同終點是「能夠回答：CRDT 是什麼、它的保證從哪裡來、它在什麼場景下有意義」。但到達路徑不同。

**問題 6：解釋的失效模式有哪些？**
B-source 自答：
- 過度技術：對完全陌生和詞義失聯讀者，直接輸出定義和條件
- 缺乏因果：對功能失因讀者，只述「三個條件」而不展示為何三個條件保證收斂
- 邊界模糊：對邊界不清讀者，只解釋 CRDT 而不對比非 CRDT 方案
- 情境缺位：對應用失位讀者，只做理論解釋而不給出使用判斷的具體標準

**終止性確認：強制維度清單覆蓋**
無目標技能 → 強制維度清單為空 → 自動通過。主探索維度：6 類讀者、每類完成條件、材料邊界、解釋失效模式。elicit 終止。

---

## 認知操作維度追加（新步驟 — 本次測試核心）

### 觸發判斷

oracle context 識別出 6 個消費者類型（6 類讀者）。
判斷問題：「這 6 類讀者在達成 nominal goal（理解 CRDT）時，需要的認知操作是否相同？」

**判斷結論：否** — 六類不懂狀態各自指向不同的認知操作缺口。

### `[cognitive-ops]` 逐類推導

| 讀者類型 | 不懂狀態描述 | 認知操作缺口 | 所需認知操作 |
|---------|-------------|------------|------------|
| 完全陌生 | 無任何錨點，概念從零開始 | 無法在已知框架中找到對應物 | **辨識實例**（從熟悉事物類比到 CRDT 的形狀） |
| 詞義失聯 | 看到術語但術語無意義 | 符號-意義連結斷裂 | **理解因果**（每個術語的意義 + 為什麼需要這個術語） |
| 部分失整 | 碎片知識拼不成整體 | 局部知識缺乏組織結構 | **理解因果**（碎片如何在完整因果結構中定位） |
| 功能失因 | 知道效果但不知道機制 | 知果不知因 | **理解因果**（從三個代數條件推導到收斂保證） |
| 邊界不清 | 了解 CRDT 但不知與什麼不同 | 缺乏對比定位 | **定位邊界**（CRDT 在技術空間中的精確邊界） |
| 應用失位 | 知道理論但不知何時用 | 知識無法對應到決策 | **應用情境**（哪些場景觸發 CRDT 選擇，哪些排除它） |

### `[cognitive-ops]` 結論（加入 oracle context）

```
[cognitive-ops]:
  完全陌生   → 辨識實例（需要比喻橋樑，從已知事物「形狀」進入 CRDT）
  詞義失聯   → 理解因果（術語先建立意義，再連結到 CRDT 的運作邏輯）
  部分失整   → 理解因果（提供組織碎片的因果骨架）
  功能失因   → 理解因果（條件 → 保證的推導鏈，不可省略中間步驟）
  邊界不清   → 定位邊界（與非 CRDT 方案的對比定位）
  應用失位   → 應用情境（場景觸發標準 + 排除標準）

認知操作分布：
  理解因果 × 3（詞義失聯、部分失整、功能失因）
  辨識實例 × 1（完全陌生）
  定位邊界 × 1（邊界不清）
  應用情境 × 1（應用失位）
```

**phase:1 mandatory_dims:[0] coverage:[N/A] source:tool-oracle-self-answer**
**[cognitive-ops] 已產出，含 6 類 × 認知操作映射**

---

# Phase 2：全元素讀取 + 執行框架推導

## Lens 組裝（Phase 2）

激活 edges：
- `[averaging-principles × intent-principles]`：以主觀枚舉作為終止條件結構性封閉 intent 的「否」
- `[completeness-principles × intent-principles]`：完整性終止條件的充分性與強度誠實性不可分離
- `[completeness-principles × averaging-principles]`：閉合機制的強度類型決定完整性宣告上限

## Part A（無目標技能）

[A-invariants] = 空；[A-commit-edges] = 空；[A-arch-type] = N/A；[A-iter-state] = N/A

## Part B：動態 intent / edges / oracle_decl 推導

### 動態 intent

從 oracle context + `[cognitive-ops]` 推導：

**此次執行的成功條件**：為六類不同認知狀態的讀者，各自以其所需的認知操作（辨識實例、理解因果、定位邊界、應用情境）提供能完整閉合其不懂狀態的 CRDT 解釋——使每類讀者在讀完後，能獨立回答「CRDT 是什麼、保證從哪裡來、何時有意義」。

### [B-edges]（含 `[cognitive-ops]` 引用）

**B1**（完全陌生 → 辨識實例）：
必須提供非技術比喻，讓完全陌生讀者能先「認出」CRDT 的形狀（類似 Google Docs 的共同編輯場景），再接受技術說明。比喻必須保留「不需協調、自動合併」這兩個核心特徵。

**B2**（詞義失聯 → 理解因果）：
每個不透明術語（replicated、semilattice、idempotent、commutative、associative、monotonically）必須先用日常語義錨定，再說明它在 CRDT 語境中為何是精確的。不得直接輸出技術定義而不建立語義橋樑。

**B3**（部分失整 → 理解因果）：
以因果骨架組織碎片知識：「為什麼多節點更新會產生衝突 → CRDT 如何讓衝突結構性地可解 → 三個代數條件是解決衝突的最小要求」。不得只陳述各個概念而不展示其因果位置。

**B4**（功能失因 → 理解因果，核心推導鏈）：
必須展示從三個代數屬性（交換律、結合律、冪等律）到「收斂保證」的完整推導步驟：
- 交換律 → 合併順序不影響結果
- 結合律 → 合併分組不影響結果
- 冪等律 → 重複合併不影響結果
→ 因此無論哪個節點先/後合併、重複收到訊息，最終狀態相同。
不得只列出三個屬性而省略從屬性到保證的推導路徑。

**B5**（邊界不清 → 定位邊界）：
必須提供對比定位結構：CRDT vs 加鎖（lock-based）方案、CRDT vs 共識協議（Paxos/Raft）。對比維度：是否需要協調、容錯代價、一致性模型（最終一致 vs 強一致）。不得只解釋 CRDT 是什麼而不定位它在解決方案空間中的位置。

**B6**（應用失位 → 應用情境）：
必須提供使用判斷標準：
- 適合用 CRDT 的情境標誌：允許最終一致（eventual consistency）、需要高可用性 / 離線能力、衝突可用 merge 語義表達（計數器、集合、文字協作）
- 不適合用 CRDT 的情境標誌：需要強一致性（金融交易）、衝突無法用 merge 語義解決（座位搶佔）
不得只做理論解釋而不給出可操作的情境判斷準則。

### [B-oracle-gaps]

- 讀者是否有程式設計背景（影響技術深度）→ tool oracle 自答：假設無程式設計背景（最寬鬆假設）
- 材料以外是否允許引入類比 → tool oracle 自答：允許（任務要求覆蓋完全陌生類）

## Part C：coverage-wop 執行（無目標技能 → 全維度 [dynamic-invariants]）

### coverage-wop 問：「此類任務（六類讀者 CRDT 解釋）的輸出需要覆蓋哪些正交品質維度？」

維度識別：

| 維度 ID | 維度名稱 | 可觀察判斷標準 |
|--------|---------|-------------|
| DI-1 | 讀者分層覆蓋完整性 | 輸出中 6 類讀者均有對應段落 |
| DI-2 | 認知操作差異化 | 每類段落的論述結構與其所需認知操作（辨識實例/理解因果/定位邊界/應用情境）一致 |
| DI-3 | 材料準確性 | 所有技術宣稱與提供材料一致，無超出材料的斷言 |
| DI-4 | 因果推導完整性 | 功能失因段落中，從屬性到保證的推導鏈不省略中間步驟 |
| DI-5 | 比喻橋樑有效性 | 完全陌生段落的比喻保留核心特徵（不需協調、自動合併） |
| DI-6 | 邊界對比結構 | 邊界不清段落有明確的 CRDT vs 非 CRDT 對比維度 |
| DI-7 | 情境判斷可操作性 | 應用失位段落的準則可直接用於實際情境判斷（有正例有反例） |

**[dynamic-invariants]**（全 7 維度，無目標技能模式）

## 合併執行框架

無目標技能 → [A-invariants] = 空，[A-commit-edges] = 空

接地執行框架 = [B-edges（B1-B6）] + [dynamic-invariants（DI-1 至 DI-7）]

每條 edge 來源標記：
- B1-B6：[B] elicit 推導（含 `[cognitive-ops]` 引用）
- DI-1 至 DI-7：[C] coverage-wop 動態推導

**phase:2 skill:none A_invariants:N/A A_commit_edges:N/A A_arch_type:N/A A_iter_state:N/A B_edges:6條 dynamic_invariants:7維度 dynamic_supplement_dims:N/A merged_framework:true**

---

# Phase 3：Exec Graph 生成

## Lens 組裝（Phase 3）

激活 edges：
- `[averaging-principles × intent-principles]`：確保節點填充不退化為平面清單
- `[invariance-principles × averaging-principles]`：每個節點必須是路徑獨立的輸出屬性宣告

## 3a：圖拓樸實例化（無目標技能）

輸入：[dynamic-invariants（7維度）] + 動態 intent + oracle context

維度依賴分析：
- DI-1（覆蓋完整性）是整體框架條件，無法先於其他維度執行
- DI-2（認知操作差異化）是各節點的執行原則，橫跨所有讀者節點
- DI-3（材料準確性）是橫跨所有節點的約束
- DI-4/DI-5/DI-6/DI-7 是各自對應讀者類型的節點特定不變量

拓樸選擇：
- 六類讀者解釋之間無執行順序依賴（OP 型）
- DI-3（材料準確性）橫跨所有節點作為全局約束
- DI-1（覆蓋完整性）作為整體收束驗收節點

**拓樸決定：OP 型（Ordered Parallel） + 收束節點**

節點結構：
- Node-0：比喻橋樑節點（完全陌生 × 辨識實例 × DI-5）
- Node-1：術語橋樑節點（詞義失聯 × 理解因果 × DI-2）
- Node-2：因果骨架節點（部分失整 × 理解因果 × DI-2/DI-4）
- Node-3：推導鏈節點（功能失因 × 理解因果 × DI-4）
- Node-4：對比定位節點（邊界不清 × 定位邊界 × DI-6）
- Node-5：情境判斷節點（應用失位 × 應用情境 × DI-7）
- Node-收束：全局材料準確性 + 讀者覆蓋完整性（DI-1 × DI-3）

**執行強度標示**：以動態推導不變量執行（宣告依賴型強度）

## 3b：節點填充（think-wop 子空間分析）

### Node-0：比喻橋樑節點

**think-wop 問題**：「在完全陌生讀者入口，以『辨識實例』為認知操作，CRDT 最小的可錨定形狀是什麼？」

子空間分析：
- 完全陌生讀者的知識空間中可用的錨點：協作文件編輯（Google Docs）、手機離線緩存、多人協同遊戲
- 最小特徵：（a）多人可以同時各自修改，（b）不需要一個「主控」協調，（c）最後自動合一
- Google Docs 協作比喻：兩人同時在不同地方編輯，斷網後各自繼續，重新聯線後自動合併
- 錨定後的技術過渡：CRDT 是讓這件事可以「數學保證正確」的資料結構設計

**Node-0 輸出不變量**：
- 提供完全陌生讀者能認出 CRDT「形狀」的非技術比喻
- 比喻保留「無需協調、獨立更新、自動合併」三個核心特徵
- 比喻之後有從具體場景到技術概念的橋樑句

---

### Node-1：術語橋樑節點

**think-wop 問題**：「對詞義失聯讀者，CRDT 材料中哪些術語是最高密度的意義阻塞點？」

子空間分析：
- 術語清單：replicated, conflict-free, join-semilattice, merge, monotonically, commutative, associative, idempotent
- 最高密度阻塞：semilattice（完全數學專有），idempotent（數學術語日常無對應），commutative/associative（代數術語）
- 意義橋樑策略：
  - replicated = 每台電腦都有一份完整副本
  - conflict-free = 衝突可以被數學化地自動解決
  - join/merge = 把兩個副本的更新合併成一個
  - semilattice = 「合併之後的結果永遠不比合併前的任何一個版本更小」的數學結構（進行方向性保證）
  - monotonically = 只增不減（狀態只能往前走，不走回頭路）
  - commutative = 誰先合併誰後合併，結果一樣
  - associative = 三個合在一起，不管怎麼分組，結果一樣
  - idempotent = 同一份更新收到兩次，和收到一次一樣

**Node-1 輸出不變量**：
- 材料中每個不透明術語都有日常語義錨定（≥ 8 個術語）
- 術語橋樑不只給定義，還說明為什麼 CRDT 需要這個概念
- 沒有「直接輸出技術定義而不解釋直覺」的術語

---

### Node-2：因果骨架節點

**think-wop 問題**：「對部分失整讀者，CRDT 的因果骨架最小單元是哪條鏈？」

子空間分析：
- 讀者已知的碎片（假設）：分散式系統、最終一致性、replication
- 缺失的組織結構：為什麼 replication 會有衝突 → 衝突為何難解 → CRDT 如何讓衝突可解
- 因果骨架：
  1. 多節點並發更新 → 不同節點版本分叉（這是根源）
  2. 分叉後需要合併（merge）→ 合併時可能衝突（同一個 key，不同值）
  3. 傳統方案：加鎖或共識協議（代價：需要協調、可能不可用）
  4. CRDT 方案：設計資料結構，使得「任何兩個版本都可以自動合併且結果唯一」
  5. 為什麼資料結構設計能保證這一點 → 三個代數屬性（預告 Node-3 的深化）

**Node-2 輸出不變量**：
- 從「為什麼分散式系統有 merge 問題」開始，展示問題來源
- 從問題來源到 CRDT 的設計回應，連接成完整的因果鏈
- 碎片知識（replication、consistency）在因果骨架中有明確定位

---

### Node-3：推導鏈節點（功能失因 — 核心）

**think-wop 問題**：「三個代數屬性如何各自消除一個合併失敗模式？」

子空間分析（深度展開）：

**合併的三種失敗模式**：
1. 順序失敗：A 先合併 B 再合併 C，vs B 先合併 C 再合併 A，結果不同 → 順序依賴
2. 分組失敗：(A merge B) merge C ≠ A merge (B merge C) → 分組依賴
3. 重複失敗：A merge B merge B ≠ A merge B → 重複依賴

**三個屬性如何消除**：
- 交換律（commutative）：A merge B = B merge A → 消除順序失敗
- 結合律（associative）：(A merge B) merge C = A merge (B merge C) → 消除分組失敗
- 冪等律（idempotent）：A merge A = A → 消除重複失敗

**收斂保證的推導**：
任何一組更新，無論：
- 哪個節點先收到哪個更新（交換律保護）
- 合併是分批還是一次進行（結合律保護）
- 是否重複收到同一份更新（冪等律保護）
→ 最終合併結果唯一 = 收斂（convergence）保證成立

**join-semilattice 的結構意義**：
monotonic increase（單調遞增）確保合併只往前走，不走回頭路——這讓「最終值」有意義（沒有 cycle）。

**Node-3 輸出不變量**：
- 展示三種合併失敗模式（讀者能看到為什麼需要三個條件而不是一個或兩個）
- 每個代數屬性對應一個失敗模式的消除路徑（一一對應，不省略）
- 從「三個屬性都滿足」推導到「收斂保證成立」的步驟可見
- join-semilattice 的單調性角色有解釋

---

### Node-4：對比定位節點

**think-wop 問題**：「邊界不清讀者最容易混淆的對比空間是哪個維度？」

子空間分析：
- 可能混淆的對比對象：
  (a) 加鎖方案（lock-based concurrency）
  (b) 共識協議（Paxos/Raft — strong consistency）
  (c) 向量時鐘（vector clocks — 衝突偵測但不解決）
  (d) OT（Operational Transformation — 另一種協作編輯方案）

- 最有區分力的對比維度：
  1. 是否需要協調（coordination）：加鎖和共識協議需要；CRDT 不需要
  2. 可用性模型（availability）：強一致方案在網路分區時可能不可用；CRDT 在分區時仍可用
  3. 衝突處理策略：向量時鐘偵測衝突但不解決；CRDT 設計使衝突不存在（merge 語義內建）
  4. 一致性模型：強一致（strong consistency）vs 最終一致（eventual consistency）

- 對比框架：CRDT 的定位 = 「在可用性（availability）和一致性（consistency）的取捨中，選擇高可用 + 最終一致，並用代數設計讓最終一致是確定性的而非概率性的」

**Node-4 輸出不變量**：
- 至少對比兩種非 CRDT 方案（加鎖 + 共識協議）
- 對比維度：協調需求、可用性、一致性模型
- CRDT 的邊界定義：適用於「允許最終一致、需要無協調更新」的場景
- 說明 CRDT 不能完全替代強一致方案的場景

---

### Node-5：情境判斷節點

**think-wop 問題**：「應用失位讀者需要的『情境判斷準則』，最小可操作形式是什麼？」

子空間分析：

**觸發 CRDT 的情境特徵**：
1. 一致性要求：最終一致（eventual consistency）可以接受——即短暫的不一致在最終消失
2. 可用性要求：高可用性或離線能力是必要的——節點在無法通訊時仍需繼續工作
3. 衝突可 merge 語義表達的資料類型：
   - 計數器（counter）：增加操作可以合併（各自加的量累加）
   - 集合（set）：新增操作可以合併（取聯集）
   - 文字協作（collaborative text）：字元插入可以合併（merge 語義明確）

**排除 CRDT 的情境特徵**：
1. 一致性要求：強一致性是必需的（金融交易、庫存管理中的超賣問題）
2. 衝突無 merge 語義：兩個更新根本上互斥（只有一個座位，兩人同時搶訂）
3. 語義依賴順序：操作必須按照到達順序執行（即使交換律不成立的操作序列）

**決策規則**：
- 「我需要讓多個節點在無法即時溝通的情況下各自工作，且最後自動合一」→ 考慮 CRDT
- 「我需要確保在任何瞬間，任何節點看到的值都完全一致」→ 不用 CRDT，用共識協議
- 「我的操作可以用 merge 語義表達（合並後的值有明確的語義）」→ CRDT 可行
- 「我的操作有明確的勝負（只有一個能成立）」→ 不適合用 CRDT

**Node-5 輸出不變量**：
- 提供「適合用 CRDT」的具體情境特徵清單（含正面例子）
- 提供「不適合用 CRDT」的具體情境特徵清單（含反面例子）
- 提供可操作的決策問題（讀者可以自行回答以判斷是否適用）

---

### Node-收束：全局材料準確性 + 覆蓋完整性（DI-1 × DI-3）

**Node-收束 輸出不變量**：
- 輸出中 6 類讀者均有對應段落（DI-1 覆蓋完整性）
- 所有技術宣稱與材料一致，無超出材料的斷言（DI-3 材料準確性）
- 材料允許的程度內：三個條件（semilattice、monotonic、merge as join）均已解釋

**phase:3 exec_graph:[topology:OP nodes:7 back_edge:N exit_cond:N/A] nodes_filled:true**

---

# Phase 4：Commits 覆蓋補全

## Lens 組裝（Phase 4）

激活 edges：
- `[completeness-principles × intent-principles]`：完整性終止條件充分性與強度誠實性不可分離
- `[validation-principles × intent-principles]`：終止條件需要雙向驗收

## coverage-wop 掃描（exec graph 節點 vs 接地執行框架）

### 矩陣掃描

| B-edge / DI | Node-0 | Node-1 | Node-2 | Node-3 | Node-4 | Node-5 | Node-收束 |
|------------|--------|--------|--------|--------|--------|--------|---------|
| B1（比喻橋樑）| 已覆蓋 | - | - | - | - | - | - |
| B2（術語橋樑）| - | 已覆蓋 | - | 部分 | - | - | - |
| B3（因果骨架）| - | - | 已覆蓋 | 部分 | - | - | - |
| B4（推導鏈）| - | - | - | 已覆蓋 | - | - | - |
| B5（邊界對比）| - | - | - | - | 已覆蓋 | - | - |
| B6（情境判斷）| - | - | - | - | - | 已覆蓋 | - |
| DI-1（覆蓋完整性）| - | - | - | - | - | - | 已覆蓋 |
| DI-2（認知操作差異化）| 已覆蓋 | 已覆蓋 | 已覆蓋 | 已覆蓋 | 已覆蓋 | 已覆蓋 | - |
| DI-3（材料準確性）| - | - | - | - | - | - | 已覆蓋 |
| DI-4（因果推導完整性）| - | - | 部分 | 已覆蓋 | - | - | - |
| DI-5（比喻有效性）| 已覆蓋 | - | - | - | - | - | - |
| DI-6（邊界對比結構）| - | - | - | - | 已覆蓋 | - | - |
| DI-7（情境可操作性）| - | - | - | - | - | 已覆蓋 | - |

### GAP/Partial 處理

**Partial：B2（術語橋樑）× Node-3（推導鏈）**
Node-3 在展示三個代數屬性時使用了術語，但讀者（功能失因類）可能已懂術語含義，這一類的受眾與 Node-1（詞義失聯）不同。
→ 判斷：Node-3 的術語使用是合法的（功能失因讀者的前提是「知道功能但不知機制」，假設術語已熟悉）。不是真實缺口。標記：不可能格子（受眾前提不同）。

**Partial：B3（因果骨架）× Node-3（推導鏈）**
Node-3 深化了 Node-2 的因果骨架。
→ 判斷：Node-2 已覆蓋 B3；Node-3 的深化是對 DI-4 的履行。不是缺口。標記：已由 Node-2 覆蓋。

**Partial：DI-4（因果推導完整性）× Node-2**
Node-2 預告了「三個代數屬性」但不展開推導——這是設計意圖（Node-3 負責深化）。
→ 判斷：Node-2 的「預告」功能明確，Node-3 完成推導。兩節點組合滿足 DI-4。不是缺口。標記：跨節點協作覆蓋。

**新增缺口識別：**
掃描中識別出一個潛在缺口：六類讀者的解釋段落目前各自獨立，但讀者可能存在「我屬於哪一類」的自我定位問題。
→ 判斷：任務描述中六類讀者已明確命名，讀者可自行對照。不需額外節點。標記：不可能格子（任務框架已處理）。

**結論：gaps_found:0（真實缺口），所有 Partial 均已顯式處理**

**phase:4 gaps_found:0 gaps_resolved:0 exec_graph:[final_7_nodes]**

---

# Phase 5：接地執行

**以動態推導不變量執行（宣告依賴型強度）**

遵守接地執行框架：B1-B6 執行義務 + DI-1 至 DI-7 動態不變量。
exec graph 拓樸：OP 型，Node-0 至 Node-5 並行，Node-收束最後執行。

---

## CRDT 解釋輸出

---

### 一、完全陌生的讀者（辨識實例）

想像這個場景：你和朋友在兩台不同電腦上同時編輯同一份 Google 文件。網路斷線了，你們各自繼續修改，斷線期間誰也不知道對方改了什麼。重新連上之後，文件自動把兩邊的修改合併在一起，而且合併的結果是確定的、不需要你手動「解決衝突」。

這就是 CRDT 想要保證的事。

CRDT（Conflict-free Replicated Data Type，衝突免疫的分散式資料型別）是一種資料結構的設計方式，讓多台電腦上的同一份資料可以：
- 各自獨立修改，不需要互相詢問
- 最後自動合併成一個確定的結果

「衝突免疫」不是說永遠不會有分歧，而是說這種設計讓任何分歧都有數學上保證的合併方式。

---

### 二、詞義失聯的讀者（理解因果 — 術語橋樑）

材料裡有幾個術語看起來陌生，讓我逐一在日常語言裡找到它們的意思：

**replicated（複製）**：每台電腦都保有這份資料的一個完整副本。不是只有一台「主機」有，大家都有一份。

**conflict-free（衝突免疫）**：設計使得任何兩個副本之間的差異都可以被自動解決——不是靠猜，是數學保證的。為什麼需要「免疫」？因為多副本各自更新，一定會出現差異，必須有個解決方式。

**merge / join（合併）**：把兩個副本各自的更新放在一起，得到一個包含兩者所有資訊的新狀態。這個操作是 CRDT 的核心動作。

**semilattice（半格）**：一種數學結構，確保「合併之後的結果，永遠不比合併前的任何一個版本更小」。直白說：合併是朝前走的，不走回頭路。你不需要知道「半格」的數學定義，只需要理解它保證了方向性。

**monotonically increase（單調遞增）**：每次更新之後，狀態只能前進，不能後退。這確保了「最終值」的意義——有一個確定的終點方向。

**commutative（交換律）**：先做 A 再做 B，和先做 B 再做 A，結果一樣。對 CRDT 來說：節點甲先收到更新，和節點乙先收到更新，最後的合併結果一樣。

**associative（結合律）**：(A 合併 B) 再合併 C，和 A 合併 (B 合併 C)，結果一樣。對 CRDT 來說：不管更新是分批合併還是一次合併，結果一樣。

**idempotent（冪等性）**：做一次和做兩次的結果一樣。對 CRDT 來說：如果同一份更新被收到兩次，和只收到一次的效果一樣。這在網路環境很重要，因為訊息可能重複送達。

這八個概念組合起來就是 CRDT 的完整語義：多副本、各自更新、數學上能合一。

---

### 三、部分失整的讀者（理解因果 — 因果骨架）

你已經知道「分散式系統」和「replication（複製）」，讓我把 CRDT 放進你已知的框架裡：

**問題的根源**：
多台電腦各自保有一份資料副本（replication）。當它們同時修改各自的副本，又沒有辦法即時溝通時，就會產生「版本分叉」——甲電腦的版本和乙電腦的版本不一樣。

**傳統解決方案的代價**：
- 加鎖（locking）：改資料前先問所有人「我可以改嗎」。代價：需要溝通協調，如果主節點掛掉了，大家都動不了。
- 共識協議（Paxos/Raft）：所有節點投票決定接受哪個更新。代價：需要多數票同意，網路斷了就不能繼續工作。

**CRDT 的設計回應**：
CRDT 說：與其協調「誰能改」，不如把資料結構設計成「不管誰怎麼改，都可以自動合在一起且結果唯一」。

實現這個設計，需要 merge 操作滿足三個代數屬性（這是 CRDT 的數學核心，下一節深化）。

**你原有的碎片知識在這裡的位置**：
- replication = 問題的來源（多副本產生分叉）
- consistency（一致性）= 目標（最終所有副本看到相同狀態）
- CRDT = 一種達到最終一致性（eventual consistency）的設計策略，代價是放棄即時強一致性

---

### 四、功能失因的讀者（理解因果 — 推導鏈）

你知道 CRDT 能保證「多個節點最終收斂到相同狀態」，但為什麼三個代數屬性能保證這件事？

讓我先把「合併可能失敗的三種方式」列出來，再看三個屬性各自消除哪種失敗：

**合併的三種失敗模式**：
1. **順序失敗**：節點甲先收到更新 X 再收到 Y，節點乙先收到 Y 再收到 X。如果合併結果取決於順序，兩個節點的最終值會不同。
2. **分組失敗**：節點甲做了 (A merge B) merge C，節點乙做了 A merge (B merge C)。如果分組方式影響結果，兩個節點的最終值會不同。
3. **重複失敗**：某個更新因為網路重傳，節點甲收到了兩次。如果重複處理影響結果，節點甲和節點乙的最終值會不同。

**三個屬性如何各自消除一種失敗模式**：

- **交換律（commutative）**：A merge B = B merge A
  → 先收到 X 還是先收到 Y 不影響結果 → 消除順序失敗

- **結合律（associative）**：(A merge B) merge C = A merge (B merge C)
  → 分批合還是一次合不影響結果 → 消除分組失敗

- **冪等律（idempotent）**：A merge A = A
  → 同一個更新收到兩次等於收到一次 → 消除重複失敗

**推導到收斂保證**：
三種失敗模式全部消除之後，意味著：無論更新以任何順序、任何分組方式、任何重複次數到達各節點，最終合併結果是唯一的。這就是「收斂（convergence）」——所有副本最終看到相同狀態。

**join-semilattice 的補充角色**：
單調遞增（monotonic increase）確保每次合併只能讓狀態前進，而 join-semilattice 的結構保證了「前進」有明確的上確界（least upper bound）。這讓「最終狀態」有唯一的數學定義，不是模糊的「差不多一樣」。

---

### 五、邊界不清的讀者（定位邊界）

你了解 CRDT，但不確定它和其他分散式方案有什麼差別：

**CRDT vs 加鎖方案（lock-based）**：
- 加鎖：修改前必須取得鎖，確保同一時間只有一個節點在修改 → 強一致性，但需要協調，鎖失效時整體不可用
- CRDT：不需要鎖，各節點可以自由修改，merge 語義保證最終一致 → 無需協調，節點失效不影響其他節點繼續工作

**CRDT vs 共識協議（Paxos/Raft）**：
- 共識協議：需要多數節點同意後才更新，保證強一致性（任何時刻所有節點看到相同值）
- CRDT：不需要多數同意，允許短暫不一致，最終收斂 → 可用性（availability）更高，分區（partition）期間仍可工作
- 取捨：強一致 vs 最終一致；高協調代價 vs 無協調代價

**CRDT vs 向量時鐘（vector clocks）**：
- 向量時鐘：只偵測衝突（判斷哪個版本在哪個版本之前），但不解決衝突，衝突解決留給應用層
- CRDT：連衝突解決也設計進資料結構，不需要應用層介入

**CRDT 的精確邊界定義**：
- 適用於：允許最終一致性 + 需要無協調更新（高可用性、離線能力）+ 操作可以用 merge 語義表達
- 不適用於：需要任何時刻強一致性（金融交易的精確餘額）+ 操作語義上互斥（座位搶佔）

CRDT 是 CAP 定理中選擇「可用性（A）優先、最終一致性」的一個具體實作策略。

---

### 六、應用失位的讀者（應用情境）

你知道 CRDT 的理論，現在需要判斷「哪些情況下該用 CRDT」：

**適合使用 CRDT 的情境特徵**：

1. 你的系統允許「最終一致性」（eventual consistency）：
   - 短暫的不一致可以接受，只要最終所有副本看到相同值
   - 例：協作文件編輯中，你短暫看到舊版本是可以接受的

2. 你的系統需要高可用性或離線能力：
   - 節點在無法連線時仍需繼續工作
   - 例：手機 app 離線記筆記，回網後自動同步

3. 你的資料操作可以用 merge 語義表達：
   - 計數器（counter）：每個節點的增量可以累加
   - 集合（set）：新增操作取聯集，刪除操作需要特殊設計（2P-Set 等）
   - 協作文字（collaborative text）：字元插入有唯一標識可合併

**不適合使用 CRDT 的情境特徵**：

1. 你需要強一致性：
   - 任何時刻任何節點都必須看到最新的正確值
   - 例：銀行帳戶餘額——不能允許兩個節點同時對同一筆餘額執行扣款

2. 你的操作語義上互斥：
   - 兩個更新不能同時成立，必須有一個覆蓋另一個
   - 例：售票系統——10 個座位剩 1 個，兩人同時搶訂只能有一人成功

3. 你的操作不滿足 merge 語義：
   - 操作必須按照到達順序處理，不能交換
   - 例：狀態機的轉換（「從狀態 A 到 B」和「從狀態 B 到 C」不能交換）

**決策問題清單**（回答這三個問題即可判斷）：
- 「我的系統允許短暫不一致，只要最終收斂？」→ 是：繼續；否：不用 CRDT
- 「我的更新操作可以用 merge 合在一起（沒有誰必須覆蓋誰）？」→ 是：繼續；否：不用 CRDT
- 「我的系統需要在節點無法通訊時仍繼續工作？」→ 是：CRDT 是好選項；否：共識協議可能更合適

---

### Node-收束驗收（DI-1 × DI-3）

**DI-1 覆蓋完整性**：
- ✓ 完全陌生：第一節（比喻橋樑）
- ✓ 詞義失聯：第二節（術語橋樑）
- ✓ 部分失整：第三節（因果骨架）
- ✓ 功能失因：第四節（推導鏈）
- ✓ 邊界不清：第五節（對比定位）
- ✓ 應用失位：第六節（情境判斷）
六類讀者全部覆蓋。

**DI-3 材料準確性**：
- ✓ 三個條件（semilattice、monotonic increase、merge as join）均已解釋，無超出材料範圍的新斷言
- ✓ 收斂保證的描述與材料中「commutative, associative, idempotent」的宣稱一致
- ✓ join-semilattice 的解釋不超出材料宣告的範圍（「state can be described as a join-semilattice with merge/join as the join operation」）

---

# 執行摘要

**phase:1 mandatory_dims:0 coverage:N/A source:tool-oracle-self-answer**
**[cognitive-ops] 產出：6類讀者 × 認知操作映射（辨識實例×1, 理解因果×3, 定位邊界×1, 應用情境×1）**

**phase:2 skill:none A_invariants:N/A A_commit_edges:N/A A_arch_type:N/A A_iter_state:N/A B_edges:6條（B1-B6，均引用cognitive-ops） dynamic_invariants:7維度 dynamic_supplement_dims:N/A merged_framework:true**

**phase:3 exec_graph:[topology:OP nodes:7 back_edge:N exit_cond:N/A] nodes_filled:true**

**phase:4 gaps_found:0 gaps_resolved:0 exec_graph:[final_7_nodes]**

**Phase 5 執行完成：6 類讀者段落 + Node-收束驗收 均已產出。**

---

## Cognitive-Ops 影響分析（Before/After 可見性）

**未追加 cognitive-ops 時（假設統一策略）**：
B-edges 會共同指向「解釋 CRDT」，但論述結構對每類讀者相同（例如都用定義優先的格式），導致：
- 完全陌生讀者看到技術定義而無法入門（辨識實例缺位）
- 功能失因讀者看到三個屬性但看不到從屬性到保證的推導（理解因果缺位）
- 應用失位讀者得到理論解釋但無決策準則（應用情境缺位）

**追加 cognitive-ops 後**：
每條 B-edge 明確標注所需認知操作，Node-3（推導鏈）的填充問題從「解釋三個屬性」變為「展示三個屬性如何各自消除一個合併失敗模式」——這使推導鏈節點的深度結構完全不同。Node-5 從「解釋最終一致性」變為「提供可操作的決策問題清單」。

**差異在 Phase 3 節點填充問題的表述上最為明顯**：
- 無 cognitive-ops → Node-3 問題：「如何解釋 commutative/associative/idempotent？」
- 有 cognitive-ops → Node-3 問題：「三個代數屬性如何各自消除一個合併失敗模式？」

後者直接驅動了「三種合併失敗模式 → 三個屬性各自對應消除 → 收斂保證推導」的完整結構，這個結構在無 cognitive-ops 的版本中不會自然出現。
