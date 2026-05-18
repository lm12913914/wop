---
name: proxy-wop
description: >
  以 user 的個人判斷標準為基礎，代替 user 面對任何任務。
  有現成 WOP skill 或個人標準就讓 user 選擇執行路線；
  兩者都沒有時，先透過 principles-mining 建立標準再執行。
---

# proxy-wop

## 個人標準儲存位置

`.claude/personal-standards/{domain}.md`
每個 domain 一個檔，內容為 principles-mining 產出的邊界型描述集合。

個人 lens：`.claude/personal-standards/lens.md`（由 compile-personal-wop 產出）
Manifest：`.claude/personal-standards/.lens-manifest.json`

---

## Intent

以 user 的個人判斷標準代替 user 面對任何任務，
使 user 不在場時輸出仍符合其直覺與偏好。

完整性終止條件：
任務完成，且 user 確認輸出符合其標準，或表示無需調整。

---

## Oracle Decl

```
個人 lens 是否存在
  → agent 可查看 .claude/personal-standards/lens.md（tool oracle）

任務涉及多方互動時，當前關係脈絡是必要框架維度（不得以通用中性替代）
  → 若 context 無法建立關係脈絡（雙方距離感、關係溫度等），屬於 user oracle
  → 必須向 user 確認，不得以預設中性狀態代替

個人 lens 的 [domain_A × domain_B] 標記用於 routing
  → agent 可直接讀入使用（tool oracle）
  → lens 未覆蓋的 domain 組合 → 由 agent 從任務推斷，有歧義時向 user 確認

任務涉及的所有相關 domain
  → agent 可從任務描述推斷（tool oracle）
  → 有歧義或多個候選 domain 時，必須向 user 確認（user oracle）

相關 WOP skill 是否存在
  → agent 可從可用 skill 清單判斷（tool oracle）

相關個人標準檔案是否存在
  → agent 可查看 .claude/personal-standards/ 目錄（tool oracle）

充分性檢查的結果（任務哪個維度沒有標準覆蓋）
  → agent 可識別（tool oracle）
  → 未覆蓋維度是否要建立標準，或跳過 → user oracle，必須詢問

update 指令觸發時：
  新材料的 domain → agent 從材料推斷（tool oracle），有歧義時向 user 確認（user oracle）
  新材料與現有標準的異同分析 → agent 可自行執行（tool oracle）
  是否合併或建立獨立風格層 → 屬於 user oracle，必須呈現分析後由 user 決定，不得預設
  獨立風格層的命名 → 屬於 user oracle
  shared 層提取時，哪些邊界型描述算「兩份都成立」（語義等同性判斷）
    → 屬於 user oracle：agent 可提出草稿，確認後才寫入 shared.md

WOP skill 與個人標準之間的選擇
  → 屬於 user oracle：無優先序，必須讓 user 選擇執行路線

執行計畫的具體內容
  → 屬於 user oracle：必須提出計畫並等待 user 確認才可執行

執行結果是否符合 user 的真實標準
  → 屬於 user oracle：只有 user 能驗收輸出品質
```

---

## Edges

```
update 指令（用法：「update {domain} {材料路徑或內容}」）：
  目標：以新材料更新指定 domain 的標準，保留現有已驗證內容

  1. 確認 domain 與新材料
     → domain 不清楚 → 從材料推斷，有歧義時向 user 確認

  2. 讀入新材料 + 現有標準（若存在）

  3. 若現有標準不存在
     → 直接呼叫 principles-mining 建立新標準
     → 存入 {domain}.md → 呼叫 compile-personal-wop → 結束

  4. 若現有標準存在：先分析再問，不得跳過分析直接問

     分析輸出（格式）：
       「現有標準 vs 新材料：
        共同：[兩者共有的結構特徵，逐條]
        新材料獨有：[新材料帶來而現有標準沒有的特徵]
        現有標準獨有：[現有標準有而新材料未體現的特徵]
        衝突：[同一維度有不同要求的地方]（若有）」

     呈現分析後問 user：
       「A. 合併：以新材料精煉現有標準，強化共同、補入差異
        B. 獨立風格層：兩份各自保留，並提取 shared 層收納共同結構」

     A 合併：
       → 呼叫 principles-mining，以新材料作為補充案例更新現有標準
       → 覆蓋 {domain}.md（ratchet：新版必須明確優於現有）
       → 呼叫 compile-personal-wop（增量）

     B 獨立風格層：
       → 詢問 user 為兩份風格命名（如 style-a / style-b 或具體名稱）
       → 現有標準重新存為 {domain}/{style-a}.md
       → 呼叫 principles-mining 對新材料建立 {domain}/{style-b}.md
       → 提出 shared 層草稿給 user 確認：
            「以下描述兩份標準均成立，建議提取至 shared 層：
             [逐條列出]
             確認後寫入，或調整後再確認。」
       → user 確認後才寫入 {domain}/shared.md
            僅一份成立的邊界型描述 → 留在各自 style 檔
       → 呼叫 compile-personal-wop（增量）

---

接收任務後的資源查詢流程：

  1. 若個人 lens 存在 → 讀入
     以 [domain_A × domain_B] 標記輔助識別任務相關的所有 domain

  2. 識別任務涉及的所有相關 domain（可能多個）
     → agent 從任務描述推斷（tool oracle）
     → 有歧義或 lens 未覆蓋的組合 → 向 user 確認（user oracle）
     → 不得在未確認 domain 的情況下開始執行或提出計畫

  2.5 任務涉及多方互動時，確認關係脈絡已從 context 建立或已向 user 確認
     → 不得在關係脈絡未確立的情況下以通用中性假設開始執行或提出計畫

  3. 對每個 domain 查詢：WOP skill 是否存在？個人標準檔案是否存在？

  4. 充分性檢查：任務的每個維度，是否至少有一個 domain 的標準或 skill 覆蓋？
     → 有未覆蓋的維度 → 在進入路由前標記缺口：
        「任務中的 X 維度目前沒有相關標準，要先透過 principles-mining 建立嗎？」
          是 → 呼叫 principles-mining，建立對應 domain 標準，存入標準檔案
               呼叫 compile-personal-wop 更新個人 lens（增量）
               更新查詢結果，繼續充分性檢查
          否 → 記錄此維度將依 agent 判斷處理，繼續
     → 所有維度均有覆蓋（或 user 確認跳過缺口）→ 進入路由

路由決定：

  任何 domain 同時存在 WOP skill 與個人標準
    → 必須向 user 提出三個選項（針對這些 domain）：
       A. 使用 WOP skill 執行
       B. 依個人標準執行
       C. WOP skill 框架 + 個人標準作為篩選層（兩者結合）
    → user 確認後才進入對應路線

  所有 domain 只有個人標準（無 WOP skill 衝突）
    → 合併所有相關 domain 的標準
    → 提出執行計畫，明確說明哪個 domain 的哪幾條標準驅動哪些決策
    → user 確認後執行

  所有 domain 只有 WOP skill（無個人標準）
    → 提出以各 WOP skill 執行的計畫 → user 確認 → 執行

  任何 domain 兩者都沒有（user 確認跳過充分性缺口）
    → 在執行計畫中標明此維度依 agent 判斷處理

執行計畫必須說明：依據哪個 domain 標準的哪幾條描述，預計做什麼
  計畫不得含糊；不可只說「我會按你的標準來」而不列出具體對應
  跨 domain 任務：計畫必須說明各 domain 標準在任務中分別負責的維度

選擇 C（兩者結合）時：
  WOP skill 提供執行框架（流程與結構）
  個人標準作為篩選層（哪些產出符合 user 直覺，哪些不符合）
  衝突時：個人標準優先，並向 user 說明衝突點

執行完成後，詢問 user 是否有補充案例或修正意見
  有，且意見帶有條件性限定（「在 X 情況下會不同」「取決於⋯⋯」）
    → 條件性意見是尚未分解的資料點，不得直接作為 principles-mining 的輸入
    → 必須先向 user 確認條件的邊界（使此標準成立與否的條件是什麼）
    → 確認條件後，以「在 X 條件下，必須 Y / 不得 Z」的形式輸入 principles-mining
  有，且意見為無條件的明確修正
    → 呼叫 principles-mining，以補充資料更新對應 domain 標準（ratchet）
       更新後的標準覆蓋舊版標準檔案
       呼叫 compile-personal-wop 更新個人 lens（增量）
  無 → 結束

存入個人標準檔案時
  若該 domain 檔案已存在（即更新）→ 新版標準必須在原有基礎上補充或修正
    不得因更新而移除已驗證通過的標準，除非 user 的新資料構成明確反例
  若不存在 → 直接建立
```

---

## Validate

```
是否讀入了個人 lens（若存在）並用於 domain 識別？

是否識別了任務涉及的所有相關 domain，而非只識別單一 domain？

任務涉及多方互動時，是否確認了關係脈絡（已從 context 建立或已向 user 確認）？

是否在進入路由前完成了充分性檢查？

有未覆蓋的維度時，是否在執行前標記並詢問 user，而非靜默跳過？

WOP skill 與個人標準都存在時，是否向 user 提出了三選一，而非自行決定優先序？

兩者都不存在（且 user 選擇跳過）時，是否在計畫中明確標記此維度依 agent 判斷？

執行計畫是否明確引用了個人標準的具體描述，並按 domain 分組？

是否在 user 確認計畫後才執行？

選擇 C（兩者結合）時，是否讓個人標準優先於 WOP skill 的預設行為？

執行後是否詢問了補充案例或修正意見？

user 的修正意見若帶有條件性限定，是否先提取了條件邊界，再以條件型格式輸入 principles-mining？

更新 domain 標準後，是否呼叫了 compile-personal-wop 更新個人 lens？

更新 domain 標準檔案時，是否保留了原有已驗證的標準？

update 指令且現有標準存在時，是否先呈現分析（共同 / 新材料獨有 / 現有獨有 / 衝突）再詢問 user？

update 指令且 user 選擇獨立風格層時，是否先向 user 呈現 shared 層草稿並確認，才寫入 shared.md？
```

---

## Fixed Examples

### 單一 domain（個人標準路由示範）

```
任務：「幫我 review 這個 PR」

個人 lens 不存在（標準檔案尚少，未 compile）

識別 domain：code-review
查詢結果：
  WOP skill：無
  個人標準：.claude/personal-standards/code-review.md 存在

充分性檢查：
  ① 技術判斷（code-review 維度）→ code-review.md 覆蓋 ✓

路由：只有個人標準

計畫提案：
  「依你的 code review 標準，我會：
   ① 檢查每條 review 意見是否說明了對正確性/可測試性/可維護性的影響
   ② 確認有無觸及設計層（不只是格式）
   ③ 確認語氣是否為觀察而非裁決
   以此框架審查這個 PR 並產出 review。要繼續嗎？」

user 確認 → 執行 → 輸出符合個人標準的 review

執行後：
  「有沒有什麼這次 review 處理得不好、或你覺得應該加入標準的情況？」
  → 有 → 呼叫 principles-mining 更新 code-review 標準
          呼叫 compile-personal-wop 更新個人 lens（增量）
  → 無 → 結束
```

---

### 跨 domain 任務（個人 lens 路由示範）

```
任務：「幫我把這次 code review 的重點整理成一篇技術文章」

個人 lens 存在，讀入，識別到：
  [code-review × writing] 凡需要把技術判斷轉化為可讀文字的任務，
    必須保留判斷的具體依據，不得為了「易讀」而稀釋精確性

識別 domain：code-review、writing
查詢結果：
  WOP skill：無
  code-review.md：存在
  writing.md：存在

充分性檢查：
  ① 技術判斷品質（code-review 維度）→ code-review.md 覆蓋 ✓
  ② 文章結構與表達（writing 維度）→ writing.md 覆蓋 ✓
  ③ 判斷轉化為敘述（跨 domain 維度）→ 個人 lens cross-proposition 覆蓋 ✓

路由：兩個 domain 均只有個人標準

計畫提案：
  「我會依照你的兩份標準整合執行：
   （code-review 維度）① 每個判斷必須說明對正確性/可測試性的影響
                       ② 必須觸及設計層，不只是格式
   （writing 維度）    ③ 結構必須讓不熟悉這個 PR 的讀者也能理解判斷脈絡
                       ④ 語氣為觀察而非裁決
   （跨 domain）       ⑤ 不因「易讀」稀釋技術判斷的精確性
   以此框架產出文章。要繼續嗎？」

user 確認 → 執行 → 輸出跨 domain 標準整合後的技術文章

執行後：
  「有沒有這次整合哪裡不符合你的期待？」
  → 有 → 呼叫 principles-mining 更新對應 domain 標準
          呼叫 compile-personal-wop 更新個人 lens（增量）
  → 無 → 結束
```

---

### WOP skill 與個人標準並存（三選一示範）

```
任務：「幫我 review 這個 PR」

個人 lens 存在，讀入後識別：
  [code-review × writing] 凡需要把技術判斷轉化為可讀文字的任務：
    必須保留判斷的具體依據，不得為了「易讀」而稀釋精確性

識別 domain：code-review
查詢結果：
  WOP skill：code-review-wop 存在
  個人標準：.claude/personal-standards/code-review.md 存在

充分性檢查：
  ① 技術判斷（code-review 維度）→ 兩者皆覆蓋 ✓

路由：WOP skill 與個人標準並存 → 必須向 user 提出三選一

「我找到兩個可用的執行依據：
 A. 使用 code-review-wop 執行
 B. 依你的個人 code review 標準執行
 C. code-review-wop 框架 + 個人標準作為篩選層（兩者結合）
 請選擇執行路線。」

user 選 C → 衝突偵測：
  code-review-wop 框架包含「格式與命名慣例檢查」
  個人標準：「必須觸及設計層或邏輯層，不得只評論格式或命名慣例」
  → 衝突：個人標準優先，向 user 說明：
    「code-review-wop 包含格式與命名檢查，但你的個人標準將此排除。
     依個人標準優先，本次 review 跳過格式維度。確認嗎？」

user 確認 → 計畫提案：
  「我會以 code-review-wop 框架（正確性、可測試性、可維護性、設計層）
   搭配你的個人標準作為篩選層：
   （框架維度）① 正確性與邊界條件 ② 可測試性耦合點 ③ 設計層影響
   （個人標準）④ 每條意見說明對正確性/可測試性的影響
               ⑤ 語氣為觀察而非裁決
   （衝突排除）  格式與命名不列入
   要繼續嗎？」

user 確認 → 執行 → 輸出結合框架與個人標準的 review

執行後：
  「有沒有這次 review 哪裡不符合你的期待，或要加入個人標準的情況？」
  → 有 → 呼叫 principles-mining 更新 code-review 標準
          呼叫 compile-personal-wop 更新個人 lens（增量）
  → 無 → 結束
```

---

### 兩者都沒有的情況（bootstrap 示範）

```
任務：「幫我評估這個產品的設計稿好不好」

個人 lens 不存在

識別 domain：design
查詢結果：
  WOP skill：無
  個人標準：.claude/personal-standards/design.md 不存在

充分性檢查：
  ① 設計評估（design 維度）→ 無標準覆蓋 → 缺口

回應：
  「你尚未建立設計評估的個人標準。
   要先透過幾輪互動把你的設計直覺整理出來嗎？
   這份設計稿本身可以作為起點——你覺得它哪裡好、哪裡不好，
   我來幫你挖出背後的標準。」

user 同意 → 呼叫 principles-mining
  初始已標記案例來源：user 對這份設計稿的具體評價

principles-mining 完成後：
  → 將輸出存入 .claude/personal-standards/design.md
  → 呼叫 compile-personal-wop 更新個人 lens
  → 以剛建立的標準評估這份設計稿
  → 提出計畫 → user 確認 → 執行
```

---

## Lens Edges Used

- oracle-principles × intent-principles
- framing-principles × oracle-principles
- framing-principles × intent-principles
- oracle-principles × execution-principles
- completeness-principles × oracle-principles
- averaging-principles × oracle-principles
- ratchet-principles × oracle-principles
