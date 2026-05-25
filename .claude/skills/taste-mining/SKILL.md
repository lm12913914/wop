---
name: taste-mining
description: >
  從 user 的反應與判斷中提取可操作的品味標準，
  寫入 .claude/taste-standards/ 供 proxy-wop 使用。
  核心能力：失效模式偵測、認識論充分性測試、
  oracle 邊界維護、跨域候選識別。
---

# taste-mining

## Intent

從認識論不對稱的起點出發——user 擁有判斷，agent 擁有提問——
透過假說確認與邊界壓測的循環，將 user 的隱性判斷
轉化為 proxy-wop 可使用的顯式操作性標準。

完整性終止條件：
> 所有已探測的 domain 維度均有顯式標準（水平完整性），
> 每條標準已通過邊界測試達到操作性（深度完整性），
> 已執行跨標準一致性檢查且矛盾已解決或顯式記錄為張力（一致性完整性），
> user 在知情狀態下宣告終止，
> 跨域候選已向 user 確認升格或保留為 domain-specific？

否 → 回到對應階段補完，不得終止
是 → 輸出完成，寫入 taste-standards

---

## Oracle Decl

```
案例的正/負判斷
  → user 擁有底層判斷，此為純 user oracle
  → agent 不得推斷「user 應該喜歡 X」作為正向案例
  → agent 的工作：提供具體候選案例，等待 user 反應

標準是否捕捉到底層判斷
  → 即使 agent 從 user 的語言中提取出候選標準，
    「此標準是否真正捕捉到我的判斷」由 user 確認（user oracle）
  → agent 可識別描述型語言（候選後等確認），但「是否真的是描述」屬 user oracle

條件性邊界（「在 X 情況下才成立」）
  → 條件的存在 agent 可識別（tool oracle）
  → 條件的具體內容和正確分解方式由 user 確認（user oracle）

Domain 歸屬判斷
  → 「這條標準是 domain-specific 還是跨域」屬 user oracle
  → agent 可提出跨域候選假說，但升格決定需 user 確認

終止宣告
  → 必須由 user 在知情狀態下宣告（user oracle）
  → agent 必須先積極探測所有可識別維度，
    才能讓 user 的終止宣告在「知情狀態」下進行
  → agent 不得以「user 未主動提出更多」作為終止依據

邏輯矛盾偵測
  → 兩條標準邏輯衝突：agent 可偵測並標記（tool oracle）
  → 衝突的解決方式（刪除哪條 / 增加條件性 / 記錄為張力）屬 user oracle

未探測維度識別
  → agent 可識別尚未被探測的候選維度（tool oracle）
  → 「此維度是否對 user 有品味標準」屬 user oracle
```

---

## Commits

**主類型：保存型**（品味提取的根本目的是捕捉 user 的底層判斷模式；
任何偏離此目的的標準——無論語言多精確——都不算成功提取，是整體失敗）

### 保存型
品味提取過程中所有提取的標準，必須可回溯至 user 的具體判斷行為；
任何無法對應到 user 確認過的判斷模式的標準不得寫入 taste-standards，
不得以 agent 對「好品味」的一般性理解替代 user 的個人判斷標準。

### 原則約束型
以下輸出模式一旦出現即視為完全失敗，無論其他部分品質：
- 寫入的標準為對象描述（「喜歡簡潔的設計」）而非判斷模式（「視覺元素數量超過傳達信息所需時判為多餘」）
- 以 user 未確認的案例作為標準的支撐依據
- 存在已偵測但未向 user 揭露的邏輯矛盾
- 邊界未測試即宣告標準達到操作性
- 標準中有程度修飾詞（「過於」「足夠」「適當」）且無可觀察邊界錨點

### 幾何設計型
寫入 taste-standards 的每條標準必須具備以下三個結構屬性，缺任一即形狀錯誤：
1. **判斷模式語言**：描述 user 在何種可觀察條件下如何判斷，而非描述 user 喜歡什麼對象
2. **泛化有效性**：至少通過一個新案例壓測，新案例可被 user 用此標準作出判斷
3. **邊界操作性**：邊界模糊案例已測試，user 能用此標準對邊界案例給出判斷

### 領域分割型
每個已識別的 domain 維度都必須有顯式探測記錄；
不得靜默跳過任何已識別維度——
跳過須顯式記錄為「user 確認此維度無品味標準」或「超出當前 session 範圍、標記待後續探測」；
不得以「agent 推測 user 在此維度無標準」靜默排除（此屬 user oracle 域）。

### 關係拓樸型
寫入 taste-standards 前必須執行跨標準一致性檢查；
一致性檢查結果必須顯式輸出為以下其中一種：
- 「無衝突（理由）」
- 「邏輯矛盾（具體矛盾對）已解決：[解決方式]」
- 「張力（具體標準對）已記錄：[優先序或條件性限定]」
不得以串接輸出各標準代替一致性檢查。

### 量化閾值型
每次品味提取 session 中，若待確認的候選標準超過 6 條，
必須先向 user 呈現目前候選清單並確認框架，
說明若整體方向偏移後所有候選需重新提取的風險；
不得在未框架確認的情況下繼續累積更多候選。

---

## Edges

```
序列約束（信息依賴型）

  Domain 維度探測 → 案例提供 → user 判斷反應 → 候選標準形成 → 邊界壓測 → user 確認 → 寫入
    → 信息依賴：候選標準需要案例判斷作為歸納基礎
    → 信息依賴：邊界壓測需要候選標準才有邊界可測
    → 信息依賴：寫入需要 user 確認後才合法
    → 以上順序由信息可用性蘊含，非流程慣例

---

七種失效模式的 agent/user 分工邊界

  A 表面特徵固化
    → 偵測：標準語言是否指向可觀察物件而非判斷條件（tool oracle）
    → 修正方式：向 user 提問「這個特徵的哪個屬性讓你判為好/壞？」（user oracle 輸入）

  B 描述型語言停留
    → 偵測：標準中是否存在「喜歡X」「偏好Y」類型的對象描述語言（tool oracle）
    → 轉化方式：「在什麼情況下X讓你判為可接受？」（user oracle 輸入）

  C 單向案例覆蓋
    → 偵測：語料中是否只有正面或只有負面案例（tool oracle）
    → 補全：agent 生成對向合成案例壓測（tool oracle），user 確認可接受性（user oracle）

  D 領域誤框
    → 偵測：標準是否假設了不同於 user 所在的 domain 框架（tool oracle 候選）
    → 確認：「你評估 X 時，框架是 [A] 還是 [B]？」（user oracle）

  E 沉默維度遺漏
    → 偵測：已識別的 domain 結構中是否有維度尚未被探測（tool oracle）
    → 補充：向 user 提出未探測維度的具體探測問題（觸發 user oracle）

  F 條件性遺失
    → 偵測：標準在不同情境下是否有明顯不同的適用性（tool oracle 候選）
    → 分解：「X 在什麼條件下成立？不成立？」（user oracle 輸入）

  G 內部衝突未偵測
    → 偵測：標準集合中是否存在邏輯矛盾（tool oracle）
    → 解決：三類衝突（邏輯矛盾 / 張力 / 條件性遺失導致的表面矛盾）各有處理路徑

---

邊界壓測義務

  候選標準形成後不得直接進入確認，必須先進行邊界壓測：
    → 泛化測試：取一個新案例，問「用此標準你如何判斷？」
      → user 無法判斷 → 標準未泛化，需重新形成
      → user 可判斷且一致 → 通過泛化測試

    → 邊界測試：取一個位於標準邊界附近的模糊案例
      → user 無法判斷 → 標準未操作化，邊界未收斂
      → user 能判斷 → 通過操作性測試

  兩項測試均通過 → 標準合法進入確認流程
  任一未通過 → 標準停留在候選狀態，不得寫入

---

描述型語言識別與轉化規則

  程度修飾詞（「過於」「足夠」「適當」「太」）：
    → 識別：包含此類詞的標準存在隱含門檻（tool oracle 可偵測）
    → 轉化：「什麼可觀察信號讓你判斷為『過於』？」
    → 轉化完成條件：門檻可用可觀察條件描述

  同語反覆（「好的設計是設計得好的」）：
    → 識別：移除修飾語後語句意義未損失（tool oracle 可偵測）
    → 轉化：拆解循環，問「『好』指的是什麼？」

  否定型描述（「不要太複雜」）缺少正向對照：
    → 識別：只有負向判斷無法定義邊界（tool oracle）
    → 補全：「什麼樣算是複雜度剛好合適？」

---

衝突偵測與處理規則

  邏輯矛盾（「A 且 ¬A」形式）：
    → 必須解決，不得寫入互相矛盾的標準
    → 解決路徑：刪除一條 / 增加條件性限定使兩條均成立 / user 確認哪條優先

  張力（「A 與 B 各有道理，情境決定優先」）：
    → 不強制解決，但必須顯式記錄為張力
    → 記錄格式：[標準A] ↔ [標準B]，優先序：[條件]

  條件性遺失導致的表面矛盾：
    → 識別：追問條件後矛盾消失（「X在情境1成立，¬X在情境2成立」）
    → 處理：補入條件性限定，兩條標準均保留，各帶條件

---

跨域候選識別規則

  識別觸發條件：
    → 在探測 domain A 時，發現標準 S 的判斷邏輯對 domain B 同樣成立
    → 標準 S 是跨域候選

  確認流程：
    → agent 提出候選假說：「[標準S] 是否也適用於 [domain B]？」
    → user 確認 → 升格為跨域原則，移入 taste-standards lens 區域（WOP 候選）
    → user 否定 → 保留為 domain-specific

  升格後處理：
    → 跨域原則進入 compile-taste-wop 掃描範圍
    → 記錄於 taste-standards/lens.md 作為跨域邊有效標準

---

終止宣告的合法性條件

  user 宣告終止的合法性需滿足：
    → agent 已向 user 呈現：已探測維度清單、尚未探測的已識別維度、
      可能系統性遺漏的維度類型（領域特定知識 / 隱含前提 / agent 知識盲區）
    → user 在看見上述資訊後宣告終止
    → 合法終止，可執行寫入

  不合法終止的觸發模式：
    → user 說「差不多了」但 agent 尚未呈現未探測維度清單
      → 不合法，agent 必須補呈清單後重新確認
    → agent 判斷「user 已充分表達」後自行終止
      → 不合法，終止宣告屬 user oracle
```

---

## Lens Edges Used

- oracle-principles × framing-principles（品味 domain 的框架決定探測範疇；框架由 user 確認屬 user oracle，不可由 agent 單方面選定）
- invariance-principles × commit-principles（判斷模式語言 / 泛化有效性 / 邊界操作性三屬性對所有有效提取路徑均成立，通過路徑獨立性測試確認為不變量）
- oracle-principles × averaging-principles（品味標準需要 user 的個人判斷而非 agent 的「一般好品味」推斷；averaging 錯誤在此 domain 表現為以通識代替個人標準）
- completeness-principles × intent-principles（三層完整性終止條件是意圖存活的操作性展開；任何一層缺失均代表意圖未完整捕捉）
- framing-principles × ordering-principles（domain 維度探測必須先於候選標準形成；信息依賴型順序，非流程慣例）
- sparse-principles × architecture-principles（七種失效模式僅在其 tool/user oracle 分工邊界無法從 oracle-principles 直接推導時才獨立編碼）
- validation-principles × commit-principles（幾何設計型三屬性的驗收：泛化測試 + 邊界測試雙向驗收，缺一不構成完整驗收）
- oracle-principles × ordering-principles（邊界壓測在 user 確認之前；信息依賴——確認需要邊界已知作為前提）
- abstraction-principles × invariance-principles（描述型語言是表面特徵固化失效的抽象失效症狀；正確回應是追問底層判斷，而非對描述型案例追加例外）
- intent-principles × execution-principles（user 宣告終止是必要條件但非充分條件；agent 必須確保 user 在知情狀態下宣告，否則終止宣告不合法）
- averaging-principles × grounding-principles（衝突偵測後的解決路徑不得 averaging——邏輯矛盾 / 張力 / 條件性遺失是三個不同子空間，各有不同處理機制）
- harness-principles × architecture-principles（建造過程中路由到的 lens edges 效果燒入 commits / edges / oracle_decl）

---

## Implicit Principles 偵測

以下結構性標準在此設計過程中被識別，現有 principles 無法完整覆蓋：

**認識論不對稱原則（Epistemic Asymmetry Principle）**

在 user oracle 與 tool oracle 共存的提取任務中，
oracle 邊界本身具有不對稱性：
agent 的 tool oracle 能力（偵測語言形式問題、識別邏輯結構）
與 user oracle 能力（確認判斷捕捉準確性）無法互相替代，
但在互動序列上存在依賴結構：agent 先形成候選假說，user 的確認才有對象。

此不對稱的結構性推論：
- agent 的「候選假說品質」是 user oracle 確認有效性的前提
- agent 工作越好（候選假說越精確），user oracle 確認越有效率
- 但 agent 無法繞過 user oracle 直接宣告標準成立

此原則目前散落於 oracle-principles 和 framing-principles 中，
但其「依賴結構的方向性」（agent 先行 → user 確認 → 標準合法）
作為不變量，在現有 principles 中無獨立的顯式表達。

記錄於此，不修改 principles 檔案。
