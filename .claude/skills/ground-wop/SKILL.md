# ground-wop

## Intent

對任意技能的任意執行，以 per-task A-source 取代技能預設 B-source commits，動態產生上下文接地的執行清單——以 elicit-wop 建立 A-source 表（可選）、讀取技能所有非 commits 內容、think-wop 生成接地 commits、coverage-wop 補缺、依清單執行。即使在純結構性加強模式（無 A-source 互動），提問框架的結構性覆蓋效益仍完整保留。

---

## Oracle Decl

```
執行中 A-source 缺口的可接受性（僅 Mode A）
  → 執行中發現 A-source 缺口時，B-source 填補是否可接受由 user 判斷
  → 就地封閉式問題，不重走 Phase 1

oracle_decl user oracle 分類完整性
  → 從目標技能 oracle_decl 識別哪些項目屬於「需要 user 提供資訊」是 agent 的分類操作
  → 可能遺漏某些 user oracle 項目，或誤將 tool oracle 納入強制維度
  → 邊界案例須向 user 確認後再分類

A-source 覆蓋充分性（以 oracle_decl 為基準）
  → 強制維度清單覆蓋了 oracle_decl 的 user oracle 項目，但不超出 oracle_decl 本身的範圍
  → 若目標技能的 oracle_decl 本身有遺漏，此覆蓋保證不超出 oracle_decl 的完整性
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

ground-wop 有 6 個執行階段（含初始路由）。Phase 1 與 Phase 2 可平行（無狀態依賴）；Phase 3 需 Phase 1 AND Phase 2 均完成；Phase 4 需 Phase 3；Phase 5 需 Phase 4。屬 Sequential Chain。

---

### Phase 0：模式路由

**intent**：在進入任何執行前，user 已明確選擇模式——（A）完整 A-source 模式（含 elicit-wop 互動）或（B）純結構性加強模式（Phase 1 由 agent 自問自答 oracle 問題；think-wop + coverage-wop 結構效益完整保留）。

**edges**：
- 向 user 提問：「要完整執行（含互動提供 A-source）/ 只用結構性加強（跳過 elicitation）？」
- 選 A → Phase 1（elicit-wop 互動）∥ Phase 2 → Phase 3 → Phase 4 → Phase 5
- 選 B → Phase 1（B-source 自答）∥ Phase 2 → Phase 3 → Phase 4 → Phase 5

**oracle**：N/A

**validation**：
- 正向：user 已選定模式（A 或 B）
- 反向：若 agent 自行假設模式未詢問 user，則此 phase 未通過

**completeness-termination**：user 是否已選定執行模式？

**output-compression**：`phase:0 mode:[A:full|B:structural]`

**context-requirements**：N/A（chain 起點）

---

### Phase 1：Oracle 維度填補（主 agent；可與 Phase 2 平行）

**intent**：目標技能 oracle_decl 中所有 user oracle 項目均已有對應值——Mode A 由 user 透過 elicit-wop 提供，Mode B 由 agent 以 B-source 自答；兩種模式都必須先形成問題再填值，不得跳過問題形成步驟。

**edges**：
- **Pre-step**（兩種模式均執行）：
  - 讀取目標技能的 oracle_decl 欄位
  - 識別其中屬於「需要 user 提供資訊才能解決」的項目（user oracle）；tool oracle 項目排除
  - 邊界案例（該項是否真需要 user 提供資訊）須向 user 確認後再分類
  - 將 user oracle 項目整理為「強制維度清單」
- **Mode A 路徑**：
  - 呼叫 elicit-wop，帶入：強制維度清單（必須覆蓋）+ 技能 intent（背景脈絡）
  - elicit-wop 終止前，確認強制維度清單中每個項目均有 user 提供的 A-source 值
- **Mode B 路徑**：
  - 對強制維度清單中每個項目，以 B-source 自答：根據任務描述、技能 intent、訓練知識，給出最合理的填補值
  - 自答完整性：每個強制維度項目均須有對應值（即使是「不適用於此任務」也需顯式填入，不得留空）
  - 自答結果即為此 Phase 的 oracle context 輸出
- 此 phase 不影響 Phase 2（可平行進行）

**oracle**：
- oracle_decl 項目的 user oracle vs tool oracle 分類（agent 判斷，邊界案例升格 user 確認）
- 強制維度清單是否完整（oracle_decl 本身可能有遺漏，此覆蓋不超出 oracle_decl 範圍）

**validation**：
- 正向：強制維度清單已從 oracle_decl user oracle 項目產出；清單中每個項目均有對應值（Mode A：user 提供；Mode B：B-source 自答）
- 反向：若強制維度清單未產出、或任一強制維度項目無對應值、或 Mode B 跳過問題形成直接進入 Phase 3（「形成問題 = 強制覆蓋」機制未觸發），則此 phase 未通過

**completeness-termination**（宣告依賴型）：oracle_decl 的所有 user oracle 項目是否均有對應值，且問題形成步驟是否已執行？

**output-compression**：`phase:1 mode:[A|B] mandatory_dims:[N] coverage:[N/N] source:[elicit-wop|B-source-self-answer]`

**context-requirements**：Phase 0 output-compression（確認模式）

---

### Phase 2：技能不變量讀取（獨立 subagent；可與 Phase 1 平行）

**intent**：目標技能 SKILL.md 除 commits 段落之外的所有內容已完整提取——commits 段落是唯一被排除的內容，其餘欄位與內容均原汁原味保留。

**edges**：
- 開獨立 subagent 執行
- 讀取目標技能的 SKILL.md，提取 commits 段落以外的所有內容
- 「commits 段落已排除」是唯一過濾條件，不枚舉欄位名稱——技能可能有任意欄位結構
- commits 排除理由：commits 是設計時的 B-source 假設具體化，在當前任務的 A-source 情境下適用性無保證
- 驗收為 tool oracle：「commits 段落是否已排除、其餘內容是否完整」，不需 user 介入

**oracle**：N/A

**validation**：
- 正向：commits 段落已排除；其餘所有欄位與內容完整保留
- 反向：若 commits 段落被納入、或任何其他欄位被遺漏，則此 phase 未通過

**completeness-termination**（宣告依賴型）：commits 段落是否已排除，其餘內容是否完整？

**output-compression**：`phase:2 skill:[skill_name] commits_excluded:true invariants_complete:true`

**context-requirements**：N/A（與 Phase 1 平行；輸入為目標技能路徑）

---

### Phase 3：動態 Commits 生成（獨立 subagent）

**intent**：think-wop 已以 Phase 1 oracle context（Mode A 為 user 提供，Mode B 為 B-source 自答）+ 技能不變量 + 任務材料為輸入，產生一組動態 commits——每條是路徑獨立的輸出不變量宣告，在此次任務情境下有實質內容。

**edges**：
- 開獨立 subagent 執行
- 呼叫 think-wop，問題形式：「執行 [技能 intent] 於 [任務描述]，以 [oracle context] 為情境，需要哪些輸出不變量才能確保品質？」
- think-wop 輸入：Phase 1 oracle context（來自 Phase 1，無論 Mode A/B 均須提供）+ 技能不變量（Phase 2）+ 任務材料
- 每條動態 commit 必須是路徑獨立的輸出屬性宣告，不得是執行步驟描述
- think-wop 的三向核查由 think-wop 自身保證，subagent 不另行驗收

**oracle**：think-wop 子空間路由是否最有成效（think-wop 自身的三向核查覆蓋此判斷）

**validation**：
- 正向：think-wop 已完成並產出 commits 清單；每條 commit 為路徑獨立的輸出屬性宣告
- 反向：若動態 commits 與目標技能原 commits 無實質差異（情境未反映於 commits）、或含執行步驟描述，則此 phase 未通過

**completeness-termination**（宣告依賴型）：think-wop 是否已完成並產出動態 commits 清單？

**output-compression**：`phase:3 commits:[N] all_output_properties:true`

**context-requirements**：Phase 1 output-compression（A-source 表，Mode A）；Phase 2 output-compression（技能不變量）

---

### Phase 4：Commits 覆蓋補全（獨立 subagent）

**intent**：coverage-wop 已掃描動態 commits，識別缺漏的輸出不變量維度；所有 GAP/Partial 格子已顯式處理；最終 exec list 已整合 Phase 3 產出與 coverage-wop 補充。

**edges**：
- 開獨立 subagent 執行
- 呼叫 coverage-wop，輸入：動態 commits（Phase 3）+ 技能不變量（Phase 2）+ A-source 表（Phase 1，Mode A）或任務材料（Mode B）
- 每個 GAP/Partial 格子顯式處理：真實缺口 → 補入新 commit；不適用 → 附理由記錄
- exec list 不需 user 確認（coverage-wop 結構性保證 + Phase 1 A-source 充分性已足夠）

**oracle**：coverage-wop 維度識別完整性（coverage-wop 自身的宣告依賴型機制保證）

**validation**：
- 正向：coverage-wop 已完成；所有 GAP/Partial 已顯式處理
- 反向：若 coverage-wop 中途中止或任一 GAP 未顯式處理，則此 phase 未通過

**completeness-termination**（宣告依賴型）：coverage-wop 是否已完成，所有 GAP 是否已顯式處理？

**output-compression**：`phase:4 gaps_found:[N] gaps_resolved:[N] exec_list:[final_N_commits]`

**context-requirements**：Phase 3 output-compression（動態 commits）；Phase 2 output-compression（技能不變量）；Phase 1 output-compression（A-source 表，Mode A）

---

### Phase 5：接地執行（主 agent）

**intent**：exec list 中的每條 commit 已按序執行，每步輸出依賴 A-source 表（Mode A）或接受 B-source（Mode B），遵守技能不變量中的 oracle 感知邊界與 edges 執行約束；所有執行中 A-source 缺口已就地處理。

**edges**：
- 按 exec list 序執行每條 commit
- Mode A：每步前確認相關 A-source 維度值；發現缺口 → 就地封閉式問題補充，更新 A-source 表後繼續（不重走 Phase 1）
- Mode B：所有 B-source 填補自動接受，不向 user 確認
- 遵守技能不變量中的 oracle_decl 感知邊界宣告（哪些判斷需向 user 確認）
- 遵守技能不變量中的 edges 執行約束（序列要求、前置條件、禁止模式等）

**oracle**：執行中 A-source 缺口的 B-source 可接受性（Mode A；就地詢問）

**validation**：
- 正向：所有 exec list commits 已執行；Mode A 下所有 B-source 填補均有 user 確認；技能 oracle 義務未省略
- 反向：Mode A 下靜默 B-source 填補（未就地詢問），則此 phase 未通過

**completeness-termination**（宣告依賴型）：exec list 是否已完整執行？

**output-compression**：N/A（chain 終點）

**context-requirements**：Phase 4 output-compression（exec list）；Phase 2 output-compression（技能不變量，含 oracle/edges）；Phase 1 output-compression（A-source 表，Mode A）

---

## Edges

```
階段序列約束
  → Phase 0 → Phase 1（Mode A）∥ Phase 2 → Phase 3 → Phase 4 → Phase 5
  → Phase 1 與 Phase 2 無狀態依賴，可平行；兩者均完成後才可進入 Phase 3
  → Mode B 跳過 Phase 1，直接 Phase 2 → Phase 3 → Phase 4 → Phase 5

Commits 禁止繼承
  → 目標技能的 commits 段落不得用於 Phase 5 執行
  → commits 是設計時的 B-source 假設具體化；每次執行必須從情境重新生成（Phases 3-4）

基礎設施層宣告
  → ground-wop 依賴三個工具：elicit-wop（Phase 1）/ think-wop（Phase 3）/ coverage-wop（Phase 4）
  → ground-wop 與 skill-creator-wop 同屬 WOP 基礎設施層，互不依賴；skill-creator-wop 不在 ground-wop 的依賴鏈中
  → Phase 3 的子空間分析工具固定為 think-wop；Phase 4 的覆蓋工具固定為 coverage-wop；不路由至其他工具

Subagent 架構
  → Phase 2、3、4 各自開獨立 subagent，context 互不污染
  → Phase 0（路由）、Phase 1（elicit 互動）、Phase 5（就地補問）由主 agent 執行
  → Phase 1（Mode A）與 Phase 2 subagent 可同時開啟，平行進行

純結構性加強模式的設計根據
  → Mode B 的結構性效益來源：Phase 1 仍執行問題形成步驟（識別 oracle_decl user oracle 項目並逐一自答），形成問題 = 識別出維度 = 強制覆蓋該維度
  → 原則：B-source 自問自答與完全跳過 Phase 1，在輸出結構上有質的差別——
    形成問題（即使 B-source 自答）= 識別出維度 = think-wop 的情境輸入包含此維度 = 強制覆蓋；
    跳過 Phase 1 = 維度從未被識別 = averaging 發生。
  → Mode B 禁止直接跳過 Phase 1：跳過 Phase 1 等同於完全不問，不是「結構性加強」，是 averaging

B-source 缺口處理
  → Mode A：發現缺口 → 就地封閉式問題 → 補入 A-source 表 → 繼續；不重走 Phase 1
  → Mode B：所有 B-source 填補自動接受，不向 user 確認

自指遞迴限制
  → ground-wop 不適用於以自身（ground-wop）為目標技能的場景
```
