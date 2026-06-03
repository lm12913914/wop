---
name: think-wop
description: >
  思考問題的統一入口。
  對任意問題選擇對應的數學空間結構，在子空間內深探，
  不因未劃分子空間而退化為 averaging。
  支援 framing 在思考過程中被修訂（J→A back-edge）；
  多輪相關性剪枝與 context revisit 偵測確保收斂，最多重試 10 次。
---

# think-wop

## Intent

接收可答型問題，在允許 framing 修訂的思考過程中（revision cycle + J→A back-edge 機制），輸出與最終收斂 framing 語義一致的可行動答案；最終輸出具備 if-then 結構與可辨識的累積結論段落。若 framing 在 10 輪內未收斂，輸出明確的失敗報告（說明哪條 back-edge 達到上限及已嘗試的修訂軌跡）。

---

## Oracle Decl

```
Think-wop 子技能介面相容性
  → think-wop 依賴 internal-think-wop 的 frame_check 輸出格式可被解讀
  → internal-think-wop 版本更新若改變輸出格式，agent 結構性感知不到此不相容
  → sub-skill 黑盒風險（user oracle）

Think-wop 終態輸出品質
  → Commit 9 委派 internal-think-wop 執行 E/F/G，但最終 cycle 的操作結論
    是否達到 internal-think-wop E/F/G 的輸入品質要求，agent 無法事前確認
  → sub-skill 黑盒風險（user oracle）

Original question 語義漂移的邊界判定
  → A₁...Aₙ 的 framing 修訂是否已導致問題本身語義漂移（修訂的是假設而非問題），
    tool oracle 可初步判斷；邊界情況升格 user oracle
```

---

## Commits

**主類型宣告：Iterator + SC 組合型（含 back-edge cyclic 語義擴展）**

Iterator（Commits 1–2）管理 revision cycles；SC 外層序列（Commit 2 → Commit 9）確保終止後才執行 terminal phase；OP 型不變量（Commits 3–8）跨越所有 cycles 持續有效。Provisional commits（A/B/C/J，在每輪 internal-think-wop 委派內執行）cycle-local 不可撤銷；global commits（E/F/G，在 Commit 9 執行）全局不可撤銷。

---

### Commit 1（Iterator per-iteration）：Cycle 執行

**intent**：每個 revision cycle 完成了完整的 internal-think-wop A→B→C→J 執行（委派，停在 J），在 J 的 frame_check 結果基礎上做出了 back-edge 觸發決策，cycle state 已更新；不存在在 J 輸出前做出觸發決策的情況。

**edges**：
- internal-think-wop 呼叫約束介面：傳入 `{original_problem, current_framing, accumulated_global_commits_summary}`；執行範圍限定為 A→B→C→J，禁止執行 E/F/G
- 首輪初始化（無前輪 output-compression 時）：back-edge state 初始化為 `{fire_counter:0, context_history:[], active_flag:true}`；不得依賴 context 殘留
- 觸發決策序列（J 輸出後才執行，按序）：
  1. frame_check = pass → 不觸發，cycle 成功結束
  2. frame_check = modified：
     (a) 相關性剪枝：給定當前 global commits，此 back-edge 觸發前提是否仍可滿足？否 → active=false，結束
     (b) Context revisit：此次 context 是否與 context_history 中某次語義等價？是 → active=false，結束
     (c) fire_counter++ → ≥ 10？是 → 宣告失敗終止；否 → 觸發 back-edge，context transfer：`{矛盾描述（一句話）+ global commits 摘要（壓縮）}`，更新 state，進入下一輪
  3. frame_check = escalated（強約束維度失效）：暫停執行，輸出「等待 user 確認：[矛盾描述]」；user 確認修訂 → 進入 modified 決策路徑；user 確認不修訂 → 視為 pass，cycle 結束

**oracle**：internal-think-wop 子技能的 frame_check 輸出格式是否可被可靠解讀（記入 oracle_decl）

**validation**：
- 正向：包含 internal-think-wop 執行記錄 + J frame_check 結果 + 觸發決策記錄 + 更新後 cycle state
- 反向：若觸發決策在 J 輸出前做出、或 cycle state 未更新、或 E/F/G 在此 commit 內執行，則此 commit 未通過

**completeness-termination**：J 結果已出現，觸發決策已記錄，state 已更新？（宣告依賴型）

**output-compression**：`cycle:[N] frame_check:[pass|modified|escalated] back_edge:[triggered|pruned:reason|pass] counters:[{id:count}] active_edges:[list]`

**context-requirements**：前輪 Commit 1 output-compression（cycle state）；首輪：目標問題輸入

---

### Commit 2（Iterator at-termination）：終止狀態宣告

**intent**：整個執行的終止狀態已宣告為 {success} 或 {failure} 之一，附有可觀察的支撐依據；E/F/G 只在 success 宣告後執行。

**edges**：終止宣告必須先於 Commit 9；不允許「部分成功」「大致通過」等非許可終止狀態

**oracle**：N/A（success/failure 判斷均為 tool oracle，計數與集合狀態可觀察）

**validation**：
- 正向：輸出包含 success（依據 active_edges=∅）或 failure（依據 counter=10 的 edge ID）
- 反向：若終止宣告缺依據，或 E/F/G 在 failure 後執行，則此 commit 未通過

**completeness-termination**：success 或 failure 宣告是否有明確可觀察依據？（宣告依賴型）

**output-compression**：`termination:[success|failure:edge_id] evidence:[active_edges=∅|counter=10:id]`

**context-requirements**：所有前輪 Commit 1 output-compression（active_edges + counter 狀態）

---

### Commit 3（OP，數學保證型）：終止空間完備性

**intent**：每個 back-edge 的生命週期必然終止於三種狀態之一——相關性剪枝（active=false，依據：global commits 使觸發前提不可滿足）/ context revisit 剪枝（active=false，依據：context 語義等價）/ fire_counter=10（依據：計數記錄）——不存在任何 back-edge 落在三種之外。

**edges**：N/A（OP commit）

**oracle**：相關性剪枝的判斷正確性（tool oracle）

**validation**：
- 正向：每個 back-edge 執行結束時的狀態記錄顯示落在三種終止狀態之一
- 反向：若存在某 back-edge 既非已剪除也非 counter=10，則此 commit 未通過

**completeness-termination**：所有 back-edges 均有明確終止狀態記錄？（宣告依賴型，以 back-edge 集合為宣告集）

**output-compression**：N/A　　**context-requirements**：N/A

---

### Commit 4（OP，原則約束型）：語義邊界禁區與分類完整性

**intent**：輸出中不包含以下任何模式：(a) E/F/G 在 active_edges 非空時執行，(b) 某 back-edge 的 fire_counter > 10 但執行繼續，(c) 某 provisional commit 的結果在其所在 cycle 結束前被宣告跨輪不可撤銷；且所有執行中的 commits 均已分類為 provisional（A/B/C/J）或 global（E/F/G）之一，無未分類。

**edges**：N/A（OP commit）

**oracle**：N/A

**validation**：
- 正向：無三種禁止模式；每個 commit 執行記錄有 provisional/global 標記
- 反向：若任一禁止模式出現，或任一 commit 無分類標記，則此 commit 未通過

**completeness-termination**：三種禁止模式均未出現，且所有 commits 均有分類標記？（宣告依賴型）

**output-compression**：N/A　　**context-requirements**：N/A

---

### Commit 5（OP，漸進型 + 幾何設計型 per-element）：Back-edge 狀態結構與單調性

**intent**：每個 back-edge 的狀態記錄包含完整四元素結構 `{edge_id, fire_counter[0–10], context_history[], active_flag[T/F]}`；active back-edge set 的大小在整個執行過程中單調非增（剪枝後元素數不逆轉增加）。

**edges**：N/A（OP commit）

**oracle**：N/A

**validation**：
- 正向：每個 back-edge 狀態含四元素；active set 大小序列在所有時間戳單調非增
- 反向：若某 back-edge 狀態記錄缺少任一元素，或 active set 在某點增加，則此 commit 未通過

**completeness-termination**：所有 back-edge 狀態含四元素，且 active set 單調非增？（宣告依賴型）

**output-compression**：N/A　　**context-requirements**：N/A

---

### Commit 6（OP，關係拓樸型 + 層次一致型）：Back-edge 拓樸與可追溯性

**intent**：J→A back-edge 在執行前已顯式宣告（方向：J 指向 A）；每次觸發時 context transfer 的內容格式為「矛盾描述（一句話）+ 當前 global commits 摘要（壓縮）」而非完整執行歷史；且每次 back-edge 觸發後，A₂ 的 framing 修訂理由可在 J 的矛盾描述中找到直接根據。

**edges**：N/A（OP commit）

**oracle**：A₂ 修訂理由與 J 矛盾描述的語義可追溯性（邊界情況 tool oracle）

**validation**：
- 正向：執行前有 J→A 宣告；每次觸發的 context transfer 內容符合格式；A₂ 的每次修訂有 J 根據
- 反向：若 context transfer 為完整歷史，或 A₂ 引入 J 未偵測到的新假設，則此 commit 未通過

**completeness-termination**：J→A 宣告是否存在，context 格式是否正確，A₂→J 可追溯性是否成立？（宣告依賴型）

**output-compression**：N/A　　**context-requirements**：N/A

---

### Commit 7（OP，保存型）：原始問題與 Global Commits 保存

**intent**：A₁…Aₙ 的所有 framing 修訂中，original_q 的語義核心保持不變（修訂的是 framing 假設，不是問題本身）；每輪 cycle 的 context-requirements 中包含前序所有 global commits 摘要，不遺失。

**edges**：N/A（OP commit）

**oracle**：original_q 語義是否漂移（邊界情況升格 user oracle）

**validation**：
- 正向：各輪 A 的 original_q 語義一致；每輪 context-requirements 含 global commits 摘要
- 反向：若某輪 original_q 與首輪語義不同，或某輪缺 global commits，則此 commit 未通過

**completeness-termination**：original_q 跨輪語義一致，global commits 在每輪可取用？（宣告依賴型）

**output-compression**：N/A　　**context-requirements**：N/A

---

### Commit 8（OP，分散計量型）：Per-edge Counter ≤ 10

**intent**：每個 back-edge 各自的 fire_counter 在整個執行中不超過 10（個體上界，非所有 back-edge 的總量）；任一 back-edge 的 counter 達到 10 時，執行立即終止並宣告失敗。

**edges**：N/A（OP commit）

**oracle**：N/A（計數為 tool oracle，自動可觀察）

**validation**：
- 正向：所有 back-edge 的 fire_counter 在所有記錄中 ≤ 10；counter=10 的情況對應失敗宣告
- 反向：若某 back-edge 的 counter > 10 但執行繼續，則此 commit 未通過

**completeness-termination**：所有 back-edge counter ≤ 10，counter=10 是否觸發失敗終止？（宣告依賴型）

**output-compression**：N/A　　**context-requirements**：N/A

---

### Commit 9（SC post-termination）：TerminalOutput

**intent**：success termination 宣告後，最終 cycle 的操作結論已完成 E（移除測試）→ F（語言淨化）→ G（可行動輸出）的 terminal 處理，輸出具備 if-then 結構與可辨識的累積結論段落；failure 時此 commit 標記 N/A，不執行。

**edges**：
- 必須在 Commit 2 宣告 success 後才可執行；failure termination 後禁止執行
- 委派給 internal-think-wop 的 terminal phase（E/F/G），傳入最終 cycle 的操作結論摘要

**oracle**：最終 cycle 的操作結論是否達到 internal-think-wop E/F/G 輸入品質要求（記入 oracle_decl）

**validation**：
- 正向：包含 E/F/G 執行結果，具備 if-then 結構和累積結論段落
- 反向：若在 failure 後執行，或輸出缺 if-then 結構，則此 commit 未通過

**completeness-termination**：E/F/G 已完成且輸出符合 internal-think-wop 可行動格式？（宣告依賴型）

**output-compression**：`terminal_phase:[E✓F✓G✓] conclusion_clean:[T|F]`

**context-requirements**：Commit 2 output-compression（termination:success）；最終輪 Commit 1 output-compression（操作結論摘要）

---

### Commit 10（SC post-termination）：人類可讀輸出渲染

**intent**：以 original_q 的問法與語氣為格式錨點，將 Commit 9 的思考結論渲染為對人類直接可讀的最終輸出——不含任何執行記錄、系統狀態、WOP 術語或 cycle 計數；回答形式由問題性質決定，而非由執行架構決定。

**edges**：
- original_q 格式錨點：問建議 → 給具體建議；問比較 → 給比較結果與條件分支；問診斷 → 給診斷步驟；格式必須對應問法，不得以抽象分析取代具體回答
- 禁止內容清單（任一項出現即判定此 commit 未通過）：
  - cycle 計數標籤（「Cycle 1」「Cycle 2」等）
  - frame_check 結果、back-edge 觸發記錄、fire_counter 值
  - 任何「執行摘要」「執行記錄」「結構記錄」類段落標題或內容
  - 假設清單（以 A1/A2/B1 等方式標記的 framing 假設）
  - think-wop 或 internal-think-wop 的任何系統術語（含 commit 名稱、模式名稱、路由語言）
- 若 Commit 9 的 Commit G 輸出不含上述禁止內容，可直接採用；若仍含禁止內容，必須重新渲染——以 original_q 為唯一錨點重寫輸出，不得在重寫中引入新的分析方向
- 累積結論必須在輸出末尾以可一眼辨識的形式呈現，不得嵌入分析段落中
- 輸出長度與問題複雜度匹配：簡單問題不需要長篇分析，複雜問題需要完整條件分支

**oracle**：
- 輸出格式是否真正匹配 original_q 的問法（agent 初步判斷 tool oracle；是否對人類真正易讀為 user oracle）

**validation**：
- 正向：禁止內容清單中任一項均未出現；回答格式與 original_q 問法相符；累積結論在末尾可辨識
- 反向：若對外輸出含任一禁止內容、或格式與問法明顯不符（如問具體建議卻只給抽象框架），則此 commit 未通過

**completeness-termination**：對外輸出是否完全不含禁止內容，且格式符合 original_q 問法，且累積結論可辨識？（宣告依賴型，以禁止內容清單為宣告集合）

**output-compression**：N/A（chain 終點）

**context-requirements**：Commit 9 output-compression（conclusion_clean 狀態）；Commit 9 的 Commit G 輸出（思考結論原文）；original_q（格式錨點）

---

## Edges

```
讀入 lens 前置義務
  → lens/SKILL.md 必須是執行前的第一個動作
  → lens 跨越視角是所有設計判斷的前提框架，不是執行中的查找表

SC 外層序列
  → 最後一輪 Commit 1 完成後，才可執行 Commit 2（Termination）
  → Commit 2 宣告 success 後，才可執行 Commit 9（TerminalOutput）
  → Commit 9 完成後，才可執行 Commit 10（HumanOutput）
  → Commit 2 宣告 failure 時，Commit 9 與 Commit 10 均標記 N/A，不執行

Iterator 內部委派範圍
  → 每輪 Commit 1 呼叫 internal-think-wop 的範圍限定為 A→B→C→J
  → E/F/G 不得在 Commit 1 的委派範圍內執行

Back-edge context transfer 格式
  → 每次觸發傳入 A₂ 的內容只能是：矛盾描述（一句話）+ global commits 摘要（壓縮）
  → 禁止傳入完整執行歷史（rework-principles Invariant B）

輸入要求
  → 輸入必須為可答型問題（同 internal-think-wop）；開放探索型問題須先翻譯為可答型

失敗時行為
  → Commit 2 宣告 failure 後：輸出失敗報告，說明哪條 back-edge 達到 10 次
    及每輪修訂摘要（供 user 診斷 framing 為何未收斂）
  → 不執行 Commit 9，不產出思考結論

升級候選備忘（日後考慮提升至 WOP principles）
  → Cyclic commit 設計：active back-edge set 必須單調非增
  → Cyclic commit 設計：每個 commit 的 irrevocability scope 必須顯式宣告
    （cycle-local 或 global）
```
