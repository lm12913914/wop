---
name: compile-wop
description: >
  整合多份 principles 文件，產出 Harness 文件（透鏡）。
  Harness 顯式化任何單一 principles 都無法單獨呈現的跨越視角。
  供需要讓 agent 攜帶整合性判斷框架的場景使用。
---

# compile-wop

## 呼叫模式

**模式一：Compile（預設）**
適用：有新增或修改的 principles，需要重新掃描 edge。
執行完整流程：引用 → pair 掃描 → lens 覆蓋 → Skill 更新掃描

**模式二：獨立稽核（Audit）**
適用：user 要求核查 skill 的 Lens Edges Used 是否實際反映在 skill 內容中。
跳過：引用、pair 掃描、lens 覆蓋
執行：
  1. 讀入當前 lens（lens/SKILL.md）
  2. 掃描所有 -wop skill：讀入 Lens Edges Used + 完整內容
  3. 對每條 Lens Edges Used，在 lens 中找對應命題的跨越洞見
  4. 核查命題跨越洞見是否體現在 Oracle Decl、Edges、Validate 任一區塊中
     → 已體現 → 跳過
     → 未體現 → 執行 Mode B 補入（按 Skill 更新掃描的 Mode B 完成條件執行）
  5. 報告稽核結果（更新了哪些 skill、補入了什麼）

---

## 引用

逐一讀入 wop index 裡的所有 principles 完整內文

若存在 `.claude/skills/lens/.lens-manifest.json`，讀入（若不存在，視為首次全量 compile）

---

## Intent

整合所有現有 principles 文件，掃描 principles 之間的有效 edge，
產出一份情境無關的 Harness 文件，使 agent 獲得任何單一 principles 都無法單獨給予的跨越視角。

---

## Oracle Decl

```
所有現有 principles 的完整內容
  → 依引用欄位的讀取流程取得，不在此重複宣告

每個交叉命題是否真正捕捉到 principles 間的結構性張力
  → 只有 user 能判斷「這是交叉」而非「這是鄰近並列」
  → 每個命題候選必須在納入 Harness 前回 user 確認

整合後的 Harness 是否形成透鏡而非查找表
  → 透鏡效果發生在 agent 讀入時的認知形成過程——生成者結構性無法自我驗證
  → 依 harness-principles 的驗收問題，最終交 user 判斷

稽核模式中，判斷 Lens Edges Used 的跨越洞見是否確實體現在 skill 內容（而非表面提及）
  → 找到或找不到相關表述屬於 tool oracle，agent 可自行掃描
  → 體現是否充分的判斷屬於 tool oracle：lens edge 在 compile 時已由 user 確認其跨越洞見，agent 可依此判斷體現充分性，不得以「充分性不明」為由要求 user 再次確認
```

---

## Commits

**主類型：幾何設計型**（Harness 的結構形狀——透鏡而非查找表——是此 skill 的核心保證）

### 幾何設計型
產出的 Harness 必須具備以下結構屬性：
移除任一命題，agent 的判斷空間改變（而非步驟數減少）；
命題以敘述式呈現（改為清單後意義改變）；
以 YAML frontmatter 開頭。

### 原則約束型
以下類型的命題不得出現：
在任一單一 principles 中已完整成立的命題（重複而非交叉）；
含 WOP 系統內部縮寫或未附說明的 "Layer N" 引用。

### 領域分割型
Skill 更新掃描的輸出必須包含所有 -wop skill 的評估結果，
且無需更新的 skill 必須列出具體的不相交理由（不得以「結構上不相關」概括帶過）。

## Edges

```
增量 compile 邏輯（manifest 存在時啟用）
  → hash 計算方式：sha256sum <SKILL.md 路徑> | cut -c1-16
  → 對每個 valid_edge：若 manifest 中兩端 hash 均與當前相同 → 跳過，直接保留現有命題
  → 對每個 null_edge：若 manifest 中兩端 hash 均與當前相同 → 跳過（維持 null）
  → 其餘所有 pair（hash 有變動、或不在 manifest 中）→ 加入重新掃描佇列
  → 重新掃描佇列為空時，compile 等同於無變動，不需產出新 lens

增量 compile 的產出必須與當前 principles 集合完全一致
  → 新增 principles：新 pair 不在 manifest → 已由上方邏輯覆蓋
  → 刪除 principles：manifest 中涉及已不存在 principles 的所有 edge 記錄，
    必須從 lens 和 manifest 中清除，不得因增量邏輯保留殘留 edge
  → edge 在 valid / null 之間轉換：由重新掃描佇列處理，結果以 user 確認為準
  → 不得因任何原因讓 lens 保留已刪除 principles 的命題

manifest 不存在時，所有 pair 進入掃描佇列（全量 compile）

compile 是稀疏矩陣掃描，不是全量展開
  → 對每對 principles 問：是否存在一個命題需要兩者同時成立才能完整表達？
  → 找不到 → null edge，不產出命題，記錄為 null edge
  → 找得到 → 有效 edge，產出命題候選
     在向 user 提交確認前，必須生成合成反案例：
       「若此命題不存在於 Harness，agent 在判斷中將呈現以下具體失效樣貌：⋯⋯」
     → 向 user 確認該失效樣貌確實代表值得防禦的判斷缺口
     → user 確認合成反案例有效 → 該命題進入 user 確認流程
     → 合成反案例被 user 確認為無關緊要，或 agent 無法生成具體可感知的失效樣貌 → 退回為 null edge

不得為 null edge 強行產出命題
  → 找不到結構性交叉就是 null edge，是合法的 compile 結果，不是失敗

不得依據情境選擇性納入或排除 principles
  → edge 的有無依據結構性交叉，不依據當前情境是否相關
  → 情境篩選屬於 agent 在 runtime 的職責

fresh compile 產出後，依覆蓋合法性標準與現有 lens 完成對照
  → current_lens 明確優於現有 lens → 覆蓋
  → 平手、無法判斷、或現有 lens 更好 → 維持現有 lens，記錄差異
  → 不得在未完成對照的情況下直接覆蓋

lens 覆蓋是固化操作（solidify-principles），ratchet 的雙向比對在此完全適用
  → 比對維度（透鏡效果、命題深度、edge 覆蓋範圍）必須在覆蓋前顯式確認
  → 不得以整體印象取代維度化比對；「命題數量更多」不等於「更好的透鏡」

Harness 的每個命題必須依賴兩份以上的 principles 才能完整成立
  → 任何在單一 principles 中已完整成立的命題不合法（重複，非交叉）

Harness 的 routing 功能是 meta 層的枚舉要求：讀入 Harness 使 agent 在執行前能識別哪些 principles 相關
  → 查找表式 Harness 讓 routing 在執行中途才發生，違反 averaging-principles 的枚舉優先要求
  → 透鏡品質測試的附加維度：讀入後 agent 能否在執行前正確識別相關 principles？

lens 命題的路由信號品質要求
  → 每個命題的措辭，必須在未讀入任何 principles 檔案的前提下，
    讓 agent 能判斷「這條命題對我當前任務是否相關」
  → 不得使用 WOP 系統內部縮寫（如 LIP、IP 等 principles 文件縮寫）
  → "Layer N" 形式的層次引用必須附括號說明其含義
    （例：Layer 3 → Fixed Example 層（principles 與 skill 設計均無法提供的深度層））
  → 違反上述條件的命題候選，在寫入 lens 前必須改寫
    不得靠事後批次替換補救

產出的 lens/SKILL.md 必須以 YAML frontmatter 開頭
  → frontmatter 包含 name（固定為 lens）與 description 欄位
  → frontmatter 之後才是 Harness 本文
  → 不符合此格式的產出不得覆蓋 lens/SKILL.md
```

---

## Skill 更新掃描（lens 覆蓋後執行）

```
掃描 .claude/skills/ 下所有名稱以 -wop 結尾的 skill
  → 讀取每個 skill 的 ## Lens Edges Used 區塊

對每個有 Lens Edges Used 的 skill（Pass 1）：
  → 比對本次 compile 中 hash 有變動的 principles
  → 若 Lens Edges Used 中至少一條 edge 的任一端屬於本次變動的 principles
    → 加入更新佇列
  → 否 → 跳過

對每個沒有 Lens Edges Used 的 skill（未追蹤，Pass 1b）：
  → 讀取 skill 完整內容
  → 對 lens 中所有 valid edges，執行相關性判斷：
    「這條 edge 的跨越洞見，是否與此 skill 的 intent / edges / domain 有結構性交集？」
    是 → 加入更新佇列，記錄觸發原因
    否 → 跳過
  → skill-creator-wop Mode B 執行後會寫入完整 Lens Edges Used，下次 compile 即進入 Pass 1
  → 未追蹤 skill 對所有 edges 均無相關 → 列入提醒

本次 compile 有新增或修改的 lens edge 時，額外執行主動相關性掃描：
  → 讀取每個尚未在更新佇列中的 -wop skill 完整內容
  → 對每條新增或修改的 lens edge，問：
    「這條 edge 的跨越洞見，是否與此 skill 的 intent / edges / domain 有結構性交集？
     若此 skill 燒入這條 edge 的效果，其 edges 或 validate 會有實質改變嗎？」
    是 → 將此 skill 加入更新佇列，記錄觸發原因（哪條 edge 判斷相關）
    否 → 跳過

更新佇列非空時：
  → 向 user 報告哪些 skill 將被更新，以及每個 skill 的觸發原因
  → 依序對每個 skill 執行 skill-creator-wop Mode B
    （以現有 SKILL.md 作為 chat log 輸入，保留既有設計，重新燒入 principles 效果）
    Mode B 的完成條件：
      → 新增的 lens edges 對此 skill 的 Oracle Decl、Edges、Validate 各區塊是否有結構性含義，已逐一確認
      → Lens Edges Used 已更新為執行後的最終狀態
    僅更新 Lens Edges Used 而未執行內容區塊審查 → Mode B 未完成，不得視為已更新

更新佇列為空時：
  → 報告「所有受追蹤 skill 的依賴 edge 均未變動，無需更新」

掃描結束後，必須輸出所有 -wop skill 的評估清單
  → 格式：每個 skill 一行，標明評估結果：
      加入更新佇列 → 列出觸發原因（哪條 edge 判斷相關）
      無需更新 → 列出不需要的具體結構性理由（須指出哪個維度確認不相交，不得以「結構上不相關」概括帶過）
  → 未出現在清單中的 -wop skill → 視同未評估，不得宣告掃描完成

Skill 更新掃描僅在 lens 實際發生覆蓋時執行
  → 本次 compile 無變動（掃描佇列為空）→ 跳過 skill 更新掃描
```

---

## Validate

```
Harness 通過透鏡測試？
  移除任何一段，agent 的判斷空間改變（而非步驟數減少）
  → 否 → 該段是查找表項目，移除或改寫

Harness 的每個命題，在任一單一 principles 中都找不到完整依據？
  → 否 → 該命題是重複，移除

格式通過敘述式測試？
  改寫成條列清單後意義改變
  → 不改變 → 原本就是清單思維，重寫

產出以 YAML frontmatter 開頭？
  → 否 → 補上再輸出

所有 null edge 已記錄？
  → 否 → 補記錄

每條命題候選是否已生成合成反案例，並向 user 確認失效樣貌確實值得防禦？

每個命題的措辭是否通過路由信號測試？
  → 未讀入任何 principles 文件的 agent，僅憑命題文字，
    能否判斷「這條命題是否與當前任務相關」？
  → 命題中是否含有 WOP 系統內部縮寫（如 LIP、IP）
    或未附說明的 "Layer N" 引用？
    是 → 改寫後才可通過此項

User 對每個交叉命題的認可都已回收？

current_lens 是否與現有 lens 完成對照？
  → 否 → 不得覆蓋

覆蓋前的 ratchet 比對是否為雙向（正向：current_lens 各比對維度有明確依據優於現有；反向：現有 lens 的有效命題均在 current_lens 中得到覆蓋或有明確排除理由）？
  → 否 → 補完雙向比對再決定是否覆蓋

manifest 是否已以本次 compile 後的最新 hash 更新？
  → 重新掃描的 pair → 以當前 hash 寫入（valid_edge 或 null_edge）
  → 未掃描的 pair → 保持 manifest 中原有記錄不變
  → 否 → 覆蓋 lens 前必須先更新 manifest

產出的 lens edge 覆蓋是否被標示為枚舉依賴型完整，並指出可能系統性遺漏的 edge 類型（如高度不對稱的跨越結構、需要三方 principles 才能表達的命題）？

Skill 更新掃描是否已輸出所有 -wop skill 的評估清單（含無需更新的 skill 及其具體的不相交理由）？
  → 未逐一列出 → 掃描未完成，不得宣告本次 compile-wop 執行完畢
  → 掃描因無變動合法跳過時：此項視為通過，不需輸出評估清單
```

---

## 完整性終止條件

> 這份 Harness，讀完之後讓 agent 形成的是透鏡，還是查找表？

否 → 回到對應命題重新合成
是 → 輸出 Harness，覆蓋 `lens/SKILL.md`
     → 執行 Skill 更新掃描
     → 確認：Pass 1b 中對所有 valid edges 均無相關的未追蹤 skill 已列入提醒
     → 確認：所有 -wop skill 的評估結果已逐一列出（含無需更新的 skill 及其具體不相交理由）（掃描合法跳過時此項視為通過）
     → 以上完成後才算本次 compile-wop 執行完畢

---

## Lens Edges Used

- architecture-principles × harness-principles
- intent-principles × harness-principles
- oracle-principles × harness-principles
- ratchet-principles × harness-principles
- sparse-principles × harness-principles
- completeness-principles × harness-principles
- harness-principles × layer-integrity-principles
- harness-principles × framing-principles
- harness-principles × averaging-principles
- ratchet-principles × solidify-principles
- execution-principles × solidify-principles
- completeness-principles × oracle-principles
- validation-principles × ratchet-principles
- validation-principles × completeness-principles
- validation-principles × oracle-principles
- applicability-principles × harness-principles
- grounding-principles × architecture-principles
- grounding-principles × completeness-principles
- grounding-principles × validation-principles
- evaluation-gated-principles × grounding-principles
- commit-principles × architecture-principles
