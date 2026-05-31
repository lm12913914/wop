---
name: coverage-wop
description: >
  給定任意討論 context，識別其中互相正交的維度，構建 N 維矩陣，
  逐格評估覆蓋狀態，輸出缺漏格子及其補足方向。
  觸發時機：任何需要確認「是否已覆蓋所有應討論的格子」的場合——
  決策矩陣審視、議題空間掃描、風險分析覆蓋確認等皆適用。
---

# coverage-wop

## Intent

給定任意討論 context，從中識別互相正交的維度，構建 N 維笛卡爾積矩陣，
對每個格子評估「是否已在討論中有顯式或隱式觸及」，
並對所有缺漏格子輸出具體的補足方向。

**關鍵不變量**：
- 維度必須互相正交（任意兩維度的值不存在語義蘊含關係）
- 所有格子必須顯式評估（不得以「顯然不重要」為由靜默跳過）
- 「不可能存在」的格子必須附排除理由，否則一律視為 potential gap
- 每個「已覆蓋」的格子必須能引用 context 中的具體段落；無法引用者降為「partial」
- 補足方向必須指向可在討論中新增的具體問題，不得停留在維度層級的泛化陳述

**完整性終止條件**：
> 所有格子是否均已完成評估，且每個缺漏格子均附有可直接在討論中新增的具體補足問題？

否 → 回到對應階段補完
是 → 輸出最終結果

---

## Oracle Decl

```
維度識別的完整性
  → agent 從 context 讀取維度，但 user 可能有未表達的額外維度
  → agent 可識別 context 中出現的維度（tool oracle）
  → 「還有哪些維度應納入但 context 未說明？」→ user oracle，必須在維度確認前問清
  → 不得在未經 user 確認維度集合的情況下進入矩陣構建

維度正交性判斷的邊界案例
  → 兩個維度是否真正正交，agent 可初步判斷（tool oracle）
  → 邊界案例（例：「維度 A 的值 a₁ 與維度 B 的值 b₂ 在語義上是否強相關？」）
    → 語義判斷的最終權威在 user（user oracle）
  → agent 不得自行拍板邊界案例；必須提出後等 user 確認

格子的討論觸及判斷
  → 「此格子有沒有被討論到」涉及語義判斷
  → agent 可識別明確觸及（tool oracle）
  → 邊界案例（「這段討論是否足以算作觸及了此格子？」）→ user oracle
  → 邊界案例不得由 agent 自行判定為「已覆蓋」；必須標記為「疑似 partial」後升格確認

不可能格子的排除
  → 某格子「不可能存在」的判斷涉及 domain 知識與設計意圖
  → agent 可提出排除候選並附理由（tool oracle）
  → 排除決定必須由 user 確認（user oracle）
  → agent 不得自行排除任何格子，無論理由看起來多充分
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

coverage-wop 有 3 個執行階段，各階段有明確的狀態輸入/輸出依賴——
維度集合必須在矩陣構建前確認，矩陣枚舉必須在覆蓋評估前完成，
覆蓋評估必須在缺漏輸出前完成，屬 Sequential Chain。

---

### Commit 0：維度識別與正交性確認

**intent**：從討論 context 識別出的所有維度已完成正交性測試，
每個維度具備明確的值域（離散值集合），且已獲 user 確認維度集合完整——
不存在任何未經正交性測試即進入下游的維度對。

**edges**：
- 維度識別來源必須是 context 內容，不得憑空加入 agent 認為「應該存在」的維度
- 每對維度必須執行正交性測試：「維度 A 的任意值是否語義蘊含維度 B 的某個值？」若是，則非正交，必須在此 commit 內修正（合併、拆分或重新定義）
- 非正交維度不得帶入 Commit 1；所有進入矩陣構建的維度必須已通過正交性測試
- 正交性測試中的邊界案例必須升格為 user oracle，不得由 agent 自行裁定
- 維度的完整性為 user oracle——必須向 user 確認「是否有 context 未提及但應納入的維度」
- 值域必須是離散值集合；連續維度必須在此 commit 內完成離散化，且離散化方式需 user 確認

**oracle**：
- user 可能持有 context 未表達的隱含維度（agent 只能讀 context，感知不到 user 的完整考量框架）
- 兩個維度是否真正正交的邊界案例，語義裁量在 user
- 連續維度的離散化切點，只有 user 知道哪些邊界在 domain 中有意義

**validation**：
- 正向：所有維度已列出且附值域；每對維度已通過正交性測試（含邊界案例的 user 確認）；user 已確認維度集合完整；所有維度均為離散值域
- 反向：若任意維度對未執行正交性測試、或正交性邊界案例未升格 user 確認、或 user 未確認維度集合完整，則此 commit 未通過

**completeness-termination**：所有維度是否均已通過正交性測試，且 user 確認維度集合完整（無遺漏維度）？

**output-compression**：`dims:[維度名:值域] count:[N] orthogonality:verified user_confirmed:true matrix_size:[N₁×N₂×...]`

**context-requirements**：N/A（chain 起點；輸入為 user 提供的討論 context）

---

### Commit 1：矩陣枚舉與格子覆蓋評估

**intent**：N 維矩陣的所有笛卡爾積格子已完整枚舉，
每個格子均已完成覆蓋狀態評估（已覆蓋 / partial / 未覆蓋 / 不可能）——
不存在任何「未評估」的格子，且所有「已覆蓋」格子均附有 context 引用，
所有「不可能」格子均附有 user 確認的排除理由。

**edges**：
- 矩陣必須由 Commit 0 output-compression 中的維度集合計算笛卡爾積，不得自行增減格子
- 格子枚舉義務：必須列出所有 N₁×N₂×...格子，不得以「顯然不重要」為由靜默跳過任何格子
- 「已覆蓋」格子必須引用 context 中的具體段落或位置；無法引用者自動降為「partial」
- 「不可能存在」格子的排除必須附理由，且排除決定必須由 user 確認；未經 user 確認的排除一律視為「potential gap（未評估）」
- 邊界案例（「這段討論是否足以算作觸及此格子？」）必須標記為「疑似 partial」後升格 user 確認，不得由 agent 自行判定為「已覆蓋」
- 覆蓋評估完成後，必須輸出完整格子評估表（含每個格子的狀態 + 引用或排除理由）

**oracle**：
- 「此格子有沒有被討論到」的邊界語義判斷，最終裁量在 user
- 某格子「不可能存在」的 domain 知識與設計意圖，agent 可提出候選但不得自行排除
- 「partial」與「已覆蓋」的邊界（討論觸及深度是否足夠），需 user 對具體段落確認

**validation**：
- 正向：所有笛卡爾積格子已顯式列出；每個格子均有明確狀態（已覆蓋/partial/未覆蓋/不可能）；「已覆蓋」格子均附 context 引用；「不可能」格子均附 user 確認的排除理由；邊界案例均已升格 user 確認
- 反向：若任意格子缺少狀態評估、或「已覆蓋」無引用、或「不可能」無 user 確認排除理由、或格子總數少於笛卡爾積數，則此 commit 未通過

**completeness-termination**：所有笛卡爾積格子是否均已評估，且所有「已覆蓋」格子均附有 context 引用、所有「不可能」格子均附有 user 確認的排除理由？

**output-compression**：`covered:[N]引用✓ partial:[N]缺引用 gap:[N] impossible:[N]user排除✓ pending_oracle:[邊界案例清單或none]`

**context-requirements**：Commit 0 output-compression（dims + matrix_size，用以計算完整格子集合）

---

### Commit 2：缺漏輸出與補足方向

**intent**：所有缺漏格子（未覆蓋 + partial）均已輸出具體的補足方向——
每個缺漏格子條目包含 [格子座標|現有覆蓋說明|具體補足問題] 三部分結構，缺任一部分即算失敗；
輸出的缺漏格子集合與 Commit 1 評估表中標記為 gap/partial 的格子集合完全一致（不遺漏、不新增）；
每個補足方向指向可在討論中直接新增的具體問題，
不停留在「應考慮 X 維度」的泛化陳述，
且最終輸出已通過完整性終止條件確認。

**edges**：
- 補足方向必須針對具體格子（例：「對於『高複雜度 × 不可逆』格子，應討論：在此條件下的降險機制為何？」），不得只說「應考慮不可逆情境」
- partial 格子的補足方向必須說明「現有討論觸及了什麼、缺少了什麼」，再給出具體補問方向
- 若某個缺漏格子群（多個相鄰格子均缺漏）呈現出系統性模式，必須在輸出中標記該模式，作為討論設計的優先提示
- 輸出格式：缺漏格子清單（含格子座標 + 現狀說明 + 具體補足問題），再加整體覆蓋摘要
- 不得在此 commit 中修改 Commit 1 的評估結論；若發現評估有誤，必須顯式標記「需回 Commit 1 修正」

**oracle**：
- 補足問題的優先序（哪個缺漏格子最重要先補？）→ 涉及 domain 重要性判斷，user oracle
- 某個缺漏格子在 user 的討論 context 中是否實際已有隱含共識（agent 只能讀文字，感知不到討論室內的隱性知識）→ user oracle
- 整體覆蓋率是否已達 user 的驗收門檻（「夠了嗎？」的判斷完全在 user）→ user oracle

**validation**：
- 正向：每個缺漏格子條目包含完整 [格子座標|現有覆蓋說明|具體補足問題] 三部分；輸出缺漏格子集合與 Commit 1 的 gap+partial 集合精確一致（不遺漏、不新增）；補足方向未停留在維度層級；系統性缺漏模式（若有）已標記；輸出包含整體覆蓋摘要
- 反向：若任一缺漏格子條目缺少 [座標|現狀|補足問題] 任一部分、或缺漏格子清單遺漏 Commit 1 的 gap/partial、或輸出出現 Commit 1 未標記的新格子、或補足方向停留在維度層級、或未包含整體覆蓋摘要，則此 commit 未通過

**completeness-termination**：每個缺漏格子是否均已附有可直接在討論中新增的具體補足問題（非泛化陳述），且輸出包含整體覆蓋摘要？

**output-compression**：N/A（chain 終點；最終輸出為缺漏格子清單 + 補足方向 + 覆蓋摘要，直接呈現給 user）

**context-requirements**：Commit 1 output-compression（covered/partial/gap/impossible 計數 + pending_oracle 清單）；Commit 0 output-compression（dims，用以正確書寫格子座標）

---

## Edges

```
維度確認前置義務（跨 Commit 0 → Commit 1）

  Commit 0 必須完整完成（含 user 確認維度集合完整）才可進入 Commit 1
    → 維度集合未獲 user 確認前，不得開始笛卡爾積枚舉
    → 補加維度後必須重新執行受影響的格子枚舉——不得只補維度不補格子

  正交性保護是 chain 層不變量
    → 非正交維度一旦進入 Commit 1，矩陣結構即告無效
    → 發現維度正交性問題時，不論目前在哪個 commit，必須回 Commit 0 修正後重跑

---

格子枚舉義務（跨 Commit 1 → Commit 2）

  任何出現在 Commit 2 的缺漏格子清單，必須能對應到 Commit 1 的評估表中的格子
    → Commit 2 不得自行生成新格子，也不得在 Commit 2 中靜默丟棄 Commit 1 中的 gap/partial
    → Commit 2 的缺漏格子集合必須是 Commit 1 的 gap + partial 的全集

  格子跳過義務：整條 chain 中，「顯然不重要」不構成跳過格子評估的合法理由
    → 此約束在 Commit 0（維度識別）、Commit 1（格子枚舉）、Commit 2（缺漏輸出）均成立

---

排除義務（跨所有 commits）

  被判定為「不可能存在」的格子，排除理由必須在 Commit 1 記錄並獲 user 確認
    → 未經 user 確認的排除，在 Commit 2 中一律視為 potential gap 輸出
    → 排除理由不得在 Commit 2 中被靜默省略

---

覆蓋判斷接地義務（跨 Commit 1 → Commit 2）

  每個「已覆蓋」的格子必須能引用 context 中的具體段落
    → 無法引用者在 Commit 1 即降為「partial」
    → Commit 2 不得將「無引用的已覆蓋」升格為「已覆蓋」

---

補足方向具體性義務（Commit 2 層級，但作為 chain 層設計約束）

  補足方向不得停留在維度層級的泛化陳述
    → 合法形式：「對於格子 [座標]，建議在討論中加入：[具體問題]？」
    → 不合法形式：「應考慮 [維度名稱] 的影響」
    → 此約束不因格子數量過多而豁免——每個缺漏格子均須滿足
```

---

## Lens Edges Used

- **[completeness-principles × averaging-principles]** — **used**
  完整性宣告前必須枚舉子空間的原則，直接驅動 Commit 1 的「格子枚舉義務」設計——
  所有笛卡爾積格子必須顯式列出，禁止「顯然不重要」的靜默跳過，
  正是完整性宣告前必先枚舉子空間的具體落地。

- **[oracle-principles × averaging-principles]** — **used**
  枚舉充分性的判斷屬於 oracle 域，直接驅動 Oracle Decl 中三條核心缺口設計：
  維度集合完整性、格子觸及判斷的邊界案例、「不可能格子」排除，
  均需 user oracle 確認，agent 不得自行宣告充分性。

- **[invariance-principles × averaging-principles]** — **used**
  格子覆蓋評估的結論必須與評估起點無關，體現在「覆蓋判斷接地義務」邊緣：
  「已覆蓋」必須引用具體段落，確保評估結論不因閱讀順序或評估者不同而改變——
  無法引用即降為 partial，保持評估的路徑獨立性。

- **[sparse-principles × completeness-principles]** — **used**
  稀疏判斷（跳過格子）與完整性要求的張力，是 coverage-wop 的核心結構性張力。
  Edges 中「格子跳過義務」與「格子枚舉義務」直接回應此張力——
  整條 chain 不允許以稀疏假設替代顯式評估。

- **[validation-principles × completeness-principles]** — **used**
  三個 commits 均設計雙向 validation：
  正向識別通過的特徵（完整枚舉 + 引用 + user 確認），
  反向識別失敗的特徵（格子缺失、無引用仍標已覆蓋、排除無理由）——
  雙向 validation 確保完整性宣告不淪為單向正向描述的偽滿足態。

- **[perspective-principles × completeness-principles]** — **used**
  完整性宣告需顯式宣告評估視角，體現在 Commit 0 的「維度確認前置義務」：
  必須向 user 確認維度集合完整性，即顯式宣告「從哪些維度進行覆蓋掃描」——
  未確認評估視角，完整性宣告無效。

- **[abstraction-principles × completeness-principles]** — **used**
  維度識別中「更一般性」的抽象質量，體現在 Commit 0 的正交性測試義務：
  若兩個維度語義相關（一個蘊含另一個），需要合併或重新抽象，
  確保每個維度在正確的抽象層次上被識別，不因過細（偽維度）或過粗（維度混合）導致矩陣失效。

- **[oracle-principles × harness-principles]** — **used**
  缺口識別的 oracle 歸屬，體現在 Oracle Decl 的三層分工設計：
  agent 能做的（識別明確觸及、提出排除候選）是 tool oracle；
  需要 user 確認的（邊界案例、排除決定、維度完整性）是 user oracle——
  harness 層的查找表命題在此表現為「agent 不得自行宣告缺口或排除的完整性」。

- **[ratchet-principles × completeness-principles]** — **not used**
  維度覆蓋宣告的 ratchet 比對主要用於多版本/持久化場景——
  coverage-wop 是單次分析型 skill，不涉及「本次宣告是否優於前次宣告」的版本比較；
  ratchet 機制在此 skill 無適用對象。