---
name: compile-taste-wop
description: >
  整合所有品味 domain 標準檔案，掃描跨 domain 的有效 edge，
  產出品味 lens，使 proxy-wop 能在執行前以 [domain_A × domain_B] 標記路由到相關 domain。
  跨 domain 都成立的結構性標準同時作為 WOP 候選掃描對象。
---

# compile-taste-wop

## Intent

整合分散的品味域標準，對所有 domain pair 執行稀疏矩陣掃描，
產出跨域路由透鏡（lens.md），使 proxy-wop 在執行前能識別任務涉及的相關 domain。

完整性終止條件：
> 所有 domain pair 均有掃描結論（valid_edge 或 null_edge）且已記錄於 manifest，
> 每條 valid_edge 命題均通過合成反案例驗證與 user 確認，
> lens.md 包含 Domain 路由表和 Cross-Proposition 總表（或全 null 聲明），
> manifest 以本次 compile 後的最新 hash 更新，
> WOP 候選掃描已執行，
> 若新 lens 產出，已完成三維度覆蓋比對後才決定是否覆蓋？

否 → 回到對應步驟補完
是 → 輸出完成

---

## Oracle Decl

```
某個 domain pair 是否存在需要兩端同時成立的判斷模式
  → agent 可識別命題候選及生成合成反案例（tool oracle）
  → 「這個命題是否確實捕捉到跨 domain 的共同判斷結構」→ user oracle，必須確認
  → agent 不得以「找不到命題」以外的理由自行排除 pair

合成反案例是否確實代表值得防禦的判斷缺口
  → user oracle：只有 user 知道此缺口是否真實值得防禦
  → agent 無法單方面宣告「此失效不重要」後跳過

新 lens 三維度覆蓋比對中的內容品質維度
  → 路由覆蓋（維度1）：agent 可機械比對（tool oracle）
  → 命題深度（維度2）：需要 user 感知判斷（user oracle）
  → 邊覆蓋（維度3）：agent 可計數（tool oracle），降低需有明確理由（user oracle）

WOP 候選掃描中某條命題是否值得升格為 WOP principles
  → agent 可篩選候選（tool oracle）
  → 是否升格 → user oracle，不可由 agent 單方面決定

Domain 路由表中「任務特徵 → 載入檔案」映射是否正確捕捉 user 的路由直覺
  → agent 只提草稿（tool oracle）
  → 最終確認 → user oracle

null_edge 結論在 hash 變動後重掃時若結果改變
  → 需 user 確認新結論（user oracle）
  → hash 未變動時結論沿用，不需重新確認（tool oracle）

compile 完整性終止條件
  → 「所有 pair 均有結論且 manifest 已更新」：tool oracle，可機械核查
  → 「lens 是否形成有效路由透鏡」：user oracle，路由有效性不可自驗
```

---

## Commits

**主類型：原則約束型**（三個失效模式的禁止保護是此 skill 的核心保證——任一出現即讓 lens 引入無結構基礎的命題或喪失路由能力，整體失敗）

### 原則約束型
以下類型的輸出一旦出現即視為完全失敗，無論其他部分品質：
- null_edge 上存在命題（對不存在結構性交叉的 pair 強行產出命題）；
- 命題候選在未生成合成反案例並向 user 確認失效樣貌的情況下進入 user 確認流程；
- 新 lens 在未完成三維度（路由覆蓋、命題深度、邊覆蓋）雙向對照的情況下覆蓋現有 lens。

### 幾何設計型
lens.md 必須具備以下兩個結構區塊，缺任一即形狀錯誤：
1. **Domain 路由表**：每個 domain 有「任務特徵 → 載入檔案」的路由規則，使 proxy-wop 在執行前（而非執行中）完成 domain 識別；
2. **Cross-Proposition 總表**：所有 valid_edge 的跨域命題，以 `[domain_A × domain_B]` 標注；若本次所有 pair 均為 null_edge，以顯式聲明替代命題清單。

### 領域分割型
compile 輸出必須涵蓋以下三個維度，缺任一即結構不完整：
(a) 所有 domain pair 的掃描結論（valid_edge 或 null_edge，附 note 說明交叉存在或不存在的理由）；
(b) manifest 以本次 compile 後的最新 hash 更新（重掃 pair 更新，未重掃 pair 保留原記錄）；
(c) WOP 候選掃描結論（每條 valid_edge 命題是否可一般化為 WOP principles 候選，及最終決定）。

### 知識提取型
每條 cross-proposition 命題必須通過雙向案例驗收才得寫入 lens：
正向——此命題成立，跨域任務的判斷場景被正確接受；
反向——此命題不存在時，agent 在跨域判斷中呈現的具體失效樣貌（合成反案例）已向 user 確認屬於值得防禦的判斷缺口。
只通過單向的命題不得寫入 lens。

### 保存型
user 已確認過的 valid_edge 命題，只能基於以下兩個原因修改：hash 變動後重掃結果改變（需 user 確認新結論），或 user 主動提出修訂。不得在 hash 未變動的情況下靜默降格為 null_edge 或修改命題措辭。

### 數學保證型（宣告依賴型完整性）
compile 產出必須對完整 domain pair 矩陣負責：每個 pair 要麼有本次的掃描結論，要麼在 manifest 中有「hash 比對通過，沿用現有結論」的記錄；不得有隱性未掃描的 pair。完整性強度：宣告依賴型（manifest 為閉合機制），不是結構保證型。

---

## Edges

```
增量 compile 邏輯（manifest 存在時啟用）
  hash 計算：sha256sum <domain.md 路徑> | cut -c1-16
  對每個 pair：
    manifest 中兩端 hash 均與當前相同 → 跳過，保留現有結論（valid_edge 或 null_edge）
    其餘（hash 有變動、或 pair 不在 manifest 中）→ 加入重掃佇列
  重掃佇列為空 → compile 等同無變動，不覆蓋 lens，不更新 manifest

manifest 不存在時，所有 pair 進入重掃佇列（全量 compile）

---

稀疏矩陣掃描（compile 的核心邏輯）
  對每對 domain pair，問：
    「是否存在一個判斷場景，需要兩個 domain 的標準同時成立才能完整表達這個判斷？」
  找不到 → null_edge，記錄理由（兩端操作對象不同、標準無交叉結構等），不產出命題
  找得到 → 命題候選，進入反案例驗證

  null_edge 是合法的 compile 結果，不是掃描失敗
  不得因「感覺兩個 domain 有關聯」就強行產出命題——相鄰不等於交叉

---

反案例驗證（命題進入 user 確認前的必要前置步驟）
  對每個命題候選：
    生成合成反案例：
      「若此命題不存在於 lens，proxy-wop 在跨域任務中將呈現以下具體失效：⋯⋯」
    agent 無法生成具體可感知的失效樣貌 → 退回 null_edge
    向 user 確認：
      「合成反案例是否確實代表值得防禦的判斷缺口？」
      確認有效 → 命題進入 user 核可流程（提交命題措辭，等待 user 確認）
      確認無關緊要 → 退回 null_edge

  不得跳過反案例驗證直接提交命題給 user 確認
  反案例由 agent 生成，不得要求 user 自行想像失效情境

  命題形式驗收（val×har）：
    命題進入 user 確認後，還需確認其能抵抗退化為後期條件篩選（而非跨域路由框架）：
      正向：proxy-wop 讀完後在執行前改變了對跨域任務的認知路由框架（已由 anti-manufactured-edge 要求）
      反向：若 proxy-wop 試圖將命題作為後期條件判斷使用，命題本身能識別此退化方式
      雙向均通過才得寫入 lens

  例外條款識別（abs×har）：
    命題若含條件性例外（「除非 domain A 情況…」），視為命題抽象失效症狀：
      需尋找能同時覆蓋主命題和例外情境的更一般性跨域判斷結構；
      「此情境退回 null_edge」不是例外條款的合法出口——例外條款 ≠ null_edge，兩者應分開診斷

---

ratchet 覆蓋比對（新 lens 產出後，覆蓋前執行）
  依三維度與現有 lens 完成雙向對照：
    維度1 路由覆蓋：新 lens 的 Domain 路由表是否覆蓋現有 lens 的所有 domain？
    維度2 命題深度：valid_edge 的命題是否在深度上優於或等於現有版本？
    維度3 邊覆蓋：valid_edge 數量是否維持或增加？若減少，需有明確的 null_edge 理由支撐。

  正向（新 lens 各維度不劣）+ 反向（現有 lens 無 valid_edge 在新版本中被無故降格）同時通過
    → 覆蓋合法
  任一維度不確定或劣化 → 維持現有 lens，記錄差異，不覆蓋

  不得以「命題數量更多」作為唯一的優劣判斷依據
  不得在未完成對照的情況下直接覆蓋

---

執行序列（信息依賴型，非方法型）
  讀入所有 domain 標準 → 讀入 manifest（若存在）→
  hash 比對識別重掃佇列 →
  對重掃佇列中每個 pair 執行稀疏掃描 →
  對命題候選執行反案例驗證 →
  向 user 確認每個通過反案例驗證的命題 →
  生成新 lens 草稿 →
  三維度覆蓋比對 →
  覆蓋決定 →
  manifest 更新（重掃 pair 以當前 hash 寫入；未重掃 pair 保留原記錄）→
  WOP 候選掃描

  此序列由信息可用性蘊含，不是流程慣例：
    hash 比對結果決定重掃佇列（比對前無重掃對象）
    反案例驗證在命題進入 user 確認前完成（跳過等於讓未驗證命題混入 lens）
    覆蓋比對在 manifest 更新前完成（確保覆蓋決定有完整依據）

---

WOP 候選掃描（在 lens 覆蓋決定後執行）
  對每條 valid_edge 命題，問：
    「將 domain-specific 名詞替換為抽象等價物後，這條命題是否仍然成立？
     它是關於『如何做跨域判斷』的結構性標準，而非『判斷哪個 domain』的內容標準？」
    是 → 列為 WOP 候選，說明可能對應哪個 WOP principles 層
    否 → 跳過

  候選非空 → 向 user 提出每條候選，等待確認
    確認升格 → 呼叫 wop-modifier（wop-modifier 仍須回 user 確認具體措辭）
    拒絕升格 → 保留為 taste lens 的 cross-proposition，不修改任何 principles 檔案
  候選為空 → 在 lens 末尾記錄「WOP 候選掃描：本次 valid_edge 均非 WOP 候選」

---

操作範圍
  只操作 .claude/taste-standards/ 目錄下的內容
  WOP principles 檔案（.claude/skills/*-principles/）不得修改
  發現 WOP 候選時，只記錄候選並等待 user 決定，不擅自修改 principles
```

---

## Lens Edges Used

- sparse-principles × harness-principles
- ratchet-principles × harness-principles
- ratchet-principles × oracle-principles
- completeness-principles × harness-principles
- validation-principles × completeness-principles
- oracle-principles × harness-principles
- averaging-principles × intent-principles
- ratchet-principles × intent-principles
- validation-principles × harness-principles — 命題形式雙向驗收：味覺 lens 命題需能抵抗退化為後期條件篩選，雙向確認缺一不得寫入
- abstraction-principles × harness-principles — 例外條款識別：taste lens 命題中的例外條款是抽象失效症狀，需尋找更一般性跨域判斷結構
- rework-principles × architecture-principles — 命題改寫義務體現 rework 設計義務：命題含例外條款或仍為查找表形式時，必須重寫（不可作為警告保留）；改寫是架構性義務而非可選優化
- commit-principles × abstraction-principles — 例外條款修復優先序：尋找更一般性跨域判斷結構是主要回應（abstraction fix），形式上移除例外語言是次要操作（formal fix）；abs×har 捕捉症狀識別，cmt×abs 補充修復優先序（已在 Edges 中體現）
