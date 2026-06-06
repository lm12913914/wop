# Skill 正確形式討論記錄

> 記錄日期：2026-06-06  
> 目的：防止 context compact 後遺失，作為後續設計決策的依據

---

## 一、起點問題：人類做一件事 vs Agent 執行一個 skill

### 根本差異

| 維度 | 人類 | Agent（當前 skill 形式） |
|------|------|--------------------------|
| 引導行為的東西 | 持續持有的 intent（目的） | prescribed structure（結構） |
| 終止條件 | 對結果滿意 | 清單勾完 |
| 偏離時的反應 | 自動察覺、自動修正 | 不知道自己偏離了 |
| 深度來源 | 對重要的東西自然深入 | 對所有子空間取平均 |
| 感知邊界 | 知道自己不確定什麼 | 感知不到感知不到的東西 |
| 框架失效 | 自動換框架 | 在失效框架上加例外條款 |

### 結論

人類被 intent 持續引導；Agent 被 structure 引導。Principles（intent/rework/oracle/averaging/scope-matching/abstraction）各自精確描述了上述表格的失效，但它們是**診斷語言**，不是**構造語言**。

---

## 二、現有基礎建設分析

### 讀入的 skills

- **internal-think-wop**：對任意問題選擇數學子空間、在子空間內深探、防止 averaging；有框架修訂機制（J→A back-edge，framing 修訂後重新執行）
- **think-wop**：封裝 internal-think-wop，管理 revision cycles（最多 10 輪），有成功/失敗終止
- **elicit-wop**：系統性識別 B-source 缺口（訓練預設值），轉化為最小化封閉式問題，以 A-source 補全
- **ground-wop**：對任意 skill 任意執行，動態生成 exec graph 取代靜態 commits
  - Phase 1：Oracle 維度填補（elicit-wop + 受眾先驗 + 程序性知識激活）
  - Phase 2：全元素讀取 + 接地執行框架推導
  - Phase 3：Exec graph 生成（think-wop 填充每個節點）
  - Phase 4：Coverage 補全
  - Phase 5：接地執行
- **skill-creator-wop**：建立 WOP 合規 skill 的工具

### 關鍵洞見：Planning-Execution 分離

Ground-wop 把執行分成了兩個明顯的階段：
1. **情境化**（Phase 1-4）：理解任務、生成 oracle context、建出 exec graph
2. **執行**（Phase 5）：跑完 exec graph

**問題**：人類不把這兩個階段分開。人類在執行過程中持續更新對任務的理解。
- Exec graph 在 Phase 3 生成後就固定了
- Phase 5 執行 exec graph，沒有「回頭修改 exec graph」的路徑
- think-wop 的 J→A back-edge 只處理「思考一個問題」時的 framing 修訂，不處理「執行 exec graph 時發現某個 node 的前提錯了」

---

## 三、Ultimate-thinker 的洞見

### 該 skill 的結構

```
維護「探索前沿」（按估計價值排序的待探索方向清單）
→ 每輪取最高價值方向執行對應子技能
→ 問：「此洞見讓我應額外探索什麼？」→ 加入前沿（去重）
→ 估值修正：探索揭示某方向更/更不重要時，立即更新其他方向估值
→ 終止：前沿中無價值 > 低的方向
```

### 與 ground-wop 的根本差異

| | Ground-wop | Ultimate-thinker |
|--|------------|-----------------|
| Exec graph | Phase 1-4 生成，Phase 5 執行 | 在執行過程中動態生長 |
| 終止條件 | 結構性完整（所有 node 跑完） | 內容性飽和（前沿耗盡） |
| 下一步決定 | Exec graph 規定 | 上一步的洞見決定 |

Ultimate-thinker 補到了 planning-execution 分離的缺口——但只對**探索型任務**有效。

### 兩種任務的結構差異

| | 建構型任務 | 探索型任務 |
|--|-----------|-----------|
| 正確形式 | Intent + Oracle + Commits | Frontier + routing rules |
| Exec path | 執行前確定 | 執行中生長 |
| 深度機制 | Commit framing effect + rework | Sub-skill routing |
| 終止 | 結構性完整 | 內容性飽和 |

---

## 四、Commits 的真實功能：Framing Effect

### 問題的發現

沒有 commits 時（只有 Intent/Edge/Oracle）：
- Agent 各種 averaging、隨意回答
- 不深探、不系統調用當前應有的訓練知識
- 加上 commits 之後明顯改善

### Commits 防止 averaging 的真實機制

**不是 rework loop**（empirically 幾乎不發生），而是：

**Framing effect**：Commit 文字在 context window 裡，塑造了 generation 的方向。

```
沒有 commit：
  agent 看到任務 → 用感覺生成 → 走阻力最小路徑 → averaging

有 commit（文字在 context）：
  agent 看到 commit 定義 → 知道輸出要具備這個 property → 往那個方向生成 → 更深
```

Commit 是**生成時的 live specification**，不是**事後的檢查清單**。

---

## 五、Rework 的真實角色

### 核心洞見（用戶提出）

Rework 的價值在於**人機互動**中：
- 人類說「不滿意」→ 提供 ground truth 信號（外部視角）
- 人類給出修正方向 → 提供精準新資訊
- Agent 接收信號後重做 → 使用精準新資訊

Autonomous rework（agent 自評 → 迭代）幾乎不發生，因為：
- 生成者與評估者是同一個模型，偏差相同
- LLM 自評幾乎必然通過（跟 RLHF 需要人類回饋同理）

### 真正觸發迭代的信號

| 情境 | 觸發機制 | 有無真正 rework |
|------|----------|----------------|
| 純 autonomous | Agent 自評 → 永遠通過 | 幾乎沒有 |
| 有工具（code 執行、測試） | 外部失敗信號（compile error） | 有 |
| 人機互動 | Human 提供 unsatisfied + 方向 | 有 |

### 結論

- **Commits**：價值在 framing effect（autonomous 執行）
- **Rework loop**：價值在 human-in-loop 結構（外部信號驅動）
- **設計義務**：不是「設計 agent 自評迭代循環」，而是「設計可接受外部修正的輸出結構」

---

## 六、動態 Commit 假說

### 問題

能否統一建構型（static commits）和探索型（frontier-based）？

### 假說

每一步的 commit 由 think-wop **just-in-time 生成**，而不是設計時寫死：

```
Step 1: think-wop
  問：「在當前 context 下，這一步應該追求什麼不變量？」
  → 動態生成 commit（intent + validation criteria）

Step 2: 執行
  Commit 文字在 context 中（framing effect）
  若外部信號到來（human/tool）→ 按不變量 B/C 處理迭代

Step 3: think-wop
  問：「根據剛才學到的，下一步最重要的是什麼？或者，結束了？」
  → 動態決定下一個 commit 或終止（content-driven）
```

### 深度保證在哪

深度分散在三個地方：
- Step 1 的 think-wop：「定義這一步是什麼」本身是深的
- Step 2 的 commit framing：「執行這一步」有明確 property 目標
- Step 3 的 think-wop：「決定下一步」不是隨意的

### 與 ultimate-thinker 的關係

Ultimate-thinker 的 frontier 機制 + WOP 的 commit framing 機制合在一起：
- frontier 機制：動態決定下一步（exec graph 生長）
- commit framing：每一步有明確 property 目標（防止 averaging）

---

## 七、Skill 正確形式的當前結論

### 非基礎建設 skill（精簡格式）

```
Intent:    success 條件（動態 commit 生成的錨點）
Oracle Decl: sensing boundaries（什麼需要外部確認）
Edges:     domain-specific 執行義務（[A-commit-edges]，domain 知識型約束）
```

Ground-wop 基於這三個欄位動態生成 exec graph。
每個 node 的 commit 由 think-wop just-in-time 生成。
終止由 think-wop 在 content-driven 的基礎上決定（not checklist）。

### 基礎建設 skill（完整 commit 結構）

保留完整七元素 commit，因為：
- Commits 本身即規格，不透過 ground-wop 執行
- 穩定性優先於 context-grounded 可變性

### 什麼是 commit 裡重要的

- **Intent**：property 宣告（framing effect 的來源）
- **Oracle**：commit 級感知缺口（human/tool 需要確認的事）
- **Validation 標準**：human review 的評估依據（非 agent 自評）
- **Completeness-termination**：「human review 時的評估問題」（非 agent 自評出口）
- **Output-compression / Context-requirements**：狀態鏈管理（Invariant B）

---

## 八、已執行的修改

### rework-principles 修訂（已 commit & push）

**刪除**：Invariant A（agent 自評迭代設計義務）

**新增核心主張**：
> 迭代由外部信號觸發（人類 feedback 或工具失敗），不由 agent 自評觸發。
> Agent 的義務是設計可接受外部修正的輸出結構。

**保留**：
- Invariant B：commits 間傳壓縮狀態，不傳歷史
- Invariant C：每次迭代只收一個缺口

---

## 九、待處理項目

### 優先級 1：Lens 重新 compile

Rework-principles 的修訂使 lens 中部分 cross-edges 變成錯的（涉及 rework-principles 的 edges 描述的是 autonomous rework 機制）。

需要執行 compile-wop 重新掃描。

### 優先級 2：基礎建設 skills 的 rework 結構

受影響的 skills：
- **think-wop**：completeness-termination 寫法（目前設計為 agent 自評出口）
- **ground-wop**：Phase 5 執行後沒有「exec graph 修訂」路徑
- **elicit-wop**：completeness-termination 設計
- **skill-creator-wop**：Commit 3 的 completeness-termination 設計

調整方向：
- `completeness-termination` → 從「agent 自評出口」改為「human review 評估問題」
- `validation` → 確保標準對 human 可讀、可用

### 優先級 3：動態 commit 機制形式化

目前是假說。需要設計：
- Think-wop just-in-time commit 生成的介面
- Frontier-like next-step 決定機制
- 這個機制是否應該成為新的基礎建設 skill

---

## 十、開放問題

1. 動態 commit 的深度需要多精確的 intent 才能有足夠的 framing effect？
2. 「動態 commit 生成 + frontier 決定下一步」是否應該成為 ground-wop 的 Phase 5 修訂，還是獨立的新機制？
3. 在 human-in-loop 情境下，oracle 是否應該成為 skill 的一等公民（不只是 oracle_decl 附屬）？
