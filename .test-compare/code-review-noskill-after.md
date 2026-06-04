# ground-wop 執行記錄：Python 程式碼審查（無目標技能）

**執行日期**：2026-06-04
**模式**：Mode B（所有問題由 agent 以 tool oracle 自答）
**目標技能**：無

---

## Phase 1：Oracle 維度填補

**output-compression**：`phase:1 mandatory_dims:[0] coverage:[0/0] source:tool-oracle-self-answer`

**Pre-step**：無目標技能 → 強制維度清單為空，elicit 完全從任務描述自行探索。

**elicit-wop 執行（tool oracle 自答）：**

| 問題 | Tool Oracle 自答 |
|------|----------------|
| Q1：執行環境與資料庫類型 | 通用 Python 環境，db 為類 DB-API 2.0 相容介面；fetchone() 回傳 dict-like row object |
| Q2：user_ids 資料類型與來源 | 可為整數或字串的 iterable，來源不限（HTTP 請求、外部輸入皆可能），存在不受信任輸入風險 |
| Q3：metadata 欄位結構保證 | 無保證——可能為 None、非 JSON 字串、或 JSON 存在但缺少 config/last_login key |
| Q4：效能需求（user_ids 規模） | 無明確說明，但迴圈逐一查詢暗示 N+1 問題，規模可從數十到數萬不等 |
| Q5：錯誤處理期望行為 | 函式無任何 try/except，表示設計者未處理；應評估各失敗點的合理行為 |
| Q6：回傳值使用場景 | 從命名推斷為通用資料獲取函式，可能用於 API 回應或業務邏輯，無特定限制 |

---

## Phase 2：全元素讀取 + 執行框架推導

**output-compression**：`phase:2 skill:[none] A_invariants:[N/A] A_commit_edges:[N/A] A_arch_type:[N/A] A_iter_state:[N/A] B_edges:[6條] dynamic_invariants:[6維度] merged_framework:true`

### Part A
無目標技能 → [A-invariants] = 空，[A-commit-edges] = 空，[A-arch-type] = N/A，[A-iter-state] = N/A

### Part B：動態執行框架推導

**動態 intent**：找出此程式碼片段中所有類別的問題（安全、正確性、效能、可維護性、風格），並為每個問題提供具體改進建議，最終使讀者能理解問題嚴重程度與修復方向。

**[B-edges]（執行義務）**：
1. 必須涵蓋 SQL injection 分析（oracle context Q2 揭露外部輸入風險）
2. 必須涵蓋 None/null 比較慣例（oracle context Q3 揭露 metadata 結構風險）
3. 必須涵蓋 JSON 解析與 key 存取的錯誤處理（oracle context Q3）
4. 必須涵蓋 N+1 查詢問題（oracle context Q4）
5. 必須涵蓋錯誤處理設計（oracle context Q5）
6. 必須涵蓋 Python 風格慣例（如 `id` shadow 內建函數）

**[B-oracle-gaps]**：
- 回傳值的 partial result 行為在部分 user_id 不存在時是否為預期？→ Tool oracle：是
- `SELECT *` 在 schema 變更時的脆弱性是否屬於本次審查範圍？→ Tool oracle：是

### Part C：coverage-wop 識別任務型品質維度

**[dynamic-invariants]（6 維度）**：

| 維度 | 說明 | 可觀察判斷標準 |
|------|------|----------------|
| 安全性（Security） | SQL injection、資料洩露風險 | 是否使用參數化查詢；敏感資料是否暴露 |
| 正確性（Correctness） | 邊界條件、None 比較、缺 key 存取 | 程式是否在所有輸入情況下行為正確 |
| 效能（Performance） | N+1 查詢、不必要欄位讀取 | 是否有批次查詢、SELECT 限定欄位 |
| 錯誤處理（Error Handling） | 例外捕捉、失敗降級策略 | 是否有 try/except；失敗時是否有合理回傳 |
| 可維護性（Maintainability） | 命名衝突、型別清晰度、職責分離 | id shadow、函式長度、注釋充分性 |
| Python 慣例（Pythonic Style） | PEP 8、慣用語法 | is None vs != None、f-string 使用 |

**合併**：接地執行框架 = [B-edges] + [dynamic-invariants]；框架來源標記：全部來自 [B] 推導 + [C] coverage-wop

---

## Phase 3：Exec Graph 生成

**output-compression**：`phase:3 exec_graph:[topology:SC nodes:6 back_edge:N exit_cond:N/A] nodes_filled:true`

### 3a：圖拓樸實例化

[A-arch-type] = N/A（無目標技能），以 [dynamic-invariants] 6 維度作為節點種子。

- 各維度基本獨立，但安全性問題若未修復會影響其他維度分析 → 安全性優先
- 拓樸選擇：Sequential Chain（SC），依問題嚴重程度排序

```
N1(安全性) → N2(正確性) → N3(效能) → N4(錯誤處理) → N5(可維護性) → N6(Python慣例)
```

- back-edge：N（一次遍歷）
- exit_cond：N/A（SC 型）
- 執行強度標示：以動態推導不變量執行（宣告依賴型強度）

### 3b：節點填充

**N1 安全性**：
- 不變量 1.1：f-string 直接插入 SQL 構成 SQL injection 漏洞
- 不變量 1.2：必須改為參數化查詢（db.execute("... WHERE id = ?", (user_id,))）

**N2 正確性**：
- 不變量 2.1：`if row != None` 應改為 `if row is not None`
- 不變量 2.2：json.loads(None) 拋出 TypeError
- 不變量 2.3：meta['config'] / meta['last_login'] 可能 KeyError
- 不變量 2.4：SELECT * 在 schema 變更時靜默失敗

**N3 效能**：
- 不變量 3.1：N+1 查詢問題（每個 user_id = 一次 DB 往返）
- 不變量 3.2：應改為批次 IN 查詢
- 不變量 3.3：SELECT * 讀取冗餘欄位

**N4 錯誤處理**：
- 不變量 4.1：db.execute() 例外無捕捉
- 不變量 4.2：json.JSONDecodeError 無捕捉
- 不變量 4.3：user_ids=None 時 TypeError

**N5 可維護性**：
- 不變量 5.1：變數名 `id` 遮蔽內建函數
- 不變量 5.2：缺少 type hints
- 不變量 5.3：函式違反單一職責
- 不變量 5.4：無 docstring

**N6 Python 慣例**：
- 不變量 6.1：`!= None` 應改為 `is not None`（PEP 8 E711）
- 不變量 6.2：f-string 構建 SQL 是反模式
- 不變量 6.3：可考慮 dict comprehension 或 dataclass
- 不變量 6.4：函式名可更精確為 get_users_by_ids

---

## Phase 4：Commits 覆蓋補全

**output-compression**：`phase:4 gaps_found:[3] gaps_resolved:[3] exec_graph:[final_6_nodes_with_supplements]`

### coverage-wop 掃描

| 維度 × 節點 | N1安全 | N2正確 | N3效能 | N4錯誤處理 | N5可維護 | N6慣例 |
|------------|--------|--------|--------|-----------|---------|--------|
| 已涵蓋 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

### GAP 處理

- **GAP 1（部分觸及）**：N2 × 回傳語義——函式未說明「找不到的 id 靜默跳過」→ 補入 N2 補充說明
- **GAP 2（不可能格子）**：並發/執行緒安全 → 超出基本程式碼審查範圍，記錄為不可能格子
- **GAP 3（部分觸及）**：Testability → 補入 N5 補充節點（可 mock 的 db 介面設計建議）

---

## Phase 5：接地執行

**以動態推導不變量執行（宣告依賴型強度）**，宣告集合 = [dynamic-invariants] 6 維度表。

---

# Python 程式碼審查報告

```python
import json

def get_user_data(db, user_ids):
    result = {}
    for id in user_ids:
        row = db.execute(f"SELECT * FROM users WHERE id = {id}").fetchone()
        if row != None:
            meta = json.loads(row['metadata'])
            result[id] = {
                'name': row['name'],
                'email': row['email'],
                'config': meta['config'],
                'last_login': meta['last_login']
            }
    return result
```

---

## 問題 1（嚴重）：SQL Injection 漏洞

**位置**：第 5 行
```python
row = db.execute(f"SELECT * FROM users WHERE id = {id}").fetchone()
```

**問題說明**：`id` 直接以 f-string 插入 SQL 字串，若 `id` 來自不受信任的外部輸入（如 HTTP 請求參數），攻擊者可傳入 `"1 OR 1=1"` 或 `"1; DROP TABLE users"` 等 payload，導致全表洩露或資料破壞。

**改進建議**：改用參數化查詢：

```python
# SQLite / DB-API 2.0 風格
row = db.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()

# PostgreSQL (psycopg2) 風格
row = db.execute("SELECT * FROM users WHERE id = %s", (user_id,)).fetchone()
```

---

## 問題 2（中等）：None 比較使用不當

**位置**：第 6 行
```python
if row != None:
```

**問題說明**：PEP 8 明確規定單例物件（`None`、`True`、`False`）應使用識別運算子（`is`/`is not`）而非相等運算子（`==`/`!=`）。自定義 row 物件若覆寫 `__eq__`，可能產生非預期行為。

**改進建議**：
```python
if row is not None:
```

---

## 問題 3（嚴重）：JSON 解析無錯誤處理

**位置**：第 7 行
```python
meta = json.loads(row['metadata'])
```

**問題說明**：
- 若 `metadata` 欄位為資料庫 `NULL`（Python 中為 `None`），`json.loads(None)` 拋出 `TypeError`
- 若 `metadata` 欄位內容非有效 JSON 字串，拋出 `json.JSONDecodeError`
- 函式無任何 try/except，導致單筆資料解析失敗時整個函式崩潰

**改進建議**：
```python
try:
    meta = json.loads(row['metadata']) if row['metadata'] else {}
except json.JSONDecodeError:
    meta = {}  # 或 continue 跳過此筆、或 raise 重拋
```

---

## 問題 4（嚴重）：dict key 存取無保證

**位置**：第 9–10 行
```python
'config': meta['config'],
'last_login': meta['last_login']
```

**問題說明**：直接以 `meta['config']` 存取假設 `config` 與 `last_login` 一定存在於解析後的 JSON 中；若 metadata JSON 結構不完整，拋出 `KeyError`。

**改進建議**：
```python
'config': meta.get('config'),          # 不存在時回傳 None
'last_login': meta.get('last_login'),  # 或設定預設值 meta.get('last_login', '')
```

---

## 問題 5（重要）：N+1 查詢問題

**位置**：第 4–12 行（整個迴圈）

**問題說明**：迴圈中每個 `user_id` 執行一次獨立 DB 查詢。若 `user_ids` 有 1000 個元素，產生 1000 次 DB 往返，效能隨資料量線性劣化。

**改進建議**：改為批次查詢：

```python
def get_user_data(db, user_ids):
    if not user_ids:
        return {}
    
    placeholders = ",".join("?" * len(user_ids))
    rows = db.execute(
        f"SELECT name, email, metadata FROM users WHERE id IN ({placeholders})",
        tuple(user_ids)
    ).fetchall()
    
    result = {}
    for row in rows:
        try:
            meta = json.loads(row['metadata']) if row['metadata'] else {}
        except json.JSONDecodeError:
            meta = {}
        result[row['id']] = {
            'name': row['name'],
            'email': row['email'],
            'config': meta.get('config'),
            'last_login': meta.get('last_login'),
        }
    return result
```

---

## 問題 6（輕微）：SELECT * 讀取冗餘欄位

**位置**：第 5 行

**問題說明**：`SELECT *` 讀取資料表所有欄位，但函式只使用 `name`、`email`、`metadata` 三個欄位。多餘欄位增加網路傳輸量、記憶體使用，且在 schema 變更時可能靜默引入預期外的欄位。

**改進建議**：
```python
db.execute("SELECT id, name, email, metadata FROM users WHERE id = ?", (user_id,))
```

---

## 問題 7（輕微）：變數名 `id` 遮蔽內建函數

**位置**：第 4 行
```python
for id in user_ids:
```

**問題說明**：`id` 是 Python 內建函數（回傳物件記憶體位址），此賦值在迴圈作用域內遮蔽內建函數，屬不良慣例，可能在巢狀使用場景引起混淆。

**改進建議**：
```python
for user_id in user_ids:
```

---

## 問題 8（輕微）：缺少型別注釋與文件字串

**位置**：函式簽名

**問題說明**：`db`、`user_ids` 的型別不明，回傳格式未文件化，「找不到的 id 會靜默跳過」的行為語義未說明。

**改進建議**：
```python
from typing import Any

def get_user_data(db, user_ids: list[int]) -> dict[int, dict[str, Any]]:
    """
    批次查詢指定 user_ids 的使用者資料。
    
    找不到的 id 會靜默跳過（不包含在回傳 dict 中）。
    
    Args:
        db: DB-API 2.0 相容的資料庫連線物件
        user_ids: 要查詢的使用者 ID 列表
    
    Returns:
        以 user_id 為 key 的使用者資料 dict
    
    Raises:
        DatabaseError: 資料庫查詢失敗時
    """
```

---

## 完整改寫版本

```python
import json
from typing import Any


def get_users_by_ids(db, user_ids: list[int]) -> dict[int, dict[str, Any]]:
    """
    批次查詢指定 user_ids 的使用者資料。

    找不到的 id 會靜默跳過（不包含在回傳 dict 中）。
    metadata 欄位解析失敗時，config 與 last_login 回傳 None。

    Args:
        db: DB-API 2.0 相容的資料庫連線物件
        user_ids: 要查詢的使用者 ID 列表（不得為 None）

    Returns:
        以 user_id 為 key 的使用者資料 dict

    Raises:
        DatabaseError: 資料庫查詢失敗時
    """
    if not user_ids:
        return {}

    placeholders = ",".join("?" * len(user_ids))
    rows = db.execute(
        f"SELECT id, name, email, metadata FROM users WHERE id IN ({placeholders})",
        tuple(user_ids),
    ).fetchall()

    result = {}
    for row in rows:
        try:
            meta = json.loads(row["metadata"]) if row["metadata"] else {}
        except json.JSONDecodeError:
            meta = {}

        result[row["id"]] = {
            "name": row["name"],
            "email": row["email"],
            "config": meta.get("config"),
            "last_login": meta.get("last_login"),
        }

    return result
```

---

## 問題嚴重程度彙整

| # | 問題 | 維度 | 嚴重程度 |
|---|------|------|----------|
| 1 | SQL Injection 漏洞（f-string 拼接 SQL） | 安全性 | 嚴重 |
| 2 | None 比較使用 `!=` 而非 `is not` | 正確性 / 慣例 | 中等 |
| 3 | JSON 解析無錯誤處理（None 與非法 JSON） | 正確性 / 錯誤處理 | 嚴重 |
| 4 | dict key 存取無 `.get()` 保護 | 正確性 | 嚴重 |
| 5 | N+1 查詢問題 | 效能 | 重要 |
| 6 | `SELECT *` 讀取冗餘欄位 | 效能 / 可維護性 | 輕微 |
| 7 | 變數名 `id` 遮蔽內建函數 | 可維護性 / 慣例 | 輕微 |
| 8 | 缺少型別注釋與文件字串 | 可維護性 | 輕微 |
