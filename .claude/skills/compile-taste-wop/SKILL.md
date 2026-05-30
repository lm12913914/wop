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

**架構類型：Sequential Chain（順序鏈型）**

---

### Commit 1：Domain 載入 + 現有 Lens 讀取 + Hash 比對 + 重掃佇列識別

**intent**：讀取所有外部資訊（domain 標準檔案、現有 lens.md、manifest），計算 hash，識別哪些 domain pair 需重掃，形成重掃佇列。若佇列為空，chain 在此終止，不進入任何後續步驟。

**edges**：
- 所有外部檔案讀取只發生在此 commit，後續 commit 均只消費 output-compression
- hash 計算：`sha256sum <domain.md 路徑> | cut -c1-16`
- manifest 存在時：對每個 pair，manifest 中兩端 hash 均與當前相同 → 跳過，保留現有結論（valid_edge 或 null_edge）；其餘（hash 有變動、或 pair 不在 manifest 中）→ 加入重掃佇列
- manifest 不存在時：所有 pair 進入重掃佇列（全量 compile）
- null_edge 記錄在 manifest 中的 pair：若該 pair 的相關 domain hash 未變動，不重掃；若變動，重入佇列
- 重掃佇列為空時：輸出「無需重掃，chain 終止」後停止，不覆蓋 lens，不更新 manifest，不進入 Commit 2
- 現有 lens.md 不存在時：valid_edge 清單標記為 empty，domain 列表標記為 empty
- 操作範圍只限 `.claude/taste-standards/` 目錄下的 domain 標準檔案

**oracle**：domain 檔案的目錄結構是否完整（是否有 domain 因命名或路徑差異未被讀入）→ agent 只能按目錄結構讀取，無法感知 user 認為應存在但未建立的 domain

**validation**：
- 正向：重掃佇列非空，且佇列中每個 pair 均有明確的重掃觸發理由（hash 變動或首次出現）；現有 lens 狀態已壓縮進 output-compression
- 反向：若佇列非空但觸發理由模糊 → 拒絕；若佇列為空但仍繼續執行後續步驟 → 拒絕；若現有 lens 狀態未納入 output-compression → 拒絕

**completeness-termination**：所有 domain pair 均已與 manifest 完成 hash 比對、重掃佇列已完整識別（包含新 pair）、現有 lens 狀態已壓縮進 output-compression、「佇列空則終止」閘門已執行，是否成立？

**output-compression**：
```
重掃佇列：[(domainA×domainB: 觸發理由), ...]
現有 lens valid_edge 清單：[edge_id: "domainA×domainB → 命題一句話", ...]（或 empty）
現有 lens domain 列表：[domain_name, ...]（或 empty）
Domain 清單：[d1, d2, ...]
Manifest snapshot：[pair_id: last_hash_short+last_result, ...]
```
合計 ≤ 200 字

**context-requirements**：N/A（chain 起點，所有資訊從外部檔案直接讀取）

---

### Commit 2：稀疏矩陣掃描（命題候選識別）

**intent**：重掃佇列中每個 pair 均有掃描結論（valid_edge 命題候選，或 null_edge 附具體不交叉理由），且 null_edge 結論非感覺判斷。

**edges**：
- 掃描對象僅為 Commit 1 佇列中的 pair，不擴展至非佇列 pair
- 對每個重掃 pair，問：「是否存在一個判斷場景，需要兩個 domain 的標準同時成立才能完整表達這個判斷？」
- 找不到 → null_edge，記錄具體不交叉結構理由（兩端操作對象不同、標準無交叉結構等）；「感覺不相關」不構成合法 null_edge 理由
- 感知關聯性不構成 valid_edge 候選充分條件——相鄰不等於交叉；候選需能描述「A 域某性質改變 B 域執行決策」的具體機制
- null_edge 是合法的掃描結論，不是掃描失敗
- 此 commit 只產出候選，不執行反案例驗證（反案例驗證屬 Commit 3）
- agent 不得以「找不到命題」以外的理由自行排除 pair
- 例外條款視為抽象失效症狀：若需追加例外才能覆蓋某 pair，尋找更一般性跨域結構；「退回 null_edge」不是例外條款的合法出口

**oracle**：某 pair 的命題候選措辭是否正確捕捉到跨 domain 的共同判斷結構 → 此屬 Commit 3 的 user oracle，Commit 2 只識別候選存在性

**validation**：
- 正向：重掃佇列中每個 pair 均有結論標記（valid_edge 命題候選或 null_edge 附理由），null_edge 理由為兩端標準不交叉的具體說明
- 反向：若任何 pair 的 null_edge 理由僅為「感覺不相關」或「相鄰但不確定」→ 拒絕；若 valid_edge 候選只描述相鄰關係而無具體交叉機制 → 拒絕

**completeness-termination**：重掃佇列中所有 pair 均有「命題候選」或「null_edge 附具體不交叉理由」的掃描結論，且無任何 pair 因非掃描理由被排除，是否成立？

**output-compression**：`命題候選：[pair_A×pair_B: 候選描述, ...] 共P條；null_edge：[pair_C×pair_D: 理由, ...] 共Q條`

**context-requirements**：從 Commit 1 output-compression 取：重掃佇列 pair 清單（含各 pair 觸發理由）、Domain 清單（供掃描時參照 domain 邊界）

---

### Commit 3：反案例驗證與 User 命題確認

**intent**：每條命題候選均通過合成反案例生成並經 user 確認值得防禦，且命題措辭經 user 明確確認，每條 valid_edge 通過雙向形式驗收（正向路由改變 + 反向退化識別）；無法生成具體失效樣貌的候選退回 null_edge。

**edges**：
- 反案例驗證是命題進入 user 確認前的強制前置步驟，此順序不可顛倒
- 合成反案例格式：「若此命題不存在於 lens，proxy-wop 在執行 [具體情境] 時將呈現以下具體失效：……」
- agent 無法生成具體可感知的失效樣貌 → 退回 null_edge，附理由，不進入 user 確認
- 雙向形式驗收（agent 自行執行，在進入 user 確認前完成）：
  - 正向：讀完後能在執行前改變 proxy-wop 的跨域任務認知路由框架
  - 反向：命題本身能識別退化為後期條件篩選的使用方式
  - 兩者缺一不得進入 user 確認
- User 確認點（逐一，不合併）：① 合成反案例是否值得防禦；② 命題措辭是否正確捕捉跨域判斷結構
- 命題若含條件性例外（「除非 domain A 情況……」），視為命題抽象失效症狀，需尋找更一般性跨域判斷結構；「退回 null_edge」不是例外條款的合法出口
- user 已確認的 valid_edge 命題，只能基於兩個原因修改：hash 變動後重掃結果改變（需 user 確認新結論），或 user 主動提出修訂——不得在 hash 未變動時靜默降格或靜默修改措辭

**oracle**：
- 合成反案例是否確實代表值得防禦的判斷缺口 → user oracle
- 命題措辭是否正確捕捉跨 domain 的共同判斷結構 → user oracle
- Domain 路由表映射是否正確捕捉 user 的路由直覺 → agent 草稿，user 最終確認

**validation**：
- 正向：每條進入 valid_edge 集合的命題均有完整路徑記錄：反案例生成 → user 確認值得防禦 → 雙向形式驗收通過 → user 確認命題措辭
- 反向：若任何命題跳過反案例驗證直接進入 user 確認 → 拒絕；若雙向驗收任一方向未通過仍進入確認 → 拒絕；若合併多個命題為單一確認點 → 拒絕

**completeness-termination**：所有命題候選均已完成反案例驗證、無法生成反案例者已退回 null_edge、通過驗證者均完成雙向形式驗收、user 已逐一完成兩個確認點，是否成立？

**output-compression**：
```
confirmed valid_edges：[pair_A×pair_B: 命題（已 user 確認）, ...] 共V條
退回 null_edge（原候選）：[pair_C×pair_D: 退回理由, ...] 共R條
Domain 路由表草稿：[domain_name: [relevant_edge_ids], ...]（已 user 確認映射）
```
合計 ≤ 200 字

**context-requirements**：從 Commit 2 output-compression 取：命題候選清單（pair 名稱 + 候選描述）、null_edge 結論；從 Commit 1 output-compression 取：Domain 清單（供生成反案例時參照 domain 操作語境）

---

### Commit 4：Lens 草稿生成、三維度覆蓋比對與 Manifest 更新

**intent**：以上游 output-compression 為唯一依據，生成新 lens 草稿，執行三維度覆蓋比對，由 user 決定是否覆蓋現有 lens；確認覆蓋後部分寫入 manifest 更新（只更新重掃 pair 記錄）。

**edges**：
- **此 commit 執行期間不得讀取任何外部檔案；所有判斷依據只來自上游 output-compression**（現有 lens 狀態來自 Commit 1 output-compression，不得臨時讀取 lens.md 檔案）
- lens.md 必須具備兩個結構區塊：
  1. **Domain 路由表**：每個 domain 有「任務特徵 → 載入檔案」映射，使 proxy-wop 在執行前（而非執行中）完成 domain 識別
  2. **Cross-Proposition 總表**：所有 valid_edge 命題以 `[domain_A × domain_B]` 標注列出；若本次所有 pair 均為 null_edge，以顯式聲明替代命題清單，不得空白省略
- 三維度覆蓋比對（使用 Commit 1 壓縮的現有 lens 狀態）：
  - 維度1 路由覆蓋：新 lens domain 列表 vs 現有 lens domain 列表，差集識別 → tool oracle
  - 維度2 命題深度：新 confirmed valid_edges 命題品質 vs 現有 valid_edges → user oracle
  - 維度3 邊覆蓋：新 valid_edge 集合 vs 現有 valid_edge 集合 → tool oracle（但降低需 user 確認理由）
- 覆蓋合法條件：正向（新 lens 各維度不劣）+ 反向（現有 lens 無 valid_edge 被無故降格）同時通過
- 任一維度不確定或劣化 → 維持現有 lens，記錄差異，不覆蓋
- 三維度比對結論提交 user 確認後才執行覆蓋；user 拒絕則不寫入，保留現有 lens
- 不得以「命題數量更多」作為唯一優劣判斷依據
- manifest 更新：重掃 pair 以當前 hash 寫入；未重掃 pair 保留原記錄（禁止整體覆寫 manifest）
- 完整性保證依賴 manifest 作為閉合機制，屬宣告依賴型，不得宣稱更強的結構保證

**oracle**：
- 三維度覆蓋比對中，命題深度（維度2）的「優於或等於」需 user 感知判斷
- 新 lens 是否形成有效路由透鏡（覆蓋現有）→ user oracle
- 邊覆蓋若降低，null_edge 理由是否充分支撐降低 → user 判斷

**validation**：
- 正向：lens.md 包含 Domain 路由表 + Cross-Proposition 總表（或全 null 顯式聲明）；三維度覆蓋比對已完成並記錄結論，且比對依據全來自上游 output-compression；覆蓋決定由 user 確認；manifest 已部分更新（重掃 pair 新 hash，未重掃 pair 保留）
- 反向：若 lens.md 缺少兩個結構區塊之一 → 拒絕；若 commit 執行期間讀取了任何外部檔案 → 拒絕；若覆蓋決定在三維度比對前作出或由 agent 自行決定 → 拒絕；若 manifest 整體覆寫（未重掃 pair 原記錄消失）→ 拒絕

**completeness-termination**：lens 草稿已生成並包含兩個結構區塊、三維度覆蓋比對已完成且比對依據全為上游 output-compression（無外部檔案讀取）、user 已確認覆蓋決定、manifest 已部分更新（只含重掃 pair 新記錄），是否成立？

**output-compression**：
```
lens 覆蓋決定：覆蓋/維持（user 確認）
新 lens valid_edge 數：V；null_edge 數：M
manifest 更新 pair 數：K；沿用 pair 數：J
三維度摘要：路由差集 [domains]；新增邊 [edges]；消失邊 [edges]
```
合計 ≤ 150 字

**context-requirements**：
- 從 Commit 1 output-compression 取：**現有 lens 狀態（valid_edge 清單 + domain 列表）**（供三維度覆蓋比對）、Manifest snapshot（供部分更新計算）、重掃佇列（確認更新範圍邊界）、Domain 清單
- 從 Commit 3 output-compression 取：confirmed valid_edges（含 Domain 路由表草稿）
- 從 Commit 2 output-compression 取：null_edge 結論（供 lens null 區塊填入）

---

### Commit 5：WOP 候選掃描

**intent**：每條 valid_edge 命題均已完成 WOP 候選評估（可一般化為 WOP principles 候選，或非候選），候選非空時 user 已確認每條候選的升格決定，結論已記錄於 lens 末尾；WOP principles 檔案在 user 確認前絕對不得修改。

**edges**：
- 對每條 valid_edge 命題，問：「將 domain-specific 名詞替換為抽象等價物後，這條命題是否仍然成立？它是關於『如何做跨域判斷』的結構性標準，而非『判斷哪個 domain』的內容標準？」
  - 是 → 列為 WOP 候選，說明可能對應哪個 WOP principles 層
  - 否 → 跳過
- 候選非空 → 向 user 提出每條候選，等待確認
  - 確認升格 → 呼叫 wop-modifier（wop-modifier 仍須回 user 確認具體措辭）
  - 拒絕升格 → 保留為 taste lens 的 cross-proposition，不修改任何 principles 檔案
- 候選為空 → 在 lens 末尾記錄「WOP 候選掃描：本次 valid_edge 均非 WOP 候選」
- 若本次無 confirmed valid_edges（全 null），此 commit 仍執行，輸出空候選清單，不跳過
- WOP principles 檔案（`.claude/skills/*-principles/`）不得修改——發現候選只記錄並等待 user 決定

**oracle**：某條命題是否值得升格為 WOP principles → agent 可篩選候選，是否升格屬 user oracle，不可由 agent 單方面決定

**validation**：
- 正向：所有 confirmed valid_edges 均已檢查 WOP 候選條件；候選清單已提交 user 確認；user 的升格決定已記錄；lens 末尾有 WOP 候選掃描結論記錄
- 反向：若 agent 自行修改任何 WOP principles 檔案 → 拒絕；若跳過此 commit（理由為「無 valid_edge」）→ 拒絕；若候選存在但未向 user 確認即自行決定 → 拒絕

**completeness-termination**：所有 confirmed valid_edges 均已完成 WOP 候選評估、候選非空時 user 升格決定已記錄、lens 末尾有掃描結論、無任何 WOP principles 檔案被修改，是否成立？

**output-compression**：N/A（chain 終點；所有結構性輸出已在 Commit 4 寫入 lens.md 與 manifest；WOP 候選決定記錄於 lens 末尾）

**context-requirements**：
- 從 Commit 4 output-compression 取：lens 覆蓋決定、新 lens valid_edge 數
- 從 Commit 3 output-compression 取：confirmed valid_edges（含完整命題，供 WOP 條件檢查）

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

