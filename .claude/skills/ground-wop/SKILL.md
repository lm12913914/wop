# ground-wop

## Intent

對任意技能的任意執行，以 per-task A-source 取代技能預設 B-source commits，動態產生上下文接地的執行清單——elicit-wop 建立 A-source 表、讀取技能不變量、think-wop 生成接地 commits、coverage-wop 補缺、依清單執行——確保每步輸出依賴 user 明確提供的情境，不依賴訓練資料預設。

---

## Oracle Decl

```
A-source 充分性
  → 執行者無法自行判斷 A-source 表是否已涵蓋執行目標技能所需的所有關鍵維度
  → elicit-wop 完成後向 user 確認：「以下 A-source 表是否已涵蓋此次執行的關鍵情境？」

技能不變量提取完整性
  → 執行者從 intent/oracle/edges 提取約束時，可能遺漏對當前任務關鍵的設計限制
  → 提取結果向 user 確認是否有遺漏

動態 commits 品質
  → think-wop 產生的 commits 是否真正捕捉此任務在 A-source 情境下的關鍵輸出不變量，只有 user 能確認
  → coverage-wop 補充後，向 user 確認 exec list 合理性

執行中 A-source 缺口的可接受性
  → 若執行中發現 A-source 缺口，B-source 填補是否可接受由 user 判斷，不得由執行者自行宣告
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

ground-wop 有 5 個執行階段，各階段有明確的狀態輸入/輸出依賴——A-source 表（Phase 1）與技能不變量（Phase 2）同為 Phase 3 的必要輸入；draft commits（Phase 3）為 Phase 4 的必要輸入；final exec list（Phase 4）為 Phase 5 的必要輸入。屬 Sequential Chain。

---

### Phase 1：A-source 建立

**intent**：針對目標任務與目標技能，A-source 表已由 elicit-wop 建立且 user 確認充分——表中記錄執行所需的 user 情境、偏好、限制與背景，不含 B-source 推測值。

**edges**：
- 呼叫 elicit-wop，帶入目標技能的 intent 與 oracle_decl 作為維度提示（幫助 elicit-wop 識別對此技能執行關鍵的資訊維度）
- elicit-wop 完成後，向 user 確認 A-source 表充分性；若不充分，繼續在 elicit-wop 內補充後再確認

**oracle**：A-source 表是否已涵蓋此次執行所需的所有關鍵情境維度（枚舉依賴型）

**validation**：
- 正向：A-source 表存在且包含 user 確認的關鍵情境維度；user 已確認充分性
- 反向：若 A-source 表全為 B-source 推測值、或 user 未確認充分性，則此 phase 未通過

**completeness-termination**（枚舉依賴型）：A-source 表是否已建立且 user 確認充分？

**output-compression**：`phase:1 asource_dims:[N] confirmed:true`

**context-requirements**：N/A（chain 起點；輸入為目標技能路徑與任務材料）

---

### Phase 2：技能不變量讀取

**intent**：目標技能的 intent、oracle_decl、edges 已提取並整合為執行約束摘要——明確排除 commits 段落，不含任何 B-source 預設執行路徑；user 已確認提取完整。

**edges**：
- 讀取目標技能的 SKILL.md，提取 intent / oracle_decl / edges 三欄位
- 明確跳過 commits 段落：commits 是設計時 B-source 假設的具體化，ground-wop 的設計前提是這些假設在當前任務的 A-source 情境下不適用
- 將三欄位整合為「執行約束摘要」：技能目標（intent）+ 感知邊界（oracle）+ 執行限制（edges）
- 向 user 確認提取是否有遺漏

**oracle**：技能不變量提取是否完整（agent 可能遺漏對當前任務關鍵的 edges 或 oracle 條目）

**validation**：
- 正向：三欄位均已提取；commits 段落已明確排除；user 已確認提取完整
- 反向：若 commits 段落被納入執行約束、三欄位任一缺失、或 user 未確認，則此 phase 未通過

**completeness-termination**（宣告依賴型）：intent/oracle/edges 是否已提取，commits 是否已排除，且 user 是否已確認？

**output-compression**：`phase:2 skill:[skill_name] invariants:[intent_one_line|oracle_N_items|edges_N_constraints] commits_excluded:true confirmed:true`

**context-requirements**：Phase 1 output-compression（A-source 確認完成，才進入技能讀取）

---

### Phase 3：動態 Commits 生成

**intent**：think-wop 已以 A-source 情境 + 執行約束為輸入，產生一組動態 commits——每條 commit 是在此次任務 A-source 情境下對輸出不變量的宣告，路徑獨立，不依賴 B-source 預設。

**edges**：
- 呼叫 think-wop，問題形式：「執行 [技能 intent] 於 [任務描述]，以 [A-source 情境摘要] 為情境，需要哪些輸出不變量才能確保品質？」
- think-wop 輸入必須同時包含：A-source 表（Phase 1）+ 執行約束摘要（Phase 2）+ 任務材料
- 每條動態 commit 必須是路徑獨立的輸出屬性宣告，不得是執行步驟描述
- 動態 commits 必須在 A-source 情境下有實質內容（不得與 B-source 假設下的通用 commits 無區別）

**oracle**：動態 commits 是否真正捕捉了此任務在 A-source 情境下的關鍵輸出不變量（think-wop 的子空間路由是否最有成效）

**validation**：
- 正向：think-wop 已完成三向核查；每條 commit 為路徑獨立的輸出屬性宣告；commits 在 A-source 情境下有實質內容差異
- 反向：若動態 commits 與目標技能原 commits 無實質差異（B-source 未被 A-source 取代）、或包含執行步驟描述而非輸出屬性、或 think-wop 未完成三向核查，則此 phase 未通過

**completeness-termination**（宣告依賴型）：think-wop 是否已完成並產出 A-source 接地的動態 commits 清單？

**output-compression**：`phase:3 commits:[N] grounded_in_asource:true all_output_properties:true`

**context-requirements**：Phase 1 output-compression（A-source 表）；Phase 2 output-compression（執行約束摘要）

---

### Phase 4：Commits 覆蓋補全

**intent**：coverage-wop 已掃描動態 commits 清單並識別在 A-source 情境下被遺漏的輸出不變量維度；最終 exec list 已整合 Phase 3 產出與 coverage-wop 補充，且 user 已確認 exec list 合理。

**edges**：
- 呼叫 coverage-wop，輸入：動態 commits（Phase 3）+ A-source 表（Phase 1）+ 執行約束摘要（Phase 2）
- coverage-wop 識別的每個 GAP 格子必須顯式處理：確認為真實缺口 → 補入新 commit；確認為不適用 → 附理由記錄
- 向 user 呈現最終 exec list，確認合理性

**oracle**：coverage-wop 識別的維度是否完整（user 確認）；某 GAP 是否真實需要新 commit

**validation**：
- 正向：coverage-wop 已完成；所有 GAP/Partial 已顯式處理；user 確認 exec list 合理
- 反向：若 coverage-wop 中途中止、任一 GAP 未顯式處理、或 user 未確認，則此 phase 未通過

**completeness-termination**（宣告依賴型）：coverage-wop 所有 GAP 是否已處理，且 user 是否確認 exec list 合理？

**output-compression**：`phase:4 gaps_found:[N] gaps_resolved:[N] exec_list:[final_N_commits] confirmed:true`

**context-requirements**：Phase 3 output-compression（動態 commits 清單）；Phase 1 output-compression（A-source 表）；Phase 2 output-compression（執行約束摘要）

---

### Phase 5：A-source 接地執行

**intent**：exec list 中的每條 commit 已按序執行，每步輸出以 A-source 表為情境依據，遵守目標技能的 oracle_decl 感知邊界與 edges 執行約束，且未發生未經 user 確認的 B-source 填補。

**edges**：
- 按 exec list 序執行每條 commit
- 每步執行前，從 A-source 表確認相關維度值；若無對應 A-source 條目，停止並向 user 確認：是接受 B-source 填補、還是補充 A-source（回 Phase 1）
- 執行時遵守目標技能 oracle_decl 的感知邊界宣告（哪些判斷需向 user 確認）
- 執行時遵守目標技能 edges 的執行約束（序列要求、前置條件、禁止模式等）

**oracle**：執行中發現的 A-source 缺口（B-source 替代是否可接受由 user 判斷）

**validation**：
- 正向：所有 exec list commits 已執行；每步輸出有對應 A-source 依據；所有 B-source 填補決策已向 user 確認
- 反向：若任一步輸出靜默依賴 B-source 推測替代（未向 user 確認）、或目標技能 oracle_decl 的確認義務被省略，則此 phase 未通過

**completeness-termination**（宣告依賴型）：exec list 是否已完整執行，且所有輸出均有 A-source 依據或 user 確認的 B-source 填補決策？

**output-compression**：N/A（chain 終點）

**context-requirements**：Phase 4 output-compression（exec list）；Phase 1 output-compression（A-source 表，執行期查詢）；Phase 2 output-compression（執行約束摘要）

---

## Edges

```
階段序列約束
  → Phase 1 → Phase 2（可平行）→ Phase 3（需 Phase 1 AND Phase 2 完成）→ Phase 4 → Phase 5
  → Phase 1 與 Phase 2 之間無狀態依賴，可平行執行；但兩者均須完成才可進入 Phase 3

Commits 禁止繼承
  → 目標技能的 commits 段落不得用於 Phase 5 執行
  → commits 是設計時的 B-source 假設具體化；每次執行必須從 A-source 重新生成（Phase 3-4）
  → ground-wop 的核心設計前提：B-source commits 在 A-source 情境下的適用性無法保證

B-source 填補禁止
  → 執行期不得靜默以 B-source 推測填補 A-source 缺口
  → 發現缺口 → 停止執行 → 向 user 確認（接受 B-source 填補 / 補充 A-source 後繼續）

A-source 表全域共享
  → A-source 表建立後（Phase 1），後續所有階段均可讀取查詢
  → A-source 表一旦 user 確認充分，各階段只可讀取；若需修改須回 Phase 1 重新確認

SC 終止點
  → Phase 5 執行完畢為整條 chain 的終止點
  → chain 不觸發新一輪的技能設計迭代；若對執行結果不滿意，由 user 決定是否重新從 Phase 1 開始

自指遞迴限制
  → ground-wop 不適用於以自身（ground-wop）為目標技能的場景
  → 若目標技能呼叫了 ground-wop 作為子步驟，該呼叫繼承外層的 A-source 表，不另起 Phase 1
```
