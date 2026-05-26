---
name: design-notes
description: >
  WOP 設計決策與推導過程的紀錄。給人看，不給 agent 執行。
  包含移除內容的背景說明、架構演化紀錄、測試結果。

---

# design-notes

設計決策與推導過程的紀錄。這份文件給人看，不給 agent 執行。
對應的正式文件在各 skill / principles 檔案裡。

---

## WOP 是從約束長出來的 Agent

對話日期：2026-05-19

**觀察**：完整運行的 WOP 系統在結構上等價於一個 agent。

| WOP 組件 | Agent 等價 |
|---|---|
| lens + CLAUDE.md | System prompt |
| proxy-wop | Orchestrator |
| taste-standards 檔案 | 記憶/狀態 |
| skill 系統 | 工具集 |
| hooks | 強制前置條件 |

**與手寫 agent 的根本差異**：

手寫 agent 把路由寫死在程式碼裡（`if task_type == X: invoke(tool_Y)`）。WOP 只定義邊界，路由由 LLM 推斷。後果：
1. 新增 skill 不需要修改 orchestrator——proxy-wop 的路由是推斷的，不是枚舉的
2. 退化模式不同：程式碼 agent 遇到未預期情況會 exception；WOP 退化為「LLM 用自己的判斷填空」
3. Source code 是人類語言，任何人讀 markdown 就能理解整個系統在做什麼

**最重要的觀察——架構的來源**：

WOP 從未說「讓我們建一個 agent」。它從「怎麼寫出好的約束」這個問題出發，跟著原則走到底：
- 約束要有記憶 → taste-standards 出現
- 記憶要能跨 domain 路由 → lens 出現
- 執行要有統一入口 → proxy-wop 出現
- 入口要強制執行 → hooks 出現

memory、routing、orchestration 從第一性原理裡長出來，不是被設計進去的。這說明 agent 架構的核心組件不是設計選擇——它們是任何足夠嚴格的約束系統的必然結果。

**實踐意涵**：

WOP 的擴展原則因此是：**加約束，不加配管**。新的能力需求（新 domain、新 skill）只需定義該能力的邊界，routing 和 orchestration 自動吸收，不需要動 orchestrator。

---

## skill-design-principles｜發現缺失約束

對應 skill：skill-design-principles

移除原因：測試確認 agent 讀入 sparse-principles + intent-principles 後，以下三條問題可以自然推導出來，放入文件屬於代勞模型能力。

移除內容：

從失敗點往回推的問題：
- 「agent 在這裡走偏，是因為缺少哪條邊界定義？」
- 「移除這條補丁，agent 自然會做對嗎？」（sparse-principles 驗證）
- 「這條補丁是合法性還是完整性的補救？」

設計背景：

第一條是從失敗點定位缺口的起點——不問「哪裡出錯」而是問「缺少哪條邊界」，把失敗事件轉化成約束缺失的診斷。

第二條是 sparse-principles 核心判斷問題的應用，確保補丁本身不是新的路徑規格。

第三條區分合法性（防止做錯）和完整性（防止做不完整）兩種缺口性質，診斷方向不同：合法性缺口要加禁區，完整性缺口要加終止條件。

測試情境：2026-05-07 對話中，給 agent 只讀 sparse-principles + intent-principles，要求找 sop-mining 邊界案例的缺失約束，agent 自然產出了三條問題對應的分析，並自行區分了合法性與完整性的診斷框架。

---

## Q1–Q4 架構討論結論

對話日期：2026-05-09

**Q1：「skill 必須有完整性終止條件」應該放哪一層？**

Principles = 標準宣告（what compliance looks like）。
Leaf = 行為執行（how to produce / verify compliance）。
兩者互補不重複——principles 說「應該長什麼樣」，leaf 說「我來確認它有沒有長那樣」。
責任歸屬：標準缺失 → principles 問題；行為缺失 → leaf 問題，可獨立診斷。

**Q2：新 section 的歸屬層級**

標準放在需要遵守它的所有 leaf 的最近共同祖先。
Oracle 邊界是 skill 設計執行層的關注，不是更上層哲學（sparse / intent），
當時判斷放在 skill-design-principles 是正確層級——但 skill-design-principles 後來解散，Oracle 邊界已搬入 architecture-principles。

**Q3：Leaf 結構與 framework 的位置**

```
leaf = { intent, oracle_decl, edges, validate }
```

Framework 不固化在 leaf——它活在 best_skill 裡，由 ratchet 動態演化。
Edges 含兩種：禁區邊界（低代價）+ 生成空間約束 framework（高代價，優先外包給 ratchet）。

Ratchet 架構：
```
needs leaf → generate(leaf + current_principles) → current_skill
→ validate(current_skill, leaf.validate)
→ 勝出則晉升為 best_skill
```

validate = 對現有 WOP 的 query，不是新節點。

**Q4：Tree-wide 去耦合**

每個 node 只編碼無法從它參照的 nodes 推導出來的東西。
能推導的往上移，不能推導的往下留。
Inner nodes = 內部思考（標準宣告）；Leaf nodes = 外部思考（行為執行）。
Inner node 不應出現行為描述，出現了就是越界變成外部思考。

---

## skill-design-principles 解散紀錄

日期：2026-05-09

解散原因：所有內容分析後發現，沒有任何一條是 skill-design-principles 作為獨立 principles file 的專有知識——全部屬於 architecture-principles（標準宣告）或 leaf（行為描述）。

內容搬遷去向：

| 原內容 | 搬遷目標 |
|--------|----------|
| 執行層兩種類型（封閉集合/開放生成） | architecture-principles → Leaf 執行層設計 |
| 封閉集合的設計需求 | architecture-principles → Leaf 執行層設計 |
| 開放生成的設計需求 | architecture-principles → Leaf 執行層設計 |
| 目標的位置 | architecture-principles → 目標的位置 |
| Oracle 邊界 | architecture-principles → Oracle 邊界 |
| 方法型約束的意圖挖掘 | wop-modifier → edges |
| Leaf 結構 | 已在 architecture-principles，重複移除 |
| 發現缺失約束（實作規範） | wop-modifier validate（邊界案例設計原則） |

同時發現：principles files 之間不應有從屬關係，只有 leaf 在執行前讀入所需的 principles。「參照上層」的設計是錯誤的，已從 architecture-principles 移除。

---

## intent-principles 步驟流程移除紀錄

日期：2026-05-09

移除內容：
```
設計邊界案例 → 執行 → 觀察 agent 在哪裡走偏
 → 從失敗點往回推：「這裡缺少哪條邊界定義？」
 → 用 sparse-principles 驗證補丁合法性
 → 補入，重新測試
```

移除原因：測試已確認 agent 讀入 sparse-principles + intent-principles 後自然推導出這些步驟，屬於代勞模型能力。義務聲明（「必須執行邊界案例」）保留，步驟移除。

無搬遷目標：代勞內容不搬移，直接移除。

---

## skill-design-principles 邊界案例設計原則待搬遷

日期：2026-05-09

待搬遷內容：

邊界案例設計原則：
- 選擇「清單全部執行完，但目標仍可能未達成」的場景
- 不選擇「清單根本無法執行」的場景（那是觸發條件問題，不是約束缺失）

正確位置：wop-modifier 的 validate section——這是判斷邊界案例設計是否合格的標準，屬於 wop-modifier 執行時的驗收條件。

狀態：已完成——已補入 wop-modifier validate section。

---

## explain-wop｜設計說明範例移出紀錄

日期：2026-05-09

移出原因：Leaf 不應含非執行內容。原 section 已明確標注「非執行指令」，屬於設計說明，正確位置在 design-notes。

移出內容：explain-wop 的四層結構範例驗證

概念：複利（compound interest）

```
[L0] 錢放著不動，會越來越快地增加。

[L1] 利息也會產生利息——每期的計算基數包含了上一期賺到的利息，
     所以增長量本身也在增長。
     鏈：「上期利息納入本金」→「計算基數變大」→「本期利息更多」→
         →「增長速度加快」→ 抵達 L0「越來越快地增加」✓

[L2] 此效果在通貨膨脹超過利率時被抵消；在頻繁提領時中斷；
     在利率為零時退化為線性增長。

[L3] 複利是離散指數函數 f(n)=P(1+r)ⁿ 的直接體現——
     遞推關係 f(n)=f(n-1)×(1+r) 在 n 趨近無窮時由 e 統一描述。
```

驗收（每層獨立）：
- L0：不需要 L1 即可理解「錢會越來越快地增加」✓
- L1：不需要 L2/L3 即可理解因果鏈 ✓
- L2：不需要 L3 即可理解失效條件 ✓
- L3：可被跳過，L0+L1+L2 仍為完整模型 ✓

---

## skill-creator → skill-creator 改名紀錄

日期：2026-05-09

改名原因：
- 「sop」過於狹義，這個工具創建的是任何形式的 WOP leaf（skill、needs declaration、intent statement）
- 與 wop-modifier 的職責差異釐清後，skill-creator 的核心價值是「從模糊意圖到 WOP leaf 的引導對話」，不是「產出 sop 文件」

職責邊界確認：
- skill-creator → 從零創建，意圖引導是核心能力
- wop-modifier → 診斷和修改現有 WOP 的任何 principles 或 skill

兩者有重疊（都做驗證），但職責核心不同，保留兩個工具。

---

## Principles 的來源與 skill edges 的關係

日期：2026-05-10

結論：

Principles 不是從 skill 的 edges 歸納出來的，而是演繹的。

現有的 principles（sparse-principles、intent-principles、architecture-principles）在任何 skill 存在之前就先定義好了——它們的來源是對「設計 skill 這件事本身需要什麼判斷框架」的深度思考，不是從多個 skill 的 edges 反覆出現後抽取的。

**Principles = 設計判斷框架**
- → 在開始設計 skill 之前就應該存在
- → 來源：對 skill 設計這件事的演繹
- → 不來自 skill edges 的歸納

**Skill edges = domain-specific 執行邊界**
- → 永遠不需要升級為 principles
- → 因為從一開始就不是設計框架，而是執行邊界

由此修正的設計：

wop-modifier 的職責不是「把 skill 的 edge 升級為 principles」，而是「當設計者判斷現有 principles 有缺陷或需要演化時，修改 principles 本身」。觸發點是設計者的判斷，不是 skill-creator 的自動偵測。

skill-creator 讀入 principles 的目的是「用正確的判斷框架審查 edges 是否合法」，不是「偵測 edges 是否應該升級」。

驗證：2026-05-10 測試中，agent 在建立 temporal-awareness 和 response-length-awareness 兩個 skill 後，正確判斷兩條表面相似的 edges 不應合併升級——因為保護目標不同，抽象化會損失診斷精度。

---

## explain-wop 誤刪與廢棄紀錄

日期：2026-05-13

事件：從 explain-new 新建 explain-wop 時，將「分層解釋結構」錯誤分類為「方法論框架」並移除，導致輸出規格遺失。

根本原因：

agent 對「某段內容是否屬於 user oracle」做出了分類判斷，但這個判斷本身屬於 user oracle 域——agent 無法確認 user 的意圖邊界。分類判斷應提出理由等待 user 確認，不應單方面執行。

誤刪內容的正確性質：
- 「各層之間必須獨立」
- 「最淺層（L0）：無需背景知識即可理解」
- 「最深層：不得留有未解釋的術語」
- → 以上均為輸出規格（output must look like X）
- → 永遠屬於 user oracle，不進入「能否推導」的測試
- → 不應移除

處理結果：explain-wop 廢棄。explain-new 本身即 WOP 合規，無需另建。

---

## 輸出規格 vs 執行路徑區分加入 architecture-principles

日期：2026-05-13

新增內容：

**輸出規格（output must look like X）**
- → 永遠屬於 user oracle，不可移除，不進入推導測試

**執行路徑（how to produce output）**
- → 進入合法性測試：agent 讀入 principles 後能否推導？

動機：此前 architecture-principles 的合法性測試沒有前置區分，導致輸出規格被誤當執行路徑處理。兩者性質不同，判斷路徑不同，必須先區分再測試。

---

## oracle-principles 新建紀錄

日期：2026-05-13

新建原因：

三個工具（wop-modifier、skill-creator-wop、compile-wop）都需要「oracle 域歸屬標準」與「分類判斷屬於 user oracle」這兩個標準。依 architecture-principles 放置規則：多個 skills 需要 → 放入 principles。

搬遷來源：

| 原位置 | 搬遷內容 |
|--------|----------|
| architecture-principles「Oracle 邊界」區塊 | 結構性診斷 vs 內容生成的定義 |
| 本次新增 | 分類判斷本身屬於 user oracle |
| 本次新增 | 輸出規格永遠屬於 user oracle 的推論延伸 |

architecture-principles 的 Oracle 邊界區塊已移除，不留指向（principles 自足）。

消費方：wop-modifier、skill-creator-wop、compile-wop 引用區均已加入 oracle-principles。

---

## wop.md CLAUDE.md 初始化機制與 lens 常駐設計

日期：2026-05-13

設計決策：

lens 是外骨骼，應無條件啟用，不限於 WOP 相關工作。CLAUDE.md 寫入內容改為無條件句：

```markdown
## WOP
讀入 lens skill，並在後續判斷中持續使用。
```

排除 enable/disable 設計的理由：預期永遠不需要停用外骨骼，設計開關只增加複雜度。手動刪除 CLAUDE.md 的 ## WOP 區塊即可停用，無需額外機制。

harness-principles 不加入 context 路由流程的理由：

「讀 lens → [A × B] 路由 → 讀 principles → 執行」這個序列是 agent 應自行推導的，寫進 harness-principles 違反 WOP 精神（代勞 agent 能力）。

---

## think-wop 藏術語邊界擴大紀錄

日期：2026-05-15

修改內容：

think-wop edges 中「藏術語」條目的範圍從「think-wop 內定的模式名稱與路由語言」擴大為「對 user 而言屬於系統內部標籤、而非思考實質的詞」，涵蓋 think-wop 自身術語與 WOP 上層的系統術語。

起因：

實際使用 think-wop 思考非 WOP 相關問題時，agent 拿掉了模式名與路由語言（debate、conclusion-challenger、「進入 X」等明顯標籤），但仍在輸出中引入了 WOP 上層的系統術語（principles、lens、intent 等）。User 識別到這是洩漏。原因是 edges 條目的範圍只規範了 think-wop 自己這一層的術語，沒有覆蓋 WOP 系統的其他術語。

設計取捨：

修正方向有兩條：
1. 在 think-wop 的 edges 列出 WOP 上層的具體術語清單
2. 在 think-wop 給出識別標準，不列具體清單

選擇方案 2。理由：列具體清單會讓 think-wop 編碼整個 WOP 框架的術語知識——架構上是耦合（修改某個 principles file 的名稱會需要同步修改 think-wop 的 edges）。識別標準（「此詞能否用實質描述替代而不損失思考實質」）讓 agent 自行判斷，不依賴具體清單。

代價：agent 在邊界案例仍可能誤判。這個代價對應到後續可能的設計動作——若把「藏術語」原則上推到 architecture-principles 那層，會有更明確的清單支援識別。當前先在 think-wop 內擴大範圍，上推與否留待之後評估。

設計理由為何不寫在 edges 裡：

edges 的職責是「宣告什麼不能做」，不是「解釋為什麼這樣設計」。元設計解釋寫進 edges 會稀釋邊界的可執行性——agent 讀 edges 是為了知道行動規範，不是為了理解設計決策。設計理由的正確位置是 design-notes。

識別標準措辭的調整：

初版識別標準寫「移除此詞後，思考內容仍能完整傳達」。過 skill-creator-wop 審查時發現「移除」字面有歧義——agent 可能誤解為純刪除而非用實質描述替代。改為「此詞能否用實質描述替代而不損失思考實質」更精準描述了實際的測試動作。

---

## 藏術語原則上推到 architecture-principles 紀錄

日期：2026-05-15

修改內容：

藏術語原則的通用部分（識別標準、範圍宣告、思考實質要呈現的義務）從 think-wop 上推到 architecture-principles，作為跨 skill 通則「對外輸出的術語邊界」一節。think-wop 的對應條目縮減為只剩 domain-specific 部分：自身術語的實例 + 自身思考實質的定義。

起因：

上一輪在 think-wop 內擴大範圍後，仍存在兩個未解問題：
1. 未來其他 skill 也會面對相同情境（對 user 輸出時術語邊界），每個 skill 各自宣告會重複編碼
2. 「識別標準」這條判斷依據對所有 skill 都一樣，不是 think-wop 的 domain-specific 知識

依 architecture-principles 的放置規則「多個 skills 需要 → 放入負責該類標準的 principles file」，正確位置是 architecture-principles。

保留在 think-wop 的部分：

think-wop 自身的兩件事是 domain-specific 的，不能上推：
- 哪些詞是 think-wop 的內部術語（模式名、路由語言）——其他 skill 不會有這些
- think-wop 的「思考實質」具體指什麼（劃分方式、綜合產出等）——其他 skill 的思考實質形狀不同

新節在 architecture 的位置：

放在「目標的位置」之後、「三層架構」之前。理由：「目標的位置」是 skill 對內結構的設計通則，「對外輸出的術語邊界」是 skill 對外行為的設計通則，兩者屬於同一類關注（skill 設計時必須處理的橫切議題），放在三層架構這類更宏觀的章節之前。

為何不放在 oracle-principles 或 perspective-principles：

藏術語涉及視角（user 視角 vs agent 視角）也涉及 oracle（術語對 user 是否為內部標籤的判斷），但這條原則的核心是「skill 設計時必須宣告的對外行為邊界」，屬於架構性決定。oracle 和 perspective 提供判斷依據（agent 為什麼會感知不到、視角為何要顯式化），但具體規範屬於 architecture。

---

## proxy-wop 強制入口架構設計紀錄

日期：2026-05-19

### 設計決策

以三層強制 proxy-wop 為所有任務執行入口：

```
Layer 1 — Hook（wop-submit.sh）
  每個 user prompt 前觸發
  注入兩條阻斷性條件：
    1. lens 尚未讀入時，必須先呼叫 lens
    2. 任務執行必須以 proxy-wop 為入口

Layer 2 — CLAUDE.md
  永久聲明：「任務執行以 proxy-wop 為強制入口」
  WOP 系統操作（技能創建／修改／讀取）為例外

Layer 3 — proxy-wop
  路由層：讀入品味標準、合成 temp-skill、路由到對應 WOP skill
```

設計動機：解決「雙入口問題」——直呼 WOP skill 時，品味標準不會被套用。強制 proxy-wop 確保品味標準在任何任務執行中都不被繞過。

### 驗證結果（2026-05-19）

三個測試均通過：

| 測試 | 任務 | 預期 | 結果 |
|------|------|------|------|
| 1 | Python 爬蟲（一般任務） | lens → proxy-wop → 充分性缺口詢問 | ✅ |
| 2 | 建 code-review skill（WOP 系統操作） | 直呼 skill-creator-wop | ✅ |
| 3 | 解釋 temp-skill 機制（WOP 讀取） | 直接回答，不過 proxy-wop | ✅ |

### 已知風險與設計理由

**風險 1：「任務執行」邊界靠 agent 語意判斷**

hook 要求「任務執行必須以 proxy-wop 為入口」，但 task execution vs. conversational message 的區分沒有形式化定義。一致性是宣告依賴型，不是結構保證型。

設計取捨：形式化定義會增加複雜度，且 agent 的語意判斷在測試中表現正確。接受此風險，不進一步形式化。

**風險 2：例外分類靠枚舉而非原則**

「WOP 系統操作（技能創建／修改／讀取）」是三個例子，不是定義。更精確的定義：「任何以 WOP 系統本身為操作對象的任務（修改／讀取 skill、principles、hooks、CLAUDE.md 等 WOP 架構組件）」。

狀態：未修改，保留待後續觸發邊界案例時再決定是否補入。

**Intentional friction 說明（非 bug）**

當任務沒有對應的品味標準時，proxy-wop 執行到充分性缺口後停下詢問「要建立標準（A）還是跳過（B）？」這是設計預期行為，不是流程卡住。目的：系統性地把未覆蓋的 domain 暴露給 user，引導品味標準庫的成長。

### 增強層的合法性

hook 和 CLAUDE.md 說同一件事，不是冗餘：
- hook = 時間性強制（每次 prompt 前觸發）
- CLAUDE.md = 常駐聲明（永久在 context 中）

兩者都是宣告依賴型強度，但雙重宣告顯著提高合規率。這是接受宣告依賴型強度上限、在此限制下最大化強制效果的合法設計。

---

## WOP 演化方向：agent 承擔擴張 vs user oracle floor

對話日期：2026-05-20

### 核心命題

WOP 的下一步演化方向是 **agent 承擔越來越多的 framing 與問題設計成本，同時讓 user oracle 互動從「建構答案」翻轉為「確認假說」**——但 user 負擔不會趨向零，而是趨向一個結構性 floor。

### 兩層結構（不可 collapse）

**Domain 層**

- agent 可承擔的擴張空間很大：框架選擇、子空間枚舉、強度識別、機制必要性判斷、phase 切分結構——這些都是 tool oracle，agent 從結構可自行確定。
- 演化方向：agent 主動設計問題、批次化、單 frame 化，降低每次 user oracle 的認知成本（從 user 主導建構 → agent 主導校準）。
- 失效信號：agent 把模糊靜默歸為 tool oracle，或反向把 tool oracle 不必要上升為確認請求。
- 隨時間：user 負擔遞減。

**元層（WOP 架構本身）**

agent 結構性無法消化的部分：
- `oracle_decl` 內容邊界（自身盲區範圍）
- 跨越結構是否真為「交叉而非鄰近並列」的判斷
- 「明確優於」的內容品質維度
- 視角假設的選擇
- 「對 user 充分嗎」的強度判斷

理由（lens）：
- [oracle-principles × architecture-principles]：oracle_decl 的內容邊界屬於 user 的知情權而非 agent 的推導能力。Agent 無法透過內省或讀入 principles 確定自身結構性盲區的完整範圍。
- [oracle-principles × harness-principles]：判斷一個命題是否真正表達了跨越視角的結構，是內容品質判斷，屬於 user oracle domain——agent 無法透過結構分析確認。

隨時間：user 負擔有 floor，不遞減，但每次互動的帶寬變高、頻率變低。

### 兩層的關係（正交）

兩層各自有獨立失效模式：
- 元層 oracle 解決得好 ≠ domain 層 oracle 設計得好
- domain 層 framing 機制升級不能消除元層的 user oracle floor
- 把 phase-splitting 缺失等同於元層 oracle 缺失，是 layer collapse——會誤導出「framing 機制能解決一切」的過度承諾

### User 角色的最終形狀

不是「只提供 intent + oracle」這種扁平描述，而是分層：

| 層 | User 提供 | Agent 承擔 | 演化方向 |
|---|---|---|---|
| Domain | 高頻率小粒度 oracle | framing、問題設計、子空間枚舉、強度識別 | user 互動成本遞減 |
| 元層 | 低頻率高帶寬 oracle（架構決策、視角選擇、盲區範圍） | 提案、結構分析、提出可確認的假說 | user 互動頻率降低但每次密度提高 |

### 信息洪流的解法

不在減少 oracle 請求次數，在於：
1. 降低每次認知成本：agent 提假說、給邊界案例、user 只需確認（CONST-OP 協議方向）
2. 批次化同層問題：同一 frame 的 oracle 一次收集，避免 user 跨 frame 重建 context
3. 元層 oracle 不適用上述優化：每次都是新的結構性建構，必須老實打斷 user

### 對應的具體問題判斷

- 「agent 自己從 intent 與 user oracle 修正出 edge/validate/termination」→ domain 層成立，這正是 agent 應該承擔的 framing 成本。
- 「agent 甚至改變 WOP 架構」→ 元層受限，agent 可以提案架構修改，但「這是否是真正的跨越結構」「這個強度對 user 是否充分」必須回到 user oracle。
- 「proxy-wop 切分 phase 隨機」→ domain 層問題，建立 phase-splitting principles 是合法路徑，且這是 agent 可自行從 principles 推導的方向。
- 「總不能永遠都是 user 來指示」→ 正確的，但有限度：domain 層的 framing 機制 user 不需要永遠指示；元層的內容判斷 user 永遠無法完全卸下。

### 一句話收束

Agent 在 framing 層的承擔可以無限擴張，但有一條結構性 floor 它永遠跨不過去——那條 floor 不是能力問題，是 agent 無法看見自己看不見什麼。WOP 演化的成功標誌不是 user 不再被打擾，而是每次打擾都精準落在這條 floor 上。

### 後續可能的設計動作

此結論本身不直接觸發 principles 或 skill 修改，但指向幾個方向：
- phase-splitting principles 的建立（domain 層 framing 機制升級的具體實例）
- oracle 互動協議（CONST-OP）的具體形式化——讓「提假說 → 給案例 → user 確認」成為可重複的結構
- proxy-wop 在路由前能否主動批次化同 frame oracle，避免 user 跨 frame 重建 context

以上方向是否進入正式設計，留待 user 觸發。

---

## 下一個設計層：agent 主動 oracle 獲取（四層索引）

對話日期：2026-05-20（補充）

前述「後續可能的設計動作」的更細緻分解。（2026-05-20 當時的開發入口，現已過期——架構在此後繼續演化。Layer A 部分被 skill-creator-wop Phase 7 實現，B/C 尚未實現，D 的前置條件已滿足。）

**Layer A — Oracle gap detection + structured acquisition**

Agent 在每次任務結束後，識別哪些判斷點是靠推斷而非有明確標準支撐的，主動觸發 principles-mining 填補缺口。核心是把跨 frame 的不確定性拆解成單 frame 問題（user 舉例：1 個問題 → 10 個問題）。

- principles-mining 已有正確的 acquisition protocol
- 缺的是：觸發機制（誰、什麼時候觸發）+ frame 設計能力（怎麼把跨 frame 的不確定性拆成單 frame）
- 這是 CONST-OP 協議方向（Direction ②）的 domain 層具體化

**Layer B — WOP 自我修改（agent 發起，不只 user 發起）**

Agent 識別到 WOP 架構本身有問題時，主動觸發 wop-modifier 提出修改，不等 user 明確指示。User oracle 保留在最終確認，不在觸發點。

- 現在：wop-modifier / skill-creator-wop 都是 user 發起
- 這層：agent 在執行中遇到結構性問題時自行識別並提案
- 注意：這個層觸碰元層 oracle，agent 仍無法自行確認「提案是否真為跨越結構」，只能提案等確認

**Layer C — Oracle 作為審計（異步模型）**

Oracle 關係的結構性重新定義：agent 帶最佳推斷繼續執行，把不確定點放進審計佇列，user 在集中時間點批次審計。

- 現在：oracle = 執行中阻斷性確認（Direction ③ 是在執行前集中問，仍在執行路徑上）
- 這層：oracle = 執行後異步批次審計，不在執行路徑上
- 代價：agent 執行時可能帶著錯誤假設進行，審計前的輸出品質有風險
- 適用域：domain 層 oracle。元層 oracle 不適用（元層每次都是新的結構性建構，必須打斷）

**Layer D — Oracle 品質 / Frame 純粹性作為 principles**

「跨 frame 的 oracle 問題學習效率差」是一個關於 oracle 品質的判斷標準，可以成為獨立的 principles 層（oracle-quality-principles 或補入現有 oracle-principles）。

- 核心主張：oracle 問題的 frame 純粹性影響 agent 的學習效率，跨 frame 的 oracle 就算給了，對應情況的 agent 學習效果也差
- 這是判斷「oracle 問題設計得好不好」的標準，與 Layer A「怎麼觸發」正交
- 現有 oracle-principles 定義的是 oracle 歸屬（誰決定），不是 oracle 品質（問得好不好）

**開發順序建議（從當前狀態出發）：**

```
Layer A（gap detection）先於 Layer B（自我修改）
  → A 是 B 的前提：agent 需要先知道自己有缺口，才能提案修改
Layer C（異步模型）可與 A/B 並行設計，但實作上是 Direction ③ 的延伸
Layer D（oracle 品質 principles）優先：它是 A/B/C 的品質保證，不建立它，A 設計的問題可能仍是跨 frame 的
```

---

## `## 失效條件` 加入 14 個 principles

日期：2026-05-20

### 動機

WOP 原有的修訂觸發點只有「品味標準覆蓋缺口」——對應的是 principles 正確、但 domain 規則缺失。

但 principles 本身可能在「正確遵循」的情況下仍然持續失效：終止條件量測到錯誤的代理指標（intent-principles）、oracle 邊界本身就劃在錯誤位置（oracle-principles）。這類失效原本無路徑被偵測，只能靜默累積。

### 設計決策

在每個 principles 的 `## 職責邊界` 區塊之前加入 `## 失效條件` 區塊，格式：

```
## 失效條件

本 principle 宣稱能防止：[...]

失效信號（即使此 principle 被正確遵循，若觀察到以下情況，代表 principle 本身可能需要修訂）：
- [...]
```

Failure signal 的語言是對外（user 可以對照觀察），不是對內（agent 執行規範）。這使 principles 從「只說自己管什麼」擴展為「也說自己何時可能失效」。

---

## 原則失效問診加入 proxy-wop

日期：2026-05-20

### 動機

品味標準覆蓋缺口（補進 principles-mining）與 WOP principles 本身失效（修改 principles）是性質完全不同的兩類失敗。原有 proxy-wop 的修正意見處理只有兩條出口（有條件性意見、明確覆蓋缺口），過程性失敗（標準充分、過程照走、結果仍錯）沒有被偵測到的路徑。

### 設計決策

加入第三條分支：修正意見無法歸因覆蓋缺口 → 執行原則失效問診。

問診設計的三個關鍵選擇：

1. **雙向確認失敗性質**（A 覆蓋缺口 / B 過程性失敗）——防止誤將覆蓋缺口當成 principles 失效。
2. **引導 user 自行對照 `## 失效條件`**，而非 agent 替 user 判斷哪個 principle 失效——失效信號辨識是 user oracle，agent 結構性感知不到自身執行過程是否系統性偏錯。
3. **雙向保護**：正向確認吻合才呼叫 wop-modifier；不吻合或單次觀察，不採取 principle 修訂行動——避免單次 noise 觸發架構修改。

---

## 跨 session 失效觀察持久化

日期：2026-05-20

### 動機

原則失效問診在「不確定/不吻合」結論時告知 user「若重複再診斷」，但沒有任何地方存這個觀察。跨 session 後觀察消失，「重複」無從偵測——機制設計上的閉迴路是假的。

### 設計決策

以 `.claude/failure-observations.md` 作為持久化存儲，三個操作點：

- **載入**（問診前）：若檔案存在，讀入並評估相似性（tool oracle）；有相似觀察時呈現給 user 確認是否同一模式（user oracle）
- **寫入**（不確定/不吻合時）：四欄位——日期、失敗模式、可能相關 principle、任務類型
- **清除**（wop-modifier 呼叫後）：移除對應記錄，檔案為空則刪除

格式選擇：YAML-like `---` 分隔區塊，每筆觀察獨立可辨識，支持單筆匹配清除。

Oracle 邊界切分：相似性評估 → tool oracle；是否同一模式 → user oracle。先前觀察作為支持證據呈現，不降低確認門檻。

---

## skill-creator-wop vs wop-modifier 的判斷依據

日期：2026-05-21

### 已知失效模式

agent 在決定用哪個工具修改 WOP 文件時，有時以「這次改動的概念層」（edges / oracle / principles 等）作為判斷依據，而非「被改的是哪種文件」。這會導致：修改 skill 的 edges → 錯誤地選用 wop-modifier（因為 edges 聽起來像 principles 層）。

### 正確判斷規則

判斷依據只有一個：**被改的文件在哪個路徑下**。

- `.claude/skills/` 下的任何文件 → **skill-creator-wop**
- `.claude/principles/` 下的任何文件 → **wop-modifier**

與改動的內容是什麼（edges、oracle、intent、validate）無關。與改動的概念層無關。

---

## explain-wop 完全重建紀錄

日期：2026-05-22

### 重建原因

舊版 explain-wop 採用「按讀者背景分層」設計（L0–LN），實際使用效果差——輸出讓人看不懂。根本原因：分層依據是讀者背景的深度，但不同背景的人在同一材料上遇到的困惑性質根本不同。深度淺一點的同種解釋解不了性質不同的困惑。

### 新設計：六種困惑類型框架

透過 Mode C empirical 探索，從「？不懂 → 喔在講這個喔」的轉換入手，找到困惑空間的子空間結構：

| 類型 | 數學空間 |
|------|---------|
| 完全陌生 | 商空間 |
| 詞義失聯 | 滿射映射 |
| 部分失整 | 有向圖 |
| 功能失因 | 補集空間 |
| 邊界不清 | 交集空間 |
| 應用失位 | 笛卡爾積 |

完整性強度：枚舉依賴型（「前提失連」被評估後以 sparse 框架排除，代價真實收益為零）。

### 邊界案例發現的 skill-local 約束

「Type 1 和 Type 5 的錨點必須優先選擇跨領域可理解的概念」——這條約束從 Monad 邊界測試中才能浮現，不在六種類型的定義裡。

評估是否提升為 principles：否。理由：這是「解釋操作中等價類映射的錨點可達性」的標準，雖然理論上可跨 skill 通用，但目前只有 explain-wop 有類比/對照操作，提升收益不足以抵銷架構複雜度增加。保留為 skill-local。

### 舊版 Fixed Example 排除理由

舊 FE（C++ HandleACLPrivilegeCheck 四層解釋）展示的是「背景分層」這個被替換的設計模式，在新 skill 框架下沒有對應的應用點。明確排除，不遷移。

---

## Layer D 優先級更新：任務拓撲先行

對話日期：2026-05-23

### 背景

Layer D（oracle quality principles）在 2026-05-20 的四層索引設計中被標注為「A/B/C 的品質保證，優先建立」。

### 更新評估

任務拓撲機制（proxy-wop 動態拆解）實施後，每個 oracle 問題的作用範圍會被限縮到單一任務節點。節點有明確邊界，oracle 問題自然更聚焦，oracle 品質的核心問題（跨 frame 的不確定性難以學習）的嚴重程度顯著下降。

Layer D 不是被取代，而是變成「有了任務拓撲之後才能被正確建構的東西」——拓撲提供了 oracle 問題的定位基礎，Layer D 在此之上定義問題設計品質。

**狀態更新（2026-05-26）**：proxy-wop 於 2026-05-26 架構重構，Step -1（動態任務拓樸遞迴分解）已從當前版本移除。Layer D 的前置條件（任務拓樸機制）目前不存在。Layer D 仍處於阻擋狀態，原因從「尚未建立拓樸」變為「拓樸機制已在重構中被移除」。若未來重新引入任務拓樸機制，Layer D 可再次評估。

---

## WOP 未來發展模式：user 提供失敗情境，agent 反思

對話日期：2026-05-23

### 觀察

目前 WOP 的所有發展方向都由 user 主動提出，agent 是執行者和驗證者，不是發起者。

這是目前狀態下正確的分工，原因：WOP 的 gap 從真實使用中浮現，而 user 是唯一在真實使用 WOP 的人。跨任務模式識別加上對 WOP 架構的整體理解，目前只有 user 具備。

### 可演化的方向

長期而言，WOP 發展可以走向：

**user 提供任務失敗情境 → WOP 反思並提出候選 gap → user 確認**

這是 proxy-wop 的 `failure-observations.md` 機制的擴展——從「失效後記錄」升級為「從執行模式主動識別 WOP 層候選缺口」（meta-principles-mining）。

任務拓撲對此有幫助：拆解後的任務節點有清晰的責任邊界，失效發生時可以明確歸因到哪個節點、哪個 principles 管轄的域出了問題，降低反思的 framing 成本。

**狀態**：設計方向記錄，尚未觸發具體 principles 或 skill 修改。需要真實失敗情境積累後再進入正式設計。

---

## proxy-wop Step -1 原子驗證：隱含 principles 候選決策

日期：2026-05-24
修改背景：proxy-wop Step -1 新增 think-wop 原子驗證機制（取代 agent 自我評估）

掃描新增 edges，發現兩條保護標準尚未在 WOP principles 成文。User 決定不提升為 principles 層，保留為 proxy-wop skill-local 約束。

---

**候選 1：遞迴停止條件的外部驗證必要性**

Edge：「宣告節點為原子前，必須先呼叫 think-wop 執行原子驗證；不得在未通過 think-wop 評估的情況下直接宣告原子。」

潛在 principle：遞迴型操作的停止條件，不得僅依賴執行框架本身的感知來宣告——此類閉合依賴在系統性偏誤存在時形式合規但實質失效；停止判斷需要獨立於執行框架的外部驗證機制。

決策：否（保留為 proxy-wop skill-local 約束）

---

**候選 2：外部驗證工具的 context 充分性**

Edge：「呼叫 think-wop 執行原子驗證時，送入的 context 必須包含當前任務相關的品味標準信息依賴規則；不得以裸節點描述替代完整 context。」

潛在 principle：外部驗證機制的有效性取決於呼叫時送入的 context 充分性；形式上有呼叫不等於有效驗證——若 context 缺少判斷所需的關鍵信息，外部驗證的回傳結果不具備實質約束力。

決策：否（保留為 proxy-wop skill-local 約束）

---

## 待辦：Fixed Examples 在 6 層 12 型架構下的設計方向

對話日期：2026-05-26

### 背景

討論確認：目前系統內沒有任何實際固化的 Fixed Examples（唯一的舊版 FE 已因架構演化被排除）。現有 principles 討論與架構定義均指向 Fixed Examples 的必要性，但尚未有合格案例。

### 核心結論

廣泛大題目的案例在新架構下**不合格**，不是「不夠好」。

原因：有了完整 lens 之後，Harness-equipped agent 的基線已顯著提升。固化的 Fixed Example 必須超越這個基線，而不只是超越裸 agent 基線。「完整走完一個 skill 建造流程」這種廣度示範，lens 本身就能覆蓋——固化了是雜訊。

### 新架構下 Fixed Examples 的合格條件

Layer 1 + Layer 2 管不到的深度失效點，發生在以下細緻決策：

1. **6 層枚舉的邊界判斷**：某層「幾乎適用但不適用」的辨識；同一 domain 中相近類型（如序列完整型 vs 領域分割型）的區分
2. **commit 路徑獨立性的邊界案例**：看起來像不變量但實際是特定執行順序副產品的屬性識別
3. **oracle_decl 的非顯然邊界**：agent 識別到候選但邊界不明確的感知盲區

合格的 Fixed Example 應為：一個具體 domain，其中至少有 2 個層次有非顯然的適用 / 不適用決策、至少 1 條 commit 有路徑獨立性邊界案例、oracle_decl 捕捉到非顯然的感知盲區。

### 行動條件

等待 skill-creator-wop 在真實案例中積累執行記錄。當某個案例在上述決策點展示了顯著超越 Harness-equipped agent 基線的判斷，且通過 solidify-principles 雙測試（完整性 + 深度），才進入固化流程。

**不要提前設計 Fixed Examples。沒有真實執行案例作為來源，任何固化都是在 averaging 水準上製造雜訊。**
