## Commits

**架構類型：Sequential Chain（順序鏈型）**

compile-taste-wop 有 5 個執行階段：讀入並識別重掃佇列 → 稀疏掃描識別命題候選 → 反案例驗證與 user 命題確認 → 生成 lens 並完成覆蓋決定 → WOP 候選掃描。

---

### Commit 1：Domain 載入與重掃佇列識別

**intent**：所有 domain 標準檔案與 manifest 已讀入，重掃佇列已確定（每個 pair 要麼進入重掃佇列，要麼持有 manifest 中「hash 比對通過」的沿用依據），無隱性未掃描 pair。

**edges**：
- hash 計算：`sha256sum <domain.md 路徑> | cut -c1-16`
- manifest 存在時：對每個 pair，manifest 中兩端 hash 均與當前相同 → 跳過，保留現有結論（valid_edge 或 null_edge）；其餘（hash 有變動、或 pair 不在 manifest 中）→ 加入重掃佇列
- manifest 不存在時：所有 pair 進入重掃佇列（全量 compile）
- 重掃佇列為空 → compile 等同無變動，不得進入後續任何 commit，不覆蓋 lens，不更新 manifest
- 操作範圍只限 `.claude/taste-standards/` 目錄下的 domain 標準檔案

**oracle**：domain 檔案的目錄結構是否完整（是否有 domain 因命名或路徑差異未被讀入）→ agent 只能按目錄結構讀取，無法感知 user 認為應存在但未建立的 domain

**validation**：
- 正向：所有 domain pair 矩陣已枚舉，每個 pair 要麼在重掃佇列中，要麼在 manifest 中有「hash 比對通過，沿用現有結論」的明確記錄
- 反向：若存在任何 pair 既無重掃佇列記錄、又無 manifest 沿用記錄（隱性未掃描），則拒絕進入 Commit 2

**completeness-termination**：所有 domain pair 均有明確的「進入重掃佇列」或「manifest 沿用」歸屬，且無隱性未掃描 pair 是否成立？

**output-compression**：`重掃佇列：[pair_A×pair_B, ...] 共N組；沿用 pair：M 組（hash 比對通過）；domain 清單：[d1, d2, ...]`

**context-requirements**：N/A（chain 起點）

---

### Commit 2：稀疏矩陣掃描（命題候選識別）

**intent**：重掃佇列中每個 pair 均有掃描結論（valid_edge 命題候選，或 null_edge 附理由），且 null_edge 結論有明確的不交叉理由（非感覺判斷）。

**edges**：
- 對每個重掃 pair，問：「是否存在一個判斷場景，需要兩個 domain 的標準同時成立才能完整表達這個判斷？」
- 找不到 → null_edge，記錄理由（兩端操作對象不同、標準無交叉結構等），不產出命題候選
- 不得因「感覺兩個 domain 有關聯」或「相鄰性」就強行產出命題候選——相鄰不等於交叉，感覺關聯不構成 valid_edge 的充分條件
- null_edge 是合法的掃描結論，不是掃描失敗
- 此 commit 只產出候選，不執行反案例驗證（反案例驗證屬 Commit 3）
- agent 不得以「找不到命題」以外的理由自行排除 pair

**oracle**：某 pair 的命題候選措辭是否正確捕捉到跨 domain 的共同判斷結構 → 此屬 Commit 3 的 user oracle，Commit 2 只識別候選存在性

**validation**：
- 正向：重掃佇列中每個 pair 均有結論標記（valid_edge 命題候選 或 null_edge 附理由），null_edge 理由為兩端標準不交叉的具體說明
- 反向：若任何 pair 的 null_edge 理由僅為「感覺不相關」或「相鄰但不確定」（而非具體的不交叉結構理由），則拒絕，重新執行掃描

**completeness-termination**：重掃佇列中所有 pair 均有「命題候選」或「null_edge 附具體不交叉理由」的掃描結論，且無任何 pair 因非掃描理由被排除是否成立？

**output-compression**：`命題候選：[pair_A×pair_B: 候選描述, ...] 共P條；null_edge：[pair_C×pair_D: 理由, ...] 共Q條`

**context-requirements**：從 Commit 1 output-compression 取：重掃佇列 pair 清單

---

### Commit 3：反案例驗證與 User 命題確認

**intent**：每條命題候選均通過合成反案例生成（agent 可描述具體失效樣貌）並經 user 確認反案例值得防禦，且命題措辭經 user 明確確認，有效 valid_edge 集合已建立；每條 valid_edge 通過雙向驗收（正向路由改變 + 反向退化識別）。

**edges**：
- 對每個命題候選，必須先完成以下步驟，才得向 user 提交命題確認：
  1. 生成合成反案例：「若此命題不存在於 lens，proxy-wop 在跨域任務中將呈現以下具體失效：……」
  2. agent 無法生成具體可感知的失效樣貌 → 退回 null_edge，不進入 user 確認
  3. 向 user 確認：「合成反案例是否確實代表值得防禦的判斷缺口？」
     - user 確認有效 → 命題進入 user 措辭確認
     - user 確認無關緊要 → 退回 null_edge
- 不得跳過反案例驗證直接提交命題給 user 確認——跳過即污染 lens
- 反案例由 agent 生成，不得要求 user 自行想像失效情境
- 命題措辭確認後，還需通過形式驗收：
  - 正向：proxy-wop 讀完後在執行前改變了對跨域任務的認知路由框架
  - 反向：若 proxy-wop 試圖將命題作為後期條件判斷使用，命題本身能識別此退化方式
  - 雙向均通過才得寫入 valid_edge 集合
- 命題若含條件性例外（「除非 domain A 情況……」），視為命題抽象失效症狀，需尋找更一般性跨域判斷結構；「此情境退回 null_edge」不是例外條款的合法出口
- user 已確認的 valid_edge 命題，只能基於兩個原因修改：hash 變動後重掃結果改變（需 user 確認新結論），或 user 主動提出修訂——不得在 hash 未變動時靜默降格或靜默修改措辭

**oracle**：
- 合成反案例是否確實代表值得防禦的判斷缺口（只有 user 知道此缺口是否真實值得防禦）
- 命題措辭是否正確捕捉跨 domain 的共同判斷結構（最終判斷在 user）

**validation**：
- 正向：每條進入 valid_edge 集合的命題均有完整路徑紀錄：反案例生成 → user 確認反案例有效 → user 確認命題措辭 → 雙向形式驗收通過
- 反向：若任何命題跳過反案例驗證直接進入 user 確認，或僅通過單向形式驗收（路由改變 vs 退化識別 缺一），則拒絕寫入 valid_edge 集合

**completeness-termination**：所有命題候選均已完成反案例驗證（通過 → valid_edge，失效 → null_edge），且所有 valid_edge 均通過雙向形式驗收並經 user 確認是否成立？

**output-compression**：`valid_edge（user確認）：[pair_A×pair_B: 命題, ...] 共V條；反案例退回 null_edge：[pair_C×pair_D, ...] 共R條`

**context-requirements**：從 Commit 2 output-compression 取：命題候選清單（pair 名稱 + 候選描述）

---

### Commit 4：Lens 草稿生成、三維度覆蓋比對與 Manifest 更新

**intent**：新 lens.md 包含完整 Domain 路由表（任務特徵 → 載入檔案映射）與 Cross-Proposition 總表（所有 valid_edge 以 `[domain_A × domain_B]` 標注，或全 null 顯式聲明），通過三維度覆蓋比對後覆蓋決定已作出，manifest 已以本次 compile 的最新 hash 更新（重掃 pair 寫新 hash，未重掃 pair 保留原記錄）。

**edges**：
- lens.md 必須具備兩個結構區塊：
  1. **Domain 路由表**：每個 domain 有「任務特徵 → 載入檔案」映射，使 proxy-wop 在執行前（而非執行中）完成 domain 識別
  2. **Cross-Proposition 總表**：所有 valid_edge 命題以 `[domain_A × domain_B]` 標注列出；若本次所有 pair 均為 null_edge，以顯式聲明替代命題清單，不得空白省略
- 覆蓋比對必須在覆蓋決定前完成，三維度缺一不可：
  - 維度1 路由覆蓋：新 lens 的 Domain 路由表是否覆蓋現有 lens 的所有 domain？
  - 維度2 命題深度：valid_edge 命題是否在深度上優於或等於現有版本？（user oracle）
  - 維度3 邊覆蓋：valid_edge 數量是否維持或增加？若減少，需有明確 null_edge 理由支撐
- 覆蓋合法條件：正向（新 lens 各維度不劣）+ 反向（現有 lens 無 valid_edge 在新版本中被無故降格）同時通過
- 任一維度不確定或劣化 → 維持現有 lens，記錄差異，不覆蓋
- 不得以「命題數量更多」作為唯一優劣判斷依據
- 不得在未完成三維度對照的情況下直接覆蓋——未對照即覆蓋屬結構性違規
- manifest 更新：重掃 pair 以當前 hash 寫入；未重掃 pair 保留原記錄（不得整體覆寫 manifest）
- 完整性保證依賴 manifest 作為閉合機制，屬宣告依賴型，不得宣稱更強的結構保證

**oracle**：
- 三維度覆蓋比對中，命題深度（維度2）的「優於或等於」需 user 感知判斷
- Domain 路由表中「任務特徵 → 載入檔案」映射是否正確捕捉 user 的路由直覺（agent 只提草稿，最終確認在 user）
- 邊覆蓋若降低，null_edge 理由是否充分支撐降低（有明確理由 vs 靜默降格需 user 判斷）

**validation**：
- 正向：lens.md 包含 Domain 路由表 + Cross-Proposition 總表（或全 null 顯式聲明）；三維度覆蓋比對已完成並記錄結論；覆蓋決定有明確依據；manifest 已更新（重掃 pair 新 hash，未重掃 pair 保留）
- 反向：若 lens.md 缺少兩個結構區塊之一，或 Cross-Proposition 總表空白省略（既無命題又無顯式聲明），或覆蓋決定在三維度比對前作出，或 manifest 整體覆寫（未重掃 pair 原記錄消失），則拒絕此 commit

**completeness-termination**：所有掃描 pair 的結論已記錄（本次掃描結論或 manifest 沿用記錄），lens.md 兩個結構區塊完整，三維度覆蓋比對結論已記錄，manifest 以本次 compile 最新 hash 更新，且完整性強度已顯式標記為宣告依賴型是否成立？

**output-compression**：`lens 狀態：覆蓋/維持（原因）；valid_edge 共V條；manifest 更新：重掃N對，沿用M對；Domain路由表：[d1, d2, ...]`

**context-requirements**：從 Commit 1 output-compression 取：domain 清單、沿用 pair 記錄；從 Commit 3 output-compression 取：user 確認的 valid_edge 命題集合（pair 名稱 + 命題）

---

### Commit 5：WOP 候選掃描

**intent**：每條 valid_edge 命題均已完成 WOP 候選評估（可一般化為 WOP principles 候選，或非候選），候選非空時 user 已確認每條候選的升格決定，結論已記錄於 lens 末尾。

**edges**：
- 對每條 valid_edge 命題，問：「將 domain-specific 名詞替換為抽象等價物後，這條命題是否仍然成立？它是關於『如何做跨域判斷』的結構性標準，而非『判斷哪個 domain』的內容標準？」
  - 是 → 列為 WOP 候選，說明可能對應哪個 WOP principles 層
  - 否 → 跳過
- 候選非空 → 向 user 提出每條候選，等待確認
  - 確認升格 → 呼叫 wop-modifier（wop-modifier 仍須回 user 確認具體措辭）
  - 拒絕升格 → 保留為 taste lens 的 cross-proposition，不修改任何 principles 檔案
- 候選為空 → 在 lens 末尾記錄「WOP 候選掃描：本次 valid_edge 均非 WOP 候選」
- WOP principles 檔案（`.claude/skills/*-principles/`）不得修改——發現候選只記錄並等待 user 決定
- 此 commit 只在 Commit 4 覆蓋決定完成後執行（無論 lens 是否覆蓋，WOP 候選掃描均需執行）

**oracle**：某條命題是否值得升格為 WOP principles → agent 可篩選候選，是否升格屬 user oracle，不可由 agent 單方面決定

**validation**：
- 正向：每條 valid_edge 均有 WOP 候選評估記錄（候選 + 對應 principles 層說明，或非候選）；候選非空時每條候選有 user 確認的升格決定；lens 末尾有 WOP 候選掃描結論記錄
- 反向：若任何 valid_edge 命題缺少 WOP 候選評估記錄（靜默跳過），或候選存在但未向 user 確認即自行決定升格或不升格，則拒絕此 commit

**completeness-termination**：所有 valid_edge 命題均已完成 WOP 候選評估，候選非空時 user 升格決定已記錄，lens 末尾有掃描結論是否成立？

**output-compression**：N/A（chain 終點）

**context-requirements**：從 Commit 4 output-compression 取：lens 狀態（覆蓋/維持）、valid_edge 共幾條；從 Commit 3 output-compression 取：valid_edge 命題集合（供候選評估）
