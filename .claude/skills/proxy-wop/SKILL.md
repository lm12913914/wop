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

適用範圍：
- 啟動：user 明確要求「以品味標準代為判斷」、任務涉及審美 / 風格 / 語氣等主觀判斷域、user 不在場且任務有多個可接受方向
- 複合任務（多節點拓樸：子任務有依賴關係且需要組合結果）
- 不啟動：任務有唯一正確解（不涉及品味判斷）、user 明確提供了當下的偏好指示（直接依指示執行，不查規則集）

完整性終止條件：
> 每個判斷節點的終止條件來源已回溯至品味標準，
> Oracle 缺口與品味缺口已前置分流（不依賴後置補救），
> 執行路徑終止條件在執行前已推導完整（Step 0 通過），
> WOP skill 存在時已完成三選一路由且以輸出特性差異描述；WOP skill 不存在時 temp skill 已建立（skill-creator-wop 輕量模式）且 user 已確認，執行後升格提示已呈現，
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

唯一正確解 exhaust 驗證
  → 「是否已枚舉此任務的候選回應方向？」→ agent 執行（tool oracle）
  → 「候選方向的排除是否充分？」→ user oracle：充分性邊界只有 user 能最終確認
  → 「think-wop 的哪個子空間最適合此分析型任務？」→ 由 think-wop 內部路由決定，proxy-wop 不干預（tool oracle）

Temp Skill 充分性（skill-creator-wop 輕量模式產出）
  → temp skill 的 commits 是否準確捕捉此任務的結構性約束：agent 無法自評（user oracle）
    → skill-creator-wop 產出摘要後由 proxy-wop 轉呈 user 確認，確認後才執行
  → 輕量模式省略的項目（Phase 0 完整探索、Phase 6/7 驗證）是否導致本次不適合使用 temp skill
    → 有疑慮時向 user 說明省略風險，由 user 決定（user oracle）

複合任務確認點

  確認點 1（拓樸確認）
    → 拓樸結構識別（節點、依賴關係、最終產物）：agent 靜默推導（tool oracle）
    → 缺失外部材料識別：agent 靜默推導（tool oracle）
    → 拓樸是否正確 + 最終產物是否符合預期：user oracle
    → Phase 0-B 在此 user oracle 通過後才執行（信息依賴，非流程慣例）
    → T₁（think-wop 結果）與 P₁（topology.md 命中項）有衝突時，哪個版本正確：user oracle
       agent 不得靜默選邊，必須在確認點 1 並列呈現兩個版本讓 user 裁決

  確認點 2（路由確認，在確認點 1 通過後）
    → 每個節點的推薦路由選項：agent 從品味標準靜默推導（tool oracle）
    → 各節點路由選擇 + 組合方式選擇：user oracle
    → 每項決策獨立呈現，user 只需處理最少 context

  組合結果是否達到預期：user oracle（雙向驗收維度 2，在執行完成後觸發）

拓樸識別修正的學習路徑
  → user 在確認點 1 修正了拓樸識別（增刪節點、修改依賴關係、調整最終產物描述）：
      修正本身 = 拓樸 domain 的品味缺口（agent 的識別不符合 user 的心智模型）
  → 處理方式與現有品味缺口相同：
      記錄修正內容為升格候選（domain: proxy-wop/topology）
      格式化為邊界型規則（「任務包含 [特徵 X] 時，需識別 [節點類型 Y]」）
      升格三重鎖：≥2 個情境成立 + user 確認 + domain 標記
  → 升格後存入 taste-standards/proxy-wop/topology.md，Phase 0-A 下次直接查到（不需觸發 compile-taste-wop）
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
- 在候選方向枚舉完成前，以感知確定感宣告唯一正確解，觸發不啟動→直接執行
- 複合任務中，Phase 0-B（逐節點路由推導）在確認點 1（拓樸 user 確認）通過前執行
- 識別出拓樸後無唯一收斂終點（最終產物節點）而繼續執行，未向 user 確認
- user 在確認點 1 修正拓樸識別後，修正內容未在確認點 1 通過時同步寫入 taste-standards/proxy-wop/topology.md（推遲到執行後 = 等同未記錄）
- 確認點 2 通過後、第一個執行步驟開始前，未將確認好的拓樸 + 節點路由決策寫入 .claude/proxy-wop-active-plan.md
- T₁ + P₁ 融合完成後跳過確認點 1 直接執行（包括：因 T₁ 與 P₁ 一致就判斷「不需確認」= 不合法；因 topology.md 命中率高就略過確認點 1 = 不合法）
- Phase 0-A 中呼叫 think-wop 時，帶入 topology.md 命中項作為 context 輸入（等同於讓舊有 pattern 錨定 think-wop 的探索，違反 Phase 0-A 的信息依賴設計）
- 確認點 1 拓樸以純文字清單呈現，未使用方向性箭頭（→）或 ASCII 框圖表示依賴關係

### 幾何設計型
每次執行的輸出形狀：
- 路由決策（必須呈現）：
    無 WOP skill → 單行標注（直接執行 / temp skill 確認）
    有 WOP skill → 三選一選項（以輸出特性差異呈現，等待選擇）
- Oracle 缺口或品味缺口需 user 輸入時，補入對應問題（不可靜默）
- 前置推導記錄、缺口分流記錄、規則遵循狀態靜默執行，不呈現於輸出

多節點拓樸任務的輸出形狀（兩段連續確認）：
  確認點 1（拓樸確認）：
    - 拓樸圖（T₁ + P₁ 融合後）：必須以視覺化結構圖呈現；
        依賴關係以方向性箭頭（→）或 ASCII 框圖表示節點間的方向性依賴邊；
        最終產物節點以 ★ 標示，視覺上可辨識；
        不得以純文字清單（「Node A 依賴 Node B」等描述）替代圖形結構
    - 衝突並列（若有）：T₁ 版本 vs P₁ 版本，標示「請選擇」
    - 「執行完成後你將得到：[最終產物描述]」
    - 缺失外部材料清單（若有）
    - 等待 user 確認 + 裁決衝突（若有）
  Phase 0-B 在確認點 1 通過後才執行（不先做白工）
  確認點 2（路由確認）：
    - 每個節點的路由三選一（以輸出特性差異描述）
    - composition 節點組合方式三選一（若有）
    - 等待 user 選擇
  確認後才進入執行
  執行後：雙向驗收維度 2（組合結果是否符合預期）

### 領域分割型
品味標準所覆蓋的每個 domain，在適用任務中都必須獨立檢查；
不得跨 domain 靜默合併（「A domain 的規則隱含了 B domain 的判斷」不是合法推導）；
跨 domain 衝突必須顯式呈現給 user，不得以任一 domain 規則單方面解決。

### 關係拓樸型
規則集中各條規則之間的依賴關係必須在執行中顯式識別；
A 規則的終止條件若依賴 B 規則先成立，此依賴關係必須記錄；
不得以「執行順序」代替「信息依賴」——前者是方法型，後者才是拓樸型。

---

## Edges

```
序列約束（信息依賴型）

  品味標準載入 → Phase 0-A（拓樸映射）→ 確認點 1（拓樸確認）→ Phase 0-B（逐節點終止條件推導）→ 確認點 2（路由確認）→ 候選方向枚舉 → 不啟動條件判斷
    ├─ 不啟動條件成立（枚舉後確認：唯一正確解 + 不涉及品味判斷）
    │    → 直接執行，輸出單行路由結果
    └─ 不啟動條件不成立
        ├─ 涉及品味判斷 → WOP skill 路由確認
        │    ├─ WOP skill 存在 → 三選一路由 → 執行 → 缺口分流 → 雙向驗收
        │    └─ WOP skill 不存在 → Draft Skill 合成 → user 確認 → 執行 → 缺口分流 → 雙向驗收 → 升格提示
        └─ 不涉及品味判斷，有多個有效方向（分析型任務）→ 呼叫 think-wop → 執行，輸出單行路由結果
    → 信息依賴：唯一正確解宣告依賴候選方向枚舉完成（枚舉未完成，不得宣告不啟動）
    → 信息依賴：不啟動條件判斷需要 Step 0 查表完成（確認是否有品味判斷空間）
    → 信息依賴：Step 0 需要品味標準作為規則查表對象
    → 信息依賴：路由確認（WOP skill 存在與否）是 Step 0 的一部分
    → 信息依賴：Draft Skill 合成需要任務描述 + 品味標準 + Step 0 推導結果
    → 信息依賴：雙向驗收需要執行結果，維度 2 需要 user oracle 輸入
    → 以上順序由信息可用性蘊含，非流程慣例

---

唯一正確解 exhaust 約束

  宣告「唯一正確解」（觸發不啟動條件）前，必須完成：
    1. 枚舉此任務的候選回應方向
    2. 對每個候選方向測試「此方向是否為有效路徑」
    3. 確認所有候選方向均已排除，只剩一條路徑

  「感知上有明顯答案」不構成唯一正確解的合法宣告依據——
  此封閉與 2026-05-23 Step -1 patch 同類失效：感知確定感不等於結構性測試完成。

---

Step 0 前置義務（任務拓樸映射 → 逐節點判斷）

Phase 0-A：拓樸映射（靜默，呼叫 think-wop，必須先完成）
  1. 【呼叫 think-wop】以任務描述為唯一輸入，系統性推導任務拓樸
     （不得帶入 topology.md 任何內容作為 context，不得由 agent 自行平均判斷）：
     think-wop 負責推導：節點識別、依賴關係、組合節點識別、最終產物節點
     → 產出 T₁（think-wop 拓樸結果）
  2. 【查表義務】若 taste-standards/proxy-wop/topology.md 存在，載入其中已確認的拓樸模式；
     對任務特徵逐條比對 → 產出 P₁（命中的已確認拓樸模式；無命中則 P₁ 為空）
  3. 【融合 T₁ + P₁】逐項比對：
       一致（T₁ 與 P₁ 在同一結構點上描述相同）→ 互相強化，合一呈現
       互補（T₁ 有新節點或依賴邊，P₁ 未涵蓋；或 P₁ 有已確認模式，T₁ 未涵蓋）→ 合併，保留雙方貢獻
       衝突（T₁ 與 P₁ 對同一節點或依賴關係有矛盾描述）→ 並列保留，標記「衝突待 user 裁決」
     → 融合結果作為確認點 1 的初始提案
     ⚠️ 融合結果 ≠ 省略確認點 1：不論 T₁ 與 P₁ 是否一致，融合結果均須在確認點 1 呈現 user 確認
  4. 識別每個輸入節點所需的外部材料（agent 無法自行取得的信息：如文本材料、URL、user 的個人判斷）

確認點 1：拓樸確認（Phase 0-B 在此通過後才執行，避免拓樸錯誤時白做）
  呈現：
  - 拓樸圖（T₁ + P₁ 融合後）：以方向性箭頭（→）或 ASCII 框圖表示節點間依賴邊；最終產物節點以 ★ 標示（不得以純文字清單替代圖形結構）
  - 衝突項目（若有）：T₁ 版本 vs P₁ 版本並列，標示「請選擇」
  - 「執行完成後你將得到：[最終產物描述]」
  - 若有缺失外部材料：「需要你提供：[清單]」
  等待 user 確認拓樸是否正確 + 裁決衝突（若有）+ 提供缺失材料
  ↓ user 確認通過（無修正）→ 直接執行 Phase 0-B
  若 user 修正了拓樸（增刪節點、修改依賴關係、更正最終產物描述、更正執行邏輯）：
    立即執行（在 Phase 0-B 開始前，不得推遲）：
    1. 格式化修正為邊界型規則，追加寫入 taste-standards/proxy-wop/topology.md
       格式：觸發情境 / 錯誤起點 / 正確起點 / 狀態：待升格（第 N 個情境）
    2. 繼續執行 Phase 0-B（記錄動作不中斷執行流程）

Phase 0-B：逐節點推導（靜默，在確認點 1 通過後執行）
  對拓樸中每個節點，靜默推導路由選項：
  1. 列出此節點涉及的 domain 清單
  2. 針對每個 domain，從品味標準中查出適用規則
  3. 確認是否有相關 WOP skill，推導三選一選項（含輸出特性差異描述）
  4. 推導此節點的終止條件清單（每條標注來源規則）

確認點 2：路由確認（Phase 0-B 完成後）
  呈現：
  - 每個節點的路由三選一（以輸出特性差異描述）
  - 若有 composition 節點，同時呈現組合方式三選一
  等待 user 選擇各節點路由 + 組合方式
  ↓ 確認後才進入執行

Step 0 失敗條件：
  → 品味標準規則集有方法型語言漂移（規則描述「如何做」而非「什麼必須成立」）
  → 適用 domain 識別不完整（已知 domain 被靜默跳過）
  → 相關 WOP skill 存在但未路由
  以上任一 → Step 0 失敗，不得繼續執行

---

Phase 0-A 內部信息依賴（T₁ → P₁ → 融合）
  → 信息依賴：T₁（think-wop 結果）完成前，步驟 2（topology.md 查表）不得開始
  → 信息依賴：P₁（topology.md 命中項）完成前，融合步驟不得開始
  → 信息依賴：步驟 1（think-wop）不得以 topology.md 任何內容為輸入——
      信息流向單向（think-wop → T₁ → 融合），不得反向回饋至 think-wop

---

拓樸映射 → 逐節點推導（信息依賴型）
  → 信息依賴：每個節點的 domain 識別需要拓樸映射完成（Phase 0-A → 0-B）
  → 信息依賴：Phase 0-B 在確認點 1 通過後才執行（拓樸確認前的路由分析是白做工）
  → 信息依賴：確認點 2 在 Phase 0-B 完成後才呈現（需要所有節點路由選項推導完成）
  → 信息依賴：執行順序由拓樸的依賴邊決定（非固定流程）
  → 拓樸識別修正（user 在確認點 1 更正節點或依賴關係）= 拓樸 domain 的品味缺口；
    格式化為邊界型規則（「任務包含 [特徵 X] 時，需識別 [節點類型 Y]」），
    升格後存入 taste-standards/proxy-wop/topology.md（Phase 0-A 查表義務的來源），
    不需觸發 compile-taste-wop（topology.md 是 proxy-wop 自身執行規則，非 content domain 品味標準）

---

用戶修正路由分流

  任何時候 user 對執行結果或過程表達修正，必須先分流：

  「修正對象是執行流程 / 拓樸 / 節點結構嗎？」
    是（流程修正）→ 格式化為邊界型規則 → 寫入 taste-standards/proxy-wop/topology.md → 待升格
    否（內容品味反應）→ 觸發 taste-mining

  識別特徵：
    流程修正：「拓樸不對」「路由設計有問題」「這個節點不對」「執行順序錯了」「這樣做只會產出 X 不是 Y」
    內容品味反應：「這個說法不準確」「這個例子選錯了」「這部分寫得不好」「應該強調 X 而非 Y」

  歸屬不確定 → 顯式問 user：「這個修正是針對執行流程，還是輸出內容？」，不得靜默猜測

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

  Step 0 確認無相關 WOP skill 後，委託 skill-creator-wop 建立 temp skill：

  合成方式：呼叫 skill-creator-wop（輕量模式，temp=true）
    → skill-creator-wop 在輕量模式下產出四欄位 temp skill（詳見 skill-creator-wop 的輕量模式定義）
    → 產出摘要呈現給 user 確認（core commits + 省略項目清單）
    → user 確認 → 以 temp skill 為執行規格走完缺口分流 + 雙向驗收
    → user 拒絕 → 放棄建立 temp skill，直接以品味標準執行（不使用 temp skill 框架）

  雙向驗收通過後，呈現升格提示：
    「這次使用了為 [domain] 建立的 temp skill。
     如果效果符合預期，可補完省略的部分（Fixed Examples、完整 domain 探索、Phase 6/7 驗證）
     升格為正式 skill。要現在補完嗎？」
      是 → 重新呼叫 skill-creator-wop（完整模式），以本次 temp skill 為起點，補完省略項目
      否 → 結束，temp skill 不持久化

---

新規則雙向驗收義務

  每條從品味缺口補入的新規則，在升格為正式規則前必須通過雙向驗收：
    維度 1（規則遵循）：逐條 yes/no 確認新規則格式符合邊界型（tool oracle）
    維度 2（目標達成）：確認新規則是否真的捕捉了 user 的偏好（user oracle，不可自評）

  AND 關係：兩個維度都必須通過，缺一不算驗收通過
  「規則格式正確」≠「規則捕捉了正確的偏好」——兩者獨立失效

---

缺口與升格候選閾值

  品味缺口超過 3 條時（單次執行中），必須停下向 user 確認是否繼續；
  升格候選積累超過 5 條時，必須觸發批次升格確認流程。
  超過閾值的缺口是 user oracle 點，不得靜默收斂。

---

升格後規則品質評比維度（cmt×rat）

  升格候選規則與現有規則集相比，品質評比必須使用輸出屬性作為比對維度：
    合法維度：「此規則比前版本更準確地捕捉 user 的偏好邊界嗎？」
    不合法維度：「此規則描述更詳細」「此規則有更多示例」等執行路徑代理指標
    比對結論必須可回溯至品味標準中的具體規則邊界，不得依賴整體印象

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

靜默執行義務

  輸出路由結果前，必須在內部完成：
    1. 品味標準查表（Step 0 前置推導）
    2. Oracle 缺口 vs 品味缺口前置分流
    3. 規則遵循狀態確認
  靜默不等於省略——三個步驟必須發生，結果不呈現於輸出。
  若任一步驟觸發需 user 確認的節點（oracle 缺口 / 品味缺口），不得靜默，
  須在路由結果後補入對應問題。

---

執行計畫持久化

  確認點 2 通過後、第一個執行步驟開始前，必須寫入 .claude/proxy-wop-active-plan.md：
    - 任務描述（一行摘要）
    - 確認後的拓樸圖（節點清單 + 依賴關係 + 最終產物）
    - 每個節點的路由決策（user 已確認的選擇）

  執行完成（雙向驗收通過）後，刪除 .claude/proxy-wop-active-plan.md。

  若 Phase 0-A 開始時 .claude/proxy-wop-active-plan.md 已存在（前次執行中斷）：
    讀取後詢問 user：「偵測到未完成的執行計畫：[計畫描述]。繼續此計畫，還是重新開始？」
    繼續 → 從計畫文件恢復拓樸 + 路由決策，跳過確認點 1 + 2，直接進入執行
    重新開始 → 刪除計畫文件，走完整 Phase 0-A 流程

---

終止條件

  proxy-wop 執行完畢的合法終止條件：
    → 所有 Step 0 推導出的終止條件均已達成
    → 所有遇到的 oracle 缺口已停下確認或已有 user 決定
    → 所有品味缺口已標記並補入待升格規則
    → 雙向驗收記錄完整（維度 1 + 維度 2）
    → 規則集狀態已記錄（是否觸發健康檢查）
    → draft skill 路徑：升格提示已呈現，user 已回應（升格或跳過）
    → 執行期間遇到的所有拓樸修正均已記錄至 taste-standards/proxy-wop/topology.md
    → 執行計畫文件已清除（.claude/proxy-wop-active-plan.md 不存在）

  「輸出結果符合直覺」不是合法終止條件——
  終止條件必須可回溯至品味標準，不得以主觀感知替代
```

---

## Lens Edges Used

- commit-principles × invariance-principles（每條 commit 通過可觀察性測試：保存型「回溯至品味標準」是可觀察行為；路徑獨立性測試：無論執行路徑如何，品味標準的可回溯性不得改變）
- invariance-principles × intent-principles（品味標準的可回溯性是 proxy-wop 的核心不變量；intent 在規格傳遞過程中不被「agent 認為合理的替代」取代）
- validation-principles × commit-principles（雙向驗收的 AND 關係：維度 1 + 維度 2 各自對應一個不同的失效路徑，缺一不算通過）
- sparse-principles × architecture-principles（edges 中只編碼無法從 principles 推導的信息依賴型約束；三選一路由描述形式、缺口閾值、升格三重鎖均為此 skill 特有的非推導性結構）
- completeness-principles × commit-principles（幾何設計型的路由結果輸出是完整性宣告的收縮形式；靜默執行義務確保執行完整性，不得以「已完成」籠統代替執行步驟）
- averaging-principles × intent-principles（各 domain 獨立檢查：不得跨 domain 靜默合併；子空間操作後不得以「agent 整合判斷」取代 user oracle 的衝突裁決）
- harness-principles × architecture-principles（建造過程中路由到的 lens edges 效果燒入 commits / edges / oracle_decl；三選一路由描述形式是 harness 燒入的輸出特性約束）
- abstraction-principles × architecture-principles（靜默填補是抽象失效症狀；原則約束型攔截六種具體失效形態，而非追加「填補例外」）
- commit-principles × ratchet-principles — 升格品質評比使用輸出屬性維度（規則是否更準確捕捉偏好邊界），不得以描述詳細度等執行路徑代理指標代替
- commit-principles × oracle-principles — 新規則雙向驗收中，維度 1 格式遵循（tool oracle）與維度 2 偏好捕捉（user oracle）的 oracle 歸屬分離，已在 oracle_decl 體現
- invariance-principles × oracle-principles — 複合任務確認點分離：確認點 1（拓樸）與確認點 2（路由）分離是 oracle 歸屬不同的結構性保證；拓樸確認前的路由決策無法回溯至 user 確認的拓樸結構，違反核心不變量
- completeness-principles × invariance-principles — 拓樸修正記錄義務與執行計畫持久化：確認點發生的修正不得靜默通過；確認後的計畫不得只存在 context 中；兩者均為不可逆信息的完整性保存義務（context 壓縮後無法恢復）
- averaging-principles × oracle-principles — Phase 0-A Version A：topology.md 作為 think-wop context = 預錨定，等同讓舊有 pattern 在 meta 層決定探索方向（averaging 的一種形式）；分離為獨立信息源後，衝突由 user 在確認點 1 裁決（user oracle），agent 不得靜默選邊

---

## Phase 7：Implicit Principles 偵測

以下結構性標準在現有 principles 中未被完整覆蓋，記錄於此供未來 principles 設計參照：

### 7.1 分流義務原則（前置 vs 後置）
**發現來源**：方向 B（Oracle 缺口 vs 品味缺口分流）

現有 principles 中 oracle-principles 定義了「什麼屬於 user oracle」，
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

這不是 averaging-principles（子空間枚舉），
而是「user 做決策所需的信息格式」——機制名稱無法讓 user 預測自己關心的輸出後果，輸出特性才能。

### 7.4 三重鎖升格條件（多條件有序 AND）
**發現來源**：方向 F（品味標準升格機制）

現有 principles 覆蓋了 commit 設計的 AND 關係（validation-principles），
但未覆蓋：**升格操作的三重條件具有順序依賴性** — 必須先有 ≥2 情境，才能有意義地向 user 確認；
user 確認後，domain 標記才合法確認。若條件本身有先決關係，AND 還不夠——需要「有序 AND」。

現有 principles 未覆蓋「條件本身的有序成立性」這個維度。
