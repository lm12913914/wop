---
name: compile-taste-wop
description: >
  整合所有品味 domain 標準檔案，掃描跨 domain 的有效 edge，
  產出品味 lens，使 proxy-wop 能在執行前以 [domain_A × domain_B] 標記路由到相關 domain。
  跨 domain 都成立的結構性標準同時作為 WOP 候選掃描對象。
---

# compile-taste-wop

## 引用

讀入 `.claude/taste-standards/` 目錄下所有 `{domain}.md` 檔案（排除 `lens.md`）

若存在 `.claude/taste-standards/.lens-manifest.json`，讀入（不存在則視為首次全量 compile）

---

## Intent

整合所有品味 domain 標準，掃描 domain 之間的有效 cross-proposition，
產出品味 lens，使 proxy-wop 在執行前能識別哪些 domain 標準與任務相關，
並浮現跨 domain 都成立的結構性邊界（潛在 WOP 候選）。

完整性終止條件：
所有 domain pair 均已掃描，user 已確認所有 cross-proposition，
品味 lens 已更新，manifest 已同步，WOP 候選掃描已完成。

---

## Oracle Decl

```
所有品味 domain 標準檔案的完整內容
  → 依引用欄位的讀取流程取得

每個 cross-proposition 是否真正捕捉到跨 domain 的共同判斷結構
  → 只有 user 能判斷「這是跨 domain 共同標準」而非「兩個 domain 碰巧相鄰」
  → 每個 cross-proposition 候選必須在納入 lens 前回 user 確認

cross-proposition 是否可作為 WOP 候選
  → agent 先篩選（去除 domain-specific 名詞後是否仍成立）→ tool oracle
  → 要不要提升 → user oracle，必須回 user 確認
```

---

## Edges

```
增量 compile 邏輯（manifest 存在時啟用）
  → hash 計算方式：sha256sum <domain 檔案路徑> | cut -c1-16
  → 對每個 valid_edge：若 manifest 中兩端 hash 均與當前相同 → 跳過，直接保留現有 proposition
  → 對每個 null_edge：若 manifest 中兩端 hash 均與當前相同 → 跳過（維持 null）
  → 其餘所有 pair（hash 有變動、或不在 manifest 中）→ 加入重新掃描佇列
  → 重新掃描佇列為空時，compile 無變動，不需產出新 lens

domain 標準被刪除時
  → manifest 中涉及已不存在 domain 的所有 edge 記錄必須清除
  → 品味 lens 中對應 proposition 必須移除

manifest 不存在時，所有 pair 進入掃描佇列（全量 compile）

compile 是稀疏矩陣掃描，不是全量展開
  → 對每對 domain 標準問：是否存在一個判斷模式，需要兩個 domain 的標準同時成立才能完整表達？
  → 找不到 → null edge，記錄為 null edge，不產出 proposition
  → 找得到 → valid edge，產出 cross-proposition 候選

不得為 null edge 強行產出 proposition

cross-proposition 的格式
  → [domain_A × domain_B] 觸發條件描述：判斷模式描述
  → 觸發條件必須說明「什麼類型的任務會同時涉及這兩個 domain」
    使 proxy-wop 能在 runtime routing 中判斷是否載入這兩個 domain 的標準

cross-proposition 候選來自正面標準唯一性語料（domain 標準通常只包含正面判斷，無反面案例）
  → 向 user 提交確認前，必須為每條候選生成合成反案例
  → 合成反案例格式：「若違反此 cross-proposition，任務輸出將呈現以下具體樣貌：⋯⋯」
  → 向 user 確認該樣貌是否確實感覺不對/不好
  → user 確認「合成反案例確實不好」→ 該候選才進入 user 確認流程
  → 合成反案例被 user 確認為可接受，或 agent 無法生成具體可感知的反案例 → 標記「待驗證」，不納入 lens

user 確認每個 cross-proposition 後，執行 WOP 候選掃描
  → 對每條 cross-proposition：
     「將兩個 domain 的具體名詞替換為抽象等價物後，這條標準是否仍然成立？
      它是關於『如何評判』的結構性標準，而非『評判什麼』的內容標準？」
     是 → 列為 WOP 候選，向 user 提出每條候選並等待確認
          確認後 → 呼叫 wop-modifier 補入對應 principles
     否 → 跳過（domain-specific 跨 domain 標準，留在品味 lens）

品味 lens 的 routing 功能是 proxy-wop 執行前的 domain 枚舉要求
  → 讀入品味 lens 使 proxy-wop 在執行前能識別所有相關 domain，而非執行中途才發現
  → 查找表式品味 lens 讓 routing 在執行途中才發生，違反 averaging-principles 的枚舉優先要求

lens 覆蓋是固化操作（solidify-principles），ratchet 的雙向比對在此完全適用
  → 比對維度（routing 覆蓋範圍、命題深度、edge 覆蓋範圍）必須在覆蓋前顯式確認
  → 不得以整體印象取代維度化比對；「命題數量更多」不等於「更好的 lens」
  → current_lens 在比對維度上明確優於現有 lens → 覆蓋
  → 平手、無法判斷、或現有 lens 更好 → 維持現有 lens，記錄差異
  → 不得在未完成對照的情況下直接覆蓋

compile 完成後
  → 覆蓋 .claude/taste-standards/lens.md
  → 更新 .claude/taste-standards/.lens-manifest.json：
      重新掃描的 pair → 以當前 hash 寫入（valid_edge 或 null_edge）
      未掃描的 pair → 保持 manifest 中原有記錄不變
```

---

## Validate

```
品味 lens 通過 routing 測試？
  移除任何一條 cross-proposition，proxy-wop 對該類型任務的 domain 識別改變
  → 否（移除後 routing 不變）→ 該 proposition 對路由無貢獻，移除或改寫

品味 lens 的觸發條件通過具體性測試？
  改寫成抽象「此任務跨兩個 domain」後意義不變
  → 不改變 → 觸發條件未捕捉到具體的跨 domain 場景，重寫

每個 cross-proposition 需要兩個 domain 的標準同時成立才能完整表達？
  → 否 → 屬於單一 domain，移除或改寫

每個 cross-proposition 的觸發條件是否說明了「什麼任務同時涉及這兩個 domain」？
  → 否 → 補充觸發條件，否則 proxy-wop 無法用於 routing

所有 null edge 已記錄？

每條 cross-proposition 候選是否已生成合成反案例，並向 user 確認反案例確實感覺不對？

所有 cross-proposition 已通過 user 確認才納入 lens？

WOP 候選掃描已完成？

lens 覆蓋前是否依三個比對維度（routing 覆蓋範圍、命題深度、edge 覆蓋範圍）完成對照？

覆蓋前的 ratchet 比對是否為雙向（正向：current_lens 各維度有明確依據優於現有；反向：現有 lens 的有效命題均在 current_lens 中得到覆蓋或有明確排除理由）？
  → 否 → 補完雙向比對再決定是否覆蓋

manifest 已以本次 compile 後的最新 hash 更新？

品味 lens 的 cross-proposition 覆蓋是否被標示為枚舉依賴型完整，並說明了可能系統性遺漏的 cross-proposition 類型？
```

---

## 完整性終止條件

> 所有 domain pair 均已掃描，user 已確認所有 cross-proposition，
> 品味 lens 已更新，WOP 候選掃描已完成？

否 → 繼續
是 → compile 完畢，回報更新摘要（新增 / 修改 / 移除的 proposition 數量）

---

## Lens Edges Used

- sparse-principles × intent-principles
- completeness-principles × oracle-principles
- completeness-principles × harness-principles
- ratchet-principles × oracle-principles
- ratchet-principles × solidify-principles
- oracle-principles × harness-principles
- harness-principles × framing-principles
- averaging-principles × harness-principles
- validation-principles × ratchet-principles
- validation-principles × completeness-principles
- validation-principles × oracle-principles
