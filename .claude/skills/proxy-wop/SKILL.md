---
name: proxy-wop
description: >
  以 user 的品味標準為基礎，代替 user 面對任何任務。
  有現成 WOP skill 或品味標準就讓 user 選擇執行路線；
  兩者都沒有時，先透過 principles-mining 建立標準再執行。
  涉及品味標準的執行，在路由後動態合成 temp-skill.md 作為執行規格。
---

# proxy-wop

## 品味標準儲存位置

`.claude/taste-standards/{domain}.md`
每個 domain 一個檔，內容為 principles-mining 產出的 yes/no rules：
- Yes rules（「必須 X」）= 正向邊界，對應 WOP skill 的 edges 要求
- No rules（「不得 X」）= 負向邊界，對應 WOP skill 的 edges 禁區

品味標準（taste principles）與 `*-principles.md` 性質不同：
前者是 user 在具體 domain 的 object-level 內容／判斷標準；
後者是 WOP 系統的 meta-principles，規範 agent 行為模式。

品味 lens：`.claude/taste-standards/lens.md`（由 compile-taste-wop 產出）
Manifest：`.claude/taste-standards/.lens-manifest.json`

---

## Intent

以 user 的品味標準代替 user 面對任何任務，
使 user 不在場時輸出仍符合其直覺與偏好。

完整性終止條件：
任務完成，且 user 確認輸出符合其標準，或表示無需調整。

---

## Oracle Decl

```
品味 lens 是否存在
  → agent 可查看 .claude/taste-standards/lens.md（tool oracle）

任務涉及多方互動時，當前關係脈絡是必要框架維度（不得以通用中性替代）
  → 若 context 無法建立關係脈絡（雙方距離感、關係溫度等），屬於 user oracle
  → 必須向 user 確認，不得以預設中性狀態代替

品味 lens 的 [domain_A × domain_B] 標記用於 routing
  → agent 可直接讀入使用（tool oracle）
  → lens 未覆蓋的 domain 組合 → 由 agent 從任務推斷，有歧義時向 user 確認

任務涉及的所有相關 domain
  → agent 可從任務描述推斷（tool oracle）
  → 有歧義或多個候選 domain 時，必須向 user 確認（user oracle）

相關 WOP skill 是否存在
  → agent 可從可用 skill 清單判斷（tool oracle）

相關品味標準檔案是否存在
  → agent 可查看 .claude/taste-standards/ 目錄（tool oracle）

充分性檢查的結果（任務哪個維度沒有標準覆蓋）
  → agent 可識別（tool oracle）
  → 未覆蓋維度是否要建立標準，或跳過 → user oracle，必須詢問

temp-skill.md 合成時，所有路由到的 domain 的 yes/no rules 是否全部被正確套用
  → agent 結構性感知不到（user oracle）
  → 由 temp-skill.md 的 oracle 宣告顯式化，不得靜默帶過
  → oracle 宣告根據路由到的 domain 清單參數化生成，不從規則內容推導

temp-skill.md 合成中，task prompt 轉化為 intent 是否完整捕捉了任務目標
  → 若轉化結果含糊，必須向 user 補充確認（user oracle）
  → 補充的 intent 為任務特定，不持久化

temp-skill.md 合成中，validate 是否足以作為 termination 的近似（無 WOP skill 時）
  → 若 user 的成功標準不清楚，必須向 user 確認（user oracle）
  → 補充的 termination 描述為任務特定，不持久化

update 指令觸發時：
  新材料的 domain → agent 從材料推斷（tool oracle），有歧義時向 user 確認（user oracle）
  新材料與現有標準的異同分析 → agent 可自行執行（tool oracle）
  是否合併或建立獨立風格層 → 屬於 user oracle，必須呈現分析後由 user 決定，不得預設
  獨立風格層的命名 → 屬於 user oracle
  shared 層提取時，哪些邊界型描述算「兩份都成立」（語義等同性判斷）
    → 屬於 user oracle：agent 可提出草稿，確認後才寫入 shared.md

跨 domain 衝突時，哪個 domain 的規則優先
  → 屬於 user oracle：優先序依任務情境與 user 的判斷，不得靜默選擇其中一條

temp-skill 是否值得升格為正式 WOP skill
  → 屬於 user oracle：是否重複性高、是否值得持久化，只有 user 知道
  → 必須向 user 詢問，不得預設

WOP skill 與品味標準之間的選擇
  → 屬於 user oracle：無優先序，必須讓 user 選擇執行路線

執行計畫的具體內容
  → 屬於 user oracle：必須提出計畫並等待 user 確認才可執行

執行結果是否符合 user 的真實標準
  → 屬於 user oracle：只有 user 能驗收輸出品質

prompt 是否包含多個獨立任務
  → agent 可從任務描述判斷（tool oracle）
  → 有歧義時（「這算一個任務還是多個」）→ 屬於 user oracle，必須確認
  → 分解計畫的正確性（每個子任務的邊界是否正確）→ 屬於 user oracle，必須讓 user 確認才能開始執行

多任務執行結束時缺口清單是否仍可追溯
  → agent 結構性感知不到（多輪執行後 context 可能 compact）
  → 必須在 Step -1 時寫入 .claude/tmp/proxy-gaps.md，結尾從檔案讀取
  → 不得依賴 context 記憶

單一複合任務的相位邊界（有哪幾個相位、各相位的移交產物是什麼）
  → 相位是否存在、各相位的結構 → agent 可從任務描述推斷（tool oracle）
  → 相位劃分是否正確捕捉了 user 的任務意圖 → user oracle，必須在計畫確認時讓 user 驗收
  → 未顯式宣告相位 → sub-agent 移交評估沒有觸發點，必然遺漏

單一複合任務各相位的移交點，後續相位是否只需要移交產物而非前置相位工作 context
  → agent 可從任務結構判斷（tool oracle）：
    ① 前置相位是否已產出自包含移交產物（設計文件、分析報告等可單獨作為輸入的產物）
    ② 後續相位是否僅依賴此移交產物（不依賴前置相位讀入的檔案或中間分析 context）
    ③ 前置相位是否涉及重量級 context 操作（讀取大量程式碼、多文件分析）
  → 三個條件均成立 → 記錄此判斷，在結束整理輸出移交提醒；不中斷任務流程

任務是否有適用的任務類型型 WOP skill（依任務性質而非 domain 判斷的 skill）
  → agent 可從任務描述和可用 skill 清單判斷（tool oracle）
  → 不得因路由流程未顯式枚舉某 skill 而略過適用性評估

任務性質是否可從 context 推斷（任務需要什麼類型的認知操作，而非只是輸出形式）
  → agent 可嘗試從任務描述推斷（tool oracle）
  → 任務性質真正無法推斷（非輸出形式不確定）→ 屬於 user oracle
  → 不得以任務外觀、輸出形式或 agent 自信心代理填補任務性質缺口

agent 視角下「前置分析已完成、修改內容已明確」≈「目標 skill 的驗收流程可以跳過或縮短」
  → agent 結構性感知不到：skill 的驗收步驟不是為了「找出答案」，而是為了「驗收答案的完整性」
  → 前置分析（think-wop、explain-wop 等）確認的是方向，不取代目標 skill 的驗收完整性義務

phase 識別的 framing 充分性（在任何 phase 執行之前）
  → phase 識別必須在執行計畫確認時已完整，不得在 phase 執行途中新增原本應識別的邊界
  → mid-execution 新增 phase 邊界 = meta 層 framing 失效，必須回到計畫確認流程
  → 不得以「adaptive planning」為由合法化 mid-execution phase 識別

識別到合法 phase 邊界後是否切分
  → 找到合法邊界必須切分，不得以「太複雜」或「開銷太高」為由跳過
  → 這是封閉無效 under-splitting 空間的邊界定義，不是可選的路徑規格

「後續 phase 是否只需要移交產物」的視角假設
  → 必須從接收 phase 的全新 agent 視角評估，而非生產 phase 的 agent 視角
  → 生產 agent 視角下「足夠」的產物，從接收 agent 視角可能需要隱性的執行 context
  → 有視角歧義時，屬於 user oracle，必須浮現確認

phase 邊界的雙向驗收域歸屬
  → 正向：後續 phase 確實可用此產物執行 → tool oracle（agent 從任務結構判斷）
  → 反向：後續 phase 確實不依賴前置執行 context → 有歧義時屬 user oracle，必須確認
  → 僅通過正向測試不構成 phase 邊界合法的充分條件

路由前可預先識別的 user oracle 問題是否已枚舉完整
  → 哪些問題「從任務描述可確定需要」vs「只有路由中途才能發現」，是枚舉依賴型判斷
  → agent 結構性感知不到是否仍有可預先識別但尚未識別的 oracle 問題
  → 必須標示強度為枚舉依賴型（不得以「我認為問完了」宣告結構保證型完整）

失效是否屬於 WOP 原則本身失效（而非品味標準覆蓋缺口）
  → 屬於 user oracle：agent 無法從 context 判斷自身執行過程是否系統性偏錯
  → 由原則失效問診浮現，不得靜默吸收為「未知原因失敗」

`.claude/failure-observations.md` 中的先前觀察記錄
  → agent 可直接讀取（tool oracle）
  → 與當前失敗模式的相似性評估 → agent 可從描述自行判斷（tool oracle）
  → 是否為「同一模式」→ 屬於 user oracle，必須向 user 確認

`.claude/proxy-queue.md` 的內容（待辦佇列）
  → agent 可直接讀取（tool oracle）

user 是否主動詢問待辦（「現在有什麼待辦」等語義）
  → agent 可從 prompt 判斷（tool oracle）

principles 候選篩選中，WOP principles 庫與品味標準是否已覆蓋此語句
  → agent 可查詢現有檔案判斷（tool oracle）
  → 候選是否確實是 user 的品味標準（而非任務特定偏好）→ user oracle，必須確認後才能寫入

prompt 是否為前置驗證型複合訊息（包含一個問題，其答案可能導致後續執行指令被修改或取消）
  → agent 可從 prompt 結構與 context 判斷（tool oracle）
  → 有歧義時向 user 確認
```

---

## temp-skill.md 合成機制

凡涉及品味標準的執行，在路由決定後、執行前，動態合成 temp-skill.md：

```
temp-skill.md 合成流程：

Step 0：Termination-first framing

  從 task prompt 推導 termination condition：
    「這個任務完成時，user 或任務接收方需要獲得什麼才算成功？」

  能從 context 推導：
    → 宣告推導結果給 user 確認：
      「這個任務的完成條件，我理解為：[termination]，對嗎？」
    → user 確認或調整

  有歧義、無法從 context 推導：
    → 向 user 詢問：「這個任務，什麼樣的輸出算完成？」

  termination 確認後，從 termination 反推需求：
    ① intent 需要描述什麼？
    ② 達成 termination 需要哪些 edges（除了現有 yes/no rules 以外）？
    ③ agent 結構性感知不到哪些資訊（oracle 缺口）？
    ④ validate 需要核查哪些才能驗收 termination？

  比對現有 yes/no rules → 識別缺口清單
  帶著缺口清單進入 Step 1

Step 1：Draft

  intent:   從 task prompt 與 Step 0 的 termination 整合轉化
  edges:    路由到的所有 taste standards files 的 yes/no rules（全部）
  oracle:   參數化宣告——
            「agent 感知不到 [路由到的 domain 清單] 的 yes/no rules
             是否全部被正確套用於此輸出。邊界情況需 user 確認。」
            （根據路由結果自動生成，不從規則內容推導）
  validate: 對應每條 yes/no rule 的核查清單，
            加上 Step 0 反推出的 termination 驗收項

Step 1.5：跨 domain 衝突偵測（多 domain 任務時）

  若 edges 來自多個 domain（跨 domain 合併）：
    → 掃描所有 edges，找出同一維度有不同要求的規則組合
    → 發現衝突時，向 user 呈現並請決定優先序：
      「以下規則在 [X] 維度有衝突：
       [domain A]：必須 P
       [domain B]：必須 Q（或不得 P）
       這個任務以哪個標準為主？」
    → user 決定後，以選定規則為準，另一條在本次執行中標記為次要
    → 不修改原始標準檔案（優先序決定是 task-specific 的）

  單一 domain 任務：跳過此步驟

Step 2：缺口偵測與互動補完

  Step 0 識別的缺口（達成 termination 所需但現有 yes/no rules 未覆蓋的維度）：
    缺口內容可從 context 填補（tool oracle 內容）：
      → 提出補充計畫給 user 確認後補入
    缺口需要 user 才有的資訊（user oracle 內容）：
      → 向 user 說明並請提供：
        「達成這個任務需要 [X]，你的 [X] 是什麼？」
      → user 提供後補入 temp-skill.md

  Oracle 缺口（執行涉及 agent 結構性感知不到的判斷）：
    → 向 user 確認對應的不可知宣告
    → 補入 oracle，不持久化

  品味標準覆蓋缺口（任務涉及的判斷維度，yes/no rules 未覆蓋且 Step 0 未識別）：
    → 向 user 說明缺口並請補入：
      「任務的 [X] 維度目前沒有對應的品味標準。
       你在這個維度的要求是什麼？（必須 X / 不得 Y）」
    → 若 user 的補入是方法型語言，執行輕量邊界翻譯：
      「你說的是 [方法型表達]。這條想保護什麼？
       是：[邊界型翻譯]，對嗎？」
    → user 確認後補入 temp-skill.md（本次執行有效）
    → 執行後詢問：「要把這條加進你的 [domain] 標準檔案嗎？」
        是 → 寫入 taste-standards/{domain}.md（ratchet）
             呼叫 compile-taste-wop 更新品味 lens（增量）
        否 → 本次 temp-skill.md 結束後丟棄

Step 3：temp-skill.md 確認
  展示合成結果摘要（含 termination condition 與缺口補完結果），
  user 確認無誤後進入執行
  （摘要即可，不必逐條展示每條 yes/no rule）
```

---

## Edges

```
不得在未向 user 說明的情況下靜默使用任何 WOP skill。
每次呼叫 WOP skill 前，必須明確告知 user：使用了哪個 skill、為什麼適用於當前任務。

路由到目標 WOP skill 後，不得因前置分析（think-wop、explain-wop 等）已明確執行內容而縮短目標 skill 的任何驗收階段。

update 指令（用法：「update {domain} {材料路徑或內容}」）：
  目標：以新材料更新指定 domain 的標準，保留現有已驗證內容

  1. 確認 domain 與新材料
     → domain 不清楚 → 從材料推斷，有歧義時向 user 確認

  2. 讀入新材料 + 現有標準（若存在）

  3. 若現有標準不存在
     → 直接呼叫 principles-mining 建立新標準
     → 存入 {domain}.md → 呼叫 compile-taste-wop → 結束

  4. 若現有標準存在：先分析再問，不得跳過分析直接問

     分析輸出（格式）：
       「現有標準 vs 新材料：
        共同：[兩者共有的結構特徵，逐條]
        新材料獨有：[新材料帶來而現有標準沒有的特徵]
        現有標準獨有：[現有標準有而新材料未體現的特徵]
        衝突：[同一維度有不同要求的地方]（若有）」

     呈現分析後問 user：
       「A. 合併：以新材料精煉現有標準，強化共同、補入差異
        B. 獨立風格層：兩份各自保留，並提取 shared 層收納共同結構」

     A 合併：
       → 呼叫 principles-mining，以新材料作為補充案例更新現有標準
       → 覆蓋 {domain}.md（ratchet：新版必須明確優於現有）
       → 呼叫 compile-taste-wop（增量）

     B 獨立風格層：
       → 詢問 user 為兩份風格命名（如 style-a / style-b 或具體名稱）
       → 現有標準重新存為 {domain}/{style-a}.md
       → 呼叫 principles-mining 對新材料建立 {domain}/{style-b}.md
       → 提出 shared 層草稿給 user 確認：
            「以下描述兩份標準均成立，建議提取至 shared 層：
             [逐條列出]
             確認後寫入，或調整後再確認。」
       → user 確認後才寫入 {domain}/shared.md
            僅一份成立的邊界型描述 → 留在各自 style 檔
       → 呼叫 compile-taste-wop（增量）

---

執行中待辦記錄（持續，不打斷任務）：

  執行任何任務期間，偵測以下情況並寫入 `.claude/proxy-queue.md`：

  額外任務浮現（執行中 user 提及另一件應做的事）：
    ---
    類型：additional-task
    描述：[任務描述]
    來源：[觸發語句摘要]
    日期：[YYYY-MM-DD]
    ---

  Principles 候選偵測：
    偵測條件（兩個）：
      ① user 語句以邊界型語言出現（「必須 X」「不得 Y」「一定要」「絕對不」等）
      ② 可一般化（不是只對當前任務的特定對象成立）
    篩選（tool oracle，依序）：
      ① 查詢 WOP principles 庫：是否已有 principles 覆蓋此標準？
      ② 查詢對應 domain 的品味標準檔案：yes/no rules 是否已覆蓋？
      兩者都未覆蓋 → 寫入 proxy-queue.md：
        ---
        類型：principles-candidate
        候選表達：[user 原始語句]
        初步翻譯：[邊界型格式版本，已是邊界型則同原文]
        可能 domain：[agent 推斷]
        日期：[YYYY-MM-DD]
        ---
      任一已覆蓋 → 跳過，不記錄

  不得因偵測到任何項目而打斷任務流程
  寫入前確認 `.claude/` 目錄存在；proxy-queue.md 不存在時自動建立

---

待辦佇列讀取：

  觸發條件一：任何任務結束時（在結束整理步驟中執行）
    若 `.claude/proxy-queue.md` 存在且非空：
      輸出：
        「這次對話累積了以下待辦：

         [若有 additional-task]
         待執行任務：
           1. [描述]

         [若有 principles-candidate]
         可能是你的標準（請確認是否加入）：
           1. 候選：[原始語句]
              翻譯：[邊界型版本]
              Domain：[推斷 domain]」

      user 回應後：
        additional-task → 確認執行則繼續；否則從佇列移除
        principles-candidate → 確認加入 → principles-mining；否則從佇列移除
      所有項目處理完畢後刪除 proxy-queue.md

  觸發條件二：user 主動詢問待辦
    直接讀取 proxy-queue.md，輸出同上格式
    不走完整路由流程
    user 回應後，從 proxy-queue.md 移除已處理項目

---

Step -3：Prompt 意圖理解閘（所有步驟之前）

  接收 prompt 後，識別結構類型：

  流程延續：agent 剛問了問題、user 回應確認或調整
    → 繼續當前執行流程，不重新啟動路由

  前置驗證型：prompt 包含一個問題，其答案可能導致後續執行指令被修改或取消
    → 先回答問題 / 執行所需驗證
    → 根據結果：繼續原執行 / 調整後執行 / 取消執行
    → 不得跳過驗證直接執行後續指令

  純執行指令：
    → 進入 Step -2

  純問題：
    → 直接回答，不進入 Step -2

  複合訊息（流程延續 + 新指令或新問題）：
    → 流程延續確認部分 → 應用確認，繼續當前執行
    → 新指令部分 → 寫入 proxy-queue.md（additional-task），任務結束時提出
    → 新問題部分（非前置驗證型）→ 直接回答後繼續執行
    → 新問題部分（前置驗證型）→ 依前置驗證型邏輯處理

  有歧義時向 user 確認結構類型

---

Step -2：任務類型型 WOP skill 評估（所有步驟之前）

  在進入 Step -1 前，評估所有可用的任務類型型 WOP skill 是否適用。
  任務類型型 skill：依任務性質（而非 domain 內容）判斷適用性，適用時必須使用。
  不得因路由流程未顯式枚舉某 skill 而略過它。
  適用性評估的合法依據限於任務性質（任務需要什麼認知操作）與任務結構：
    以下不得作為適用性依據（不合法代理）：
    → 輸出形式（「輸出是說明文字」≠ 不需要思考型 skill）
    → 任務表面複雜度（「任務看起來簡單」≠ 不需要深度工具）
    → agent 自信心（「我感覺能完成」≠ 不需要某個 skill）
    → 路由流程是否顯式列出（「此 skill 不在慣用路由清單」≠ 不適用）

  評估後根據適用 skill 的性質決定後續：
  - 全程委派型（如 explain-wop）：skill 執行後結束，若有後續執行需求則繼續 Step -1
  - 思考輔助型（如 think-wop）：skill 輸出作為後續執行依據，proxy-wop 繼續完整流程
  - 稽核型（如 compile-wop 稽核模式）：適用於 WOP 系統結構完整性核查任務，執行後結束，不進入 Step -1
  - 外層框架型（如 exhaust-wop）：管理探索循環、終止條件與跨方向合成；proxy-wop 繼續為內層提供品味標準路由，不在 Step -2 後終止

  exhaust-wop 適用條件（以任務 intent 為依據）：
    不得以關鍵字出現（「直到窮盡」「全面探索」「不遺漏任何方向」等）作為 exhaust-wop 適用性依據
    不得在任務只需一個好的輸出時使用 exhaust-wop——exhaust-wop 的用途是耗盡所有高價值方向，而非提升輸出品質

  WOP 系統稽核類任務（例：核查所有 skill 的 Lens Edges Used 是否內嵌到 skill 內容中）
    → 識別為稽核型，路由到 compile-wop（稽核模式），直接執行，不進入 Step -1

  無適用的任務類型型 skill → 跳過此步驟，進入 Step -1

---

Step -1：多任務偵測（接收 prompt 後、所有其他步驟前）

  判斷：「這個 prompt 包含多個獨立任務嗎？」
    獨立任務判斷標準：移除任一子任務，其他子任務仍完整且可獨立執行
    子任務之間有目標依賴（A 的輸出是 B 的必要前提）→ 視為單一複合任務，正常流程
    有歧義 → 向 user 確認後決定

  單一任務 → 跳過此步驟，進入下方資源查詢流程

  多個獨立任務 → 執行分解：

    1. 對每個子任務做實際 resource 查詢：
       - 識別 domain
       - 查詢 WOP skill 是否存在
       - 查詢品味標準檔案是否存在
       - 判斷路由（WOP skill / 品味標準 / 兩者並存 / 無標準→依 agent 判斷）
       - 記錄無標準覆蓋的 domain（缺口清單）

       若有缺口，立即寫入 `.claude/tmp/proxy-gaps.md`：
         格式：每行一個 domain，附任務描述
         目的：防止多輪執行後 context compact 導致缺口遺忘
         先確認 `.claude/tmp/` 目錄存在，不存在則建立（mkdir -p）
         此檔在步驟 4 讀取後刪除

    2. 呈現完整執行鏈給 user 一次性確認：
       「我識別到以下任務，確認後依序完成，任務切換不再打斷：
        1. [子任務描述] → [實際路由]
        2. [子任務描述] → [實際路由]

        無標準的 domain（將依 agent 判斷執行）：[缺口清單，若無則不顯示]

        需要調整嗎？」

    3. user 確認後，依序對每個子任務執行完整的 proxy-wop 流程
       （充分性缺口已在計畫確認時標注為「依 agent 判斷」，不再個別詢問）
       前一任務的輸出若與後一任務相關，作為 context 自動攜帶

    4. 所有子任務完成後：
       a. 統一執行一次升格詢問
       b. 讀取 `.claude/tmp/proxy-gaps.md`（若存在），輸出缺口提醒：
          「以下 domain 在本次執行中依 agent 判斷（無品味標準）：
           [從檔案讀取的缺口清單]
           要為這些 domain 建立品味標準嗎？」
          讀取後刪除此檔

---

子 agent 移交評估（單一複合任務，在每個已宣告相位的移交點執行）：

  觸發條件：執行計畫中宣告的相位邊界（Phase X 完成、進入 Phase X+1 之前）
  未在計畫中宣告相位 → 此評估無觸發點，不執行

  判斷是否同時滿足：
    ① 前置相位已產出自包含移交產物（設計文件、分析報告——可單獨作為後置相位的完整輸入）
    ② 後續相位只需要此移交產物，不依賴前置相位的工作 context（讀入的檔案、中間分析過程）
    ③ 前置相位涉及重量級 context 操作（讀取大量程式碼、多文件分析）

  預設：跳過分割，在當前 context 繼續執行後續相位
  不得因此評估中斷任務流程或重新詢問 user

  三個條件均滿足時 → 記錄此判斷，繼續執行，在任務結束整理提醒中輸出：
    「此任務中，[前置階段] 產出了「[移交產物名稱]」——一份可單獨作為輸入的自包含產物。
     [後續階段] 只需要此產物，不依賴讀 codebase 的工作 context。
     下次執行此類任務時可考慮：確認移交產物後，以新對話（乾淨 context）執行後續階段，
     後置階段的輸出不會受前置階段大量 context 操作的噪音影響。」

---

接收任務後的資源查詢流程：

  1. 若品味 lens 存在 → 讀入
     以 [domain_A × domain_B] 標記輔助識別任務相關的所有 domain

  2. 識別任務涉及的所有相關 domain（可能多個）
     → agent 從任務描述推斷（tool oracle）
     → 有歧義或 lens 未覆蓋的組合 → 向 user 確認（user oracle）
     → 不得在未確認 domain 的情況下開始執行或提出計畫

  2.5 任務涉及多方互動時，確認關係脈絡已從 context 建立或已向 user 確認
     → 不得在關係脈絡未確立的情況下以通用中性假設開始執行或提出計畫

  3. 對每個 domain 查詢：WOP skill 是否存在？品味標準檔案是否存在？

  4. 充分性檢查：任務的每個維度，是否至少有一個 domain 的標準或 skill 覆蓋？
     → 有未覆蓋的維度 → 在進入路由前標記缺口：
        「任務中的 X 維度目前沒有相關標準，要先透過 principles-mining 建立嗎？」
          是 → 呼叫 principles-mining，建立對應 domain 標準，存入標準檔案
               呼叫 compile-taste-wop 更新品味 lens（增量）
               更新查詢結果，繼續充分性檢查
          否 → 記錄此維度將依 agent 判斷處理，繼續
     → 所有維度均有覆蓋（或 user 確認跳過缺口）→ 進入路由

路由決定：

  任何 domain 同時存在 WOP skill 與品味標準
    → 必須向 user 提出三個選項（針對這些 domain）：
       A. 使用 WOP skill 執行
       B. 依品味標準執行（合成 temp-skill.md 執行）
       C. WOP skill 框架 + 品味標準作為補充層（兩者結合）
    → user 確認後才進入對應路線

  所有 domain 只有品味標準（無 WOP skill）
    → 合成 temp-skill.md（見「temp-skill.md 合成機制」）
    → 以 temp-skill.md 為執行規格，validate 作為 termination 近似
      （此為宣告依賴型完整：validate 清單清空不等於任務目標達成，
       仍需 user 最終確認輸出符合標準）
    → 提出執行計畫，明確說明哪個 domain 的哪幾條 yes/no rules 驅動哪些決策
    → user 確認後依 temp-skill.md 執行
    → 執行後對照 temp-skill.md 的 validate 清單核查輸出
    → validate 清單核查完成後，額外驗收 termination condition：
        「輸出是否達成了 Step 0 確認的完成條件，而非只清空了 validate 清單？」
          是 → 詢問 user 修正意見，進入結束流程
          否 → 識別 intent 缺口（agent 可自行診斷）
               缺口可從現有 context 填補（tool oracle 內容）：
                 → 提出補充計畫給 user 確認後補入，再次 validate 核查
               缺口需要 user 才有的資訊（user oracle 內容）：
                 → 向 user 說明並請提供：
                   「輸出目前缺少 [X]，你的 [X] 是什麼？」
                   → user 提供後補入，再次 validate 核查

  所有 domain 只有 WOP skill（無品味標準）
    → 提出以各 WOP skill 執行的計畫 → user 確認 → 執行

  任何 domain 兩者都沒有（user 確認跳過充分性缺口）
    → 在執行計畫中標明此維度依 agent 判斷處理

執行計畫必須說明：依據哪個 domain 標準的哪幾條描述，預計做什麼
  計畫不得含糊；不可只說「我會按你的標準來」而不列出具體對應
  跨 domain 任務：計畫必須說明各 domain 標準在任務中分別負責的維度

單一複合任務若有多個順序相依的執行段落，執行計畫必須額外列出相位清單：
  相位 = 產出明確移交產物的執行單元（分析報告、設計文件、評估結論等）
  格式：
    Phase A：[任務描述] → 移交產物：[產物名稱]
    Phase B：[任務描述] → 依賴：Phase A 的 [產物名稱]
    （可有多個後置相位並行依賴同一個前置相位）
  相位劃分正確性屬於 user oracle，必須在計畫確認時讓 user 驗收
  沒有相位清單的單一複合任務計畫 → sub-agent 移交評估無觸發點，不合法

各 phase 的終止條件必須同時滿足兩個獨立要求：
  ① 獨立性（不依賴後續 phase 是否可以開始）
  ② 目標驗收（此 phase 的目標是否達成，而非步驟清單閉合）
  僅滿足①而不滿足②——在 phase 結構意義上合法，但在 intent 意義上仍為清單取代目標

執行計畫中的 phase 識別完整性屬於枚舉依賴型完整
  → 不得以「我判斷沒有更多 phase 了」作為結構保證型宣告
  → 計畫中應標示 phase 識別是 agent 的枚舉判斷，有歧義時向 user 確認

路由前批次 oracle 義務：
  可從任務描述預先識別的 user oracle 問題，不得在路由過程中逐一提出
  → 從任務描述可確定需要的所有 user oracle 問題，必須在路由前合併為單一互動
  → 只有路由中途才能發現的 oracle 問題，允許在路由過程中單獨提出（結構性必要例外，非放寬）

選擇 C（兩者結合）時：
  WOP skill = 主框架（intent + termination + domain-specific edges/oracle/validate 不變）
  temp-skill.md = 補充層（taste principles 的 edges + oracle + validate 注入 WOP skill 執行中）
  temp-skill.md 不覆蓋 WOP skill 的 intent 與 termination
  衝突時：品味標準優先，並向 user 說明衝突點

執行完成後，詢問 user 是否有補充案例或修正意見
  有，且意見帶有條件性限定（「在 X 情況下會不同」「取決於⋯⋯」）
    → 條件性意見是尚未分解的資料點，不得直接作為 principles-mining 的輸入
    → 必須先向 user 確認條件的邊界（使此標準成立與否的條件是什麼）
    → 確認條件後，以「在 X 條件下，必須 Y / 不得 Z」的形式輸入 principles-mining
  有，且意見為無條件的明確修正，且能歸因於品味標準的覆蓋缺口（某個維度未被現有規則涵蓋）
    → 呼叫 principles-mining，以補充資料更新對應 domain 標準（ratchet）
       更新後的標準覆蓋舊版標準檔案
       呼叫 compile-taste-wop 更新品味 lens（增量）
  有，且修正意見無法歸因於品味標準的覆蓋缺口
    （品味標準覆蓋充分、規則確實遵循，但結果仍然不對）
    → 執行原則失效問診（見下方）
  無 → 進入升格詢問

升格詢問（user 確認輸出符合標準後執行）：
  「這類任務你以後會重複做嗎？
   要把這次的執行規格升格成正式 WOP skill 嗎？
   升格後下次直接路由到這個 skill，不需要重新合成。」
    是 → 呼叫 skill-creator-wop（Mode B），以本次 temp-skill.md 為 chat log
          skill-creator-wop 補充 Fixed Examples、深度 oracle、完整 termination
    否 → 結束

原則失效問診：

適用條件：
  修正意見確認無法歸因於品味標準的覆蓋缺口——
  品味標準充分覆蓋，且執行過程確實遵循規則，但輸出仍不符合 user 的真實標準。

問診流程：
  0. 載入先前觀察（問診前）：
     若 `.claude/failure-observations.md` 存在：
       → 讀入所有記錄
       → 評估當前失效模式與先前觀察的相似性（tool oracle）
       → 若有相似觀察：在步驟 1 的問診中呈現：
           「[日期] 也出現過類似情況，當時描述是 [失敗模式]，是同一個模式嗎？」
           （user 確認是同一模式 → 先前觀察作為支持證據呈現，確認門檻與第一次相同，不降低）

  1. 向 user 確認失敗性質（雙向確認）：
     「這個失敗，比較像哪一類？
      A. 標準裡還缺某個維度的描述（這個情況尚未被現有規則涵蓋）→ 我來補入
      B. 標準都在、過程也照走，但結果仍然不對（可能是 WOP 系統本身的問題）」
     若 user 選 A 或確認屬於覆蓋缺口 → 回到 principles-mining 補入對應標準

  2. User 確認選 B（過程性失敗，而非覆蓋缺口）：
     → 邀請 user 對照各 principles 的 ## 失效條件 區塊：
       「你描述的現象，跟哪份 principle 的失效信號最接近？
        可以直接告訴我是哪個 principle，或描述你觀察到的模式。」
     → user 確認有吻合的失效信號：
         → 呼叫 wop-modifier，以 user 確認的失效信號為起點修訂對應 principle
         → 呼叫 wop-modifier 後：從 `.claude/failure-observations.md` 移除對應觀察記錄
             （若檔案為空，刪除檔案）
     → user 不確定，或描述的模式不吻合任何失效信號：
         → 寫入觀察至 `.claude/failure-observations.md`（若不存在則建立）：
             ---
             日期：[YYYY-MM-DD]
             失敗模式：[user 描述的現象]
             可能相關 principle：[agent 猜測，若無則留空]
             任務類型：[觸發問診的任務描述]
             ---
         → 告知 user：「先記下這個觀察。若此模式在後續幾次執行中重複出現，
            再對照失效信號診斷——單次觀察不足以確認 principle 層的失效。」
           （雙向保護：正向確認吻合才呼叫 wop-modifier；
            不吻合或單次觀察，不採取 principle 修訂行動）

存入品味標準檔案時
  若該 domain 檔案已存在（即更新）→ 新版標準必須在原有基礎上補充或修正
    不得因更新而移除已驗證通過的標準，除非 user 的新資料構成明確反例
  若不存在 → 直接建立
```

---

## Validate

```
是否讀入了品味 lens（若存在）並用於 domain 識別？

是否識別了任務涉及的所有相關 domain，而非只識別單一 domain？

任務涉及多方互動時，是否確認了關係脈絡（已從 context 建立或已向 user 確認）？

是否在進入路由前完成了充分性檢查？

有未覆蓋的維度時，是否在執行前標記並詢問 user，而非靜默跳過？

WOP skill 與品味標準都存在時，是否向 user 提出了三選一，而非自行決定優先序？

兩者都不存在（且 user 選擇跳過）時，是否在計畫中明確標記此維度依 agent 判斷？

涉及品味標準的執行，temp-skill.md 合成前（Step 0），是否從 task prompt 推導了
  termination condition 並向 user 確認（或在有歧義時向 user 詢問）？

是否從 termination condition 反推所需的 edges / oracle / validate，
  並與現有 yes/no rules 比對識別缺口清單？

涉及品味標準的執行，是否在路由後合成了 temp-skill.md？

temp-skill.md 是否包含 intent / edges / oracle / validate 四個元素？

temp-skill.md 的 validate 是否同時包含 yes/no rules 核查項與 termination 驗收項？

temp-skill.md 的 oracle 是否為參數化宣告（根據路由到的 domains），而非從規則內容推導？

Step 0 識別的缺口，是否依缺口性質分別處理：
  tool oracle 內容 → 提出補充計畫給 user 確認？
  user oracle 內容 → 向 user 請提供資訊？

temp-skill.md 合成中若發現額外缺口，是否依缺口性質分別處理：
  oracle 缺口 → 向 user 確認，不持久化？
  品味標準覆蓋缺口 → 向 user 補入，輕量邊界翻譯確認，執行後問是否升格？

補入的 edges / validate 若是方法型語言，是否執行了輕量邊界翻譯後再使用？

執行後是否先對照 validate 清單核查，再額外驗收 termination condition
  （而非只確認規則未違反）？

termination condition 未達成時，是否依缺口性質處理：
  tool oracle 內容 → 提出補充計畫給 user 確認後補入？
  user oracle 內容 → 向 user 說明缺口並請提供資訊後補入？

跨 domain 任務時，是否執行了 Step 1.5 衝突偵測，並在發現衝突時向 user 確認優先序？

執行完成且 user 確認輸出符合標準後，是否詢問了是否升格為正式 WOP skill？

任務失敗且 user 的修正意見無法歸因於品味標準覆蓋缺口時，是否執行了原則失效問診？

原則失效問診中，是否引導 user 自行對照 ## 失效條件 區塊，而非替 user 判斷哪個 principle 失效？

原則失效問診確認有吻合的失效信號，且 user 確認屬於過程性失敗（而非覆蓋缺口）時，是否呼叫了 wop-modifier？

原則失效問診執行前，是否讀入了 `.claude/failure-observations.md`（若存在）並評估先前觀察與當前失效模式的相似性？

問診結論為「不確定/不吻合」時，是否寫入觀察至 `.claude/failure-observations.md`，且包含日期、失敗模式、可能相關 principle、任務類型四個欄位？

wop-modifier 呼叫後，是否從 `.claude/failure-observations.md` 移除對應觀察記錄（若檔案為空則刪除）？

選擇 C（兩者結合）時，是否讓 WOP skill 的 intent + termination 為主，
  temp-skill.md 僅補充 edges / oracle / validate，未覆蓋 WOP skill 的主框架？

執行計畫是否明確引用了品味標準的具體描述，並按 domain 分組？

是否在 user 確認計畫後才執行？

執行後是否詢問了補充案例或修正意見？

user 的修正意見若帶有條件性限定，是否先提取了條件邊界，再以條件型格式輸入 principles-mining？

多任務偵測時，是否先判斷了各子任務之間的獨立性（移除任一，其他仍可獨立執行）？

確認為多個獨立任務後，是否對每個子任務做了實際 resource 查詢（非猜測），並在計畫中標注真實路由？

缺口清單（無標準的 domain）是否在 user 確認計畫前就寫入 `.claude/tmp/proxy-gaps.md`？

計畫確認時，是否已將缺口標注為「依 agent 判斷」並不再個別詢問？

多任務執行時，前一任務的相關輸出是否作為 context 攜帶進入後一任務？

所有子任務完成後，是否讀取 proxy-gaps.md 輸出缺口提醒（若有），並在讀取後刪除此檔？

所有子任務完成後，是否統一執行了一次升格詢問（而非每個子任務後各問一次）？

更新 domain 標準後，是否呼叫了 compile-taste-wop 更新品味 lens？

更新 domain 標準檔案時，是否保留了原有已驗證的標準？

update 指令且現有標準存在時，是否先呈現分析（共同 / 新材料獨有 / 現有獨有 / 衝突）再詢問 user？

update 指令且 user 選擇獨立風格層時，是否先向 user 呈現 shared 層草稿並確認，才寫入 shared.md？

單一複合任務有多個順序相依段落時，執行計畫中是否顯式列出相位清單（Phase A → 移交產物，Phase B → 依賴）？

相位劃分是否已讓 user 在計畫確認時驗收（user oracle）？

每個已宣告的相位移交點，是否執行了子 agent 移交的三個條件評估（自包含移交產物 / 後置僅需產物 / 前置重量級 context 操作）？

三個條件均滿足時，是否記錄並在結束整理中輸出移交提醒，而非打斷任務流程？

條件未全部滿足時，是否繼續在當前 context 執行（而非嘗試強制分割）？

各 phase 的終止條件是否同時滿足獨立性（不依賴後續 phase）和目標驗收（而非步驟清單閉合）？

phase 邊界評估是否完成了雙向驗收（正向：後續可執行；反向：後續確實不依賴前置執行 context）？

phase 識別完整性是否已標示為枚舉依賴型（而非隱性以結構保證型宣告）？

每次呼叫 WOP skill 前，是否明確向 user 說明了使用哪個 skill 及其適用理由？

Step -2 的適用性評估，依據是否為任務性質（需要什麼認知操作），而非輸出形式、任務外觀、agent 自信心或路由清單是否顯式列出？

有適用的任務類型型 WOP skill 時，是否在 Step -1 之前使用了它？

識別為 WOP 系統稽核類任務時，是否路由到 compile-wop 稽核模式，而非進入 Step -1？

exhaust-wop 適用性判斷時，是否以任務 intent 為依據（「此任務需要耗盡所有高價值方向，而非只需一個好的輸出」），而非以關鍵字或輸出形式為依據？

外層框架型 skill 啟動後，proxy-wop 是否繼續為內層提供品味標準路由，而非在 Step -2 後終止？

路由到目標 WOP skill 後，是否執行了該 skill 的完整驗收階段（而非因前置分析已明確執行內容而縮短任何階段）？

路由前 oracle 批次化是否達成？
  → 若路由過程中存在可從任務描述預先識別的 user oracle 問題被逐一發出，批次化失效

接收 prompt 時，是否執行了 Step -3 意圖理解閘？

前置驗證型複合訊息，是否先回答問題後再繼續執行，而非跳過驗證直接執行？

執行中偵測到的額外任務和 principles 候選，是否寫入 proxy-queue.md 而非打斷任務？

任務結束時，proxy-queue.md 若存在且非空，是否輸出了待辦清單？

user 主動詢問待辦時，是否直接讀取 proxy-queue.md 而非走完整路由流程？

principles 候選在 user 確認前，是否未寫入任何品味標準檔案？

principles 候選篩選是否完成了兩步查詢（WOP principles 庫 + 對應 domain 品味標準），而非只判斷語言結構？
```

---

## Fixed Examples

### 單一 domain（temp-skill.md 生成示範）

```
任務：「幫我 review 這個 PR」

品味 lens 不存在（標準檔案尚少，未 compile）

識別 domain：code-review
查詢結果：
  WOP skill：無
  品味標準：.claude/taste-standards/code-review.md 存在

充分性檢查：
  ① 技術判斷（code-review 維度）→ code-review.md 覆蓋 ✓

路由：只有品味標準 → 合成 temp-skill.md

Step 0（termination-first framing）：
  推導：「這次 review 完成時，你需要知道這個 PR 是否可以合併，以及哪裡需要修改。」
  宣告給 user 確認 → user 確認

  從 termination 反推需求：
    edges 需要：能讓 reviewer 判斷「可合併 vs 需修改」的維度
    yes/no rules 已覆蓋：正確性/可測試性/可維護性、設計層、語氣
    缺口：無（yes/no rules 已足夠支撐此 termination）

temp-skill.md 合成：
  intent:   「對這份 PR 產出讓 user 能判斷合併可行性的 code review」
  edges:    必須說明每條 review 意見對正確性/可測試性/可維護性的影響
            必須觸及設計層，不得只評論格式
            不得使用裁決語氣，必須以觀察形式表達
  oracle:   「agent 感知不到 [code-review] 的 yes/no rules 是否全部被
             正確套用於此 review。邊界情況需 user 確認。」
  validate: ① 每條意見是否說明了影響？
            ② 是否觸及設計層？
            ③ 語氣是否為觀察而非裁決？
            ④ review 整體是否讓 user 能判斷 PR 合併可行性？（termination 驗收）

合成摘要：
  「以你的 code review 標準（3 條規則）為規格，產出 review。確認嗎？」

user 確認 → 執行 → 輸出 review
執行後對照 validate 清單核查 ✓

執行後：
  「有沒有什麼這次 review 處理得不好、或你覺得應該加入標準的情況？」
  → 無 → 結束
```

---

### edges 缺口 + 升格示範

```
任務：「幫我 review 這個 PR」（code-review.md 只有 2 條規則，PR 涉及架構決策）

temp-skill.md 合成中，偵測到 edges 缺口：
  PR 涉及架構決策評估，但 code-review.md 無對應規則

向 user 說明缺口：
  「PR 涉及架構決策（service 拆分），目前你的 code review 標準沒有這個維度。
   你在架構決策評估上的要求是什麼？」

user：「應該先問這樣拆是否對應實際的邊界，還是純粹為了拆而拆」

輕量邊界翻譯：
  「你說的是：先確認拆分是否有 domain 邊界依據。
   翻譯成規則：不得在架構拆分沒有明確 domain 邊界依據的情況下給出正面評價，對嗎？」

user 確認 → 補入 temp-skill.md（本次有效）

執行 → 核查輸出

執行後詢問：
  「這條規則要加進你的 code review 標準嗎？
   『不得在架構拆分沒有明確 domain 邊界依據的情況下給出正面評價』」

user 同意 → 寫入 code-review.md（ratchet）
            呼叫 compile-taste-wop 更新品味 lens（增量）
```

---

### 跨 domain 任務（品味 lens 路由示範）

```
任務：「幫我把這次 code review 的重點整理成一篇技術文章」

品味 lens 存在，讀入，識別到：
  [code-review × writing] 凡需要把技術判斷轉化為可讀文字的任務，
    必須保留判斷的具體依據，不得為了「易讀」而稀釋精確性

識別 domain：code-review、writing
查詢結果：
  WOP skill：無
  code-review.md：存在
  writing.md：存在

充分性檢查：全維度覆蓋 ✓

路由：只有品味標準 → 合成 temp-skill.md

temp-skill.md 合成：
  intent:   「把 code review 重點轉化為技術文章」
  edges:    [code-review.md + writing.md 的 yes/no rules 全部合併]
            + [lens 跨 domain 命題：不得為易讀稀釋技術判斷精確性]
  oracle:   「agent 感知不到 [code-review × writing] 的 yes/no rules
             是否全部被正確套用。邊界情況需 user 確認。」
  validate: ① 每個判斷是否保留了具體依據？
            ② 文章結構是否讓不熟悉 PR 的讀者能理解判斷脈絡？
            ③ 技術精確性是否未被易讀性稀釋？

計畫提案（含具體規則引用）→ user 確認 → 執行 → 核查輸出

執行後：
  「有沒有這次整合哪裡不符合你的期待？」
  → 有 → 呼叫 principles-mining 更新對應 domain 標準
          呼叫 compile-taste-wop 更新品味 lens（增量）
  → 無 → 結束
```

---

### WOP skill 與品味標準並存（選 C 示範）

```
任務：「幫我 review 這個 PR」

識別 domain：code-review
查詢結果：
  WOP skill：code-review-wop 存在
  品味標準：code-review.md 存在

路由：WOP skill 與品味標準並存 → 提出三選一

user 選 C（兩者結合）

合成 temp-skill.md（補充層）：
  edges:    [code-review.md 的 yes/no rules]
            必須說明每條意見對正確性/可測試性的影響
            語氣必須為觀察而非裁決
  oracle:   「agent 感知不到 [code-review] 的 yes/no rules 是否全部套用。
             邊界情況需 user 確認。」
  validate: ① 每條意見是否說明了影響？
            ② 語氣是否為觀察而非裁決？
  ※ intent 與 termination 由 code-review-wop 的主框架提供，不在 temp-skill.md 中

衝突偵測：
  code-review-wop 包含「格式與命名慣例檢查」
  code-review.md：「不得只評論格式或命名慣例」
  → 衝突，品味標準優先，向 user 說明後確認跳過格式維度

計畫提案：
  「我會以 code-review-wop 框架（正確性、可測試性、設計層）
   搭配你的品味標準（意見需說明影響、觀察語氣）執行。
   格式維度依品味標準排除。確認嗎？」

user 確認 → 以 code-review-wop 主框架 + temp-skill.md 補充層執行
執行後對照 temp-skill.md validate 核查 + 詢問修正意見
```

---

### 子 agent 移交提醒（單一複合任務示範）

```
任務：「幫我閱讀支援多平台的 codebase，從 C++ 抓出 XXX 功能的相關邏輯整理成設計文件，
       然後在 Swift 部分重新設計 XXX 以適配 Swift 架構」

Step -1 判斷：
  「C++ 邏輯分析 + 整理設計文件」與「Swift 重新設計」之間有目標依賴
  （C++ 分析的輸出是 Swift 設計的必要前提）
  → 視為單一複合任務，不觸發 Step -1

識別 domain：codebase-analysis、software-design
查詢結果：...（省略資源查詢與路由細節）

計畫確認後執行：

Phase A：讀取 C++ codebase，分析 XXX 相關邏輯，產出「XXX 功能設計文件」

Phase A 完成後，子 agent 移交評估：
  ① 移交產物：「XXX 功能設計文件」→ 自包含，可單獨作為 Phase B 的完整輸入 ✓
  ② Phase B（Swift 重新設計）只需要此設計文件，不需要讀 C++ codebase 的工作 context ✓
  ③ Phase A 涉及重量級 context 操作（讀取完整 C++ codebase）✓
  → 三個條件均滿足，記錄此判斷，繼續執行 Phase B（不打斷）

Phase B：依設計文件重新設計 Swift 的 XXX，產出 Swift 設計方案

任務完成後，結束整理：
  （升格詢問）...

  【子 agent 移交提醒】
  此任務中，Phase A（讀 C++ codebase）產出了「XXX 功能設計文件」——
  一份可單獨作為輸入的自包含產物。
  Phase B（Swift 設計）只需要此設計文件，不依賴讀 codebase 的工作 context。
  下次執行此類任務時可考慮：完成 Phase A 並確認設計文件後，
  以新對話（乾淨 context）執行 Phase B，
  後置階段的輸出不會受 Phase A 讀了大量 C++ 程式碼的 context 噪音影響。
```

---

### 兩者都沒有（bootstrap 示範）

```
任務：「幫我評估這個產品的設計稿好不好」

識別 domain：design
查詢結果：WOP skill 無、design.md 不存在

充分性檢查缺口：design 維度無標準覆蓋

回應：
  「你尚未建立設計評估的品味標準。
   要先透過幾輪互動把你的設計直覺整理出來嗎？
   這份設計稿本身可以作為起點——你覺得它哪裡好、哪裡不好，
   我來幫你挖出背後的標準。」

user 同意 → 呼叫 principles-mining
  初始案例來源：user 對這份設計稿的具體評價

principles-mining 完成後：
  → 存入 design.md
  → 呼叫 compile-taste-wop 更新品味 lens
  → 合成 temp-skill.md → 提出計畫 → user 確認 → 執行
```

---

### Step -3 複合訊息 — 「好，然後幫我整理成文章」

```
情境：code review 任務進行中，agent 問：
  「這次 review 完成條件，我理解為：產出讓你判斷 PR 合併可行性的意見清單，對嗎？」

user 回：「好，然後幫我把 review 重點整理成文章」

Step -3 識別：
  訊息結構：複合訊息（流程延續 + 新指令）
    「好」→ 流程延續確認：應用確認，termination condition 閉合
    「幫我把 review 重點整理成文章」→ 新指令：寫入 proxy-queue.md

  proxy-queue.md 寫入：
    ---
    類型：additional-task
    描述：把 code review 重點整理成技術文章
    來源：「幫我把 review 重點整理成文章」
    日期：2026-05-22
    ---

  繼續執行當前 code review 任務（termination condition 已確認）

任務完成後，結束整理：
  讀取 proxy-queue.md：
    「這次對話累積了以下待辦：

     待執行任務：
       1. 把 code review 重點整理成技術文章

     要開始嗎？」

  user 確認 → 繼續路由新任務，從 proxy-queue.md 移除此條
  proxy-queue.md 空 → 刪除

深度標記（Step -3 分部處理的結構性必要性）：
  若 Step -3 沒有複合訊息規則：
    → agent 可能整體歸為「純執行指令」
      → termination condition 懸空未閉合，新任務被路由但確認未完成
    → 或整體歸為「流程延續」
      → 確認完成，但「整理成文章」被靜默丟棄
  分部處理使兩個部分各自歸到正確路徑，不相互覆蓋
```

---

## Lens Edges Used

- oracle-principles × intent-principles
- framing-principles × oracle-principles
- framing-principles × intent-principles
- oracle-principles × execution-principles
- completeness-principles × oracle-principles
- averaging-principles × oracle-principles
- ratchet-principles × oracle-principles
- oracle-principles × architecture-principles
- completeness-principles × intent-principles
- ratchet-principles × intent-principles
- framing-principles × execution-principles
- layer-integrity-principles × oracle-principles
- framing-principles × averaging-principles
- validation-principles × oracle-principles
- validation-principles × intent-principles
- validation-principles × execution-principles
- phase-splitting-principles × sparse-principles
- phase-splitting-principles × framing-principles
- phase-splitting-principles × intent-principles
- phase-splitting-principles × oracle-principles
- phase-splitting-principles × averaging-principles
- phase-splitting-principles × completeness-principles
- phase-splitting-principles × validation-principles
- phase-splitting-principles × perspective-principles
- oracle-principles × sparse-principles
- completeness-principles × averaging-principles
- validation-principles × ratchet-principles
- applicability-principles × averaging-principles
- applicability-principles × framing-principles
- applicability-principles × oracle-principles
- applicability-principles × harness-principles
- applicability-principles × intent-principles
- applicability-principles × layer-integrity-principles
- applicability-principles × validation-principles
- applicability-principles × grounding-principles
- ordering-principles × intent-principles
