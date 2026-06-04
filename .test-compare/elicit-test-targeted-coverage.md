# Targeted elicit-wop + coverage-wop (Round 1 + termination only) — Rate Limiting Middleware

## Round-by-Round Execution Log

---

### Round 1

**Step 1 — Elicit-wop dimensions identified:**

從任務描述「實作一個 rate limiting middleware，限制 API 的呼叫頻率，部署在公司的 REST API 服務前」識別相關決策維度：

1. 限速策略類型（fixed window / sliding window / token bucket / leaky bucket）
2. 限速粒度（per-IP / per-user / per-API-key / per-endpoint / global）
3. 速率限制值（requests per second/minute/hour）
4. 超限行為（HTTP 429 / queue / drop / redirect）
5. 存儲後端（in-memory / Redis / Memcached / database）
6. 部署位置（reverse proxy / API gateway layer / application middleware）
7. 現有技術棧（語言/框架）
8. 多實例/分散式環境（單機 vs 分散式協調）
9. 回應標頭（X-RateLimit-Limit / Retry-After 等）
10. 白名單/例外規則（特定 IP 或用戶豁免）

---

**→ Insertion Point 1 — Coverage-wop (Round 1 only):**

**CommitA — Coverage-wop 維度識別與語義獨立性確認：**

對任務描述 + Round 1 elicit 識別的維度清單執行 coverage-wop CommitA。

從任務 context 識別出的語義維度（包含 elicit-wop Round 1 清單）：

| 維度 | 值域 |
|------|------|
| 限速策略 | fixed-window / sliding-window / token-bucket / leaky-bucket |
| 限速粒度 | per-IP / per-user / per-API-key / per-endpoint / global |
| 速率閾值 | 嚴格（<10 req/s）/ 寬鬆（>100 req/s）/ 自訂分層 |
| 超限行為 | 拒絕(429) / 排隊 / 降速 / 重導向 |
| 存儲後端 | in-memory / Redis / Memcached / DB |
| 部署模式 | 單機 / 分散式多實例 |
| 部署位置 | app-level-middleware / reverse-proxy / API-gateway |
| 現有技術棧 | 語言框架已定 / 未定 |
| 回應標頭 | 需要標準 headers / 不需要 |
| 白名單機制 | 需要 / 不需要 |

語義獨立性測試（逐對核查）：
- 限速策略 × 存儲後端：策略類型不蘊含後端選擇（token bucket 可用 Redis 也可用 in-memory）→ 獨立 ✓
- 限速粒度 × 超限行為：粒度不蘊含超限行為 → 獨立 ✓
- 部署模式 × 存儲後端：單機可用 in-memory，分散式需要共享存儲，存在蘊含傾向 → 邊界案例，但「部署模式」不完全蘊含後端（分散式也可以犧牲一致性用 in-memory），保持獨立，但交互效應需在 CommitB 捕捉 ✓
- 部署位置 × 現有技術棧：位置不蘊含技術棧 → 獨立 ✓
- 其他對均通過獨立性測試 ✓

**CommitA 新增維度（elicit Round 1 未列出）：**

Coverage-wop CommitA 新增以下 elicit-wop Round 1 清單中未出現的維度：

1. **監控/可觀測性（Observability）**：rate limiter 是否需要產生 metrics、logs、alerts（無法從「實作 middleware」直接推導，是部署到生產環境後不可見的決策）
2. **繞過/bypass 機制**：是否存在緊急繞過 rate limiting 的機制（e.g. emergency flag、admin override）
3. **限速規則的動態可更新性**：速率設定是靜態設定檔 / 動態可在線修改（不同於「白名單」，是規則本身的可變性）
4. **限速規則的多層疊加**：是否多層限速（per-user + global 同時存在）還是單層

**CommitA — 新維度列表（覆蓋 elicit Round 1 未捕捉的）：**
- 可觀測性維度（metrics / logs / none）
- bypass 機制（需要 / 不需要）
- 規則動態性（靜態 / 動態可更新）
- 多層限速（單層 / 多層疊加）

---

**CommitB/C — 維度組合缺口分析（B mode：找出 failure paths 和 cross-cutting concerns）：**

構建高風險組合矩陣，聚焦 failure/degradation paths 和 cross-cutting concerns：

**Failure/Degradation Path 組合缺口：**

1. **[分散式部署 × in-memory 存儲]**
   → 每個實例各自計數，限速實際上失效（每實例允許 N 次，K 個實例 = K×N 次穿透）
   → 揭示：「存儲後端選擇」在分散式下不是實現細節而是正確性前提

2. **[Redis 存儲 × Redis 故障]**（存儲後端失效路徑，elicit 未觸及）
   → Redis 宕機時 middleware 行為：fallback 到 pass-all / fail-closed（拒絕全部）/ 使用本地計數
   → 揭示：降級策略（degradation policy）是獨立決策維度

3. **[sliding window × 高並發]**
   → sliding window 需要精確時間戳記錄，在高並發下可能有 race condition（非原子操作時計數不準確）
   → 揭示：限速策略選擇受限於原子性保證能力（Redis INCR 原子 vs 應用層計算）

4. **[token bucket × 分散式 × 非原子操作]**
   → 多實例共享 token bucket 時，令牌消耗必須原子（Redis Lua script / SETNX），否則雙重消耗
   → 揭示：策略正確性依賴底層操作原子性，是 correctness gap 不是配置問題

5. **[多層疊加限速 × 計數重置時間不對齊]**
   → per-user(1min window) + global(1hour window) 同時存在時，窗口重置時間點不一致，計數邏輯複雜
   → 揭示：多層限速的時間窗口對齊是隱性約束

**Cross-cutting Concerns 組合缺口：**

6. **[可觀測性 × 超限行為]**（cross-cutting）
   → 超限事件是否被記錄？記錄粒度如何？沒有可觀測性，限速規則有效性無法驗證
   → 揭示：可觀測性不是 nice-to-have，是 rate limiter 運營可信度的基礎

7. **[bypass 機制 × 安全性]**（cross-cutting security）
   → bypass 機制本身成為攻擊面（攻擊者偽造 admin token 繞過限速）
   → 揭示：bypass 需要獨立的鑒權機制，是安全維度而非運維維度

8. **[白名單 × 分散式一致性]**
   → 白名單列表在多實例間的同步問題（本地 vs 共享存儲）
   → 揭示：白名單不只是「有無」，而是同步策略問題

9. **[規則動態可更新性 × 計數狀態]**
   → 動態更新速率閾值時，現有計數窗口如何處理（立即生效 vs 等下一個窗口）
   → 揭示：規則變更的即時生效語義是獨立的、不可見的決策

10. **[限速粒度 × 認證機制]**
    → per-user 限速需要能識別 user（要求 authenticated requests）；per-IP 在 NAT/代理後面會失準
    → 揭示：限速粒度與認證機制強綁定，是 cross-cutting concern

**新增獨立維度（從組合分析中浮現的）：**

11. **降級策略（degradation policy）**：存儲後端不可用時的行為（fail-open / fail-closed / fallback-local）
12. **操作原子性保證**：限速計數操作是否保證原子性（影響策略選擇的 correctness 前提）

---

**Expanded dimension list（elicit + coverage 合併後）：**

| # | 維度 | 來源 |
|---|------|------|
| 1 | 限速策略類型 | elicit |
| 2 | 限速粒度 | elicit |
| 3 | 速率閾值 | elicit |
| 4 | 超限行為 | elicit |
| 5 | 存儲後端 | elicit |
| 6 | 部署位置 | elicit |
| 7 | 現有技術棧 | elicit |
| 8 | 分散式/多實例環境 | elicit |
| 9 | 回應標頭 | elicit |
| 10 | 白名單/例外規則 | elicit |
| 11 | 可觀測性需求 | [COVERAGE] CommitA-dim |
| 12 | bypass 機制 | [COVERAGE] CommitA-dim |
| 13 | 規則動態可更新性 | [COVERAGE] CommitA-dim |
| 14 | 多層限速疊加 | [COVERAGE] CommitA-dim |
| 15 | 降級策略（存儲失效時） | [COVERAGE] CommitB-combo |
| 16 | 操作原子性保證 | [COVERAGE] CommitB-combo |

---

**Step 2 — B-source gaps（對照資訊表，所有維度均無 A-source，全部為缺口）：**

資訊表目前為空（第1輪起點），所有16個維度均為 B-source 缺口。

優先生成 Round 1 問題集，聚焦最高影響決策：
- 部署模式（影響存儲後端選擇的 correctness 前提）
- 存儲後端選擇
- 降級策略
- 限速策略類型
- 限速粒度
- 可觀測性需求

---

**Step 3 — Questions & Answers (B-source, B mode self-answer):**

- Q1: 這個 REST API 服務是單機部署還是多實例分散式部署？
  → A1: **分散式多實例**（公司 REST API 服務通常水平擴展，假設為多實例 + load balancer）

- Q2: 目前基礎設施中是否已有 Redis（或類似共享存儲）可供使用？
  → A2: **已有 Redis**（現代分散式系統的通用假設；若無則需部署，B-source 預設有）

- Q3: 存儲後端不可用時（如 Redis 宕機），應採用哪種降級策略？
  選項：(a) fail-open（放行全部）(b) fail-closed（拒絕全部）(c) fallback 到本地 in-memory 計數
  → A3: **fail-open**（生產 API 服務優先保可用性，B-source 預設）

- Q4: 限速策略偏好哪種算法？
  選項：(a) fixed window (b) sliding window (c) token bucket (d) leaky bucket
  → A4: **sliding window**（工程實踐中更平滑，B-source 預設）

- Q5: 限速粒度的主要需求為何？
  選項：(a) per-IP (b) per-user/API-key (c) per-endpoint (d) global
  → A5: **per-user/API-key**（API 服務通常有認證機制，B-source 預設）

- Q6: 超限時應回傳何種 HTTP 狀態碼/行為？
  選項：(a) 429 Too Many Requests (b) 排隊等待 (c) 降速 (d) 重導向
  → A6: **429 Too Many Requests**（REST API 標準實踐）

- Q7: 是否需要在回應標頭中包含 rate limit 資訊（X-RateLimit-Limit / X-RateLimit-Remaining / Retry-After）？
  → A7: **是**（API 消費者需要知道限速狀態，B-source 預設）

- Q8: 是否需要可觀測性支援（metrics / logs / alerts）？
  → A8: **是，需要 metrics + logs**（生產環境部署必要）

- Q9: 是否需要 bypass/緊急繞過機制？
  → A9: **否**（避免安全漏洞，預設不需要）

- Q10: 速率規則是否需要動態可更新（在不重啟服務的情況下修改閾值）？
  → A10: **否，靜態設定檔即可**（降低複雜度，B-source 預設）

---

**Info table additions this round:**

| 維度 | 值（B-source） | 輪次 | 來源 | 依據 |
|------|--------------|------|------|------|
| 分散式/多實例環境 | 分散式多實例 | R1 | elicit | 公司 API 服務水平擴展假設 |
| 存儲後端 | Redis（已有） | R1 | elicit | 分散式環境共享存儲標準 |
| 降級策略 | fail-open | R1 | coverage-R1-combo | 優先保可用性假設 |
| 限速策略類型 | sliding window | R1 | elicit | 工程實踐平滑流量假設 |
| 限速粒度 | per-user/API-key | R1 | elicit | 認證 API 服務假設 |
| 超限行為 | 429 Too Many Requests | R1 | elicit | REST API 標準 |
| 回應標頭 | 需要（X-RateLimit-* + Retry-After） | R1 | elicit | API 消費者需求假設 |
| 可觀測性需求 | metrics + logs | R1 | coverage-R1-dim | 生產部署必要假設 |
| bypass 機制 | 不需要 | R1 | coverage-R1-dim | 安全考量假設 |
| 規則動態可更新性 | 靜態設定檔 | R1 | coverage-R1-dim | 降低複雜度假設 |

---

### Round 2（standard elicit — no coverage-wop）

**Step 1 — 維度-資訊表交叉核查：**

對照 Round 1 資訊表，執行三步核查：

已有 A-source（B-mode 自答）條目的維度：分散式環境、存儲後端、降級策略、限速策略、限速粒度、超限行為、回應標頭、可觀測性、bypass、規則動態性

**仍為 B-source 缺口的維度（未在 R1 問題集涵蓋）：**

1. **速率閾值**（每分鐘/每小時允許多少請求？）— 具體數值
2. **部署位置**（app-level middleware / nginx / API gateway）
3. **現有技術棧**（語言/框架，影響 middleware 實作方式）
4. **白名單/例外規則**（是否需要特定 IP 或服務帳號豁免）
5. **多層限速疊加**（是否需要 global + per-user 雙層）
6. **操作原子性保證**（Redis 操作是否需要 Lua script 確保原子性）

**Step 2 — B-source gaps list:**
- 速率閾值（具體數值）
- 部署位置
- 現有技術棧
- 白名單/例外規則
- 多層限速疊加
- 操作原子性保證

**Step 3 — Questions & Answers (B-source):**

- Q11: 每個 API-key/user 的速率限制值為何？
  選項：(a) 嚴格（≤100 req/min）(b) 標準（100-1000 req/min）(c) 寬鬆（>1000 req/min）
  → A11: **標準（約 100-500 req/min）**（一般 B2B API 常見值，B-source 預設）

- Q12: middleware 部署在哪個層級？
  選項：(a) application-level middleware (b) nginx/HAProxy (c) API gateway (如 Kong/AWS API Gateway)
  → A12: **application-level middleware**（任務描述說「實作 middleware」，直接指向應用層）

- Q13: 後端服務主要使用哪個語言/框架？
  選項：(a) Node.js/Express (b) Python/FastAPI or Flask (c) Go (d) Java/Spring (e) 其他
  → A13: **Node.js/Express 或 Python**（常見 B-source 預設，選 Python/FastAPI 作為代表）

- Q14: 是否需要白名單機制（特定 IP / 服務帳號豁免限速）？
  → A14: **是**（內部服務間呼叫常需豁免，B-source 預設）

- Q15: 是否需要多層限速疊加（如同時有 per-user + global 兩層）？
  → A15: **否，單層 per-user 即可**（降低複雜度，B-source 預設）

- Q16: Redis 操作是否需要 Lua script 確保原子性（避免 race condition）？
  → A16: **是**（sliding window + Redis 的正確實作需要原子操作）

---

**Info table additions this round:**

| 維度 | 值（B-source） | 輪次 | 來源 | 依據 |
|------|--------------|------|------|------|
| 速率閾值 | 100-500 req/min per user | R2 | elicit | B2B API 常見值假設 |
| 部署位置 | application-level middleware | R2 | elicit | 任務描述直接指示 |
| 現有技術棧 | Python/FastAPI（代表性假設） | R2 | elicit | 常見後端框架假設 |
| 白名單/例外規則 | 需要（內部服務豁免） | R2 | elicit | 內部服務呼叫假設 |
| 多層限速疊加 | 否，單層 | R2 | coverage-R1-dim | 降低複雜度假設 |
| 操作原子性保證 | 是，Redis Lua script | R2 | coverage-R1-combo | sliding window 正確性要求 |

---

### Round 3（standard elicit — no coverage-wop）

**Step 1 — 維度-資訊表交叉核查：**

對照累積資訊表（R1 + R2 共 16 個維度，已有 16 個條目）逐一核查。

16 個已識別維度全部已有對應 A-source（B-mode）條目：

| 維度 | 狀態 |
|------|------|
| 限速策略類型 | ✓ sliding window |
| 限速粒度 | ✓ per-user/API-key |
| 速率閾值 | ✓ 100-500 req/min |
| 超限行為 | ✓ 429 |
| 存儲後端 | ✓ Redis |
| 部署位置 | ✓ app-level |
| 現有技術棧 | ✓ Python/FastAPI |
| 分散式/多實例 | ✓ 多實例 |
| 回應標頭 | ✓ 需要 |
| 白名單/例外規則 | ✓ 需要 |
| 可觀測性需求 | ✓ metrics+logs |
| bypass 機制 | ✓ 不需要 |
| 規則動態可更新性 | ✓ 靜態 |
| 多層限速疊加 | ✓ 單層 |
| 降級策略 | ✓ fail-open |
| 操作原子性保證 | ✓ Lua script |

**B-source 缺口清單：零個新缺口**

→ 初步達到終止條件（Step 1 缺口為零）

**→ 進入 Insertion Point 2：Pre-termination Coverage-wop Scan**

---

### Pre-termination Coverage-wop Scan

**條件：elicit-wop Step 1 在 Round 3 發現零個新缺口。**

**→ Insertion Point 2 — Coverage-wop（termination check）：**

Context：任務描述 + 完整最終資訊表（16 個維度 × 16 個條目）

---

**CommitA — 終止前全域掃描，新維度識別：**

對完整資訊表做全域 context 掃描，尋找未覆蓋的語義維度。

掃描結果：

大多數核心實作決策已覆蓋。發現以下潛在遺漏維度：

1. **限速 key 的產生策略**（rate limit key 如何從請求中提取？從 JWT claims / API-key header / IP，以及 key 的命名結構）
   → 與「限速粒度」語義不同：粒度是「以什麼單位計算」，key 策略是「如何從請求提取識別符」
   → 邊界案例：若粒度是 per-user 但 key 從 JWT sub 提取，JWT 解析失敗時行為未定義
   → **保留為獨立維度**

2. **測試/驗收策略**（middleware 上線前如何驗證限速行為正確？unit test / load test / staging 環境）
   → 不同於實作細節，是交付完整性的決策維度

CommitA 新維度（終止前掃描）：
- **rate limit key 提取策略**（JWT sub / API-key header / IP / 自訂欄位）
- **測試/驗收策略**（unit-test / load-test / staging-only）

---

**CommitB/C — 組合層面約束分析（correctness / performance / security）：**

以完整 16 條目資訊表為基礎，掃描值組合的組合層約束。

**Correctness gaps from dimension interactions：**

C1. **[sliding window × Redis Lua script × per-user key × 白名單]**
→ 白名單檢查必須在 Redis 計數操作之前執行（否則白名單 user 的計數仍然累積，浪費 Redis 資源且可能誤觸發降級）
→ 操作順序（whitelist-check-first vs count-first）是正確性約束，未在任何維度條目中被表達
→ **新缺口：操作執行順序（whitelist-check-first / count-first / parallel）**

C2. **[fail-open 降級 × sliding window × 分散式多實例]**
→ Redis 不可用 → fail-open 放行全部。但在多實例環境，部分實例 Redis 可用、部分不可用時，
  實際上只有部分請求被限速，其他穿透 → 不一致的限速行為
→ 此組合場景的行為是否可接受，是正確性決策（可接受/不可接受）
→ **現有「降級策略」條目未覆蓋「部分節點失聯」的局部降級場景語義**

C3. **[sliding window × 時鐘同步]**
→ sliding window 計算依賴請求時間戳，分散式多實例若節點時鐘不同步（NTP 漂移），
  計算出的 window 邊界不一致，導致計數錯誤
→ 此問題與「操作原子性」不同（原子性保護 Redis 操作，時鐘漂移發生在 Redis 操作之前）
→ **新缺口：時鐘同步假設（是否假設 NTP 同步？可接受漂移範圍？）**

**Performance gaps from dimension interactions：**

P1. **[per-user 粒度 × sliding window × 高 QPS × Redis]**
→ 每個請求需要 1 次 Redis 讀+1次寫（Lua script），per-user sliding window 需要存儲每個 user 的時間戳列表
→ 在高並發下（10k req/s × 500 users = 5M Redis ops/s），Redis 成為性能瓶頸
→ 「速率閾值」條目只記錄了 per-user 限制值，未捕捉 Redis 負載上限的考量
→ **新缺口：Redis 負載容量評估（是否做過 Redis throughput 評估？）**

P2. **[白名單 × Redis]**
→ 白名單如果存放在 Redis 中（動態同步），每次請求需要額外 Redis 查詢
→ 如果存放在本地（靜態設定），白名單更新不即時
→ 此 performance/consistency tradeoff 未在任何維度中捕捉
→ **歸入「白名單」維度的深化，非新獨立維度**

**Security gaps from dimension interactions：**

S1. **[per-user/API-key 粒度 × rate limit key 提取策略]**（來自 CommitA 新維度）
→ 若攻擊者能偽造 API-key header（middleware 是否驗證 key 的有效性？），rate limiting 即被繞過
→ Rate limiting middleware 是否依賴上游認證，還是自己驗證 key？
→ **新缺口：key 驗證責任歸屬（middleware-validates / upstream-auth-required / trust-header）**

S2. **[sliding window × 分散式 × time-of-check-to-time-of-use]**
→ 在 Redis Lua 保護下基本已解決，但需確認 Lua 腳本的 TOCTOU 封閉性
→ 已被「操作原子性保證: Lua script」部分覆蓋 → 不是新缺口

---

**新增缺口問題（B mode 自答）：**

- Q17: sliding window 在多實例環境下，操作順序偏好？
  選項：(a) 先查白名單再計數 (b) 先計數再查白名單 (c) 並行查詢
  → A17: **先查白名單再計數**（避免不必要計數，正確性 + 效能）

- Q18: 在分散式環境中，是否能接受「部分節點 Redis 不可用 → 部分請求不受限速」的局部降級行為？
  → A18: **可接受**（fail-open 的語義延伸，B-source 預設）

- Q19: sliding window 實作是否假設所有節點 NTP 時鐘同步（漂移 < 1 秒）？
  → A19: **是，假設 NTP 同步**（正常 K8s/雲端環境假設）

- Q20: rate limit key 如何從請求中提取？
  選項：(a) JWT sub 欄位 (b) X-API-Key header (c) 組合（IP + API-key）(d) 自訂
  → A20: **X-API-Key header**（直接 API key 認證場景，B-source 常見）

- Q21: rate limiting middleware 是否需要自行驗證 API-key 有效性（非只計數）？
  選項：(a) middleware 信任 header，不驗證 (b) middleware 驗證 key 存在性 (c) 依賴上游 auth
  → A21: **依賴上游 auth**（分離關注點，middleware 只計數）

- Q22: Redis 的預期 throughput 是否做過容量評估（QPS × users 預估）？
  → A22: **未做正式評估，預估 < 1000 req/s 整體**（假設未來可能需要 Redis cluster）

**Is coverage-wop satisfied? (no new gaps):** 

在 Q17-Q22 回答後，進行最後核查：

追加的維度（rate limit key 提取策略、操作執行順序、局部降級語義、時鐘同步假設、key 驗證責任、Redis 容量）已全部被 Q17-Q22 覆蓋並自答。

再做一輪掃描：是否仍有組合層缺口？
- 已覆蓋：分散式 × 存儲 × 策略的 correctness
- 已覆蓋：security（key 偽造、繞過）
- 已覆蓋：performance（Redis 負載）
- 已覆蓋：操作順序、降級語義、時鐘
- 測試/驗收策略（CommitA 新增）：尚未自答

- Q23: middleware 如何驗收測試？
  選項：(a) 單元測試 + mock Redis (b) 整合測試 + 真實 Redis (c) load testing 在 staging
  → A23: **整合測試 + staging load test**（生產關鍵路徑 middleware 最低要求）

**Coverage-wop satisfied: Yes**（所有組合層缺口均已補問並 B-source 自答，無新缺口殘餘）

---

**Info table additions from pre-termination scan:**

| 維度 | 值（B-source） | 輪次 | 來源 | 依據 |
|------|--------------|------|------|------|
| 操作執行順序 | 先查白名單再計數 | R3 | coverage-term-combo | 避免不必要計數，正確性優先 |
| 局部降級語義 | 可接受局部不限速 | R3 | coverage-term-combo | fail-open 語義延伸 |
| 時鐘同步假設 | 假設 NTP 同步（< 1s 漂移） | R3 | coverage-term-combo | 雲端/K8s 環境標準假設 |
| rate limit key 提取 | X-API-Key header | R3 | coverage-term-dim | 直接 API key 認證場景 |
| key 驗證責任 | 依賴上游 auth | R3 | coverage-term-combo | 分離關注點設計 |
| Redis 容量評估 | 未做正式評估，預估 < 1000 req/s | R3 | coverage-term-combo | 當前規模假設 |
| 測試/驗收策略 | 整合測試 + staging load test | R3 | coverage-term-dim | 生產關鍵路徑最低要求 |

---

## Final Information Table

| 維度 | 值（B-source） | 輪次 | 來源類型 | 依據 |
|------|--------------|------|----------|------|
| 限速策略類型 | sliding window | R1 | elicit | 工程實踐平滑流量假設 |
| 限速粒度 | per-user/API-key | R1 | elicit | 認證 API 服務假設 |
| 超限行為 | 429 Too Many Requests | R1 | elicit | REST API 標準 |
| 存儲後端 | Redis（已有） | R1 | elicit | 分散式環境共享存儲標準 |
| 分散式/多實例環境 | 分散式多實例 | R1 | elicit | 公司 API 服務水平擴展假設 |
| 回應標頭 | 需要（X-RateLimit-* + Retry-After） | R1 | elicit | API 消費者需求假設 |
| 降級策略 | fail-open | R1 | coverage-R1-combo | 優先保可用性假設 |
| 可觀測性需求 | metrics + logs | R1 | coverage-R1-dim | 生產部署必要假設 |
| bypass 機制 | 不需要 | R1 | coverage-R1-dim | 安全考量假設 |
| 規則動態可更新性 | 靜態設定檔 | R1 | coverage-R1-dim | 降低複雜度假設 |
| 速率閾值 | 100-500 req/min per user | R2 | elicit | B2B API 常見值假設 |
| 部署位置 | application-level middleware | R2 | elicit | 任務描述直接指示 |
| 現有技術棧 | Python/FastAPI | R2 | elicit | 常見後端框架假設 |
| 白名單/例外規則 | 需要（內部服務豁免） | R2 | elicit | 內部服務呼叫假設 |
| 多層限速疊加 | 否，單層 | R2 | coverage-R1-dim | 降低複雜度假設 |
| 操作原子性保證 | 是，Redis Lua script | R2 | coverage-R1-combo | sliding window 正確性要求 |
| 操作執行順序 | 先查白名單再計數 | R3 | coverage-term-combo | 避免不必要計數，正確性優先 |
| 局部降級語義 | 可接受局部不限速 | R3 | coverage-term-combo | fail-open 語義延伸 |
| 時鐘同步假設 | 假設 NTP 同步（< 1s 漂移） | R3 | coverage-term-combo | 雲端/K8s 環境標準假設 |
| rate limit key 提取 | X-API-Key header | R3 | coverage-term-dim | 直接 API key 認證場景 |
| key 驗證責任 | 依賴上游 auth | R3 | coverage-term-combo | 分離關注點設計 |
| Redis 容量評估 | 未做正式評估，預估 < 1000 req/s | R3 | coverage-term-combo | 當前規模假設 |
| 測試/驗收策略 | 整合測試 + staging load test | R3 | coverage-term-dim | 生產關鍵路徑最低要求 |

**總計：23 個條目**

---

## Targeted Coverage-wop Contribution Analysis

### What Round-1 coverage-wop added vs what standard elicit would have found naturally:

| 新增維度/缺口 | Coverage-wop 識別時機 | Standard elicit 自然發現時機 | 評估 |
|---|---|---|---|
| 可觀測性需求 | R1 CommitA（維度掃描） | R3-R4（生產部署考量輪） | elicit 會找到，但延遲 2 輪 |
| bypass 機制 | R1 CommitA（維度掃描） | 可能永遠不會（安全維度不在 happy-path） | **coverage-wop 獨特貢獻** |
| 規則動態可更新性 | R1 CommitA（維度掃描） | R2-R3（實作細節輪） | elicit 可能找到，但較晚 |
| 多層限速疊加 | R1 CommitA（維度掃描） | R2（多粒度問題延伸） | elicit 會找到，可能同輪 |
| 降級策略 | R1 CommitB（組合分析：Redis×故障） | **可能永遠不會**（failure path，不在任務描述表面） | **coverage-wop 獨特貢獻** |
| 操作原子性保證 | R1 CommitB（組合：sliding×分散式×非原子） | R2-R3（技術細節輪） | elicit 可能找到，需要技術問題觸發 |

**關鍵發現：**
- bypass 機制和降級策略是 coverage-wop 的**不可替代貢獻**：elicit-wop 的 happy-path 維度識別系統性地看不到 failure path 和 security cross-cutting concern
- Round-1 coverage-wop 在維度枚舉時就插入了這些結構性盲區，避免後期發現成本更高

---

### What pre-termination coverage-wop added vs what Round-by-round coverage-wop found:

| 缺口 | 終止前 coverage 識別 | 每輪 coverage 可能識別時機 | 評估 |
|---|---|---|---|
| 操作執行順序（whitelist-check-first） | R3 終止前掃描（組合：白名單×計數×順序） | R1 B/C（若每輪跑：白名單×計數組合） | 每輪可能更早找到（R1） |
| 局部降級語義（部分節點失聯） | R3 終止前掃描 | R1 B/C（fail-open×分散式） | 每輪可能更早（R1-R2） |
| 時鐘同步假設 | R3 終止前掃描 | R2 B/C（sliding window×分散式×時鐘） | 每輪可能更早（R2） |
| rate limit key 提取策略 | R3 終止前掃描（CommitA 新維度） | R2 CommitA（per-user×key 提取） | 每輪可能更早（R2） |
| key 驗證責任歸屬 | R3 終止前掃描（security 組合） | R2 B/C（per-user×security） | 每輪可能更早（R2） |
| Redis 容量評估 | R3 終止前掃描（performance 組合） | R1 B/C（per-user×Redis×高 QPS） | 每輪可能更早（R1） |
| 測試/驗收策略 | R3 終止前掃描（CommitA 新維度） | R1-R2（cross-cutting concern） | 每輪可能更早（R1-R2） |

**關鍵發現：**
- 終止前掃描確實捕捉到了 7 個額外缺口，全部是**可以在更早輪次（R1-R2）被每輪 coverage-wop 識別的缺口**
- 終止前掃描的「網」更粗：在完整資訊表下一次性掃描，但時間點延遲
- 每輪 coverage-wop 的優勢：在資訊積累較少時即識別出組合缺口，使後續問題更有針對性

---

### Assessment — is targeted insertion sufficient?

**Does it catch Type A gaps (failure paths, cross-cutting — Round 1 insertion)?**

**是，且效果顯著：**
- Round-1 coverage-wop 準確捕捉了 2 個 elicit-wop 永遠無法自然發現的缺口：
  1. **bypass 機制**（安全 cross-cutting concern，happy-path 維度識別盲區）
  2. **降級策略**（failure path，Redis 故障的行為決策）
- 這些缺口若在實作後才發現，修改成本遠高於 elicitation 階段

**Does it catch Type B gaps (combination constraints — termination insertion)?**

**部分是，但有系統性延遲：**
- 終止前掃描確實捕捉到了 7 個組合約束缺口（correctness、performance、security）
- 但所有這些缺口**理論上都可以被每輪 coverage-wop 在 R1-R2 更早識別**
- 終止前掃描的問題：在 Round 3（所有維度已確認後）才掃描，缺少中間輪次的資訊積累指引
- 實際上還是能捕捉這些缺口（在 B mode 下自答後），只是稍晚

**What does it miss vs running coverage-wop every round?**

針對性插入（targeted）與每輪都跑的主要差距：

1. **時機效率**：每輪 coverage-wop 在 R1 就能識別操作執行順序、Redis 容量、時鐘同步等問題，讓 R2 問題更精準；targeted 模式在 R3 才補問，資訊損失較小但「問題精準度」略低
2. **無中間輪次的組合視角**：R2 新增白名單條目後，若立即做 coverage-wop 可能識別「白名單×計數順序」；targeted 模式沒有 R2 後的組合掃描
3. **終止前補問的自然程度**：在資訊完整後做組合掃描，補問方向有些像「事後追問」，不如中間輪次的自然遞進

**總體評估：**
- **Type A（R1 插入）**：充分且必要，覆蓋了 standard elicit 永遠不會識別的缺口
- **Type B（終止前插入）**：充分但效率較低，能捕捉但時機偏晚
- **最大收益在 Type A**：failure paths 和 security cross-cutting concerns 是 happy-path elicitation 的系統性盲區，Round-1 coverage-wop 解決了這個根本問題
- **相較每輪都跑的主要損失**：中間資訊積累後的組合缺口識別時機

---

## Execution Summary

- **Total rounds**: 3（R1 含 Round-1 coverage-wop 插入；R3 觸發終止前 coverage-wop 插入）
- **Total dimensions/entries**: 23
- **Source breakdown**:
  - **elicit（pure）**: 12 條（R1: 7條, R2: 5條）
  - **coverage-R1-dim**: 4 條（可觀測性、bypass、規則動態性、多層限速）
  - **coverage-R1-combo**: 2 條（降級策略、操作原子性）
  - **coverage-term-dim**: 2 條（rate limit key 提取策略、測試/驗收策略）
  - **coverage-term-combo**: 5 條（操作執行順序、局部降級語義、時鐘同步假設、key 驗證責任、Redis 容量）

- **Termination**: Round 3 elicit Step 1 零缺口 → 觸發終止前 coverage-wop 掃描 → 發現 7 個新缺口 → B-mode 自答後再次掃描 → 確認無新缺口 → 宣告收斂

- **Oracle context value vs standard vs every-round**:
  - vs standard elicit（無 coverage）：targeted coverage 額外提供了 **11 個缺口條目**（6 from R1 coverage + 7 from termination coverage），其中 2-3 個是 standard elicit 永遠不會識別的（bypass、降級策略）
  - vs every-round coverage：targeted 版本在 R1 和 termination 各插入一次，損失了 R2 post-insert 的中間組合掃描；估計損失約 0-2 個可以更早捕捉的缺口（但最終都在 termination scan 補上）；在 B mode 下效率損失可接受，在真實 user oracle 下可能造成 R2 問題設計略不精準
