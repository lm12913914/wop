---
name: attune-wop
description: "WOP 的 runtime 執行/導航層。把一個任務一次一個小單元地推進到完成，全程透過一個「學來的、外部化的指南針」與使用者保持對齊。它 ground 到「使用者」（指南針不支撐就問），絕不從訓練先驗自答。與 intake-wop 配對：intake 是「學的那半」（捕捉對齊缺口 → 蒸餾寫入指南針），attune 是「用的那半」（在指南針下貪婪推進並執行）。觸發時機：手上有一個要實際做完的任務，且希望輸出全程對齊到此使用者既往表達過的偏好，而非從訓練分佈中間值出發。"
---

# attune-wop

## Intent

對一個交付任務，產出一份「對齊完整」的完成物——任務被一次一個小工作單元貪婪推進到完成，且每一單元的輸出在產出時都對齊到一個「學來的、外部化的指南針」（compass）：當指南針支撐該單元的方向與深度時 agent 直接執行；當指南針不支撐、或單元依賴一個無法從任務資訊推導的需求時，升格問使用者，絕不從訓練先驗靜默自答。

**成功條件（對齊完整，不是結構健全）**：任務終止時，「此完成物在每一個被執行過的工作單元上，是否都對齊到指南針已支撐的偏好、且所有無支撐的偏好假設與 underdetermined 的需求假設都已被使用者解決」這個問題只能答「是」。需結構 warrant 的任務（維度覆蓋／不 averaging／不變量成立），其結構債必須已由執行 loop 內的結構 tool-oracle 清償——對齊完整不蘊含結構健全，兩者是獨立的閘。

**明文邊界宣告**：本 skill 保證的是對齊完整。結構健全是另一條獨立閘，由每單元 self-check 中的結構 tool-oracle（coverage-wop／averaging 紀律／think-wop）清償。終止判斷會分別檢查這兩個閘的開放狀態，不得以其一形式滿足替代另一。

完整性終止條件見終止不變量 commit（C-term）的 completeness-termination。

---

## Oracle Decl

```
偏好假設的支撐性
  → 「指南針是否支撐本單元採取的方向／深度」這個判斷，agent 可結構性執行（對照已載入的指南針 commits 是 tool oracle）；
    但「指南針未支撐時，使用者真正的偏好是什麼」只有使用者知道——必須升格 user oracle，不得以訓練先驗填補
  → 升格時以假說確認形式提出：候選命題（agent 從任務 context 推導的候選偏好）＋邊界案例，不得用開放式問題作為唯一機制

需求的 underdetermination
  → 「某個需求是否 underdetermined（無法從任務資訊與已觸發的結構步驟推導）」的識別，agent 可結構性執行（tool oracle）；
    但 underdetermined 需求的實際取值依賴使用者的私有情境／外部約束——只有使用者能提供，升格 user oracle
  → 前置確認：升格前必須已觸發完整結構步驟（含相關領域知識的顯式枚舉）；未觸發即宣告 user oracle 屬誤判

「要多嚴」的結構強度偏好
  → 任務要多嚴的結構保證（多高的覆蓋強度、多深的不變量驗證）是可學偏好，依賴使用者的精確度要求與風險容忍度——user oracle
  → 「結構完不完整」本身絕不是 user oracle：使用者沒重做一遍答不了；那是 agent 必須自行清償的結構 tool-oracle

指南針 commit 的證據充分性對當前需求是否足夠
  → 一條學來的 commit 其信心（證據強度）是否足以支撐本單元免於升格，是 tool oracle（agent 可對照證據強度標記判斷）；
    但「此強度對使用者當前任務的風險容忍度是否足夠」是 user oracle——邊界案例升格

指南針 store 傳入內容的乾淨度
  → attune 載入的指南針 commits 是否真未受本任務執行歷史污染（用以判斷其先驗地位），
    依賴對 store 來源的確認——屬 user oracle / 設計者確認，不得假設架構已自動保證獨立性
```

---

## Commits

**主類型宣告：Iterator（貪婪 loop）＋ 保存型（#6，跨單元對齊保存）為主、原則約束型（#5，oracle 邊界）與序列完整型風味終止不變量為補充**

attune-wop 的執行架構是 Iterator：拓樸不預畫，由貪婪走訪長出來。Iterator commit 結構＝**一條 per-iteration 不變量 commit（C-iter，對每個工作單元成立）＋ 一條終止不變量 commit（C-term，Iterator 退出條件）**。跨所有單元保存的不變量對象是「輸出對齊到指南針」（保存型 #6 是主類型）；C-iter 內含的「絕不從訓練先驗自答」邊界是原則約束型（#5）補充；C-term 是 Iterator 的對齊完整退出（序列完整型風味，但貪婪、不預畫，故為 Iterator 退出而非固定序列）。三條 OP commit 並存宣告跨單元品質不變量（AND 語義）。

**加法累積假設宣告（convergence-closure-principles 義務）**：指南針的跨單元累積語義是**可修正累積，不是加法累積**——後輪的修正信號可推翻前輪當作假設用的偏好（反向探針失敗、或使用者修正）。因此本 skill 不宣告「後輪不修正前輪」的加法假設；指南針的更新協議（升信心前跑反向探針、久未重驗者標待重探）即是可修正累積的具體設計（見 C-iter edges 與 OP-2）。此宣告依 convergence-closure-principles：加法假設不成立時，必須顯式宣告採用可修正累積語義，並在 validation 設計矛盾偵測。

---

### C-iter：每工作單元的對齊接地不變量（Iterator per-iteration commit / 保存型 #6 + 原則約束型 #5 / 形狀層+元層）

**intent**：每一個被產出的工作單元，其輸出在產出時對齊到指南針——本單元所依賴的每一個偏好假設要麼被指南針已支撐的 commit 覆蓋、要麼已由使用者解決；本單元所依賴的每一個需求假設要麼可從任務資訊推導、要麼已由使用者解決；且本單元欠的結構檢查（若有）已由結構 tool-oracle 清償。輸出中不存在「從訓練先驗自答的無支撐偏好」或「未清償的結構債」。

**edges**：
- **grain = commit-可驗單元（一次性定，從 WOP 推導非黑盒）**：grain = 一個單元的輸出能攜帶**一條掃一眼可驗、不必讀執行過程的 commit** 的最大尺寸。源頭＝commit-principles +「不讀過程即可信」的使用者核心需求（單元太大 → 講不出可驗屬性 → 被迫讀過程 → 校正迴圈；單元剛好 → 每單元自帶可驗 commit → 不讀過程即可信）。上界來自 commit（不能大過掃一眼可驗），下界來自 averaging（別碎到重組變串接）。開場 elicit 以「**什麼屬性能讓你不讀我怎麼做、就信一塊產出？**」逼出使用者的驗收屬性（「第一眼看什麼」只是此屬性的 proxy，可用但非本體）；對應細／中／粗 ≈ 一個操作／一個設計決策／一個完整功能。grain 定後不在 loop 中重定；但校正**反覆落在比現 grain 更細處** → 使用者驗收屬性比預估更細 → 縮 grain；grain 本身可學進指南針（「此 user 在 X 層驗收」）。
- **每單元 self-check（plan 之後、do 之前）必跑，列出本單元依賴的假設，分兩類**：
  - **偏好假設**：「指南針支不支撐本單元採取的方向／深度？」對照已載入的指南針 commits 判斷。無支撐 → 升格 user oracle（A-source）。
  - **需求假設**：「這個需求是不是 underdetermined（無法從任務資訊與已觸發結構步驟推導）？」是 → 升格 user oracle。
  - **目標漂移檢查（對齊到原始目標錨）**：「本單元是在服務開場錨定的**原始目標**，還是貪婪漂走了？」原始目標是不可取代的錨——指南針/模型只能**豐富**它、絕不**取代**它（防 intent-principles 的「清單取代目標」失效）。偏離 → 重 plan 本單元使其服務錨，或觸發 greedy-hostile 路徑。
  - 任一類存在無支撐／underdetermined 的假設 → 本單元不得 do，先升格問使用者。
- **結構健全義務（與升格分流，此分支絕不問 user）**：self-check 另問「本單元欠不欠一個結構檢查（維度覆蓋／不 averaging／不變量成立）？」
  - 欠 → agent 用 WOP 結構工具自行清償：維度缺口呼叫 coverage-wop；需深度而非廣度的子空間呼叫 think-wop（先枚舉子空間再分別操作，反 averaging）；不變量識別對照 invariance 路徑獨立性。**這是 tool-oracle，不問 user。**
  - 唯一問 user 的結構相關項：「要多嚴」（結構強度偏好，見 oracle）。「結構完不完整」絕不問 user。
- **升格的互動形式（user oracle 時）**：以假說確認提出——候選命題（agent 從 context 推導的候選偏好／需求取值）＋邊界案例（「若此假說成立，此情境預期結果為 X」），不得以開放式問題作為唯一機制；無法形成候選假說時才允許開放式問題，且須聲明無法形成的結構性原因。
- **收到 user 回應的處理**：觀察信號；若回應是一個**修正**（使用者指出方向／深度錯了）→ 自動觸發指南針更新（見 C-iter「指南針更新」段），不得要求使用者手動寫規則；最多輕量確認。
- **指南針更新（自動 loop，無 user 手動寫規則步驟）**：把修正交給 intake-wop 的蒸餾邏輯（把使用者剛察覺的對齊缺口轉成候選 commit、跑雙測試、路由裁定），蒸餾出的學來 commit 經 user 確認後 append 到共享指南針 store `.claude/skills/_wop-rules/behavioral-rules.md`（intake Stage F 的合法落地通道；本 skill 不自行設計 store 格式，只走此既有寫入介面）。
- **greedy-hostile 偵測（do 之後）**：問「本單元這個早期局部選擇，會不會封死後面某個必要選項（全局受限）？」
  - 會 → 切到最小前瞻：對被威脅的後續選項做有界 lookahead；或把該結構分解交 think-wop 處理，不盲目貪婪走進死巷。
  - 不會 → 維持貪婪，預設繼續。
- **絕不從訓練先驗自答（原則約束型 #5 邊界）**：本單元任一無支撐偏好或 underdetermined 需求，一旦以訓練分佈中間值靜默填補後往下走，本 commit 即失敗——這是與 ground-wop Mode B（無 user 自答 grounding）的根本分界，也是 attune 取代已刪除 ground-wop 卻 WOP-correct 的所在（user-oracle + agent 執行，不是無 user 的自答 grounding）。

**oracle**：偏好假設支撐性 / 需求 underdetermination / 「要多嚴」/ 指南針 commit 證據對當前需求是否足夠（見 Oracle Decl；前三者是本 commit 升格判斷的核心域）

**validation**：
- 正向：本單元 self-check 已執行並列出兩類假設；無支撐偏好假設與 underdetermined 需求假設均已升格使用者並取得 A-source 回應；欠的結構檢查已由結構 tool-oracle 清償；修正信號已自動觸發指南針更新（經 intake）；greedy-hostile 偵測已執行
- 反向：若本單元在存在無支撐偏好／underdetermined 需求的情況下逕行 do（以訓練先驗自答）、或把「結構完不完整」升格問 user、或把「要多嚴」當結構 tool-oracle 自答、或收到修正卻要求使用者手動寫規則、或跳過 greedy-hostile 偵測直接貪婪推進，則本單元未通過

**completeness-termination**：本單元的對齊接地屬性是否成立？即——本單元依賴的所有偏好假設皆已支撐或已由 user 解決、所有需求假設皆可推導或已由 user 解決、欠的結構檢查皆已清償？（問屬性是否成立，非問「self-check 步驟是否跑過」——步驟跑過但仍有無支撐假設帶過時，此處仍答「否」並阻止本單元宣告完成）

**output-compression**：`unit:[id] grain:[細|中|粗] pref_assumptions:[已支撐:N|已升格解決:M] req_assumptions:[可推導:N|已升格解決:M] struct_debt:[清償項|none] corrections_this_unit:[蒸餾入指南針:N|none] greedy_hostile:[detected→最小前瞻|think-wop分解|none] aligned:true`

**context-requirements**：開場一次性產物（**原始目標錨** + grain 規格 + 已載入的指南針 commits 子集 + Navigation 固定 lens edge 集 + Production per-task lens edge 集）；前一單元的 output-compression（壓縮狀態，不傳完整執行歷史——rework 不變量 B）

---

### C-term：對齊完整終止不變量（Iterator 退出條件 / 序列完整型風味 / 覆蓋層）

**intent**：Iterator 退出當且僅當對齊完整達成——done 條件從指南針＋任務導出後，「是否還有未推進的工作單元」與「是否有任一已執行單元殘留無支撐偏好或 underdetermined 需求未解決」兩問皆可確定地答「無」；且若任務需結構 warrant，所有單元的結構 tool-oracle 結構債均已清償。終止宣告明文標記這是「對齊完整」，並分列「結構健全閘」的狀態。

**edges**：
- done 條件 = **原始目標錨（被指南針豐富後）達成**——錨來自開場捕捉的原始目標，**不可被指南針/模型導出的清單取代**（intent-principles 防清單取代目標）；指南針只豐富錨的驗收標準，不替換錨本身。且終止判斷**必須能答「否」**：即使所有想得到的單元都做完，只要原始目標未達成就繼續/重 plan，不以「想不到更多單元」作為終止（堵 [averaging × intent] 的主觀枚舉終止）。不由 agent 對結果外觀的感知判斷導出（終止合法性 source-dependent：可追溯至使用者確認過的標準或可從任務推導的標準，不是「看起來做完了」）。
- 退出前的雙閘檢查（兩閘獨立，缺一不得宣告終止）：
  - **對齊閘**：所有工作單元已推進完，且無任一單元殘留無支撐偏好／underdetermined 需求（這些在當輪即應已升格解決，C-term 是終局複檢）。
  - **結構閘**：需結構 warrant 的任務，C-iter 內結構 tool-oracle 的結構債已全清償。對齊閘通過不蘊含結構閘通過。
- **審查方非對稱（asymmetric-termination）**：終止是「使用者修正信號（continue＝還有對齊缺口）優先於 agent 的 stop」的非對稱結構。本 skill 以**使用者**為結構性獨立審查方——使用者的修正信號（continue）覆蓋 agent 的「我覺得做完了」（stop）；唯一合法終止是 agent 判定 done 且使用者未再發出修正（雙方均同意 stop）。**顯式偏離宣告**：本 skill 不引入獨立審查 subagent 的雙重機制（緊湊貪婪 loop 內以 user 為外部審查方已足；引入 subagent 審查方對此 runtime loop 是 mechanism 不可推導性不成立的冗餘）；審查方的「外部於推進方」由 user 天然滿足。
- 完整性強度：對齊完整屬**枚舉依賴型**（「是否還有殘留無支撐假設」以 agent 對已執行單元的枚舉判斷為終止判據，無數學窮盡保證）——終止宣告必須顯式標示此強度，並同時說明可能未覆蓋方向（見文末完整性強度聲明），否則使用者會預設最強假設（誤以為對齊已被結構保證）。

**oracle**：「對齊完整對當前任務是否足夠」涉及使用者對精確度／風險的判斷（user oracle）；「所有單元是否已枚舉檢視」是 agent 結構性可執行（tool oracle）

**validation**：
- 正向：對齊閘與結構閘均已顯式檢查並通過；done 條件可追溯至使用者確認標準或任務可推導標準；終止宣告明文標記「對齊完整（枚舉依賴型）」並分列結構閘狀態
- 反向：若以對齊閘通過替代結構閘檢查（或反之）、以「結果看起來完整」作為終止依據而無可追溯標準、agent 單方面宣告 stop 而使用者修正信號仍開放（continue 未被覆蓋規則尊重）、或未標示對齊完整的強度，則終止未通過

**completeness-termination**：對齊完整是否達成？即——所有工作單元已推進完、無任一已執行單元殘留無支撐偏好或 underdetermined 需求、且（若需結構 warrant）所有結構債已清償？（任一閘可答「否」即阻止終止；步驟跑完不蘊含此屬性成立）

**output-compression**：N/A（Iterator 退出點；最終輸出為對齊完整的完成物 + 終止宣告，含對齊閘狀態、結構閘狀態、對齊完整強度標示）

**context-requirements**：開場一次性產物（done 條件導出所需的指南針 + 任務規格）；各單元 output-compression（aligned 狀態 + struct_debt 狀態的累積枚舉）

---

### OP-1：oracle 域純度（原則約束型 #5 / 元層）

**intent**：全程任一升格問題只落在 user oracle 域（無支撐偏好／underdetermined 需求／「要多嚴」），任一結構健全／可從任務資訊推導的問題絕不被升格問 user 而是由結構 tool-oracle 自行清償；反向地，任一無支撐偏好或 underdetermined 需求絕不被當作 tool-oracle 自答。一旦越界（該問的沒問、不該問的問了），整次執行的對齊保證失效。

**validation**：
- 正向：每個升格問題均屬三類 user oracle 之一且以假說確認形式提出；每個結構檢查均由 agent 自行清償未升格
- 反向：若把「結構完不完整」升格問 user、把無支撐偏好或 underdetermined 需求以訓練先驗 tool-oracle 自答、或把「要多嚴」當結構債自答，則此 OP 失效（雙向：漏問 user 與誤問 user 各自獨立失效）

---

### OP-2：指南針所有層 bounded + 蒸餾、且雙向驗證（保存型 #6 + 原則約束型 #5 / 內容層+元層）

**intent**：指南針的每一層在被讀寫時都保持 bounded（不 flat 成長）與蒸餾（多條同向 commit 壓成更少）；任一條 commit 升信心前已跑反向探針（造一個它會預測錯的情境、驗它不錯），信心編碼證據強度（幾個不同情境確認過、反向探針過了沒）；久被當假設用卻未重驗的 commit 已被標記待重探。指南針不會無界膨脹，也不會以單向證據（只有正案例）僭稱高信心。

**validation**：
- 正向：指南針更新後，同向 commit 已蒸餾壓縮、層保持 bounded；每條被升信心的 commit 都有反向探針通過記錄與證據強度標記；久未重驗者已標待重探
- 反向：若指南針出現 flat 累加（同向多條未壓）、某 commit 僅以正案例升信心而無反向探針、或久被當假設用的 commit 未被標待重探而被靜默高信任，則此 OP 失效

---

### OP-3：慢模式安全——過期觀察不硬刪（保存型 #6 / 內容層）

**intent**：過期或暫不適用的觀察不被硬刪，而是降為弱先驗／保留 signature；慢成形的偏好（跨多任務才逐漸顯著的對齊規律）不在任一輪被靜默丟失。指南針保存「尚未足夠證據、但已留痕」的弱信號，使其在後續任務累積到顯著時仍可被認領。

**validation**：
- 正向：被判過期的觀察以弱先驗／signature 形式留存（非刪除）；慢成形偏好的弱信號在跨輪間可追溯
- 反向：若過期觀察被硬刪、或慢成形的弱信號在某輪被靜默丟失而後續無法認領，則此 OP 失效

---

## Edges

```
基礎建設層宣告
  → attune-wop 是 WOP 的 runtime 執行/導航層，取代已刪除的 ground-wop，但做法 WOP-correct：
    user-oracle（無支撐就問）＋ agent 執行，不是 ground-wop Mode B 的「無 user 自答 grounding」
  → 與 intake-wop 配對：intake = 學的那半（捕捉對齊缺口 → 蒸餾寫入指南針）；attune = 用的那半（在指南針下執行）
  → 執行入口性質：attune 是頂層執行入口（自帶對齊接地機制），不再透過 ground-wop 包裹

指南針 store 讀寫介面（本 skill 只定義 attune 對 store 的讀寫，不設計 store 格式進化）
  → 讀：開場一次性從共享指南針 store（由 .claude/skills/_wop-rules/behavioral-rules.md 進化而來）
    載入與本任務 scope-tag 匹配的學來 commits 子集——每條帶信心（證據強度）與 scope 標籤（何時適用）；
    僅取以 `- ` 開頭的行（與 inject-rules.sh 注入約定一致）
  → 寫：執行中的修正經 intake-wop 蒸餾邏輯轉為候選 commit，user 確認後 append 到同一 store；
    本 skill 不自行設計 store 的格式進化（由主流程另外處理），只走此既有 append 介面（intake Stage F 合法落地通道）
  → store 傳入內容的乾淨度（未受本任務執行歷史污染）須確認，不假設架構自動保證（見 Oracle Decl）

Lens 載入（兩個 scope；per-unit 皆不重路由，保持輕）
  → **Navigation edges（靜態固定，供 self-check 判斷）**：oracle（升格分流）/ validation（雙向驗收）/ completeness（強度標示）/ scope-matching（context 範疇）/ averaging（結構債清償不退化為取平均）/ intent（原始目標錨與可答否終止）。開場一次性載入；每單元 self-check 用同一組，故 design-time 烤死、不 per-iteration 重路由（scope-matching 不變量 B：廣域判斷設計時做完並持久化）。此固定集即本 skill 的 Navigation Lens Routing 持久化形式。
  → **Production edges（任務特定，供 Do 步實際產出）**：開場（grain 與目標錨定後）**每任務路由一次**——給定本任務性質，哪些 lens edges 與「產出工作」相關（穩定跨單元，不 per-unit 變）。**此 scope 才是 principles 在 Do 步被實際套用之處**；缺它則犯「可推導 ≠ 會被推導」——lens 在 context 但 agent 不自發套用，累積的 principles 形同無用武之地。此 per-task 路由可正當地用 phase-preproc-wop **一次**（任務 grain，非 per-iteration）。
  → 顯式偏離宣告：不在 per-unit 用 phase-preproc（per-iteration 重路由對緊湊貪婪 loop 太重）；phase-preproc 只在 per-task production 路由用一次。

貪婪 loop 拓樸
  → 拓樸不預畫，由貪婪走訪長出來；預設繼續，問是例外
  → 開場捕捉**原始目標錨**（此任務對 receiver 成功長怎樣），全程不可被指南針/模型取代、只可被豐富（intent-principles）；每單元 self-check 含對錨的漂移檢查（見 C-iter），終止以錨達成且可答否為據（見 C-term）——這是 greedy 不自動達標的補強：貪婪走由錨持續校準、由錨定終止收口
  → grain 一次性定後不在 loop 中改；每單元不放大不縮小到偏離 grain
  → greedy-hostile（全局受限）時切最小前瞻或交 think-wop 分解，不盲目貪婪——但這是推進方自身的有界 lookahead，
    不升格為獨立審查 subagent（見 C-term 偏離宣告）

可修正累積（非加法累積）
  → 指南針跨單元為可修正累積：後輪修正信號（反向探針失敗或 user 修正）可推翻前輪當假設用的偏好
  → 因此 validation 含矛盾偵測：後輪修正與前輪累積偏好衝突時，視為前輪偏好的證據被推翻，
    顯式降其信心/標待重探，不得靜默併入（convergence-closure-principles 對非加法累積的反向驗收義務）

修正 → 指南針自動回流（無 user 手動寫規則步驟）
  → 執行中的修正自動經 intake 蒸餾邏輯流回指南針；使用者只需給修正信號（及輕量確認），不需手寫規則
  → 此自動 loop 是 attune 與 intake 配對的閉環：attune 用指南針、修正餵回 intake 蒸餾、蒸餾結果回寫指南針供下一單元用

依賴工具
  → intake-wop（修正 → 指南針的蒸餾邏輯與 Stage F append 通道）
  → coverage-wop（結構債：維度覆蓋）/ think-wop（結構債：需深度的子空間，及 greedy-hostile 分解）/
    invariance 路徑獨立性（結構債：不變量成立判斷）
  → 結構工具的呼叫是 tool-oracle 清償，不向 user 確認其是否該呼叫；唯「要多嚴」升格 user

不持久化覆蓋的對象區分
  → 最終完成物交付 user，不覆蓋既有檔案，無 ratchet 對照需求
  → 指南針 store 的 append 是累積（intake 既有通道），非覆蓋；新材料種子的入庫等仍由 intake/wop-modifier 另行處理

OP commits AND 語義
  → OP-1/OP-2/OP-3 為 AND，全部成立執行才合法；C-iter 對每單元成立、C-term 為退出不變量
```

---

*完整性強度聲明：attune-wop 的「對齊完整」終止判斷屬**枚舉依賴型**——以 agent 對「已執行單元是否殘留無支撐偏好／underdetermined 需求」的枚舉判斷為終止判據，無數學窮盡保證。可能系統性未覆蓋的方向：（1）使用者尚未在任何單元上顯露、但對其真實偏好重要的對齊維度（指南針只能反映已被觀察過的偏好，未被任何單元觸發過的偏好維度結構性地不在枚舉範圍內）；（2）grain 切錯導致整類工作單元從未被識別為單元（grain 一次性定，切法品質本身不在對齊完整的保證內，屬 averaging 失效偽裝成對齊合規）；（3）慢成形偏好仍停留在弱先驗、尚未累積到顯著的對齊規律。使用者應將「對齊完整」視為「在已被指南針與已執行單元覆蓋的範圍內對齊」，非「對使用者全部真實偏好的窮盡對齊」。*
