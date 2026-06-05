---
name: skill-creator-wop
description: >
  從 user 意圖出發，完成 domain 探索（正式探索或從現有對話 context 萃取），引導建立 WOP 合規的 skill。
  核心能力：domain 探索（think-wop + coverage-wop 收斂迴圈）、對話 context 萃取、不變量對象識別、
  方法型語言攔截、commits 雙測試驗證、7層16結構類型識別、principles 效果驗證。
  觸發方式：建立新 skill。
---

# skill-creator-wop

## 16種結構類型速查

Commit 2 執行時逐層對照，勿略過。

### 橫跨層
**數學保證型**：輸出在邏輯上窮盡某個結構的所有情況（補集律）。失效 = 存在未被覆蓋的邏輯情境。

### 元層次
**原則約束型**：輸出中不得出現[失效模式F]；F 可以是任意類型（邏輯/形狀/連結/序列/語義）。覆蓋所有層次的負向排除。

### 形狀層
**幾何設計型**：輸出必須具備設計者宣告的空間結構S，改變形狀即算失敗。**含 per-element 結構規格**（每個[類型X元素]的內部結構/內部序列）。
**漸進型**：輸出元素E₁...Eₙ在屬性A上必須單調遞增/遞減，不得中途逆轉。**亦含元素間連結屬性的漸進軌跡**。

### 覆蓋層
**領域分割型**：輸出覆蓋所有正交子域，每個子域至少有代表。
**序列完整型**：輸出必須按序通過S₁→S₂→...→Sₙ，每個Sᵢ都必須出現。
**層次一致型**：每個層次N的元素必須可追溯到/可由層次N+1推導。
**對抗完整型**：輸出必須以最強形式呈現並回應所有挑戰[C₁...Cₙ]，不得略過任何一個。

### 連結層
**關係拓樸型**：輸出元素必須形成宣告的連結圖，每條聲明的邊必須存在。
**共振回聲型**：位置P₁的元素E₁必須在位置P₂以[變形規則R]回應。

### 內容層
**知識提取型**：輸出元素必須體現從樣本中提取的規律模式。
**保存型**：轉化過程中必須保留屬性P（P可以是：語義內容/輸出形狀/元素間關係結構/時序順序/邏輯完備性/數量屬性）。覆蓋所有層次的跨變換保存。

### 計量層
計量層的「元素」包含任意粒度：成分/子元素/連結邊；整體輸出的全域計量（如字數上限）亦屬計量層。

**量化閾值型**：輸出必須包含至少N個[類型X元素]。
**量化上界型**：輸出包含的[類型X元素]不得超過N個。
**量化比例型**：輸出中[成分A]與[成分B]比例必須滿足條件R。
**分散計量型**：每個[類型X元素]必須**各自**包含至少M個[類型Y子元素]（∀x：≥M）。與量化閾值型的根本區別：∃≥N（集合層面）vs. ∀x：≥M（個體層面），數量集中不達標。

---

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

skill-creator-wop 有 9 個執行階段，各階段有明確的狀態輸入/輸出依賴——domain 探索結果前置鎖定、framing 前置於 commit 定義、結構類型識別前置於 commit 草稿、不變量完整性掃描前置於 context 驗收，屬 Sequential Chain。

---

### Commit 0：Domain 探索

**intent**：目標 skill 所在 domain 的目錄結構已被耗盡讀取，並存在顯式的探索終止確認——無論 agent 對 domain 的既有知識程度，此屬性必須從實際讀取目錄取得，不因「已知」而豁免。

**edges**：
- 讀入 lens/SKILL.md 全文必須是此 commit 的第一個動作（lens 跨越視角是後續所有設計判斷的前提框架）
- 探索範圍：讀取 `/.claude/skills/` 下目標 domain 名稱的整個目錄樹，不可只讀單一文件
- 路由決策（讀完目錄樹後執行）：
  - 若當前 session context 包含對此 domain 的豐富討論（高價值方向、設計約束、考量均已在對話中顯式耗盡）
    → 對話萃取路徑：從 context 識別並結構化 domain 知識，形成等效於正式探索的結構化摘要；
      不另行呼叫 think-wop；「已知」不等於「對話中已耗盡」——需顯式引用 context 段落
  - 否 → 正式探索路徑：think-wop + coverage-wop 收斂迴圈：
      - Step 1：以「[domain] 有哪些重要的設計方向與結構約束？」呼叫 think-wop 深探
      - Step 2：以當前累積的 domain 知識為 context，呼叫 coverage-wop 掃描缺口維度
      - Step 3：coverage-wop 識別出未覆蓋方向（Δ≠∅）→ 以缺口為問題補充後回到 Step 1
      - Step 4：coverage-wop 無新方向（Δ=∅）→ 探索收斂（宣告依賴型完整性）
- 充分性確認為 user oracle（兩條路徑均須顯式確認）：
  「以下是 domain 探索結果：[摘要]。這個結果充分到可以開始定義 commits 嗎？」
  若 user 確認不充分 → 補充探索（延伸讀取目錄 / 重新呼叫探索工具）→ 再次向 user 確認；循環直至充分
- 探索輸出必須以結構化方式呈現（文件清單 + 每個文件的功能標記 + domain 知識摘要），不接受「已知」的替代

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

**intent**：skill 的 framing 已確認——操作範疇邊界、架構類型（Sequential Chain vs Output Property）、完整性終止條件均已獲得 user 明確確認，且不包含任何 user 未確認的邊界宣告。

**edges**：
- Framing 必須在任何 commit 定義前完成，此確認不得與 Commit 2 合併
- 從 user 原始描述萃取意圖，agent 生成 framing 草稿並向 user 確認以下兩個問題（按序）：
  1. 「這個 skill 的 commits 是對什麼執行路徑範疇宣告路徑獨立的？」（確認 framing 邊界）
  2. 架構類型識別（三步路由）：
     Step 1：「執行次數是否在設計時確定（固定）？」
       固定次數 → Step 2a
       可變次數（由退出條件決定）→ Step 2b

     Step 2a（固定次數）：「各 commit 之間是否有狀態輸入/輸出依賴？」
       無依賴 → Output Property (OP)：每個 commit = 一條輸出不變量宣告，output-compression / context-requirements 為 N/A
                 OP 適用於操作同質（各 commit 為同類型不變量）與異質（各 commit 性質不同但互相獨立）兩種情形
                 若所有 commit 操作類型相同（同質），通常折疊為單一 OP commit + 分散計量型結構類型
       有依賴 → Sequential Chain (SC)：每個 commit = 一個執行階段，含 output-compression 和 context-requirements
                 設計動機：rework 能定位到具體失效階段精確修復（rew×arc）
                 若各階段操作類型相同（同質，如「N 次精練」），仍以 SC 設計（固定次數不得誤路由至 Iterator）；
                   Iterator 是次數可變的；固定 N 次同質鏈是 SC 的合法子情形

     Step 2b（可變次數）：「各次執行之間是否有狀態依賴？」
       無依賴 → Step 3b：「每次執行的操作類型是否相同（同質）？」
           同質 → 動態屬性擴張型 (DynProp)：每個 commit = 執行時新發現的同類型獨立不變量宣告（同 OP，但 commit 集合可變）
                   退出條件：「無新屬性被發現」（枚舉依賴型強度，必須在 completeness-termination 中顯式標示）
                   output-compression / context-requirements 為 N/A
           異質 → 動態無狀態分支型 (DynBranch)：每個 commit = 執行時獨立決定（不依賴前次輸出）需要執行的異質操作
                   結構特徵：每次路由依據原始輸入，不消費前次執行輸出；各操作之間無資料流
                   退出條件：「無新操作類型需要執行」（枚舉依賴型強度，必須在 completeness-termination 中顯式標示）
                   與 CondBranch 的差別：CondBranch 每次路由依賴前次輸出狀態；DynBranch 每次路由獨立
                   output-compression / context-requirements 為 N/A
       有依賴 → Step 3：「每次執行的操作類型是否相同（同質）？」
           同質 → Iterator 型：commits 分為兩種——
                   (a) 迭代不變量（per-iteration）：每次迭代後，迭代狀態不變量 P_iter 成立
                       含 output-compression（當前累積狀態摘要）和 context-requirements（前次迭代 output-compression）
                   (b) 終止不變量（at-termination）：退出循環時 P_term 成立（如「無更多可識別項目」）
                       completeness-termination 必須標示：枚舉依賴型強度（「無更多」是感知邊界宣告，非結構保證）
                   Iterator 型累積語義追問（Iterator 確認後立即執行）：
                   「每輪執行產生的累積狀態（cumulative state）的更新語義是什麼？
                     加法累積（後輪只補充，不修正前輪）→ output-compression 設計保留完整 cumulative；
                       validation 需加入反向：後輪洞見與前輪洞見出現矛盾時如何處理？若設計假設矛盾不發生，
                       須在 edges 中顯式宣告此假設（後輪洞見絕不推翻前輪）並說明根據；
                       （義務根據：convergence-closure-principles §Iterator 型加法累積假設的顯式宣告義務）
                     可修正累積（後輪可更新或推翻前輪的特定項目）→ commits 設計必須同時包含修正/替換協議，
                       在 validation 中加入：後輪發現前輪項目失效時的識別方式與替換路徑」
           異質 → 條件分支鏈型 (CondBranch)：每次根據當前狀態路由到不同類型操作，commits 分為兩種——
                   (a) 路由不變量：「給定當前狀態，已選定適當操作類型，路由依據已記錄」
                       含 output-compression（路由決策 + 當前狀態摘要）和 context-requirements（前次路由 output-compression）
                   (b) 分支結果不變量：各可能操作類型的輸出不變量，以 OP commits 宣告
                   注意：若路由邏輯已在 edges 中完整表達，可不升格——判斷依據：路由決策本身是否是 skill 的核心不變量

     兩者可並存：先設計主架構類型 commits，再補充跨架段的輸出屬性 commits（品質宣告）
     Iterator + Sequential Chain 組合追問（組合確認後立即執行）：
     Sequential Chain 末段 commit 執行後，其輸出是否可能發現需要再次進入 Iterator 的新方向或殘差？
       若是 → commits 設計必須包含 chain→iterator 的顯式反饋路徑（說明什麼條件觸發、如何傳遞狀態）；
       若否 → 在 edges 中顯式宣告「chain 為不可逆終點，chain 輸出不觸發新的迭代」並說明根據
     結論記錄，作為 Commit 3 commit 設計的架構前提
- 操作範圍限制：若目標 skill 目錄名稱以 `-principles` 結尾，在此 commit 立即停止並告知 user 應改用 wop-modifier
- Framing 範疇邊界為 user oracle，不得由 agent 單方面宣告
- 若 user 確認 framing 不符（操作範疇邊界有誤 / 架構類型識別錯誤 / 終止條件描述不準）
  → 修正對應部分 → 重新向 user 確認；循環直至確認

**oracle**：
- user 實際意圖與 agent 萃取出的 framing 之間的落差（agent 從描述推測，最終判斷在 user）
**validation**：
- 正向：user 已對 framing（含操作範疇邊界 + 架構類型 + 完整性終止條件）明確表示確認
- 反向：若 framing 僅由 agent 宣告未經 user 確認、或架構類型未確定，則此 commit 未通過

**completeness-termination**：Framing 範疇邊界、架構類型（SC / OP / Iterator / CondBranch / DynProp / DynBranch）、與完整性終止條件是否已獲 user 明確確認？

**output-compression**：`framing:[操作範疇一句話] arch:[SC|OP|Iterator|CondBranch|DynProp|DynBranch] termination:[終止條件問題形式] confirmed:true`

**context-requirements**：Commit 0 output-compression（domain 目錄結構 + 文件功能標記）

---

### Commit 2：7 層結構類型識別

**intent**：針對目標 skill 的每一層失效風險，按 7 層層次優先序由上至下完成顯式識別結論——每層或有對應的結構類型保護需求，或有顯式記錄「不適用」及理由；無任何層被隱式跳過。

**edges**：
- 7 層識別必須按優先序由上至下進行，不得亂序或跳層；以 Commit 0 探索結果為背景逐層問 user：
  - 橫跨層（數學保證型）：「輸出是否需要在邏輯上覆蓋某個結構的所有情況？有沒有情境被允許遺漏就算失敗？」
  - 元層次（原則約束型）：「有沒有某種輸出模式，一旦出現就算完全失敗，不論其他部分多好？」
  - 形狀層（幾何設計型 / 漸進型）：「輸出是否需要具備特定的形狀、比例、節奏或結構？改變形狀，輸出就算壞了？」 → 追問1（漸進型）：「輸出元素在某個屬性上是否需要單調遞增或遞減？逆轉了就算壞了？」→ 追問2（幾何設計型 per-element）：「每個[類型X元素]是否需要具備特定的內部結構或內部序列？某個元素內部結構壞了，整個輸出就算失敗？」
  - 覆蓋層（領域分割型 / 序列完整型 / 層次一致型 / 對抗完整型）：「輸出是否需要覆蓋所有特定維度？是否有必須遵循的狀態序列？是否有跨層次的垂直一致性要求？」 → 追問：「是否有必須正面應對的對立觀點或挑戰集？少應對一個就算失敗？」
  - 連結層（關係拓樸型 / 共振回聲型）：「輸出元素之間是否需要特定的連結關係？特定位置是否需要與另一個位置呼應？」
  - 內容層（知識提取型 / 保存型）：「輸出是否需要從樣本中提取規律？是否需要保存輸入的某個屬性不得丟失？」
  - 計量層（量化閾值型 / 量化上界型 / 量化比例型 / 分散計量型）：「輸出是否需要至少 N 個某類元素？數量不夠是否算失敗？」 → 追問：「是否有不得超過 N 個的上界限制？輸出成分之間是否需要滿足特定比例？每個[類型X元素]是否需要各自包含至少M個子元素（而非只要總量達標）？」
- 每層必須有顯式結論（有獨立失效風險 + 類型 / 不適用 + 理由），沉默不等於不適用
- 候選結構類型推斷為 tool oracle，哪個最貼近意圖為 user oracle——每層識別結果需 user 確認

**oracle**：
- 哪個結構類型最貼近 user 在該層的實際意圖（agent 只能推薦候選，最終判斷在 user）
- 某層看似「不適用」但實際上有 user 未說明的隱含失效風險（agent 的感知盲區）

**validation**：
- 正向：7 層（含計量層）均有顯式結論（含「不適用」層的理由記錄）；每層 user 已確認
- 反向：若任意層的結論為隱式（靠 agent 自行判斷而無 user 確認），或某層結論缺失，則此 commit 未通過

**completeness-termination**：7 層是否均有 user 確認的顯式結論（包含「不適用」層的理由）？

**output-compression**：`L1:[類型|N/A:理由] L2:[..] L3:[..] L4:[..] L5:[..] L6:[..] L7:[..] to_write:[需寫出 commit 的層清單]`

**context-requirements**：Commit 1 output-compression（framing 邊界 + arch + 完整性終止條件）；本文件「16種結構類型速查」（各類型承諾與覆蓋範疇）

---

### Commit 3：Commit 草稿與雙測試通過

**intent**：針對 Commit 2 確認的每個結構類型，所有對應的 commit 草稿均已通過雙測試（可觀察性測試 + 路徑獨立性測試），且每條 commit 的七元素結構齊備；不包含任何 user 未確認的設計規格。

**edges**：
- 每條 commit 的達成遵循迭代循環：draft → 雙測試 → 若任一失敗 → 識別具體缺口（以下分類）→ 修正 → 重新測試；
  若 user 確認意圖未正確捕捉 → 修正 intent 或結構類型歸屬 → 重新確認；直至通過且 user 確認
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
  - oracle：此 commit 的感知缺口（槽位存在 ≠ 內容正確識別了 user oracle 缺口；cs×ora）；
    感知邊界已由 completeness-termination 強度標示捕捉的不確定性，不屬於此槽位——
    強度標示已向 user 透明化該限制，無需另行向 user 確認；
    oracle 槽位只收錄需要 user 提供資訊才能解決的缺口
  - validation：驗收機制設計為雙向——正向識別通過 + 反向識別失敗（防止偽滿足態）；單向不得定稿（cs×val）
  - completeness-termination：必須為迭代退出條件（「property 是否成立？」），不得為步驟清單（cs×rew）；
    設計後追問：「走完所有設計步驟後，仍可對『property 是否成立？』答否嗎？」
    能答「否」→ 合法退出條件；不能 → 已退化為清單，必須重設計（rew×int）；
    有品質要求的 commit 必須設計入迭代循環（生成→評估→重寫），completeness-termination 是迭代出口——
      回答「否」時迭代繼續，不得以步驟完成替代 property 滿足（rew×int）；
    completeness-termination 宣告須標示完整性強度（cs×com）：枚舉依賴型 / 宣告依賴型 / 結構保證型；
    若此 commit 涉及枚舉操作且存在感知域不重疊的外部補全工具 →
      completeness-termination 可升格標示宣告依賴型（收斂迴圈升格，工具無新增即收斂）
    枚舉依賴型操作化義務（標示枚舉依賴型後立即追問）：
    「agent 判斷『無更多可識別項目』的依據是什麼？
      新增 vs 重述的可觀察區別已定義（如：命題與現有集合不同構、方向的結構邏輯不被現有清單涵蓋）
        → 將此可觀察標準顯式寫入 completeness-termination 問題句或 edges；
      無可觀察區別定義（依賴 agent 感知印象）→ 在 oracle_decl 標記此判斷為感知邊界缺口」
  - output-compression：若 arch 為有狀態依賴型（SC / Iterator / CondBranch），必須為壓縮格式（~100 chars），非完整執行歷史（rew×arc Invariant B）；
    若 arch 為無依賴型（OP / DynProp / DynBranch），標記 N/A 並說明原因
  - context-requirements：若 arch 為有狀態依賴型（SC / Iterator / CondBranch），顯式列出從前序 commit 接收的具體依賴，不得依賴 context 殘留；
    若 arch 為無依賴型（OP / DynProp / DynBranch），標記 N/A
- 委派子技能追問（commits 中存在委派調用時立即執行）：
  若某條 commit 的執行機制包含委派給子技能（sub-skill / 外部工具），必須追問：
  「外層 skill 的 context 約束（如探索框架、目標前提、格式要求）如何傳遞給子技能？
    子技能以外層約束為前提執行（約束介面已定義）→ 在該 commit 的 edges 中顯式記錄約束介面規格
      （傳入哪些約束、子技能輸出被哪些外層條件過濾或格式化）；
    子技能獨立執行，不受外層 context 約束（委派為黑盒）→ 在 oracle_decl 中標記：
      子技能的輸出可能不滿足外層框架要求，屬外層無法保證的結構性缺口」
- 域枚舉閾值義務（commits 中存在開放域方向枚舉時立即執行）：
  若某條 commit 的執行涉及從開放域中枚舉「高價值方向」或「相關項目」，必須追問：
  「什麼可觀察標準判斷某個方向為高價值或相關？
    標準已定義（如：結構邏輯不被現有清單涵蓋、對輸出有可區分影響）→ 寫入 edges；
    標準未定義（純粹依賴 agent 感知判斷）→ 在 oracle_decl 標記：
      此枚舉的高價值判斷為感知邊界缺口，存在漏掉有效方向的結構性風險」
- per-element 輸出密度義務（commits 中存在 per-element 輸出結構時立即執行）：
  若某條 commit 的輸出要求每個 [類型X] 各自對應一個段落或區塊，必須追問：
  「每個段落/區塊的最低內容密度是什麼？
    有可觀察最低標準（如：每段必須展開該類型X的結構邏輯、不可以單句或條列取代散文展開）
      → 寫入 edges；
    無最低標準（段落深度無要求）→ 在 oracle_decl 或 edges 中顯式宣告：
      per-element 結構的段落深度可能與探索深度不成比例，為已知設計風險」
- 機制輸出的不變量必須是路徑獨立屬性（mec×inv）：
  「此機制在此特定執行路徑下產出 X」→ 路徑特定行為，非不變量，不得寫入 commits
- commit 完整性義務（cmt×int）：
  所有 commit 確認後，stated intent 中有核心成分沒有對應 commit 保護 → 設計缺口，須補完
- 主類型宣告：所有 commit 確認後，問「以上 commits 中，主類型是 [X]，補充類型是 [Y,Z]，確認嗎？」

**oracle**：
- 每條 commit 是否正確捕捉 user 意圖（agent 確信程度不影響確認義務）
- 路徑獨立性測試中有效路徑的界定：agent 測試為 tool oracle，路徑是否夠代表性為 user oracle（inv×ora）
- 描述屬於 output property 還是 execution path：agent 識別候選，user 最終確認
- 七元素中 oracle / validation / completeness-termination 的內容有效性（cs×ora）

**validation**：
- 正向：每條 commit 均有可觀察性測試結果 + 路徑獨立性測試（路徑代表性 user 確認）+ 七元素齊備 + user 確認意圖捕捉正確
- 反向：若任一 commit 只有 agent 自行確認、僅通過一個測試、七元素不齊備、completeness-termination 為步驟清單、或 validation 為單向設計，則此 commit 未通過

**completeness-termination**：所有結構類型對應的 commit 是否均已通過雙測試、七元素齊備且 user 確認意圖捕捉正確？

**output-compression**：`passed:[commit 名稱清單] summaries:[每條 commit 的 intent 一句話] arch:[SC|OP|Iterator|CondBranch|DynProp]`

**context-requirements**：Commit 2 output-compression（layer_results + to_write）；Commit 1 output-compression（framing 邊界 + arch，用以判斷 commit 是否越界及適用哪種 commit 設計）

---

### Commit 4：不變量完整性掃描（coverage-wop）

**intent**：對 Commit 3 草擬的所有 commits，通過 coverage-wop 確認不變量空間已完整——不存在因維度組合遺漏而產生的設計缺口；coverage-wop 識別的所有 GAP/Partial 格子均已對應到新 commit 或附有 user 確認的不適用理由。

**edges**：
- 呼叫 /coverage-wop，以任務描述 + Commit 2 七層識別結論 + Commit 3 已草擬的 commits 作為討論 context
- coverage-wop 執行完整三個 commits（維度識別確認 → 矩陣枚舉評估 → 缺漏輸出）
- coverage-wop 識別的每個 GAP/Partial 格子必須在本 commit 內顯式處理：
  - 確認為真實缺口 → 回到 Commit 3 補入對應 commit，再重新執行本 commit
  - 確認為不適用 → 附理由記錄為「不可能格子」（user 確認排除理由）
- 本 commit 的執行結構是收斂迴圈：
    agent 提交目前 commits 清單 → coverage-wop 掃描補全差集 Δ
    → 若 Δ≠∅ 則補入 commits 後重新執行 → 直到 Δ=∅（coverage-wop 無新 GAP）
  完整性強度：宣告依賴型（coverage-wop 無新增時，在 agent + coverage-wop 聯合感知邊界內完整）
- coverage-wop 的「維度集合完整性確認」屬 user oracle，不得由 agent 自行宣告完整
- 不得在 coverage-wop 未完成前繼續執行後續 commits

**oracle**：
- coverage-wop 識別的維度是否完整涵蓋了此 skill 的不變量空間（agent 識別維度，user 確認完整性）
- 某 GAP 格子是否真實需要新 commit，還是現有 commits 的語義範疇已隱含覆蓋（user oracle）

**validation**：
- 正向：coverage-wop 三個 commits 均已完成；所有 GAP/Partial 格子均有顯式處理結論（補入新 commit 或附排除理由）；user 確認不變量空間完整
- 反向：若 coverage-wop 中途中止、有 GAP 格子未顯式處理、或 user 未確認不變量空間完整，則此 commit 未通過

**completeness-termination**：coverage-wop 所有 GAP/Partial 格子是否均已處理（補 commit 或附排除理由），且 user 確認不變量空間完整？（宣告依賴型：coverage-wop 無新 GAP 時，在 agent + coverage-wop 聯合感知邊界內完整）

**output-compression**：`coverage_dims:[維度清單] gaps_found:[N] gaps_resolved:[N] new_commits:[清單或none] user_confirmed:true`

**context-requirements**：Commit 3 output-compression（passed commits 清單）；Commit 2 output-compression（layer_results，作為 coverage-wop 的主要 context）

---

### Commit 5：Context 乾淨確認（有狀態依賴架構專用）

**intent**：所有「有狀態依賴」架構類型（Sequential Chain / Iterator型 / 條件分支鏈型）commits 的狀態傳遞路徑已完全顯式化——每個 commit 的 output-compression 均為壓縮格式（~100 chars），每個 commit 的 context-requirements 均顯式指向前序 commit 的 output-compression，不存在任何依賴隱性 context 殘留的 commit。Output Property / 動態屬性擴張型 skill 標記此 commit 為 N/A 跳過。

**edges**：
- 僅在 Commit 1 確認為「有狀態依賴」架構類型（SC / Iterator / CondBranch）時執行；OP / DynProp skill 標記此 commit 為 N/A 並跳過
- 驗收範圍：Commits 0-3 的所有 output-compression 和 context-requirements 槽位
- output-compression 不合法形式：「前序所有輸出的摘要」「完整執行歷史」等全量描述（違反 rew×arc Invariant B）
- context-requirements 不合法形式：「當前 context 應包含 X」而未顯式引用前序 output-compression
- 發現不合法 → 必須回到對應 commit 重新設計，再重新執行此 commit 驗收
- 逐 commit 逐一驗收，不得批量宣告通過

**oracle**：
- 某個 output-compression 的壓縮是否「足夠」讓下游在全新 context 中還原所需狀態：agent 初步判斷（tool oracle），充分性最終確認屬 user oracle

**validation**：
- 正向：所有有狀態依賴架構的 commits 的 output-compression 均為壓縮格式（~100 chars）；所有 context-requirements 均顯式引用前序 commit 的 output-compression，無隱性依賴
- 反向：若任意 commit 的 output-compression 為完整歷史敘述，或任意 context-requirements 以「context 中應有」取代顯式引用，則此 commit 未通過

**completeness-termination**：Commits 0-3 的所有 output-compression 是否均為壓縮格式，且所有 context-requirements 是否均顯式指向前序 output-compression？

**output-compression**：`context_clean:[verified|gaps:[違規 commit 清單]] commits_verified:[數量] confirmed:true`

**context-requirements**：Commit 3 output-compression（passed：確認哪些 commits 已完成定義，其 output-compression 需進入驗收範圍）；Commit 4 output-compression（new_commits，確認 coverage-wop 後補入的 commits 也納入驗收範圍）

---

### Commit 6：四欄位組裝與 Oracle Decl / Edges 定義

**intent**：skill 文件具備四個完整欄位（intent、oracle_decl、commits、edges），且 Oracle Decl 與 Edges 欄位已定義完整——Oracle Decl 涵蓋所有 agent 結構性感知不到的 user oracle 缺口，Edges 包含所有跨 commit 的執行約束；不存在任何欄位缺失或已路由 lens edge 無對應保護的空洞。

**edges**：
- Oracle Decl 定義：
  候選提示：framing 中的歧義 / 涉及 user 判斷的面向 / commit 正確性只有 user 能驗收的部分；
  向 user 確認 oracle 邊界後，寫入 oracle_decl 欄位；
  oracle 槽位存在不等於正確識別了 user oracle 缺口（cs×ora）——每條 oracle 需 user 確認措辭；
  感知邊界已由 completeness-termination 強度標示捕捉的項目，不屬於 Oracle Decl——
    強度標示已向 user 透明化此限制，agent 無需 user 提供資訊即可繼續執行；
    Oracle Decl 只收錄：agent 結構性感知不到、且需要 user 提供資訊才能解決的缺口
    （如：子技能可用性、領域外知識、user 的精度要求或意圖判斷）
- Edges 定義：
  整合所有跨 commit 的執行約束，向 user 確認後組入欄位；
  若 skill 有持久化輸出 → 確認 ratchet 對照步驟已加入 edges
- Lens 效果可辨識性驗證：agent 掃描已路由的 lens edges，逐條確認在 skill 文件中是否有對應保護；
  掃描為 tool oracle，是否已成立為 user oracle；
  若某 lens edge 無對應保護 → 補入對應欄位 → 重新確認此 edge 效果已可辨識，再繼續下一條
- 四欄位缺任一，此 commit 未通過——不接受「先輸出部分再補完」
- Commits 欄位起首必須以固定格式顯式宣告主類型
- 所有 output property commits 之間必須為 AND 語義，不接受 OR 或優先序語義

**oracle**：
- Lens edge 是否已在 WOP principles 中成立：agent 掃描為 tool oracle，升格判斷為 user oracle
- 四欄位組合後是否有隱含的設計缺口（整體感知盲區，不歸屬於任何單一 commit）

**validation**：
- 正向：四欄位齊全；Commits 欄位起首有主類型宣告；Oracle Decl 已獲 user 確認邊界；Edges 已獲 user 確認；每條已路由 lens edge 均在文件中可辨識
- 反向：若任一欄位缺失、主類型未宣告、oracle 邊界未 user 確認、或有任一 lens edge 在文件中無對應保護，則此 commit 未通過

**completeness-termination**：四欄位是否齊全，Oracle Decl 與 Edges 是否已獲 user 確認，且所有已路由 lens edge 的效果在文件中是否均可辨識？

**output-compression**：`fields:intent✓ oracle_decl✓ commits✓ edges✓ main_type:[類型] lens_verified:[通過|gaps:[清單]]`

**context-requirements**：Commit 3 output-compression（passed + summaries + arch）；Commit 4 output-compression（new_commits，coverage-wop 補入的 commits）；Commit 5 output-compression（context_clean，確認有狀態依賴架構的狀態傳遞已驗收）；Commit 1 output-compression（framing 邊界）

---

### Commit 7：Principles 效果驗證

**intent**：skill 文件中已寫入的每條保護，其對應的 principle 效果已可在 commits / edges 中辨識；且 skill 中未出現任何理應由 principles 表達但被錯誤硬寫入的隱含 principle。

**edges**：
- 驗證順序：先執行 principles 效果驗證，再執行隱含 principles 偵測，不得合併為單一掃描
- Principles 效果驗證步驟：
  Step 1：回溯建造過程中路由到的所有 lens edges
  Step 2：逐一確認效果存活——對每條 lens edge，問「這條 lens edge 的跨越視角，是否在產出 skill 的
    commits / edges / oracle_decl 至少一欄中可辨識？」
    可辨識 → 通過；不可辨識 → 回溯補入對應 skill 欄位 → 重新確認此 edge 效果已可辨識，再繼續下一條；確認無關則不計入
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
- **Lens Routing Manifest 生成**（隱含 principles 偵測完成後執行）：
  逐 commit/phase，識別哪些 lens edge IDs（形如 `[A-principles × B-principles]`）直接約束此 commit 的操作正確性或輸出不變量
  判斷標準：「移除此 edge 的跨越視角，此 commit 的操作或輸出不變量宣告是否出現結構性空洞？」
  是 → 此 edge 對此 commit 相關；否 → 不列入
  此判斷屬 tool oracle（agent 依 edge 語義判斷），不需 user 確認
  將結果寫入 skill 文件新段落 `## Lens Routing`，格式：
    `[commit名稱 / Phase N]: [edge_ID_1], [edge_ID_2], ...`
    無相關 edge 的 commit → 記錄 `none`
  若整體 skill 所有 commit 均為 none → 在段落內加注：「此 skill 不依賴 lens；執行時跳過 lens assembly 步驟」
- 效果驗證以 user 確認為準，agent 的掃描結果不得自我宣告通過

**oracle**：
- 哪些隱含 principle 在形式上看似合法的 output property，但實際是方法論描述（只有 user 了解 skill 設計意圖後才能判斷）
- edge 保護的標準是否已在 WOP principles 中成立（agent 掃描為 tool oracle，升格判斷為 user oracle）

**validation**：
- 正向：principles 效果驗證報告無有效覆蓋空洞；隱含 principles 偵測報告無未處理的硬寫 principle；Lens Routing Manifest 已寫入 skill 文件（含所有 commit 的 edge ID 清單或 none）；user 確認兩份報告
- 反向：若任一報告未完成、user 未確認、掃描結果由 agent 自我宣告通過、或 Lens Routing Manifest 未寫入，則此 commit 未通過

**completeness-termination**：principles 效果驗證與隱含 principles 偵測兩份報告是否均已完成且 user 確認？Lens Routing Manifest 是否已寫入 skill 文件？

**output-compression**：`principles_coverage:verified|gaps:[清單] implicit_found:none|[清單] lens_routing:written remediation:[修復動作] confirmed:true`

**context-requirements**：Commit 6 output-compression（四欄位狀態）；Commit 0 output-compression（principles_coverage，用以對照）

---

### Commit 8：完整性終止驗收

**intent**：產出的 skill 讓 user 看完後能認出自己的原始意圖，每條 commit 對應 user 確認的結構類型與不變量對象，不包含任何 user 沒確認過的設計規格，且建造中路由到的每條 lens edge 效果在 skill 內容中可辨識。

**edges**：
- 此 commit 必須按序在 Commit 6 之後執行，不得提前或與 Commit 6 合併
- 完整性終止為迭代退出條件（四個問題均為「是」才退出），不是清單勾核
- 發現任一問題 → 識別對應缺口所在 commit，路由回該 commit 補完，再重新執行 Commit 6
- rework gap 識別的 oracle 分層（rew×ora）：
  結構性 gap（格式錯誤、元素缺失）→ agent 可自行診斷（tool oracle）
  意圖語義 gap（「此 property 是否真正覆蓋 user 意圖的核心屬性？」）→ user oracle，必須升格確認
  不得以 tool oracle 流程處理意圖語義 gap——此為最常見的 oracle 混用點
- **基礎建設工具分類義務**：若此 skill 屬於基礎建設工具（直接呼叫、不透過 ground-wop 的穩定性優先工具），
  在終止前必須同步更新兩處：
  1. `.claude/skills/wop/SKILL.md` 的基礎建設工具清單
  2. `.claude/scripts/wop-submit.sh` 的 hook rule 2 排除清單
  漏更新任一處將導致新工具被 ground-wop 代理執行，違反基礎建設穩定性前提。
  判斷依據：此 skill 的 commits 本身是規格（而非 B-source 默認值），且穩定性優先於 context-grounded 可變性。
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

**context-requirements**：Commit 7 output-compression；Commit 6 output-compression（四欄位狀態）；Commit 1 output-compression（framing 邊界）；Commit 3 output-compression（每條 commit 的 intent）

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
  → Commit 3（所有 commit 雙測試通過）完成後，才可進入 Commit 4（coverage-wop，所有架構類型均執行）
  → Commit 4（不變量空間完整確認）完成後，才可進入 Commit 5（有狀態依賴架構 skill）或直接 Commit 6
  → Commit 5 完成後，才可進入 Commit 6；Commit 6 完成後，才可進入 Commit 7；Commit 7 完成後，才可進入 Commit 8
  → 各 commit 序列不得亂序或跳過；Commit 6 和 Commit 7 必須按序執行

相容性衝突
  → 幾何設計型 + 保存型組合：指定形狀約束可能要求削減輸入中需保存的屬性
    發現衝突 → 必須向 user 呈現衝突點，由 user 確認哪個優先
  → 漸進型 + 幾何設計型組合：遞變方向性必須與整體形狀規格一致，否則形狀約束可能覆蓋漸進軌跡
    發現衝突 → 向 user 確認哪個約束優先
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
- Commit 2：7 層16種結構類型識別（完整走完，每層有顯式結論，對照本文「16種結構類型速查」）
- Commit 3：Commit 定義（含雙測試：可觀察性測試 + 路徑獨立性測試）
- Commit 6 中 Oracle Decl 定義 + Edges 定義部分
- Oracle 批次化義務（無法推導的問題合併為單一互動向 user 確認）

**省略（標記為 temp / unverified）：**
- Commit 0：Domain 探索改為 think-wop 單輪識別（不窮盡），結果直接進入 Commit 1
- Commit 4：不變量完整性掃描（coverage-wop）
- Commit 5：Context 乾淨確認
- Commit 7：Principles 效果驗證 + 隱含 Principles 偵測
- Commit 8：完整性終止驗收
- Fixed Examples

**輸出格式：**
以摘要形式呈現給 proxy-wop（core commits + 省略項目清單），
proxy-wop 再轉呈給 user 確認，確認後才作為執行規格。

---

## 精簡模式（非基礎建設 skill）

非基礎建設 skill 不需要完整七元素 commit 結構。地執行框架（exec graph、節點填充、驗收循環）由 ground-wop 在每次執行時動態生成，靜態 commits 退化為可選項。

### 觸發條件

在 Commit 1（framing 確認）後，若以下條件均成立，向 user 提示可採用精簡模式：
1. 非基礎建設工具（非 skill-creator-wop / think-wop / internal-think-wop / compile-wop / renovate-wop / coverage-wop / phase-preproc-wop 等）
2. User 確認 ground-wop 動態推導足以取代靜態 commit 規格

若採用精簡模式，**跳過 Commit 2（7 層識別）、Commit 3（commit 草稿）、Commit 4（coverage）、Commit 5（context 乾淨確認）**，直接執行 Commit 6（四欄位組裝）→ Commit 8（完整性終止驗收）。

### 精簡格式

```
# skill-name

## Intent
[一句話：此 skill 能做什麼，成功條件是什麼]

## Oracle Decl
[agent 結構性感知不到、需要 user 提供資訊才能解決的缺口]

## Edges
[領域特定執行義務（= 原 [A-commit-edges]）]
（可附 arch-type hint：「此任務型態預設 [SC / Iterator / OP] 型」）
```

完整七元素 commit 結構（intent/edges/oracle/validation/completeness-termination/output-compression/context-requirements）略——由 ground-wop 動態生成。

### 不可省略的欄位

| 欄位 | 不可省略的原因 |
|------|-------------|
| **Intent** | ground-wop Phase 3 的執行目標參照；省略則 Phase 3 只能從 elicit 推導，缺乏 domain 方向錨定 |
| **Oracle Decl** | agent 感知邊界無法從任務描述推導；省略則 ground-wop Phase 2 的 oracle 框架缺乏 domain 校正 |
| **Edges（領域特定執行義務）** | 這是 [A-commit-edges] 的核心價值——domain 知識型約束，動態推導無法可靠替代 |

### 何時仍需完整 commit 結構

- **基礎建設工具**：commits 本身即規格，不通過 ground-wop 執行，動態生成機制不適用
- **架構高度特定的任務**：如 explain-wop（六類讀者結構）——静態 arch-type 和 commit-edges 提供品質下限保障，防止動態推導退化為單一讀者路徑

