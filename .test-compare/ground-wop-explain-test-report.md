# Ground-WOP × Explain-WOP 測試報告

**測試目的**：評估 ground-wop 不同配置對 explain-wop 輸出品質的影響，以 CRDT 解釋任務為基準。

**測試日期**：2026-06-04

**任務描述**：用提供的 CRDT 材料，為「完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位」等各類不懂狀態的讀者解釋 CRDT。

---

## 測試材料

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

---

## 六個測試變體

| 編號 | 檔案 | 配置描述 |
|------|------|---------|
| T1 | `crdt-explain.md` | 直接呼叫 explain-wop，不透過 ground-wop |
| T2 | `crdt-grounded-explain.md` | ground-wop + explain-wop，Phase 2 讀 edges only |
| T3 | `crdt-grounded-explain-withcommits.md` | ground-wop + explain-wop，Phase 2 讀含 commits 的完整 skill |
| T4 | `crdt-grounded-noskill.md` | ground-wop 無目標 skill，舊版 elicit-wop（無 coverage 終止掃描） |
| T5 | `crdt-ground-only.md` | ground-wop 無目標 skill，新版 elicit-wop（含 coverage 終止前掃描） |
| T6 | `crdt-ground-full-elicit.md` | ground-wop 無目標 skill，elicit 補齊所有 skill 元素（intent+edges+oracle+commits） |

---

## 架構配置對比

| | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|
| **Ground-wop** | ✗ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **目標 skill** | explain-wop | explain-wop | explain-wop | 無 | 無 | 無 |
| **Elicit oracle dims** | — | 4（oracle_decl 強制） | 4（oracle_decl 強制） | 7（無 coverage 終止掃描） | 9（8+1 coverage 補） | **11**（8+3 coverage 補） |
| **Coverage 終止前掃描（elicit 內）** | — | ✗ | ✗ | ✗ | ✓ | ✓ |
| **Phase 2 來源** | explain-wop 全文 | explain-wop 非 commits | explain-wop 全部（含 commits edges） | 從任務描述萃取 intent/invariants | **跳過** | **從 elicit 動態推導** |
| **動態推導 intent** | ✗ | ✗ | ✗ | 部分（task extract） | ✗ | ✓ |
| **動態推導 edges** | ✗ | ✗ | ✗ | 部分（task extract） | ✗ | ✓ |
| **動態推導 oracle_decl** | ✗ | ✗ | ✗ | ✗ | ✗ | ✓ |
| **最終 exec list（commits 數）** | — | — | — | 11 | 8 | **10** |

---

## 輸出品質對比

| | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|
| **六類讀者覆蓋** | ✓（explain-wop 設計） | ✓ | ✓ | ✗（單一假想讀者） | ✓（elicit 補出） | ✓（認知動作明確化） |
| **讀者認知動作顯式化** | ✗ | ✗ | ✗ | ✗ | ✗ | **✓**（復述/定位/整合/因果/判斷/定位） |
| **CAI 說明** | 整體性質說明 | 整體性質說明 | 整體性質說明 | 個別+整體必要性（C4+C9） | 個別+整體 | **因果鏈表格**（三不可控因素一一對應） |
| **join-semilattice 直覺化** | ✓（詞義失聯段） | ✓ | ✓ | ✓（C3 直覺化 commit） | **✓**（設計意圖直覺化 C8） | ✓（聯結半格＋最小上界） |
| **替代方案比較** | ✗ | ✗ | ✗ | ✓（C10，vs 分散式鎖） | ✓（表格：鎖/事務/OT/CRDT） | 部分（第五節提到鎖+Paxos） |
| **具體可追蹤例子** | ✗ | ✗ | ✗ | **✓**（G-Counter 逐步數值追蹤） | ✓（G-Counter 向量格式） | ✓（G-Counter＋購物清單） |
| **邊界條件** | ✓（explain-wop 邊界不清） | ✓ | ✓ | ✗（未獨立處理） | ✓（適用/不適用場景） | **✓**（正向+反向案例+判斷原則） |
| **應用場景定位** | ✓（explain-wop 應用失位） | ✓ | ✓ | ✗ | ✓（協作/計數/購物車） | **✓**（4 個識別訊號+架構討論時機） |
| **跨章節術語一致性** | ✗ | ✗ | ✗ | ✗ | ✗ | **✓**（D10 commit 保護） |
| **結語整合框架** | ✗ | ✗ | ✗ | ✓（一句話整合） | ✓（一句話總結） | **✓**（六類對應＋核心主張） |
| **輸出行數（估計）** | ~140 | ~160 | ~170 | ~170 | ~175 | **~385** |

---

## 關鍵發現

### 發現 1：T4 → T5 是設計空間的質變

T4 的 elicit（舊版，無 coverage 終止掃描）產出 7 個 B-source 維度，但把「呼叫者」預設為**單一假想讀者**（技術背景但不熟分散式系統），導致 think-wop 生成「如何解釋給一個人聽」的 commits（知識類型分段：merge直覺、CAI接地、實例…）。六類讀者差異完全沒進入 oracle context。

T5 的 elicit（新版，含 coverage 終止前掃描）：coverage 掃描以「讀者不懂狀態 × 資訊類型」構建矩陣，發現「應用失位 × 技術比較」格子缺漏，補出「比較定位」第 9 個維度。更關鍵的是，**elicit 本身在 Round 1 識別「六類讀者各有獨立切入點」這個核心設計維度**，使 think-wop 的組織原則從知識類型分段改為讀者類型分段——這是整個輸出架構的質變。

**結論：coverage 終止前掃描不只補維度，還能改變後續 commit 生成的框架。**

### 發現 2：T5 → T6 的增量——完整 skill 結構的效果

T5 的 Phase 2 被跳過，Phase 3 的 think-wop 只有 oracle context（9 dims）和任務材料可依賴，生成的 commits 以「各類讀者各有入口」為目標。

T6 的 Phase 2 動態推導出：
- **Intent**：明確定義成功條件為「每類讀者能完成其命名的認知動作」，且認知動作可觀察（復述/定位/整合/說明因果/判斷/選擇時機）
- **Edges**：差異化切入義務、認知卡點對應義務（每類讀者的處理方式明確約束）、技術語言分層義務
- **Oracle Decl**：解釋充分性、類比有效性、CAI 準確性（三個感知邊界）

有了這個完整 skill 結構，Phase 3 生成的 commits 更細粒度：D2（認知動作可達，包含「觸發結構」概念）、D10（跨章節術語一致性）都是 T5 沒有的。輸出對應有了更精準的架構討論時機、邊界判斷原則、識別標準清單。

**結論：動態推導 intent/edges/oracle 讓 commit 生成拿到執行品質的保護框架，而非只有內容清單。**

### 發現 3：T4 的技術深度優勢

T4（舊版純 ground，無目標 skill）雖然讀者模型太窄（單一讀者），但在 coverage 補出的 4 個 commits 中，C4+C9 的 CAI 說明（個別性質+整體必要性）和 G-Counter 的逐步數值追蹤（[5,0,0] merge [0,3,0] = [5,3,0]，可驗算三個性質）是所有六個測試中技術說明最清晰的片段。

這說明：**讀者模型窄→think-wop 在單一讀者路徑上深探更徹底**，但整體失分在覆蓋廣度。

### 發現 4：代價——輸出密度 vs 輸出完整性

T6 的輸出（~385 行）是 T1–T5 的兩倍以上。Phase 2 動態推導增加了計算成本（一個額外的 think-wop 執行），輸出的完整性提升顯著，但對「快速入門」讀者可能過長。

T5（~175 行）在完整性和密度之間取得較好平衡，適合大多數情境。T6 更適合作為參考材料或文件型輸出。

---

## elicit-wop Coverage 終止前掃描測試系列（附錄）

這系列測試評估 elicit-wop 內部不同 coverage 整合策略，與 CRDT 主測試系列平行進行。

| 檔案 | 策略 | Elicit dims | 總維度數 | 特色缺口發現 |
|------|------|------------|---------|-----------|
| `elicit-test-standard.md` | 標準（無 coverage） | 25 | 25 | 實作深度最豐富（Go, Lua 原子性等） |
| `elicit-test-with-coverage.md` | 每輪 coverage | 9 elicit + 14 coverage = 23 | 23 | coverage 開銷大，elicit 深度受壓縮 |
| `elicit-test-targeted-coverage.md` | R1+終止前 | 12+6+5 = 23 | 23 | 最有效率（3輪完成），同時補到 Type A 和 Type B 缺口 |
| `elicit-test-termination-only-coverage.md` | 終止前掃描 | 25+4 = **29** | **29** | 最多維度；唯一找到 X-Forwarded-For 繞過、Redis Cluster cross-slot 原子性缺口 |

**決策**：採用「終止前掃描」策略（termination-only）並更新至 elicit-wop SKILL.md（commit `cffbfad`）。

**核心理由**：coverage 終止掃描能找到結構性盲點（Type A：失效路徑如 Redis 宕機、安全繞過機制；Type B：組合層約束如 sliding-window × Redis × 並發 → Lua 原子性需求），這是 happy-path 維度枚舉結構性無法找到的類型。插在最後不影響標準 elicit 的執行深度，且找到的缺口只增不減。

---

## 總結

**最高輸出品質**：T6（全 elicit 動態推導）
- 最完整的認知動作覆蓋、最精確的邊界判斷、最豐富的應用定位
- 代價：輸出長度兩倍

**最佳密度效益比**：T5（新版 elicit，無目標 skill）
- Coverage 終止掃描補出六類讀者結構維度，改變了輸出框架
- 適合大多數快速說明場景

**最強技術深度（單路徑）**：T4（舊版純 ground）
- 在單一讀者假設下 CAI+G-Counter 說明最精確
- 但讀者覆蓋失分

**explain-wop 作為目標 skill 的作用**（T2/T3 vs T1）：
- T2/T3 比 T1 多出的是 oracle context 的結構性填補，但因 elicit 只有 4 個強制維度（oracle_decl 來源），oracle 深度受限於 explain-wop 本身的 oracle_decl 設計
- 無目標 skill + 更豐富的 elicit 探索（T5/T6）可以超越有目標 skill 的版本
