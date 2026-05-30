---
name: novel-wop
description: >
  通用小說生成 skill。給定 user 的故事概念，透過 commit-chain 架構
  產出一部每章通過 C4 文學品質評估的完整小說。
  無預設類型、長度或世界設定——所有 domain 內容由 user 在 Commit 0 提供並確認後鎖定。
  若 codex:rescue 可用，以其執行各章生成階段；Claude 執行評估與重寫。
  支援多專案同時進行與任意中斷恢復——每個專案有獨立目錄與 state.md。
---

# novel-wop

---

## intent

給定 user 的故事概念，產出一部完整小說，其中每一章均通過 C4 文學品質評估矩陣的所有維度。

完整性終止條件：所有章節通過 C4 + 全篇一致性檢查無問題。

---

## oracle_decl

- Claude 生成的 C1/C2/C3 是否準確捕捉 user 的故事意圖（需 user 逐一確認；Claude 只能推測）
- 超出通用 C4 矩陣的類型特有品質標準（在 Commit 0 提取為 C4 類型氛圍維度描述）
- 某章品質問題是否源自 C1/C2/C3 的結構缺陷（若是，需重開 Commit 0 局部修訂）
- Phase 2 缺口識別的 oracle 分層：C4 量化維度（核心不變量達標、結構層 ≥ 4 分、技法層 ✓）的「達標/未達標」判定為 tool oracle；定性維度（類型氛圍、情感節拍、語言氣韻）的邊界缺口——「此段是否真的未達標」——屬於殘餘 user oracle（rew×ora）

---

## 專案管理

### 目錄結構

每個專案使用獨立目錄，路徑為 `stories/[project-id]/`。

```
stories/
  古語改規則/
    state.md        ← 唯一需要讀取的恢復入口
    ch01.md
    ch02.md
    ...
  另一部小說/
    state.md
    ch01.md
    ...
```

`project-id` 由 user 啟動時指定，或由故事標題自動生成（去除空格與特殊字元）。

### State 檔案格式

```markdown
# [project-id] — Novel WOP State

status: foundation-pending | foundation-complete | ch[N]-in-progress | ch[N]-complete | consistency | complete
last-updated: YYYY-MM-DD

## Foundation (Commit 0)
[status: pending | complete]

### C1 Compressed
[境界表 + 世界謎題，≤ 100 字]

### C2 Compressed
[人物卡，每人一行]

### C3 Outline
[每章一行，含章末懸念]

### C4 Genre Atmosphere
[一句話]

## Chapters

### Chapter 1
status: pending | in-progress | complete
file: ch01.md
summary: [≤ 100 字]
ending: |
  [最後三段原文]

### Chapter 2
...

## Consistency Check
status: pending | complete
```

### 啟動路徑

**新專案**：`stories/[project-id]/` 不存在 → 建立目錄 + 初始 state.md（status: foundation-pending）→ 執行 Commit 0。

**恢復現有專案**：`stories/[project-id]/state.md` 已存在 → 讀取 status → 從最後未完成的 commit 繼續，所需 context 全從 state.md 取。

---

## commits

### Commit 0：Foundation Intake

**intent**：C1（世界骨架）、C2（人物系統）、C3（故事結構）由 Claude 從 user 概念生成草稿，user 逐一確認後鎖定，形成後續所有章節的不可撤銷基礎。

**edges**：
- C1/C2/C3 各自獨立確認，不合併為單一確認點
- C3 必須包含：章數、每章字數目標、落差藍圖（壓制-逆轉節點，至少 3 個）、至少一個真實失敗節點（主角確實付出代價）、信息節奏表（每章揭示什麼、製造什麼新缺口）、章節大綱（每章一行含章末懸念狀態）
- C4 類型氛圍維度的具體描述由 C1 的類型特性推導，在 C1 確認後由 Claude 生成並附在 C1 輸出末尾
- 不接受沉默默許——user 必須對每個組件明確表示確認或要求修改

**oracle**：user 的故事意圖（Claude 只能從概念推測，最終判斷在 user）

**validation**：user 對 C1、C2、C3 均明確表示確認

**completeness termination**：C1/C2/C3 全部確認 + C4 類型氛圍描述已生成

**output compression**：
```
C1 壓縮：境界表（名稱＋地位對照）＋世界謎題一句話，合計 ≤ 100 字
C2 壓縮：人物卡，每人一行（姓名：境界，動機，代價），≤ 50 字/人
C3 壓縮：章節大綱，每章一行含章末懸念狀態
C4 類型氛圍：一句話描述此類型的語言氣質標準
```
寫入 `stories/[project-id]/state.md`（Foundation 區塊，status 設為 foundation-complete）。

**context requirements**：user 提供的故事概念（自由文字，包含：類型、主角能力或特質、核心矛盾、偏好風格）

---

### Commit 1–N：Chapter Write Cycle

每章執行以下三個內部階段。章數 N 由 Commit 0 的 C3 決定，不預設。

---

#### Phase 1 — Generation

若 `/codex:rescue` 可用：
```
/codex:rescue 你是一位[類型]小說作者。請根據以下資料，寫出這一章的完整內容。

【本章任務】
[C3 壓縮此章那一行]

【人物卡】
[C2 壓縮輸出]

【上章結尾】
[上一章 output compression 的結尾三段；第一章省略此項]

【境界表／世界規則】
[C1 壓縮輸出]

請用[語言]，[類型]風格，約[字數目標]字。直接開始，儲存為新的 MD 檔案。
```
用 `/codex:result [session-id]` 取回輸出。

若 `/codex:rescue` 不可用（雲端環境或 plugin 未安裝）：
skill 暫停，輸出以下生成 context 給 user，由 user 手動交給 Codex 執行：
```
【本章任務】[C3 壓縮此章那一行]
【人物卡】[C2 壓縮輸出]
【上章結尾】[上一章 output compression 的結尾三段]
【境界表／世界規則】[C1 壓縮輸出]
請用[語言]，[類型]風格，約[字數目標]字。直接開始，儲存為新的 MD 檔案。
```
user 將 Codex 產出的草稿帶回後，繼續 Phase 2。

**生成 context 禁止加入**：C4 評估維度、技法規則、「請寫得好看」、其他章節全文、C1/C2/C3 完整原文（只用壓縮輸出）。

---

#### Phase 2 — Evaluation

Claude 以 [草稿全文 + C4 矩陣] 評估，輸出缺口報告：
- 核心不變量（三個）：逐一達標/未達標 + 具體說明
- 結構層（四個維度）：逐一 1–5 分 + 失分原因
- 技法層（八個維度）：逐一 ✓ / ✗，✗ 給出問題段落引用
- 最後：「需要重寫的項目」列表——未達標項目 + 問題段落（直接引用）+ 修改方向（一句話）

若所有維度達標 → 跳過 Phase 3，直接輸出壓縮。

---

#### Phase 3 — Rework（每次只修一個缺口）

```
請重寫以下段落。

修改方向：[一句話，從缺口報告取]

原文：
「[問題段落，直接引用]」

請直接輸出重寫後的段落，不需要說明。
```

重評該維度，確認達標後繼續下一個缺口。
迭代上限：每個缺口最多 3 輪；3 輪後仍未達標，標記為需人工介入。

---

**intent**：第 N 章是一個通過 C4 所有維度的完整獨立章節。

**edges**：
- 生成 context 只含：章節大綱此章那一行 + C2 壓縮人物卡 + 上章結尾三段
- 評估 context 只含：草稿全文 + C4 矩陣
- 重寫 context 只含：問題段落 + 一條修改方向
- 三個 context 嚴格分離，不得混用

**oracle**：類型特有的深度品質（語言氣韻、節奏感等），C4 類型氛圍維度是部分覆蓋，仍有殘餘 oracle

**validation**：C4 所有維度通過（核心不變量三個達標；結構層四個均 ≥ 4 分；技法層八個均 ✓）

**completeness termination**：所有維度達標，或迭代達上限需人工介入

**output compression**：
```
本章摘要（≤ 100 字）：[本章發生了什麼，人物狀態如何變化，哪條懸念推進了]
本章結尾三段：[定稿的最後三段原文]
```
寫入 `stories/[project-id]/state.md`（對應章節區塊，status 設為 complete；更新頂層 status）。
草稿定稿存至 `stories/[project-id]/ch[NN].md`。

**context requirements**：C3 壓縮此章那一行 + C2 壓縮人物卡 + 上一章 output compression 的結尾三段

---

### Commit N+1：Consistency Check

**intent**：全篇小說無跨章節一致性問題。

**edges**：
- 只輸出問題清單，不修改個別章節全文
- 若發現問題，標記需重開對應 chapter commit

**oracle**：超出五個檢查維度的細微敘事不一致

**validation**：五個維度均無問題：
1. 境界設定前後一致
2. 人物動機在全篇行為中保持一致
3. 世界謎題有被推進（不需完全解答，但要有進展）
4. 伏筆有被回收
5. 主角弧線完整（從起點到終點有可信的轉變）

**completeness termination**：五個維度無問題，或問題清單已提交 user 處理

**output compression**：全篇完成狀態（章數、總字數、通過/待修章節清單）
寫入 `stories/[project-id]/state.md`（頂層 status 設為 complete）。

**context requirements**：各章 output compression 的 ≤ 100 字摘要部分（不需結尾三段），全從 state.md 取

---

## edges（skill 層）

- 評估維度永遠不進入生成 context
- commits 間只傳壓縮輸出，不傳完整執行歷史；恢復時所有 context 從 state.md 取，不得依賴對話歷史
- 每個專案使用獨立目錄 `stories/[project-id]/`，不同專案的 state.md 不得混用
- Commit 0 全部確認前，不得開始任何 chapter commit
- C4 矩陣固定，不因 user 要求而調整（類型氛圍維度可替換描述，但維度本身不移除）
- 若 user 在章節生成後要求大幅改動世界設定，需重開 Commit 0 局部修訂，並重跑受影響的 chapter commits
- Phase 3 每次只修一個缺口，修後立即重評該維度；所有未達標維度均需迭代修復——rework 是設計義務而非可選潤飾（rew×arc）；完整性終止條件為「所有維度達標」（property），不得以「Phase 3 已執行過」作為終止依據（rew×cmt）

---

## C4 文學品質評估矩陣（固定）

### 核心不變量（三個跨維度標準）

| 不變量 | 評估問題 | 達標標準 |
|--------|---------|---------|
| **落差設計** | 此章的壓制深度和逆轉幅度是否清晰？ | 讀者能感受到威脅是真實的，逆轉令人信服 |
| **信息節奏** | 此章是否維持至少一條活躍懸念？章末是否製造新缺口？ | 讀者無法在章末安心放下 |
| **人物動機可感知性** | 此章的人物行為能否從動機推導？ | 不需要解釋，讀者能感受到「他為什麼這樣做」 |

### 結構層（1–5 分）

| 維度 | 1 分 | 3 分 | 5 分 |
|------|------|------|------|
| **章節鉤子** | 結尾平淡收束 | 有懸念但不強烈 | 結尾製造明確張力，讀者必須繼續 |
| **衝突層次** | 只有外部衝突 | 外部為主，內心有少量掙扎 | 外部衝突映射內部掙扎，兩條線同時推進 |
| **懸念架構** | 只有一條懸念 | 有 2 條懸念 | 大中小三層懸念同時活躍 |
| **威脅可信度** | 讀者確信主角不會真的輸 | 讀者偶爾擔心 | 讀者真的擔心角色安危 |

### 技法層（達標 ✓ / 未達標 ✗）

| 維度 | 評估標準 | 常見問題 |
|------|---------|---------|
| **場景描寫** | 世界的感官體驗有文字化（不只描述外觀） | 只有視覺，無法感受空間的氣壓與質地 |
| **動態描寫** | 衝突/行動場面有動態感，非靜態技術說明 | 「他使出 X 招」比「他的力道橫掃」讀起來像說明書 |
| **對話功能** | 每段對話有功能（揭示角色／推進情節／製造張力） | 對話填充信息，人物像在宣讀台詞 |
| **分鏡感** | 關鍵時刻有鏡頭語言（遠→近→特寫） | 重要時刻以同樣密度描述，無視覺焦點 |
| **句段節奏** | 緊張段落有短句；舒緩段落有長句 | 全文節奏一致，讀者無法感受張弛 |
| **類型氛圍** | 語言風格與世界氣質一致（具體標準見 Commit 0 的 C4 類型氛圍描述） | 現代白話敘述，無法喚起此類型世界的語言質感 |
| **情感節拍** | 此章有情感積累→爆發→回落的曲線 | 全章情感平穩，無高低起伏 |
| **伏筆** | 本章種下的細節在後面有意義，或本章揭示了前面的伏筆 | 每章獨立，無跨章呼應 |

### 評估輸出格式

```
核心不變量（三個）：逐一達標/未達標 + 具體說明（引用原文）
結構層（四個維度）：逐一 1–5 分 + 失分原因
技法層（八個維度）：逐一 ✓ / ✗，✗ 給出具體問題段落（直接引用）

需要重寫的項目：
  [維度名稱]：「[問題段落引用]」→ 修改方向：[一句話]
  （若無需重寫，省略此節）
```

---

## Lens Edges Used

- commit-structure-principles × architecture-principles — 所有 commits（0 / 1-N / N+1）的七元素結構（intent/edges/oracle/validation/completeness-termination/output-compression/context-requirements）是設計義務；novel-wop 各 commit 均已具備此結構，缺任一元素視為 commit 形狀錯誤
- commit-structure-principles × rework-principles — completeness-termination 必須是「property 是否已成立？」而非「Phase 步驟是否完成？」；Commit 1-N 的「所有維度達標」和 Commit 0 的「C1/C2/C3 全部確認」均以 property 而非步驟計數作為終止依據
- rework-principles × architecture-principles — Phase 1→2→3 loop 是架構性設計義務（不是可選潤飾）；Phase 3 的存在是結構性必然，而非生成品質不足時的事後補救選項
- rework-principles × commit-principles — 每個 Commit 的完整性終止條件以 property 達成為標準（「所有維度達標」），不以 Phase 執行計數作為終止依據；兩者看起來相似，失效時才有差異
- rework-principles × intent-principles — Phase 3 的目的是 intent 存活（讓章節通過 C4）；每次迭代重評單一維度是確認 intent 持續存活的機制，而非品質提升的可選步驟
- rework-principles × validation-principles — Phase 2 的評估輸出雙向：正向記錄達標維度，負向記錄未達標維度 + 問題段落引用 + 修改方向；只輸出「需要修改的」項目（單向）會讓達標維度的確認缺失
- rework-principles × oracle-principles — Phase 2 缺口識別 oracle 分層：C4 量化標準（達標分數、✓/✗）的判定為 tool oracle；定性維度（語言氣韻、情感節拍、類型氛圍）的邊界缺口識別有殘餘 user oracle
- averaging-principles × intent-principles — C4 矩陣三個子空間（核心不變量、結構層、技法層）各自獨立評估後再綜合判斷是否可跳過 Phase 3；非整體感受，子空間分別通過才算完整
- sparse-principles × architecture-principles — 生成／評估／重寫三個 context 嚴格不交叉（評估維度不進生成 context）是 sparse 框架在 context 管理層的正確約束應用
