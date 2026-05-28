---
name: design-notes
description: >
  WOP 設計決策與推導過程的紀錄。給人看，不給 agent 執行。
  包含移除內容的背景說明、架構演化紀錄、測試結果。

---

# design-notes

設計決策與推導過程的紀錄。這份文件給人看，不給 agent 執行。
對應的正式文件在各 skill / principles 檔案裡。

完整歷史紀錄（遷移記錄、廢棄記錄、已過期設計方向）在 history.md。

---

## 個人使用 Roadmap：工作整合 × WOP 演化

對話日期：2026-05-26

### 兩條平行軌道，互相餵養

**軌道一：工作整合（主線）**

```
現在
│
├─ 第一步：taste mining（工作 domain）
│    帶 1-2 個真實 case 做 taste mining session
│    目標：讓 proxy-wop 的查表步驟在工作 domain 有東西可查
│    具體：「一個好的反推需求」長什麼樣、判斷 case 的邊界在哪
│
├─ 第二步：開始用 WOP 跑真實工作
│    遇到步驟 A+B（讀 issue + 反推需求）→ temp skill 路徑處理
│    遇到步驟 C（翻譯 macOS 需求）→ 同上，或 taste standards 直接覆蓋
│    每次跑完 → 若效果好 → 升格提示出現 → 決定要不要固化
│
└─ 持續：taste 和 skills 一起長大
     taste standards 從每次缺口中累積
     skills 從反覆升格中固化
     不需要預先設計任何 skill
```

**軌道二：WOP 自主性演化（長期背景軌道）**

```
現在（Layer A 部分實現）
│  → taste mining 靠你手動發起
│  → WOP 修改靠你主動發現問題再呼叫 wop-modifier
│  → oracle 是執行中阻斷確認（打斷工作流）
│
├─ Layer A 完整建成後
│    → agent 自動偵測「靠推斷而非標準的判斷節點」
│    → 主動提示你做 taste mining，不需要你記得
│    → taste 累積從主動變被動
│
├─ Layer B 建成後（前置條件：Layer A）
│    → agent 遇到 WOP 架構問題自己提修改提案
│    → 你只需要確認/否決，不需要主動發現問題
│
├─ Layer C 建成後（可與 A/B 並行設計）
│    → oracle 從「執行中阻斷」改為「執行後批次審計」
│    → 適用範圍：domain 層 oracle
│    → 例外：元層 oracle（架構決策、視角選擇）仍須即時打斷
│    → 工作中被打斷的頻率大幅降低
│
└─ Layer D（阻擋中，前置條件：任務拓撲機制重新引入）
     → 核心主張：oracle 問題的 frame 純粹性影響 agent 學習效率
       跨 frame 的 oracle 即使給了答案，agent 在類似情境的學習效果也差
     → 現有 oracle-principles 只定義「誰決定」（歸屬），
       不定義「問得好不好」（品質）
     → Layer D 要把 oracle 問題品質本身升格為 principles 層
     → 阻擋原因：前置條件是任務拓撲機制（proxy-wop Step -1 的
       動態遞迴分解），該機制在 2026-05-26 重構時已移除，
       拓撲提供 oracle 問題的定位基礎，Layer D 在此之上
       才能定義「frame 純粹性」的判斷標準
     → 解鎖條件：任務拓撲機制若未來重新引入，Layer D 重新評估
```

### 兩條軌道的連接點

```
taste-standards
  ← 軌道一手動建（現在）
  ← Layer A 建成後自動維護
  → 是 Layer C 異步審計能存在的前提
    （有標準才有可以批次審計的判斷基準）

任務拓撲機制
  → 是 Layer D 的前置條件
  → 移除時間：2026-05-26（proxy-wop 重構）
```

**最近的一步只有一個：帶一個真實工作 case 做第一次 taste mining session。剩下的設計上已經會自己長出來。**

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

## WOP 定義演化：從「邊界管理」到「架構 fitting」

對話日期：2026-05-26

### 新定義

WOP 是「對任務做架構 fitting」——在執行前先找到任務的正確結構形式，再在該結構內操作。Commit types 是結構的詞彙表，principles 是驗證任何結構選擇的標準。

### 為什麼舊定義不穩定

舊定義「只管邊界、中間交給 agent」有一個未解釋的剩餘：中間那段發生的事是 WOP 框架說不清楚的。每次試圖描述中間，就會推翻邊界定義——這是連續翻新的根本原因。

### 為什麼新定義穩定

「架構 fitting」沒有未解釋的剩餘。任務的全段都在描述範圍內：
- 結構是什麼 → commit types
- agent 感知不到什麼 → oracle decl
- 執行序列約束 → edges
- 什麼狀態算失敗 → 原則約束型

沒有說不清楚的中間地帶，所以沒有被下一個發現推翻的開口。

### Ti 認知框架下的解讀

WOP 的 meta 設計是 Ti：先建立能讓任務可操作的結構框架，框架建對才執行。Commit types 是 Ti 建立的結構詞彙表；principles 是生成任何結構選擇的底層標準。

6 層層次枚舉是 Ti 認識論要求（結構不對不能繼續），不是策略選擇。

對比 Te 主導的設計：Te 會問「哪個已知框架產生最好結果」，而不是「這個任務的正確結構是什麼」。WOP 的 meta 層是 Ti，使用層（proxy-wop 路由 skill）更像 Te。

### 未來可能還會變動的部分（不影響框架穩定性）

- Commit type 詞彙擴展：遇到確實不屬於現有 7 種類型的任務時，詞彙擴展。這是「新增工具」，不是翻新框架。
- Principles 精煉：如果發現某幾條可以從更底層推導，數量縮減。但這是精煉，不是重構。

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

## 輸出規格 vs 執行路徑區分加入 architecture-principles

日期：2026-05-13

**輸出規格（output must look like X）**
- → 永遠屬於 user oracle，不可移除，不進入推導測試

**執行路徑（how to produce output）**
- → 進入合法性測試：agent 讀入 principles 後能否推導？

動機：此前 architecture-principles 的合法性測試沒有前置區分，導致輸出規格被誤當執行路徑處理。兩者性質不同，判斷路徑不同，必須先區分再測試。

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

### 驗證結果（2026-05-19）

三個測試均通過：

| 測試 | 任務 | 預期 | 結果 |
|------|------|------|------|
| 1 | Python 爬蟲（一般任務） | lens → proxy-wop → 充分性缺口詢問 | ✅ |
| 2 | 建 code-review skill（WOP 系統操作） | 直呼 skill-creator-wop | ✅ |
| 3 | 解釋 temp-skill 機制（WOP 讀取） | 直接回答，不過 proxy-wop | ✅ |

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

### 正確判斷規則

判斷依據只有一個：**被改的文件在哪個路徑下**。

- `.claude/skills/` 下的任何文件 → **skill-creator-wop**
- `.claude/principles/` 下的任何文件 → **wop-modifier**

與改動的內容是什麼（edges、oracle、intent、validate）無關。與改動的概念層無關。

已知失效模式：agent 有時以「這次改動的概念層」（edges / oracle / principles 等）作為判斷依據，而非「被改的是哪種文件」。這會導致：修改 skill 的 edges → 錯誤地選用 wop-modifier（因為 edges 聽起來像 principles 層）。

---

## explain-wop 完全重建紀錄

日期：2026-05-22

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

舊版設計（按讀者背景分層 L0–LN）已廢棄。根本原因：分層依據是讀者背景的深度，但不同背景的人在同一材料上遇到的困惑性質根本不同，深度淺一點的同種解釋解不了性質不同的困惑。

### 邊界案例發現的 skill-local 約束

「Type 1 和 Type 5 的錨點必須優先選擇跨領域可理解的概念」——這條約束從 Monad 邊界測試中才能浮現，不在六種類型的定義裡。

評估是否提升為 principles：否。理由：這是「解釋操作中等價類映射的錨點可達性」的標準，雖然理論上可跨 skill 通用，但目前只有 explain-wop 有類比/對照操作，提升收益不足以抵銷架構複雜度增加。保留為 skill-local。

---

## Fixed Examples 在 6 層 12 型架構下的設計方向

對話日期：2026-05-26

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
