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

### 保存型
輸出必須保留品味標準所定義的不變量；
品味標準的覆蓋範圍不得因路由決定、拓樸切分、或執行縮短而靜默縮減。

### 序列完整型
任務拓樸識別（S₁）必須在品味標準讀取（S₂）之前完成，序列不得顛倒；
不變量：拓樸識別不受品味染色。

### 領域分割型
任務涉及的每個認知維度 {D₁, D₂, ..., Dₙ} 必須有對應標準覆蓋（品味標準或 WOP skill），
或以顯式缺口標記呈現給 user；不得有靜默未覆蓋的維度。

### 原則約束型
所有屬於 user oracle 域的問題必須在執行前確認；
不得在執行中以靜默假設替代 user 確認。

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

temp-skill.md 合成時，yes/no rules 是否全部被正確套用
  → agent 結構性感知不到（user oracle）
  → 由 temp-skill.md 的 oracle 宣告顯式化，不得靜默帶過
  → oracle 宣告根據路由到的 domain 清單參數化生成，不從規則內容推導

task prompt 的 termination condition
  → 能從 context 推導時，宣告給 user 確認；不能推導時向 user 詢問（user oracle）

validate 是否足以作為 termination 的近似
  → 不確定時向 user 確認（user oracle）；補充的 termination 描述為任務特定，不持久化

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

前置分析（think-wop、explain-wop 等）確認的是方向，不取代目標 skill 的驗收完整性義務
  → agent 結構性感知不到「前置分析完成 ≈ 可縮短驗收階段」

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

## temp-skill.md 合成機制

凡涉及品味標準的執行，在路由確認後、執行前，動態合成 temp-skill.md：

```
Step 0：Termination-first framing

  從 task prompt 推導 termination condition：
    「這個任務完成時，user 或任務接收方需要獲得什麼才算成功？」

  能從 context 推導：
    → 宣告推導結果給 user 確認：「這個任務的完成條件，我理解為：[termination]，對嗎？」
  有歧義、無法推導：
    → 向 user 詢問：「這個任務，什麼樣的輸出算完成？」

  termination 確認後，反推需求：
    ① edges 缺口：達成 termination 所需但 yes/no rules 未覆蓋的維度
    ② oracle 缺口：執行涉及 agent 結構性感知不到的判斷
    ③ validate 需要核查哪些才能驗收 termination

Step 1：Draft

  intent:   從 task prompt 與 Step 0 的 termination 整合轉化
  edges:    路由到的所有品味標準 yes/no rules（全部）
  oracle:   參數化宣告——
            「agent 感知不到 [路由到的 domain 清單] 的 yes/no rules
             是否全部被正確套用於此輸出。邊界情況需 user 確認。」
            （根據路由結果自動生成，不從規則內容推導）
  validate: 對應每條 yes/no rule 的核查項 + Step 0 反推的 termination 驗收項

Step 1.5：跨 domain 衝突偵測（多 domain 任務時）

  掃描所有 edges，找出同一維度有不同要求的規則組合
  發現衝突 → 向 user 呈現並請決定優先序（不修改原始標準檔案）

Step 2：缺口補完

  tool oracle 缺口 → 提出補充計畫給 user 確認後補入
  user oracle 缺口 → 向 user 說明並請提供資訊後補入（不持久化）
  品味標準覆蓋缺口 → 向 user 說明缺口，輕量邊界翻譯確認後補入
    執行後詢問：「要把這條加進你的 [domain] 標準嗎？」
      是 → 寫入 taste-standards/{domain}.md（ratchet）→ compile-taste-wop
      否 → 本次 temp-skill 結束後丟棄

Step 3：摘要確認

  展示合成結果摘要（含 termination condition 與缺口補完結果）
  （摘要即可，不必逐條展示每條 yes/no rule）
  user 確認後進入執行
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

  品味標準提取任務中：
    提取子空間不得以 agent 對「目標任務結果好在哪裡」的直覺構造；合法來源是目標任務的葉節點集合
    目標任務拓撲尚未識別時，不得推進提取子空間構造
    不得以「我已知道這個 domain 有哪些面向」繞過拓樸分解義務

---

路由決定

  任何節點的路由依據必須是任務性質（任務需要什麼認知操作）；
  不得以輸出形式、任務外觀、agent 自信心、或路由清單是否顯式列出作為路由依據

  WOP skill 與品味標準並存 → 必須向 user 提出三選一（A/B/C），不得自行決定優先序
    A. 使用 WOP skill 執行
    B. 依品味標準執行（合成 temp-skill.md）
    C. WOP skill 框架 + 品味標準補充層（兩者結合）

  選 C（兩者結合）→
    WOP skill 的 intent + termination 為主框架，不得被 temp-skill 覆蓋
    temp-skill 僅補充 edges / oracle / validate
    衝突時品味標準優先，且必須向 user 說明衝突點

  任何 WOP skill 呼叫前，必須明確向 user 說明使用了哪個 skill 及其適用理由
  路由到目標 WOP skill 後，不得因前置分析已明確執行內容而縮短該 skill 的任何驗收階段

  可從任務描述預先識別的 user oracle 問題，必須在路由前合併為單一互動；
  只有路由中途才能發現的 oracle 問題，才允許在路由過程中單獨提出

---

執行後處理

  temp-skill 執行後：
    先對照 validate 清單核查，再額外驗收 termination condition（不得只清空 validate 清單）
    termination 未達成時，依缺口性質分別處理：
      tool oracle 內容 → 提出補充計畫給 user 確認後補入，再次核查
      user oracle 內容 → 向 user 說明並請提供資訊後補入，再次核查

  執行完成後，詢問 user 是否有補充案例或修正意見：
    意見帶有條件性限定 → 先確認條件邊界，再以條件型格式輸入 principles-mining
    意見為明確修正且能歸因於覆蓋缺口 → 呼叫 principles-mining 更新對應 domain 標準
      → 呼叫 compile-taste-wop 更新品味 lens（增量）
    意見無法歸因於覆蓋缺口 → 執行原則失效問診

  user 確認輸出符合標準後 → 升格詢問：
    「這類任務你以後會重複做嗎？要把這次的執行規格升格成正式 WOP skill 嗎？」
    是 → 呼叫 skill-creator-wop（Mode B），以本次 temp-skill.md 為 chat log

---

原則失效問診

  適用條件：品味標準充分覆蓋，執行確實遵循規則，但輸出仍不符合 user 真實標準

  0. 讀入 `.claude/failure-observations.md`（若存在）
     評估當前失效模式與先前觀察的相似性；有相似觀察時在問診中呈現
     （user 確認是同一模式時，確認門檻與第一次相同，不降低）

  1. 向 user 確認失敗性質：
     A. 標準覆蓋缺口 → 回到 principles-mining 補入對應標準
     B. 過程性失敗（標準充分、過程照走、但結果仍不對）→ 繼續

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
    user 回應後，從 proxy-queue.md 移除已處理項目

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

## Validate

```
保存型 commit

執行輸出中，品味標準定義的不變量是否存活？
是否有任何維度被靜默縮減而未通知 user？
temp-skill.md 是否包含所有路由到的 domain 的 yes/no rules（而非部分）？
temp-skill.md 的 validate 是否同時包含 yes/no rules 核查項與 termination 驗收項？
執行後是否先對照 validate 清單核查，再額外驗收 termination condition？

---

序列完整型 commit

品味 lens 與品味標準是否在拓樸樹 user 確認之後才讀取？
exhaust-wop 是否在品味讀取前完成了拓樸識別？
exhaust-wop 宣告所有高價值方向已耗盡前，是否沒有向 user 呈現任何拓樸結構？
品味標準提取任務中，提取子空間是否確認來自目標任務葉節點，而非品質直覺？

---

領域分割型 commit

任務的每個認知維度是否都有對應覆蓋或顯式缺口標記？
有未覆蓋的維度時，是否在執行前標記並詢問 user？
是否識別了任務涉及的所有相關 domain，而非只識別單一 domain？

---

原則約束型 commit

所有 user oracle 問題是否在執行前確認？
是否有任何靜默假設替代了 user 確認？
temp-skill.md 的 oracle 是否為參數化宣告（根據路由到的 domains），而非從規則內容推導？
可從任務描述預先識別的 user oracle 問題，是否在路由前合併為單一互動？

---

機制完整性

拓樸識別是否以 exhaust-wop（而非 think-wop 或 agent 自行識別）作為唯一拓樸展開工具？
任何節點的路由依據是否為任務性質（認知操作類型），而非輸出形式或 agent 自信心？
WOP skill 與品味標準並存時，是否向 user 提出了三選一，而非自行決定？
選 C（兩者結合）時，WOP skill 的 intent + termination 是否為主框架？
呼叫任何 WOP skill 前，是否說明了使用理由？
路由到目標 WOP skill 後，是否執行了該 skill 的完整驗收階段？
termination condition 未達成時，是否依缺口性質分別處理（tool oracle / user oracle）？
update 指令且現有標準存在時，是否先呈現分析再詢問 user？
update 指令且 user 選擇獨立風格層時，是否先向 user 確認 shared 層草稿才寫入？
user 的修正意見若帶有條件性限定，是否先確認條件邊界再輸入 principles-mining？
任務失敗且意見無法歸因於覆蓋缺口時，是否執行了原則失效問診？
原則失效問診中，是否引導 user 自行對照失效條件區塊，而非替 user 判斷哪個 principle 失效？
問診前是否讀入 failure-observations.md（若存在）並評估相似性？
問診確認有吻合且 user 確認後，是否呼叫了 wop-modifier，並移除對應觀察記錄？
前置驗證型複合訊息，是否先回答問題再繼續執行？
執行中偵測到的額外任務和 principles 候選，是否寫入 proxy-queue.md 而非打斷任務？
任務結束時，proxy-queue.md 若存在且非空，是否輸出了待辦清單？
principles 候選篩選是否完成兩步查詢（WOP principles 庫 + 對應 domain 品味標準）？
user 確認輸出符合標準後，是否詢問了升格意願？
```

---

## 完整性終止條件

> 任務完成，且 user 確認輸出符合其品味標準，或表示無需調整？

否 → 繼續修正（識別是品味標準覆蓋缺口、oracle 缺口、還是 WOP 系統失效）
是 → 升格詢問 → 待辦清單 → 結束

---

## Fixed Examples

### 單一 domain（temp-skill.md 生成示範）

```
任務：「幫我 review 這個 PR」

品味 lens 不存在（標準檔案尚少，未 compile）

Step -1：拓樸識別
  exhaust-wop 輸出：單一葉節點（code-review 技術判斷）
  拓樸樹呈現給 user 確認

拓樸確認後讀入品味標準：
  domain：code-review
  WOP skill：無
  品味標準：code-review.md 存在

充分性檢查：code-review 維度 → 覆蓋 ✓

路由：只有品味標準 → 合成 temp-skill.md

Step 0：termination-first framing
  推導：「review 完成時，你需要知道這個 PR 是否可合併，以及哪裡需要修改。」
  宣告給 user 確認 → 確認
  反推缺口：無（yes/no rules 已足夠支撐此 termination）

temp-skill.md 合成：
  intent:   「對這份 PR 產出讓 user 能判斷合併可行性的 code review」
  edges:    必須說明每條意見對正確性/可測試性/可維護性的影響
            必須觸及設計層，不得只評論格式
            不得使用裁決語氣，必須以觀察形式表達
  oracle:   「agent 感知不到 [code-review] 的 yes/no rules 是否全部被
             正確套用於此 review。邊界情況需 user 確認。」
  validate: ① 每條意見是否說明了影響？
            ② 是否觸及設計層？
            ③ 語氣是否為觀察而非裁決？
            ④ review 整體是否讓 user 能判斷 PR 合併可行性？（termination 驗收）

摘要確認 → user 確認 → 執行 → validate 核查 ✓ → termination 驗收 ✓

執行後：
  「有沒有這次 review 哪裡不符合期待，或應該加入標準的情況？」→ 無 → 結束
```

---

### edges 缺口 + 升格示範

```
任務：「幫我 review 這個 PR」（code-review.md 只有 2 條規則，PR 涉及架構決策）

temp-skill.md 合成中，Step 0 識別缺口：
  PR 涉及架構決策評估，但 code-review.md 無對應規則

向 user 說明缺口：
  「PR 涉及架構決策（service 拆分），目前你的 code review 標準沒有這個維度。
   你在架構決策評估上的要求是什麼？」

user：「應該先問這樣拆是否對應實際的邊界，還是純粹為了拆而拆」

輕量邊界翻譯：
  「翻譯成規則：不得在架構拆分沒有明確 domain 邊界依據的情況下給出正面評價，對嗎？」

user 確認 → 補入 temp-skill.md（本次有效）

執行 → validate 核查

執行後詢問：
  「這條規則要加進你的 code review 標準嗎？」
  user 同意 → 寫入 code-review.md（ratchet）→ compile-taste-wop（增量）
```

---

### 跨 domain 任務（品味 lens 路由示範）

```
任務：「幫我把這次 code review 的重點整理成一篇技術文章」

Step -1：exhaust-wop 識別兩個葉節點：
  Node A：技術判斷提取 → [code-review]
  Node B：技術文章撰寫 → [writing]
  父節點：判斷轉化為文章（統合 A+B）

拓樸確認後讀入品味 lens，識別到：
  [code-review × writing] 凡需要把技術判斷轉化為可讀文字的任務，
    必須保留判斷的具體依據，不得為了「易讀」而稀釋精確性

充分性檢查：全維度覆蓋 ✓

路由：只有品味標準 → 各節點合成 temp-skill.md

父節點 temp-skill.md（統合層）：
  intent:   「把 code review 重點轉化為技術文章」
  edges:    [code-review.md + writing.md 的 yes/no rules]
            + [lens 跨 domain 命題：不得為易讀稀釋技術判斷精確性]
  oracle:   「agent 感知不到 [code-review × writing] 的 yes/no rules
             是否全部被正確套用。邊界情況需 user 確認。」
  validate: ① 每個判斷是否保留了具體依據？
            ② 技術精確性是否未被易讀性稀釋？

計畫提案（含具體規則引用）→ user 確認 → 執行 → validate 核查 + 詢問修正意見
```

---

### WOP skill 與品味標準並存（選 C 示範）

```
任務：「幫我 review 這個 PR」

識別 domain：code-review
查詢結果：WOP skill：code-review-wop 存在 / 品味標準：code-review.md 存在

路由：WOP skill 與品味標準並存 → 提出三選一
user 選 C（兩者結合）

合成 temp-skill.md（補充層）：
  edges:    [code-review.md 的 yes/no rules]
  oracle:   「agent 感知不到 [code-review] 的 yes/no rules 是否全部套用。」
  validate: ① 每條意見是否說明了影響？ ② 語氣是否為觀察而非裁決？
  ※ intent 與 termination 由 code-review-wop 的主框架提供

衝突偵測：
  code-review-wop：「格式與命名慣例檢查」
  code-review.md：「不得只評論格式或命名慣例」→ 衝突
  品味標準優先，向 user 說明後確認跳過格式維度

計畫提案 → user 確認 → 以 WOP skill 主框架 + temp-skill 補充層執行
執行後：validate 核查 + 詢問修正意見
```

---

### 複合 prompt — 「好，然後幫我整理成文章」

```
情境：code review 任務進行中，agent 問：
  「termination condition 我理解為：產出讓你判斷 PR 合併可行性的意見清單，對嗎？」

user 回：「好，然後幫我把 review 重點整理成文章」

複合 prompt 識別：
  「好」→ 流程延續確認：應用確認，termination condition 閉合
  「幫我把 review 重點整理成文章」→ 新指令：寫入 proxy-queue.md

  proxy-queue.md 寫入：
    ---
    類型：additional-task
    描述：把 code review 重點整理成技術文章
    來源：「幫我把 review 重點整理成文章」
    日期：2026-05-25
    ---

繼續執行 code review 任務

任務完成後：
  「這次對話累積了以下待辦：
   待執行任務：1. 把 code review 重點整理成技術文章
   要開始嗎？」

深度標記：
  若沒有複合 prompt 規則：
    → agent 可能整體歸為「純執行指令」→ termination condition 懸空未閉合
    → 或整體歸為「流程延續」→ 「整理成文章」被靜默丟棄
  分部處理讓兩個部分各自歸到正確路徑
```

---

### 品味標準提取任務 — 提取框架必須來自目標任務拓樸

```
任務：「從這篇文章挖出好的 UX 設計標準」

Step -1：exhaust-wop 識別兩個高價值葉節點：
  Node A：識別 UX 設計任務的工作節點集合 → [task-analysis]
  Node B：以 Node A 葉節點為框架提取品質標準 → [principles-mining]

拓樸樹確認時，顯式呈現對應關係：
  「提取框架 = Node A 的葉節點集合（UX 設計任務工作節點），
   Node B 將以這些節點而非品質維度作為提取框架，確認嗎？」

user 確認後執行：

Node A：識別 UX 設計任務拓樸
  → 葉節點集合：需求訪談 / 用戶研究 / 資訊架構設計 / 線框稿 / 可用性測試 / 視覺稿 / 交付切圖

  失效嘗試：若 agent 產出「視覺層次 / 可用性 / 情感連結 / 資訊架構」（品質維度）：
    → Edges 攔截：這四項是品質維度，不是工作節點，不得作為提取框架

Node B：以上述 7 個工作節點為框架提取標準
  → 對文章中每個工作節點的描述提取 yes/no rules

Validate 核查：
  ① 提取子空間來自目標任務葉節點集合，非品質直覺 ✓
  ② 每個節點均有對應 yes/no rules 提取 ✓
  ③ 對應關係已在拓樸確認時呈現給 user 確認 ✓

深度標記：
  ① 直接執行「挖標準」的 agent 會自行決定提取維度，等同於在品質直覺空間取平均
  ② exhaust-wop 把「識別目標任務拓樸」識別為高價值前置方向，強制任務結構先於品質維度存在
  ③ 攔截點在 Node A 執行結果，而非 Node B 的提取行為——failing fast 在框架構造層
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
- ordering-principles × framing-principles
- ordering-principles × intent-principles
- completeness-principles × framing-principles
- completeness-principles × execution-principles
- validation-principles × framing-principles
- applicability-principles × execution-principles
- layer-integrity-principles × framing-principles
- mechanism-derivability-principles × architecture-principles
- commit-principles × architecture-principles
- commit-principles × intent-principles
- invariance-principles × framing-principles
