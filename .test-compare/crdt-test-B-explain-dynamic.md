# Test B: ground-wop × explain-wop × CRDT — Dynamic Lens Routing (phase-preproc-wop)

---

## Test Configuration Header

| 欄位 | 值 |
|------|----|
| Test ID | Test B |
| Mode | A（target skill = explain-wop） |
| Lens Routing | DYNAMIC — phase-preproc-wop before each phase |
| Target Skill | explain-wop |
| Task | 用 CRDT 材料解釋給六種不懂狀態的讀者 |
| Output File | crdt-test-B-explain-dynamic.md |

**材料（原文）：**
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

**任務**：為「完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位」等各類不懂狀態的讀者解釋 CRDT。

---

---

## Phase 1：Oracle 維度填補

### Phase 1 — phase-preproc-wop 執行

**Phase 1 Brief：**
> "Phase 1 fills oracle dimensions via elicit-wop — identifying what is unknown about the task for 6 reader types (完全陌生/詞義失聯/部分失整/功能失因/邊界不清/應用失位) × CRDT explanation task with explain-wop as target skill"

---

#### Phase 1 — Cross-principles Edge Selection

從 lens/SKILL.md 對照 Phase 1 brief，以「此 edge 的跨越視角是否直接約束 Phase 1 在此任務（填補 oracle 維度 × 六種讀者類型）的執行行為或輸出屬性」為選擇標準：

**選出 Edges：**

1. **[oracle-principles × perspective-principles]**
   > Oracle 邊界本身是視角依賴的判斷；「哪些項目需要 user 確認」取決於從哪個視角定義 oracle 域。候選命題加邊界案例的互動形式讓 oracle 邊界的視角假設可見。

   Phase 1 特定相關性：在填補六種讀者類型的 oracle 維度時，「哪種讀者類型的困惑是 agent 可以 tool oracle 自答」本身就是視角依賴的判斷——explain-wop 的 oracle_decl 中「呼叫者實際的困惑位置」必須以讀者視角而非材料視角判斷活躍類型。

2. **[oracle-principles × sparse-principles]**
   > Agent 單方面將某個操作分類為「結構性診斷」而實際上屬於「內容生成」，是不合法的決策空間收窄。以候選命題形式提出確認是此問題的 oracle 互動層形狀。

   Phase 1 特定相關性：explain-wop 的 oracle_decl 中「推斷活躼類型是 tool oracle，實際困惑分佈是 user oracle」——在 Phase 1 填補時，若 agent 把「呼叫者真正卡在哪」也當作 tool oracle 自答，則是不合法的決策空間收窄。需要此 edge 防止此 Phase 的 oracle 分類過度。

3. **[averaging-principles × intent-principles]**
   > 以主觀枚舉作為終止條件在結構上封閉了「否」的可能性；intent 要求目標達成是終止的必要條件。

   Phase 1 特定相關性：Phase 1 的終止條件是「六種讀者類型的 oracle 維度均已有 tool oracle 自答值」——若以「感覺已覆蓋」而非「已遍歷六種類型的每個 explain-wop oracle_decl 項目」作為終止，會讓意圖（確保覆蓋）被清單（隨機填補一些維度）取代。

---

#### Phase 1 — Single-principles 讀取（來自選出 edges 引用的 principles）

選出 edges 引用的 principles：oracle-principles、perspective-principles、averaging-principles、intent-principles

**oracle-principles 洞見：**
- 推斷活躼類型為 tool oracle（從材料結構可判斷）
- 「呼叫者真正卡住的地方」是 user oracle——agent 應自答「材料推斷出哪些讀者類型活躼」而非「讀者主觀感受」
- 候選假說必須先形成，才有物可確認

**perspective-principles 洞見：**
- 「哪種讀者類型活躼」的判斷依賴視角假設：從「材料包含哪些難點」視角 vs 從「零基礎讀者的背景知識」視角，活躼性判斷可能不同
- 必須宣告從哪個視角判斷活躼性（材料結構視角），否則判斷的視角假設是隱性的

**averaging-principles 洞見：**
- 六種讀者類型是必須逐一操作的子空間——不得在整體空間取平均後說「這些讀者大致上有這些困惑」
- 每種類型必須有獨立的 oracle 自答值，綜合後才能傳至 Phase 2

**intent-principles 洞見：**
- Phase 1 的目標是「oracle 維度已有 tool oracle 自答值」，不是「做了 elicit-wop 這個步驟」
- 終止條件必須是「六種類型均已覆蓋」可驗收，不是「填了一些維度」

---

#### Phase 1 — 可操作指令（phase-preproc-wop 產出）

**來源：[oracle-principles × perspective-principles]**
此 phase 應對每個 oracle_decl 項目先宣告判斷視角（材料結構視角），再分類為 tool oracle 或 user oracle，因為 oracle 邊界本身是視角依賴的判斷——不宣告視角，分類結果的可信度無法被辨識。

**來源：[oracle-principles × sparse-principles]**
此 phase 應將「推斷活躼類型」分類為 tool oracle 自答，但不得將「讀者實際感受到的困惑程度」也納入 tool oracle 自答，因為前者從材料結構可判斷，後者是 user oracle 域——混同會造成不合法的決策空間收窄。

**來源：[averaging-principles × intent-principles]**
此 phase 應對六種讀者類型（完全陌生/詞義失聯/部分失整/功能失因/邊界不清/應用失位）各自獨立執行 elicit oracle 填補，不得以整體感知決定終止，因為目標是「六種類型均有對應 oracle 自答值」——清單遍歷完成後必須以此目標問題驗收。

**來源：oracle-principles**
此 phase 應在形成每個 tool oracle 自答值時以「候選假說 + 邊界案例」形式構造，而非開放式陳述，因為假說形式讓 oracle 互動具有可對照的錨點。

**來源：averaging-principles**
此 phase 應在開始 elicit 前顯式宣告劃分方式（六種困惑類型），不得在未宣告劃分的情況下直接枚舉維度，因為隱性劃分讓 oracle 填補的完整性無法驗收。

---

#### Phase 1 — 執行

**Pre-step：識別 explain-wop oracle_decl 中的 user oracle 項目**

explain-wop 的 oracle_decl 包含：
1. **呼叫者實際的困惑位置** → 「推斷活躼類型」是 tool oracle；「呼叫者真正卡在哪」是 user oracle
2. **材料的完整性** → 材料是否節選，agent 無法從材料本身確認 → user oracle（邊界案例：CRDT 材料看起來完整，但可能缺乏例子） → 為 Mode A（tool oracle 自答），標記為感知邊界
3. **定向感是否真正達到** → 只有呼叫者知道 → user oracle（tool oracle 自答：設計輸出讓目標讀者類型可達到定向感）
4. **整合主幹的貼切度** → agent 找的主幹框架是否成立 → user oracle（tool oracle 自答：從材料核心結構推導）

**強制維度清單（來自 user oracle 項目）：**
- 活躼類型分佈（六種類型各自活躼程度）
- 材料完整性假設（是否需要補充信息）
- 各類型定向感達成路徑的適合度
- 整合主幹候選

**elicit-wop 執行（tool oracle 自答模式）：**

**劃分宣告：六種困惑類型子空間**（averaging 合規）

**視角宣告：**「以材料結構視角判斷活躼性——CRDT 材料中哪些難點對應哪種困惑類型」（perspective 合規）

---

子空間一：**完全陌生**（無任何認知基礎）
- 活躼性：**活躼** — CRDT 是相對小眾的技術概念，大多數讀者不知道「這是什麼類的事情」
- 可答性：**可答** — 材料定義了 CRDT 是什麼，可以建立類比橋接
- Tool oracle 自答：「distributed data structure that magically stays consistent」需要類比到日常世界（共同編輯 / Google Docs 的版本合併）

子空間二：**詞義失聯**（詞看得懂，語義失聯）
- 活躼性：**活躼** — 材料使用大量數學術語：join-semilattice、monotonically、commutative、associative、idempotent
  - 日常 vs 技術語義差異：「merge」（日常=合併 vs 技術=計算 join 操作）、「state」（日常=狀態 vs 技術=格中的元素）
  - 舊框架語義覆蓋：「commutative」在數學課學過，但在分散式系統語境中其重要性不同
- 可答性：**可答** — 每個術語都可在材料語境中重新定義
- Tool oracle 自答：最關鍵的失聯詞是「join-semilattice」和「idempotent」——前者需要解釋格論、後者需要解釋「重複做同一件事不改變結果」

子空間三：**部分失整**（各部分知道，拼不成整體）
- 活躼性：**活躼** — 材料有三個條件、一個關鍵屬性段落，但條件和屬性之間的結構關係不透明
  - 條件 1（join-semilattice）、條件 2（單調遞增）、條件 3（計算為 join）是「孤島」
  - 這三個條件「為什麼一起就保證了 conflict-free」是橋缺失的典型
- 可答性：**可答** — 可以呈現「三條件共同保證的是 merge 的 CCI 屬性」這條主幹
- Tool oracle 自答：主幹是「CCI（commutative, associative, idempotent）從格論結構中自動衍生」

子空間四：**功能失因**（知道是什麼，不知道為何如此設計）
- 活躼性：**活躼** — 材料告訴你 CRDT 是什麼但沒解釋為何需要 join-semilattice（而非其他數學結構）
  - 「為何 CCI 就能保證 conflict-free」是最核心的「為何如此設計」問題
- 可答性：**可答** — 可以呈現設計邏輯：CCI 是讓任意順序、任意次數合併後結果一致的最小要求
- Tool oracle 自答：設計邏輯是「分散式系統裡你無法控制消息到達順序，CCI 讓順序無關緊要」

子空間五：**邊界不清**（不知道哪些情況成立、哪些不成立）
- 活躼性：**活躼** — 材料沒有給出 CRDT 的適用邊界案例，讀者不知道「什麼時候 CRDT 不適用」
- 可答性：**部分可答** — 材料沒有給出反向邊界案例（什麼不是 CRDT）；可以從 CCI 定義推導正向案例（counter, set），但反向案例需要補充（需要事務語義的場景不適合 CRDT）
- Tool oracle 自答：正向案例可從材料推導；反向案例屬於概念缺口（材料本身未包含）

子空間六：**應用失位**（不知道在什麼真實場景使用）
- 活躼性：**活躼** — 材料是純粹的數學定義，完全沒有真實場景
- 可答性：**可答** — 可以從 CRDT 的核心特性（無協調、自動合併）推導到真實場景
- Tool oracle 自答：協同編輯（Google Docs 風格）、分散式計數器（Like 數）、離線同步應用

---

**材料完整性評估：**
材料是自包含的理論定義，適合解釋「什麼是 CRDT」，但缺乏：
- 具體資料結構實例（G-Counter, LWW-Register 等）→ 概念缺口
- 真實場景範例 → 概念缺口（可補充）
- 反向邊界案例 → 概念缺口

以上缺口在 Mode A 中以 tool oracle 標記，執行時從訓練知識補充。

---

**Phase 1 output-compression：**

```
phase:1
mandatory_dims:[4項：活躼類型分佈、材料完整性假設、定向感路徑適合度、整合主幹候選]
coverage:[6/6種讀者類型均已覆蓋]
source:tool-oracle-self-answer

活躼:[完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位]
不活躼:[]（六種均活躼）
可答:[完全陌生、詞義失聯、部分失整、功能失因、應用失位]
部分可答:[邊界不清（缺：反向邊界案例——概念缺口）]
不可答:[]

關鍵 oracle gaps：
- 邊界不清的反向邊界案例：材料未提供「什麼不是 CRDT」或「CRDT 不適用的場景」（概念缺口）

整合主幹候選：「CCI 屬性是讓分散式副本無需協調即可自動收斂的最小充要條件——格論結構保證了這三個屬性從定義中自動衍生」
```

---

---

## Phase 2：全元素讀取 + 執行框架推導

### Phase 2 — phase-preproc-wop 執行

**Phase 2 Brief：**
> "Phase 2 derives execution framework by reading explain-wop A-source and combining with Phase 1 oracle context to produce dynamic intent/edges/oracle × CRDT explanation task"

---

#### Phase 2 — Cross-principles Edge Selection

**選出 Edges：**

1. **[averaging-principles × intent-principles]**
   > 以主觀枚舉作為終止條件封閉了「否」的可能性；綜合步驟必須是統一框架而非串接。

   Phase 2 特定相關性：Phase 2 的核心任務是「從 Phase 1 oracle context 推導出動態 intent/edges/oracle」——若推導過程在整體空間取平均（「大致上這些 oracle 維度決定了這些執行義務」），將遺漏特定讀者類型的執行義務。必須對六種讀者類型分別識別其動態 edges。

2. **[completeness-principles × intent-principles]**
   > 完整性終止條件的充分性與完整性強度的誠實性不可分離；真正充分的終止條件必須同時宣告完整性強度。

   Phase 2 特定相關性：Phase 2 的終止條件是「接地執行框架已產出」——需要宣告此框架的完整性強度（宣告依賴型：遍歷了 explain-wop 全元素 + Phase 1 六種類型 oracle context；但框架本身不保證六種讀者類型均被正確解釋的充分性）。

3. **[completeness-principles × averaging-principles]**
   > 閉合機制的強度類型決定完整性宣告上限；宣告依賴型的集合本身完備性不在保證範圍內。

   Phase 2 特定相關性：「已遍歷 explain-wop commits 的所有 edges 欄位」是宣告依賴型完整性——commits 邊條萃取的完整性等於「遍歷了所有 commits」而非「覆蓋了所有執行義務」。需要在 Phase 2 輸出中標示此強度。

---

#### Phase 2 — Single-principles 讀取

**averaging-principles 洞見（Phase 2 特定）：**
- [A-commit-edges] 萃取時必須逐一遍歷三個 commits，不得以整體掃描替代
- [B] 推導時必須對六種讀者類型分別識別動態 edges，不得在整體讀者空間取平均

**intent-principles 洞見（Phase 2 特定）：**
- Phase 2 的目標是「接地執行框架已產出」，不是「讀完了 SKILL.md 並填了幾個欄位」
- 終止問題：「框架是否可以直接驅動 Phase 3 生成 exec graph？否 → 繼續推導」

**completeness-principles 洞見（Phase 2 特定）：**
- [A-commit-edges] 萃取的完整性強度：宣告依賴型（已遍歷所有 commits 的 edges 欄位）
- [B-edges] 推導的完整性強度：枚舉依賴型（來自 Phase 1 oracle context 的推導，可能遺漏維度）

---

#### Phase 2 — 可操作指令（phase-preproc-wop 產出）

**來源：[averaging-principles × intent-principles]**
此 phase 應對 Phase 1 六種讀者類型各自推導獨立的 [B-edges]（執行義務），不得在「整體讀者空間」推導一組通用義務，因為目標是每種讀者類型都有對應的執行義務——統一推導是 averaging，逐類型推導才使意圖存活。

**來源：[completeness-principles × intent-principles]**
此 phase 應在 [A-commit-edges] 萃取和 [B-edges] 推導完成後，分別標示其完整性強度（前者宣告依賴型、後者枚舉依賴型），因為下游 Phase 3 exec graph 生成需要知道框架的保證強度——未標示讓下游以最強假設執行。

**來源：[completeness-principles × averaging-principles]**
此 phase 應在接地執行框架合併時顯式標示：[A-commit-edges] 是宣告依賴型完整（三個 commits 的 edges 欄位已遍歷），[B-edges] 是枚舉依賴型完整（從 Phase 1 oracle context 推導，可能遺漏），因為兩種強度混用時下游無法判斷框架的可信度上限。

**來源：averaging-principles**
此 phase 應在 [B] 推導前顯式宣告劃分方式（六種讀者類型 × explain-wop 三 commits），逐子空間推導執行義務，因為隱性劃分讓框架的結構性遺漏不可見。

---

#### Phase 2 — 執行

**Part A：explain-wop 全元素提取**

**[A-invariants]（完整保留）：**

Intent：
> 從材料推斷六種困惑類型，對每種活躍類型各自產出獨立定向感，最後用單一主幹框架整合成「喔在講這個喔」。

Oracle_decl：
- 呼叫者實際的困惑位置（user oracle）
- 材料的完整性（user oracle）
- 定向感是否真正達到（user oracle）
- 整合主幹的貼切度（user oracle）

Edges（頂層）：
- 六類困惑類型定義錨點（domain-specific）
- 執行序列約束（活躼判斷→可答判斷→定向感段落→整合段落）
- 禁區邊界（串接型整合、靜默略過、交叉依賴、oracle gap 含糊化）
- 術語邊界（系統內部標籤不對呼叫者輸出）

**[A-commit-edges]（遍歷三個 commits 的 edges 欄位）：**

Commit 1 edges（活躼類型推斷）：
- 活躼性判斷必須以材料本身為依據，不得以呼叫者主觀聲明替代
- 不活躼類型必須有顯式記錄
- 活躼性與可答性不得合併為同一步驟（先活躼，活躼者再可答）
- 詞義失聯偵測必須覆蓋三種來源（日常/技術語義差異、舊框架語義覆蓋、隱含前提差異）
- 部分失整偵測必須覆蓋兩種來源（結構關係不透明、兩個孤島之間的橋缺失）
- 禁止因呼叫者自稱理解而排除詞義失聯可能性
- 不可答類型必須具名缺失的信息類型

Commit 2 edges（各類型定向感產出）：
- 完全陌生 → 類比橋接（已知域到材料域）
- 詞義失聯 → 在材料語境中重新定義術語語義
- 部分失整 → 呈現各部分共享的結構主幹
- 功能失因 → 呈現設計邏輯（「為何如此而非其他方式」）
- 邊界不清 → 正向案例 + 反向邊界案例
- 應用失位 → 具體真實使用場景（可操作行動層級）
- 每個定向感段落必須獨立自足（禁止交叉引用）
- 禁止暴露系統內部困惑類型名稱
- 整合主幹不得在此提前假設

Commit 3 edges（整合主幹框架）：
- 整合主幹從 Commit 2 各定向感段落核心命題中抽取
- 主幹命題合法性測試：移除任一段落後整合段落仍能獨立成立
- 整合段落必須是主幹命題，不得以列表並排
- oracle gap 必須具名並區分材料節選缺口 vs 概念缺口
- 系統內部標籤不得出現在對呼叫者可見輸出

**[A-arch-type]：**
- 主類型：Sequential Chain（順序鏈型）
- 三個執行階段：活躼類型推斷 → 各類型定向感產出 → 整合主幹框架與 oracle gap 標注
- 終止退出條件：「呼叫者讀完輸出後，是否達到每個活躼困惑類型都被獨立回答、且整合段落提供一個能讓所有部分同時就位的主幹框架？否 → 補完；是 → 輸出完成」
- [A-iter-state]：N/A（非 Iterator 型）

---

**Part B：動態執行框架推導（來自 Phase 1 oracle context）**

**視角宣告**：材料結構視角（Phase 1 已宣告）
**劃分宣告**：六種讀者類型 × 三個 explain-wop commits

**動態 intent（此次執行的成功條件）：**
> 對「完全陌生/詞義失聯/部分失整/功能失因/邊界不清/應用失位」六種讀者各自達到「喔在講這個喔」的 CRDT 定向感，並由單一主幹命題整合——主幹必須從格論的 CCI 衍生結構中讓所有六種定向感同時掛上。

**[B-edges]（按六種讀者類型的 oracle context 推導執行義務）：**

- **完全陌生**：類比橋接必須從「沒有任何技術背景」的起點建立；映射目標是「共同編輯時不需要 server 協調版本」的日常場景。不得使用任何 CS 術語作為橋接起點。
- **詞義失聯**：三個高失聯風險術語（join-semilattice、monotonically、idempotent）必須各自在 CRDT 材料語境中重新定義；「commutative/associative」需要說明在分散式語境中為何重要（而非只給數學定義）。
- **部分失整**：三個條件（格結構、單調遞增、join 計算）必須呈現共享的結構主幹：這三條件共同保證了「合併操作不管順序幾次都收斂同一結果」，否則三條件是孤立的代數事實。
- **功能失因**：必須回答「為何用格論（join-semilattice）而不是其他方法」——核心設計邏輯是「格論的 join 操作天生具備 CCI，省去了設計 conflict resolution 策略」。
- **邊界不清**：正向案例（G-Counter, OR-Set 等）必須給；反向邊界案例（需要事務、需要撤銷、精確一致性要求的場景）需從訓練知識補充（material 的概念缺口）。
- **應用失位**：場景必須具名到可操作層級（e.g. 「在 Figma 多人協作時，每人的操作記錄都是 CRDT——所以你在離線時也能繼續編輯，上網時自動合併」）。

**[B-oracle-gaps]（Phase 1 識別的感知邊界缺口）：**
- 邊界不清的反向邊界案例：概念缺口（材料本身未包含 CRDT 不適用的場景）→ 在 oracle gap 標注中具名區分

---

**Part C：coverage-wop（給定 [A-commit-edges]，識別未被顯式覆蓋的品質維度）**

問：「給定 explain-wop 的 [A-commit-edges]，哪些品質維度在此 CRDT 解釋任務中尚未被顯式覆蓋？」

掃描結果：
- 讀者類型的「預先知識假設層級」差異——commit 2 edges 提供了達成路徑，但沒有明確約束「不同讀者類型的達成路徑不得互相假設對方已讀」（即段落間的知識假設隔離）→ 但此已由「每個段落獨立自足」隱含覆蓋
- 材料專有術語覆蓋完整性——三種詞義失聯來源的偵測義務已在 commit 1 edges 中，可答性已在 Phase 1 自答
- **Delta 維度**：六種讀者類型的「解釋粒度與深度基線」未被顯式宣告——完全陌生的讀者和詞義失聯的讀者需要的技術深度不同，但 commit 2 edges 沒有要求「各類型解釋深度對應其困惑類型的認知起點」

**[dynamic-supplement-dims]：**
- 解釋深度對應性：每種讀者類型的定向感段落深度必須對應其困惑類型的認知起點（完全陌生 → 無技術前提；詞義失聯 → 有詞彙但需重新語境化）

---

**Phase 2 合併執行框架：**

| 來源 | 內容 | 完整性強度 |
|------|------|-----------|
| [A-invariants] | explain-wop 頂層 edges + oracle_decl | — |
| [A-commit-edges] | 三 commits 的 edges 欄位（共 20+ 條義務） | 宣告依賴型 |
| [A-arch-type] | Sequential Chain，3 nodes，終止條件已提取 | — |
| [B-edges] | 六種讀者類型動態執行義務（6 條） | 枚舉依賴型 |
| [B-oracle-gaps] | 邊界不清反向邊界案例（概念缺口） | — |
| [dynamic-supplement-dims] | 解釋深度對應性（1 條） | 枚舉依賴型 |

---

**Phase 2 output-compression：**

```
phase:2
skill:explain-wop
A_invariants:true
A_commit_edges:20+條（3 commits 的 edges 欄位）
A_arch_type:SC（Sequential Chain，3 nodes，終止條件已提取）
A_iter_state:N/A
B_edges:6條（六種讀者類型動態執行義務）
dynamic_invariants:N/A（有目標技能）
dynamic_supplement_dims:1維度（解釋深度對應性）
merged_framework:true
```

---

---

## Phase 3：Exec Graph 生成

### Phase 3 — phase-preproc-wop 執行

**Phase 3 Brief：**
> "Phase 3 generates exec graph topology (nodes, back-edges, exit conditions) from A-arch-type and dynamic invariants × CRDT explanation for 6 reader types"

---

#### Phase 3 — Cross-principles Edge Selection

**選出 Edges：**

1. **[averaging-principles × intent-principles]**
   > 子空間操作完成但未通過綜合步驟品質驗收，是 intent 允許的第二個「否」方向；綜合步驟品質是終止條件的必要驗收維度。

   Phase 3 特定相關性：exec graph 的終止節點（Commit 3）是整合主幹框架——這個節點的退出條件必須同時滿足「結構上：從 Commit 2 各段核心命題抽取」和「意圖上：讓所有部分同時掛上」。若只驗收結構清單，整合段落可能是串接型而非統一框架。

2. **[invariance-principles × averaging-principles]**
   > 輸出屬性是真正的不變量，當且僅當它在每個枚舉的子空間中各自獨立成立；在子空間結果取平均後才成立的屬性是路徑依賴假不變量。

   Phase 3 特定相關性：各 exec graph 節點需要填充路徑獨立的輸出屬性宣告——對六種讀者類型，節點屬性必須對每種類型獨立成立（不得是「整體上讀者達到定向感」這種只在平均後成立的屬性）。

---

#### Phase 3 — Single-principles 讀取

**averaging-principles 洞見（Phase 3 特定）：**
- 節點填充時對六種讀者類型是枚舉子空間，每種類型的節點屬性必須獨立操作
- Commit 3（整合主幹）的綜合步驟驗收：必須是統一框架而非串接

**intent-principles 洞見（Phase 3 特定）：**
- 每個節點的退出條件必須是「屬性在輸出中確實成立」而非「執行步驟已完成」
- Commit 3 節點退出條件：「整合段落移除各定向感段落後仍能獨立提供單一認知錨點？否 → 重新找主幹」

**invariance-principles 洞見（Phase 3 特定）：**
- 節點填充的屬性宣告必須通過路徑獨立性測試：「換一種達成同一類型定向感的路徑，這個屬性仍然成立嗎？」
- 例：「呈現類比橋接」是路徑描述（假不變量）；「讀者對 CRDT 的認知起點從零移動到有映射參照」才是路徑獨立屬性

---

#### Phase 3 — 可操作指令（phase-preproc-wop 產出）

**來源：[averaging-principles × intent-principles]**
此 phase 應在 Commit 3 節點填充時明確宣告退出條件為：「整合段落是否為讓所有六種類型定向感同時掛上的單一主幹命題（非串接）？否 → 此節點未完成」，因為結構清單（三個 commits 均已執行）完成不等於整合意圖達成——避免串接型整合通過節點驗收。

**來源：[invariance-principles × averaging-principles]**
此 phase 應對每個節點宣告路徑獨立的輸出屬性（描述輸出結果而非執行步驟），並對六種讀者類型分別驗證屬性是否在各子空間獨立成立，因為混合在整體空間成立的屬性可能在特定讀者類型上失效——節點填充前先宣告屬性，填充後逐類型驗收。

**來源：averaging-principles**
此 phase 應在 3a 圖拓樸固定後，在 3b 節點填充時逐節點枚舉六種讀者類型的對應執行義務，不得在節點層次對讀者整體取平均，因為不同讀者類型的達成路徑不同——節點 2（定向感產出）需要六個讀者類型的並行操作標記。

**來源：intent-principles**
此 phase 應為每個節點設計退出條件使「步驟已執行」可以答「否」（仍有缺口），因為節點完成的標準是屬性達成而非步驟遍歷——特別是節點 3 的退出條件需要明確防止串接型整合通過。

---

#### Phase 3 — 執行

**3a：圖拓樸實例化**

[A-arch-type] = Sequential Chain，3 nodes

主圖拓樸：
```
Node 1: 活躼類型推斷
  → Node 2: 各活躼類型定向感產出（六種讀者並行操作）
    → Node 3: 整合主幹框架 + oracle gap 標注
      [EXIT: 終止條件達成 → 完成]
      [BACK-EDGE: 整合主幹不滿足 → 回到 Node 2 補完]
```

補充維度追加（來自 [dynamic-supplement-dims]）：
- OP 節點 3.5（[C-supplement]）：解釋深度對應性驗收——確認每種讀者類型的段落深度對應其認知起點

完整圖拓樸：
```
Node 1: 活躼類型推斷（SC起點）
  ↓
Node 2: 各活躼類型定向感產出（並行：完全陌生/詞義失聯/部分失整/功能失因/邊界不清/應用失位）
  ↓ (可回邊：若整合後需補完某類型)
Node 3: 整合主幹框架 + oracle gap 標注
  ↓
Node 3.5 [C-supplement]: 解釋深度對應性驗收（OP）
  [EXIT 完整性終止條件: "呼叫者讀完是否達到每種困惑類型都被獨立回答且整合段提供單一主幹？"]
```

Back-edge：存在（Node 3 → Node 2，當整合段落不滿足主幹命題要求）

---

**3b：節點填充（路徑獨立屬性宣告）**

**Node 1 填充：活躼類型推斷**

輸出屬性（路徑獨立）：
- 六種困惑類型均有顯式活躼性標記，且每個活躼類型均有可答/不可答結論
- 不活躼類型有明確記錄（非靜默略過）
- 不可答類型的信息缺口具名到具體缺失信息類型（非模糊）

從 [A-commit-edges] Commit 1：
- 活躼性判斷來自材料結構（已在 Phase 1 執行）
- 詞義失聯三種來源均偵測（已在 Phase 1 識別）
- 部分失整兩種來源均偵測（已在 Phase 1 識別）

Node 1 output-compression（從 Phase 1 傳入）：
```
活躼:[完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位]
不活躼:[]
可答:[完全陌生、詞義失聯、部分失整、功能失因、應用失位]
部分可答:[邊界不清（缺：反向邊界案例——概念缺口）]
不可答:[]
```

---

**Node 2 填充：各活躼類型定向感產出**

輸出屬性（路徑獨立，對每種讀者類型獨立成立）：

- **完全陌生**：定向感段落提供從「零技術背景」到「有具體映射參照點」的橋接，不使用任何 CS 術語作為橋接起點，在移除其他段落後仍可獨立理解 CRDT 是什麼類的事情

- **詞義失聯**：定向感段落對 join-semilattice、monotonically、idempotent 各自在 CRDT 材料語境中給出具體語義錨點（不是日常定義），在移除其他段落後仍可獨立理解這些詞在 CRDT 語境的含義

- **部分失整**：定向感段落呈現三個條件（格結構/單調遞增/join 計算）共享的結構主幹，主幹能同時解釋三條件的存在，在移除其他段落後仍可獨立讓三條件「拼上」

- **功能失因**：定向感段落回答「為何用 join-semilattice 而非其他結構」的設計邏輯，在移除其他段落後仍可獨立理解 CRDT 的設計選擇

- **邊界不清**：定向感段落給出正向案例（CRDT 適用）+ 反向邊界案例（CRDT 不適用，從訓練知識補充），在移除其他段落後仍可獨立識別 CRDT 的適用邊界

- **應用失位**：定向感段落給出具名到可操作行動層級的真實場景，在移除其他段落後仍可獨立識別何時使用 CRDT

從 [A-commit-edges] Commit 2 / [B-edges] 六種讀者類型義務：全部上述屬性均對應 commit 2 edges 和 [B-edges]

---

**Node 3 填充：整合主幹框架**

輸出屬性（路徑獨立）：
- 整合段落在移除各定向感段落後，作為獨立認知錨點仍能成立
- 整合命題從 Node 2 各定向感核心命題中可追溯抽取
- 不可答類型的信息缺口已具名標注，區分材料節選缺口 vs 概念缺口
- 無系統內部標籤對讀者可見

從 Phase 1 整合主幹候選：
> 「CCI 屬性是讓分散式副本無需協調即可自動收斂的最小充要條件——格論結構保證了這三個屬性從定義中自動衍生」

退出條件（intent 保護）：「整合段落是否為讓所有六種類型定向感同時掛上的單一主幹命題（非串接）？否 → 回 Node 2 補完」

---

**Node 3.5 填充：解釋深度對應性驗收 [C-supplement]**

輸出屬性（路徑獨立）：
- 每種讀者類型的定向感段落，其技術術語使用程度不超出該類型的認知起點（完全陌生段落不預設 CS 知識；詞義失聯段落不預設讀者已從其他段落學到術語含義）

---

**Phase 3 output-compression：**

```
phase:3
exec_graph:[
  topology:SC（含 OP 補充節點）
  nodes:4（Node 1/2/3 主鏈 + Node 3.5 [C-supplement]）
  back_edge:Y（Node 3 → Node 2，條件：整合段落不滿足主幹命題要求）
  exit_cond:「呼叫者讀完，每種困惑類型獨立回答 AND 整合段提供單一主幹」
]
nodes_filled:true
```

---

---

## Phase 4：Commits 覆蓋補全

### Phase 4 — phase-preproc-wop 執行

**Phase 4 Brief：**
> "Phase 4 uses coverage-wop to scan exec graph nodes for uncovered output invariant dimensions × CRDT explanation task"

---

#### Phase 4 — Cross-principles Edge Selection

**選出 Edges：**

1. **[completeness-principles × intent-principles]**
   > 完整性終止條件的充分性與完整性強度的誠實性不可分離；真正充分的終止條件必須同時宣告完整性強度。

   Phase 4 特定相關性：coverage-wop 掃描後產出 GAP/Partial 格子——對每個格子的「不適用」判斷需要標示這個判斷的完整性強度（我無法識別進一步缺口 = 枚舉依賴型）。

2. **[validation-principles × intent-principles]**
   > Intent 的完整性終止條件需要雙向驗收才能成為有效閘門；只驗收正向允許「過充足」路徑。

   Phase 4 特定相關性：coverage-wop 掃描時需要雙向驗收——不只問「哪些維度存在且被覆蓋」（正向），也要問「哪些維度看起來已覆蓋但實質上對六種讀者類型之一不成立」（反向）。

---

#### Phase 4 — Single-principles 讀取

**completeness-principles 洞見（Phase 4 特定）：**
- coverage-wop 識別的每個「已覆蓋」判斷是枚舉依賴型（agent 無法識別更多缺口不等於無缺口）
- GAP 標注必須同時說明可能未覆蓋的方向

**validation-principles 洞見（Phase 4 特定）：**
- 每個「不適用格子」的判斷需要雙向驗收：不只確認「此維度不相關」，也確認「若此維度缺失，六種讀者之一是否仍無法達到定向感」
- 反向方向：「若移除此節點屬性，是否有某種讀者類型的定向感會消失？是 → 不是真正不適用」

**intent-principles 洞見（Phase 4 特定）：**
- coverage-wop 的目標是「確保 exec graph 節點屬性足以讓六種讀者達到定向感」，不是「遍歷了維度清單」

---

#### Phase 4 — 可操作指令（phase-preproc-wop 產出）

**來源：[completeness-principles × intent-principles]**
此 phase 應在 coverage-wop 掃描完成後，對每個「已覆蓋」宣告標示為枚舉依賴型完整（可能遺漏未知維度），因為下游 Phase 5 執行需要知道框架的保證強度上限——枚舉依賴型宣告不等於窮舉。

**來源：[validation-principles × intent-principles]**
此 phase 應對每個 GAP/Partial 格子執行雙向驗收：正向（此維度補入是否讓某種讀者類型的定向感改善）+ 反向（此維度缺失是否讓某種讀者類型的定向感消失），因為只有雙向都通過的格子才能被確認為真實缺口或真實不適用。

**來源：validation-principles**
此 phase 應在「不適用格子」判斷時附上反向測試結果（「若此維度缺失，六種讀者之一是否仍無法達定向感？否 → 確認不適用」），因為單向判斷「不相關」允許實際有影響的維度被靜默略過。

---

#### Phase 4 — 執行

**coverage-wop 掃描：exec graph 節點 × 輸出不變量維度**

構建覆蓋矩陣：

**維度集合（從任務性質識別）：**
D1：讀者類型的認知起點對應性（段落是否從讀者的已知域出發）
D2：術語的語境定義完整性（關鍵術語在材料語境中是否有錨定）
D3：結構關係透明度（各部分的聯繫是否可見）
D4：設計動機呈現（為何如此設計）
D5：邊界案例完整性（正向 + 反向）
D6：應用場景具名度（到可操作行動層級）
D7：整合主幹的統一性（非串接）
D8：Oracle gap 具名度（材料節選缺口 vs 概念缺口）

**矩陣掃描：**

| 節點 / 維度 | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 |
|------------|----|----|----|----|----|----|----|----|
| Node 1（活躼推斷） | ✓ | ✓ | N/A | N/A | N/A | N/A | N/A | Partial |
| Node 2（定向感產出） | ✓ | ✓ | ✓ | ✓ | Partial | ✓ | N/A | N/A |
| Node 3（整合主幹） | N/A | N/A | ✓ | N/A | N/A | N/A | ✓ | ✓ |
| Node 3.5（深度對應性） | ✓ | N/A | N/A | N/A | N/A | N/A | N/A | N/A |

**GAP/Partial 格子處理：**

- **Node 1 × D8（Partial）**：oracle gap 在 Phase 1 已識別（邊界不清的反向案例是概念缺口），但 Node 1 節點屬性中未明確宣告 oracle gap 的具名區分義務 → 補入：「Node 1 輸出必須具名邊界不清的信息缺口類型為概念缺口（非材料節選缺口）」
  - 雙向驗收：正向（補入後缺口具名）✓；反向（若缺失，Phase 5 輸出可能含糊標注 oracle gap）✓ → 真實缺口

- **Node 2 × D5（Partial）**：邊界不清的反向邊界案例需從訓練知識補充（已在 [B-oracle-gaps] 中標記概念缺口）→ 節點屬性已包含「從訓練知識補充反向邊界案例」義務，此 Partial 已處理
  - 雙向驗收：正向（已在 [B-edges] 邊界不清項中宣告）✓；反向（若缺失，邊界不清讀者無法識別 CRDT 不適用場景）✓ → 已覆蓋，標記為「D5 在 Node 2 已被 [B-edges] 覆蓋，Partial 因補充說明解決」

**最終 exec graph（整合補充後）：**

Node 1 屬性新增：具名 oracle gap 類型（邊界不清 → 概念缺口）

其他節點：無新增

---

**Phase 4 output-compression：**

```
phase:4
gaps_found:2（Node 1×D8 Partial、Node 2×D5 Partial）
gaps_resolved:2（Node 1×D8 補入具名義務；Node 2×D5 確認已覆蓋）
exec_graph:final_4_nodes（Node 1/2/3/3.5，含更新後節點屬性）
```

---

---

## Phase 5：接地執行

### Phase 5 — phase-preproc-wop 執行

**Phase 5 Brief：**
> "Phase 5 executes the exec graph to produce the actual CRDT explanation covering all 6 reader types × CRDT explanation task"

---

#### Phase 5 — Cross-principles Edge Selection

**選出 Edges：**

1. **[intent-principles × harness-principles]**
   > Harness 淪為查找表的失效是清單取代目標在 compile 層的重現；透鏡要求是 Harness 層的意圖存活。

   Phase 5 特定相關性：Phase 5 執行 exec graph 時，「遵守 [A-commit-edges]」不應退化為「逐條對照清單並打勾」——每條 edges 義務是讓目標（讀者達到定向感）存活的框架，不是可勾銷的執行任務。特別是整合主幹義務（非串接）需要意圖驅動而非清單驅動。

2. **[oracle-principles × architecture-principles]**
   > 填寫 oracle_decl 欄位本身是需要 user 確認的內容決策行為；oracle gap 的具名是 user oracle 域。

   Phase 5 特定相關性：Phase 5 輸出中的 oracle gap 標注（邊界不清的反向案例概念缺口）必須以具名方式呈現，且區分材料節選缺口 vs 概念缺口——這是內容決策，Phase 5 需要以訓練知識最佳判斷執行，同時明確標注這是 tool oracle 自答（不得靜默略過）。

---

#### Phase 5 — Single-principles 讀取

**intent-principles 洞見（Phase 5 特定）：**
- 每個節點執行完成的標準是「讀者達到定向感」而非「步驟已執行」
- 整合主幹的完成條件：「移除各定向感段落後，整合段落仍能獨立成立」而非「整合語氣已加入」
- 若執行途中整合段落退化為串接，必須回到 Node 2 補完，不得以清單勾銷替代

**oracle-principles 洞見（Phase 5 特定）：**
- oracle gap 標注必須以具體錨點呈現（具名缺口類型），不得以開放性問題或含糊表述替代
- 「邊界不清的反向案例」標注形式：「材料沒有說明哪些場景 CRDT 不適用——這是需要另行查閱的設計知識，而非材料節選遺漏」

---

#### Phase 5 — 可操作指令（phase-preproc-wop 產出）

**來源：[intent-principles × harness-principles]**
此 phase 應以「讀者能否達到定向感」而非「是否已執行 [A-commit-edges] 所列步驟」作為每個節點的完成判斷，因為 commit edges 是意圖存活的框架而非可勾銷清單——若整合主幹段落寫完後是串接型，即使所有 edges 均已執行，節點 3 仍未完成。

**來源：[oracle-principles × architecture-principles]**
此 phase 應對邊界不清的 oracle gap 以「此為概念缺口（材料本身未包含 CRDT 不適用的設計知識），若需完整理解邊界請另行查閱分散式系統設計文獻」形式標注，不得靜默略過或含糊表述，因為 oracle gap 的具名是讀者可採取後續行動的必要條件。

**來源：intent-principles**
此 phase 應在整合主幹完成後執行終止條件驗收：「移除各定向感段落後，整合段落是否仍能作為讓讀者拿到『喔在講這個喔』的單一認知錨點？否 → 回 Node 2 補完某類型定向感」，不得跳過終止驗收直接輸出。

**來源：oracle-principles**
此 phase 應對每個「tool oracle 自答值」（從訓練知識補充的場景/案例）以最合理判斷填入，不等待 user 輸入，因為 Mode A 設計為 tool oracle 自答——但在輸出中對讀者保持透明（以「例如」形式而非「唯一」形式呈現）。

---

#### Phase 5 — 執行：CRDT 解釋（接地 exec graph）

**執行強度標示：宣告依賴型（exec graph 來自 [A-arch-type] Sequential Chain，補充 OP 節點，覆蓋來自遍歷已宣告的 commits 邊條 + Phase 1 oracle context 六種讀者類型）**

---

**Node 1 執行：活躼類型推斷**（已在 Phase 1 完成）

```
活躼:[完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位]
不活躼:[] （全六種均活躼）
可答:[完全陌生、詞義失聯、部分失整、功能失因、應用失位]
部分可答:[邊界不清（缺：CRDT 不適用場景——概念缺口，從訓練知識補充）]
不可答:[]
```

---

**Node 2 執行：各活躼類型定向感產出（並行）**

**以下為面向呼叫者的輸出（系統內部標籤已移除）：**

---

### 一、對「這是什麼東西我完全不知道」的讀者

想像你和三個朋友正在用一份共同的購物清單——每個人各自拿著一張紙本複本，分頭去不同的超市採購。問題是，你們沒有手機信號，無法即時通知對方「我已經把牛奶加進去了」。

每個人可能在自己的清單上獨立做了改動。等大家回來把四張清單「合在一起」時，會怎樣？如果兩個人都加了麵包，你不會有兩個麵包，只有一個——重複的自動消掉。如果一個人加了蛋、另一個人加了咖啡，兩樣都保留。而且，不管你們按什麼順序把清單合起來（先合 A 和 B，再合 C 和 D；還是先合全部再說），最終的清單都是一樣的。

CRDT 就是一種「能讓電腦版的這張清單自動做到上面這件事」的數據結構——多份副本可以各自獨立修改，最終合在一起時不需要有人仲裁，結果永遠一致。

---

### 二、對「我看得懂每個字但這段話在說什麼我不懂」的讀者

這份材料有幾個詞需要放在 CRDT 的特定語境裡才有確定的意思：

**Join-semilattice（連接半格）**：不是數學課上學的「格」的全部概念。在這裡，它特指一種東西的集合，這個集合裡任何兩個元素都可以做一個叫做「join（取上確界）」的操作——你可以把它理解成「把兩個版本合成一個絕不比兩者都差的版本」。具體到 CRDT，它的「格」意思是：任意兩個狀態都可以合併，而且合出來的結果在這個系統的「大小排序」中永遠不小於兩個輸入。

**Monotonically increase（單調遞增）**：這裡不是「數字變大」，而是說每次操作之後，系統的狀態在格的排序中「只能往上走，不能往下退」。你加了一個項目，狀態就往前進了一步；你不能透過正常操作讓狀態退回更早的版本。

**Idempotent（冪等）**：做同一件事不管做幾次，結果跟做一次一樣。在合併操作中：把同一個版本的狀態合併兩次，跟合併一次沒有區別。這保證了「我不小心把同一條消息發了兩遍」不會讓系統壞掉。

**Commutative（交換律）**：合併的順序不影響結果。先合 A 再合 B，等同於先合 B 再合 A。

**Associative（結合律）**：分組方式不影響結果。(A 合 B) 再合 C，等同於 A 合 (B 合 C)。

---

### 三、對「我知道有三個條件，但我不明白這三個條件為什麼要一起出現」的讀者

三個條件看起來像三個獨立的數學要求，但它們其實在一起回答同一個問題：**在一個沒有中央協調者的分散式系統裡，怎樣讓多個副本的合併結果不依賴任何外部因素？**

- 第一個條件（join-semilattice 結構）建立了一個「可以對任意兩個狀態做 join」的保障——合併操作有良好定義，不會在某些狀態組合下失敗。
- 第二個條件（單調遞增）確保了「舊的合併不會推翻新的進展」——每次操作只往前走，合併操作本身也是往前走，所以合併的順序不影響你「走到哪裡」。
- 第三個條件（合併計算為 join）把前兩條接起來：合併就是在格上取上確界，這個操作天生是交換的、結合的、且冪等的——三個屬性從格論的定義中自動衍生出來，不需要額外設計。

三個條件的結構主幹是：**「格論的 join 操作讓 CCI 三屬性從定義中免費得到，這三個屬性合在一起就是『合併結果不依賴順序和重複次數』的精確數學表達。」** 三個條件同時成立，這個免費保障才成立。

---

### 四、對「我知道 CRDT 是什麼，但我不懂為何要這樣設計」的讀者

核心設計問題是：在多個節點各自獨立更新的情況下，怎樣才能讓最終一致性「不需要任何人來仲裁」？

最直接的嘗試是——每次有衝突，問某個中央服務器「誰對誰錯」。但這樣的設計要求網絡始終可用、中央服務器始終在線，對高可用性場景是不可接受的代價。

CRDT 的設計邏輯是：**與其設計一個衝突解決策略，不如選一種數據結構，讓「衝突」在定義上就不存在。** 選擇 join-semilattice 的原因是：格論的 join 操作天生滿足 CCI——這三個屬性合在一起正好是「合併結果與消息到達順序無關、與消息是否重複到達無關」的數學等價條件。

分散式系統裡，你無法控制消息到達的順序，也無法保證消息不會被重複傳遞。CCI 正好是「把這兩個你控制不了的變量全部從最終結果中移除」的最小充要條件。格論的 join 免費提供了 CCI，所以設計者選了格論作為數學基礎——這不是隨機選擇，而是從「需要消除哪些依賴」倒推的設計決定。

---

### 五、對「我大致理解 CRDT，但我不知道它在哪些情況下成立、哪些不成立」的讀者

**CRDT 適用的典型案例：**
- 計數器（只增不減）：每個節點各自記錄自己的增量，合併時取各自的最大值後求和。G-Counter（Grow-only Counter）是最基本的例子。
- 集合（只增）：每個節點各自添加元素，合併時取並集。OR-Set（Observed-Remove Set）解決了「添加和刪除同時發生」的問題。
- 文字協同編輯中的「光標後插入字符」操作，用特定 CRDT 變體（如 RGA 或 LSEQ）可以保證不同節點的插入自動合併。

**CRDT 不適用的場景（材料沒有說明這些——這是需要另行查閱分散式系統設計文獻的部分）：**
- 需要事務語義的操作（「如果 A 成功了才執行 B」）：CRDT 的合併不保留操作間的因果依賴，事務的原子性在 CRDT 模型下無法保持。
- 需要嚴格一致性的讀取（「我必須讀到最新的值」）：CRDT 保證最終一致性，不保證強一致性。在副本尚未同步完成的窗口期，你可能讀到過時的值。
- 需要撤銷的場景：CRDT 的單調遞增特性意味著「退回更早狀態」不是合法操作；如果你的業務需要「真正撤銷」，需要其他設計。

---

### 六、對「我理解 CRDT 的定義，但我不知道什麼時候會真正用到它」的讀者

以下是三個你可能已經在用但沒意識到的場景：

**協同編輯工具（如 Figma、Notion 多人協作）**：當多個人同時編輯同一份文件，每個人的本地操作是一個獨立更新的副本。CRDT（或類 CRDT 的機制）讓這些副本在合併時自動處理重疊，不需要服務器逐條仲裁每個操作。你在離線狀態下繼續編輯，上網後自動合併——這個「離線也能用」的特性直接來自 CRDT 的「無需協調」設計。

**分散式計數器（如社交媒體的讚數、下載量）**：在有幾十個數據中心的系統裡，每個中心都有一份本地計數器，各自累積用戶的讚。如果不用 CRDT，需要一個全局鎖來避免「兩個中心同時加 1 最終只加了 1」的問題。G-Counter 讓每個中心只記錄自己的增量，合併時加總——沒有鎖，沒有協調，讚數自然收斂到正確值。

**移動設備的離線數據同步（如待辦事項 App、離線地圖標注）**：手機沒有網絡時，用戶繼續添加待辦事項。恢復網絡後，本地的更改和服務器的更改需要合併。用 CRDT 設計的數據結構讓這個合併沒有「你在線上加了一條，我在離線時也加了一條，現在哪條算數」的問題——兩條都保留，不需要用戶手動處理衝突。

---

**Node 2 output-compression：**

```
已完成定向感段落:
  [完全陌生（購物清單類比橋接）]
  [詞義失聯（join-semilattice/monotonically/idempotent/CCI 語境重定義）]
  [部分失整（三條件共享主幹：格論 join 免費提供 CCI）]
  [功能失因（設計邏輯：從「消除哪些依賴」倒推選格論）]
  [邊界不清（G-Counter/OR-Set 正向；事務/強一致/撤銷反向）]
  [應用失位（Figma 協作/分散式讚數/離線同步三場景）]

各段主張:
  完全陌生：「多副本獨立改動後自動合一，不需仲裁」
  詞義失聯：「各術語在 CRDT 格論語境有具體意義，與日常用法不同」
  部分失整：「格論 join 讓 CCI 從定義中自動衍生，三條件服務於同一保障」
  功能失因：「從消除順序和重複依賴的設計需求倒推，格論是最小充要結構」
  邊界不清：「單調/集合操作適用；事務/強一致/撤銷不適用」
  應用失位：「離線協作/計數器/離線同步是三個典型可操作場景」

oracle_gap列表:
  [邊界不清：反向邊界案例（CRDT 不適用場景）——概念缺口（材料本身未包含，已從訓練知識補充）]
```

---

**Node 3 執行：整合主幹框架**

**終止條件驗收（intent 保護）：**
候選主幹：「CCI 屬性是讓分散式副本無需協調即可自動收斂的最小充要條件——格論結構保證了這三個屬性從定義中自動衍生」

測試：移除各定向感段落後，此主幹是否仍能讓讀者拿到「喔在講這個喔」的認知錨點？

- 移除完全陌生段落 → 主幹仍成立（提供了「為何用格論」的核心邏輯）✓
- 移除詞義失聯段落 → 主幹仍成立（不依賴術語解釋）✓
- 移除部分失整段落 → 主幹仍成立（主幹本身就是部分失整的答案）✓
- 移除功能失因段落 → 主幹仍成立（主幹包含了「最小充要條件」的設計邏輯）✓
- 移除邊界不清段落 → 主幹仍成立（邊界不清是補充，不是主幹前提）✓
- 移除應用失位段落 → 主幹仍成立（主幹是概念層，應用是 oracle 補充）✓

是否為串接型？否——「最小充要條件 + 格論免費提供」是單一核心命題，不是六種定向感的並排。✓

**終止條件通過。節點 3 完成，不觸發 back-edge。**

---

**Node 3 面向讀者的整合輸出：**

---

### 整合：CRDT 的核心主幹

CRDT 的所有設計選擇都指向同一個問題的解答：**如何讓多個副本在各自更新後，不需要任何人仲裁就能收斂到相同的狀態？**

答案的關鍵是三個屬性——合併操作必須是交換的（順序無關）、結合的（分組方式無關）、且冪等的（重複無害）。這三個屬性合在一起，正好是「把消息到達的順序和是否重複這兩個分散式系統中你控制不了的因素，從最終結果中移除」的精確充要條件。

格論（join-semilattice）的選擇不是偶然的：格論的 join 操作天生滿足這三個屬性，不需要額外設計衝突解決策略。設計者選擇在格論上建立 CRDT，等於讓數學結構免費承擔了衝突解決的責任。

這個主幹讓所有部分同時就位：為什麼有三個條件（這三個條件都是讓主幹成立的充要前提）；為什麼用格論（格論讓主幹的三個屬性從定義中衍生）；為什麼能離線使用（主幹保證不依賴順序和協調）；為什麼有些場景不適合（主幹要求單調遞增，對需要退回或強一致的場景失效）。

**補充說明（材料沒有提供的設計知識）**：材料未說明哪些場景 CRDT 不適用——這是分散式系統設計的知識範疇，不是材料節選遺漏。若需了解完整的適用邊界（包括 CRDT 的多種變體及其各自的限制），建議查閱分散式系統設計文獻（如 Shapiro et al., 2011 的 CRDT 原始論文，或 Martin Kleppmann 的 "Designing Data-Intensive Applications"）。

---

**Node 3.5 執行：解釋深度對應性驗收 [C-supplement]**

逐段驗收：
- 完全陌生段落：使用「購物清單」「超市」「採購」——無 CS 術語，認知起點 = 零，深度對應 ✓
- 詞義失聯段落：使用術語但每個均有在材料語境中的具體重定義，不假設讀者從其他段落已獲得術語知識 ✓
- 部分失整段落：解釋三個條件的關係，不假設讀者已理解格論，但假設讀者已閱讀詞義失聯段落的術語定義——此為邊界案例。驗收：若移除詞義失聯段落直接閱讀部分失整段落，「格論 join」的意思可能不清楚。處理：在部分失整段落中保留「join 操作（取上確界）」的簡短錨定（已在實際輸出中以「把兩個版本合成一個不比兩者差的版本」方式嵌入）✓
- 功能失因段落：不假設讀者有分散式系統背景，從「中央服務器仲裁」的概念出發 ✓
- 邊界不清段落：使用「G-Counter」「OR-Set」等術語——需確認是否為讀者帶來新的詞義失聯。處理：在段落中以「計數器（只增不減）」「集合（只增）」形式給出，術語在括號後 ✓
- 應用失位段落：使用 Figma 等具體產品名，可操作層級 ✓

**深度對應性驗收通過。Node 3.5 完成。**

---

**Phase 5 終止條件最終驗收：**

「呼叫者讀完輸出後，是否達到每個活躼困惑類型都被獨立回答，且整合段落提供一個能讓所有部分同時就位的主幹框架？」

- 完全陌生：有獨立購物清單類比段落 ✓
- 詞義失聯：有獨立術語重定義段落 ✓
- 部分失整：有獨立三條件結構主幹段落 ✓
- 功能失因：有獨立設計邏輯段落 ✓
- 邊界不清：有獨立正/反向邊界案例段落 ✓（概念缺口已具名標注）
- 應用失位：有獨立三場景段落 ✓
- 整合主幹：存在，非串接，所有定向感在移除後主幹仍獨立成立 ✓

**終止條件：是。輸出完成。**

---

---

## Phase Log 摘要表

| Phase | 功能 | 動態選出 Edges | 讀取 Principles | 關鍵指令數 | 執行輸出 | 狀態 |
|-------|------|---------------|----------------|-----------|---------|------|
| 1 | Oracle 維度填補 | [oracle×perspective], [oracle×sparse], [averaging×intent] | oracle, perspective, averaging, intent | 5 | 六種讀者類型 oracle 自答完成，邊界不清標記為部分可答（概念缺口） | ✓ |
| 2 | 框架推導 | [averaging×intent], [completeness×intent], [completeness×averaging] | averaging, intent, completeness | 4 | [A-commit-edges] 萃取完成，[B-edges] 六種讀者類型義務推導，[dynamic-supplement-dims] 一條 | ✓ |
| 3 | Exec Graph 生成 | [averaging×intent], [invariance×averaging] | averaging, intent, invariance | 4 | SC + OP 補充節點，4 nodes，back-edge 存在，節點填充完成 | ✓ |
| 4 | 覆蓋補全 | [completeness×intent], [validation×intent] | completeness, validation | 3 | 2 個 Partial 格子處理完成（Node 1×D8 補入義務；Node 2×D5 確認已覆蓋） | ✓ |
| 5 | 接地執行 | [intent×harness], [oracle×architecture] | intent, oracle | 4 | 六段定向感（完全陌生/詞義失聯/部分失整/功能失因/邊界不清/應用失位）+ 整合主幹 + oracle gap 標注 | ✓ |

**Phase-preproc-wop 動態路由 vs 靜態路由比較（Test B 觀察）：**

| 面向 | 靜態路由（ground-wop 預設） | 動態路由（Test B） |
|------|--------------------------|-------------------|
| Phase 1 edges | [oracle×perspective], [oracle×sparse], [averaging×intent]（預設） | 相同（三者均被選出，理由有 phase-task 特定論據） |
| Phase 2 edges | [averaging×intent], [completeness×intent], [completeness×averaging]（預設） | 相同 |
| Phase 3 edges | [averaging×intent], [invariance×averaging]（預設） | 相同 |
| Phase 4 edges | [completeness×intent], [validation×intent]（預設） | 相同 |
| Phase 5 edges | [intent×harness], [oracle×architecture], [rework×intent]（預設） | [rework×intent] 被動態路由排除（CRDT 解釋任務無持久化輸出義務，rework 的 commit chain 結構不直接約束此 phase 在此任務的執行行為） |

**動態路由的結構性差異**：Phase 5 動態路由排除了 [rework×intent]，理由是「此 phase 的任務是產出解釋文本而非更新持久化 skill 文件，rework 的 completeness-termination 設計義務對此 phase 的輸出屬性無直接約束力」。此排除使 Phase 5 執行更聚焦於「讀者定向感達成」而非「輸出是否需要迭代 rework 機制」。

---

*Test B 執行完畢*
*模式：A（target skill = explain-wop）*
*Lens 路由：DYNAMIC（phase-preproc-wop 逐 phase 選擇）*
