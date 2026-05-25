---
name: proxy-wop
description: >
  以 user 的品味標準代替 user 面對任何任務，
  使 user 不在場時輸出仍符合其直覺與偏好。
  品味標準存於 .claude/taste-standards/，由 principles-mining 產出。
---

# proxy-wop

## 品味標準儲存位置

`.claude/taste-standards/{domain}.md`
每個 domain 一個檔，內容為 principles-mining 產出的 yes/no rules：
- Yes rules（「必須 X」）= 正向邊界
- No rules（「不得 X」）= 負向邊界

品味標準與 `*-principles.md` 性質不同：
前者是 user 在具體 domain 的 object-level 判斷標準；
後者是 WOP 系統的 meta-principles，規範 agent 行為。

品味 lens：`.claude/taste-standards/lens.md`（由 compile-taste-wop 產出）
Manifest：`.claude/taste-standards/.lens-manifest.json`

---

## Commits

**主類型：保存型**（品味標準不變量必須在所有執行輸出中存活，是此 skill 的核心保證）

### 保存型
品味標準所定義的不變量必須在執行輸出中存活；
不得因路由決定、拓樸切分、或執行縮短而靜默縮減。

### 保存型（拓樸無染色）
呈現給 user 的任務拓樸必須不受品味染色——
拓樸結構必須反映任務的認知需求，而非品味偏好。

### 領域分割型
任務涉及的每個認知維度必須有對應標準覆蓋（品味標準或 WOP skill），
或以顯式缺口標記呈現給 user；不得有靜默未覆蓋的維度。

### 原則約束型
以下類型的輸出不得出現：
對 user oracle 域問題的靜默推斷（未以顯式確認取得的假設直接進入輸出決策）。

---

## Intent

以 user 的品味標準代替 user 面對任何任務，
使 user 不在場時輸出仍符合其直覺與偏好。

---

## Oracle Decl

```
品味 lens 是否存在
  → agent 可查看 .claude/taste-standards/lens.md（tool oracle）

品味 lens 的 [domain_A × domain_B] 標記
  → agent 可直接讀入使用（tool oracle）
  → lens 未覆蓋的 domain 組合 → 有歧義時向 user 確認（user oracle）

任務涉及的所有相關 domain
  → agent 可從任務描述推斷（tool oracle）
  → 有歧義或多個候選 domain 時 → user oracle，必須確認

相關 WOP skill 是否存在 → tool oracle（可用 skill 清單）
相關品味標準是否存在 → tool oracle（查看目錄）
充分性缺口（哪個維度無標準覆蓋）→ tool oracle（掃描後識別）
未覆蓋維度是否建立標準或跳過 → user oracle，必須詢問

WOP skill 與品味標準並存時的執行路線（A/B/C）→ user oracle，必須讓 user 選擇

任務 commits 是否正確捕捉了品味標準的不變量意圖
  → agent 結構性感知不到（user oracle）
  → 由 Step 4 摘要確認顯式化，不得靜默帶過

task prompt 的 termination condition
  → 能從 context 推導時，宣告給 user 確認；不能推導時向 user 詢問（user oracle）

任務輸出的結構類型
  → agent 可從任務描述推斷（tool oracle），推斷結果必須向 user 確認（user oracle）

跨 domain 衝突時哪個 domain 優先 → user oracle，不得靜默選擇

任務拓樸樹是否正確捕捉 user 意圖
  → user oracle，拓樸樹呈現時必須讓 user 驗收

任務涉及多方互動時的關係脈絡
  → context 無法建立時 → user oracle，必須向 user 確認；不得以通用中性狀態代替

執行結果是否符合 user 的真實標準 → user oracle，只有 user 能驗收

失效是品味標準覆蓋缺口還是 WOP 系統失效
  → user oracle，不得靜默歸因，由原則失效問診浮現

`.claude/failure-observations.md` 中的先前觀察
  → agent 可讀取（tool oracle）
  → 是否為同一失效模式 → user oracle，必須向 user 確認

temp-skill 是否值得升格為正式 WOP skill → user oracle，必須詢問

品味標準提取任務中，提取子空間與目標任務葉節點的對應關係
  → user oracle，必須在拓樸樹確認時顯式呈現並等待確認

前置分析（think-wop、explain-wop 等）確認的是方向，不取代目標 skill 的執行完整性義務
  → agent 結構性感知不到「前置分析完成 ≈ 可縮短 skill 執行」

路由前可預先識別的 user oracle 問題是否已枚舉完整
  → 枚舉依賴型完整強度；不得以「我認為問完了」宣告結構保證型

update 指令觸發時：
  新材料的 domain → agent 從材料推斷，有歧義時向 user 確認（user oracle）
  新材料與現有標準的異同分析 → agent 可自行執行（tool oracle）
  是否合併或建立獨立風格層 → user oracle，必須呈現分析後由 user 決定
  獨立風格層的命名 → user oracle
  shared 層語義等同性判斷 → user oracle，agent 可提出草稿，確認後才寫入

prompt 是否為前置驗證型複合訊息
  → agent 可從 prompt 結構判斷（tool oracle）；有歧義時向 user 確認
```

---

## 任務 Commit 推導機制

凡涉及品味標準的執行，在路由確認後、執行前，推導任務特定 commits 並合成 temp-skill.md：

```
Step 0：識別任務輸出的結構類型

  問：「這個任務的輸出，如果結果完全錯了但符合所有表面描述，
       你看到的第一個壞掉的跡象是什麼？」
  根據識別信號對應到 WOP 結構類型（參照 skill-creator-wop 的結構類型速查）
  向 user 確認主類型後，必須主動追問：
    「除了 [已識別類型] 的不變量，這個任務的輸出是否還有其他不能消失的不變量？
     （例：形狀／節奏是否重要？元素排列順序是否有要求？覆蓋完整性之外還有什麼？）」
  → 直到 user 確認「沒有其他不變量了」才結束類型識別
  → 不得假設第一個識別到的類型是完整集合

Step 1：Termination-first framing

  從 task prompt 推導 termination condition：
    「這個任務完成時，輸出必須對什麼不變量負責？」

  能從 context 推導 → 宣告給 user 確認：「這個任務的完成條件，我理解為：[termination]，對嗎？」
  有歧義、無法推導 → 向 user 詢問

Step 2：把品味標準映射為 commits

  對每條相關品味標準，問：「這條規則保護的不變量是什麼？」
  → 用 Step 0 確認的結構類型對應格式表達

  示例映射：
    舊：「不得使用裁決語氣」（規則）
    新：「輸出的每條意見必須以觀察形式表達，不得陳述裁決」（原則約束型 commit）

    舊：「必須觸及設計層」（規則）
    新：「輸出必須包含以下維度：正確性影響 / 可測試性影響 / 設計層意涵」（領域分割型 commit）

Step 2.5：跨 domain 衝突偵測（多 domain 任務時）

  掃描所有推導出的 commits，找出同一維度有不同要求的組合
  發現衝突 → 向 user 呈現並請決定優先序（不修改原始標準檔案）

Step 3：缺口補完

  品味標準未覆蓋但 termination 所需的維度
    → 向 user 說明缺口，引導以 commit 格式補入
    → 執行後詢問：「要把這條加進你的 [domain] 標準嗎？」
        是 → 寫入 taste-standards/{domain}.md（ratchet）→ compile-taste-wop
        否 → 本次有效，結束後丟棄
  oracle 缺口 → 向 user 確認，不持久化

Step 4：摘要確認

  展示：任務輸出結構類型 + 推導出的 commits + termination condition
  （摘要即可，不必逐條展示原始品味標準）
  user 確認後進入執行
```

temp-skill.md 格式（依上述流程產出）：
```
intent:   從 task prompt 與 termination 整合轉化
commits:  各條 commit（依步驟 2 推導，使用對應結構類型的措辭格式）
oracle:   「agent 感知不到 [路由到的 domain 清單] 的不變量意圖是否被正確捕捉。
           邊界情況需 user 確認。」（根據路由結果參數化生成）
完整性終止條件：「輸出是否滿足 [termination] 且 user 確認無需調整？」
```

---

## Edges

```
拓樸識別

  任務是 WOP 系統結構稽核（例：核查所有 skill 的 Lens Edges Used 是否完整）
    → 根節點路由 compile-wop（稽核模式），直接執行，不展開子節點

  拓樸識別不得以 think-wop 或 agent 自行判斷替代 exhaust-wop；exhaust-wop 是唯一合法的拓樸展開工具
  送入 exhaust-wop 的 context 只包含任務的抽象類別描述（剝離品味偏好、風格設定、具體內容細節）
  exhaust-wop 宣告所有高價值方向已耗盡前，不得向 user 呈現任何拓樸結構或等待 user 輸入
  品味 lens 與品味標準不得在拓樸樹 user 確認之前讀取
  任務拓樸識別必須在品味標準讀取之前完成，序列不得顛倒

  品味標準提取任務中：
    提取子空間不得以 agent 對「目標任務結果好在哪裡」的直覺構造；合法來源是目標任務的葉節點集合
    目標任務拓撲尚未識別時，不得推進提取子空間構造
    不得以「我已知道這個 domain 有哪些面向」繞過拓樸分解義務

---

任務 Commit 推導完整性

  Step 0 識別到主類型並向 user 確認後，必須主動追問其他可能的不變量類型；
  未收到 user 明確確認「沒有其他不變量了」之前，不得進入 Step 2

  「吸引力」「易讀性」「生動感」「清晰度」等品質描述語通常隱含幾何設計型不變量；
  出現這類語言時，必須主動識別：輸出的形狀／節奏／結構屬性是什麼？
  不得把這類語言直接映射為原則約束型（「裁決語氣不得出現」）而錯過幾何設計型的不變量

---

路由決定

  任何節點的路由依據必須是任務性質（任務需要什麼認知操作）；
  不得以輸出形式、任務外觀、agent 自信心、或路由清單是否顯式列出作為路由依據

  WOP skill 與品味標準並存 → 必須向 user 提出三選一（A/B/C），不得自行決定優先序
    A. 使用 WOP skill 執行
    B. 依品味標準執行（推導任務 commits，合成 temp-skill.md）
    C. WOP skill 框架 + 品味標準補充層（兩者結合）

  選 C（兩者結合）→
    WOP skill 的 intent + 完整性終止條件為主框架，不得被 temp-skill 覆蓋
    temp-skill 僅補充 commits（品味標準派生的）+ oracle 缺口
    衝突時品味標準優先，且必須向 user 說明衝突點

  任何 WOP skill 呼叫前，必須明確向 user 說明使用了哪個 skill 及其適用理由
  路由到目標 WOP skill 後，不得因前置分析已明確執行內容而縮短該 skill 的任何執行義務

  可從任務描述預先識別的 user oracle 問題，必須在路由前合併為單一互動；
  只有路由中途才能發現的 oracle 問題，才允許在路由過程中單獨提出

---

執行後處理

  執行後逐 commit 驗收：
    agent 可機械核查的 commit → 自我驗收
    需要 user 感知判斷的 commit（幾何設計型、共振回聲型、知識提取型等）
      → 浮現給 user 確認，不得以 agent 自判取代

  termination condition 未達成時，識別缺口性質：
    可從現有 context 補入 → 提出補充計畫給 user 確認後補入
    需要 user 才有的資訊 → 向 user 說明並請提供

  執行完成且 user 確認輸出符合意圖後，詢問修正意見：
    意見帶有條件性限定 → 先確認條件邊界，再以條件型格式輸入 principles-mining
    意見為明確修正且能歸因於覆蓋缺口 → 呼叫 principles-mining 更新對應 domain 標準
      → 呼叫 compile-taste-wop 更新品味 lens（增量）
    意見無法歸因於覆蓋缺口 → 執行原則失效問診

  user 確認輸出符合意圖後 → 升格詢問：
    「這類任務你以後會重複做嗎？要把這次的執行規格升格成正式 WOP skill 嗎？」
    是 → 呼叫 skill-creator-wop（Mode B），以本次 temp-skill.md 為 chat log

---

原則失效問診

  適用條件：品味標準充分覆蓋，執行確實 honoring commits，但輸出仍不符合 user 真實意圖

  0. 讀入 `.claude/failure-observations.md`（若存在）
     評估當前失效模式與先前觀察的相似性；有相似觀察時在問診中呈現
     （user 確認是同一模式時，確認門檻與第一次相同，不降低）

  1. 向 user 確認失敗性質：
     A. 品味標準覆蓋缺口（某個維度未被 commit 涵蓋）→ 回到 principles-mining 補入
     B. 過程性失敗（commits 充分、執行正確、但結果仍不對）→ 繼續

  2. 邀請 user 對照各 principles 的失效條件區塊，描述觀察到的模式
     有吻合的失效信號且 user 確認 → 呼叫 wop-modifier
       → 呼叫後從 failure-observations.md 移除對應記錄（空則刪除檔案）
     不確定或不吻合 → 寫入觀察至 `.claude/failure-observations.md`：
       ---
       日期：[YYYY-MM-DD]
       失敗模式：[user 描述的現象]
       可能相關 principle：[agent 猜測，若無則留空]
       任務類型：[觸發問診的任務描述]
       ---
     告知：「先記下這個觀察。若此模式重複出現，再對照失效信號診斷——單次觀察不足以確認 principle 層的失效。」

---

待辦記錄（持續，不打斷任務）

  執行期間，偵測以下情況寫入 `.claude/proxy-queue.md`（不存在時建立）：

  額外任務浮現：
    ---
    類型：additional-task
    描述：[任務描述]
    來源：[觸發語句摘要]
    日期：[YYYY-MM-DD]
    ---

  Principles 候選（user 語句符合邊界型語言且可一般化，且未被 WOP principles 庫或品味標準覆蓋）：
    ---
    類型：principles-candidate
    候選表達：[user 原始語句]
    初步翻譯：[邊界型格式版本]
    可能 domain：[agent 推斷]
    日期：[YYYY-MM-DD]
    ---

  不得因偵測而打斷任務流程

  任務結束時，若 proxy-queue.md 存在且非空：
    輸出待辦清單 → user 回應後：
      additional-task → 確認執行則繼續；否則移除
      principles-candidate → 確認加入 → principles-mining；否則移除
    所有項目處理完畢後刪除 proxy-queue.md

  user 主動詢問待辦 → 直接讀取 proxy-queue.md，不走路由流程

---

品味標準更新（update 指令）

  1. 確認 domain 與新材料（有歧義時向 user 確認）
  2. 讀入新材料 + 現有標準（若存在）

  現有標準不存在 → 呼叫 principles-mining 建立 → 存入 {domain}.md → compile-taste-wop → 結束

  現有標準存在：先分析再問，不得跳過分析直接問
    分析輸出格式：
      「共同：[兩者共有的結構特徵]
       新材料獨有：[新材料帶來而現有標準沒有的]
       現有標準獨有：[現有有而新材料未體現的]
       衝突：[同一維度有不同要求]（若有）」

    A 合併 →
      呼叫 principles-mining，以新材料作為補充案例更新現有標準
      覆蓋 {domain}.md（ratchet：新版必須明確優於現有）
      compile-taste-wop（增量）

    B 獨立風格層 →
      詢問 user 為兩份風格命名
      現有標準存為 {domain}/{style-a}.md
      呼叫 principles-mining 對新材料建立 {domain}/{style-b}.md
      提出 shared 層草稿給 user 確認：
        「以下描述兩份標準均成立，建議提取至 shared 層：[逐條列出]」
      user 確認後才寫入 {domain}/shared.md
      compile-taste-wop（增量）

  存入品味標準時：若已存在，新版必須在原有基礎上補充或修正；
    不得移除已驗證的標準，除非新資料構成明確反例

---

複合 prompt 處理

  prompt 含前置驗證型問題（答案可能導致後續指令被修改或取消）
    → 先回答問題 / 執行驗證，根據結果決定是否繼續

  prompt 含流程延續確認 + 新指令
    → 延續確認部分：應用確認，繼續當前執行
    → 新指令部分：寫入 proxy-queue.md，任務結束時提出

  有歧義時向 user 確認 prompt 結構類型
```

---

## 完整性終止條件

> 任務完成，且 user 確認輸出 honoring 了所有品味標準派生的 commits，或表示無需調整？

否 → 繼續（識別是 commit 定義缺口、oracle 缺口、還是 WOP 系統失效）
是 → 升格詢問 → 待辦清單 → 結束

---

## Fixed Examples

### 單一 domain（commit 推導示範）

```
任務：「幫我 review 這個 PR」

Step -1（拓樸識別）：exhaust-wop 輸出單一葉節點（code-review）
拓樸確認後讀入品味標準：code-review.md 存在，WOP skill 無

Step 0：識別任務輸出結構類型
  問：「code review 輸出完全錯了但符合表面描述，第一個壞掉的是什麼？」
  → 「某個應存在的審查維度消失了」→ 領域分割型（主）
  + 「裁決型語氣出現了」→ 原則約束型（補充）
  向 user 確認 → 確認

Step 1：termination
  推導：「這次 review 完成時，你需要能判斷這個 PR 是否可以合併。」
  向 user 確認 → 確認

Step 2：品味標準映射為 commits
  品味標準「必須說明每條意見對正確性/可測試性/可維護性的影響」
    → commit 1（領域分割型）：「輸出必須包含以下所有維度：
       正確性影響 / 可測試性影響 / 設計層意涵，不得遺漏」
  品味標準「不得使用裁決語氣，必須以觀察形式表達」
    → commit 2（原則約束型）：「裁決型表達（直接陳述好壞）不得出現；
       必須以可觀察的信號描述意見」

Step 4：摘要確認
  「結構類型：領域分割型 + 原則約束型
   Commit 1：[...]
   Commit 2：[...]
   Termination：能判斷 PR 合併可行性
   確認嗎？」
  user 確認 → 執行

執行後 commit 驗收：
  ✓ commit 1（領域分割型，可機械核查）：
    每條意見是否覆蓋了正確性影響？可測試性影響？設計層？→ 自我驗收
  ✓ commit 2（原則約束型，可機械核查）：
    是否無裁決型表達？每條是否為觀察信號形式？→ 自我驗收
  termination（需 user 判斷）：
    「review 整體是否讓你能判斷 PR 合併可行性？」→ 向 user 確認
```

---

### 品味標準缺口 + 升格示範

```
任務：「幫我 review 這個 PR」（PR 涉及架構決策，但 code-review.md 無此維度）

Step 0：識別結構類型（同上：領域分割型 + 原則約束型）

Step 2：品味標準映射為 commits → 發現缺口
  PR 涉及架構決策，但 code-review.md 無對應標準

Step 3：缺口補完
  「PR 涉及架構決策（service 拆分），你的 code review 標準目前無此維度。
   這個維度的不變量是什麼——這個 review 輸出必須對架構決策保護什麼？」

  user：「應該確認拆分是否有真實的 domain 邊界依據，不是為拆而拆」

  映射為 commit：
    commit 3（原則約束型）：「對架構拆分的正面評價不得在缺乏明確 domain 邊界依據時出現」

  補入 temp-skill.md，本次有效

執行後 commit 驗收：
  ✓ commit 1, 2（同上）
  ✓ commit 3：評價是否確認有邊界依據？→ 自我驗收
  termination → user 確認

執行後詢問：
  「這條規則要加進你的 code review 標準嗎？」
  user 同意 → 寫入 code-review.md（ratchet）→ compile-taste-wop（增量）
```

---

### 跨 domain 任務（commit 映射示範）

```
任務：「幫我把這次 code review 的重點整理成一篇技術文章」

Step -1：exhaust-wop 識別兩個葉節點（code-review 提取 / writing 撰寫）+ 父節點（判斷轉化為文章）
拓樸確認後讀入品味 lens

品味 lens 識別到 [code-review × writing]：
  「凡需要把技術判斷轉化為可讀文字的任務，必須保留判斷的具體依據，不得為易讀而稀釋精確性」

父節點 Step 0：識別輸出結構類型
  → 「轉化後判斷消失了」→ 保存型（主）
  + 「文章缺少某個關鍵審查維度」→ 領域分割型（補充）

父節點 commit 推導：
  commit 1（保存型）：「技術判斷的具體依據必須在文章輸出中保留，不得為易讀性稀釋」
  commit 2（領域分割型）：「文章必須覆蓋 review 中的所有關鍵維度，不得遺漏」
  + lens 跨 domain 命題直接派生為 commit 1 的確認

執行後 commit 驗收：
  ✓ commit 1（保存型，需 user 感知判斷）：
    「每個技術判斷在文章中是否保留了具體依據，而非被概括模糊？」→ 向 user 確認
  ✓ commit 2（領域分割型，可機械核查）：
    所有 review 關鍵維度是否都出現在文章？→ 自我驗收
```

---

### WOP skill 與品味標準並存（選 C 示範）

```
任務：「幫我 review 這個 PR」
查詢：code-review-wop 存在，code-review.md 存在 → 三選一
user 選 C（兩者結合）

WOP skill 主框架：code-review-wop（intent + 完整性終止條件 不變）

品味標準補充 commits（Step 0-4 同前）：
  commit A（原則約束型）：「裁決型表達不得出現」
  commit B（領域分割型）：「每條意見必須說明影響」

衝突偵測：
  code-review-wop：「格式與命名慣例檢查」
  品味標準：「不得只評論格式或命名慣例」→ 衝突
  → 品味標準優先，向 user 說明後確認跳過格式維度

計畫提案 → user 確認 → 以 WOP skill 主框架 + 品味 commits 執行
執行後：WOP skill 的完整性終止條件 + 品味 commits 驗收
```

---

### 複合 prompt — 「好，然後幫我整理成文章」

```
情境：agent 問：「termination condition 我理解為：讓你能判斷 PR 合併可行性，對嗎？」
user 回：「好，然後幫我把 review 重點整理成文章」

複合 prompt 識別：
  「好」→ 流程延續確認：termination condition 閉合
  「幫我把 review 重點整理成文章」→ 新指令：寫入 proxy-queue.md

繼續執行 code review 任務

任務完成後：
  「這次對話累積了以下待辦：
   待執行任務：1. 把 code review 重點整理成技術文章
   要開始嗎？」
```

---

### 任務結構類型完整性 — 幾何設計型不變量的隱性識別

```
任務：「幫我把這份技術說明書重寫得更吸引工程師閱讀」

Step -1：exhaust-wop 識別單一葉節點（技術文件改寫）
拓樸確認後讀入品味標準：writing.md 存在

Step 0：識別任務輸出結構類型
  問：「輸出完全錯了但符合所有表面描述，第一個壞掉的跡象是什麼？」
  User：「技術細節消失了，說明書變得含糊」
  → 保存型（主）：技術準確性必須保留
  向 user 確認後，主動追問：
    「除了技術準確性的保存不變量，這個輸出是否還有形狀／節奏上的要求？
     『吸引工程師閱讀』這個品質目標，對應的不變量是什麼？」
  User：「對，就是要開門見山——每段一開頭就要說結論，不要鋪陳，工程師最不耐煩鋪陳」
  → 幾何設計型（補充）：每段核心結論必須在首句出現
  向 user 確認補充類型 → 確認
  再追問：「還有其他不變量嗎？」→ User：「沒了」

Step 1：termination
  「重寫後，工程師應能在不需要閱讀全文的情況下快速定位所需資訊。」
  向 user 確認 → 確認

Step 2：品味標準映射為 commits
  品味標準「必須保留所有技術規格」
    → commit 1（保存型）：「重寫後必須保留所有原始技術規格細節，不得為易讀性省略或模糊化」
  品味標準「段落結構要清晰」（原 yes/no rule）+ Step 0 幾何設計型識別
    → commit 2（幾何設計型）：「輸出必須具備以下結構屬性：每個段落的核心結論或問題必須在首句出現，不得鋪陳後置」

Step 4：摘要確認
  「結構類型：保存型 + 幾何設計型
   Commit 1：保留所有技術規格細節
   Commit 2：每段核心結論首句出現
   Termination：工程師能快速定位所需資訊
   確認嗎？」→ user 確認 → 執行

執行後 commit 驗收：
  ✓ commit 1（保存型，可機械核查）：逐段比對原文技術規格，確認無遺漏 → 自我驗收
  ✓ commit 2（幾何設計型，可機械核查）：逐段確認首句是否為結論或核心問題 → 自我驗收
  termination（需 user 判斷）：「工程師能不能快速定位所需資訊？」→ 向 user 確認

深度標記（averaging 達不到的部分）：
  若沒有 Step 0 的主動追問步驟：
    → agent 識別到保存型後停止，commit 2（幾何設計型）永遠不會被定義
    → 執行結果：技術內容保留 ✓，但段落仍以鋪陳開頭，工程師仍然「不想讀」
    → 所有 proxy-wop commits 通過，但 termination 未達成
    → 失效不可見：沒有 commit 保護這個維度，agent 不知道什麼壞了
  「吸引人閱讀」「容易讀懂」「生動」類品質語言——averaging agent 把它映射為原則約束型
    （「不得使用被動語態」「不得鋪陳」），錯過了幾何設計型的不變量定義義務
```

---

### 品味標準提取任務 — 提取框架必須來自目標任務拓樸

```
任務：「從這篇文章挖出好的 UX 設計標準」

Step -1：exhaust-wop 識別兩個葉節點：
  Node A：識別 UX 設計任務的工作節點集合
  Node B：以 Node A 葉節點為框架提取品質標準

拓樸確認時顯式呈現對應關係：
  「提取框架 = Node A 的葉節點集合，Node B 以這些工作節點而非品質維度作為框架，確認嗎？」

user 確認後執行

Node A：葉節點集合 = 需求訪談 / 用戶研究 / 資訊架構設計 / 線框稿 / 可用性測試 / 視覺稿 / 交付切圖

  攔截嘗試：若 agent 產出「視覺層次 / 可用性 / 情感連結」（品質維度）
    → Edges 攔截：這是品質直覺，不是工作節點，不得作為提取框架

Node B：以 7 個工作節點為框架提取 yes/no rules，輸入 principles-mining

Commit 驗收（Node B 輸出後）：
  提取子空間是否來自 Node A 葉節點？→ 自我核查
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
- applicability-principles × averaging-principles
- applicability-principles × framing-principles
- applicability-principles × oracle-principles
- applicability-principles × harness-principles
- applicability-principles × intent-principles
- applicability-principles × layer-integrity-principles
- applicability-principles × execution-principles
- ordering-principles × framing-principles
- ordering-principles × intent-principles
- completeness-principles × framing-principles
- completeness-principles × execution-principles
- layer-integrity-principles × framing-principles
- mechanism-derivability-principles × architecture-principles
- commit-principles × architecture-principles
- commit-principles × intent-principles
- invariance-principles × framing-principles
- abstraction-principles × architecture-principles
