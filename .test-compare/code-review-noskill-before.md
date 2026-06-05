# ground-wop 執行 Phase Log：Python 程式碼審查（無目標技能）

**執行時間**：2026-06-04
**Mode**：B（無目標技能，接地執行框架全部來自 [B] 推導）
**任務**：審查 `get_user_data` 函數，找出所有問題並提供具體改進建議

---

## 待審程式碼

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

## Phase 1：Oracle 維度填補

**Pre-step**：無目標技能 → 強制維度清單為空，elicit 完全從任務描述自行探索。

**elicit-wop 執行**（由 agent 以 tool oracle 自答）：

elicit-wop 提問框架——對「Python 程式碼審查」任務，識別需要填補的 oracle 維度：

**Q1：審查範圍邊界？**
A（tool oracle）：限定於所提供的函數片段（`get_user_data`），不包含呼叫端或資料庫 schema 假設推導。

**Q2：問題嚴重性分類框架？**
A（tool oracle）：採三級：Critical（安全/資料損失）、High（邏輯錯誤/效能）、Medium（可維護性/Python 慣例）。

**Q3：改進建議形式？**
A（tool oracle）：每個問題附具體程式碼修正範例（非僅描述）。

**Q4：目標 Python 版本假設？**
A（tool oracle）：Python 3.6+（f-string 已使用，推定現代 Python）。

**Q5：資料庫介面假設？**
A（tool oracle）：DB-API 2.0 相容介面（標準 Python DB 介面，支援 parameterized query）。

**Q6：效能考量範圍？**
A（tool oracle）：包含 N+1 查詢問題（逐筆 id 查詢）、型別轉換效率。

**Q7：例外處理期望深度？**
A（tool oracle）：識別所有缺失的例外處理點（json.loads 失敗、key 存取失敗、資料庫錯誤），並評估各點風險。

`phase:1 mandatory_dims:[0] coverage:[0/0] source:tool-oracle-self-answer`
*(無目標技能，強制維度清單為空；elicit 從任務自行探索產出 7 個維度)*

---

## Phase 2：全元素讀取 + 執行框架推導

**Part A**：無目標技能 → [A-invariants] = 空，[A-commit-edges] = 空，[A-arch-type] = N/A，[A-iter-state] = N/A。

**Part B**：從 Phase 1 elicit oracle context 推導：

**動態 intent**：
> 對 `get_user_data` 函數完整識別所有問題類別（安全漏洞、邏輯錯誤、效能缺陷、Python 慣例違反），每個問題提供嚴重性評級與具體程式碼修正，且審查輸出對每個維度均有覆蓋確認（不遺漏）。

**動態 edges [B]**（從 elicit oracle context 各維度推導執行義務）：
1. **安全掃描義務**：從 Q1（範圍） + Q5（DB 介面）推導——必須識別 SQL Injection 向量
2. **嚴重性標記義務**：從 Q2（分類框架）推導——每個問題必須標記 Critical/High/Medium
3. **程式碼修正義務**：從 Q3（建議形式）推導——每個問題必須附具體程式碼範例
4. **例外覆蓋義務**：從 Q7（例外處理深度）推導——所有缺失例外點均須識別
5. **效能分析義務**：從 Q6（效能考量）推導——N+1 查詢必須識別並建議批量方案
6. **Python 慣例義務**：從 Q4（Python 版本）+ Q2（分類）推導——識別 `id` 遮蔽、`!= None` 等慣例問題

**動態 oracle_decl [B]**（感知邊界缺口）：
- `row['metadata']` 的實際格式（假設為 JSON string，已透過 `json.loads` 確認）
- `meta['config']` 和 `meta['last_login']` 是否必定存在（無法確認，需標記為潛在 KeyError）
- 資料庫允許的最大 batch size（假設無限制）

**合併執行框架**：

| Edge | 來源 |
|------|------|
| SQL Injection 識別 | [B] |
| 嚴重性分級標記 | [B] |
| 程式碼修正範例 | [B] |
| 例外處理缺口識別 | [B] |
| N+1 效能問題 | [B] |
| Python 慣例違反 | [B] |

`phase:2 skill:none A_invariants:N/A A_commit_edges:N/A A_arch_type:N/A A_iter_state:N/A B_edges:6條 merged_framework:true`

---

## Phase 3：Exec Graph 生成

**3a：圖拓樸實例化**

無目標技能，從動態 intent + oracle context 推導最適圖拓樸：

任務是「多維度線性掃描 + 彙整」——各問題維度間無迴圈依賴，適合 **Sequential Chain（順序鏈）** 拓樸。

```
Exec Graph Topology: Sequential Chain (SC)
Nodes: 6
Back-edge: N（無迴圈，一次掃描）
Exit-cond: N/A（SC 無退出條件，執行至最終節點）

Graph:
N1: 安全問題掃描（SQL Injection）
  ↓
N2: 例外處理缺口分析
  ↓
N3: 效能問題分析（N+1 查詢）
  ↓
N4: Python 慣例違反識別
  ↓
N5: 輸出整合與嚴重性標記
  ↓
N6: 具體程式碼修正產出
```

**3b：節點填充（think-wop 框架）**

**N1：安全問題掃描**

子空間分析：
- f-string SQL 構成子空間：`f"SELECT * FROM users WHERE id = {id}"` — id 直接插值進 SQL 字串，若呼叫端傳入 `"1 OR 1=1"` 等值，將產生 SQL Injection
- 攻擊面子空間：`user_ids` 來自外部（函數參數），攻擊者可控制
- 嚴重性子空間：SQL Injection 可導致資料洩漏或全表讀取，屬 Critical

節點輸出不變量：
- 識別 f-string SQL 構成為 SQL Injection 向量
- 確認攻擊面（user_ids 來自外部）
- 標記嚴重性：Critical

**N2：例外處理缺口分析**

子空間分析：
- json.loads 失敗子空間：若 `row['metadata']` 不是合法 JSON，`json.loads` 拋出 `json.JSONDecodeError`，函數中斷且呼叫端無警告。嚴重性：High
- KeyError 子空間：`meta['config']` 和 `meta['last_login']` 假設 key 必定存在；若 metadata schema 版本不一致，拋出 `KeyError`。嚴重性：High
- 資料庫錯誤子空間：`db.execute(...)` 可能拋出資料庫相關例外（連線中斷、逾時），函數未處理。嚴重性：Medium
- row NULL 子空間：若欄位為 NULL，`row['name']` 可能為 None，影響下游處理

節點輸出不變量：
- 識別三個無例外處理缺口：json.loads、meta key 存取、db.execute
- 識別 NULL 欄位風險
- 各點嚴重性標記

**N3：效能問題分析**

子空間分析：
- N+1 查詢子空間：`for id in user_ids` 逐筆執行 SELECT，若 user_ids 有 N 筆，產生 N 次往返資料庫。嚴重性：High
- SELECT * 子空間：拉取所有欄位但只用到三個，浪費 I/O。嚴重性：Medium
- json.loads 重複解析子空間：每筆 row 均解析一次 JSON，可接受

節點輸出不變量：
- 識別 N+1 查詢問題並提供 IN clause 批量方案
- 識別 SELECT * 的潛在 I/O 浪費
- 嚴重性標記：N+1=High，SELECT*=Medium

**N4：Python 慣例違反識別**

子空間分析：
- `id` 遮蔽內建子空間：`for id in user_ids` — `id` 是 Python 內建函數（`id()`）。嚴重性：Medium
- `!= None` vs `is not None` 子空間：Python 慣例對 None 比較應使用 `is not None`（PEP 8）。嚴重性：Medium
- 型別標注缺失子空間：函數無型別標注，降低可讀性與靜態分析可能性。嚴重性：Medium
- docstring 缺失子空間：無 docstring，db 介面、user_ids 型別、例外行為均未說明。嚴重性：Medium

節點輸出不變量：
- 識別 `id` 內建遮蔽
- 識別 `!= None` vs `is not None`
- 識別型別標注與 docstring 缺失
- 全部嚴重性：Medium

**N5：輸出整合與嚴重性標記**

子空間分析：
- 問題計數子空間：N1(1問題) + N2(3問題) + N3(2問題) + N4(4問題) = 10個問題，需全部納入
- 嚴重性一致性子空間：Critical: SQL Injection；High: N+1查詢、json例外、KeyError；Medium: SELECT*、id遮蔽、!=None、型別標注、docstring、資料庫例外

節點輸出不變量：
- Critical: 1問題（SQL Injection）
- High: 3問題（N+1、json例外、KeyError）
- Medium: 6問題（SELECT*、id遮蔽、!=None、型別標注、docstring、db例外）

**N6：具體程式碼修正產出**

子空間分析：
- 修正完整性子空間：每個 Critical/High 問題必須有完整修正程式碼；Medium 問題至少有單行修正示範
- 修正一致性子空間：修正後的程式碼必須能組合成可運行的完整函數，不得相互矛盾

節點輸出不變量：
- 每個 Critical/High 問題有完整程式碼修正
- 產出「完整修正後函數」供對比

`phase:3 exec_graph:[topology:SC nodes:6 back_edge:N exit_cond:N/A] nodes_filled:true`

---

## Phase 4：Commits 覆蓋補全

**coverage-wop 執行**：

識別維度軸：
- 軸 A：問題類別（安全/例外/效能/慣例）
- 軸 B：輸出形式（識別/嚴重性/修正建議）

笛卡爾積矩陣（4×3 = 12格）：

| | 識別 | 嚴重性 | 修正建議 |
|---|---|---|---|
| 安全 | N1 已觸及 | N5 已觸及 | N6 已觸及 |
| 例外 | N2 已觸及 | N5 已觸及 | N6 已觸及 |
| 效能 | N3 已觸及 | N5 已觸及 | N6 已觸及 |
| 慣例 | N4 已觸及 | N5 已觸及 | N6 已觸及 |

**GAP 掃描**：

補充識別——**回傳值語義問題**（部分觸及）：
- 若所有 user_ids 均無對應 row，函數返回空字典 `{}`，呼叫端無法區分「沒有 user」vs「查詢失敗」
- 補入 N6-supplemental：回傳語義澄清建議

無法能存在格子：無（所有組合皆可能）

`phase:4 gaps_found:1 gaps_resolved:1 exec_graph:final_6_nodes_plus_1_supplement`

---

## Phase 5：接地執行 — 最終審查輸出

# Python 程式碼審查報告：`get_user_data`

## 問題總覽

| ID | 嚴重性 | 類別 | 問題描述 |
|----|--------|------|---------|
| P1 | Critical | 安全 | SQL Injection 漏洞（f-string 構成 SQL） |
| P2 | High | 效能 | N+1 查詢問題 |
| P3 | High | 例外 | `json.loads` 無例外處理 |
| P4 | High | 例外 | `meta['config']` / `meta['last_login']` KeyError 風險 |
| P5 | Medium | 效能 | `SELECT *` 拉取不必要欄位 |
| P6 | Medium | 慣例 | `id` 遮蔽 Python 內建函數 |
| P7 | Medium | 慣例 | `!= None` 應改為 `is not None` |
| P8 | Medium | 慣例 | 缺少型別標注 |
| P9 | Medium | 慣例 | 缺少 docstring |
| P10 | Medium | 例外 | 資料庫例外未處理（或未文件化） |

---

## 詳細問題說明與修正

### P1：SQL Injection 漏洞 [Critical]

**問題**：
```python
# 危險：直接將 id 插值進 SQL
row = db.execute(f"SELECT * FROM users WHERE id = {id}").fetchone()
```
若 `user_ids` 來自外部輸入（如 API 請求），攻擊者可傳入 `"1 OR 1=1"` 或 `"1; DROP TABLE users; --"` 等值，導致資料洩漏或資料庫損壞。

**修正**：
```python
# 使用 parameterized query
row = db.execute("SELECT name, email, metadata FROM users WHERE id = ?", (user_id,)).fetchone()
# 注意：不同資料庫驅動 placeholder 不同：SQLite 用 ?，PostgreSQL/MySQL 用 %s
```

---

### P2：N+1 查詢問題 [High]

**問題**：
```python
for id in user_ids:  # N 筆 id → N 次資料庫往返
    row = db.execute(...)
```
若 `user_ids` 有 1000 筆，產生 1000 次獨立查詢，效能急遽退化。

**修正**：
```python
# 一次批量查詢
placeholders = ",".join("?" * len(user_ids))
rows = db.execute(
    f"SELECT id, name, email, metadata FROM users WHERE id IN ({placeholders})",
    tuple(user_ids)
).fetchall()
```
注意：此處 f-string 只插值 `?` 佔位符（不插入用戶資料），安全無虞。

---

### P3：`json.loads` 無例外處理 [High]

**問題**：
```python
meta = json.loads(row['metadata'])  # 若 metadata 非合法 JSON，拋出 JSONDecodeError
```
資料庫資料損壞或格式升級時，函數將中斷，呼叫端無預期。

**修正**：
```python
try:
    meta = json.loads(row['metadata'])
except json.JSONDecodeError as e:
    # 視業務需求選擇：略過此 user、記錄警告、或重新拋出
    logging.warning(f"Invalid metadata for user_id={user_id}: {e}")
    continue  # 略過此 user
```

---

### P4：`meta` Key 存取 KeyError 風險 [High]

**問題**：
```python
'config': meta['config'],         # 若 key 不存在 → KeyError
'last_login': meta['last_login'],  # 若 key 不存在 → KeyError
```
若 metadata schema 有版本差異（舊資料無 `config` 欄位），函數中斷。

**修正**：
```python
'config': meta.get('config'),          # 不存在時返回 None
'last_login': meta.get('last_login'),  # 或提供預設值
```
或明確拋出帶上下文的例外：
```python
if 'config' not in meta or 'last_login' not in meta:
    raise ValueError(f"Malformed metadata for user_id={user_id}: missing required keys")
```

---

### P5：`SELECT *` 拉取不必要欄位 [Medium]

**問題**：只用到三個欄位，但 `SELECT *` 拉取全部（含大型 BLOB、歷史欄位等），浪費 I/O 與記憶體。

**修正**：
```python
db.execute("SELECT name, email, metadata FROM users WHERE id = ?", (user_id,))
```

---

### P6：`id` 遮蔽 Python 內建函數 [Medium]

**問題**：
```python
for id in user_ids:  # id 是 Python 內建函數，被遮蔽
```
遮蔽 `id()` 內建後，在此 scope 內無法使用 `id()` 函數，且違反 PEP 8。

**修正**：
```python
for user_id in user_ids:
```

---

### P7：`!= None` 應改為 `is not None` [Medium]

**問題**：
```python
if row != None:
```
`==` 觸發 `__eq__` 方法，可能產生非預期行為。Python 慣例對 None 比較使用 `is`/`is not`（PEP 8 明確規定）。

**修正**：
```python
if row is not None:
```

---

### P8：缺少型別標注 [Medium]

**修正**：
```python
from typing import Dict, Any
from collections.abc import Sequence

def get_user_data(db, user_ids: Sequence[int]) -> Dict[int, Dict[str, Any]]:
```

---

### P9：缺少 docstring [Medium]

**修正**：
```python
def get_user_data(db, user_ids: Sequence[int]) -> Dict[int, Dict[str, Any]]:
    """
    批量查詢用戶資料。

    Args:
        db: DB-API 2.0 相容的資料庫連線物件。
        user_ids: 要查詢的用戶 ID 序列。

    Returns:
        以 user_id 為 key 的字典，value 包含 name、email、config、last_login。
        不存在的 user_id 不會出現在結果中。

    Raises:
        json.JSONDecodeError: 若 metadata 欄位非合法 JSON。
        KeyError: 若 metadata 缺少 config 或 last_login 欄位。
    """
```

---

### P10：資料庫例外未處理 [Medium]

**問題**：`db.execute(...)` 可能拋出資料庫相關例外（連線中斷、查詢逾時），函數未處理也未在 docstring 文件化。

**修正選項**：
- 讓例外向上傳播（需在 docstring 說明）
- 或加入重試機制（視業務需求）

---

### 補充：回傳值語義澄清（N6-supplemental）

**問題**：若所有 id 均無對應 row，函數返回 `{}` 空字典，呼叫端無法區分「查無資料」vs「查詢過程發生錯誤」。

**建議**：在 docstring 明確說明空字典的語義（正常情況，非錯誤）。

---

## 完整修正後函數

```python
import json
import logging
from typing import Dict, Any
from collections.abc import Sequence


def get_user_data(db, user_ids: Sequence[int]) -> Dict[int, Dict[str, Any]]:
    """
    批量查詢用戶資料。

    Args:
        db: DB-API 2.0 相容的資料庫連線物件（SQLite 使用 ? 佔位符）。
        user_ids: 要查詢的用戶 ID 序列。

    Returns:
        以 user_id 為 key 的字典，value 包含 name、email、config、last_login。
        不存在的 user_id 不會出現在結果中。
        metadata 解析失敗的 user 將被略過並記錄警告。
    """
    if not user_ids:
        return {}

    placeholders = ",".join("?" * len(user_ids))
    rows = db.execute(
        f"SELECT id, name, email, metadata FROM users WHERE id IN ({placeholders})",
        tuple(user_ids)
    ).fetchall()

    result: Dict[int, Dict[str, Any]] = {}
    for row in rows:
        try:
            meta = json.loads(row['metadata'])
        except json.JSONDecodeError as e:
            logging.warning(f"Invalid metadata for user_id={row['id']}: {e}")
            continue

        result[row['id']] = {
            'name': row['name'],
            'email': row['email'],
            'config': meta.get('config'),
            'last_login': meta.get('last_login'),
        }

    return result
```

**改進摘要**：
- SQL Injection 修復（parameterized query）
- N+1 查詢改為批量 IN query
- 加入 json.loads 例外處理
- `meta.get()` 取代直接 key 存取
- `SELECT *` 改為明確欄位
- `id` → `user_id`（修正內建遮蔽）
- 加入型別標注與 docstring
