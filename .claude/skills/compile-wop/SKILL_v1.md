---
name: compile-wop
description: >
  整合多份 principles 文件，產出 Harness 文件（透鏡）。
  Harness 顯式化任何單一 principles 都無法單獨呈現的跨越視角。
  供需要讓 agent 攜帶整合性判斷框架的場景使用。
  亦可作為獨立稽核模式（Audit），核查所有 -wop skill 的 Lens Edges Used。
---

# compile-wop

## 呼叫模式

**模式一：Compile（預設）**
有新增或修改的 principles，需要重新掃描 edge。
執行完整流程：Phase 0-4（Pair 掃描 + lens 覆蓋）→ Phase 5（Skill 更新掃描）

**模式二：獨立稽核（Audit）**
核查所有 -wop skill 的 Lens Edges Used 是否確實體現在 skill 內容中。
跳過：Phase 0-4
執行：
  1. 讀入當前 lens（lens/SKILL.md）
  2. 掃描所有 -wop skill：讀入 Lens Edges Used + 完整內容
  3. 對每條 Lens Edges Used，在 lens 中找對應命題的跨越洞見
  4. 核查命題跨越洞見是否體現在 Oracle Decl 或 Edges 區塊中
     → 已體現 → 跳過
     → 未體現 → 執行 skill-creator-wop Mode B 補入
  5. 報告稽核結果（更新了哪些 skill、補入了什麼）

---

## Intent

解決問題：多份獨立 principles 文件各自成體系，無法體現它們之間結構性的交叉洞見，導致 agent 執行時無法形成整合判斷框架。

解決方式：掃描所有 principles pair，識別存在結構性張力與交叉命題的邊界（valid edge），排除無交叉的對（null edge），合成反案例驗證失效樣貌，產出跨越視角的 Harness（透鏡）。

關鍵不變量：
1. 稀疏掃描，非全量展開：只紀錄 valid edge，null edge 合法存在
2. 透鏡非查找表：命題必須使 agent 執行前形成認知框架，不是後期篩選
3. 路由信號清晰：命題措辭不含系統縮寫，agent 未讀 principles 也能判斷相關性
4. 雙向 ratchet 比對：新 Harness 覆蓋舊版必須維度化驗證且完成反向檢查

完整性終止條件：
> 每個 principles pair 的掃描狀態已記錄在 manifest？
> 所有 valid edge 命題通過 anti-lookup-table 測試？
> 所有 valid edge 有可描述的反案例支撐？
> 若存在現有 Harness，ratchet 四維度比對已完成且反向無退步？

否 → 回到對應 Phase 補完
是 → 輸出 Harness，覆蓋 lens/SKILL.md
     → 執行 Phase 5（Skill 更新掃描）
     → 確認：所有 -wop skill 的評估結果已逐一列出（掃描合法跳過時視為通過）
     → 以上完成後才算本次 compile-wop 執行完畢

---

## Oracle Decl

```
Valid edge 邊界案例
  → 兩份 principles 是否有「充分的」結構性張力 → agent 可識別候選張力並合成反案例（tool oracle）
  → 反案例是否代表真實判斷缺口（而非顯而易見可避免的錯誤）→ user oracle，需確認

命題抽象層次
  → 命題是否已被抽象到失去原始反案例的失效行為 → agent 結構性無法自我可靠驗收
  → 屬於 grounding 自我參照問題：必須升格為 user 確認，不得靠 agent 自我判斷

Manifest scope 邊界
  → 哪些 principles 文件納入此次 compile 的 scope → 只有 user 知道意圖範圍
  → 新增文件是否應納入 scope → user oracle

Ratchet 比對結論
  → 新 Harness 是否「明確優於」現有版本 → 內容品質判斷屬於 user oracle 域
  → 若任何比對維度出現退步 → 必須向 user 呈現衝突，不得 agent 自行決定是否覆蓋

Oracle_decl 邊界完整性
  → agent 結構性無法確認自身感知盲區已完整列出

Skill 更新掃描的相關性判斷（Pass 1b + 主動相關性掃描）
  → 相關表述的存在與否：tool oracle，agent 可自行掃描
  → 體現充分性：lens edge 已由 user 在 compile 時確認其跨越洞見，
    agent 可依此判斷，不得以「充分性不明」為由要求 user 再次確認
```

---

## Commits

**主類型：原則約束型**（確保 Harness 不退化為查找表，且不含無反案例支撐的虛假命題——其他類型的失效可修補，此類型失效等於整個 Harness 的功能失效）

### 原則約束型

**Anti-lookup-table**：
Harness 中不得出現「當 X 情境時應用 Y」形式的命題。
每條命題必須描述一個判斷結構，使 agent 在執行前知道某類推理在哪裡可能失效——
而非描述哪個工具在哪個條件下適用。
命題可讀性測試：讀完後，agent 是否在執行**前**改變了對某類情境的認知框架？
若 agent 只能在「查清單時」才使用此命題，則仍為查找表形式，必須重寫。

**Anti-manufactured-edge**：
Harness 中不得包含反案例合成失敗的命題。
每條 valid edge 命題必須有對應的可描述反案例：
「若此 edge 不存在，agent 會做出什麼具體錯誤行為？」
無法描述具體失效行為的 pair → null edge，記錄為 null，不產出命題。

### 數學保證型

**Pair space coverage**：
compile 產出的 manifest 對 scope 內每個 principles pair 都有狀態記錄——
`valid_edge`（命題已寫入 Harness）、`null_edge`（無結構性張力）、或 `recheck_needed`（principles 文件有異動）。
Scope 內不存在狀態缺失的 pair。

### 幾何設計型

**Per-edge structure**：
Harness 中每條 valid edge 格式為 `[PrinciplesA × PrinciplesB]` 加自然語言命題，
命題不含 WOP 系統縮寫，
使未讀過來源 principles 文件的 agent 能僅憑命題語言判斷其與當前任務的相關性。

**Harness completeness declaration**：
Harness 末尾包含顯式覆蓋宣告，說明：
（1）此次掃描的完整性強度類型（枚舉依賴型 / 宣告依賴型 / 結構保證型）；
（2）可能系統性遺漏的 edge 類型（例：需要三方 principles 才能表達的命題）。

### 領域分割型

**Manifest region handling**：
compile 對三個 manifest region 採用各自獨立的處理程序：
（a）新 pair（不在 manifest 中）→ 執行完整 pair 掃描 + 反案例合成；
（b）stable pair（兩份 principles 文件均未修改）→ 保留先前狀態，不重新掃描；
（c）recheck_needed pair（任一 principles 文件有修改）→ 重新掃描 + 反案例合成。
不得將任何 pair 在錯誤的 region 程序下處理。

### 保存型

**Counterexample survival**：
每條 Harness 命題的語言中，可推導出反案例合成時識別的具體 agent 失效行為。
命題不得被抽象到失效行為不可從措辭中辨識的程度。

---

## Edges

```
執行序列約束

  前置步驟：讀入現有 lens（Compile 模式）
    → 執行 Phase 0 前先讀入 lens/SKILL.md
    → 目的一：Phase 4 ratchet 比對的基準（現有 lens 品質）
    → 目的二：理解當前 valid edge 的措辭質量標準，作為本次 compile 的參照
    → Audit 模式已有顯式讀入步驟，不重複

  Phase 0（Manifest 讀取 + Scope 確認）必須在 Phase 1 開始前閉合
    → 讀取現有 manifest（若存在），將所有 principles pair 分入三個 region：
        (a) 新 pair：不在 manifest 中
        (b) stable pair：manifest 標記 stable，且兩份文件均未修改
        (c) recheck_needed pair：任一文件有修改，或 manifest 標記 recheck_needed
    → Scope 確認屬於 user oracle：哪些 principles 文件納入此次 compile
    → 未完成 scope 確認，不得開始 pair 掃描

  Phase 1（Pair 掃描 + 反案例合成）僅對 region (a) 和 (c) 執行
    → Region (b) stable pair：直接保留先前 manifest 狀態，不掃描
    → Region (a)/(c) 每個 pair 執行：
        Step 1：識別候選張力——
                兩份 principles 是否從不同角度切入同一結構關注點？
                或應用其中一份所產生的約束，被另一份評估時得到不同結論？
        Step 2（候選張力存在）：合成反案例——
                「若此 pair 的跨越視角不存在，agent 在什麼具體場景下做出什麼錯誤行為？」
                反案例可描述 → valid edge；記錄命題草稿 + 反案例
                反案例不可描述 → null edge；記錄為 null，不產出命題
        Step 3（候選張力不存在）→ null edge；記錄為 null
        Step 4：更新 manifest entry（valid_edge / null_edge / recheck_needed）

  Phase 2（命題措辭定稿）對所有 valid edge 執行
    → 將命題草稿轉換為最終措辭：
        不含 WOP 系統縮寫
        語言指向執行前的認知框架重構（不是後期條件篩選）
        反案例中的失效行為仍可從措辭中推導
    → 透鏡效果測試：
        「讀完此命題後，agent 在執行前是否改變了對某類情境的認知框架？」
        若答案是「只有在查清單時才使用」→ 仍為查找表形式，必須重寫
    → 命題雙向驗收（val×har）：
        正向：讀完命題後，agent 確實在執行前改變了對某類推理失效的認知框架
        反向：若 agent 試圖將命題作為後期條件篩選使用，命題本身能抵抗此退化方式
        只通過單向的命題不得定稿
    → 執行路徑診斷（cmt×har）：
        命題是否形如「若 A，則應用 B」？此形式與執行路徑型 commit 同構，識別為查找表
        必須重寫為：「缺少此視角，agent 在哪類推理中產生哪種可觀察的失效？」
    → 例外條款識別（abs×har）：
        命題若含「除非 X」「在 Y 情況下例外」等條件限定，視為命題抽象失效的症狀
        需尋找能同時覆蓋主命題和例外情境的更一般性跨越洞見；
        以例外補丁延續有缺陷命題不合法

  Phase 3（覆蓋宣告撰寫）
    → 在 Harness 末尾寫入顯式覆蓋宣告（見 commits：Harness completeness declaration）

  Phase 4（Ratchet 比對，若存在現有 Harness）
    → 在覆蓋前，必須對以下四個維度完成顯式比對：
        維度 1：Valid edge 數量（新 ≥ 現有，或有顯式理由說明減少的合法性）
        維度 2：命題路由信號清晰度（以「agent 未讀 principles 能判斷相關性」測試）
        維度 3：反案例接地性（每條 valid edge 均有可描述的具體失效行為）
        維度 4：查找表比例（新版本中查找表形式命題的比例 ≤ 現有版本）
    → 反向檢查：新版本是否在任何維度上明確退步？
        有退步維度 → 不得覆蓋，向 user 呈現衝突點，由 user 確認如何處理
        無退步且至少一個正向維度有改善 → 合法覆蓋
    → 比對視角義務（val×per）：
        每個比對維度的「明確優於」判斷所依據的評估視角必須在比對前顯式宣告；
        未宣告視角的比對結論不具可靠傳遞性——不同視角站位對同一組新舊版本可能得出相反結論
    → 維度合法性（cmt×rat + inv×rat）：
        比對維度必須是輸出屬性測試（反映 Harness 功能性質），而非執行路徑代理指標；
        比對結論不得依賴「從哪條 edge 出發評估整體 Harness」——
        若不同評估起點得到不同結論，該維度不是路徑獨立的輸出屬性，需重新定義

  Phase 5（Skill 更新掃描，lens 實際發生覆蓋後才執行）

    → 覆蓋未發生（本次 compile 無變動）→ 跳過 Phase 5

    Pass 0（本次 compile 有新增 principles 時）：
      → 識別「新增 principles」：在本次 scope 出現、但 manifest 中完全不存在的 principles
      → 若有新增 principles → 所有 -wop skill 強制加入更新佇列
          觸發原因：「新 principles [名稱] 加入 scope；新 principles × 現有 principles 的 edges
                     可能影響任意 skill 的設計決策域，無法從 Lens Edges Used 預判範圍」
      → 若無新增（僅有修改）→ 跳過 Pass 0，進入 Pass 1

    Pass 1（設計工具的 Lens Edges Used）：
      → 讀取三個設計工具（compile-wop / skill-creator-wop / wop-modifier）的 ## Lens Edges Used
      → 比對本次 compile 中 hash 有變動的 principles
      → 若任一設計工具的 Lens Edges Used 中至少一條 edge 的任一端屬於本次變動的 principles
          → 所有執行技能加入更新佇列
          → 觸發原因：「設計工具 [名稱] 依賴的 [principles 名稱] 有變動；設計工具的 lens 嵌入邏輯變動，
                       所有由其建立的執行技能需重新審計三欄位」
      → 三個設計工具均無觸發 → 跳過

    （執行技能架構說明：執行技能不維護 Lens Edges Used；
     設計工具在建立或更新執行技能時已將 lens 效果燒入三欄位（oracle_decl / edges / commits）；
     Pass 1 只追蹤設計工具層，設計工具觸發即輻射所有執行技能）

    主動相關性掃描（本次有新增或修改的 lens edge 時執行）：
      → 對尚未在更新佇列中的 -wop skill，讀取完整內容
      → 對每條新增或修改的 lens edge，問：
          「這條 edge 的跨越洞見，是否與此 skill 有結構性交集？
           燒入後其 edges 或 oracle_decl 會有實質改變嗎？」
          是 → 加入更新佇列，記錄觸發原因
          否 → 跳過

    更新佇列非空時：
      → 向 user 報告哪些 skill 將被更新，以及每個 skill 的觸發原因
      → 依序對每個 skill 執行 skill-creator-wop Mode B
          Mode B 完成條件：
            新增的 lens edges 對此 skill 的 Oracle Decl、Edges、Commits 三欄是否有結構性含義，已逐一確認
            Commits 中每條 commit 的七元素完整性（cs×arc）與迭代退出條件設計（rew×arc）已確認
          僅審計 Oracle Decl 和 Edges 而跳過 Commits 審計 → Mode B 未完成

    更新佇列為空時：
      → 報告「所有受追蹤 skill 的依賴 edge 均未變動，無需更新」

    掃描結束後，輸出所有 -wop skill 的評估清單：
      → 每個 skill 一行，標明：加入更新佇列（觸發原因）或無需更新（具體不相交理由）
      → 未出現在清單中的 -wop skill → 視同未評估，不得宣告掃描完成

---

Anti-lookup-table 攔截

  命題草稿出現以下模式時必須重寫（不可僅標記為警告後保留）：
    - "當 X 情境時，應用 / 使用 Y"
    - "若任務涉及 X，則 Y 適用"
    - "X 類型輸出需要符合 Y 標準"
  → 以上為後期條件篩選，不是執行前認知框架重構
  → 重寫方向：命題描述一個判斷結構（在什麼類型的推理中，什麼失效是不可見的），
    而非描述一個工具選擇條件

---

Null edge 合法性

  null edge 不得被強行填充命題
    → 兩份 principles 無結構性交叉 → null edge，記錄為 null，Harness 不產出命題
    → 「感覺應該有關係」不是 valid edge 的充分條件
    → 反案例可描述才是 valid edge 的唯一充分條件

  「已掃描所有 pair」的宣告是兩種不同強度的完整性宣告
    → Manifest 覆蓋 scope 內所有 pair：數學保證型（可驗證）
    → 所有 valid edge 均被識別：枚舉依賴型（依賴 agent 識別候選張力的能力）
    → 覆蓋宣告必須顯式標示此強度差異

---

持久化輸出

  Harness 文件覆蓋操作：受 Phase 4 Ratchet 約束，必須先完成四維度比對
    → 整體印象不構成比對依據，必須逐維度顯式記錄結論

  Manifest 文件覆蓋操作：
    → 每個 pair 的 status 更新必須有對應的掃描操作支撐
    → 不得批量將 recheck_needed 標記改為 stable 而未執行重掃

---

操作範圍

  compile-wop 產出對象為 Harness 文件（lens）、manifest 文件，以及（Phase 5）受影響 skill 的更新
    → 不修改任何 principles 文件
    → Skill 文件的修改透過 skill-creator-wop Mode B 執行，compile-wop 不直接寫入 skill 文件
    → 若掃描過程中偵測到隱含 principles 候選，記錄於回報，不自行修改任何文件
```

---

## Lens Edges Used

- [sparse-principles × harness-principles] — Null edge 合法性 commit + anti-manufactured-edge commit 直接體現：在無結構性交叉的 pair 上強行產出命題，代價真實、收益為零
- [intent-principles × harness-principles] — Anti-lookup-table commit 直接體現：查找表是「清單取代目標」在 Harness 層的同構重現
- [ratchet-principles × harness-principles] — Phase 4 Ratchet 比對的四個維度使用 harness 品質定義作為比對內容
- [completeness-principles × harness-principles] — Harness completeness declaration commit 要求顯式標示覆蓋強度類型並說明系統性遺漏方向
- [ratchet-principles × oracle-principles] — Phase 4 退步時的「向 user 呈現衝突」規則體現：內容品質的「明確優於」判斷屬於 user oracle 域
- [oracle-principles × harness-principles] — Oracle Decl 第 2 條（命題抽象層次）體現：判斷命題是否表達了真正的跨越視角屬於 user oracle 域
- [architecture-principles × harness-principles] — Intent 說明 Harness 是 principles 禁止互相引用架構規則的結構性必然產物
- [validation-principles × ratchet-principles] — Phase 4 反向檢查（新版本是否在任何維度退步）是 Ratchet 比對的雙向驗收要求
- [averaging-principles × intent-principles] — Phase 0 的三個 region 識別是子空間枚舉先行於操作的實例；pair 不被一視同仁處理
- [validation-principles × harness-principles] — Phase 2 命題雙向驗收：命題需能抵抗退化為後期條件篩選，雙向確認缺一不得定稿
- [abstraction-principles × harness-principles] — Phase 2 例外條款識別：命題中的例外條款是抽象失效症狀，需尋找更一般性跨越洞見
- [commit-principles × harness-principles] — Phase 2 執行路徑診斷：查找表命題與執行路徑 commit 同構，以此作為識別工具
- [validation-principles × perspective-principles] — Phase 4 比對視角義務：雙向比對需顯式宣告評估視角，否則結論不具可靠傳遞性
- [commit-principles × ratchet-principles] — Phase 4 維度合法性：比對維度需為輸出屬性測試而非執行路徑代理指標
- [invariance-principles × ratchet-principles] — Phase 4 路徑獨立性：比對結論不得依賴評估起點的選擇
- [rework-principles × architecture-principles] — Phase 2 命題改寫義務體現 rework 設計義務：命題若仍為查找表形式，必須重寫，不可標記為警告後保留；rework（改寫）是架構性義務而非可選優化
- [commit-principles × abstraction-principles] — Phase 2 例外條款修復優先序：尋找更一般性跨越洞見是主要回應（abstraction fix），形式上移除例外語言是次要操作（formal fix）；abs×har 捕捉症狀識別，cmt×abs 補充修復優先序
