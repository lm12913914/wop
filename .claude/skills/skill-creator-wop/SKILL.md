---
name: skill-creator-wop
description: >
  從 user 意圖出發，強制完成 domain 探索後，引導建立 WOP 合規的 skill。
  核心能力：domain 探索（exhaust-wop / think-wop）、不變量對象識別、
  方法型語言攔截、commits 雙測試驗證、6 層層次枚舉、principles 效果驗證。
  Mode B：更新現有 skill，審計三欄位（Oracle Decl / Edges / Commits）並燒入新 lens 效果。
  觸發方式：建立新 skill（Mode A）、或更新現有 skill（Mode B）時主動呼叫。
---

# skill-creator-wop

## Intent

將 user 意圖轉化為一份 WOP 合規的 skill——
從強制的 domain 探索開始，確認 skill 所在 domain 的結構在建造前已被耗盡，
再沿 6 層層次優先序系統確認每個層次的失效風險，
為每個確認的類型寫出通過雙測試的 commit，
產出四欄位齊全的 skill 文件，
完成 principles 效果驗證、隱含 principles 偵測。

完整性終止條件：
> 產出的 skill 讓 user 看完後能認出自己的原始意圖，
> 每條 commit 對應 user 確認的結構類型與不變量對象，
> 不包含任何 user 沒確認過的設計規格，
> 建造中路由到的每條 lens edge 效果可在 skill 內容中辨識？

否 → 回到對應階段補完
是 → 輸出最終版

---

## Oracle Decl

```
Domain 探索的終止判斷
  → 「這個 domain 還有高價值方向未被探索嗎？」
  → exhaust-wop / think-wop 可自行判斷探索終止（tool oracle）
  → 「這個探索結果是否充分到足以設計 commits？」→ user oracle，必須確認

結構類型識別
  → 從探索結果可推斷候選（tool oracle）
  → 哪個類型最貼近 user 意圖，必須回 user 確認（user oracle）
  → 不得在未經 user 確認不變量類型的情況下進入 commit 措辭定義

不變量的具體內容
  → 只有 user 知道哪些屬性必須在輸出中存活
  → 必須向 user 逐類型確認，不可單方面決定

每條 commit 是否正確捕捉 user 意圖
  → user oracle：每條翻譯後的 commit 必須回 user 確認
  → 確認義務不受 agent 對分類的確信程度影響：代價真實（設計決策不可逆），收益為零

Framing：commits 在什麼執行路徑範疇下宣告路徑獨立
  → user oracle：framing 範疇邊界只有 user 能最終確認
  → 必須在 commit 定義前完成；未確認 framing，路徑獨立性測試無對象可問

某段描述屬於 output property 還是 execution path
  → agent 可識別候選（tool oracle），user 最終確認（user oracle）
  → 未確認不得單方面移除任何 user 提供的規格

產出 skill 的 edge 保護的標準是否已在 WOP principles 中成立
  → agent 可掃描判斷（tool oracle）
  → 是否值得升格為 principles → user oracle，必須確認

每條 commit 保護的是否為正確的輸出屬性
  → 可觀察性測試（「僅憑輸出觀察能驗收嗎？」）：agent 執行（tool oracle）
  → 保護的屬性是否正確捕捉意圖（「這個屬性是對的嗎？」）：只有 user 能驗收（user oracle）
  → 兩端 oracle 不對稱，不得合一：agent 完成可觀察性測試後必須分離升格 user 確認

路徑獨立性測試中「有效執行路徑」的界定
  → 「路徑 A 與路徑 B 在此屬性上輸出是否一致」：agent 可執行（tool oracle）
  → 「路徑 A 與路徑 B 是否代表真正有效且足夠不同的執行路徑」：只有 user 能確認（user oracle）
  → framing 階段的路徑範疇確認是此 oracle 確認的前置義務，不可省略

Oracle_decl 欄位的邊界
  → agent 無法確認自身感知盲區的完整範圍（user oracle）
  → 在完成 commit 定義後，向 user 確認 oracle 邊界

commit 七元素中 oracle / validation / completeness-termination 元素的內容有效性
  → oracle 槽位存在不等於正確識別了 user oracle 缺口（user oracle）（cs×ora）
  → validation 元素結構評估（能否雙向驗收？）：agent 可觀察（tool oracle）
    「此驗收機制是否捕捉 user 意圖中的失敗形態？」→ user oracle
  → completeness-termination 是否為迭代退出條件：agent 可觀察識別（tool oracle）
    「此退出條件是否對應 user 真正定義的完成狀態？」→ user oracle

rework evaluate 步驟中的缺口性質識別（rew×ora）
  → 此缺口屬於結構性 gap 還是意圖語義 gap：agent 可初步分類（tool oracle）
  → 「此 gap 是否指向 user 意圖本身需要修訂，而非結構性修補？」→ user oracle，必須升格確認
  → 意圖語義 gap 不得以 tool oracle 流程單方面解決
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

skill-creator-wop（Mode A）有 8 個執行階段，各階段有明確的狀態輸入/輸出依賴——domain 探索結果前置鎖定、framing 前置於 commit 定義、結構類型識別前置於 commit 草稿，屬 Sequential Chain。Mode B（審計現有 skill）使用獨立的 Commit B0-B3 chain，見下方 Mode B 段落。

---

### Commit 0：Domain 探索

**intent**：目標 skill 所在 domain 的目錄結構已被耗盡讀取，並存在顯式的探索終止確認——無論 agent 對 domain 的既有知識程度，此屬性必須從實際讀取目錄取得，不因「已知」而豁免。

**edges**：
- 探索範圍：讀取 `/.claude/skills/` 下目標 domain 名稱的整個目錄樹，不可只讀單一文件
- 探索終止判斷為 tool oracle（讀完目錄樹）；探索充分性確認為 user oracle（需在此 commit 完成前顯式確認）
- Mode A / Mode B 均執行此 commit；Mode B 不因已有現有 skill 而跳過
- 探索輸出必須以結構化方式呈現（文件清單 + 每個文件的功能標記），不接受「已知」的替代

**oracle**：
- 目標 domain 是否存在相關但尚未建立的隱含子目錄（agent 讀到的是現有結構，不是 user 的完整意圖）
- 目標 domain 的 principles 覆蓋範圍是否已窮盡（agent 讀完目錄後的充分性判斷仍在 user）

**validation**：
- 正向：目錄樹已完整讀取，產出文件清單含每個文件的角色標記；user 已明確確認探索充分性
- 反向：若產出只有文件路徑清單無功能標記，或 user 未明確確認充分性，則此 commit 未通過

**completeness-termination**：目錄樹是否已完整讀取且 user 確認探索充分？

**output-compression**：`domain:[名稱] files:[清單附功能標記] principles_coverage:[已覆蓋原則域] exploration_confirmed:true`

**context-requirements**：N/A（chain 起點；輸入為 user 提供的目標 domain 名稱或現有 skill 路徑）

---

### Commit 1：意圖萃取與 Framing 確認

**intent**：skill 的 framing 已確認——操作範疇邊界、完整性終止條件、以及 Mode（A 或 B）均已獲得 user 明確確認，且不包含任何 user 未確認的邊界宣告。

**edges**：
- Framing 必須在任何 commit 定義前完成，此確認不得與 Commit 2 合併
- Mode A：從 user 原始描述萃取意圖，agent 生成 framing 草稿並請 user 確認
- Mode B：讀入現有 skill 文件，生成「現有 framing vs. 提議修改」差異圖，請 user 確認修改範疇
- 操作範圍限制：若目標 skill 目錄名稱以 `-principles` 結尾，在此 commit 立即停止並告知 user 應改用 wop-modifier
- Framing 範疇邊界為 user oracle，不得由 agent 單方面宣告

**oracle**：
- user 實際意圖與 agent 萃取出的 framing 之間的落差（agent 從描述推測，最終判斷在 user）
- Mode B：現有 skill 的哪些設計是 user 有意保留的（agent 讀文件，但不知 user 的原始設計意圖）

**validation**：
- 正向：user 已對 framing（含操作範疇邊界 + 完整性終止條件 + Mode 確認）明確表示確認
- 反向：若 framing 僅由 agent 宣告未經 user 確認，或 Mode B 未讀入現有文件，則此 commit 未通過

**completeness-termination**：Framing 範疇邊界與完整性終止條件是否已獲 user 明確確認？

**output-compression**：`mode:A|B framing:[操作範疇一句話] termination:[終止條件問題形式] confirmed:true [Mode B: existing_skill:[intent+commit數]]`

**context-requirements**：Commit 0 output-compression（domain 目錄結構 + 文件功能標記）

---

### Commit 2：6 層結構類型識別

**intent**：針對目標 skill 的每一層失效風險，按 6 層層次優先序由上至下完成顯式識別結論——每層或有對應的結構類型保護需求，或有顯式記錄「不適用」及理由；無任何層被隱式跳過。

**edges**：
- 6 層識別必須按優先序由上至下進行，不得亂序或跳層
- 每層必須有顯式結論（適用 / 不適用 + 理由），沉默不等於不適用
- 候選結構類型推斷為 tool oracle，哪個最貼近意圖為 user oracle——每層識別結果需 user 確認
- Mode B：與現有 skill 的 commit 結構進行差異比對，識別哪些層的保護在現有版本中缺失或錯誤

**oracle**：
- 哪個結構類型最貼近 user 在該層的實際意圖（agent 只能推薦候選，最終判斷在 user）
- 某層看似「不適用」但實際上有 user 未說明的隱含失效風險（agent 的感知盲區）

**validation**：
- 正向：6 層均有顯式結論（含「不適用」層的理由記錄）；每層 user 已確認
- 反向：若任意層的結論為隱式（靠 agent 自行判斷而無 user 確認），或某層結論缺失，則此 commit 未通過

**completeness-termination**：6 層是否均有 user 確認的顯式結論（包含「不適用」層的理由）？

**output-compression**：`L1:[類型|N/A:理由] L2:[..] L3:[..] L4:[..] L5:[..] L6:[..] to_write:[需寫出 commit 的層清單]`

**context-requirements**：Commit 1 output-compression（framing 邊界 + Mode + 完整性終止條件）

---

### Commit 3：Commit 草稿與雙測試通過

**intent**：針對 Commit 2 確認的每個結構類型，所有對應的 commit 草稿均已通過雙測試（可觀察性測試 + 路徑獨立性測試），且每條 commit 的七元素結構齊備；不包含任何 user 未確認的設計規格。

**edges**：
- 每條 commit 必須分別通過兩個獨立測試，缺任一不合法——批量通過不合法
- 執行路徑型 commit 攔截：形如「先 X 再 Y」的草稿識別為執行路徑型，轉換為輸出屬性宣告後重新通過雙測試
- commit 例外條款修復優先序：先嘗試抽象修復（尋找更一般性 property），才退為形式修復（移入 edges）
- 每條 commit 的七元素必須齊備，齊備是必要條件但不充分——各元素內容有效性仍需 user oracle 確認
- 每條 commit 的不變量具體內容只有 user 知道，agent 生成草稿後必須逐條確認
- Mode B：現有 skill 的 commit 須一併通過雙測試；未通過者視為待修缺口，列入輸出

**oracle**：
- 每條 commit 是否正確捕捉 user 意圖（agent 確信程度不影響確認義務）
- 路徑獨立性測試中有效路徑的界定：agent 測試為 tool oracle，路徑是否夠代表性為 user oracle
- 描述屬於 output property 還是 execution path：agent 識別候選，user 最終確認

**validation**：
- 正向：每條 commit 均有可觀察性測試結果 + 路徑獨立性測試（路徑代表性 user 確認）+ user 對意圖捕捉的確認
- 反向：若任一 commit 只有 agent 自行確認、僅通過一個測試、或七元素不齊備，則此 commit 未通過

**completeness-termination**：所有結構類型對應的 commit 是否均已通過雙測試且 user 確認意圖捕捉正確？

**output-compression**：`passed:[commit 名稱清單] summaries:[每條 commit 的 intent 一句話] pending_fixes:[待修缺口清單（Mode B 才有）]`

**context-requirements**：Commit 2 output-compression（layer_results + to_write）；Commit 1 output-compression（framing 邊界，用以判斷 commit 是否越界）

---

### Commit 4：Context 乾淨確認（Sequential Chain skill 專用）

**intent**：所有 Sequential Chain commits 的狀態傳遞路徑已完全顯式化——每個 commit 的 output-compression 均為壓縮格式（~100 chars），每個 commit 的 context-requirements 均顯式指向前序 commit 的 output-compression，不存在任何依賴隱性 context 殘留的 commit。Output Property skill 標記此 commit 為 N/A 跳過。

**edges**：
- 僅在 Phase 1 確認為 Sequential Chain 設計時執行；Output Property skill 標記此 commit 為 N/A 並跳過
- 驗收範圍：Commits 0-3 的所有 output-compression 和 context-requirements 槽位
- output-compression 不合法形式：「前序所有輸出的摘要」「完整執行歷史」等全量描述（違反 rew×arc Invariant B）
- context-requirements 不合法形式：「當前 context 應包含 X」而未顯式引用前序 output-compression
- 發現不合法 → 必須回到對應 commit 重新設計，再重新執行此 commit 驗收
- 逐 commit 逐一驗收，不得批量宣告通過

**oracle**：
- 某個 output-compression 的壓縮是否「足夠」讓下游在全新 context 中還原所需狀態：agent 初步判斷（tool oracle），充分性最終確認屬 user oracle

**validation**：
- 正向：所有 Sequential Chain commits 的 output-compression 均為壓縮格式（~100 chars）；所有 context-requirements 均顯式引用前序 commit 的 output-compression，無隱性依賴
- 反向：若任意 commit 的 output-compression 為完整歷史敘述，或任意 context-requirements 以「context 中應有」取代顯式引用，則此 commit 未通過

**completeness-termination**：Commits 0-3 的所有 output-compression 是否均為壓縮格式，且所有 context-requirements 是否均顯式指向前序 output-compression？

**output-compression**：`context_clean:[verified|gaps:[違規 commit 清單]] commits_verified:[數量] confirmed:true`

**context-requirements**：Commit 3 output-compression（passed：確認哪些 commits 已完成定義，其 output-compression 需進入驗收範圍）

---

### Commit 5：四欄位組裝與 Lens 效果可辨識性驗證

**intent**：skill 文件具備四個完整欄位（intent、oracle_decl、commits、edges），且路由到的每條 lens edge 效果在 commits / edges / oracle_decl 中均可辨識——不存在 lens 路由過但無任何對應保護的空洞。

**edges**：
- 四欄位缺任一，此 commit 未通過——不接受「先輸出部分再補完」
- Commits 欄位起首必須以固定格式顯式宣告主類型
- Lens 效果可辨識性驗證：agent 掃描已路由的 lens edges，逐條確認在 skill 文件中是否有對應保護；掃描為 tool oracle，是否已成立為 user oracle
- 所有 commits 之間必須為 AND 語義，不接受 OR 或優先序語義
- Mode B：整合現有通過的 commits 與新補完的 commits，形成統一文件

**oracle**：
- Lens edge 是否已在 WOP principles 中成立：agent 掃描為 tool oracle，升格判斷為 user oracle
- 四欄位組合後是否有隱含的設計缺口（整體感知盲區，不歸屬於任何單一 commit）

**validation**：
- 正向：四欄位齊全；Commits 欄位起首有主類型宣告；每條已路由 lens edge 均在文件中可辨識；user 確認 lens 效果可辨識性
- 反向：若任一欄位缺失、主類型未宣告、或有任一 lens edge 在文件中無對應保護，則此 commit 未通過

**completeness-termination**：四欄位是否齊全，且所有已路由 lens edge 的效果在文件中是否均可辨識？

**output-compression**：`fields:intent✓ oracle_decl✓ commits✓ edges✓ main_type:[類型] lens_covered:[edge 清單] lens_gaps:[無保護 edges（若有）]`

**context-requirements**：Commit 3 output-compression（passed + summaries + pending_fixes）；Commit 4 output-compression（context_clean，確認 Sequential Chain 狀態傳遞已驗收）；Commit 1 output-compression（framing 邊界）

---

### Commit 6：Principles 效果驗證與隱含 Principles 偵測

**intent**：skill 文件中已寫入的每條保護，其對應的 principle 效果已可在 commits / edges 中辨識（驗證有效覆蓋）；且 skill 中未出現任何理應由 principles 表達但被錯誤硬寫入 skill 的隱含 principle（去耦合驗收）。

**edges**：
- 驗證順序：先執行 principles 效果驗證，再執行隱含 principles 偵測，不得合併為單一掃描
- 「edge 保護的標準是否已在 WOP principles 中成立」：agent 掃描為 tool oracle，是否升格為 user oracle
- 發現隱含 principle 時，修復優先序：先嘗試刪除（若 principles 已覆蓋），才考慮記錄在 design-notes 等待搬遷
- 此 commit 的驗收以 user 確認為準，agent 的掃描結果不得自我宣告通過

**oracle**：
- 哪些隱含 principle 在形式上看似合法的 output property，但實際是方法論描述（只有 user 了解 skill 設計意圖後才能判斷）
- rework gap 識別的 oracle 分層：結構性 gap（tool oracle）vs 意圖語義 gap（user oracle），不得混用

**validation**：
- 正向：principles 效果驗證報告顯示無有效覆蓋空洞；隱含 principles 偵測報告顯示無未處理的硬寫 principle；user 確認兩份報告
- 反向：若任一報告未完成、user 未確認、或掃描結果由 agent 自我宣告通過，則此 commit 未通過

**completeness-termination**：principles 效果驗證與隱含 principles 偵測兩份報告是否均已完成且 user 確認？

**output-compression**：`principles_coverage:verified|gaps:[清單] implicit_found:none|[清單] remediation:[修復動作] confirmed:true`

**context-requirements**：Commit 5 output-compression（四欄位狀態 + lens_covered + lens_gaps）；Commit 0 output-compression（principles_coverage，用以對照）

---

### Commit 7：完整性終止驗收

**intent**：產出的 skill 讓 user 看完後能認出自己的原始意圖，每條 commit 對應 user 確認的結構類型與不變量對象，不包含任何 user 沒確認過的設計規格，且建造中路由到的每條 lens edge 效果在 skill 內容中可辨識。

**edges**：
- 此 commit 必須按序在 Commit 5 之後執行，不得提前或與 Commit 5 合併
- 完整性終止為迭代退出條件（四個問題均為「是」才退出），不是清單勾核
- 發現任一問題 → 識別對應缺口所在 commit，路由回該 commit 補完，再重新執行 Commit 6
- rework gap 識別的 oracle 分層：結構性 gap（tool oracle）vs 意圖語義 gap（user oracle）——不得混用；回到哪個 commit 補完由 agent 初步識別，user 最終確認
- Mode B：驗收對象為修改後的完整 skill，不是 diff 片段

**oracle**：
- oracle_decl 邊界：agent 無法確認感知盲區的完整範圍（user oracle）——此 commit 是整條 chain 中 user oracle 密度最高的點
- 完整性終止四個問題中，「認出自己的原始意圖」的判斷完全在 user，agent 無法代為回答

**validation**：
- 正向：user 對以下四個問題均回答「是」：
  1. 看完 skill 後能認出自己的原始意圖？
  2. 每條 commit 對應的結構類型與不變量對象已確認？
  3. skill 不包含任何未確認的設計規格？
  4. 每條已路由 lens edge 的效果在 skill 中可辨識？
- 反向：若任一問題答案為「否」或「不確定」，則識別缺口所在，回到對應 commit 補完

**completeness-termination**：完整性終止四個問題是否均已獲 user 確認為「是」？

**output-compression**：N/A（chain 終點；最終輸出為完整 skill 文件，持久化至對應目錄）

**context-requirements**：Commit 6 output-compression；Commit 5 output-compression（lens_covered）；Commit 1 output-compression（framing 邊界）；Commit 3 output-compression（每條 commit 的 intent）

---

## Edges

```
建造序列約束

  Phase 0（domain 探索）必須在 Phase 1 開始前完成且終止確認
    → domain 探索未終止，不得進入 6 層枚舉
    → 不論 user 對 domain 的熟悉程度——探索義務不因「已知」而豁免
    → 探索方式：exhaust-wop（耗盡高價值方向）或 think-wop（數學空間結構化），由 domain 性質決定

  Framing 必須在 commit 定義前完成
    → 未確認 framing，路徑獨立性測試（第二個測試）無對象可問
    → framing 有歧義或 context 無法推斷 → 回問 user，不得靜默假設

  結構類型識別必須遵循 6 層層次優先序，由上至下
    → 上層類型未確認前，不得進入下層類型的 commit 定義
    → 每一層必須有顯式結論：「有獨立失效風險（類型 X）」或「不適用（理由）」

  每條 commit 必須通過兩個獨立測試，缺任一不合法
    1. 可觀察性測試：「僅憑觀察輸出本身，不依賴執行過程，能驗收這條 commit 嗎？」
       能 → 合法；不能 → 仍為路徑描述，必須轉換
    2. 路徑獨立性測試：「用不同的有效執行路徑達成同一意圖，這條屬性仍然成立嗎？」
       成立 → 合法；不成立 → 假不變量，不得寫入 commits

  執行路徑型 commit 攔截（cmt×sp + cmt×har）
    commit 草稿若形如「先 X 再 Y」「在 X 情況下做 Y」，識別為執行路徑型描述：
      此形式與 Harness 查找表命題同構——均是後期條件篩選而非輸出屬性宣告；
      必須轉化為：「相同意圖下，不論執行路徑如何，此輸出屬性成立」
      轉化後的宣告必須重新通過雙測試

  commit 例外條款與負向條件識別（abs×cmt + cmt×abs）
    原則約束型 commit 若含「除非 X 情況」等條件性例外，或 property claim 中出現負向限定
    （「此屬性不得含 X」「不允許 Y」），視為 commit 領域抽象失效症狀——property 不夠一般化。

    修復路徑有兩條，優先序不同（cmt×abs）：
      抽象修復（主級）：尋找同時覆蓋主命題與例外情境的更一般性 property
        → 更一般性 property 若找到，負向條件與例外自然消失
      形式修復（次級）：將負向條件移入 commit 的 edges 元素
        → 只解決語言形式，根本原因（property 不夠一般化）未被觸碰
    必須先嘗試抽象修復；確認無更一般性 property 時，才退為形式修復
    此時與表面特徵 applicability 失效的聯合診斷適用（app×abs）——兩者根因相同

  commit 完整性與意圖結晶（cmt×int）
    commit 集合的完整性即意圖結晶程度的直接量測：
      若 commit 設計完成後，stated intent 中有核心成分沒有對應 commit 保護，
      意圖在此維度未被結晶——此為設計缺口，須補完，不得以「intent 較抽象、難以轉化為 commit」省略

  Phase 6（效果驗證）、Phase 7（隱含 principles 偵測）必須按序執行，不得跳過
    → Phase 6 跳過 = Lens Edges Used 未驗證，不得宣告最終版
    → Phase 7 跳過 = 隱含 principles 未掃描，不得宣告最終版

---

方法型描述攔截

  偵測到方法型描述時必須攔截（不得代替 user 決定其性質）
    → 「這條描述是 output property 還是 execution path？」
    → 提出分類理由，等待 user 確認
    → 確認為 execution path → 轉換為對應的 output property 宣告，或移入 edges
    → 轉換後的宣告必須重新通過雙測試

---

相容性衝突

  幾何設計型 + 保存型組合時
    → 指定形狀約束可能要求削減輸入中需保存的屬性
    → 發現衝突 → 必須向 user 呈現衝突點，由 user 確認哪個優先

  數學保證型 + 知識提取型組合時
    → 邏輯窮盡覆蓋所有情況，但樣本可能不含極端情況
    → 需明確哪個類型優先，向 user 確認

---

持久化輸出

  產出的 skill 若含持久化輸出操作（覆蓋現有文件）
    → Edges 中必須加入 ratchet 對照步驟：新版本必須在品質維度上明確優於現有版本
    → 比對維度必須顯式列出，不得以整體印象替代

---

非可導性判斷層級（mec×cmt + app×arc）

  判斷某條 edge 保護的標準是否已在 principles 中成立（Phase 7），
  必須在輸出屬性層級進行可導性評估，而非執行路徑層級：
    若 principles 能導出相同的輸出屬性（即使通過不同執行機制），此 edge 不構成 principles 缺口；
    只有輸出屬性層級的非可導性才合法觸發升格流程
  可導性評估本身是 applicability 判斷，須基於任務性質分析：
    「此內容的語言複雜」「此 edge 描述詳細」等表面特徵不得作為非可導性的依據

---

機制輸出的不變量屬性（mec×inv）

  驗證某個 skill 核心機制產出的不變量時，必須確認不變量是輸出層級的路徑獨立屬性：
    「此機制在不同執行路徑下產出相同的輸出屬性」→ 合法不變量
    「此機制在此特定執行路徑下產出 X」→ 路徑特定行為，非不變量，不得寫入 commits

---

commit 七元素結構義務（cs×arc + cs×cmt）

  Phase 2 定義每條 commit 時，除確認 property claim 外，還必須引導確認七元素內部規格
  （intent / edges / oracle / validation / completeness-termination / output-compression / context-requirements）：
    兩個獨立測試不可合一（cs×cmt）：
      結構完整性（七元素齊備）可通過，但 property 仍可能錯誤捕捉 user 意圖
      七元素齊備後必須追問：「這個 property 是 user 真正要的屬性嗎？」→ user oracle

---

completeness-termination 的迭代退出條件義務（cs×rew + rew×arc + rew×cmt）

  每條 commit 的 completeness-termination 必須設計為迭代退出條件，不得為結構清單：
    合法形式：「property P 是否已在輸出中可觀察地成立？」
    不合法形式：「七元素已填且步驟已執行」（清單完成 ≠ property 滿足）
  通過 architecture 四欄位 check 的 skill，若 completeness-termination 為清單形式，仍為設計缺口：
    architecture check（四欄位存在）與迭代機制設計（退出條件類型）是兩個獨立閘門（rew×arc）
  completeness-termination 宣告須標示完整性強度（cs×com + rew×com）：
    枚舉依賴型 / 宣告依賴型 / 結構保證型——未標示時下游 commit 隱性假設最強強度

---

completeness-termination 填入不等於 property 將被滿足（cs×int + rew×int）

  completeness-termination 已設計、迭代步驟已執行，均不能作為意圖終止條件的閉合依據：
    設計 completeness-termination 後必須回問：
      「即使所有設計步驟完成，仍有可能對『property 是否成立？』答否嗎？」
    能答「否」→ 合法退出條件；不能答「否」→ 已退化為清單，必須重設計

---

validation 元素與評估步驟的雙向驗收要求（cs×val + rew×val）

  commit 的 validation 元素必須設計為雙向驗收：
    正向：具備 property 的輸出被識別為通過
    反向：不具備 property 的輸出不能通過（防止偽滿足態）
  rework loop 的 evaluate 步驟同樣須雙向設計：
    只有正向的 evaluate 允許「看起來無缺口」的輸出提前終止迭代

---

rework gap 識別的 oracle 分層（rew×ora）

  completeness-termination 識別到 property 未滿足後，gap 識別分兩類：
    結構性 gap（格式錯誤、元素缺失）→ agent 可自行診斷（tool oracle）
    意圖語義 gap（「此 property 是否真正覆蓋 user 意圖的核心屬性？」）→ user oracle，必須升格確認
  意圖語義 gap 不得以 tool oracle 流程處理——此為 rework 中最常見的 oracle 混用點

---

操作範圍

  skill-creator-wop 僅限操作目錄名稱不以 -principles 結尾的 skill
    → 目錄名稱以 -principles 結尾 → 立即停止並改用 wop-modifier
```

---

## 輕量模式（temp=true）

由 proxy-wop 呼叫時使用。產出四欄位 temp skill，保留核心結構保證，省略耗時驗證階段。

**保留（仍執行）：**
- Phase 1：Framing + 6 層層次枚舉（完整走完，每層有顯式結論）
- Phase 2：Commit 定義（含雙測試：可觀察性測試 + 路徑獨立性測試）
- Phase 3：Oracle Decl 定義
- Phase 4：Edges 定義
- Oracle 批次化義務（無法推導的問題合併為單一互動向 user 確認）

**省略（標記為 temp / unverified）：**
- Phase 0：Domain 探索改為 think-wop 單輪識別（不窮盡），結果直接進入 Phase 1
- Phase 6：Principles 效果驗證
- Phase 7：隱含 Principles 偵測
- Fixed Examples
- Lens Edges Used

**輸出格式：**
以摘要形式呈現給 proxy-wop（core commits + 省略項目清單），
proxy-wop 再轉呈給 user 確認，確認後才作為執行規格。

---

## Mode B：更新現有 skill

**觸發**：compile-wop Phase 5 更新佇列、或 user 直接呼叫並提供現有 skill 路徑。

**主類型宣告：Sequential Chain（順序鏈型）**

Mode B 有 4 個執行階段（B0-B3），各階段有明確的狀態依賴——現有 skill 與 lens 必須在審計前讀入（B0），三欄位審計完成後才能執行可辨識確認（B2），確認完成後才能執行 ratchet 比對（B3）。

---

### Commit B0：讀入現有 Skill + Lens

**intent**：Mode B 執行環境已就緒——現有 skill 完整內容、最新 lens、觸發原因均已讀入 context，且 context 不含上一輪 Mode B 的執行歷史。

**edges**：
- 必須讀入 lens/SKILL.md 全文（lens 跨越視角是審計判斷的前提框架，讀入前不得開始 B1）
- 必須讀入目標 skill 的完整 SKILL.md
- Context 乾淨義務（rew×arc Invariant B）：context 只允許包含現有 skill 完整內容、觸發 lens edges 的跨越洞見摘要（壓縮格式，per edge ~100 chars）、觸發原因——不得攜帶上一輪 Mode B 的完整執行歷史（歷史稀釋評估精度，導致缺口識別被污染）

**oracle**：
- 觸發 lens edge 的跨越洞見是否被正確理解：agent 讀入 lens（tool oracle），洞見是否適用於此 skill 屬 user oracle

**validation**：
- 正向：lens/SKILL.md 已完整讀入；目標 skill SKILL.md 已完整讀入；觸發原因已確認；context 無上一輪執行歷史
- 反向：若 lens 未讀入，或 context 攜帶前次執行歷史，則此 commit 未通過

**completeness-termination**：lens 與目標 skill 是否均已讀入，且 context 確認乾淨？

**output-compression**：`lens:loaded skill:[skill 名稱] trigger:[觸發原因一句話] context_clean:true`

**context-requirements**：N/A（Mode B chain 起點；輸入為觸發原因 + 目標 skill 路徑）

---

### Commit B1：三欄位審計

**intent**：現有 skill 的 Oracle Decl、Edges、Commits 三欄位均已逐條完成顯式審計——每條觸發 lens edge 在每個欄位均有記錄結論（活躍新增缺口 / 不活躍），且所有識別到的缺口已向 user 確認並補入。

**edges**：
- 三欄位必須按序審計（Oracle Decl → Edges → Commits），不得合併或跳過任一欄
- Oracle Decl 審計：對每條相關 lens edge，問「是否存在新的 user oracle 缺口尚未在 oracle_decl 中宣告？」；新缺口 → 向 user 確認措辭後補入；無新缺口 → 記錄「oracle_decl 不活躍：[edge 名稱]」，不得靜默跳過
- Edges 審計：對每條相關 lens edge，問「是否存在新的執行約束或設計義務尚未在 edges 中體現？」；新約束 → 確認後補入；無新約束 → 記錄「edges 不活躍：[edge 名稱]」
- Commits 審計：對每條現有 commit，逐一確認七元素完整性（intent / edges / oracle / validation / completeness-termination / output-compression / context-requirements）；completeness-termination 是否為迭代退出條件（rew×arc）；validation 是否為雙向驗收設計（cs×val）；oracle 槽位是否正確識別了 user oracle 缺口（cs×ora）；若此 skill 為 Sequential Chain：output-compression 是否為壓縮狀態（~100 chars，rew×arc Invariant B）；每次只處理一個缺口，修後立即重評（rew×arc Invariant C）；所有缺口均需向 user 確認措辭後才補入
- 6層不變量覆蓋審計（在七元素審計後執行）：對照 6 層層次優先序，逐層問「此層對應的不變量類型，是否在此 skill 任何 commit 的 validation 或 completeness-termination 中有可辨識的覆蓋？」；橫跨層（數學保證型）、元層次（原則約束型）、形狀層（幾何設計型）、覆蓋層（領域分割型/序列完整型/層次一致型）、連結層（關係拓樸型/共振回聲型）、內容層（知識提取型/保存型）、計量層（量化閾值型）；每層結論：有可辨識覆蓋 → 記錄；不適用本 skill → 記錄理由（不得靜默跳過）；應覆蓋但無對應 validation → 標記缺口向 user 確認；Sequential Chain skill 的層覆蓋可分散在不同 commit 的 validation 合集，不要求單一 commit 覆蓋所有層

**oracle**：
- 觸發 lens edge 的效果是否已充分體現在三欄位中：agent 初步掃描（tool oracle），充分性確認屬 user oracle
- 現有 commit 的某個元素是否需要修改及如何修改：agent 識別缺口（tool oracle），修改措辭屬 user oracle

**validation**：
- 正向：三欄位均已逐條審計；每條觸發 lens edge 在每欄均有記錄結論（活躍/不活躍）；所有識別到的缺口已向 user 確認並補入
- 反向：若任一 lens edge 在任一欄未有記錄結論，或任一缺口未經 user 確認即補入，或 Commits 審計（含七元素 + 6層不變量覆蓋）被跳過，則此 commit 未通過

**completeness-termination**：所有觸發 lens edges 在三欄位的審計是否均已完成記錄，且所有識別到的缺口已獲 user 確認處理？

**output-compression**：`oracle:[活躍/不活躍 per edge] edges:[同] commits:[七元素通過 commit 數/缺口清單] 6layer:[各層結論]`

**context-requirements**：Commit B0 output-compression（lens:loaded + skill 名稱 + trigger）；Commit B0 讀入的現有 skill 完整內容與 lens 內容

---

### Commit B2：效果可辨識確認

**intent**：觸發此 Mode B 的每條 lens edge 的跨越視角，在修改後的 skill 三欄位中至少一欄可辨識——不存在觸發了 Mode B 卻在任何欄位均無痕跡的 lens edge。

**edges**：
- 確認範圍僅限「觸發此 Mode B 的 lens edges」，而非 skill 的全部 lens edges
- 逐條問：「這條 edge 的跨越視角，是否在三欄位至少一欄中現在可辨識？」
- 可辨識 → 通過；不可辨識 → 回 Commit B1 補入

**oracle**：
- lens edge 的跨越視角是否「充分體現」的邊界判斷：agent 初步掃描（tool oracle），充分性屬 user oracle

**validation**：
- 正向：每條觸發 lens edge 均在修改後的三欄位中可辨識（有明確對應的 oracle_decl / edges / commits 條目）
- 反向：若任一觸發 lens edge 在三欄位均無對應體現，則此 commit 未通過，回 B1

**completeness-termination**：所有觸發此 Mode B 的 lens edges 是否均已確認在三欄位中可辨識？

**output-compression**：`lens_confirmed:[edge 清單，每條附體現位置（oracle_decl/edges/commits）]`

**context-requirements**：Commit B1 output-compression（審計結果，含活躍 edge 清單）

---

### Commit B3：Ratchet 比對（覆蓋前執行）

**intent**：修改後的 skill 在完整性、準確性、一致性三個維度上均不劣於現有版本，且已獲顯式比對結論支持覆蓋操作。

**edges**：
- 三維度必須逐維度顯式記錄比對結論，整體印象不構成合法依據：
  (a) 完整性：新版本保留現有版本所有有效資訊？
  (b) 準確性：更精確反映積累的設計模式？
  (c) 一致性：三欄一致性改善或至少維持？
- 覆蓋合法條件：三維度均不劣化 + 至少一個維度明確改善
- 任一劣化 → 維持現有，記錄差異，標記「待模式確認」，不覆蓋

**oracle**：
- 三維度的「明確改善」或「劣化」的邊界判斷：agent 初步評估（tool oracle），最終確認屬 user oracle

**validation**：
- 正向：三維度均已顯式比對且有結論；結論支持覆蓋（三維度不劣化 + 至少一個改善）
- 反向：若任一維度劣化，或比對結論為整體印象而非逐維度，則此 commit 未通過；任一劣化時不得覆蓋

**completeness-termination**：三維度比對是否均已顯式完成，且結論支持覆蓋？

**output-compression**：N/A（chain 終點；修改後的 skill 文件覆蓋現有版本）

**context-requirements**：Commit B2 output-compression（lens_confirmed）；Commit B0 讀入的現有 skill 完整內容（比對基準）

---

## 運作流程（Mode A）

> Commits 0-7 定義結構性保證（WHAT）；本節提供執行指引（HOW），兩者互補。
> Mode B 的執行流程由其 Commit B0-B3 chain 定義，不在此節。

### 前置步驟：讀入 lens

```
讀入 lens/SKILL.md（任何 Phase 開始前）。
lens 的跨越視角是設計判斷的前提框架，不是執行中的查找表——
必須在 Phase 0 開始前完整讀入，使後續所有判斷（commit 設計、oracle 識別、edge 定義）
都在跨 principles 整合視角下進行。
```

### Phase 0：Domain 探索（強制，不得跳過）

```
Step 1：從 context 提取 skill 相關材料
  → 已有的 user 描述、使用場景、現有 skill 版本、討論紀錄

Step 2：識別 domain 性質，選擇探索工具
  → domain 有明確的高價值方向集合（可枚舉）→ exhaust-wop
  → domain 有數學結構可識別（空間、關係、邏輯）→ think-wop
  → 兩者皆可時，優先 exhaust-wop

Step 3：執行探索，耗盡高價值方向
  → exhaust-wop：跑完所有高價值方向後才輸出
  → think-wop：對應數學空間結構化後深探

Step 4：向 user 確認探索結果是否充分
  「以下是 domain 探索結果：[摘要]。這個結果充分到可以開始定義 commits 嗎？」
  充分 → 進入 Phase 1
  不充分 → 補充探索方向後重跑
```

### Phase 1：Framing + 6 層層次枚舉

```
Framing 確認（兩個問題，按序）：

  1. 「這個 skill 的 commits 是對什麼執行路徑範疇宣告路徑獨立的？」
     確認後繼續。

  2. 「這個 skill 是否有 2 個以上明顯的執行階段，且各階段有狀態輸入 / 輸出依賴？」
     是 → 採用順序鏈設計（Sequential Chain）：
           每個 commit = 一個執行階段，含 output-compression 和 context-requirements
           原因：順序鏈使 rework 能定位到具體失效階段精確修復，而非對整體輸出做 rework（rew×arc）
     否 → 採用輸出屬性設計（Output Property）：
           每個 commit = 一條輸出不變量宣告，output-compression / context-requirements 為 N/A
     兩者可並存：先設計順序鏈 commits（各執行階段），再補充跨階段的輸出屬性 commits（品質宣告）
     結論記錄，作為 Phase 2 commit 設計的架構前提

由上至下，逐層問 user（以 Phase 0 探索結果為背景）：

橫跨層 — 數學保證型
  「輸出是否需要在邏輯上覆蓋某個結構的所有情況？有沒有情境被允許遺漏就算失敗？」

元層次 — 原則約束型
  「有沒有某種輸出模式，一旦出現就算完全失敗，不論其他部分多好？」

形狀層 — 幾何設計型
  「輸出是否需要具備特定的形狀、比例、節奏或結構？改變形狀，輸出就算壞了？」

覆蓋層 — 領域分割型 / 序列完整型 / 層次一致型
  「輸出是否需要覆蓋所有特定維度？是否有必須遵循的狀態序列？是否有跨層次的垂直一致性要求？」

連結層 — 關係拓樸型 / 共振回聲型
  「輸出元素之間是否需要特定的連結關係？特定位置是否需要與另一個位置呼應？」

內容層 — 知識提取型 / 保存型
  「輸出是否需要從樣本中提取規律？是否需要保存輸入的某個屬性不得丟失？」

計量層 — 量化閾值型
  「輸出是否需要至少 N 個某類元素？數量不夠是否算失敗？」

每層結論：
  有獨立失效風險（類型 X）→ 記錄，進入 Phase 2
  不適用（理由）→ 記錄，繼續下一層
```

### Phase 2：Commit 定義

```
對每個確認的結構類型，逐一向 user 引導：
  「[X 型] 的不變量對象是 [描述]。
   這個 skill 的 [X 型] commit 保護的具體不變量是什麼？」

每條 commit 草稿必須：
  1. 通過可觀察性測試
  2. 通過路徑獨立性測試
  3. 向 user 確認措辭
  4. 確認七元素內部規格（cs×arc）：
       intent（property 宣告，已由步驟 1-3 完成）
       edges：commit 級執行約束
       oracle：此 commit 的感知缺口（槽位存在 ≠ 內容正確識別了 user oracle 缺口）
       validation：驗收機制（正向識別通過 + 反向識別失敗的雙向設計）
       completeness-termination：迭代退出條件（「property 成立？」，非「步驟完成？」）
       output-compression：枚舉壓縮狀態，非敘述摘要
       context-requirements：下游接收此 commit 輸出時的依賴規格

  七元素齊備後，兩個測試獨立進行（cs×cmt）：
    結構完整性（七元素齊備）通過後，必須追問：「此 property 是否正確捕捉 user 意圖？」（user oracle）
    completeness-termination 設計後，必須追問：
      「走完所有設計步驟後，仍可以對『property 是否成立？』答否嗎？」（cs×int + rew×int）
    能 → 合法退出條件；不能 → 已退化為清單，必須重設計

  順序鏈 commit 的額外要求（Phase 1 確認為 Sequential Chain 時適用）：
    output-compression 必須為壓縮狀態（~100 chars），非完整執行歷史（rew×arc Invariant B）
      → 完整歷史傳遞稀釋下游 commit 的評估精度（averaging 失效）
    context-requirements 必須列出從前序 commit 接收的具體依賴，不得依賴 context 中殘留的隱性資訊
    completeness-termination 設計為「此階段目標 property 成立？」不得為「此階段步驟已完成」

  輸出屬性 commit 的元素處理：
    output-compression / context-requirements 標記 N/A 並說明原因（不依賴 Sequential Chain 的狀態傳遞）
    completeness-termination 仍需為 property 條件（「此不變量在最終輸出中成立？」），非步驟清單

攔截：user 提出方法型描述時 → 立即攔截，提出分類理由，等待 user 確認後轉換

所有 commit 確認後，宣告主類型：
  「以上 commits 中，主類型（核心保證機制）是 [X]，補充類型是 [Y, Z]。確認嗎？」
```

### Phase 3：Oracle Decl 定義

```
agent 結構性感知不到的邊界：
  → 候選提示：framing 中的歧義 / 涉及 user 判斷的面向 / commit 正確性只有 user 能驗收的部分

向 user 確認 oracle 邊界後，寫入 oracle_decl 欄位
```

### Phase 4：Edges 定義

```
整合 Edges 欄位中的所有約束，向 user 確認後組入欄位。
若 skill 有持久化輸出 → 確認 ratchet 對照步驟已加入。
```

### Phase 5：Context 乾淨確認（順序鏈 skill 專用，其他 skill 跳過）

```
Phase 1 確認為 Sequential Chain 時執行：

  對每個 commit 的 output-compression 槽位確認：
    合法格式：壓縮狀態（~100 chars）——下游 commit 從此重建前序狀態
    不合法格式：「前序所有輸出的摘要」「完整執行歷史」等全量描述
    不合法 → 重設計為壓縮格式（rew×arc Invariant B）

  對每個 commit 的 context-requirements 槽位確認：
    合法格式：「需要前序 commit 的 [具體壓縮狀態]」
    不合法格式：隱性依賴（「當前 context 應包含 X」而未從 output-compression 明確傳遞）
    不合法 → 重設計，使依賴關係顯式

  確認後才進入 Phase 6
```

### Phase 6：Principles 效果驗證（不可跳過）

```
Step 1：回溯建造過程中路由到的所有 lens edges

Step 2：逐一確認效果存活
  對每條 lens edge，問：
    「這條 lens edge 的跨越視角，是否在產出 skill 的
     commits / edges / oracle_decl 至少一欄中可辨識？」
  可辨識 → 通過
  不可辨識 → 回溯補入對應 skill 欄位；若確認無關則不計入

Step 3：判斷是否寫入 ## Lens Edges Used
  若產出 skill 為設計工具（compile-wop / skill-creator-wop / wop-modifier）：
    → 寫入 ## Lens Edges Used（設計工具需追蹤以支援 compile-wop Phase 5 Pass 1）
  若產出 skill 為執行技能（所有其他 -wop skill）：
    → 跳過 Lens Edges Used
    → lens 效果已透過三欄位燒入；執行技能不維護獨立追蹤，由設計工具層統一負責
```

### Phase 7：隱含 Principles 偵測（不可跳過）

```
Step 1：掃描產出 skill 的所有 edges 與 commits
  對每條，問：「這條保護的標準，是否已在現有任何 principles 中顯式成立？」
  已成立 → 跳過
  未成立 → 列為隱含 principles 候選

Step 2：提出候選給 user 確認
  「這條 [edge / commit] 保護的標準尚未在 WOP 系統成文：
   [內容]
   可能的 principles 表達：[翻譯為邊界型表達]
   要提升為 WOP principles 層嗎？
     是 → 呼叫 wop-modifier 建立或補入（wop-modifier 仍須回 user 確認具體措辭）
     否 → 保留為 skill-local 約束」

Step 3：有新 principles 被加入時，呼叫 compile-wop
  → compile-wop 完成後才算本次 skill-creator-wop 執行完畢
```

---

## Lens Edges Used

- commit-principles × architecture-principles
- commit-principles × invariance-principles
- oracle-principles × architecture-principles
- intent-principles × architecture-principles
- ratchet-principles × architecture-principles
- completeness-principles × architecture-principles
- abstraction-principles × architecture-principles
- sparse-principles × architecture-principles
- harness-principles × architecture-principles
- averaging-principles × intent-principles
- commit-principles × sparse-principles — 執行路徑型 commit 攔截：封閉輸出多樣性換取零結構收益，等同查找表命題同構失效
- commit-principles × intent-principles — commit 完整性即意圖結晶量測：commit 集合缺口 = 意圖在對應維度未結晶
- applicability-principles × architecture-principles — Phase 7 非可導性判斷須基於任務性質而非表面特徵
- commit-principles × harness-principles — 執行路徑型 commit 與查找表命題同構：以此診斷識別路徑型 commit 草稿
- commit-principles × oracle-principles — commit 雙測試在 oracle 域不對稱：可觀察性測試 tool oracle，屬性正確性 user oracle
- invariance-principles × oracle-principles — 路徑獨立性測試中「有效路徑界定」屬 user oracle，一致性測試屬 tool oracle
- applicability-principles × abstraction-principles — 表面特徵 applicability 失效與 commit 例外條款回應具有共同根因聯合診斷
- abstraction-principles × commit-principles — commit 例外條款是 commit 領域的抽象失效症狀，需尋找更一般性輸出屬性
- mechanism-derivability-principles × commit-principles — 非可導性須在輸出屬性層級確立，而非執行路徑層級
- mechanism-derivability-principles × invariance-principles — 機制的獨特輸出必須是路徑獨立不變量，不得是路徑特定行為
- commit-structure-principles × architecture-principles — Phase 2 七元素結構義務與 architecture 四欄位是加法關係；architecture 確保 commits 欄位存在，commit-structure 確保每個項目具備七元素規格
- commit-structure-principles × commit-principles — 七元素結構完整性（欄位齊備）與 property 內容有效性（正確捕捉意圖）是兩個獨立測試，不可合一
- commit-structure-principles × rework-principles — completeness-termination 的合法內容是迭代退出條件，不是結構清單
- commit-structure-principles × intent-principles — completeness-termination 填入不等於 property 將被滿足；設計後須仍能對「property 是否成立」答否
- commit-structure-principles × oracle-principles — oracle 槽位存在不等於 user oracle 缺口被正確識別；validation 和 completeness-termination 的內容有效性屬 user oracle 域
- commit-structure-principles × validation-principles — validation 元素需要雙向驗收設計（正向識別通過 + 反向識別失敗）
- commit-structure-principles × completeness-principles — completeness-termination 宣告必須標示完整性強度；未標示時下游 commit 隱性假設最強強度
- rework-principles × commit-principles — commit-principles 提供「完成」標準（property 滿足），rework-principles 提供達成機制（設計入迭代循環）；兩者共同定義 commit 完成語義
- rework-principles × architecture-principles — 通過 architecture 四欄位 check 不等於設計入迭代機制；兩個閘門獨立
- rework-principles × intent-principles — 迭代步驟均執行完畢不等於 property 滿足；rework 的合法退出條件是 property 成立，非步驟完成
- rework-principles × validation-principles — evaluate 步驟需要雙向驗收；反向方向防止 property 未滿足的輸出提前終止迭代
- rework-principles × oracle-principles — gap 識別分 tool oracle（結構性 gap）與 user oracle（意圖語義 gap）；不得以統一 agent evaluate 流程處理兩類缺口
- commit-principles × abstraction-principles — commit property 的負向條件觸發兩條修復路徑：抽象修復（主級，找更一般性 property）與形式修復（次級，移入 edges）；在抽象問題解決前做形式修復是替代根本原因處理
