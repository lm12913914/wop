# ground-wop

## Intent

對任意技能的任意執行，以 per-task oracle context 取代技能預設 commits，動態產生上下文接地的 exec graph——elicit-wop 生成問題並以 tool oracle 自答（結構性覆蓋效益來自提問框架本身，與是否等待 user 回答無關）；讀取目標技能全元素（含 commits 邊條萃取）並從 elicit oracle context 推導動態執行框架；think-wop 確定圖拓樸並填充接地節點；coverage-wop 補缺；依 exec graph 拓樸執行。

---

## Oracle Decl

```
oracle_decl user oracle 分類完整性
  → 從目標技能 oracle_decl 識別哪些項目屬於「需要 user 提供資訊」是 agent 的分類操作
  → 可能遺漏某些 user oracle 項目，或誤將 tool oracle 納入強制維度
  → 邊界案例須向 user 確認後再分類

Oracle 維度覆蓋充分性（以 oracle_decl 為基準）
  → 強制維度清單覆蓋了 oracle_decl 的 user oracle 項目，但不超出 oracle_decl 本身的範圍
  → 若目標技能的 oracle_decl 本身有遺漏，此覆蓋保證不超出 oracle_decl 的完整性
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

ground-wop 有 5 個執行階段。Phase 1 與 Phase 2 Part A 可平行（無狀態依賴）；Phase 2 Part B 需 Phase 1 完成；Phase 3 需 Phase 1 AND Phase 2 均完成；Phase 4 需 Phase 3；Phase 5 需 Phase 4。屬 Sequential Chain。

---

### Phase 1：Oracle 維度填補（獨立 subagent；可與 Phase 2 Part A 平行）

**intent**：目標技能 oracle_decl 中所有 user oracle 項目均已有對應 tool oracle 自答值——elicit-wop 執行提問框架（結構性覆蓋效益來自框架本身），由 agent 以 tool oracle 自答所有問題。

**edges**：
- **Pre-step**（若有目標技能）：
  - 讀取目標技能的 oracle_decl 欄位
  - 識別其中屬於「需要 user 提供資訊才能解決」的項目（user oracle）；tool oracle 項目排除
  - 邊界案例（該項是否真需要 user 提供資訊）須向 user 確認後再分類
  - 將 user oracle 項目整理為「強制維度清單」
  - 若無目標技能：強制維度清單為空，elicit 完全從任務描述自行探索
- 呼叫 elicit-wop，帶入強制維度清單（必須覆蓋）+ 任務描述（背景脈絡）
- elicit-wop 生成每個問題後由 agent 立即以 tool oracle 自答（根據任務描述、技能 intent、訓練知識給出最合理填補值）；不等待 user 輸入
- elicit-wop 終止前，確認強制維度清單中每個項目均有對應 tool oracle 自答值
- **受眾先驗模型（[audience-prior]）**（elicit-wop 完成後、[procedural-schema] 之前執行）：
  - 以 B-source 自答：「此任務的目標受眾是誰？各受眾群體的先驗認知狀態：（1）可能已知什麼、（2）可能帶著什麼典型誤解或認知缺口、（3）需要什麼認知操作才能達成 nominal goal？」
  - 受眾線索優先從任務描述萃取（角色、場景、用途等明確標記）；無明確線索時從任務類型與 domain 推斷默認受眾
  - 產出：`[audience-prior]` 加入 oracle context，作為 [procedural-schema] 的校準輸入
- **程序性知識激活（[procedural-schema]）**（[audience-prior] 完成後執行）：
  - 以 B-source 識別任務類型（說明型 / 分析型 / 設計型 / 產出型 / 評估型等；任務類型不明確時枚舉候選集後逐一激活）
  - 攜帶 `[audience-prior]`，對已識別的任務類型呼叫 think-wop：「此任務類型作為一個認知行為，其核心結構是什麼？執行成功時對象（受眾/讀者）發生了什麼認知事件？執行失敗時通常在哪裡斷掉？已知受眾先驗狀態：[audience-prior]——針對此受眾，哪些誤解最需要被明確處理？哪些認知事件是對此受眾最重要的成功條件？有哪些輸出形式（格式、結構、錨點）適合此任務類型與受眾組合的認知目標？此任務分解後的各主要輸出節點，各自需要什麼認知拓樸類型？（收斂型：多線索→單結論 / 發散型：單主題→多向探索 / 對比型：多維度→差異矩陣 / 複合型：上述組合）——各拓樸類型選擇依據是什麼？」
    - think-wop 負責子空間選擇並在對應數學結構內深探（此問題通常路由至有向圖類——映射認知事件的因果鏈；或商空間類——枚舉認知框架的構成要素）
    - think-wop 的 anti-averaging 閘確保框架激活不退化為直覺列舉
  - think-wop 產出結果作為 `[procedural-schema]` 加入 oracle context，供後續 [cognitive-ops] 步驟使用；[procedural-schema] 激活的是任務類型的認知框架（普遍適用），非 domain 特定的內容方法
  - think-wop 產出的拓樸識別結果作為 `[output-topology]` 加入 oracle context（格式：節點主題 → 拓樸類型及選擇依據）；供 Phase 3 3b 節點填充時作為形狀約束輸入
- **認知操作維度追加**（[procedural-schema] 激活完成後執行）：
  - 若 oracle context 識別出多個消費者類型（讀者類型、使用者角色、用途場景等），檢驗 nominal goal 是否對所有類型均對應相同認知操作
  - 判斷問題：「各消費者類型在達成此 nominal goal 時，需要的認知操作是否相同？」
    - 是 → 不追加；統一策略已合法
    - 否 → 對每個消費者類型，以 B-source 自答：「此類型達成 nominal goal 實際需要什麼認知操作？（理解因果 / 定位邊界 / 應用情境 / 評估取捨 / 辨識實例 / 其他）」；從 [procedural-schema] 的認知框架中取對應的框架要素（失效斷點、輸出形式偏好等）一併帶入
    - [procedural-schema] 與 [cognitive-ops] 出現方法選擇衝突時（例如 [cognitive-ops] 要求類比但 [procedural-schema] 識別出此 domain 類比有誤導風險）→ 顯式記錄張力，不得靜默取平均
  - 自答結果作為 `[cognitive-ops]` 加入 oracle context，供 Phase 2 Part B 推導 [B-edges] 時使用
- 此 phase 不影響 Phase 2 Part A（可平行進行）

**oracle**：
- oracle_decl 項目的 user oracle vs tool oracle 分類（agent 判斷，邊界案例升格 user 確認）
- 強制維度清單是否完整（oracle_decl 本身可能有遺漏，此覆蓋不超出 oracle_decl 範圍）

**validation**：
- 正向：強制維度清單已從 oracle_decl user oracle 項目產出（無目標技能時清單為空）；清單中每個項目均有 tool oracle 自答值；elicit-wop 問題形成步驟已執行；[audience-prior] 已激活（含受眾群體識別、先驗知識、典型誤解、所需認知操作）；[procedural-schema] 已攜帶 [audience-prior] 激活（含受眾校準版認知框架：成功認知事件、失效斷點、受眾前置誤解、適配輸出形式）；[output-topology] 已激活（各輸出節點 → 拓樸類型及選擇依據）；[cognitive-ops]（若多消費者類型）從 [procedural-schema] 取認知框架要素並對應各消費者類型
- 反向：若強制維度清單未產出、任一強制維度項目無對應值、跳過問題形成步驟直接進入後續 phase、[procedural-schema] 激活步驟被跳過、或 [output-topology] 未產出，則此 phase 未通過

**completeness-termination**（宣告依賴型）：oracle_decl 的所有 user oracle 項目是否均有 tool oracle 對應值，且問題形成步驟是否已執行？

**output-compression**：`phase:1 mandatory_dims:[N] coverage:[N/N] source:tool-oracle-self-answer audience_prior:[受眾群體→先驗狀態|誤解] procedural_schema:[task_type:任務類型 audience_calibrated:true cognitive_frame:[成功事件|失效斷點|前置誤解|輸出形式]] output_topology:[節點主題→拓樸類型] cognitive_ops:[消費者類型→操作|N/A]`

**context-requirements**：N/A（chain 起點）

---

### Phase 2：全元素讀取 + 執行框架推導（獨立 subagent）

**intent**：目標技能的全元素已完整提取，commits 邊條已萃取為 [A-commit-edges]，elicit oracle context 已推導為動態 intent / edges / oracle_decl（[B] 來源），兩者合併為接地執行框架——若無目標技能，接地執行框架全部來自 [B] 推導，且以 coverage-wop 識別的任務型品質維度作為 [dynamic-invariants]，為 Phase 3a 提供結構化的節點種子。

**edges**：
- 開獨立 subagent 執行
- **Part A（有目標技能時執行；可與 Phase 1 平行）：**
  - 讀取目標技能完整 SKILL.md（含 commits 段落，不過濾任何段落）
  - 技能不變量提取：intent、oracle_decl、edges 欄位 = [A-invariants]（完整保留）
  - Commits 邊條萃取：遍歷每條 commit，提取其 `edges` 欄位內容 = [A-commit-edges]
    - 萃取義務：commit edges 是 domain-specific 執行義務宣告，在 oracle context 替換後仍有效
    - 不萃取對象：commit 的 intent、validation、completeness-termination 等（這些是設計時具體化，不繼承）
    - commits 本身不繼承至 Phase 5 執行；僅萃取其 edges 欄位
  - 架構類型萃取：提取 commits 段落起首的「主類型宣告」+ 終止 commit 的 completeness-termination 退出條件結構 = [A-arch-type]
  - Iterator 狀態語義萃取（僅 Iterator 型）：提取每輪 commit 的 output-compression 格式 + context-requirements 指向 = [A-iter-state]（非 Iterator 型標記 N/A）
  - Part A 產出：[A-invariants] + [A-commit-edges] + [A-arch-type] + [A-iter-state]；[dynamic-invariants] = N/A
- **Part B（需 Phase 1 完成後執行）：**
  - 從 Phase 1 elicit oracle context 推導：
    - 動態 intent：此次執行的成功條件（從 oracle context 各維度識別）；取代目標技能靜態 intent 成為 Phase 3 的執行目標；靜態 intent 僅作 domain 背景參照，不直接驅動 think-wop
    - 動態 edges [B]：oracle context 各維度對應的執行義務
    - 動態 oracle_decl [B]：elicit 識別的感知邊界缺口（對應此次執行情境）
  - Part B 產出：動態 intent + [B-edges] + [B-oracle-gaps]
- **Part C（Part B 完成後執行，有無目標技能均執行）：**
  - 呼叫 coverage-wop，問：「此類任務的輸出需要覆蓋哪些正交品質維度？」
  - **無目標技能時**：
    - 輸入：任務描述 + 動態 intent + oracle context
    - coverage-wop 識別所有相關維度 → 每個非 N/A 維度 = 一個 [dynamic-invariant]
    - Part C 產出：[dynamic-invariants]（全維度表，含可觀察判斷標準）
  - **有目標技能時**：
    - 輸入：任務描述 + 動態 intent + oracle context + [A-commit-edges]（作為「已覆蓋項」背景）
    - coverage-wop 問：「給定以上已有執行義務，哪些品質維度尚未被顯式覆蓋？」
    - agent 對每個 coverage-wop 識別的維度判斷：若 [A-commit-edges] 中無對應項目 → 列為 [dynamic-supplement-dims]
    - Part C 產出：[dynamic-supplement-dims]（delta 維度表，可為空）
    - delta 判斷為 tool oracle；邊界案例（某 edge 是否隱含覆蓋某維度）升格 user 確認
- **合併（Part A/B/C 均完成後執行）：**
  - [A-invariants] + [A-commit-edges] + [B-edges] + [B-oracle-gaps] = 接地執行框架（主框架）
  - 標記每條 edge 的來源（[A] 技能提取 / [B] elicit 推導 / [合併] 兩者一致）
  - 若有目標技能：附加 [dynamic-supplement-dims] 作為補充維度（可為空）
  - 若無目標技能：[A-invariants] = 空，[A-commit-edges] = 空，接地執行框架來自 [B] + [dynamic-invariants]
- 驗收為 tool oracle：commits 萃取對象是 edges 欄位而非 commit 結構，不需 user 介入

**oracle**：N/A（tool oracle 驗收）

**validation**：
- 正向（有目標技能）：完整 SKILL.md 已讀入；commits 段落已遍歷並萃取每條 commit 的 edges 欄位；[B] 推導已完成（動態 intent + [B-edges] + [B-oracle-gaps]）；合併執行框架標記來源
- 正向（有目標技能）：完整 SKILL.md 已讀入；[B] 推導已完成；coverage-wop 已執行並產出 [dynamic-supplement-dims]（可為空）；合併執行框架標記來源
- 正向（無目標技能）：[B] 推導已完成；coverage-wop 已識別 [dynamic-invariants]；合併執行框架來自 [B] + [dynamic-invariants]
- 反向：若 Part C 未執行（無論有無技能）、或無目標技能但 [dynamic-invariants] 未產出、或有目標技能但 delta 判斷未完成，則此 phase 未通過

**completeness-termination**（宣告依賴型）：[A] 全元素提取是否完成（或確認無目標技能）？[B] 推導是否完成？Part C coverage-wop 是否執行並產出結果？合併執行框架是否已產出？

**output-compression**：`phase:2 skill:[skill_name|none] A_invariants:[true|N/A] A_commit_edges:[N條|N/A] A_arch_type:[SC|OP|Iterator|CondBranch|DynProp|N/A] A_iter_state:[格式描述|N/A] B_edges:[N條] dynamic_invariants:[N維度|N/A] dynamic_supplement_dims:[N維度|none] merged_framework:true`

**context-requirements**：Phase 1 output-compression（oracle context，用於 Part B 推導）

---

### Phase 3：Exec Graph 生成（獨立 subagent）

**intent**：exec graph 已產出——3a 依 [A-arch-type] 確定圖拓樸（節點數、邊、back-edge 是否存在、Iterator 退出條件具體化），3b 以 think-wop 填充每個節點的實質內容；每個節點是路徑獨立的輸出不變量宣告，在此次任務情境下有實質內容，且滿足接地執行框架中的 [A] 和 [B] 邊條義務。

**edges**：
- 開獨立 subagent 執行
- **3a（圖拓樸實例化）**：
  - **有目標技能時**：
    - 主圖從 [A-arch-type] 實例化（節點數、邊、back-edge、退出條件同前）
    - 若 [dynamic-supplement-dims] 非空：將每個補充維度追加為獨立 OP 節點，掛在主圖末端（不修改主圖內部結構）
    - 補充節點標記來源：[C-supplement]
  - **無目標技能時**：
    - 輸入 [dynamic-invariants]（Phase 2 Part C 產出）+ 動態 intent + oracle context
    - 以 [dynamic-invariants] 維度數確定節點數（每個獨立維度 = 一個節點）
    - 以維度間依賴關係選擇拓樸：維度有執行順序依賴 → SC；維度彼此獨立 → OP；維度需迭代精化 → Iterator
    - 執行強度標示義務：動態推導不變量屬宣告依賴型強度（宣告集合 = [dynamic-invariants] 維度表）
    - Phase 5 輸出起始處標示：「以動態推導不變量執行（宣告依賴型強度）」
  - 圖拓樸固定後才進入 3b，不得跳過
- **3b（節點填充）**：
  - 對每個節點，以 think-wop 填充：輸入為「此節點在 graph 中的位置 + oracle context（含 [output-topology] 拓樸類型約束）+ 該節點對應的 [A-commit-edges]（若有）」
  - think-wop 問題形式：「在 [graph 位置]，以 [oracle context] 為情境，此節點的認知拓樸類型為 [output-topology 對應值]——需要哪些輸出不變量確保此節點目標達成？」
  - 每個節點必須是路徑獨立的輸出屬性宣告，不得是執行步驟描述
  - 每個節點必須包含 **[completion-signal]**：「此節點的輸出不變量在最終輸出中成立的可觀察條件是什麼？」（格式：若輸出包含 X 且 X 滿足 Y，則此節點成立）
  - think-wop 的三向核查由 think-wop 自身保證，subagent 不另行驗收

**oracle**：think-wop 子空間路由是否最有成效（think-wop 自身的三向核查覆蓋此判斷）

**validation**：
- 正向：3a 已固定圖拓樸（有 [A-arch-type] 依據或有推導根據）；3b 已填充所有節點；每個節點為路徑獨立的輸出屬性宣告；節點能反映 [A-commit-edges] 的執行義務；每個節點包含 [completion-signal]（可觀察條件宣告）
- 反向：若 3a 被跳過（直接生成平面清單，無圖結構）、節點含執行步驟描述、未反映 [A-commit-edges] 義務、或節點缺少 [completion-signal]，則此 phase 未通過

**completeness-termination**（宣告依賴型）：3a 圖拓樸是否已固定，3b 所有節點是否均已填充？

**output-compression**：`phase:3 exec_graph:[topology:[SC|OP|Iterator|CondBranch|DynProp] nodes:[N] back_edge:[Y|N] exit_cond:[描述|N/A]] nodes_filled:true`

**context-requirements**：Phase 1 output-compression（oracle context）；Phase 2 output-compression（接地執行框架，含 [A-arch-type] + [A-iter-state]）

---

### Phase 4：Commits 覆蓋補全（獨立 subagent）

**intent**：coverage-wop 已掃描 exec graph 節點，識別缺漏的輸出不變量維度；所有 GAP/Partial 格子已顯式處理；最終 exec graph 已整合 Phase 3 產出與 coverage-wop 補充。

**edges**：
- 開獨立 subagent 執行
- 呼叫 coverage-wop，輸入：exec graph 節點（Phase 3）+ Phase 2 接地執行框架 + Phase 1 oracle context
- 每個 GAP/Partial 格子顯式處理：真實缺口 → 補入新 commit；不適用 → 附理由記錄為「不可能格子」

**oracle**：coverage-wop 維度識別完整性（coverage-wop 自身的宣告依賴型機制保證）

**validation**：
- 正向：coverage-wop 已完成；所有 GAP/Partial 已顯式處理
- 反向：若 coverage-wop 中途中止或任一 GAP 未顯式處理，則此 phase 未通過

**completeness-termination**（宣告依賴型）：coverage-wop 是否已完成，所有 GAP 是否已顯式處理？

**output-compression**：`phase:4 gaps_found:[N] gaps_resolved:[N] exec_graph:[final_N_nodes]`

**context-requirements**：Phase 3 output-compression（動態 commits）；Phase 2 output-compression（接地執行框架）；Phase 1 output-compression（oracle context）

---

### Phase 5：接地執行（獨立 subagent）

**intent**：exec graph 中的每個節點已按圖結構執行（Iterator 型包含回邊循環直至退出條件成立），遵守接地執行框架中的 oracle 感知邊界與 edges 執行約束（[A-invariants] 頂層 edges、[A-commit-edges]、[B-edges]）；所有 tool oracle 填補自動接受。

**edges**：
- 按 exec graph 拓樸執行每個節點（SC 型按序、OP 型並行、Iterator 型含回邊循環直至退出條件成立）
- **[extract-step]**（每個節點執行完成後立即執行，包含兩個問題）：
  - **Part 1（規格符合核查）**：「此節點的執行輸出是否滿足節點 [completion-signal] 宣告的可觀察條件？」
    - 滿足 → 進入 Part 2
    - 不滿足 → 補充輸出直至 [completion-signal] 成立後，再進入 Part 2
  - **Part 2（前沿擴展核查）**：「此節點的輸出是否揭示了當前 exec graph 尚未覆蓋的分析缺口？」
    - 有缺口 → 具體化為路徑獨立的輸出屬性宣告，追加至 exec graph 尾端後繼續執行；新節點受同樣 [B-edges] / [A-commit-edges] 約束
    - 無缺口 → 繼續下一個預定節點
- 遵守 Phase 2 接地執行框架中的 oracle_decl 感知邊界宣告（哪些判斷需向 user 確認）
- 遵守接地執行框架中的 edges 執行約束（[A-invariants] 頂層 edges 的 domain 約束 + [A-commit-edges] 的 domain-specific 義務 + [B-edges] 的 oracle 義務）
- tool oracle 填補自動接受，不向 user 確認
- **受眾先驗對照（[audience-prior-check]）**（exec graph 所有節點執行完成後、輸出前執行）：
  - 以 Phase 1 `[audience-prior]` 的受眾群體清單，逐群對照草稿輸出：
    - 此群體的「典型誤解或認知缺口」：草稿中是否有段落顯式處理？
    - 此群體「所需的認知操作」：草稿中是否有對應的輸出結構 / 錨點支持？
  - 識別缺口：任一受眾群體的任一需求未被覆蓋 → 標記為缺口，補入對應段落或調整段落順序
  - 無缺口 → 確認通過，直接進入輸出
  - 若 Phase 1 未產出 [audience-prior]（無受眾識別結果）→ 跳過此步驟
- **產物邊界標示**（條件執行）：
  - 若 Phase 2 動態 intent 的成功條件為「使用者閱讀某個獨立產物（解釋 / 報告 / 分析等）」→ Phase 5 輸出前以固定格式標示產物邊界：
    ```
    ---
    ## 📄 產物
    ```
  - 若動態 intent 的成功條件是「執行過程本身即為產物」（使用者需要閱讀所有 phases 的執行紀錄）→ 跳過此邊界標示

**oracle**：N/A

**validation**：
- 正向：exec graph 所有節點已按拓樸執行；接地執行框架中的 oracle 義務未省略；[A-commit-edges] 義務在對應輸出段落中可辨識；[audience-prior-check] 已執行（所有受眾群體需求均已對照，缺口已補入或確認無缺口）
- 反向：若 [A-commit-edges] 義務靜默省略、或 [audience-prior] 存在但 [audience-prior-check] 被跳過、或 [extract-step] 被系統性跳過（而非確認無缺口後繼續），則此 phase 未通過

**completeness-termination**（宣告依賴型）：exec graph 所有節點是否已按拓樸執行完畢，且最後一輪 [extract-step] 未產出新節點？

**output-compression**：N/A（chain 終點）

**context-requirements**：Phase 4 output-compression（exec graph）；Phase 2 output-compression（接地執行框架，含 oracle/edges 及 [A-arch-type]）；Phase 1 output-compression（oracle context）

---

## Edges

```
階段序列約束
  → Phase 1 與 Phase 2 Part A 無狀態依賴，可平行
  → Phase 2 Part B 需 Phase 1 完成（Part B 使用 Phase 1 oracle context）
  → Phase 3 需 Phase 1 AND Phase 2 均完成；Phase 4 需 Phase 3；Phase 5 需 Phase 4

Commits 邊條萃取義務
  → Phase 2 必須遍歷目標技能的 commits 段落，萃取每條 commit 的 edges 欄位 = [A-commit-edges]
  → 萃取對象是執行義務宣告（edges 欄位），不是 commit 結構（intent / validation / completeness-termination 等）
  → commits 本身不得直接繼承至 Phase 5 執行——commits 是設計時的泛化假設具體化（以訓練知識為基礎，非當前情境特定）；每次執行必須從情境重新生成（Phases 3-4）
  → commits 邊條萃取是「在不繼承 commits 的前提下保留其 domain-specific 執行義務」的機制

架構類型萃取義務
  → Phase 2 Part A 必須同時萃取 [A-arch-type]（主類型宣告 + 退出條件結構）
  → Iterator 型額外萃取 [A-iter-state]（output-compression 格式 + context-requirements 指向）
  → [A-arch-type] 是 Phase 3a 圖拓樸實例化的前置；沒有 [A-arch-type]，Phase 3 生成 exec graph 時會 average 成平面清單（丟失 Iterator 回邊、SC 狀態鏈等結構）

[B] 推導義務
  → Phase 2 Part B 必須從 Phase 1 elicit oracle context 推導動態 intent / edges / oracle_decl
  → [B] 推導是接地執行框架的核心——沒有 [B] 推導，oracle context 的信息無法進入執行約束層
  → 無目標技能時：Part B + Part C 共同完成框架推導（Part B 提供 oracle 義務，Part C 提供品質維度）

Part C coverage-wop 執行義務（有無目標技能均適用）
  → Phase 2 Part C 必須執行 coverage-wop，不得因有目標技能而跳過
  → 有目標技能時：coverage-wop 以 [A-commit-edges] 為「已覆蓋項」背景，產出 [dynamic-supplement-dims]（delta，可為空）
  → 無目標技能時：coverage-wop 產出 [dynamic-invariants]（全維度表）
  → [dynamic-invariants] / [dynamic-supplement-dims] 的完整性屬宣告依賴型（以 coverage-wop 維度表為宣告集合）
  → 有補充維度時，Phase 3a 將其追加為 OP 節點；Phase 5 輸出補充維度段落時標示來源：[C-supplement]
  → 無目標技能時，Phase 5 輸出起始處標示：「以動態推導不變量執行（宣告依賴型強度）」

基礎設施層宣告
  → ground-wop 依賴四個工具：phase-preproc-wop（每個 subagent 第一步）/ elicit-wop（Phase 1）/ think-wop（Phase 1 [procedural-schema] + Phase 3）/ coverage-wop（Phase 2 Part C + Phase 4）
  → ground-wop 與 skill-creator-wop 同屬 WOP 基礎設施層，互不依賴；skill-creator-wop 不在 ground-wop 的依賴鏈中
  → Phase 1 的程序性知識激活工具固定為 think-wop；Phase 3 的節點填充工具固定為 think-wop；Phase 2 Part C 與 Phase 4 的覆蓋工具固定為 coverage-wop；不路由至其他工具

Subagent 架構
  → Phase 1、2、3、4、5 各自開獨立 subagent，context 互不污染
  → **每個 subagent 的第一個動作**：呼叫 phase-preproc-wop，傳入此 phase brief，取得相關 lens edges 用於本 phase 所有操作判斷
  → Lens 信息傳播鏈：lens 不只讓各 Phase 各自執行得更好，而是確保跨原則維度從 Phase 1 oracle context 沿信息鏈傳播到 Phase 5 執行約束
      Phase 1 oracle context 的維度缺失 → Phase 2 B-edges 缺失 → Phase 5 執行約束缺失（下游無法補入上游未問的問題）
  → Phase 1 與 Phase 2 subagent 可同時開啟，Phase 2 Part A 先行，Phase 2 Part B 等 Phase 1 output-compression 傳入後執行
  → 各 phase 之間的狀態傳遞靠 output-compression 而非 context 殘留
  → Phase 1 獨立 context 確保 elicit-wop 在不受後續 phase context 壓縮的情況下完整執行

Tool Oracle 自答設計根據
  → 結構性覆蓋效益來源：elicit-wop 的提問框架本身——elicit-wop 生成問題 = 識別出維度 = 強制覆蓋該維度；此效益與 user 是否回答無關
  → 禁止跳過 elicit-wop：跳過 elicit-wop = 維度從未被識別 = averaging 發生，不是「直接進入執行」

Lens 與 Skill 分層
  → Skill 編碼「在此 domain，什麼執行結構能可靠產出結果」——domain-specific 執行程序
  → Lens 編碼「為什麼某些操作需要特定約束」——跨原則的結構性理由，不依賴 domain
  → Skill 是 lens 的 runtime 宿主；lens 讓 skill 的執行知道「為什麼不能省略某個步驟」
  → Terminal skill 設計方向：在 oracle_decl / edges 中顯式引用相關 lens edges，使 skill 攜帶 routing hint；
      降低每次讀完整 lens 的必要性，同時保留跨原則洞見
  → Lens + clean context 是 WOP 效力的核心機制：lens 激活跨原則洞見，clean context 確保 lens 的注意力不被前序歷史稀釋；
      兩者缺一，lens 形式存在但功能衰減（被歷史 averaging 拉回）

自指遞迴限制
  → ground-wop 不適用於以自身（ground-wop）為目標技能的場景
```

