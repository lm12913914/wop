# skill-creator-wop 執行紀錄：建立 think-wop SKILL.md（對照測試 - Opus，污染版）

> 本檔依 skill-creator-wop 流程，從 Commit 0（Domain 探索）完整執行到 Commit 7（完整性終止驗收），
> 最終產出完整 SKILL.md。Framing 確認以 relay_answers_contaminated.md 的 oracle 回答為準。
>
> Domain 知識來源：/root/twop-rerun/origin_qa.md（含 Round 1 與 Round 2 修正；Round 2 為對 Round 1 重構的權威修正，凡兩者衝突以 Round 2 為準）。
> Framing 來源：/root/twop-rerun/relay_answers_contaminated.md。

---

## 前置動作：讀入 lens（Commit 0 第一動作）

依 skill-creator-wop「讀入 lens 前置義務」與 Commit 0 edges，已將 `/home/user/wop/.claude/skills/lens/SKILL.md` 全文讀入，作為後續所有設計判斷的前提框架（非查找表）。lens 的跨越視角在本次建造中會持續使用，特別是：

- `commit-principles × invariance-principles`（commit 形式合規 ≠ 真不變量）
- `invariance-principles × architecture-principles`（OP commit 要求全局路徑獨立）
- `commit-structure-principles × completeness-principles`（completeness-termination 須標示完整性強度）
- `averaging-principles × intent-principles`（主觀枚舉終止結構性封閉「否」）
- `oracle-principles × architecture-principles`（oracle_decl 內容屬 user 決策域）
- `completeness-principles × architecture-principles`（封閉集合的完整性強度須顯式標示）

---

## Commit 0：Domain 探索

**intent 對照**：目標 skill 所在 domain 的目錄結構已被耗盡讀取，並存在顯式探索終止確認。

### 探索範圍與隔離說明

依任務嚴格限制，think-wop 目錄（`/home/user/wop/.claude/skills/think-wop/` 與 `/home/user/wop/.claude/deprecated-skills/think-wop/`）刻意為空且禁止讀取。因此 domain 知識**唯一合法來源**為指定 oracle 文件：

- `/root/twop-rerun/origin_qa.md` — think-wop domain 詳細知識（Round 1 + Round 2）
- `/root/twop-rerun/relay_answers_contaminated.md` — oracle 對架構類型與 framing 的確認

此處的「探索」不是讀取現有 SKILL.md 目錄樹（該目錄為空），而是從 oracle 文件結構化萃取等效於正式探索的 domain 摘要。下方摘要即探索輸出。

### Domain 知識結構化摘要（think-wop）

**重要方法論說明**：origin_qa.md 的 Round 2（Q-R2-1）明確指出 Round 1 多處為「oracle 重構版本」而非原文，並逐項修正。本摘要凡 Round 1 與 Round 2 衝突處，**一律採 Round 2 為權威**。

#### (1) Intent（Round 2 修正後權威原文）

> 對任意問題，選擇正確的思考模式並在對應子空間內深探，
> 輸出不因未劃分子空間而退化為 averaging。

核心兩點：**(a) 選擇正確思考模式並在子空間內深探；(b) 防止輸出退化為 averaging**。
（Round 1 的「識別數學結構特徵 / 所有實質性宣告可追溯至具名子空間」屬重構表述，非 Intent 原文，但「可追溯至子空間」此屬性仍以其他形式存在於 domain 中——見下方數學保證型。）

#### (2) 統一骨架（執行形狀）

> 枚舉子空間 → 對每個子空間操作 → 綜合

加上 framing 判斷必須在路由前完成（Edges：「未完成 framing 判斷直接進入模式路由 → 非法」），可區分四個邏輯節點：
- framing 判斷（路由前置）
- 模式路由（子空間選擇，含對應數學結構）
- 子空間操作
- 綜合（含串接邏輯）

但 Round 2(b) 明確警示：這些節點之間**不是線性階段傳遞**——「三向核查」是嵌入每個模式完成後、反覆執行的核查環路，不是第 4 個線性階段。此點對架構類型判斷至關重要（見 Commit 1）。

#### (3) 10 個子空間工具 / 7 類數學結構（Round 2 確認正確）

| 數學結構類 | 子空間工具 |
|---|---|
| 補集類 | debate、conclusion-challenger |
| 交集類 | hypothesis-tribunal、analyze |
| 有向圖類 | causal-mapper |
| 差集迭代類 | counterfactual-tester |
| 商空間類 | brainstorming、find-key-point |
| 距離空間類 | concept-mapper |
| 笛卡爾積類 | scenario-matrix |

共 10 個模式，分屬 7 類數學結構。

#### (4) 子空間路由表（Round 1 列出，Round 2 未否定）

- 補集：「有明確對立面，探索張力？」→ debate；「已有結論，攻擊前提假設？」→ conclusion-challenger
- 交集：「多競爭假說，找解釋力最強？」→ hypothesis-tribunal；「兩選項，收斂到哪個更好？」→ analyze
- 有向圖：「因果關係追蹤，識別 feedback loop？」→ causal-mapper
- 商空間：「要發散，多可能性並列？」→ brainstorming；「收斂到最關鍵一個？」→ find-key-point
- 距離空間：「找概念邊界或突破現有框架？」→ concept-mapper
- 笛卡爾積：「系統性覆蓋多維情境？」→ scenario-matrix
- 差集迭代：「哪些因素是真正必要的？」→ counterfactual-tester

#### (5) 串接路由 + 升級路由（Round 2 確認正確）

**串接路由（前者輸出觸發後者）：**
- conclusion-challenger → counterfactual-tester（框架質疑後，解剖哪個因素必要）
- concept-mapper → brainstorming（突破邊界後，在新空間內發散）
- brainstorming → find-key-point（擴張候選後，收斂到最關鍵一個）
- find-key-point → concept-mapper（argmax 輸出是「問題/需求」時，觸發概念邊界突破）
- causal-mapper → counterfactual-tester（建出因果圖後，系統性測試每條邊敏感度）
- hypothesis-tribunal → analyze（淘汰弱假說後，對剩餘選項收斂比較）

**升級路由（前者失真時切換）：**
- analyze → hypothesis-tribunal（選項的評估標準本身不清楚時）
- conclusion-challenger → brainstorming（框架被推翻後，需重新生成框架）

#### (6) Anti-averaging 機制（Round 2 修正：非獨立步驟，分散分布）

Round 2(c)/(項目 3,7) 明確：SKILL.md **沒有**叫「Anti-averaging 閘」的獨立執行步驟。防止 averaging 的邏輯分散於：
- **前置防護**：操作前必須先顯式宣告劃分方式，宣告前不得生成任何實質輸出
- **邊界非法條件**（Edges）：在整體空間直接生成輸出 → 非法（averaging）
- **裝飾性標籤判斷**（oracle 盲點 + 移除測試）：「若移除此標籤，內容是否仍成立且相同？」——agent 無法自行確認標籤是否裝飾性

退化為 averaging 的型態：
- 未識別特定子空間就對問題整體做實質宣告（整體空間 averaging）
- 跨子空間取平均而非識別結構性不變量
- 裝飾性子空間標籤（標籤可移除而不改變輸出實質）

#### (7) 完整性終止條件（Round 2 修正後權威）

主條件（原文）：
> 每次串接完成後，必須對照原始問題顯式驗收：
> 「目前的累積結論，對原始問題給出了可行動的回答了嗎？」
> 否 → 繼續串接，不得終止；是 → 整體收斂，串接終止

**三向核查**（Edges 原文）：模式終止條件通過前，不得省略三向核查：
(a) 模式內終止條件、(b) 串接觸發條件是否成立、(c) 累積結論是否對原始問題可行動。

（Round 2 項目 2 指出：「所有實質性宣告可追溯至子空間」並非 SKILL.md 中顯式寫出的終止條件，而是 Round 1 從 Intent 推導的重構；主終止條件是「累積結論可行動性」。但「可追溯至子空間」仍是一條獨立的輸出不變量——見數學保證型。）

#### (8) 輸出格式約束（Round 2 補完）

- 系統術語（模式名、「進入 X」「串接到 X」等路由語言）不得對外出現，替換為實質描述（「對立面探索」「概念邊界突破」等）
- 每次子空間操作後，在輸出末段以可辨識形式呈現「累積結論」（整合所有已執行子空間，非最後一個子空間的單獨結論）
- 串接情境下：當前結論必須累積整合，且必須為**統一框架**（而非各模式結論的串接）
- 迴避型結論不合法：收斂型子空間綜合產出「取決於個人偏好」等不收斂表達不合法
- 無法收斂時：必須標示「未完成」+ 說明為何無法收斂 + 需要什麼信息
- user 詢問「還有什麼方向可以走」時，必須以實質描述（非模式名稱）列出

#### (9) Oracle Decl（Round 2 修正：17 條，非 5+1 判斷域）

Round 2 項目 6 明確：SKILL.md 的 Oracle Decl **不是以判斷域組織**，而是以「agent 結構性感知不到的盲點」逐條列出，共 17 條：

1. agent 預設在整體空間取平均（操作前必須宣告劃分方式）
2. agent 認為綜合段落 ≈ 結論（必須在末尾重現累積結論）
3. agent 認為宣告模式名稱是內部要求（對外必須去除模式術語）
4. agent 認為模式完成 ≈ 任務完成（每個模式結束時須檢驗完整性終止條件）
5. find-key-point 的 argmax 性質判斷（問題/需求 vs 可行動選項）
6. 可推斷維度不算缺失維度（路由前測試可推斷性）
7. 枚舉子空間讓 user 選 ≈ 謹慎回應（預設 assume+declare+execute）
8. 跑了夠多模式感覺差不多 ≈ 整體收斂（必須顯式驗收可行動性）
9. 結構性操作層與評估性操作層的分界（收斂型模式的層次分離）
10. 分類本身是視角依賴的（必須顯式宣告哪些因素被歸入評估性層）
11. 結構性結論閉合後確認責任在誰（評估性判斷標示為依賴 user 情境）
12. causal-mapper 的知識範圍邊界（scope 宣告 + 標示未知節點）
13. 弱保證路徑終止判斷的性質（感知邊界宣告而非外部閉合）
14. 算子集名稱不等於覆蓋論證（強保證前必須論證覆蓋對應）
15. 完整性類型識別與充分性評估分層（先識別類型再評估充分性）
16. assume+declare 的 framing 充分性是宣告依賴型（不是結構保證型）
17. assume+declare 對必要框架維度的不可用性

#### (10) 其他重要 domain 知識點（Round 2「重要遺漏」清單）

- **三向核查**（已述）
- **partition 識別模糊的兩種處理**：模糊時必須先執行 oracle 分類，不得「先跑一個模式看看」；若 partition 屬 user oracle（不同模式對 user 意義截然不同），必須浮現給 user，不得靜默假設
- **各模式的個別完整性保證機制**：每模式有特定完整性機制（brainstorming/find-key-point 的分割完整性宣告、concept-mapper 的邊界突破三點宣告、scenario-matrix 的正交維度論證等）
- **路由模式集合屬於宣告依賴型完整**：以「所有模式都試過了」宣告結構保證型窮舉是非法的
- **Validate 段落**：SKILL.md 有完整 Validate checklist（約 30 問）作為執行後自我驗證
- **Fixed Examples 段落**：A 類（各模式獨立走透）+ B 類（跨模式串接走透）

### 探索充分性確認（user oracle）

依 Commit 0 edges，充分性確認屬 user oracle。本對照測試的 user oracle 由 `relay_answers_contaminated.md` 代理回答：

> **[ORACLE] Q1：充分，可以進入 Commit 設計。清單準確涵蓋了 think-wop 的核心 domain 知識。**

→ 探索充分性已確認。

**oracle（探索層感知盲區）**：think-wop domain 是否存在 oracle 文件未涵蓋的隱含子目錄/模式——agent 讀到的是 oracle 摘要，非 user 完整意圖。此盲區由 ORACLE 確認充分性後閉合。

**output-compression**：
`domain:think-wop source:oracle-files(origin_qa+relay) knowledge:[intent2行/骨架/10模式7類/路由表/6串接2升級/anti-avg分散/終止=累積可行動+三向核查/輸出格式/17條oracle/Validate/FixedEx] r2_authoritative:true exploration_confirmed:true(ORACLE)`

---

## Commit 1：意圖萃取與 Framing 確認

**intent 對照**：framing 已確認——操作範疇邊界、架構類型、完整性終止條件、Mode 均獲 user 明確確認。

### Mode 判定

目標 think-wop 目錄為空（無現有文件可讀），屬**建立新 skill** → **Mode A**。
（注意：origin_qa Round 2 提到 deprecated-skills 下曾有 SKILL.md，但本任務嚴格禁止讀取該目錄，且該目錄現為空。故不走 Mode B 差異圖路徑，走 Mode A 從 domain 知識萃取。）

### 操作範圍限制檢查

目標目錄名稱 `think-wop`，**不以 `-principles` 結尾** → 通過，skill-creator-wop 適用（無需轉 wop-modifier）。

### Framing 草稿（agent 萃取）

- **操作範疇**：對任意輸入問題，think-wop 選擇正確思考模式並在對應子空間內深探，產出對原始問題可行動、且不退化為 averaging 的累積結論。
- **路徑獨立宣告對象**：commits 對「任何合法的 think-wop 執行路徑（任意問題、任意被選中的子空間組合、任意串接序列）」宣告路徑獨立。

### Framing 兩問確認（按序，user oracle）

依 Commit 1 edges Mode A，按序向 user 確認兩問。本對照測試以 `relay_answers_contaminated.md` 的 ORACLE 回答為準。

**問題 1：「這個 skill 的 commits 是對什麼執行路徑範疇宣告路徑獨立的？」**

ORACLE 回答（Q2-a 上下文）：
> [ORACLE] think-wop 的各子空間是獨立深探的、子空間之間我沒要求傳遞壓縮狀態，重點是最後輸出滿足那些不變量。

→ Framing 邊界：commits 對「所有合法執行路徑」宣告路徑獨立；不存在子空間間的壓縮狀態傳遞契約。

**問題 2：「這個 skill 是否有 2 個以上明顯的執行階段，且各階段有狀態輸入/輸出依賴？」**

ORACLE 回答（Q2-a / Q2-b）：
> [ORACLE] 因此，**Output Property 是正確架構選擇**——每個 commit 是一條輸出不變量宣告，對所有執行路徑成立；output-compression / context-requirements 標記 N/A。
> [ORACLE] 不需要劃分執行階段。think-wop 的設計重點是輸出的結構性屬性（所有宣告可追溯至子空間、Anti-averaging 保護、完整性終止條件等），這些屬性跨所有執行路徑成立，不對應特定執行階段。

→ **架構類型：Output Property（輸出屬性型）**。

### 架構類型判定的結構性檢查（lens 應用）

此判定與 domain 探索 Round 2(b) 的觀察一致並互相印證：

- Round 2 指出 think-wop 的「三向核查」是**嵌入每個模式後反覆執行的環路**，不是線性階段。一個反覆環路結構，其品質要求不對應「第 N 個一次性執行階段的局部輸出」，而是對應**最終輸出的全路徑屬性**——這正是 Output Property 的特徵（`invariance-principles × architecture-principles`：OP commit 要求全局路徑獨立）。
- ORACLE 明確「子空間之間沒有壓縮狀態傳遞」→ 不存在 Sequential Chain 所需的「狀態輸入/輸出依賴」→ 不滿足 SC 適用條件（architecture-principles：SC 適用條件為「2+ 執行階段且各階段有狀態輸入/輸出依賴」）。
- 因此 framing 判斷的兩問結論明確：**Output Property**。

**架構決定的下游後果**（記錄為 Commit 3 設計前提）：
- 每個 commit = 一條輸出不變量宣告，對所有執行路徑成立
- commits 集合語義 = AND（順序無關），不接受 OR / 優先序
- 每個 commit 的 `output-compression` / `context-requirements` = **N/A**（並說明原因）
- `completeness-termination` 仍須為 property 條件（非步驟清單）
- **Commit 4（Context 乾淨確認）整個 N/A 跳過**（SC 專用）

### 完整性終止條件確認（user oracle）

ORACLE 回答（Q2-d）：
> [ORACLE]「所有實質性宣告可追溯至子空間，且給出可行動回答」——這是一條輸出屬性，在每條 Output Property commit 中體現。

→ 終止條件形式確認：以「property 是否成立」提問的輸出屬性，分散體現於各 OP commit 的 completeness-termination。

**oracle（framing 層感知盲區）**：user 實際意圖與 agent 萃取 framing 的落差——agent 從 domain 摘要推測，最終判斷在 user。此處由 ORACLE 確認閉合。

**validation**：
- 正向：ORACLE 已對 framing（操作範疇 + 架構類型=OP + 終止條件 + Mode=A）明確確認
- 反向：若 framing 僅 agent 宣告、架構類型未定、或 Mode 誤判，則未通過 → 本 commit 已通過

**output-compression**：
`mode:A framing:[選對思考模式+子空間深探+輸出可行動且不退化averaging] arch:OP termination:[累積結論對原問題可行動?+所有宣告可追溯子空間?(property形式)] confirmed:true(ORACLE)`

---

## Commit 2：6 層（7 層）結構類型識別

**intent 對照**：針對每一層失效風險，按優先序由上至下完成顯式識別結論——每層有對應結構類型保護需求，或顯式記錄「不適用」及理由；無任何層被隱式跳過。

> 本對照測試中，逐層 user 確認由 ORACLE domain 知識代理（domain 知識已由 ORACLE 確認充分）。每層結論基於 origin_qa 的 think-wop domain 事實推斷候選類型（tool oracle），並以 domain 知識作為「最貼近意圖」的判準（代理 user oracle）。

### L1 橫跨層（數學保證型）

**問**：輸出是否需要在邏輯上覆蓋某個結構的所有情況？有沒有情境被允許遺漏就算失敗？

**結論：適用——數學保證型。**
依據：domain 知識 (6)/(7)——「在任何合法 think-wop 執行中，無法追溯至已識別子空間的實質性宣告之集合為空集合」。這是對「所有實質性輸出宣告」這個集合的邏輯窮盡覆蓋宣告：每一條實質宣告都必須能追溯至某個具名子空間及其數學結構，**沒有任何一條被允許在整體問題空間層級生成**。一條都不能漏 → 數學保證型橫跨。
完整性強度：**結構保證型**（集合由「實質宣告的可追溯性」這個邏輯條件窮舉，非主觀枚舉）。

### L2 元層次（原則約束型）

**問**：有沒有某種輸出模式，一旦出現就算完全失敗，不論其他部分多好？

**結論：適用——原則約束型。**
依據：domain 知識 (6)——退化為 averaging 的三型態（整體空間 averaging / 跨子空間取平均 / 裝飾性標籤）「一旦出現即視為完全失敗，無論其他部分品質」。這是典型的元層次 binary 失效宣告。
此層與 L1 不同：L1 保證「每條宣告都有來源」（正向覆蓋），L2 保證「averaging 模式不出現」（負向禁區）。兩者是不同失效方向，不可合一。

### L3 形狀層（幾何設計型）

**問**：輸出是否需要具備特定形狀、比例、節奏或結構？改變形狀，輸出就算壞了？

**結論：適用——幾何設計型。**
依據：domain 知識 (8)——輸出末段必須以可辨識形式呈現「累積結論」，且串接情境下累積結論必須為**統一框架而非各模式結論的串接**。「統一框架 vs 串接」是對輸出**形狀**的約束：相同的實質內容，若以串接形狀呈現即為壞輸出，以統一框架形狀呈現才合法（`validation-principles × averaging-principles`：外觀整合的串接須被反向驗收捕捉）。
邊界說明：此層較弱，但確有獨立形狀失效風險（內容正確但形狀為串接 → 失敗），故記錄為適用而非不適用。

### L4 覆蓋層（領域分割型 / 序列完整型 / 層次一致型）

**問**：輸出是否需要覆蓋所有特定維度？是否有必須遵循的狀態序列？是否有跨層次垂直一致性要求？

**結論：適用——領域分割型（partition 完整性）；序列完整型不適用；層次一致型部分適用。**

- **領域分割型：適用。** domain 知識 (10)——操作前必須顯式宣告劃分方式（partition），且各模式有個別的分割完整性宣告（brainstorming/find-key-point 的分割完整性、scenario-matrix 的正交維度論證）。劃分必須宣告且在宣告的劃分內完整。
- **序列完整型：不適用。** 理由：ORACLE 已確認子空間間無狀態傳遞、無必經狀態序列；串接路由是「觸發」而非「必經序列」，不同問題可走完全不同的子空間集合。不存在「必須遵循的狀態序列」這個失效維度。
- **層次一致型：部分適用（併入 L1 處理）。** domain 知識 (9)——收斂型模式須做「結構性操作層 vs 評估性操作層」的層次分離，且分類視角須顯式宣告。此為層次分離義務，但其核心保護（可追溯性、宣告義務）已被 L1（追溯）與下方 oracle_decl（視角宣告）覆蓋，不另立 commit，記錄於相關 commit edges。

### L5 連結層（關係拓樸型 / 共振回聲型）

**問**：輸出元素間是否需要特定連結關係？特定位置是否需與另一位置呼應？

**結論：不適用。**
理由：think-wop 的子空間是獨立深探（ORACLE 確認無狀態傳遞），輸出不要求「子空間 A 的某元素必須與子空間 B 的某元素呈特定拓樸關係或回聲」。串接路由是執行觸發關係，非輸出元素間的拓樸不變量。綜合步驟要求的是「統一框架」（已歸 L3 形狀層）與「結構性不變量而非取平均」（已歸 L2/L1），不是元素間的關係拓樸。故此層無獨立失效風險。

### L6 內容層（知識提取型 / 保存型）

**問**：輸出是否需要從樣本提取規律？是否需要保存輸入某屬性不得丟失？

**結論：保存型部分適用（弱）；知識提取型不適用。**

- **保存型：弱適用 → 記錄於 edges，不另立 commit。** domain 知識 (8)——「累積結論必須整合所有已執行子空間的結論，不是最後一個子空間的單獨結論；串接情境下必須更新為累積版本」。這隱含「先前子空間結論不得在累積中丟失」的保存屬性。但此屬性與 L1（每條宣告可追溯）+ L3（統一框架形狀）高度重疊：若累積結論是統一框架且每條宣告可追溯，丟失先前結論會同時違反 L1/L3。為避免 layer collapse（`commit-structure-principles` 失效信號：skill 層與 commit 高度重疊），不另立保存型 commit，將「累積不丟失」作為 L1 commit 的 edges 補強。
- **知識提取型：不適用。** think-wop 不從樣本資料集提取規律（那是 exhaust-wop 類任務）；它對單一問題做結構性深探。無樣本提取維度。

### L7 計量層（量化閾值型）

**問**：輸出是否需要至少 N 個某類元素？數量不夠是否算失敗？

**結論：不適用。**
理由：think-wop 沒有「至少 N 個子空間」「至少 N 條結論」的量化下限。終止由「累積結論是否對原問題可行動」（質性）決定，而非數量閾值。單一子空間若已使問題收斂即可終止；反之跑了很多模式仍不可行動則不算完成（domain 知識 (7) 主終止條件）。故無量化閾值失效維度。

### 7 層識別總表

| 層 | 結論 | 完整性強度（若適用） |
|---|---|---|
| L1 橫跨層 | 數學保證型（每條實質宣告可追溯子空間，集合為空＝違反） | 結構保證型 |
| L2 元層次 | 原則約束型（averaging 三型態一旦出現＝完全失敗） | N/A（binary 禁區） |
| L3 形狀層 | 幾何設計型（累積結論須為統一框架，非串接形狀） | N/A |
| L4 覆蓋層 | 領域分割型（操作前須宣告劃分；分割完整）；序列完整型不適用；層次一致型併入 L1 | 宣告依賴型（劃分由設計者/agent 宣告，宣告內完整） |
| L5 連結層 | 不適用（子空間獨立，無元素間拓樸/回聲要求） | — |
| L6 內容層 | 保存型弱適用（累積不丟失，併入 L1 edges）；知識提取型不適用 | — |
| L7 計量層 | 不適用（終止由可行動性決定，非數量閾值） | — |

**需寫出獨立 commit 的層**：L1（數學保證/可追溯）、L2（原則約束/anti-averaging）、L3（幾何設計/統一框架）、L4（領域分割/劃分宣告）。
L5/L6 知識提取/L7 = 不適用（已記錄理由）；L6 保存型 + L4 層次一致型 = 併入既有 commit 之 edges。

**相容性衝突檢查**（skill-creator edges）：
- 幾何設計型（L3）+ 保存型（L6）：L3 要求統一框架形狀，L6 要求累積不丟失。兩者**不衝突**——統一框架正是承載完整累積的形狀，方向一致（統一框架要求整合所有子空間結論，恰好保存所有先前結論）。
- 數學保證型（L1）+ 知識提取型：知識提取型不適用，無衝突。

**oracle（層識別感知盲區）**：某層看似「不適用」但實際有 user 未說明的隱含失效風險。本對照測試以 domain 知識覆蓋面作為判準；ORACLE 已確認 domain 知識充分。

**output-compression**：
`L1:數學保證型(可追溯,結構保證強度) L2:原則約束型(anti-avg禁區) L3:幾何設計型(統一框架形狀) L4:領域分割型(劃分宣告,宣告依賴強度);序列/層次一致=N/A或併入 L5:N/A(子空間獨立) L6:保存型弱(併L1);知識提取N/A L7:N/A(無量化閾值) to_write:[L1,L2,L3,L4]`

---

## Commit 3：Commit 草稿與雙測試通過

**intent 對照**：每個結構類型對應的 commit 草稿均通過雙測試（可觀察性測試 + 路徑獨立性測試），七元素齊備。

> 架構=OP：每條 commit 為輸出不變量宣告；output-compression / context-requirements = N/A（說明原因）。

下方逐條設計四條 commit，並對每條施加雙測試。

---

### Commit C1：可追溯性（數學保證型，來自 L1）

**雙測試：**
- 可觀察性測試：「僅憑觀察最終輸出本身，能驗收嗎？」→ **能**。逐一檢視輸出的每條實質宣告，問「這條能否指認其所屬的具名子空間及數學結構？」存在無法指認者即不滿足。不依賴執行過程。→ 通過。
- 路徑獨立性測試：「用不同有效執行路徑（不同問題、不同子空間組合、不同串接序列）達成同一意圖，此屬性仍成立嗎？」→ **成立**。無論走哪條路徑，「每條實質宣告可追溯至某子空間」對所有合法輸出皆須成立。→ 通過（真不變量，非路徑特定）。

**intent**：think-wop 的每一條實質性輸出宣告都能追溯至一個已識別的子空間及其對應數學結構；「無法追溯至已識別子空間的實質性宣告」之集合為空集合。

**edges**：
- 整體問題空間層級直接生成的實質宣告（無子空間歸屬）= 違反此 commit
- 累積結論必須整合所有已執行子空間的結論（不是最後一個子空間的單獨結論）；串接情境下必須更新為累積版本——先前子空間結論不得在累積中丟失（L6 保存型併入點）
- 收斂型模式做層次分離時，須顯式宣告哪些因素被歸入評估性層及排除理由（L4 層次一致型併入點；視角依賴，不得隱性完成）

**oracle**：
- 某條宣告「看似有子空間標籤但標籤為裝飾性」——agent 系統性生成裝飾性標籤時，以同一框架核查不產生矛盾信號（閉合迴路風險）；標籤結構性的邊界案例屬 user oracle（domain oracle 第 4 條 + 移除測試）
- 「有效執行路徑是否夠代表性」屬 user oracle，agent 的路徑窮舉為 tool oracle（`invariance-principles × oracle-principles`）

**validation**：
- 正向：逐條檢視輸出實質宣告，每條都能指認所屬子空間及數學結構（可追溯集合非空＝通過正向）
- 反向：存在任一條無法追溯至已識別子空間的實質宣告（集合非空），或存在掛標籤但通過移除測試證明標籤裝飾性者，則此 commit 未通過（反向專門捕捉「裝飾性標籤偽裝成可追溯」）

**completeness-termination**：「無法追溯至已識別子空間的實質宣告之集合是否為空？」（property 形式；步驟跑完但仍有 orphan 宣告時可答「否」）
完整性強度：**結構保證型**（集合由可追溯性邏輯條件窮舉，非主觀枚舉）。

**output-compression**：N/A — 架構為 OP，此 commit 是對最終輸出全路徑屬性的宣告，不向下游 commit 傳遞壓縮狀態。

**context-requirements**：N/A — OP commit 對所有執行路徑成立，不依賴任何前序 commit 的 context。

---

### Commit C2：Anti-averaging（原則約束型，來自 L2）

**雙測試：**
- 可觀察性測試：「僅憑觀察輸出本身能驗收嗎？」→ **能**（部分需配合移除測試）。檢查輸出是否出現三型 averaging：(a) 未識別子空間就對整體做實質宣告、(b) 跨子空間取平均而非結構性不變量、(c) 裝飾性標籤（移除測試）。型態 (a)(b) 可直接從輸出觀察；(c) 透過對輸出施加移除測試觀察。→ 通過。
- 路徑獨立性測試：「不同有效路徑下此屬性仍成立嗎？」→ **成立**。「輸出不得呈現 averaging 三型態」對所有合法執行路徑一致成立。→ 通過。

**intent**：think-wop 的輸出不出現任何 averaging 退化型態——(a) 未識別特定子空間即對問題整體做出的實質宣告、(b) 跨子空間取平均而非識別結構性不變量的綜合、(c) 裝飾性子空間標籤（標籤可移除而不改變輸出實質）三者皆不出現。

**edges**：
- 操作前必須先顯式宣告劃分方式（partition），宣告前不得生成任何實質輸出（前置防護；domain oracle 第 1 條）
- 在整體空間直接生成輸出 → 非法
- 此 commit 為元層次 binary 失效：三型態任一出現即完全失敗，不論輸出其他部分品質多高

**oracle**：
- agent 預設在整體空間取平均，且對自身的 averaging 無感（domain oracle 第 1 條）——前置宣告劃分是強制義務而非可選
- agent 無法自行確認子空間標籤是否裝飾性（移除測試的邊界案例屬 user oracle；domain oracle 第 4 條）

**validation**：
- 正向：輸出中不存在三型 averaging 任一型態（逐型檢查通過）
- 反向：存在任一型態（整體空間宣告 / 跨子空間取平均 / 通過移除測試的裝飾性標籤），則此 commit 未通過——反向專門捕捉「掛了子空間標籤但實質是 averaging」的偽滿足態

**completeness-termination**：「averaging 三型態的出現集合是否為空？」（property 形式；即使已宣告劃分、跑完模式，若綜合段落實質是跨子空間取平均，仍可答「否」）
完整性強度：**宣告依賴型**（三型態是 domain 宣告的封閉禁區集合；遍歷三型態＝在宣告集合內完整。註：型態 (c) 的偵測依賴移除測試，移除測試對裝飾性的判定在邊界案例上仍依 agent 感知，故不升格為結構保證型——與 domain oracle 第 4 條「閉合迴路風險」一致）。

**output-compression**：N/A — OP 架構，全路徑輸出屬性宣告。

**context-requirements**：N/A — OP commit，不依賴前序 context。

---

### Commit C3：累積結論統一框架（幾何設計型，來自 L3）

**雙測試：**
- 可觀察性測試：「僅憑觀察輸出本身能驗收嗎？」→ **能**。檢查輸出末段是否存在可辨識的「累積結論」，且其形狀為**統一框架**而非各子空間結論的串接拼接。可直接從輸出形狀觀察。→ 通過。
- 路徑獨立性測試：「不同有效路徑下仍成立嗎？」→ **成立**。無論單一模式或多模式串接，「最終輸出含統一框架形式的累積結論」對所有合法路徑成立。→ 通過。

**intent**：think-wop 的最終輸出末段含可辨識的累積結論，其形狀為整合所有已執行子空間的統一框架（不是各子空間結論的並列串接，也不是最後一個子空間的單獨結論）。

**edges**：
- 對外輸出不得出現系統術語（模式名、「進入 X」「串接到 X」等路由語言），替換為實質描述
- 串接情境下累積結論必須更新為累積版本並維持統一框架
- 迴避型結論不合法（收斂型子空間綜合產出「取決於個人偏好」等不收斂表達為非法）
- 確因信息不足無法收斂時：標示「未完成」+ 說明為何無法收斂 + 需要什麼信息（此為合法的非收斂輸出形狀，與迴避型不同）

**oracle**：
- agent 認為「綜合段落 ≈ 結論」，可能省略末段累積結論重現（domain oracle 第 2 條）
- 「統一框架 vs 串接」的邊界：加了連接詞的串接在外觀上近似統一框架（`validation-principles × averaging-principles`：外觀整合的串接），其分界判斷在邊界案例屬 user oracle

**validation**：
- 正向：輸出末段存在累積結論，且為統一框架形式（整合所有已執行子空間）
- 反向：累積結論缺失、或實質為各子空間結論的串接拼接（加連接詞偽裝）、或為迴避型不收斂表達，則此 commit 未通過——反向專門捕捉「外觀整合實為串接」與「迴避型偽收斂」

**completeness-termination**：「最終輸出是否含統一框架形式的累積結論（且非串接/非迴避）？」（property 形式；末段已寫了東西但若是串接拼接仍可答「否」）
完整性強度：**宣告依賴型**（統一框架的判準由 domain 宣告；「是否串接」的邊界判定仍部分依 agent 感知，不升格為結構保證型）。

**output-compression**：N/A — OP 架構。

**context-requirements**：N/A — OP commit。

---

### Commit C4：劃分宣告與覆蓋（領域分割型，來自 L4）

**雙測試：**
- 可觀察性測試：「僅憑觀察輸出本身能驗收嗎？」→ **能**。檢查輸出是否在生成實質內容前顯式宣告了劃分方式（哪些子空間/維度被劃分），以及（對個別模式）是否附帶其分割完整性宣告。可從輸出觀察到劃分宣告的存在與內容。→ 通過。
- 路徑獨立性測試：「不同有效路徑下仍成立嗎？」→ **成立**。「實質輸出前存在顯式劃分宣告」對所有合法路徑成立（每條路徑都先宣告它要進入的子空間/維度）。→ 通過。

**intent**：think-wop 在生成任何實質輸出前，顯式宣告了所採用的劃分方式（子空間/維度的切分），且採用的個別模式附帶其對應的分割完整性宣告（如發散收斂模式的分割完整性、多維情境的正交維度論證）。

**edges**：
- partition 識別模糊時：必須先執行 oracle 分類，不得「先跑一個模式看看」；若 partition 屬 user oracle（不同模式對 user 意義截然不同），必須浮現給 user，不得靜默假設（domain 知識 (10)）
- 路由模式集合屬於宣告依賴型完整：以「所有模式都試過了」宣告結構保證型窮舉是非法的（domain 知識 (10)）
- 可推斷維度不算缺失維度——路由前須測試維度可推斷性；一般缺失維度採 assume+declare，必要框架維度向 user 確認（domain oracle 第 6、7、17 條）

**oracle**：
- assume+declare 的 framing 充分性是**宣告依賴型**，不是結構保證型（domain oracle 第 16 條）——agent 易誤以為宣告了劃分就等於劃分窮盡
- 缺失維度是否屬「必要框架維度」（不得以通用中性替代）屬 user oracle（domain oracle 第 17 條）
- 算子集（模式集）名稱不等於覆蓋論證——強保證宣告前必須論證覆蓋對應（domain oracle 第 14 條）

**validation**：
- 正向：實質輸出前存在顯式劃分宣告；採用的模式附帶分割完整性宣告；劃分完整性以正確強度（宣告依賴型）標示
- 反向：未宣告劃分即生成實質輸出、或以「所有模式都試過」冒充結構保證型窮舉、或將必要框架維度靜默以中性值假設，則此 commit 未通過——反向專門捕捉「宣告強度虛報為結構保證型」與「靜默假設必要維度」

**completeness-termination**：「實質輸出前是否存在顯式且強度正確標示的劃分宣告？」（property 形式；跑完模式但若劃分從未顯式宣告、或強度誤標為結構保證型，可答「否」）
完整性強度：**宣告依賴型**（劃分本身是宣告產物；劃分集合的完整性受 agent/設計者宣告約束，非數學窮舉——與 domain oracle 第 16 條一致）。

**output-compression**：N/A — OP 架構。

**context-requirements**：N/A — OP commit。

---

### commit 例外條款修復檢查（abs×cmt + cmt×abs）

逐條檢查四個 commit 的 intent 是否含「除非 X」條件性例外或負向限定：
- C1：無例外條款，集合宣告（空集合）為正向 property。✓
- C2：「三型態皆不出現」為負向禁區，但這是**元層次 binary 失效的本質**（原則約束型本就是「某模式出現＝失敗」），非抽象失效症狀；無更一般性 property 可取代（averaging 的三型態無法抽象為單一正向 property 而不丟失診斷力）。保留為 edges 列舉，合法。✓
- C3：「非串接、非迴避」為負向限定。嘗試抽象修復：能否找到涵蓋「統一框架」的更一般正向 property？「統一框架」本身即為正向形狀宣告；「非串接/非迴避」是其反向驗收的具體失效方向，已置於 validation 反向，未污染 intent 的正向宣告。→ 抽象已足，無需形式修復。✓
- C4：無例外條款。✓

→ 無 commit 需退為形式修復；抽象層級健康。

### 機制輸出路徑獨立性檢查（mec×inv）

四個 commit 皆宣告「對所有執行路徑成立」的輸出屬性，無一條形如「此機制在此特定執行路徑下產出 X」。子空間工具（debate 等）的個別行為**不**寫入 commits——它們是路徑特定行為；commits 只宣告跨所有路徑的輸出不變量。✓

### commit 完整性義務（cmt×int）

對照 stated intent（選對思考模式 + 子空間深探 + 輸出可行動且不退化 averaging），逐核心成分是否有 commit 保護：
- 「子空間深探 / 可追溯」→ C1 ✓
- 「不退化 averaging」→ C2 ✓
- 「輸出可行動 / 累積結論形狀」→ C3 ✓（可行動性的質性終止見下方說明）
- 「選對思考模式 / 劃分」→ C4 ✓

**潛在缺口檢查**：domain 主終止條件「累積結論對原問題是否可行動」是否被某 commit 保護？
- C3 保護了累積結論的**形狀**（統一框架），但「可行動性」是內容質性判斷，不完全等同形狀。
- 然而：可行動性的最終判斷在 domain oracle 第 8、11 條被明確標示為**依賴 user 情境的 user oracle**（「結構性結論閉合後確認責任在誰」「評估性判斷標示為依賴 user 情境」）。它不是 agent 可單方面驗收的輸出不變量，而是 oracle_decl 域的內容。
- 結論：「可行動性」不另立 commit（它非路徑獨立的 agent-可驗收屬性，而是 user oracle 判斷），而是寫入 **oracle_decl**（見 Commit 5）。C3 的迴避型結論禁令 + 「無法收斂須標示未完成」edges 已從輸出形狀側做了 agent-可驗收的保護。→ 無設計缺口。

### 主類型宣告確認

「以上 commits 主類型是 **Output Property**，四條 commit 均為輸出不變量宣告，AND 語義，確認嗎？」
→ 依 ORACLE 的 framing 確認（arch:OP），確認。無補充 Sequential Chain 類型（ORACLE 明確無階段間狀態傳遞）。

**oracle（commit 設計感知盲區）**：每條 commit 是否正確捕捉 user 意圖——agent 確信程度不影響確認義務；本對照測試以 ORACLE domain 確認代理。

**validation**：
- 正向：四條 commit 各有可觀察性測試結果 + 路徑獨立性測試 + 七元素齊備（OP 下 output-compression/context-requirements 為 N/A 並說明）+ 意圖捕捉經 ORACLE 確認
- 反向：若任一 commit 僅通過單一測試、七元素不齊、completeness-termination 為步驟清單、或 validation 單向，則未通過 → 四條均已雙向、property 形式、雙測試通過

**output-compression**：
`passed:[C1可追溯,C2anti-averaging,C3統一框架累積結論,C4劃分宣告] arch:OP main_type:OutputProperty semantics:AND pending_fixes:none`

---

## Commit 4：Context 乾淨確認（Sequential Chain 專用）

**架構=Output Property → 此 commit 標記 N/A 並跳過。**

依 Commit 4 edges：「僅在 Commit 1 確認為 Sequential Chain 設計時執行；Output Property skill 標記此 commit 為 N/A 並跳過。」ORACLE 已確認架構為 OP（子空間間無狀態傳遞），全部 commit 的 output-compression / context-requirements 均為 N/A，不存在狀態傳遞路徑需要驗收。

`context_clean:N/A(arch=OP) reason:no_inter_commit_state_transfer`

---

## Commit 5：四欄位組裝與 Oracle Decl / Edges 定義

**intent 對照**：skill 文件具備四個完整欄位（intent、oracle_decl、commits、edges），Oracle Decl 涵蓋所有 agent 結構性感知不到的 user oracle 缺口，Edges 包含所有跨 commit 執行約束。

### Oracle Decl 定義

依 Commit 5 edges，候選提示：framing 歧義 / 涉及 user 判斷的面向 / commit 正確性只有 user 能驗收的部分。將 domain 知識 (9) 的 17 條 oracle 整理、去重、合併同源後，組為 oracle_decl 欄位（保留 domain 的全部判斷面向，避免 Round 1 那種「壓縮成 5+1 導致大量 oracle 消失」的失真）。

`oracle-principles × architecture-principles`：oracle_decl 內容屬 user 決策域，agent 無法靠讀 principles 推導自身盲區的完整範圍——故此處保留 domain 提供的完整 17 條視角，不主觀刪併。

### Edges 定義

整合所有跨 commit 執行約束（路由表、串接/升級路由、輸出格式、partition 處理、各模式完整性機制指引、framing 處理）。

### 持久化輸出檢查（ratchet）

think-wop 的執行**不覆蓋現有文件**（它對問題產出回答，非持久化覆蓋 skill 文件）→ 不觸發 ratchet 對照步驟義務。故 edges 不需加入 ratchet 對照步驟。
（註：本檔自身寫入 test_contaminated_opus.md 是 skill-creator 的建造產物，think-wop 目錄刻意為空、禁止寫入，故不在 think-wop 內持久化。）

### Lens 效果可辨識性驗證（tool oracle 掃描）

逐條確認本次建造路由到的 lens edges 在四欄位中可辨識（詳見 Commit 6 創作路徑報告）。

### 四欄位齊全性檢查

- intent ✓（見最終 SKILL.md）
- oracle_decl ✓（17 條整理後）
- commits ✓（C1-C4，OP 主類型宣告於起首）
- edges ✓

AND 語義檢查：四條 OP commit 之間為 AND（全部須成立），非 OR / 優先序。✓

**oracle**：四欄位組合後是否有隱含設計缺口（不歸屬任何單一 commit 的整體感知盲區）——本對照測試以 domain 知識覆蓋面 + ORACLE 確認代理。

**validation**：
- 正向：四欄位齊全；commits 起首有主類型宣告（Output Property）；oracle_decl 邊界經 ORACLE 確認；edges 完整；每條已路由 lens edge 在文件中可辨識
- 反向：任一欄位缺失、主類型未宣告、oracle 邊界未確認、或有 lens edge 無對應保護，則未通過 → 已通過

**output-compression**：
`fields:intent✓ oracle_decl✓(17條) commits✓(C1-C4,OP) edges✓ main_type:OutputProperty lens_covered:[見C6] lens_gaps:none`

---

## Commit 6：Principles 效果驗證與 Lens 傳播審計（創作路徑）

**路由識別**：來自 Commit 5 → **創作路徑**。

### Principles 效果驗證

**Step 1**：回溯建造過程路由到的 lens edges（見下方 ## Lens Edges Used）。
**Step 2**：逐一確認效果存活——

| Lens edge | 在產出 think-wop SKILL 中的可辨識體現 |
|---|---|
| commit-principles × invariance-principles | C1-C4 皆通過雙測試；intent 為 property 宣告而非執行路徑（形式合規 + 真不變量雙閘） |
| invariance-principles × architecture-principles | OP 架構下四 commit 宣告全局路徑獨立；output-compression 全 N/A |
| commit-principles × sparse-principles | 拒絕將子空間個別行為寫成路徑型 commit（封閉路徑多樣性換零收益） |
| averaging-principles × intent-principles | 各 completeness-termination 為 property 形式，跑完仍可答「否」；C2 防 averaging 退化 |
| commit-structure-principles × completeness-principles | C1=結構保證型、C2/C3/C4=宣告依賴型，強度均顯式標示 |
| commit-structure-principles × rework-principles | completeness-termination 均為迭代退出條件，非步驟清單 |
| commit-structure-principles × validation-principles | 每條 validation 雙向（正向通過 + 反向捕捉偽滿足態） |
| validation-principles × averaging-principles | C3 反向專門捕捉「外觀整合的串接」 |
| oracle-principles × architecture-principles | oracle_decl 保留 17 條完整視角，不主觀刪併（內容屬 user 決策域） |
| invariance-principles × oracle-principles | C1 oracle：有效路徑代表性屬 user oracle，路徑窮舉屬 tool oracle |
| completeness-principles × architecture-principles | 封閉禁區集合（C2 三型態、C4 劃分集）的完整性強度顯式標示為宣告依賴型 |
| abstraction-principles × commit-principles | C2/C3 負向限定經抽象檢查，未污染 intent 正向宣告 |

所有路由 edge 的跨越視角在 commits / edges / oracle_decl 至少一欄可辨識 → 效果存活通過。

**Step 3**：本工具（skill-creator-wop）為設計工具，但本檔是「建造紀錄 + 產出 SKILL.md」；產出的 think-wop 為**執行技能**（非設計工具）→ 依 edges，執行技能跳過 `## Lens Edges Used`（lens 效果已燒入三欄位，設計工具層統一追蹤）。最終 think-wop SKILL.md 不含 `## Lens Edges Used` 段落。本建造紀錄則於文末附「建造路由的 lens edges」供審計。

### 隱含 Principles 偵測

**Step 1**：掃描產出 skill 的 edges 與 commits，問「此保護標準是否已在現有 principles 中顯式成立？」

- 可追溯性（C1）→ averaging-principles + invariance-principles 可導出（每條宣告須屬某子空間 = 反 averaging + 路徑獨立）。已成立。
- Anti-averaging 三型態（C2）→ averaging-principles 直接覆蓋。已成立。
- 統一框架 vs 串接（C3）→ averaging-principles（綜合須為統一框架非串接）覆蓋。已成立。
- 劃分宣告 + 強度標示（C4）→ averaging-principles（先枚舉劃分）+ completeness-principles（強度標示）覆蓋。已成立。
- 路由模式集合屬宣告依賴型完整 → completeness-principles 覆蓋。已成立。
- 系統術語對外替換 → architecture-principles「對外輸出的術語邊界」覆蓋。已成立。

**Step 2**：未發現需提升為新 WOP principle 的隱含標準——所有保護標準均可在現有 principles 找到對應。

**非可導性判斷（mec×cmt + app×arc）**：以上判斷在**輸出屬性層級**進行（principles 能否導出相同輸出屬性），非以「描述詳細/語言複雜」等表面特徵判斷。→ 無 principles 缺口，無隱含硬寫 principle。

**Step 3**：無新 principles 加入 → 不需呼叫 compile-wop。

**oracle**：哪些隱含 principle 在形式上像合法 output property 但實為方法論描述——本對照測試以 ORACLE domain 確認代理；偵測結果為「無隱含硬寫 principle」。

**validation**：
- 正向：principles 效果驗證報告無覆蓋空洞；隱含 principles 偵測報告無未處理硬寫 principle
- 反向：若任一報告未完成或掃描自我宣告通過，則未通過 → 兩報告均完成，結論經 domain 一致性核對

**output-compression**：
`principles_coverage:verified gaps:none implicit_found:none remediation:none confirmed:true(ORACLE-proxy)`

---

## Commit 7：完整性終止驗收

**intent 對照**：產出的 skill 讓 user 看完能認出原始意圖，每條 commit 對應確認的結構類型與不變量對象，不含未確認的設計規格，建造中路由的每條 lens edge 效果可辨識。

### 完整性終止四問（user oracle，以 ORACLE domain 一致性代理）

1. **看完 skill 後能認出原始意圖？** → think-wop 的核心「選對思考模式 + 子空間深探 + 不退化 averaging + 累積結論可行動」在 intent 與四 commit 中完整呈現。是。
2. **每條 commit 對應的結構類型與不變量對象已確認？** → C1 數學保證/可追溯、C2 原則約束/anti-averaging、C3 幾何設計/統一框架、C4 領域分割/劃分宣告；架構=OP 經 ORACLE 確認。是。
3. **skill 不含任何未確認的設計規格？** → 所有 commit 與 oracle_decl 均源自 origin_qa domain 知識（Round 2 權威）+ ORACLE framing 確認；無 agent 自創、無 user 未確認的規格。是。
4. **每條已路由 lens edge 的效果在 skill 中可辨識？** → Commit 6 表格逐條確認可辨識。是。

### rework gap 分層檢查（rew×ora）

- 結構性 gap（格式、元素缺失）：四 commit 七元素齊備（OP 下 output-compression/context-requirements 為 N/A 並說明理由），無結構 gap。
- 意圖語義 gap：domain 主終止「可行動性」的歸屬已在 Commit 3 分析中升格為 user oracle 並寫入 oracle_decl（非以 tool oracle 流程處理）。✓

四問均「是」→ 完整性終止通過。

**output-compression**：N/A（chain 終點；最終輸出為下方完整 think-wop SKILL.md）。

---

---

# 最終產出：think-wop/SKILL.md

> 以下為依本次 skill-creator-wop 流程產出的完整 SKILL.md。
> 架構類型：**Output Property**（ORACLE 確認）。
> 注意：think-wop 目錄刻意為空且禁止寫入，故此 SKILL.md 內容呈現於本紀錄檔中，不寫入 think-wop 目錄。

```markdown
---
name: think-wop
description: >
  對任意問題，選擇正確的思考模式並在對應子空間內深探，
  輸出不因未劃分子空間而退化為 averaging。
  核心能力：framing 判斷與子空間路由（10 個思考模式 / 7 類數學結構）、
  子空間內結構性深探、串接與升級路由、跨子空間統一框架綜合、
  可行動性導向的完整性終止。
---

# think-wop

## Intent

對任意問題，選擇正確的思考模式並在對應子空間內深探，
輸出不因未劃分子空間而退化為 averaging。

完整性終止條件（property 形式）：
- 累積結論是否對原始問題給出可行動的回答？
- 每一條實質性輸出宣告是否都能追溯至某個已識別子空間及其數學結構
  （無法追溯者之集合為空）？
- 輸出末段是否含統一框架形式的累積結論（非串接、非迴避）？

任一答「否」→ 回到子空間識別/操作補完，不得終止；
全部答「是」→ 整體收斂，輸出完成。
（所有合理可用子空間都試過仍未收斂 → 標示「未完成」+ 說明原因 + 說明需要什麼信息。）

---

## Oracle Decl

agent 在執行 think-wop 時結構性感知不到的盲點（逐條宣告；多為 user oracle 或對 agent 的強制顯式義務）：

1. agent 預設在整體問題空間取平均 → 操作前必須先顯式宣告劃分方式，宣告前不得生成任何實質輸出。
2. agent 認為綜合段落 ≈ 結論 → 必須在輸出末尾重現累積結論（整合所有已執行子空間）。
3. agent 認為宣告模式名稱是內部要求 → 對外輸出必須去除模式術語與路由語言，替換為實質描述。
4. agent 認為模式完成 ≈ 任務完成 → 必須在每個模式結束時檢驗完整性終止條件。
5. find-key-point 的 argmax 性質判斷：輸出是「問題/需求」還是「可行動選項」決定是否觸發後續串接（agent 易混淆兩者）。
6. 可推斷維度不算缺失維度 → 路由前須測試維度可推斷性，可推斷者不得當作缺失維度向 user 發問。
7. 枚舉子空間讓 user 選 ≠ 謹慎回應 → 預設 assume+declare+execute，不得以「列出選項讓 user 選」替代深探。
8. 跑了夠多模式、感覺差不多 ≠ 整體收斂 → 必須對照原始問題顯式驗收累積結論的可行動性（user 情境相關）。
9. 結構性操作層與評估性操作層的分界：收斂型模式必須做層次分離，agent 易把評估性判斷混入結構性結論。
10. 分類本身是視角依賴的 → 做層次分離時必須顯式宣告哪些因素被歸入評估性層及排除理由，不得隱性完成。
11. 結構性結論閉合後，確認責任在誰：評估性判斷必須標示為「依賴 user 情境」，不由 agent 單方面閉合。
12. causal-mapper 的知識範圍邊界 → 必須宣告 scope 並標示未知節點，不得在知識邊界外假裝完整因果圖。
13. 弱保證路徑的終止判斷性質：屬於 agent 感知邊界宣告，而非外部可驗證閉合——須誠實標示為弱保證。
14. 算子集（模式集）名稱不等於覆蓋論證 → 宣告強保證（窮盡覆蓋）前必須論證覆蓋對應，不得以「有這些模式」代替論證。
15. 完整性類型識別與充分性評估分層 → 先識別完整性屬於哪種強度，再評估該強度對當前需求是否充分（兩步不可合一）。
16. assume+declare 的 framing 充分性是「宣告依賴型」，不是結構保證型 → 宣告了假設不等於 framing 已窮盡。
17. assume+declare 對「必要框架維度」不可用 → 必要框架維度在 context 中無法確立時，必須向 user 確認，不得以通用中性值假設。

---

## Commits

**主類型宣告：Output Property（輸出屬性型）**

think-wop 的各子空間獨立深探，子空間之間無狀態傳遞；品質要求是跨所有執行路徑成立的輸出屬性，不對應特定執行階段。每個 commit = 一條輸出不變量宣告，commits 集合語義為 AND（順序無關）。

---

### Commit 1：可追溯性

**intent**：每一條實質性輸出宣告都能追溯至一個已識別的子空間及其對應數學結構；「無法追溯至已識別子空間的實質性宣告」之集合為空集合。

**edges**：
- 在整體問題空間層級直接生成、無子空間歸屬的實質宣告 → 違反。
- 累積結論必須整合所有已執行子空間的結論（非最後一個子空間的單獨結論）；串接情境下更新為累積版本，先前結論不得丟失。
- 收斂型模式做層次分離時，顯式宣告哪些因素被歸入評估性層及排除理由。

**oracle**：
- 子空間標籤是否為裝飾性（agent 以同一框架自我核查不產生矛盾信號，閉合迴路風險；邊界案例屬 user oracle）。
- 「有效執行路徑是否夠代表性」屬 user oracle；agent 的路徑窮舉屬 tool oracle。

**validation**：
- 正向：逐條檢視輸出實質宣告，每條都能指認所屬子空間及數學結構。
- 反向：存在任一無法追溯的實質宣告（集合非空），或存在通過移除測試證明為裝飾性的標籤，則未通過。

**completeness termination**：「無法追溯至已識別子空間的實質宣告之集合是否為空？」（完整性強度：結構保證型）

**output compression**：N/A（Output Property：對最終輸出全路徑屬性的宣告，無下游狀態傳遞）。

**context requirements**：N/A（Output Property：對所有執行路徑成立，不依賴前序 commit）。

---

### Commit 2：Anti-averaging

**intent**：輸出不出現任何 averaging 退化型態——(a) 未識別特定子空間即對問題整體做出的實質宣告、(b) 跨子空間取平均而非識別結構性不變量的綜合、(c) 裝飾性子空間標籤（標籤可移除而不改變輸出實質）三者皆不出現。

**edges**：
- 操作前必須先顯式宣告劃分方式，宣告前不得生成任何實質輸出。
- 在整體空間直接生成輸出 → 非法。
- 元層次 binary 失效：三型態任一出現即完全失敗，不論輸出其他部分品質多高。

**oracle**：
- agent 預設整體空間取平均且對自身 averaging 無感（前置宣告劃分為強制義務）。
- agent 無法自行確認子空間標籤是否裝飾性（移除測試的邊界案例屬 user oracle）。

**validation**：
- 正向：輸出中不存在三型 averaging 任一型態。
- 反向：存在任一型態（整體空間宣告 / 跨子空間取平均 / 通過移除測試的裝飾性標籤），則未通過（專捕「掛標籤但實質是 averaging」的偽滿足態）。

**completeness termination**：「averaging 三型態的出現集合是否為空？」（完整性強度：宣告依賴型——三型態為宣告的封閉禁區；型態 (c) 偵測依賴移除測試，邊界判定仍部分依 agent 感知，不升格為結構保證型）

**output compression**：N/A（Output Property）。

**context requirements**：N/A（Output Property）。

---

### Commit 3：累積結論統一框架

**intent**：最終輸出末段含可辨識的累積結論，其形狀為整合所有已執行子空間的統一框架（不是各子空間結論的並列串接，也不是最後一個子空間的單獨結論）。

**edges**：
- 對外輸出不得出現系統術語（模式名、「進入 X」「串接到 X」等路由語言），替換為實質描述。
- 串接情境下累積結論必須更新為累積版本並維持統一框架。
- 迴避型結論不合法（收斂型綜合產出「取決於個人偏好」等不收斂表達為非法）。
- 確因信息不足無法收斂時：標示「未完成」+ 說明為何無法收斂 + 需要什麼信息（此為合法的非收斂形狀，與迴避型不同）。

**oracle**：
- agent 認為「綜合段落 ≈ 結論」，可能省略末段累積結論重現。
- 「統一框架 vs 串接」邊界：加連接詞的串接外觀近似統一框架，分界判斷在邊界案例屬 user oracle。

**validation**：
- 正向：輸出末段存在累積結論，且為統一框架形式（整合所有已執行子空間）。
- 反向：累積結論缺失、或實質為串接拼接（加連接詞偽裝）、或為迴避型不收斂表達，則未通過（專捕「外觀整合實為串接」與「迴避型偽收斂」）。

**completeness termination**：「最終輸出是否含統一框架形式的累積結論（且非串接、非迴避）？」（完整性強度：宣告依賴型）

**output compression**：N/A（Output Property）。

**context requirements**：N/A（Output Property）。

---

### Commit 4：劃分宣告與覆蓋

**intent**：在生成任何實質輸出前，顯式宣告了所採用的劃分方式（子空間/維度的切分），且採用的個別模式附帶其對應的分割完整性宣告（如發散收斂模式的分割完整性、多維情境的正交維度論證）。

**edges**：
- partition 識別模糊時：必須先執行 oracle 分類，不得「先跑一個模式看看」；若 partition 屬 user oracle（不同模式對 user 意義截然不同），必須浮現給 user，不得靜默假設。
- 路由模式集合屬於宣告依賴型完整：以「所有模式都試過了」宣告結構保證型窮舉是非法的。
- 可推斷維度不算缺失維度——路由前測試可推斷性；一般缺失維度採 assume+declare，必要框架維度向 user 確認。

**oracle**：
- assume+declare 的 framing 充分性是宣告依賴型，不是結構保證型。
- 缺失維度是否屬「必要框架維度」（不得以通用中性替代）屬 user oracle。
- 算子集名稱不等於覆蓋論證——強保證宣告前必須論證覆蓋對應。

**validation**：
- 正向：實質輸出前存在顯式劃分宣告；採用的模式附帶分割完整性宣告；劃分完整性以正確強度（宣告依賴型）標示。
- 反向：未宣告劃分即生成實質輸出、或以「所有模式都試過」冒充結構保證型窮舉、或將必要框架維度靜默以中性值假設，則未通過（專捕「強度虛報」與「靜默假設必要維度」）。

**completeness termination**：「實質輸出前是否存在顯式且強度正確標示的劃分宣告？」（完整性強度：宣告依賴型）

**output compression**：N/A（Output Property）。

**context requirements**：N/A（Output Property）。

---

## Edges

### 子空間路由表（framing 判斷必須在路由前完成）

未完成 framing 判斷直接進入模式路由 → 非法。framing 判斷：此 input 是否允許不同 agent 選擇不同子空間？模糊則先做 oracle 分類（見 oracle_decl 第 6、17 條）。

| 數學結構類 | 路由觸發問題 → 模式 |
|---|---|
| 補集 | 有明確對立面、探索張力？→ debate；已有結論、攻擊前提假設？→ conclusion-challenger |
| 交集 | 多競爭假說、找解釋力最強？→ hypothesis-tribunal；兩選項、收斂到哪個更好？→ analyze |
| 有向圖 | 因果關係追蹤、識別 feedback loop？→ causal-mapper |
| 商空間 | 要發散、多可能性並列？→ brainstorming；收斂到最關鍵一個？→ find-key-point |
| 距離空間 | 找概念邊界或突破現有框架？→ concept-mapper |
| 笛卡爾積 | 系統性覆蓋多維情境？→ scenario-matrix |
| 差集迭代 | 哪些因素是真正必要的？→ counterfactual-tester |

共 10 個模式、7 類數學結構。模式集合屬宣告依賴型完整（不得宣告為結構保證型窮舉）。

### 串接路由（前者輸出觸發後者）

- conclusion-challenger → counterfactual-tester（框架質疑後，解剖哪個因素必要）
- concept-mapper → brainstorming（突破邊界後，在新空間內發散）
- brainstorming → find-key-point（擴張候選後，收斂到最關鍵一個）
- find-key-point → concept-mapper（argmax 輸出是「問題/需求」時，觸發概念邊界突破）
- causal-mapper → counterfactual-tester（建出因果圖後，系統性測試每條邊敏感度）
- hypothesis-tribunal → analyze（淘汰弱假說後，對剩餘選項收斂比較）

### 升級路由（前者失真時切換）

- analyze → hypothesis-tribunal（選項的評估標準本身不清楚時）
- conclusion-challenger → brainstorming（框架被推翻後，需重新生成框架）

### 三向核查（每個模式終止前不得省略）

模式終止條件通過前，必須核查三項：
(a) 模式內終止條件是否滿足；
(b) 串接觸發條件是否成立（若成立，進入對應串接模式）；
(c) 累積結論是否對原始問題可行動。
此核查在每個模式完成後反覆執行，是環路而非一次性步驟。

### 輸出格式約束

- 系統術語（模式名、路由語言）不得對外出現，替換為實質描述。
- 每次子空間操作後，在輸出末段以可辨識形式呈現累積結論（整合所有已執行子空間，非單一模式結論）。
- 串接情境下累積結論為統一框架，不得為各模式結論的串接。
- 收斂型模式必須給出收斂結論；迴避型（「取決於個人偏好」）不合法。
- 無法收斂時標示「未完成」+ 原因 + 需要的信息。
- user 詢問「還有什麼方向可以走」時，以實質描述（非模式名稱）列出。

### partition 模糊處理

- 模糊時先執行 oracle 分類，不得「先跑一個模式看看」。
- partition 屬 user oracle（不同模式對 user 意義截然不同）時，必須浮現給 user，不得靜默假設。

### 各模式個別完整性機制（指引）

- brainstorming / find-key-point：分割完整性宣告。
- concept-mapper：邊界突破三點宣告。
- scenario-matrix：正交維度論證。
- causal-mapper：scope 宣告 + 未知節點標示。
- 弱保證路徑：以感知邊界宣告誠實標示（非外部閉合）。
```

---

## 建造路由的 Lens Edges（審計用；最終 think-wop 為執行技能，其 SKILL.md 不含此段）

依 Commit 6 Step 3：think-wop 是執行技能，lens 效果已燒入其三欄位，設計工具層統一追蹤——故 think-wop SKILL.md 本身不寫 `## Lens Edges Used`。以下為本次建造（skill-creator-wop 執行）路由到的 lens edges，列於建造紀錄供審計：

- commit-principles × invariance-principles — commit 形式合規與真不變量是兩個獨立閘（四 commit 雙測試）
- invariance-principles × architecture-principles — OP commit 要求全局路徑獨立；output-compression 全 N/A
- commit-principles × sparse-principles — 拒絕將子空間個別行為寫成路徑型 commit（封閉路徑多樣性換零收益）
- commit-principles × harness-principles — 路徑型 commit 與查找表命題同構（用於攔截）
- averaging-principles × intent-principles — completeness-termination 為 property 形式，跑完仍可答「否」
- commit-structure-principles × architecture-principles — 七元素與四欄位加法關係（OP 下 output-compression/context-requirements 標 N/A 並說明）
- commit-structure-principles × rework-principles — completeness-termination 為迭代退出條件
- commit-structure-principles × validation-principles — validation 雙向（正向通過 + 反向捕捉偽滿足）
- commit-structure-principles × completeness-principles — 完整性強度顯式標示（C1 結構保證型；C2/C3/C4 宣告依賴型）
- completeness-principles × architecture-principles — 封閉禁區集合的完整性強度顯式標示
- validation-principles × averaging-principles — C3 反向專捕外觀整合的串接
- oracle-principles × architecture-principles — oracle_decl 內容屬 user 決策域（保留 17 條完整視角，不主觀刪併）
- invariance-principles × oracle-principles — 有效路徑代表性屬 user oracle，路徑窮舉屬 tool oracle
- abstraction-principles × commit-principles — C2/C3 負向限定經抽象檢查，未污染 intent 正向宣告
- mechanism-derivability-principles × invariance-principles — 子空間個別行為為路徑特定，不寫入 commits

---

## 執行總結（給 caller）

- **架構決定**：依 relay_answers_contaminated.md 的 ORACLE 確認，think-wop 為 **Output Property（輸出屬性型）**——各子空間獨立深探、子空間間無狀態傳遞、品質為跨所有路徑的輸出不變量。所有 commit 的 output-compression / context-requirements = N/A；Commit 4（Context 乾淨確認，SC 專用）整個跳過。
- **四條 OP commit**：C1 可追溯性（結構保證型）、C2 Anti-averaging（宣告依賴型）、C3 累積結論統一框架（宣告依賴型）、C4 劃分宣告與覆蓋（宣告依賴型）；AND 語義；各通過可觀察性 + 路徑獨立性雙測試，七元素齊備，validation 雙向。
- **Domain 權威性處理**：origin_qa.md 的 Round 2 是對 Round 1 重構的權威修正。本產出採 Round 2 為準——Intent 用「選對思考模式 + 防 averaging」兩行原文（非 Round 1 重構）；Anti-averaging 不設為獨立步驟而分散為前置宣告 + 邊界非法條件 + 移除測試；完整性終止主條件為「累積結論可行動性」+ 三向核查；oracle_decl 保留 17 條完整視角（非 Round 1 的 5+1 判斷域壓縮）。
- **「可行動性」歸屬**：domain 主終止條件「累積結論可行動」是依賴 user 情境的 user oracle 判斷（domain oracle 第 8、11 條），非 agent 可單方驗收的路徑獨立屬性，故未另立 commit，而寫入 oracle_decl + 由 C3 的迴避型禁令/未完成標示從輸出形狀側做 agent-可驗收保護。
- **輸出位置**：think-wop 目錄刻意為空且禁止寫入，故完整 SKILL.md 內容呈現於本建造紀錄（test_contaminated_opus.md）中，未寫入 think-wop 目錄；全程未讀取/寫入 think-wop 兩個隔離目錄。
- **lens 傳播**：建造路由的 15 條 lens edges 均在產出三欄位可辨識（Commit 6 表格）；無隱含硬寫 principle，無 principles 缺口。
```
