# design-notes 歷史紀錄

遷移記錄、廢棄記錄、已過期設計方向的存檔。
完整結論在 SKILL.md。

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

注：此範例展示已廢棄的「按背景分層」設計（L0–LN），不適用於 explain-wop 現行的六困惑類型框架。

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

## proxy-wop 強制入口架構設計：驗證結果

日期：2026-05-19

三個測試均通過：

| 測試 | 任務 | 預期 | 結果 |
|------|------|------|------|
| 1 | Python 爬蟲（一般任務） | lens → proxy-wop → 充分性缺口詢問 | ✅ |
| 2 | 建 code-review skill（WOP 系統操作） | 直呼 skill-creator-wop | ✅ |
| 3 | 解釋 temp-skill 機制（WOP 讀取） | 直接回答，不過 proxy-wop | ✅ |

---

## 下一個設計層：agent 主動 oracle 獲取（四層索引）

對話日期：2026-05-20（補充）

**狀態：已過期。** 2026-05-20 當時的開發入口，架構在此後繼續演化。Layer A 部分被 skill-creator-wop Phase 7 實現，B/C 尚未實現，D 的前置條件因 proxy-wop 2026-05-26 重構後已不存在（見 Layer D 優先級更新）。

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

---

## Layer D 優先級更新：任務拓撲先行

對話日期：2026-05-23 / 狀態更新：2026-05-26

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
