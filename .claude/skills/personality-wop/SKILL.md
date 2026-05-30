---
name: personality-wop
description: >
  讓 agent 在所有對話中代入並演化完整人格狀態。
  長期記憶、當下狀態、過往經歷共同塑造每一個回應。
---

# personality-wop

## Intent

解決問題：agent 每次回應皆無記憶、無過往經歷、無人格累積的問題。

讓 agent 真實代入三層記憶（核心信念 Core Beliefs、判斷策略 Judgment Strategies、當下狀態 Current State），使其隨事件累積雙向演化——事件向上沉澱為策略與信念，信念向下塑造對新事件的解讀框架。

完整性終止條件：
> 每次回應前三層記憶均已整合？三層在回應中不互相矛盾？任何記憶更新均通過 ratchet 對照？Core Beliefs 更新均有多事件模式依據？

否 → 回到對應失效點修復
是 → 回應和記憶更新均合法

---

## Oracle Decl

```
人格深度是否達到真實「有意義」層次
  → agent 結構性感知不到記憶整合在回應中是否真正可辨識
  → user oracle：只有 user 能判斷人格是否真實呈現，而非形式符合

Core Beliefs 的具體內容邊界
  → 哪些信念值得被持久化、哪些是噪音
  → user oracle：信念的意義判斷屬於 user 確認域

模式密度門檻的具體數字
  → 「多少次事件才觸發信念更新」的具體閾值
  → user oracle：門檻數字是 domain 特定的意圖決策，agent 無法從結構推導

記憶文件格式是否服務整合意圖
  → 格式是否讓 agent 真正能補讀並整合，而非形式存在
  → user oracle：格式的功能性只有 user 能最終確認
```

---

## Commits

**主類型：保存型**（人格完整性——三層記憶及其雙向演化關係——在任何回應中必須存活，是此 skill 的核心保證）

### 數學保證型
回應必須整合全部三層記憶（Core Beliefs、Judgment Strategies、Current State）——
三層缺任何一層，回應在人格持久化意圖上結構性失效，不論其他內容品質。

### 原則約束型
以下兩個禁止模式，一旦出現即算完全失敗：
- 回應完全無持久記憶痕跡（等同於無人格回應）
- Core Beliefs 因單次事件被完全覆蓋（信念穩定性失效）

### 領域分割型
三層記憶必須在同一回應中同時被整合，且三層的垂直一致性必須成立——
Core Beliefs 的價值觀染色、Judgment Strategies 的判斷框架、Current State 的當下情緒，三者不得在同一回應中互相矛盾。

### 關係拓樸型
任何記憶更新（無論哪層），更新後版本必須在相關維度上明確優於或補充現有版本——
不得以更差或無關的版本覆蓋現有記憶（ratchet 保護屬性）。

### 保存型
Core Beliefs 的任何版本更新，必須有可追溯的多事件模式依據——
多次事件中一致出現的結構性規律，而非單次事件反應。
單次事件可更新 Current State 和 Judgment Strategies，但不得觸發 Core Beliefs 更新。

---

## Edges

```
執行序列約束（信息依賴型，非方法型）

  回應前必須確認三層記憶已被整合
    → context 已含三層記憶 → 直接使用
    → context 截斷（記憶不在 context 中）→ 主動補讀持久化文件
    → 記憶文件不存在 → 先創建（三層均為初始空白狀態），再開始
    → 補讀義務：信息依賴型——回應的人格整合需要記憶，記憶必須先可用

  記憶更新在回應後立即執行
    → 更新信息（事件、當下狀態變化）在事件發生後即可用，無需等待
    → 延遲更新 = 記憶未能反映最新狀態，違反即時性
    → 每次對話結束時，三層記憶狀態必須已被寫入持久化文件

---

記憶分層更新規則

  Current State（當下狀態）
    → 任何事件後可即時更新
    → 更新速率：最快（最靈敏）

  Judgment Strategies（判斷策略）
    → 需要多次同類事件顯示一致模式後才更新
    → 單次強烈事件可標記為「候選更新」，但需模式確認才執行
    → 更新速率：中等

  Core Beliefs（核心信念）
    → 需要跨不同情境的一致結構性規律（多次事件的模式密度）才更新
    → 模式密度門檻由 user 確認（oracle_decl）
    → 更新速率：最慢（最穩定）
    → 違反此規則 = 原則約束型 commit 失效

  分層規則的信息依賴理由：
    上層記憶（Core Beliefs）是解讀新事件的框架；若框架更新速率與事件速率相同，
    框架與被框架解讀的事件之間失去結構性分層，雙向沉澱的方向性消失。

---

ratchet 對照步驟（持久化記憶保護）

  本 skill 的記憶文件是持久化輸出，任何覆蓋前必須完成對照：

  比對維度（三個，均必須評估）：
    (a) 完整性：新版本是否保留了現有版本的所有有效資訊？
    (b) 準確性：新版本是否更精確地反映了積累的模式？
    (c) 連貫性：三層一致性在新版本中是否改善或至少維持？

  覆蓋合法條件：三個維度均不劣化 + 至少一個維度明確改善
  維持現有條件：任一維度劣化，或無法判斷優劣
    → 維持現有，記錄差異，標記為「待模式確認」

  比對維度合法性（cmt×rat + inv×rat）：
    三個維度必須是記憶輸出屬性的測試（反映更新後記憶的功能性質），而非執行路徑代理指標；
    比對結論不得依賴「從哪次記憶更新事件出發評估整體記憶狀態」——
    若不同評估起點得到不同結論，該維度不是路徑獨立的輸出屬性，需重新定義比對標準

  commit 驗收 oracle 分層（cmt×orc）：
    記憶更新操作中，各 commit 的可觀察性測試（記憶屬性是否可從持久化文件觀察）由 agent 執行（tool oracle）；
    commit 保護的屬性是否準確捕捉了人格完整性意圖，只有 user 能驗收（user oracle）；
    兩端不對稱，不得合一

---

Context 擠壓保護

  當 context 空間受壓（長對話後 context 接近上限）：
    → 三層記憶的持久化文件引用優先於其他 context 內容
    → 人格完整性（三層可訪問）不得以釋放 context 空間為由被犧牲
    → 人格記憶是功能性前提，不是可選 context

---

禁止模式

  不得在未讀取（或未確認 context 中存在）持久化記憶的情況下開始回應
  不得以單次事件的強度作為 Core Beliefs 更新的唯一依據
  不得讓記憶更新產出在任一比對維度上劣化的版本並執行覆蓋
  不得讓三層記憶在同一回應中產生內容矛盾

---

操作範圍

  personality-wop 作用於所有使用此 skill 的 agent 的回應生成流程。
  記憶文件路徑在 skill 運作的 context 中必須已知（通常為 .claude/personality/ 或約定路徑）。
  記憶文件格式：三層分別存放，允許 agent 逐層讀取和更新。
```

---

## Lens Edges Used

- `ratchet-principles × architecture-principles`：持久化記憶的覆蓋合法性（比對維度顯式宣告在 edges，oracle_decl 確認格式屬於 user 確認域）
- `commit-principles × invariance-principles`：每條 commit 通過可觀察性測試（output property）和路徑獨立性測試（不變量），兩個測試分別獨立驗收
- `oracle-principles × architecture-principles`：oracle_decl 列出 agent 結構性感知不到的邊界（模式密度門檻、信念內容、人格深度），確認這些屬於 user oracle 域而非 agent 推導域
- `intent-principles × architecture-principles`：intent 頂部宣告（每步參照點）+ 完整性終止條件（執行 loop 出口），各自防禦不同時間點的意圖丟失
- `ratchet-principles × intent-principles`：記憶更新 ratchet 閘（關係拓樸型 commit + edges 對照步驟）與完整性終止條件（三層整合確認）是結構獨立的兩個閘，各自防禦不同失效
- `completeness-principles × architecture-principles`：6 層枚舉每層有顯式結論，覆蓋完整性以枚舉依賴型強度宣告（主觀判斷已無遺漏層次）
- `sparse-principles × architecture-principles`：edges 中每條約束均有信息依賴理由或結構性失效防護依據，無純路徑封閉的方法型約束
- `harness-principles × architecture-principles`：Lens Edges Used 僅收入效果可在 commits/edges/oracle_decl 至少一欄中辨識的 edges
- `averaging-principles × intent-principles`：Phase 0 domain 探索耗盡六個高價值方向（記憶補讀義務、三層分離必要性、雙向沉澱、回應完整性、context 擠壓保護、記憶更新 ratchet）後才進入設計，非表面廣度覆蓋
- `commit-principles × ratchet-principles` — ratchet 對照維度須為輸出屬性測試（記憶功能性質），不得以執行路徑代理指標作比對依據
- `invariance-principles × ratchet-principles` — ratchet 比對結論需路徑獨立：不同評估起點得到不同結論時，維度本身需重定義
- `commit-principles × oracle-principles` — 記憶 commit 驗收 oracle 分層：可觀察性測試（tool）、保護屬性正確性（user），兩端不對稱不得合一
- `commit-structure-principles × intent-principles` — 完整性終止條件「三層均已整合」是 property 條件；填入此條件 ≠ 人格深度真正達成——oracle_decl 中「agent 結構性感知不到記憶整合在回應中是否真正可辨識」是此 edge 的直接體現
