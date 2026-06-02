---
name: compile-taste-wop
description: >
  整合所有品味 domain 標準檔案，掃描跨 domain 的有效 edge，
  產出品味 lens，使 proxy-wop 能在執行前以 [domain_A × domain_B] 標記路由到相關 domain。
  跨 domain 都成立的結構性標準同時作為 WOP 候選掃描對象。
  觸發時機：需要整合品味 domain 標準、執行跨 domain 掃描、產出或更新路由透鏡供 proxy-wop 使用。
---

# compile-taste-wop

## Intent

從 `.claude/taste-standards/` 讀入所有品味 domain 標準文件，利用 manifest hash 記錄識別自上次執行後有變動的 domain pair，對需要重掃的 pair 進行跨域判斷結構分析，對每個 valid_edge 命題生成失效描述並向 user 確認，產出包含兩部分的路由透鏡（domain 路由表 + 跨域命題總表），執行三維度覆蓋比對後覆蓋現有 lens，更新 manifest，並掃描是否有命題應升格為 WOP principles。

---

## Oracle Decl

```
品味標準的語義理解
  → agent 閱讀每個 domain 文件後對標準的詮釋可能偏離 user 原始意圖
  → 在每個 valid_edge 命題確認時顯式展示命題依據，user 驗收
  → null_edge 判斷的充分性（「確實找不到共同判斷結構」）亦需 user 確認

跨域命題的概念化邊界
  → 兩個 domain 的標準是否構成「需要兩端同時成立的跨域判斷場景」是視角依賴的判斷
  → agent 只能提出候選，最終命題成立性需 user 確認
  → 失效描述的「是否值得防禦」判斷完全在 user，agent 無法代為確認

WOP 候選升格邊界
  → 哪些命題可一般化為與品味 domain 無關的結構性標準，取決於 user 對 WOP 系統的設計意圖
  → agent 提出候選理由，升格決定需 user 確認

三維度比對的「明確優於」判斷
  → 路由覆蓋、命題深度、命題數量三個維度的品質判斷，部分涉及 user 對什麼算「更好」的定義
  → agent 執行結構性比對，「足夠好可覆蓋」的最終確認屬 user oracle
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

compile-taste-wop 有 6 個執行階段，各階段有明確的狀態輸入/輸出依賴：
- hash 比對結果決定重掃佇列（C0 → C1）
- 失效描述生成在命題確認前完成（C2 內部序列）
- 命題清單確定後才執行路由透鏡設計（C2 → C3）
- 三維度比對完成後才覆蓋現有 lens（C3 → C4）
- manifest 更新在 lens 覆蓋後執行（C4 → C5）
- WOP 候選掃描以確定的命題清單為輸入（C2 → C5）

屬 Sequential Chain（SC）。

---

### Commit 0：Domain 讀入與增量識別

**intent**：所有 `.claude/taste-standards/` 下的 domain .md 文件已被讀入，manifest 的存在性與內容已確認，並已識別出哪些 domain pair 因 hash 變動（或 manifest 不存在）需要重新掃描——不存在任何依賴隱性 context 的增量判斷。

**edges**：
- 掃描路徑：遍歷 `.claude/taste-standards/` 目錄下所有 .md 文件（排除 lens.md 本身）；不遞歸進入非 domain 子目錄（如 proxy-wop/ 是 taste-standards 的附屬文件，非品味 domain）
- hash 計算：對每個 domain 文件執行 `sha256sum`，取前 16 碼作為識別 hash
- manifest 讀取邏輯：
  - manifest 存在（`.claude/taste-standards/.lens-manifest.json`）→ 對每個 domain pair 比對當前 hash 與 manifest 記錄 hash；任一 hash 變動 → 該 pair 進入重掃佇列；兩端 hash 均未變動 → 沿用 manifest 中的掃描結論（不得靜默降格已確認命題，F7）
  - manifest 不存在 → 所有 pair 進入重掃佇列（全量掃描）
- pair 枚舉：對 N 個 domain 生成 N*(N-1)/2 個唯一 pair；pair 為無序對（A×B 與 B×A 視為同一 pair）
- 不載入 lens.md 作為 domain 文件（lens.md 是本 skill 的輸出目標，非輸入 domain）
- 輸出佇列呈現給 user：「以下 [N] 個 pair 將重新掃描：[清單]；以下 [M] 個 pair 沿用既有結論：[清單]」
- user 確認佇列後才進入 Commit 1

**oracle**：
- 某個 .md 文件是否屬於「品味 domain 標準文件」（如 proxy-wop/ 下的文件是拓樸規則而非品味 domain）——agent 按目錄結構判斷，分類邊界需 user 確認
- manifest 中的 hash 是否已正確反映 domain 文件的實際狀態（hash collision 屬理論風險，不計入 oracle）

**validation**：
- 正向：所有 domain 文件已讀入（文件清單已產出）；所有 pair 已枚舉；每個 domain 的 hash 已計算；重掃佇列已識別；user 已確認佇列正確
- 反向：若有 domain 文件未被讀取、pair 枚舉不完整（N*(N-1)/2 個）、重掃判斷依賴隱性 context 而非顯式 hash 比對、或 user 未確認佇列，則此 commit 未通過

**completeness-termination**：所有 domain 文件是否已讀入、所有 pair 是否已枚舉完畢、重掃佇列是否已顯式識別且 user 確認？（宣告依賴型：以 manifest 機制作為閉合依據）

**output-compression**：`domains:[清單+hash] pairs_total:[N] pairs_rescan:[M] pairs_carry:[K] manifest_exists:[true|false] user_confirmed:true`

**context-requirements**：N/A（chain 起點；輸入為 `.claude/taste-standards/` 目錄）

---

### Commit 1：跨域掃描（valid_edge 判斷）

**intent**：重掃佇列中每個 domain pair 均已完成跨域判斷結構分析，每個 pair 有明確的 edge 類型結論（valid_edge 或 null_edge）及理由——null_edge 有充分的「無共同判斷結構」理由，valid_edge 有命題候選草稿——且無任何 pair 在無結構性交叉根據的情況下被強行產出命題（F1）。

**edges**：
- 每個需重掃的 pair 逐一執行跨域判斷結構分析：
  問：「兩個 domain 的標準中，是否存在需要兩端同時成立才能完成判斷的場景？」
  - 「相鄰不等於交叉」：兩個 domain 都涉及相同主題（如「可追溯性」）但各自服務不同對象、或機制不重疊，不構成跨域命題（此為 F1 保護點）
  - null_edge 條件：(a) 操作對象結構性不同；(b) 服務對象不同（一個服務 agent，一個服務讀者）；(c) 標準直接衝突（無法同時成立）；(d) 一方是另一方的子集（父子關係）
  - valid_edge 條件：存在一個判斷場景，在該場景中單獨應用任一 domain 標準均不足，必須兩端同時成立才能完成判斷
- null_edge 判斷不需失效描述，直接記錄理由後請 user 確認
- valid_edge 初步候選：記錄命題草稿（「在 [判斷場景] 中，[domain_A 的何種標準] 與 [domain_B 的何種標準] 同時成立，得出 [跨域結論]」）；命題確認在 Commit 2 執行
- 沿用的 pair（hash 未變動）不執行重掃，直接從 manifest 讀入結論；hash 未變動時不得靜默降格或修改已確認命題措辭（F7）
- user 確認每個 null_edge 判斷的充分性（「確實無跨域共同判斷結構？」）

**oracle**：
- 兩個 domain 是否真的存在共同判斷結構，agent 可能因表面語言相似而誤判為 valid_edge（或因操作差異而誤判為 null_edge）
- null_edge 理由的充分性最終判斷在 user

**validation**：
- 正向：重掃佇列中每個 pair 均有 edge 類型結論（valid_edge/null_edge）+ 理由；null_edge 均有 user 確認充分性；valid_edge 均有命題草稿；無任何在無交叉根據下強行產出的命題
- 反向：若任一 pair 結論缺失、null_edge 無理由、valid_edge 無判斷場景描述、或有「相鄰即視為交叉」的命題，則此 commit 未通過

**completeness-termination**：重掃佇列中每個 pair 是否均有 edge 類型結論，null_edge 是否均有 user 確認的充分理由？（宣告依賴型：以重掃佇列為閉合邊界）

**output-compression**：`rescan_results:[pair→edge_type+理由清單] valid_edges:[N] null_edges:[M] carry_forward:[K]`

**context-requirements**：Commit 0 output-compression（domains、pairs_rescan、pairs_carry）

---

### Commit 2：命題確認（valid_edge 失效描述與雙向驗收）

**intent**：每條 valid_edge 命題候選均已通過雙向驗收——正向（命題成立，跨域任務判斷被正確接受）與反向（命題不存在時，proxy-wop 在跨域判斷中的具體失效樣貌已向 user 確認屬值得防禦的判斷缺口）——且無任何命題在未完成失效描述的情況下進入確認流程（F2）。

**edges**：
- 若 Commit 1 產出的 valid_edges 數量為 0（全 null_edge），跳過此 commit 的雙向驗收，直接記錄「無 valid_edge 命題，跳過命題確認」並進入 Commit 3
- 對每個 valid_edge 命題候選，按序執行以下步驟（步驟不得亂序）：
  Step 1（失效描述生成，F2 保護）：
    「若此命題不存在，proxy-wop 在 [具體跨域任務場景] 中的具體失效樣貌是：[描述]」
    失效描述必須指出具體任務類型、proxy-wop 會做出的錯誤行為（而非泛指「無法正確判斷」）
    agent 無法生成具體可感知的失效樣貌（只能產出「proxy-wop 無法正確判斷」等泛指描述）→ 退回 null_edge，不得強行保留命題候選
  Step 2（命題確認）：
    向 user 呈現：候選命題措辭 + 失效描述
    問：「此命題的失效描述是否代表一個你認為值得防禦的判斷缺口？」
    是 → 命題確認，進入 lens 草稿
    否 → 降格為 null_edge，記錄理由（哪個方向的失效不值得防禦）
  Step 3（正向確認）：
    「此命題成立後，跨域任務中的以下判斷場景可被正確接受：[正向案例]——確認嗎？」
    正向案例必須展示「若只應用單一 domain 標準，判斷會有何偏差；加入另一 domain 標準後，偏差被糾正」的結構
- 命題措辭必須為「在 [判斷場景] 中，只有 [domain_A 標準的某條件] 與 [domain_B 標準的某條件] 同時成立，[跨域判斷結論] 才成立」的形式（跨越結構）；「若在 domain_A 情況下，則...」形式屬例外條款，視為尋找更一般性抽象的信號，不直接寫入（F5 保護）
- 命題以 `[domain_A × domain_B]` 標注

**oracle**：
- 失效描述是否真正描述了 proxy-wop 的具體失效行為（agent 只能合成候選，user 判斷是否屬於值得防禦的缺口）
- 正向案例的「判斷偏差被糾正」是否符合 user 對跨域場景的實際理解

**validation**：
- 正向：每條 valid_edge 命題均有失效描述（具體任務場景 + 具體錯誤行為）→ user 確認失效值得防禦 → 正向案例已確認；命題措辭為跨越結構而非例外條款
- 反向：若任一命題在未生成失效描述的情況下進入確認流程（F2）、正向案例缺失、或命題為例外條款形式，則此 commit 未通過

**completeness-termination**：所有 valid_edge 命題候選是否均完成失效描述 → user 確認 → 正向案例確認的完整循環？（宣告依賴型）

**output-compression**：`confirmed_propositions:[命題清單+domain標注] rejected:[N] valid_edge_count:[M]`

**context-requirements**：Commit 1 output-compression（valid_edges 清單、null_edges 清單）

---

### Commit 3：路由透鏡設計與三維度覆蓋比對

**intent**：lens.md 草稿已具備兩個完整的結構區塊（Domain 路由表 + Cross-Proposition 總表），且已完成與現有 lens.md 的三維度覆蓋比對（路由覆蓋、命題深度、命題數量維持），新版本在比對中不劣於舊版本——不存在未完成三維度比對即覆蓋的情況（F3），且三維度比對不以「命題數量更多」作為唯一或主要優劣依據（F4）。

**edges**：
- **路由表設計**（Domain 路由表區塊）：
  對每個 domain，設計「任務特徵 → 載入哪些 domain 標準文件」的路由規則，格式為 Markdown 表格；
  路由規則必須以任務性質（而非輸出形式）作為路由依據（app×har 保護）；
  每個 domain 的路由表必須包含：(a) 何種任務特徵觸發此 domain、(b) 需載入的具體文件路徑
- **Cross-Proposition 總表設計**（F6 保護）：
  若有 valid_edge 命題 → 以 `[domain_A × domain_B]` 標注，按命題全文列入；
  命題在表中的形式必須是「在 [判斷場景] 中，兩端標準同時成立的跨域結論」（透鏡，改變執行前的認知路由框架），而非「遇到 X 時套用 domain_A 加 domain_B」（查找表，後期條件篩選）；
  若全為 null_edge → 以顯式聲明替代（「本次 compile 所有 domain pair 均為 null edge，無跨 domain 命題」）+ null_edge 摘要表（pair | 理由）
- **三維度比對**（F3、F4 保護，覆蓋操作前必須完成）：
  現有 lens.md 存在時，執行三維度雙向對照：
  - 維度 1（路由覆蓋）：新版路由表是否覆蓋了舊版所有 domain？新版是否增加了舊版沒有的 domain？
  - 維度 2（命題深度）：新版各條命題的失效防禦力是否不低於舊版對應命題？（此維度不以數量判斷——F4 保護：命題數量更多不代表更好）
  - 維度 3（命題數量維持）：若新版命題少於舊版，必須附每條減少命題的降格理由（hash 變動重掃結論 / user 主動確認降格），不得靜默減少
  比對結論向 user 呈現：「維度 1：[結果]；維度 2：[結果]；維度 3：[結果]。建議[覆蓋/不覆蓋]，確認嗎？」
  現有 lens.md 不存在時（首次執行）→ 跳過比對，直接產出 lens 草稿
- user 確認覆蓋決定後，lens 草稿才進入 Commit 4 輸出

**oracle**：
- 路由規則的「任務特徵」是否足夠讓 proxy-wop 在執行前識別相關 domain（user 理解 proxy-wop 的使用場景，agent 可能低估）
- 三維度比對中「命題深度不劣於舊版」的判斷最終在 user

**validation**：
- 正向：lens.md 草稿具備兩個結構區塊（Domain 路由表 + Cross-Proposition 總表）；路由表以任務性質為依據；命題為透鏡形式（非查找表）；三維度比對已完成且 user 確認覆蓋決定
- 反向：若 lens.md 草稿缺少任一結構區塊（F3 的形狀失效）、三維度比對未完成即準備覆蓋（F3）、比對只看數量（F4）、或命題為後期條件篩選查找表形式（F6），則此 commit 未通過

**completeness-termination**：lens.md 草稿是否具備兩個完整結構區塊、三維度比對是否已完成且 user 確認覆蓋決定？（宣告依賴型）

**output-compression**：`lens_draft:ready ratchet_dims:[路由覆蓋:結果 命題深度:結果 命題數量:結果] user_approved:true`

**context-requirements**：Commit 2 output-compression（confirmed_propositions、valid_edge_count）；Commit 0 output-compression（domains 清單，用以設計路由表）；現有 `lens.md` 全文（用於三維度比對）

---

### Commit 4：Lens 輸出與 Manifest 更新

**intent**：lens.md 已以 Commit 3 確認的草稿覆蓋（或首次寫入），manifest 已以最新 hash 和掃描結論更新——lens 和 manifest 的狀態一致，不存在一個已更新而另一個仍為舊狀態的不一致窗口。

**edges**：
- 執行順序固定（不可互換）：先輸出 lens.md，再更新 manifest；若 lens 輸出失敗，manifest 不更新
- **lens.md 輸出**：
  以 Commit 3 確認草稿覆蓋 `.claude/taste-standards/lens.md`；
  檔案頂部加入產出時間戳：「產出時間：[日期]」（新版）或「增量更新：[日期]（[變動摘要]）」（增量更新）
- **manifest 更新**（`.claude/taste-standards/.lens-manifest.json`）：
  對每個 domain 文件，記錄最新 sha256 hash（前 16 碼）；
  對每個 pair，記錄：(a) edge 類型（valid_edge / null_edge）、(b) 掃描結論摘要、(c) 本次掃描所用的兩端 hash；
  沿用結論的 pair（hash 未變動）更新時間戳記，保留既有 edge 類型與結論，不重寫命題措辭（F7 保護）；
  manifest 結構：`{ "compiled_at": "[時間]", "domains": { "[domain_key]": { "hash": "[16位]", "path": "[相對路徑]" } }, "edges": { "[pair_key]": { "type": "[valid_edge|null_edge]", "note": "[結論摘要]", "hashes": ["[hash_A]", "[hash_B]"] } } }`
- 輸出完成後向 user 確認：「lens.md 和 manifest 已更新，確認嗎？」

**oracle**：
- manifest 格式是否正確（agent 可自行驗證結構，JSON 有效性屬 tool oracle）
- lens.md 的可讀性與格式是否符合 proxy-wop 的使用預期（user oracle）

**validation**：
- 正向：lens.md 已輸出（以草稿覆蓋）；manifest 已更新（所有 domain hash 最新；所有 pair 有結論記錄）；lens 和 manifest 狀態一致；user 確認
- 反向：若 lens.md 未輸出而 manifest 已更新（狀態不一致）、manifest 中有 pair 無結論記錄、或 hash 未更新，則此 commit 未通過

**completeness-termination**：lens.md 和 manifest 是否均已輸出且狀態一致，且 user 已確認？（宣告依賴型）

**output-compression**：`lens_written:true manifest_updated:true domains_recorded:[N] pairs_recorded:[M] consistent:true`

**context-requirements**：Commit 3 output-compression（lens_draft:ready、user_approved）；Commit 0 output-compression（domains 與 hash）；Commit 1 output-compression（所有 pair 的 edge 結論）

---

### Commit 5：WOP 候選掃描與升格確認

**intent**：所有 valid_edge 命題均已評估是否可一般化為與品味 domain 無關的結構性標準；有候選的已向 user 確認升格意願；確認升格的已呼叫 wop-modifier；全為 null_edge 時此掃描已顯式執行並記錄「無 WOP 候選」結論。

**edges**：
- WOP 候選識別標準：命題中的跨域判斷結構，移除品味 domain 的具體語義後，是否仍對任意兩個具有相似結構關係的 domain 成立？（即：判斷結構在抽象層面是否普遍）
- 例外條款識別：若某條命題的一般化版本需要加入「除非 domain A 的特殊情況...」，視為一般化不成立，不升格（F5 保護）
- 對每個 valid_edge 命題（若有），執行升格判斷：
  Step 1：「移除品味 domain 語義後，此命題是否仍成立？一般化版本措辭：[草稿]」
  Step 2：向 user 確認：「此命題候選可一般化為 WOP principle：[一般化措辭]。需要升格嗎？」
  是 → 呼叫 wop-modifier（傳入一般化措辭草稿，wop-modifier 仍須回 user 確認具體措辭）
  否 → 保留為 taste-local 跨域命題
- 全為 null_edge 時 → 執行一輪「是否有 null_edge 理由本身可一般化為 WOP principle」的掃描，向 user 確認後記錄結論
- 呼叫 wop-modifier 後，等待 wop-modifier 完成後才宣告此 commit 完成

**oracle**：
- 一般化版本措辭是否正確提煉了命題的結構性本質（agent 提出草稿，user 確認提煉方向）
- 升格後是否需要呼叫 compile-wop 更新 WOP lens（wop-modifier 內部處理，不屬本 skill 管轄）

**validation**：
- 正向：所有 valid_edge 命題均有 WOP 候選評估結論（升格或保留）；確認升格的已呼叫 wop-modifier 完成；全為 null_edge 時有「無 WOP 候選」的顯式記錄；user 確認所有候選評估
- 反向：若有 valid_edge 命題未評估 WOP 候選性、升格決定未呼叫 wop-modifier、或以例外條款替代一般化（F5），則此 commit 未通過

**completeness-termination**：所有 valid_edge 命題是否均有 WOP 候選評估結論，確認升格的是否已完成 wop-modifier 呼叫？（宣告依賴型）

**output-compression**：N/A（chain 終點；最終產物為 lens.md + manifest + 可能的 wop-modifier 呼叫記錄）

**context-requirements**：Commit 2 output-compression（confirmed_propositions，用以識別哪些命題需評估）；Commit 4 output-compression（lens_written、manifest_updated，確認產物已持久化）

---

## Edges

```
讀入前置義務
  → lens/SKILL.md（WOP lens）必須在 skill 執行前已讀入（由 proxy-wop 或呼叫方保證）
  → 執行前讀入 .claude/taste-standards/lens.md 作為三維度比對的基準（現有版本）
  → lens.md 是本 skill 的輸出目標，不得作為品味 domain 輸入文件讀入分析

建造序列約束
  → Commit 0（domain 讀入與增量識別）完成後，才可進入 Commit 1
  → Commit 1（跨域掃描結論）完成後，才可進入 Commit 2
  → Commit 2（命題確認）完成後，才可進入 Commit 3
  → Commit 3（透鏡設計與三維度比對，user 確認覆蓋決定）完成後，才可進入 Commit 4
  → Commit 4（lens + manifest 輸出）完成後，才可進入 Commit 5
  → 各 commit 序列不得亂序或跳過

失效模式保護（F1-F7，任一出現即視為執行失敗）
  F1：對無結構性交叉的 domain pair 強行產出命題
    → null_edge 判斷前必須明確確認「是否存在需要兩端同時成立的判斷場景」（Commit 1）
    → 「相鄰不等於交叉」：兩 domain 涉及相似主題不等於有跨域命題
  F2：跳過失效描述直接讓 user 確認命題
    → Commit 2 的步驟序列固定：失效描述生成 → user 確認失效值得防禦 → 正向案例確認
    → 三個步驟缺任一，命題不得寫入 lens
  F3：未完成三維度比對即覆蓋現有 lens
    → 現有 lens.md 存在時，Commit 3 必須完整執行三維度雙向對照後才輸出 lens 草稿
    → 比對結果向 user 呈現並獲確認後才進入 Commit 4
  F4：以「命題數量更多」作為唯一優劣依據
    → 三維度比對的維度 2（命題深度）為必要比對維度，不得以數量替代深度評估
    → 新版命題少於舊版時，每條減少必須附降格理由（非自動視為劣化）
  F5：用例外條款代替尋找更一般性跨域抽象
    → 命題草稿中出現「除非 domain A 情況...」形式時，視為需要尋找更一般性抽象的信號
    → Commit 2 不接受例外條款形式的命題；WOP 候選掃描（Commit 5）亦同
  F6：命題被用作後期條件篩選而非執行前認知路由
    → Cross-Proposition 總表中的命題必須為透鏡形式（改變執行前框架），非「遇到 X 則加載」的查找表形式
    → Commit 3 路由透鏡設計時顯式確認命題語言形式
  F7：hash 未變動時靜默降格或修改已確認命題
    → Commit 0 沿用佇列中的 pair，manifest 讀入的命題措辭不得被修改
    → Commit 4 manifest 更新時，沿用結論的 pair 保留既有措辭，只更新時間戳
  F8：無法生成具體失效樣貌時仍強行保留命題候選
    → Commit 2 Step 1：若只能產出泛指描述（「無法正確判斷」），命題候選退回 null_edge
    → 具體可感知的失效樣貌是命題進入確認流程的前置條件，不可繞過

持久化輸出 ratchet 約束
  → lens.md 是持久化輸出，覆蓋前必須完成三維度比對（見 F3）
  → 三個比對維度已在 Commit 3 edges 中顯式列出（路由覆蓋、命題深度、命題數量維持）
  → 「明確優於」判斷需 user 確認，不得由 agent 自行宣告通過

外部工具依賴
  → sha256sum：Commit 0 hash 計算所用；若環境無 sha256sum，改用等效 hash 工具並在 oracle_decl 標記
  → wop-modifier：Commit 5 WOP 候選升格時呼叫；呼叫後等待完成再繼續
  → proxy-wop：lens.md 的下游消費者；路由表設計（Commit 3）必須以 proxy-wop 執行前的 domain 識別需求為設計目標

增量執行保護
  → hash 比對依賴 manifest 中記錄的 hash，不依賴 agent 記憶或 context 殘留
  → manifest 不存在時，全量掃描（不依賴「上次已知結論」）
  → 增量執行時，未變動 pair 的結論來自 manifest 讀取，不來自 agent 推斷
```
