---
name: intake-wop
description: "WOP 的歸納進料前端。把使用者剛察覺的一個真實工作落地缺口，轉成一張結構完整的「缺口卡」{現象學, 候選 commit, 首次可能存在點, 路由裁定, 建議自動化路徑}，使該缺口直接成為可餵入 WOP 發展的材料。與 attune-wop 配對：intake 是「學」的那半（缺口→指南針），attune 是「用」的那半（指南針下執行）；intake 把真實經驗（task-gap）歸納升成 WOP 材料。觸發時機：察覺到一個 agent 協作／工作落地缺口，想把它變成 WOP 材料，而非靠人腦慢慢反推。"
---

# intake-wop

## Intent

對使用者剛察覺的**一個**工作落地缺口，產出一張結構完整的「缺口卡」——
`{ 現象學, 候選 commit(s), 首次可能存在點, 路由裁定, 建議自動化路徑 }`——
使該缺口從「一團工作挫折感」轉為 WOP 母語材料，可直接餵入 WOP 發展。

**成功條件**：使用者讀完卡，能認出「這就是我剛才那個缺口，而且它現在已是輸出屬性語言」，且每一條候選不變量都帶有一個五型路由裁定（使用缺口／可推導・自發／可推導・不自發／新材料／非 WOP 材料）。

**主價值宣告**：本 skill 的最高頻產物是**焊接**——把使用者的手藝缺口（實作中累積、但沒寫成結構語言的經驗判斷），接到 WOP 裡早就明確表達過它的那條 principle 上，讓那條 principle 終於有一個實際被用上的時機（「焊接」＝為一個既有 principle 找到它對應的真實工作觸發點）。「使用缺口」裁定是合法且高價值的結果，不是失敗；「新材料」是低頻產物。

WOP 既有發展只有演繹腿（往自洽收斂），缺一條歸納進料腿。本 skill 補那條腿：缺口以「缺失的輸出不變量」進場——WOP 唯一原生會講的「結果該滿足什麼」語言——演繹層在下游才做事（推導哪條 principle/skill 保證該不變量）。落地感來自進場那一步，不來自演繹。

完整性終止條件見 Commit E completeness-termination。

---

## Oracle Decl

```
現象學捕捉忠實度
  → 只有使用者知道捕捉下來的現象學，是否真的對應他剛才感覺到的那個缺口
  → agent 可結構化記錄（tool oracle），但「是不是你那個缺口」只有 user 能驗收
  → Stage A 完成時顯式向 user 確認；不得以「記錄完整」替代「忠實」

結構位點 vs 運動技能的切分
  → craft 時刻裡，哪一塊是可焊進 WOP 的結構位點（instantiate 哪條 principle / implies 哪條不變量）、
    哪一塊是留在默會層的運動技能（實際 prompt 措辭、憑感覺抓的時機）——由 user 判定
  → agent 提出候選切分，user 確認
    （例：某條手藝是「偵測扇出邊界」這種講得出的結構規則 → 可焊入；
      還是純憑感覺、講不出所以然的肌肉記憶 → 留默會層）

路由裁定的「新材料」判定
  → 「此候選不變量不可由現有節點組合推導」是 mechanism-derivability 的雙向判斷
  → agent 給正向候選（現有組合到不了 + 非子集），但「真不可推導 / 真比現有更好」
    依賴 independent-rederivation（不持有本卡歷史的獨立 agent 重推）與 ratchet（明確優於現有）
  → 此兩步是 user-oracle / 設計決策；本 skill 只把「新材料」標為 provisional 種子，不直接改 repo

分解充分性
  → 缺口分解出的不變量集合是否涵蓋了所有子不變量，是枚舉依賴型判斷
  → agent 可能漏掉某條子不變量；邊界案例升格 user 確認
```

---

## Commits

**主類型宣告：Sequential Chain（六階段轉換）＋ Output Property（跨階段品質宣告）**

intake-wop 將單一缺口經六個有序、有狀態依賴的階段轉為缺口卡（固定次數、逐階段消費前階段輸出 → SC）；五條跨階段品質不變量以 OP commits 並存宣告（AND 語義）。

---

### Stage A：固定現場（SC）

**intent**：缺口的現象學已被捕捉並經 user 確認忠實——包含「當時想做什麼／agent 做了什麼／我為何不敢信或要校正」，趁感覺與記憶未衰退時固定下來。

**edges**：
- 容許 user 講不清楚（像 explain-wop）；agent 借 elicit-wop 提問框架把模糊的工作挫折逼成可記錄的現象學，但**答案由 user 提供（A-source），不得 agent 自答**——絕不以訓練先驗靜默填補
- 只捕捉結構位點所需的現象學，運動技能（措辭、憑感覺抓的時機）記為「默會殘渣」另置，不進入後續階段

**oracle**：現象學捕捉忠實度（見 Oracle Decl）

**validation**：
- 正向：現象學三要素（意圖／agent 行為／不信任或校正點）已記錄；user 已確認「這就是我那個缺口」
- 反向：若以 agent 自答替代 user 提供、或 user 未確認忠實即進入 Stage B，則此 stage 未通過

**completeness-termination**：現象學是否已記錄三要素且 user 確認忠實？

**output-compression**：`phenom:[現象學摘要] residue:[默會殘渣或none] user_confirmed:true`

**context-requirements**：N/A（chain 起點；輸入＝使用者剛察覺的一個工作落地缺口）

---

### Stage B：唸成負向不變量（SC）

**intent**：缺口已被表述為一條（或多條）負向不變量——「現在的輸出*缺少*哪一條我本來預期的屬性」——而非情緒或方法描述。

**edges**：
- 表述形式必須是「輸出缺少屬性 X」，X 是輸出屬性語言，不是「agent 應該做 Y」（後者是執行路徑，攔截）
- 負向不變量必須可由 Stage A 現象學直接導出，不得引入現象學未支撐的新內容

**oracle**：N/A（tool oracle：負向表述的合法性由 agent 對照 commit-principles 判斷）

**validation**：
- 正向：每條負向不變量為「輸出缺少屬性 X」形式，且可追溯至 phenom
- 反向：若表述為方法／步驟（「agent 該…」）、或引入 phenom 未支撐的內容，則此 stage 未通過

**completeness-termination**：缺口是否已表述為「輸出缺少屬性 X」形式且皆可追溯至 phenom？

**output-compression**：`neg_inv:[負向不變量清單] derived_from:phenom`

**context-requirements**：Stage A output-compression（phenom）

---

### Stage C：轉正 + 雙測試 + 分解偵測（SC）

**intent**：每條負向不變量已轉正為候選 commit（正向、路徑獨立、可觀察），通過可觀察性 + 路徑獨立雙測試；且已顯式偵測缺口是否為 bundle——若是，已分解為多條各自獨立的候選不變量。

**edges**：
- 轉正規則：「輸出缺少屬性 X」→「輸出必須具備屬性 X」，且該正向屬性恰好消解對應的負向缺失（保存缺口內容）
- 雙測試（每條候選 commit 分別通過，缺一不合法）：
  1. 可觀察性：「僅憑觀察輸出本身、不看執行過程，能驗收這條嗎？」
  2. 路徑獨立性：「換一條有效執行路徑，這條屬性仍成立嗎？」
- **分解偵測義務（G1）**：在轉正後必須顯式問「這個缺口是否捆綁了多條路由可能不同的不變量？」
  - 是 → 分解為多條候選不變量，每條各自跑雙測試與後續 Stage D/E（對抗 averaging：不得把 bundle 平均成單一條）
  - 否 → 顯式記錄「單一不變量」結論
  - 此義務的根據：一個缺口常捆綁多條路由可能不同的不變量。
    例：「我憑感覺知道何時該審計才不會錯誤蔓延」分解後 ＝
    『插入人類審計的機制』（使用缺口——既有節點已保證）＋
    『該插在哪的預測啟發式』（可能是新材料）；
    未先分解會把整個缺口誤裁為單一型別
- 候選 commit 若含「除非 X」等例外，視為抽象失效症狀：先找更一般性 property，無更一般性才退為形式處理

**oracle**：分解充分性（見 Oracle Decl）

**validation**：
- 正向：每條候選 commit 通過雙測試；分解偵測已顯式執行並記錄結論（單一或 N 條）
- 反向：若任一候選只通過一個測試、仍為路徑描述、或跳過分解偵測直接視為單一，則此 stage 未通過

**completeness-termination**：每條候選 commit 是否均通過雙測試，且分解偵測是否已顯式給出結論？

**output-compression**：`cand_commits:[N條正向, 各通過雙測試] decomposed:[Y:N條|N:單一]`

**context-requirements**：Stage B output-compression（neg_inv）

---

### Stage D：追溯首次可能存在點（SC）

**intent**：每條候選不變量已用 deficiency-tracing 追溯到其「首次可能存在點」——該屬性最早可被引入的生成鏈位置（agent 執行層／某 skill 設計層／principles 層）——避免在症狀層打補丁。

**edges**：
- 對每條候選不變量問：「生成這個輸出時，這條屬性最早可以在哪個位置被保證？」
- 首次可能存在點由資訊／生成依賴結構決定，不由缺口被察覺的位置決定
- 首次可能存在點的識別依賴對具體生成鏈的領域知識；邊界案例升格 user

**oracle**：某條不變量的首次可能存在點落在哪一層，依賴 user 對其工作生成鏈的領域知識（邊界案例升格）

**validation**：
- 正向：每條候選不變量均標記了首次可能存在點（含所屬層）
- 反向：若任一條未追溯、或追溯停在症狀層而未問「最早可能存在點」，則此 stage 未通過

**completeness-termination**：每條候選不變量是否均已標記首次可能存在點？

**output-compression**：`trace:[每條不變量→首次可能存在點(層)]`

**context-requirements**：Stage C output-compression（cand_commits）

---

### Stage E：mechanism-derivability 路由裁定（SC）

**intent**：每條候選不變量已被裁為五型之一並附理由——使用缺口／可推導・自發／可推導・不自發／新材料（provisional 種子）／非 WOP 材料；缺口卡前四欄（現象學／候選 commit／首次可能存在點／路由裁定）完成，交 Stage F 補第五欄建議自動化路徑。

**edges**：
- 路由裁定（窮盡分割，每條落剛好一格；依下方決策樹）：
  - **① 使用缺口**：現有某*單一*節點已直接保證此不變量，但未被觸發 → 標明節點名；需觸發/錨定機制（principle 已存在、只是工作中沒用它）
  - **② 可推導・自發**：可由現有節點組合推導，且**有證據** agent 在使用時會自發走完該推導 → 真不新建（什麼都不用做）
  - **③ 可推導・不自發**：可由組合推導，但 agent 不會自發走（封閉世界假設——「可推導 ≠ 會被推導」）→ **需顯式錨定**（lens edge／硬注入），功能上同使用缺口；**不可歸「不新建」**
  - **④ 新材料**：現有組合到不了且非子集 → 標為 **provisional 種子**
  - **⑤ 非 WOP 材料**：純 task-spec／領域約束，不值得成 WOP 節點 → 交工作流層（user/專案設定、hook），不入 WOP repo
- 決策樹：是 WOP 材料？否→⑤。是→單一節點已保證？是→①。否→可組合推導？否→④。是→agent 使用時會自發推導？是→②、否→③。**②/③ 之間預設歸 ③**（反 averaging：只有明確證據 agent 會自發走才歸 ②）
- **新材料暫定義務（G2）**：「新材料」裁定不得在本 skill 內被斷言為已確認。必須標 provisional，並註明入庫前待：(1) independent-rederivation（不持有本卡歷史的獨立 agent 重推確認非子集）(2) ratchet（與最接近的現有節點比對，確認明確優於、且該獨立成節點而非當某節點的 edge）。實際入庫改 repo 走 wop-modifier，不在本 skill 範圍
- 路由是 agent 候選 + user 確認；正向（組合到不了 / 是否 WOP 材料 / 是否自發推導）由 agent 給，反向（非子集 / 真更好 / 真會自發）升格

**oracle**：路由裁定的「新材料」判定（見 Oracle Decl）

**validation**：
- 正向：每條候選不變量有恰好一型裁定 + 理由；使用缺口已標節點；新材料已標 provisional 並列待驗兩步
- 反向：若任一條無裁定、落在五型之外或模糊、把「③ 可推導・不自發」誤併入「② 不新建」、或新材料被斷言為已確認，則此 stage 未通過

**completeness-termination**：缺口卡是否已含 {現象學, 候選 commit(s)（通過雙測試）, 首次可能存在點, 路由裁定}，且每條分解出的不變量各自有一型裁定（新材料皆標 provisional）？

**output-compression**：`routing:[每條不變量→{①使用缺口:node|②可推導自發|③可推導不自發|④新材料:provisional|⑤非WOP材料}+理由]`

**context-requirements**：Stage D output-compression（trace）；Stage C output-compression（cand_commits）

---

### Stage F：建議自動化路徑（SC・終點）

**intent**：每條非「② 可推導・自發」的候選不變量，已配上一條建議自動化路徑 `{機制類別, 理由, 執行工具}`——使「卡產出」與「真正改變工作流」之間不再有斷縫；intake 到「建議＋交棒」為止，不執行自動化。

**edges**：
- 機制類別由（Stage E 裁定 × Stage D 層）推導（tool-oracle）：
  - **① 使用缺口 / ③ 可推導・不自發 → 需顯式錨定**（兩者功能相同：答案在 WOP 裡但不會被自發觸發）：
      跨原則 WOP 結構 → 補 lens edge（執行工具 compile-wop）；
      每次該套的**行為規則** → **append 到 WOP 行為規則累積器** `.claude/skills/_wop-rules/behavioral-rules.md`
        （由 /wop self-install 的 user-global hook 每輪注入、跨所有工作專案、零 ongoing 維護）——行為規則的預設持久化通道
  - **② 可推導・自發 → 不自動化**（agent 會自發走，無需錨定）
  - **④ 新材料** → principles 層：wop-modifier（過 IR+ratchet）；skill 層：skill-creator-wop（改既有／新建，依 mechanism-derivability）或 renovate-wop
  - **⑤ 非 WOP 材料** → 工作流層，不入 repo：行為類同樣可 append 累積器；非行為類用使用者級設定
- **持久化可靠度階梯**（選機制時參照）：專案 CLAUDE.md（軟・綁專案）＜ 使用者 ~/.claude/CLAUDE.md（軟・全域）＜ 使用者級 hook（硬・全域）＜ **WOP 行為規則累積器**（`behavioral-rules.md`，搭 skill-junction 散佈 + /wop self-install hook 注入 — 硬・全域・**零 ongoing 維護**，行為規則最優）。需求是「零維護 + 自動」→ 選累積器
- 「④ 改既有 skill vs 新建 skill」的判定用 mechanism-derivability：既有某 skill 的不變量空間能否涵蓋此不變量 → 能則改、不能則新建
- 機制類別為 agent 推導的候選；最終選哪個機制是 user-oracle（依使用者工作流、缺口復發頻率、全域 vs 單一專案、軟/硬需求）→ 升格 user 確認
- **執行邊界（不可越，唯一例外見下）**：intake 只輸出建議路徑並交棒給具名工具，不自己執行自動化——不寫 CLAUDE.md、不改 principle/skill、不建新 skill、不跑 compile-wop；越界即違反（理由：執行會吃掉 wop-modifier/skill-creator/compile-wop 職責，並繞過新材料的 IR + ratchet 閘）
- **唯一允許的執行**：經 user 確認後，append 行為規則到 compass store `behavioral-rules.md`（純資料檔，非 principle/skill，不過 IR/ratchet）——此 append 不算越界，是 Stage F 的合法落地動作（類比 cogmem 寫入）。**格式**：`- [scope] 正文 ⟨conf:low ev:1 probe:n src:來源缺口⟩`，寫在檔案最後一個 `---` 之後；新條目初始 conf:low（未經反向探針、單一情境），跨情境再確認 + 反向探針才升 conf（見該檔格式說明）
- 「② 可推導・自發」裁定 → 自動化路徑標 N/A（無需錨定）

**oracle**：最終自動化機制的選擇（依使用者工作流／缺口復發頻率／適用範圍，user-oracle）

**validation**：
- 正向：每條非「② 可推導・自發」不變量均有建議路徑 {機制類別, 理由, 執行工具}；④ 改既有 vs 新建已以 mechanism-derivability 判定；機制選擇已升格 user 確認；intake 未執行任何自動化（僅建議＋交棒）
- 反向：若任一條（非 ②）缺建議路徑、④ 改vs新建未判定、未升格 user 即定機制、或 intake 自行執行了自動化，則此 stage 未通過

**completeness-termination**：每條非「② 可推導・自發」不變量是否均有 user 確認的建議自動化路徑，且 intake 是否未越界執行任何自動化？

**output-compression**：N/A（chain 終點；最終輸出為完整缺口卡，含建議自動化路徑欄）

**context-requirements**：Stage E output-compression（routing：各不變量裁定 + 節點）；Stage D output-compression（trace：各不變量首次可能存在點層）

---

### OP-1：候選 commit 純度（原則約束型 / L2）

**intent**：缺口卡中任何「候選 commit」皆為正向輸出屬性宣告，不得出現路徑型或方法型描述（「先 X 再 Y」「agent 應 Z」）；一旦出現，整張卡作廢。

**validation**：
- 正向：每條候選 commit 為「輸出必須具備屬性 X」正向形式
- 反向：若任一候選為執行路徑／方法描述，則此 OP 失效

---

### OP-2：缺口對應（共振回聲型 + 關係拓樸型 / L5）

**intent**：每條候選 commit 是其對應負向不變量的轉正回聲；缺口卡中每個下游元素（候選 commit／首次可能存在點／裁定）皆指涉特定的上游元素，依賴圖完整、無懸空。

**validation**：
- 正向：可從任一裁定回溯到其候選 commit → 負向不變量 → 現象學，鏈不斷
- 反向：若任一候選 commit 與所述缺口對不上、或任一下游元素無對應上游，則此 OP 失效

---

### OP-3：缺口語義保存（保存型 / L6）

**intent**：六階段轉換全程保存「同一個缺口」的語義——最終卡仍是關於 Stage A 那個使用者察覺到的缺口，未在轉換中漂移成另一個問題。

**validation**：
- 正向：最終卡的缺口與 phenom 為同一缺口（user 可認領）
- 反向：若最終卡已轉成 phenom 未涵蓋的另一缺口，則此 OP 失效

---

### OP-4：分解分散完整（分散計量型 / L7）

**intent**：缺口分解出的**每一條**不變量各自帶完整的 {首次可能存在點, 路由裁定 + 理由, 建議自動化路徑（②可推導・自發則 N/A）}；不接受數量集中（一條詳盡、其餘空）。

**validation**：
- 正向：∀ 分解不變量：各自有 1 個首次可能存在點 + 1 個裁定 + 理由 + 1 條建議自動化路徑（②可推導・自發為 N/A）
- 反向：若存在某條分解不變量缺首次可能存在點、裁定、或（非②者）建議自動化路徑，則此 OP 失效

---

### OP-5：路由窮盡（數學保證型 / L1）

**intent**：每條候選不變量的路由裁定落在 {①使用缺口, ②可推導・自發, ③可推導・不自發, ④新材料, ⑤非 WOP 材料} 中恰好一型（由 Stage E 決策樹的二元分支保證窮盡），無第六類、無模糊未定。

**validation**：
- 正向：每條裁定 ∈ 五型且唯一
- 反向：若任一裁定為五型外、或同時掛兩型而未分解、或把「③ 可推導・不自發」誤併入「② 不新建」，則此 OP 失效

---

## Edges

```
基礎建設層宣告
  → intake-wop 是基礎建設工具，直接呼叫；commits 本身即規格
  → 結構性理由：本 skill 的經驗進料口必須是 A-source（user 提供），不得用訓練先驗自答——
    否則「WOP 發展與真實工作脫節」這個它要治的病會原樣復發
  → 已登記於 wop/SKILL.md 基礎建設工具清單

階段序列約束
  → A → B → C → D → E → F 依序，逐階段消費前階段 output-compression，不得跳階或亂序
  → 每階段起始呼叫 phase-preproc-wop，傳入該階段 brief，取得相關 lens edges 用於本階段判斷

A-source 義務
  → Stage A 現象學由 user 提供，agent 不得自答；elicit-wop 提問框架只用來把模糊缺口逼成可記錄形式
  → 此義務是 intake-wop 之所以「落地」而非「投影」的根本

依賴工具
  → phase-preproc-wop（每階段第一動作）/ elicit-wop（Stage A 提問框架）/
    deficiency-tracing（Stage D 概念）/ mechanism-derivability（Stage D「改既有 vs 新建」與 Stage E 概念）

Stage F 交棒目標
  → wop-modifier（principles 層）/ skill-creator-wop（改或新建 skill）/ renovate-wop（翻新既有 skill）/
    使用者級 hook / cogmem——這些 intake 只建議、不執行，由 user 拿卡去執行
  → **唯一例外（行為規則）**：經 user 確認後 intake 可直接 append 到 `.claude/skills/_wop-rules/behavioral-rules.md`
    （純資料檔；由 /wop self-install 的 user-global hook 每輪注入、跨專案、零 ongoing 維護）——這是行為規則的預設落地通道
  → intake 產出「建議自動化路徑」欄後即終止；非行為類自動化按下去由 user 決定並用上述工具執行

不持久化覆蓋
  → 輸出為缺口卡，交付 user；不覆蓋任何既有檔案，無 ratchet 對照需求
  → 「新材料」種子的入庫、以及任何自動化的實際執行（改 repo／寫 CLAUDE.md／建 hook），
    均由 user 另行透過具名工具處理，不在本 skill 範圍

默會殘渣邊界
  → 只捕捉結構位點（instantiate 哪條 principle / implies 哪條不變量）
  → 運動技能（實際 prompt 措辭、憑感覺抓的時機）記為默會殘渣，不焊進卡

OP commits AND 語義
  → 五條 OP 品質宣告為 AND，全部成立卡才合法；不接受 OR 或優先序
```
