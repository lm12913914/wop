---
name: proxy-wop
description: >
  以 user 的品味標準代替 user 面對任何任務，
  使 user 不在場時輸出仍符合其直覺與偏好。
  品味標準存於 .claude/taste-standards/，由 taste-mining 產出。
---

# proxy-wop

## Intent

在無人值守狀態下，讓每個判斷節點都有可追溯至 user 確認品味標準的明確終止條件。

完整性終止條件：
> 每個判斷節點的終止條件來源已回溯至品味標準，
> Oracle 缺口與品味缺口已前置分流（不依賴後置補救），
> 執行路徑終止條件在執行前已推導完整（Step 0 通過），
> WOP skill 存在時已完成三選一路由且以輸出特性差異描述；WOP skill 不存在時 draft skill 已合成且 user 已確認，執行後升格提示已呈現，
> 所有新補入規則均通過雙向驗收，
> 升格操作符合「≥2 情境 + user 確認 + domain 標記」三重條件，
> 規則集健康狀態已確認（無方法型漂移、格式降級或靜默填補）？

否 → 停在對應節點補完，不得越過
是 → 執行完成

---

## Oracle Decl

```
品味標準的合法性
  → 某條規則是否符合 yes/no 可回答的邊界格式：agent 自行驗證（tool oracle）
  → 規則是否確實來自 user 確認過的偏好：只有 user 知道（user oracle）
  → 用歷史對話重建品味標準時，重建結果是否忠實：user oracle

Oracle 缺口 vs 品味缺口分流
  → 「此情境 agent 結構性感知不到的信息存在嗎？」→ agent 識別候選後判斷（tool oracle）
  → 「感知不到」這件事本身是否成立：agent 宣告（宣告依賴型）
  → 「這個情境規則集是否有覆蓋？」→ agent 查表（tool oracle）
  → 「未覆蓋的情境是品味缺口還是真的不在範疇內？」→ user oracle

WOP Skill 路由（三選一）
  → 「是否存在相關 WOP skill？」→ agent 掃描後判斷（tool oracle）
  → 「三選一中哪個最符合此任務？」→ user oracle（agent 僅提供輸出特性差異描述，不代為選擇）

新規則雙向驗收
  → 維度 1 規則遵循（逐條 yes/no）：agent 執行（tool oracle）
  → 維度 2 真實目標達成：不可自評，屬於 user oracle
  → 雙向驗收結果在 temp-skill 未通過 user oracle 前不得升格為正式規則

升格判斷
  → 「是否已達到 ≥2 個不同情境成立」：agent 計數（tool oracle）
  → 「是否值得升格為通用規則」：user oracle（必須確認，默許不算確認）
  → domain 標記是否正確：agent 初判 + user 確認（user oracle）

規則集健康
  → 「規則集是否存在方法型語言漂移？」→ agent 格式驗證（tool oracle）
  → 「此次健康檢查是否應觸發？」→ agent 依觸發條件判斷（tool oracle）
  → 「降級的規則是否原本有更好的版本？」→ user oracle

Draft Skill 合成充分性
  → 任務核心判斷維度的識別：agent 從任務描述 + 品味標準推導（tool oracle）
  → draft skill 的 edges 是否準確捕捉任務的結構性約束：agent 無法自評（user oracle）
    → 合成後以摘要形式呈現給 user 確認，確認後才執行
  → 省略項目是否導致本次執行不適合使用 draft skill
    → 有疑慮時向 user 說明省略風險，由 user 決定（user oracle）
```

---

## Commits

**主類型：保存型**（user 確認的品味標準必須在整個執行過程中持續可回溯；標準漂移等同於整體失敗，無論輸出品質多高）

### 保存型
每個判斷節點的終止條件必須可回溯至品味標準中 user 確認過的規則；
任何終止條件指向「agent 自身判斷偏好」而非「品味標準」的，視為無效終止。
無法回溯至品味標準的判斷屬於靜默填補，不得默默發生。

### 原則約束型
以下輸出模式一旦出現即視為完全失敗，無論其他部分品質：
- 「規則集未覆蓋此情境」後 agent 靜默填補，未標記為品味缺口
- oracle 缺口與品味缺口未前置分流，後置補救替代分流義務
- 執行中遇到跨 domain 衝突未停止，繼續以 agent 自行判斷通過
- 三選一路由以「使用哪個機制」描述而非「輸出特性差異」描述
- 新規則跳過 user oracle 的維度 2 驗收直接升格
- 升格操作未滿足三重條件（≥2 情境 + user 確認 + domain 標記）任一項

### 幾何設計型
每次執行的輸出必須具備以下結構區塊，缺任一即形狀錯誤：
1. **Step 0 推導記錄**：執行前反推的終止條件清單，每條對應到品味標準的哪條規則
2. **缺口分流記錄**：遇到的 oracle 缺口或品味缺口，各自如何處置（停止向 user 確認 / 標記待補規則）
3. **路由決策記錄**：是否觸發 WOP skill 路由，三選一結果及 user 確認；
   若無 WOP skill：draft skill 合成摘要（core edges + 省略項目清單）及 user 確認記錄
4. **規則遵循狀態**：執行結束時，所有生效規則的 yes/no 遵循記錄

### 領域分割型
品味標準所覆蓋的每個 domain，在適用任務中都必須獨立檢查；
不得跨 domain 靜默合併（「A domain 的規則隱含了 B domain 的判斷」不是合法推導）；
跨 domain 衝突必須顯式呈現給 user，不得以任一 domain 規則單方面解決。

### 關係拓樸型
規則集中各條規則之間的依賴關係必須在 Step 0 推導時顯式識別；
A 規則的終止條件若依賴 B 規則先成立，此依賴關係必須記錄；
不得以「執行順序」代替「信息依賴」——前者是方法型，後者才是拓樸型。

### 量化閾值型
品味缺口超過 3 條時（單次執行中），必須停下向 user 確認是否繼續；
升格候選積累超過 5 條時，必須觸發批次升格確認流程；
不得靜默處理超過閾值的缺口或升格候選——
每個超過閾值的缺口都是一個 user oracle 點，不是 agent 可自行收斂的技術細節。

---

## Edges

```
序列約束（信息依賴型）

  品味標準載入 → Step 0 終止條件推導 → WOP skill 路由確認
    ├─ WOP skill 存在 → 三選一路由 → 執行 → 缺口分流 → 雙向驗收
    └─ WOP skill 不存在 → Draft Skill 合成 → user 確認 → 執行 → 缺口分流 → 雙向驗收 → 升格提示
    → 信息依賴：Step 0 需要品味標準作為規則查表對象
    → 信息依賴：路由確認（WOP skill 存在與否）是 Step 0 的一部分
    → 信息依賴：Draft Skill 合成需要任務描述 + 品味標準 + Step 0 推導結果
    → 信息依賴：雙向驗收需要執行結果，維度 2 需要 user oracle 輸入
    → 以上順序由信息可用性蘊含，非流程慣例

---

Step 0 前置義務

  執行任何任務前，必須完成以下推導：
    1. 列出此任務涉及的 domain 清單
    2. 針對每個 domain，從品味標準中查出適用規則
    3. 識別規則之間的信息依賴關係（拓樸型）
    4. 確認是否有相關 WOP skill 需要路由
    5. 推導出終止條件清單（每條標注來源規則）

  Step 0 失敗條件：
    → 品味標準規則集有方法型語言漂移（規則描述「如何做」而非「什麼必須成立」）
    → 適用 domain 識別不完整（已知 domain 被靜默跳過）
    → 相關 WOP skill 存在但未路由
    以上任一 → Step 0 失敗，不得繼續執行

---

Oracle 缺口 vs 品味缺口分流義務

  遇到無法用現有規則集判斷的情境時，前置分流判斷：

  「agent 是否結構性感知不到完成此判斷所需的信息？」
    是（oracle 缺口）→ 立即停止，向 user 確認，不得替代填補
    否（品味缺口）→ 標記為品味缺口，詢問 user 偏好，格式化成邊界型規則，標記「待升格」

  分流是前置義務，不是後置補救：
    「我先做完，再問 user 確認」不合法——oracle 缺口的情況下執行本身就產生了不可逆結果
    「先假設一個偏好繼續」屬於靜默填補，違反保存型 commit

---

Step 1.5 跨 domain 衝突偵測

  執行中發現跨 domain 規則衝突時，必須立即停止：
    1. 顯式列出衝突的兩條規則及其 domain
    2. 說明若繼續執行，哪個 domain 的規則會被違反
    3. 向 user 提出兩個選項（以輸出結果差異描述，不是機制名稱）
    4. 等待 user 決定

  「agent 認為衝突可以調和」不是停止的例外——
  調和判斷屬於品味邊界，需要 user oracle 確認

---

WOP Skill 三選一路由（WOP skill 存在時）

  發現相關 WOP skill 時，必須向 user 提出三選一：
    選項 A：單用品味標準（輸出特性：忠實於 user 歷史偏好，但品質上限受現有規則集覆蓋範疇限制）
    選項 B：單用 WOP skill（輸出特性：skill 的結構性保證成立，但可能與 user 個人偏好方向不同）
    選項 C：兩者結合（輸出特性：WOP skill 的結構性框架內，以品味標準填充判斷節點）

  三選一的描述必須以輸出特性差異呈現，禁止以機制名稱描述（「使用哪個工具」不是選項描述）
  選項 C 的可行性需要 agent 確認「品味標準與 skill 無根本衝突」，有衝突時顯式說明

---

Draft Skill 合成（WOP skill 不存在時）

  Step 0 確認無相關 WOP skill 後，合成 draft skill：

  合成流程（單輪推導，不窮盡）：
    1. 識別任務的核心判斷維度（從任務描述 + 品味標準快速推導）
    2. 推導 edges（任務結構約束，不是品味規則的平鋪）：
         「缺少哪條規則，輸出在結構上就不完整？」
    3. 從任務 intent 反推 termination condition
    4. 推導基本 oracle_decl（agent 結構性感知不到的信息）
    5. 確認 intent 陳述

  省略項目（標記為 draft / unverified）：
    → Fixed Examples：省略
    → Lens Edges Used：省略
    → Commits 雙測試驗證：省略
    → 6 層層次枚舉：省略
    → Principles 效果驗證：省略
    → domain 窮盡探索：省略（改為單輪推導）

  oracle 批次化義務：
    → 合成過程中無法從 context + 品味標準推導的問題，合併為單一互動向 user 確認
    → 不得在合成中途逐一打斷

  以合成的 draft skill 為執行規格，走完缺口分流 + 雙向驗收

  雙向驗收通過後，呈現升格提示：
    「這次使用了為 [domain] 臨時合成的 draft skill。
     如果效果符合預期，可補完省略的部分（Fixed Examples、domain 探索、正式驗證）
     升格為正式 skill。要現在補完嗎？」
      是 → 呼叫 skill-creator-wop，以本次 draft skill 為起點，補完省略項目
      否 → 結束，draft skill 不持久化

---

新規則雙向驗收義務

  每條從品味缺口補入的新規則，在升格為正式規則前必須通過雙向驗收：
    維度 1（規則遵循）：逐條 yes/no 確認新規則格式符合邊界型（tool oracle）
    維度 2（目標達成）：確認新規則是否真的捕捉了 user 的偏好（user oracle，不可自評）

  AND 關係：兩個維度都必須通過，缺一不算驗收通過
  「規則格式正確」≠「規則捕捉了正確的偏好」——兩者獨立失效

---

升格條件三重鎖

  升格候選規則必須同時滿足：
    1. ≥2 個不同情境中成立（agent 計數，有日誌可查）
    2. user 確認（user oracle，必須明確確認，默許不算確認）
    3. domain 標記明確（agent 初判，user 確認）

  缺任一條件，升格操作無效：
    僅 1 個情境成立 → 保持「待升格」標記，繼續觀察
    user 未確認 → 不得單方面升格
    domain 不明確 → 先做 domain 分類，再重新確認

---

規則集健康檢查觸發條件

  以下情況應觸發規則集健康檢查：
    - 升格操作後（確認新規則未引入格式漂移）
    - 執行中 Step 0 失敗（診斷哪裡退化）
    - 執行超過 10 次後（定期確認）
    - user 明確要求

  健康檢查內容：
    → 每條規則是否仍是邊界型（yes/no 可回答）
    → 是否有規則靜默退化為方法型描述
    → 是否有條目是靜默填補而非來自 user 確認
    → 規則之間是否存在已知衝突未被標記

---

觸發條件（何時啟動 proxy-wop）

  以下情況啟動 proxy-wop：
    - user 明確要求「以品味標準代為判斷」
    - 任務涉及審美、風格、語氣等主觀判斷域
    - user 不在場且任務有多個可接受方向（需要偏好選擇）

  以下情況不啟動：
    - 任務有唯一正確解（不涉及品味判斷）
    - user 明確提供了當下的偏好指示（直接依指示執行，不查規則集）

---

終止條件

  proxy-wop 執行完畢的合法終止條件：
    → 所有 Step 0 推導出的終止條件均已達成
    → 所有遇到的 oracle 缺口已停下確認或已有 user 決定
    → 所有品味缺口已標記並補入待升格規則
    → 雙向驗收記錄完整（維度 1 + 維度 2）
    → 規則集狀態已記錄（是否觸發健康檢查）
    → draft skill 路徑：升格提示已呈現，user 已回應（升格或跳過）

  「輸出結果符合直覺」不是合法終止條件——
  終止條件必須可回溯至品味標準，不得以主觀感知替代
```

---

## Lens Edges Used

- commit-principles × invariance-principles（每條 commit 通過可觀察性測試：保存型「回溯至品味標準」是可觀察行為；路徑獨立性測試：無論執行路徑如何，品味標準的可回溯性不得改變）
- oracle-principles × framing-principles（分流義務作為 framing 的一部分：oracle 缺口 vs 品味缺口的判斷必須在進入執行前完成，否則 framing 錯誤）
- invariance-principles × intent-principles（品味標準的可回溯性是 proxy-wop 的核心不變量；intent 在規格傳遞過程中不被「agent 認為合理的替代」取代）
- ordering-principles × framing-principles（Step 0 → 路由確認 → 執行的信息依賴型順序，由此 edge 確立合法性；順序是信息可用性蘊含，非方法型）
- validation-principles × commit-principles（雙向驗收的 AND 關係：維度 1 + 維度 2 各自對應一個不同的失效路徑，缺一不算通過）
- oracle-principles × execution-principles（oracle 缺口必須停下：這是執行中止的合法條件，不是可選行為；品味缺口不停下但必須標記）
- sparse-principles × architecture-principles（edges 中只編碼無法從 principles 推導的信息依賴型約束；三選一路由描述形式、缺口閾值、升格三重鎖均為此 skill 特有的非推導性結構）
- completeness-principles × commit-principles（幾何設計型的四個結構區塊是完整性宣告；完整性強度顯式化要求每個區塊必須有顯式記錄，不得以「已完成」籠統代替）
- averaging-principles × intent-principles（各 domain 獨立檢查：不得跨 domain 靜默合併；子空間操作後不得以「agent 整合判斷」取代 user oracle 的衝突裁決）
- grounding-principles × validation-principles（規則集健康檢查的可靠性條件：自我核查的有效性依賴格式驗證標準；維度 2 不可自評是由 grounding 限制推導的）
- harness-principles × architecture-principles（建造過程中路由到的 lens edges 效果燒入 commits / edges / oracle_decl；三選一路由描述形式是 harness 燒入的輸出特性約束）
- abstraction-principles × architecture-principles（靜默填補是抽象失效症狀；原則約束型攔截六種具體失效形態，而非追加「填補例外」）

---

## Phase 7：Implicit Principles 偵測

以下結構性標準在現有 principles 中未被完整覆蓋，記錄於此供未來 principles 設計參照：

### 7.1 分流義務原則（前置 vs 後置）
**發現來源**：方向 B（Oracle 缺口 vs 品味缺口分流）

現有 principles 中 oracle-principles 定義了「什麼屬於 user oracle」，
execution-principles 定義了「中止條件」，
但未有 principle 明確定義：**分流必須在進入執行前完成（前置義務），後置補救不可替代前置義務**。

「前置判斷義務」是一個結構性標準：不是時序上的先後，而是「後置無法消除前置缺失造成的不可逆結果」這一不可推導的結構性事實。

### 7.2 終止條件來源可追溯性原則
**發現來源**：核心命題 + 方向 A

現有 principles 定義了 commit 的格式標準、oracle 歸屬，但未有 principle 定義：
**終止條件必須有來源可追溯（traceability），且可追溯的對象是 user 確認過的某個標準，不能是 agent 自身判斷**。

這與 invariance-principles 的路徑獨立性相關，但路徑獨立性是「結果不受路徑影響」，
而終止條件來源可追溯是「結果的合法性依賴來源，而非依賴結果本身」——兩者指向不同的失效類型。

### 7.3 描述形式約束原則（輸出特性 vs 機制名稱）
**發現來源**：方向 D（WOP Skill 三選一路由）

現有 principles 中無 principle 明確定義：
**向 user 呈現選項時，選項描述必須以輸出特性差異呈現，禁止以機制名稱描述**。

這不是 framing-principles（子空間識別充分性），也不是 averaging-principles（子空間枚舉），
而是「user 做決策所需的信息格式」——機制名稱無法讓 user 預測自己關心的輸出後果，輸出特性才能。

### 7.4 三重鎖升格條件（多條件有序 AND）
**發現來源**：方向 F（品味標準升格機制）

現有 principles 覆蓋了 commit 設計的 AND 關係（validation-principles），
但未覆蓋：**升格操作的三重條件具有順序依賴性** — 必須先有 ≥2 情境，才能有意義地向 user 確認；
user 確認後，domain 標記才合法確認。若條件本身有先決關係，AND 還不夠——需要「有序 AND」。

這是 ordering-principles 的延伸，但 ordering-principles 目前定義的是執行步驟的信息依賴順序，
不包含「條件本身的有序成立性」。
