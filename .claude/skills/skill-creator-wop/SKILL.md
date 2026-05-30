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

將 user 意圖轉化為一份 WOP 合規、通過雙測試、具備完整四欄位的 skill 文件。

---

## Oracle Decl

```
Oracle Decl 邊界完整性
  → agent 無法確認自身感知盲區的完整範圍（user oracle）
  → 在 Commit 7 完整性終止驗收時，向 user 確認 oracle 邊界是否完整

產出 skill 的實際效果
  → skill 文件是否真正捕捉了 user 的原始意圖，橫跨整條建造 chain
  → agent 只能確認結構性完整（tool oracle）；意圖是否正確捕捉只有 user 能驗收（user oracle）
  → 每條 commit 確認後、每層識別後、最終驗收時均須顯式確認，不得以結構完整性替代
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

skill-creator-wop（Mode A）有 8 個執行階段，各階段有明確的狀態輸入/輸出依賴——domain 探索結果前置鎖定、framing 前置於 commit 定義、結構類型識別前置於 commit 草稿，屬 Sequential Chain。Mode B（審計現有 skill）使用獨立的 Commit B0-B3 chain，見下方 Mode B 段落。

---

### Commit 0：Domain 探索

**intent**：目標 skill 所在 domain 的目錄結構已被耗盡讀取，並存在顯式的探索終止確認——無論 agent 對 domain 的既有知識程度，此屬性必須從實際讀取目錄取得，不因「已知」而豁免。

**edges**：
- 讀入 lens/SKILL.md 全文必須是此 commit 的第一個動作（lens 跨越視角是後續所有設計判斷的前提框架）
- 探索範圍：讀取 `/.claude/skills/` 下目標 domain 名稱的整個目錄樹，不可只讀單一文件
- Domain 性質識別，選擇探索工具：
  - domain 有明確的高價值方向集合（可枚舉）→ exhaust-wop
  - domain 有數學結構可識別（空間、關係、邏輯）→ think-wop
  - 兩者皆可時，優先 exhaust-wop
- 探索執行：exhaust-wop 跑完所有高價值方向後才輸出；think-wop 對應數學空間結構化後深探
- 探索終止判斷為 tool oracle（讀完目錄樹 + 工具執行完畢）；充分性確認為 user oracle（需顯式確認）：
  「以下是 domain 探索結果：[摘要]。這個結果充分到可以開始定義 commits 嗎？」
- 探索輸出必須以結構化方式呈現（文件清單 + 每個文件的功能標記），不接受「已知」的替代
- Mode A / Mode B 均執行此 commit；Mode B 不因已有現有 skill 而跳過

**oracle**：
- 目標 domain 是否存在相關但尚未建立的隱含子目錄（agent 讀到的是現有結構，不是 user 的完整意圖）
- 探索結果是否充分到足以設計 commits（agent 判斷探索終止，充分性確認在 user）

**validation**：
- 正向：lens 已讀入；目錄樹已完整讀取，產出文件清單含每個文件的角色標記；user 已明確確認探索充分性
- 反向：若 lens 未讀入、產出只有文件路徑清單無功能標記、或 user 未明確確認充分性，則此 commit 未通過

**completeness-termination**：lens 是否已讀入，目錄樹是否已完整讀取，且 user 是否已確認探索充分？

**output-compression**：`domain:[名稱] files:[清單附功能標記] principles_coverage:[已覆蓋原則域] exploration_confirmed:true`

**context-requirements**：N/A（chain 起點；輸入為 user 提供的目標 domain 名稱或現有 skill 路徑）

---

### Commit 1：意圖萃取與 Framing 確認

**intent**：skill 的 framing 已確認——操作範疇邊界、架構類型（Sequential Chain vs Output Property）、完整性終止條件、以及 Mode（A 或 B）均已獲得 user 明確確認，且不包含任何 user 未確認的邊界宣告。

**edges**：
- Framing 必須在任何 commit 定義前完成，此確認不得與 Commit 2 合併
- Mode A：從 user 原始描述萃取意圖，agent 生成 framing 草稿並向 user 確認以下兩個問題（按序）：
  1. 「這個 skill 的 commits 是對什麼執行路徑範疇宣告路徑獨立的？」（確認 framing 邊界）
  2. 「這個 skill 是否有 2 個以上明顯的執行階段，且各階段有狀態輸入/輸出依賴？」（確認架構類型）
     是 → Sequential Chain：每個 commit = 一個執行階段，含 output-compression 和 context-requirements
           設計動機：rework 能定位到具體失效階段精確修復，而非對整體輸出做 rework（rew×arc）
     否 → Output Property：每個 commit = 一條輸出不變量宣告，output-compression / context-requirements 為 N/A
     兩者可並存：先設計順序鏈 commits（各執行階段），再補充跨階段的輸出屬性 commits（品質宣告）
     結論記錄，作為 Commit 3 commit 設計的架構前提
- Mode B：讀入現有 skill 文件，生成「現有 framing vs. 提議修改」差異圖，請 user 確認修改範疇
- 操作範圍限制：若目標 skill 目錄名稱以 `-principles` 結尾，在此 commit 立即停止並告知 user 應改用 wop-modifier
- Framing 範疇邊界為 user oracle，不得由 agent 單方面宣告

**oracle**：
- user 實際意圖與 agent 萃取出的 framing 之間的落差（agent 從描述推測，最終判斷在 user）
- Mode B：現有 skill 的哪些設計是 user 有意保留的（agent 讀文件，但不知 user 的原始設計意圖）

**validation**：
- 正向：user 已對 framing（含操作範疇邊界 + 架構類型 + 完整性終止條件 + Mode 確認）明確表示確認
- 反向：若 framing 僅由 agent 宣告未經 user 確認、架構類型未確定、或 Mode B 未讀入現有文件，則此 commit 未通過

**completeness-termination**：Framing 範疇邊界、架構類型（Sequential Chain / Output Property）、與完整性終止條件是否已獲 user 明確確認？

**output-compression**：`mode:A|B framing:[操作範疇一句話] arch:[SC|OP] termination:[終止條件問題形式] confirmed:true [Mode B: existing_skill:[intent+commit數]]`

**context-requirements**：Commit 0 output-compression（domain 目錄結構 + 文件功能標記）

---

### Commit 2：6 層結構類型識別

**intent**：針對目標 skill 的每一層失效風險，按 6 層層次優先序由上至下完成顯式識別結論——每層或有對應的結構類型保護需求，或有顯式記錄「不適用」及理由；無任何層被隱式跳過。

**edges**：
- 6 層識別必須按優先序由上至下進行，不得亂序或跳層；以 Commit 0 探索結果為背景逐層問 user：
  - 橫跨層（數學保證型）：「輸出是否需要在邏輯上覆蓋某個結構的所有情況？有沒有情境被允許遺漏就算失敗？」
  - 元層次（原則約束型）：「有沒有某種輸出模式，一旦出現就算完全失敗，不論其他部分多好？」
  - 形狀層（幾何設計型）：「輸出是否需要具備特定的形狀、比例、節奏或結構？改變形狀，輸出就算壞了？」
  - 覆蓋層（領域分割型 / 序列完整型 / 層次一致型）：「輸出是否需要覆蓋所有特定維度？是否有必須遵循的狀態序列？是否有跨層次的垂直一致性要求？」
  - 連結層（關係拓樸型 / 共振回聲型）：「輸出元素之間是否需要特定的連結關係？特定位置是否需要與另一個位置呼應？」
  - 內容層（知識提取型 / 保存型）：「輸出是否需要從樣本中提取規律？是否需要保存輸入的某個屬性不得丟失？」
  - 計量層（量化閾值型）：「輸出是否需要至少 N 個某類元素？數量不夠是否算失敗？」
- 每層必須有顯式結論（有獨立失效風險 + 類型 / 不適用 + 理由），沉默不等於不適用
- 候選結構類型推斷為 tool oracle，哪個最貼近意圖為 user oracle——每層識別結果需 user 確認
- Mode B：與現有 skill 的 commit 結構進行差異比對，識別哪些層的保護在現有版本中缺失或錯誤

**oracle**：
- 哪個結構類型最貼近 user 在該層的實際意圖（agent 只能推薦候選，最終判斷在 user）
- 某層看似「不適用」但實際上有 user 未說明的隱含失效風險（agent 的感知盲區）

**validation**：
- 正向：7 層（含計量層）均有顯式結論（含「不適用」層的理由記錄）；每層 user 已確認
- 反向：若任意層的結論為隱式（靠 agent 自行判斷而無 user 確認），或某層結論缺失，則此 commit 未通過

**completeness-termination**：7 層是否均有 user 確認的顯式結論（包含「不適用」層的理由）？

**output-compression**：`L1:[類型|N/A:理由] L2:[..] L3:[..] L4:[..] L5:[..] L6:[..] L7:[..] to_write:[需寫出 commit 的層清單]`

**context-requirements**：Commit 1 output-compression（framing 邊界 + arch + Mode + 完整性終止條件）

---

### Commit 3：Commit 草稿與雙測試通過

**intent**：針對 Commit 2 確認的每個結構類型，所有對應的 commit 草稿均已通過雙測試（可觀察性測試 + 路徑獨立性測試），且每條 commit 的七元素結構齊備；不包含任何 user 未確認的設計規格。

**edges**：
- 每條 commit 必須分別通過兩個獨立測試，缺任一不合法——批量通過不合法：
  1. 可觀察性測試：「僅憑觀察輸出本身，不依賴執行過程，能驗收這條 commit 嗎？」
     能 → 合法；不能 → 仍為路徑描述，必須轉換
  2. 路徑獨立性測試：「用不同的有效執行路徑達成同一意圖，這條屬性仍然成立嗎？」
     成立 → 合法；不成立 → 假不變量，不得寫入 commits
- 執行路徑型 commit 攔截（cmt×sp + cmt×har）：
  草稿若形如「先 X 再 Y」「在 X 情況下做 Y」，識別為路徑型描述——與 Harness 查找表命題同構；
  必須轉化為「相同意圖下，不論執行路徑如何，此輸出屬性成立」；轉化後必須重新通過雙測試
- 方法型描述攔截：user 提出方法型描述時立即攔截，提出分類理由，等待 user 確認後轉換；
  確認為 execution path → 轉換為對應的 output property 宣告，或移入 edges；轉換後重新通過雙測試
- commit 例外條款修復優先序（abs×cmt + cmt×abs）：
  含「除非 X」等條件性例外或 property claim 中出現負向限定，視為 commit 領域抽象失效症狀；
  修復路徑：先嘗試抽象修復（找更一般性 property），確認無更一般性 property 時才退為形式修復（移入 edges）
- 每條 commit 的七元素必須齊備，且逐元素確認內容有效性（cs×arc）：
  - intent（property 宣告，雙測試完成後確認）
  - edges：commit 級執行約束
  - oracle：此 commit 的感知缺口（槽位存在 ≠ 內容正確識別了 user oracle 缺口；cs×ora）
  - validation：驗收機制設計為雙向——正向識別通過 + 反向識別失敗（防止偽滿足態）；單向不得定稿（cs×val）
  - completeness-termination：必須為迭代退出條件（「property 是否成立？」），不得為步驟清單（cs×rew）；
    設計後追問：「走完所有設計步驟後，仍可對『property 是否成立？』答否嗎？」
    能答「否」→ 合法退出條件；不能 → 已退化為清單，必須重設計（rew×int）；
    completeness-termination 宣告須標示完整性強度（cs×com）：枚舉依賴型 / 宣告依賴型 / 結構保證型
  - output-compression：若 arch=SC，必須為壓縮格式（~100 chars），非完整執行歷史（rew×arc Invariant B）；
    若 arch=OP，標記 N/A 並說明原因
  - context-requirements：若 arch=SC，顯式列出從前序 commit 接收的具體依賴，不得依賴 context 殘留；
    若 arch=OP，標記 N/A
- 機制輸出的不變量必須是路徑獨立屬性（mec×inv）：
  「此機制在此特定執行路徑下產出 X」→ 路徑特定行為，非不變量，不得寫入 commits
- commit 完整性義務（cmt×int）：
  所有 commit 確認後，stated intent 中有核心成分沒有對應 commit 保護 → 設計缺口，須補完
- 主類型宣告：所有 commit 確認後，問「以上 commits 中，主類型是 [X]，補充類型是 [Y,Z]，確認嗎？」
- Mode B：現有 skill 的 commit 須一併通過雙測試；未通過者視為待修缺口，列入輸出

**oracle**：
- 每條 commit 是否正確捕捉 user 意圖（agent 確信程度不影響確認義務）
- 路徑獨立性測試中有效路徑的界定：agent 測試為 tool oracle，路徑是否夠代表性為 user oracle（inv×ora）
- 描述屬於 output property 還是 execution path：agent 識別候選，user 最終確認
- 七元素中 oracle / validation / completeness-termination 的內容有效性（cs×ora）

**validation**：
- 正向：每條 commit 均有可觀察性測試結果 + 路徑獨立性測試（路徑代表性 user 確認）+ 七元素齊備 + user 確認意圖捕捉正確
- 反向：若任一 commit 只有 agent 自行確認、僅通過一個測試、七元素不齊備、completeness-termination 為步驟清單、或 validation 為單向設計，則此 commit 未通過

**completeness-termination**：所有結構類型對應的 commit 是否均已通過雙測試、七元素齊備且 user 確認意圖捕捉正確？

**output-compression**：`passed:[commit 名稱清單] summaries:[每條 commit 的 intent 一句話] arch:[SC|OP] pending_fixes:[待修缺口清單（Mode B 才有）]`

**context-requirements**：Commit 2 output-compression（layer_results + to_write）；Commit 1 output-compression（framing 邊界 + arch，用以判斷 commit 是否越界及適用哪種 commit 設計）

---

### Commit 4：Context 乾淨確認（Sequential Chain skill 專用）

**intent**：所有 Sequential Chain commits 的狀態傳遞路徑已完全顯式化——每個 commit 的 output-compression 均為壓縮格式（~100 chars），每個 commit 的 context-requirements 均顯式指向前序 commit 的 output-compression，不存在任何依賴隱性 context 殘留的 commit。Output Property skill 標記此 commit 為 N/A 跳過。

**edges**：
- 僅在 Commit 1 確認為 Sequential Chain 設計時執行；Output Property skill 標記此 commit 為 N/A 並跳過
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

### Commit 5：四欄位組裝與 Oracle Decl / Edges 定義

**intent**：skill 文件具備四個完整欄位（intent、oracle_decl、commits、edges），且 Oracle Decl 與 Edges 欄位已定義完整——Oracle Decl 涵蓋所有 agent 結構性感知不到的 user oracle 缺口，Edges 包含所有跨 commit 的執行約束；不存在任何欄位缺失或已路由 lens edge 無對應保護的空洞。

**edges**：
- Oracle Decl 定義：
  候選提示：framing 中的歧義 / 涉及 user 判斷的面向 / commit 正確性只有 user 能驗收的部分；
  向 user 確認 oracle 邊界後，寫入 oracle_decl 欄位；
  oracle 槽位存在不等於正確識別了 user oracle 缺口（cs×ora）——每條 oracle 需 user 確認措辭
- Edges 定義：
  整合所有跨 commit 的執行約束，向 user 確認後組入欄位；
  若 skill 有持久化輸出 → 確認 ratchet 對照步驟已加入 edges
- Lens 效果可辨識性驗證：agent 掃描已路由的 lens edges，逐條確認在 skill 文件中是否有對應保護；
  掃描為 tool oracle，是否已成立為 user oracle
- 四欄位缺任一，此 commit 未通過——不接受「先輸出部分再補完」
- Commits 欄位起首必須以固定格式顯式宣告主類型
- 所有 output property commits 之間必須為 AND 語義，不接受 OR 或優先序語義
- Mode B：整合現有通過的 commits 與新補完的 commits，形成統一文件

**oracle**：
- Lens edge 是否已在 WOP principles 中成立：agent 掃描為 tool oracle，升格判斷為 user oracle
- 四欄位組合後是否有隱含的設計缺口（整體感知盲區，不歸屬於任何單一 commit）

**validation**：
- 正向：四欄位齊全；Commits 欄位起首有主類型宣告；Oracle Decl 已獲 user 確認邊界；Edges 已獲 user 確認；每條已路由 lens edge 均在文件中可辨識
- 反向：若任一欄位缺失、主類型未宣告、oracle 邊界未 user 確認、或有任一 lens edge 在文件中無對應保護，則此 commit 未通過

**completeness-termination**：四欄位是否齊全，Oracle Decl 與 Edges 是否已獲 user 確認，且所有已路由 lens edge 的效果在文件中是否均可辨識？

**output-compression**：`fields:intent✓ oracle_decl✓ commits✓ edges✓ main_type:[類型] lens_covered:[edge 清單] lens_gaps:[無保護 edges（若有）]`

**context-requirements**：Commit 3 output-compression（passed + summaries + arch + pending_fixes）；Commit 4 output-compression（context_clean，確認 Sequential Chain 狀態傳遞已驗收）；Commit 1 output-compression（framing 邊界）

---

### Commit 6：Principles 效果驗證與隱含 Principles 偵測

**intent**：skill 文件中已寫入的每條保護，其對應的 principle 效果已可在 commits / edges 中辨識（驗證有效覆蓋）；且 skill 中未出現任何理應由 principles 表達但被錯誤硬寫入 skill 的隱含 principle（去耦合驗收）。

**edges**：
- 驗證順序：先執行 principles 效果驗證，再執行隱含 principles 偵測，不得合併為單一掃描
- Principles 效果驗證步驟：
  Step 1：回溯建造過程中路由到的所有 lens edges
  Step 2：逐一確認效果存活——對每條 lens edge，問「這條 lens edge 的跨越視角，是否在產出 skill 的
    commits / edges / oracle_decl 至少一欄中可辨識？」
    可辨識 → 通過；不可辨識 → 回溯補入對應 skill 欄位；確認無關則不計入
  Step 3：判斷是否寫入 ## Lens Edges Used：
    設計工具（compile-wop / skill-creator-wop / wop-modifier）→ 寫入 ## Lens Edges Used
    執行技能（其他所有 -wop skill）→ 跳過；lens 效果已透過三欄位燒入，設計工具層統一負責追蹤
- 非可導性判斷義務（mec×cmt + app×arc）：
  判斷某條 edge 是否已在 principles 中成立時，須在輸出屬性層級進行——
  若 principles 能導出相同的輸出屬性（即使通過不同機制），此 edge 不構成 principles 缺口；
  「此內容語言複雜」「此 edge 描述詳細」等表面特徵不得作為非可導性的依據
- 隱含 Principles 偵測步驟：
  Step 1：掃描產出 skill 的所有 edges 與 commits，問「此保護標準是否已在現有 principles 中顯式成立？」
    已成立 → 跳過；未成立 → 列為隱含 principles 候選
  Step 2：向 user 確認候選：「此 [edge/commit] 保護的標準尚未在 WOP 系統成文：[內容]
    可能的 principles 表達：[翻譯為邊界型表達]；要提升為 WOP principles 層嗎？」
    是 → 呼叫 wop-modifier 建立或補入（wop-modifier 仍須回 user 確認具體措辭）
    否 → 保留為 skill-local 約束
  Step 3：有新 principles 被加入時，呼叫 compile-wop（compile-wop 完成後才算本次執行完畢）
- 此 commit 的驗收以 user 確認為準，agent 的掃描結果不得自我宣告通過

**oracle**：
- 哪些隱含 principle 在形式上看似合法的 output property，但實際是方法論描述（只有 user 了解 skill 設計意圖後才能判斷）
- rework gap 識別的 oracle 分層：結構性 gap（tool oracle）vs 意圖語義 gap（user oracle），不得混用
- edge 保護的標準是否已在 WOP principles 中成立（agent 掃描為 tool oracle，升格判斷為 user oracle）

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
- 此 commit 必須按序在 Commit 6 之後執行，不得提前或與 Commit 6 合併
- 完整性終止為迭代退出條件（四個問題均為「是」才退出），不是清單勾核
- 發現任一問題 → 識別對應缺口所在 commit，路由回該 commit 補完，再重新執行 Commit 6
- rework gap 識別的 oracle 分層（rew×ora）：
  結構性 gap（格式錯誤、元素缺失）→ agent 可自行診斷（tool oracle）
  意圖語義 gap（「此 property 是否真正覆蓋 user 意圖的核心屬性？」）→ user oracle，必須升格確認
  不得以 tool oracle 流程處理意圖語義 gap——此為最常見的 oracle 混用點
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
讀入 lens 前置義務
  → 讀入 lens/SKILL.md 必須是 Commit 0 的第一個動作，先於所有 domain 探索
  → lens 跨越視角是設計判斷的前提框架，不是執行中的查找表

建造序列約束
  → Commit 0（探索充分性確認）完成後，才可進入 Commit 1
  → Commit 1（framing + 架構類型）確認後，才可進入 Commit 2
  → Commit 2（7層識別全部確認）完成後，才可進入 Commit 3
  → Commit 3（所有 commit 雙測試通過）完成後，才可進入 Commit 4（SC skill）或直接 Commit 5
  → Commit 5 完成後，才可進入 Commit 6；Commit 6 完成後，才可進入 Commit 7
  → 各 commit 序列不得亂序或跳過；Commit 6 和 Commit 7 必須按序執行

相容性衝突
  → 幾何設計型 + 保存型組合：指定形狀約束可能要求削減輸入中需保存的屬性
    發現衝突 → 必須向 user 呈現衝突點，由 user 確認哪個優先
  → 數學保證型 + 知識提取型組合：邏輯窮盡覆蓋所有情況，但樣本可能不含極端情況
    需明確哪個類型優先，向 user 確認

持久化輸出
  → 產出的 skill 若含持久化輸出操作（覆蓋現有文件），Edges 中必須加入 ratchet 對照步驟：
    新版本必須在品質維度上明確優於現有版本；比對維度必須顯式列出，不得以整體印象替代

操作範圍
  → skill-creator-wop 僅限操作目錄名稱不以 -principles 結尾的 skill
  → 目錄名稱以 -principles 結尾 → 立即停止並改用 wop-modifier
```

---

## 輕量模式（temp=true）

由 proxy-wop 呼叫時使用。產出四欄位 temp skill，保留核心結構保證，省略耗時驗證階段。

**保留（仍執行）：**
- Commit 1：Framing + 架構類型確認
- Commit 2：6 層層次枚舉（完整走完，每層有顯式結論）
- Commit 3：Commit 定義（含雙測試：可觀察性測試 + 路徑獨立性測試）
- Commit 5 中 Oracle Decl 定義 + Edges 定義部分
- Oracle 批次化義務（無法推導的問題合併為單一互動向 user 確認）

**省略（標記為 temp / unverified）：**
- Commit 0：Domain 探索改為 think-wop 單輪識別（不窮盡），結果直接進入 Commit 1
- Commit 4：Context 乾淨確認
- Commit 6：Principles 效果驗證 + 隱含 Principles 偵測
- Commit 7：完整性終止驗收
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
- applicability-principles × architecture-principles — Commit 6 非可導性判斷須基於任務性質而非表面特徵
- commit-principles × harness-principles — 執行路徑型 commit 與查找表命題同構：以此診斷識別路徑型 commit 草稿
- commit-principles × oracle-principles — commit 雙測試在 oracle 域不對稱：可觀察性測試 tool oracle，屬性正確性 user oracle
- invariance-principles × oracle-principles — 路徑獨立性測試中「有效路徑界定」屬 user oracle，一致性測試屬 tool oracle
- applicability-principles × abstraction-principles — 表面特徵 applicability 失效與 commit 例外條款回應具有共同根因聯合診斷
- abstraction-principles × commit-principles — commit 例外條款是 commit 領域的抽象失效症狀，需尋找更一般性輸出屬性
- mechanism-derivability-principles × commit-principles — 非可導性須在輸出屬性層級確立，而非執行路徑層級
- mechanism-derivability-principles × invariance-principles — 機制的獨特輸出必須是路徑獨立不變量，不得是路徑特定行為
- commit-structure-principles × architecture-principles — Commit 3 七元素結構義務與 architecture 四欄位是加法關係；architecture 確保 commits 欄位存在，commit-structure 確保每個項目具備七元素規格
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
