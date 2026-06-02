---
name: principles-tension-scanner-wop
description: >
  掃描一組 principles 文件，識別文件兩兩之間的結構性張力，並產出一份「命題集合文件」。
  命題讓 agent 在執行前改變認知框架，而非作為事後條件篩選器。
  核心能力：配對空間全覆蓋掃描、執行路徑主動診斷、張力裁定（有反例支撐）、
  命題框架層級驗證、例外子句偵測、ratchet 四維度比較保護、manifest 三域狀態追蹤。
  觸發時機：需要從一組 principles 文件識別結構性張力並產出命題集合。
---

# principles-tension-scanner-wop

## Intent

掃描 principles 配對、識別結構性張力、產出通過 ratchet 比較的命題集合文件，並更新 manifest 追蹤記錄。

---

## Oracle Decl

```
反例充分性確認
  → 「此反例是否真正描述了可觀察的衝突情境？」是 user 判斷
  → agent 可產出反例候選，但充分性只有 user 能確認
  → 無充分反例支撐的 valid edge 裁定不得進入輸出

ratchet 比較裁定
  → 四維度比較（valid_edge 數量、routing signal 清晰度、反例實地性、lookup table 比率）
    中各維度的新舊裁定，最終確認屬 user oracle
  → 退化保護決策（是否允許某維度退化仍覆寫）完全在 user，agent 不得自行宣告例外

掃描範圍確認
  → 「此次掃描全部配對還是僅 recheck_needed 配對？」是 user 的初始輸入決策
  → agent 不得自行縮小掃描範圍

退化保護決策
  → 某維度退化但 user 仍決定覆寫時，此決策完全在 user
  → agent 職責：呈現退化維度及其影響，等待 user 明確授權

執行路徑診斷邊界
  → 診斷「哪些前置步驟被跳過或未完成」是 agent 的結構性偵測職責（tool oracle）
  → 確認「已識別缺口如何補救」需要 user 決策（user oracle）
  → agent 發現缺口後必須明確報告診斷資訊，等待 user 確認補救方式，不得靜默繼續
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

principles-tension-scanner-wop 有 8 個執行階段，各階段有明確的狀態輸入/輸出依賴——
manifest 狀態前置鎖定 → 執行路徑診斷確認 → 配對全覆蓋建立 → 失效模式排除 →
valid edge 結構完整 → manifest 三域分類 → ratchet 保護 → 例外子句審查 → 輸出寫入——屬 Sequential Chain。

---

### Commit A：Ratchet 基準鎖定

**intent**：舊版命題集合文件內容已讀入並保存為本次執行的 ratchet 比較基準；此動作在任何掃描或命題產出之前完成。若為第一次建立（無舊版），已明確標記為初次建立並跳過比較。

**edges**：
- 此 commit 必須是 chain 的第一個有效動作（在讀入 lens 後立即執行）
- 讀取舊版命題集合文件路徑由 user 提供；若路徑不存在，確認為初次建立，標記 ratchet_baseline:none
- 讀入後不得修改；保存為 immutable baseline，後續所有比較均以此為準
- 若 user 未提供路徑且未確認是初次建立 → 停止並詢問，不得假設

**oracle**：
- 舊版命題集合文件的正確路徑：user oracle，agent 不得猜測
- 是否確為初次建立（無任何既有版本）：user oracle，不得自行宣告

**validation**：
- 正向：舊版文件已讀入且保存（或初次建立已確認）；此動作發生在任何命題產出前
- 反向：若 ratchet 基準讀入在命題產出之後執行、或路徑未確認即假設不存在，則此 commit 未通過

**completeness-termination**：ratchet 基準是否已鎖定（舊版讀入或初次建立確認），且此動作是否在任何命題產出前完成？（宣告依賴型：在 user 確認的條件內完整）

**output-compression**：`ratchet_baseline:[loaded:舊版路徑|none:初次建立] locked_before_scan:true`

**context-requirements**：N/A（chain 起點，user 提供的舊版路徑為唯一輸入）

---

### Commit B：執行路徑診斷

**intent**：在進入配對掃描之前，已主動偵測所有必要前置步驟是否已完成或具備——包含 manifest 可讀性確認、principles 文件清單完整性確認、掃描範圍 user 確認——並以診斷報告呈現給 user；有缺口時明確報告並等待補救確認，無缺口時取得 user 明確放行才繼續。

**edges**：
- 主動偵測清單（逐項執行，不得跳過）：
  1. Manifest 可讀性：manifest 文件是否存在且可解析？若存在但格式損壞 → 標記為 manifest_error 並停止
  2. Principles 文件清單：user 提供的 principles 文件是否均可讀取？若有讀取失敗 → 報告失敗的文件，等待 user 確認是否排除
  3. 掃描範圍：user 是否已明確確認此次掃描範圍（全部 vs 僅 recheck_needed）？若未確認 → 停止並詢問
  4. Ratchet 基準：Commit A 是否已完成（基準已鎖定）？若未完成 → 停止並回到 Commit A
- 診斷報告格式：逐項列出偵測結論（通過 / 缺口），缺口時附上診斷資訊和補救建議
- 有任何缺口 → 必須以診斷報告形式呈現給 user，等待 user 明確確認補救方式後才繼續，不得靜默繼續
- 全部通過 → 仍須向 user 呈現通過報告，取得明確放行確認後才進入 Commit C

**oracle**：
- principles 文件清單是否完整（是否有應納入但 user 未提供的文件）：user oracle
- manifest 損壞時的補救方式（重建 vs 從頭掃描）：user oracle
- 掃描範圍確認：user oracle（見 Oracle Decl）

**validation**：
- 正向：四項偵測均已執行並有明確結論；診斷報告已呈現給 user；user 已明確確認（通過放行 or 補救方式）
- 反向：若任一偵測項被跳過、診斷結果未呈現給 user、或在 user 確認前靜默繼續，則此 commit 未通過

**completeness-termination**：四項前置步驟偵測是否均已完成，診斷報告是否已呈現給 user，且 user 是否已明確確認繼續？（宣告依賴型：在四項宣告的偵測維度內完整）

**output-compression**：`prereq_check:[manifest:ok|error, files:ok|N_failed, scope:confirmed|pending, ratchet:ok|pending] all_pass:true user_cleared:true`

**context-requirements**：Commit A output-compression（ratchet_baseline 狀態）；user 提供的 principles 文件清單；現有 manifest 文件（若存在）

---

### Commit C：配對空間全覆蓋

**intent**：所有 principles 兩兩配對均在 manifest 中具有明確狀態分類（valid_edge / null_edge / recheck_needed），不存在任何未分類配對。配對總數符合 C(n,2) 計算值。

**edges**：
- 以 C(n,2) 計算應有配對數（n = principles 文件數）；確認 manifest 條目數與 C(n,2) 一致後才宣告覆蓋完整
- 若 manifest 不存在或為空：所有配對初始為待掃描狀態，recheck_needed 清單 = 所有配對
- 若 manifest 已有部分條目：識別未在 manifest 中的配對，補入為待掃描狀態
- 若配對數不一致（manifest 條目 < C(n,2)）：識別缺口並補入，不得宣告完整
- 依 Commit B 確認的掃描範圍，將此次需要實際執行張力判斷的配對清單傳遞給下游

**oracle**：
- principles 文件集合是否完整（已由 Commit B 確認）

**validation**：
- 正向：manifest 條目數等於 C(n,2)；每個條目有明確狀態分類；此次掃描清單已依 scope 確認
- 反向：若 manifest 條目數小於 C(n,2)、任一條目無狀態分類，則此 commit 未通過

**completeness-termination**：manifest 條目數是否等於 C(n,2)，且每個配對是否均有明確狀態分類？（結構保證型：配對空間由組合數學窮舉，C(n,2) 提供客觀基準）

**output-compression**：`pairs_total:N(=C(n,2)) manifest_all_classified:true unclassified:0 scan_queue:[此次待掃描配對清單,count:M]`

**context-requirements**：Commit B output-compression（prereq_check 通過 + 掃描範圍確認）；user 提供的 principles 文件清單；現有 manifest 文件

---

### Commit D：失效模式排除確認

**intent**：命題集合不包含任何構成「if X then Y」型查找表的命題，且所有 valid edge 裁定均有可描述的具體可觀察衝突情境支撐（不存在強行賦予張力的裁定）。

**edges**：
- anti-lookup-table 守門：逐條審查命題文字，識別「若 X 則用 Y」「遇到 X 時應用 Y」「當出現 X 時選擇 Y」等條件句型式——此類命題為查找表形式，必須打回重寫；不得「備注有問題但先記錄」
- anti-manufactured-edge 守門：逐條確認每個 valid edge 裁定對應一個具體可描述的衝突情境；無法描述具體衝突情境（即「能描述一個可觀察的反例」）的裁定，不得以「感覺有張力」或「邏輯上有衝突」替代，必須翻轉為 null_edge
- 兩個守門在命題寫入前執行，且必須分別執行，不得合併為單一步驟
- 發現查找表形式 → 立即打回，等待重寫後重新通過守門
- 發現無反例的 valid edge 裁定 → 立即標記，向 user 確認：「此配對 [A×B] 的裁定為 valid_edge，但目前無法描述具體可觀察衝突情境——建議翻轉為 null_edge。是否確認翻轉？」

**oracle**：
- 反例充分性（候選反例是否足夠具體可觀察）是 user oracle，agent 產出候選後須由 user 確認
- 某裁定是否構成查找表：agent 識別候選，user 最終確認
- null_edge 翻轉決策：user oracle，agent 不得自行翻轉

**validation**：
- 正向：所有命題文字已通過查找表形式審查；所有 valid edge 均有 user 確認充分的具體可觀察反例
- 反向：若任一命題為「if X then Y」型、任一 valid edge 無具體可觀察反例支撐、或反例未經 user 確認充分，則此 commit 未通過

**completeness-termination**：所有命題是否均已通過 anti-lookup-table 審查，且所有 valid edge 是否均有 user 確認充分的具體可觀察反例支撐？（宣告依賴型：在已識別的命題集合內完整）

**output-compression**：`lookup_table_found:none|[清單] manufactured_edges:none|[清單] all_validated_edges:[清單,count:N] all_pass:true`

**context-requirements**：Commit C output-compression（pairs_total + scan_queue）；此次掃描產出的張力判斷初始結論

---

### Commit E：Valid Edge 結構完整（per-element）

**intent**：每個 valid edge 均具備完整的 {counterexample + proposition} 雙元素結構，且每條 proposition 文字在框架層級（跨情境）可應用，不退化為場景描述（具體場景的觀察，而非跨情境的認知框架）。

**edges**：
- 每個 valid edge 的 counterexample 必須描述：兩個 principles 在具體情境下的可觀察失效型態，展開衝突機制（兩個 principles 各自要求什麼、為何在此情境下不可同時滿足）；不接受抽象描述（「可能在某些情況下產生衝突」），不接受單句
- 每個 valid edge 的 proposition 必須在框架層級表達：讓 agent 在執行前改變認知框架的命題，而非執行中可對照查找的條件規則；判斷標準：「此命題能讓 agent 在進入任何情境前調整思考方式嗎？」——能 → 框架層級；不能 → 場景描述，打回重寫
- per-element 最低密度：counterexample 必須展開衝突機制（兩個 principles 各自要求什麼、為何不可同時滿足）；proposition 不得為單句條件式，必須表達跨情境的認知框架轉變
- 發現 proposition 退化為場景描述 → 立即標記，要求重寫；不得以「場景描述但內容正確」通過驗收
- 框架層級判斷候選由 agent 提出，最終確認為 user oracle

**oracle**：
- proposition 是否真正在框架層級（跨情境）：agent 識別候選，user 確認層級
- counterexample 是否足夠具體可觀察：user 確認充分性（見 Oracle Decl）

**validation**：
- 正向：每個 valid edge 均有 counterexample + proposition 雙元素；counterexample 展開了衝突機制；proposition 在框架層級（跨情境）可應用，user 確認
- 反向：若任一 valid edge 缺少任一元素、counterexample 為抽象描述或單句、或 proposition 為場景描述或未經 user 確認層級，則此 commit 未通過

**completeness-termination**：每個 valid edge 是否均有 {counterexample + proposition} 雙元素，且 proposition 是否均在框架層級（user 確認），counterexample 是否展開了衝突機制？（宣告依賴型：在已識別的 valid edge 集合內完整）

**output-compression**：`valid_edges:[清單 pair_A×pair_B...] each_has:{counterexample:expanded,proposition:framework_level} user_confirmed:true count:N`

**context-requirements**：Commit C output-compression（pairs_total）；Commit D output-compression（all_validated_edges）

---

### Commit F：Manifest 三域完整分類

**intent**：Manifest 以三個正交區域（valid_edge / null_edge / recheck_needed）覆蓋所有已知配對，每個配對落入且僅落入一個區域；掃描完成後 recheck_needed 清單應為空（所有需要重新掃描的配對已完成掃描）。

**edges**：
- 三個區域的語義定義（互斥且聯集等於全集）：
  - valid_edge：兩 principles 之間存在結構性張力，且有 user 確認充分的具體可觀察反例支撐
  - null_edge：兩 principles 之間不存在結構性張力（無法描述具體可觀察衝突情境）
  - recheck_needed：上次掃描結論存在不確定性，需要重新評估
- 每個配對的狀態在掃描完成後必須更新至最新結論；不得保留 recheck_needed 狀態（除非 user 明確決定暫緩並附理由）
- Manifest 更新為 Commit H 的執行項目；此 commit 只確認分類狀態的完整性與正確性，不執行實際寫入
- 三域總數必須等於 C(n,2)；若任一配對同時出現在多域中，標記為分類衝突並停止

**oracle**：
- recheck_needed 條目是否真正需要重掃（還是因不確定性保守標記）：user oracle
- null_edge 裁定的充分性（「確實無法描述任何具體衝突情境」）：agent 識別，user 確認

**validation**：
- 正向：manifest 三域總數等於 C(n,2)；每個配對唯一落入一個區域；recheck_needed 為空（或有 user 授權的暫緩理由）
- 反向：若任一配對跨域重複、三域總數不等於 C(n,2)、或 recheck_needed 非空且無 user 授權，則此 commit 未通過

**completeness-termination**：manifest 三域是否涵蓋所有 C(n,2) 配對，且每個配對是否唯一落入一個區域？（結構保證型：三域互斥且聯集等於全集，C(n,2) 提供客觀基準）

**output-compression**：`manifest_state:[valid_edge:N1,null_edge:N2,recheck:0] total:N1+N2=C(n,2) all_pairs_covered:true`

**context-requirements**：Commit E output-compression（valid_edges 清單）；Commit D output-compression（null edge 確認清單）

---

### Commit G：Ratchet 四維度比較保護

**intent**：新版命題集合在 ratchet 比較的 4 個維度（有張力邊數量、routing signal 清晰度、反例實地性、lookup table 比率）上，無任何維度劣於舊版；任一維度退化則阻止覆寫，等待 user 明確授權；比較在覆寫前完成。

**edges**：
- 若 Commit A 標記為初次建立（ratchet_baseline:none）→ 此 commit 標記 N/A，直接進入 Commit H
- 四維度定義（獨立逐一比較）：
  - 有張力邊數量：新版 valid_edge 數量 ≥ 舊版（退化 = 遺漏了舊版已確認的有效張力邊）
  - routing signal 清晰度：新版命題在跨情境框架層級的訊號強度不低於舊版（退化 = 命題趨向模糊或場景描述）
  - 反例實地性（counterexample groundedness）：新版反例與舊版同等或更具體可觀察（退化 = 反例趨向抽象）
  - lookup table 比率：新版查找表形式命題比率 ≤ 舊版（退化 = 更多命題退化為條件句型）
- 四個維度逐一比較，不得以整體印象替代
- 任一維度退化 → 呈現退化維度及影響給 user，附具體退化的配對名稱及退化原因，等待明確授權才可覆寫
- F8 防禦：若新版在某維度改善但在另一維度退化，不得以改善掩蓋退化——每個維度獨立判斷

**oracle**：
- ratchet 比較裁定（各維度新舊比較的最終判斷）：user oracle（見 Oracle Decl）
- 退化保護決策（是否允許某維度退化仍覆寫）：user oracle

**validation**：
- 正向：四維度逐一比較完成；無任何維度退化（或 user 明確授權例外覆寫）；比較在覆寫前完成
- 反向：若比較在覆寫後執行、任一維度退化且無 user 授權、或以整體印象替代維度逐一比較，則此 commit 未通過

**completeness-termination**：四維度比較是否均已完成且無任何維度退化（或 user 已授權例外），且比較是否在覆寫前完成？（宣告依賴型：在四個宣告維度內完整）

**output-compression**：`ratchet_dims:[valid_count:pass|regress,routing_clarity:pass|regress,groundedness:pass|regress,lookup_ratio:pass|regress] all_pass:true|false user_override:none|[維度清單]`

**context-requirements**：Commit F output-compression（manifest_state）；Commit A output-compression（ratchet_baseline）；新版命題集合（Commit E 完成的 valid_edges + 雙元素結構）

---

### Commit H：例外子句審查、覆蓋率宣告與輸出寫入

**intent**：所有命題文字均已完成例外子句掃描，無未處理例外子句；新版命題集合文件已寫入輸出路徑（覆寫現有版本），包含覆蓋率宣告；manifest 已更新至最新掃描狀態。

**edges**：
- 例外子句掃描（寫入前執行）：
  - 掃描目標：所有 valid edge 的 proposition 文字
  - 辨識標準：任何縮小命題適用範圍的限定語——包含字面「除非」「僅在」「但當」「只要不是」，以及功能等同的表述（「在 X 情境以外」「不適用於 Y」「以 Z 為前提時」）
  - 發現例外子句 → 標記為待修正，向 user 呈現：「此命題含有例外子句 [子句]，建議尋找更一般性的表述以消除此限定」；等待 user 確認修正或接受保留
  - 處理優先序：先嘗試找更一般性命題（消除限定需求）；確認無更一般性表述才接受保留並標記為已知限制
- 寫入順序：命題集合文件寫入先於 manifest 更新；不得反向執行
- 覆寫前最後確認：確認 Commit G（ratchet）已通過（或有 user 授權例外）；確認例外子句掃描已完成
- 覆蓋率宣告（必須寫入輸出文件）：已掃描配對比例（本次掃描數 / C(n,2)）、完整性強度標示（宣告依賴型：在已掃描的 C(n,2) 配對集合內完整）、可能遺漏的類型（agent 感知邊界的誠實揭露）
- Manifest 更新原子化：一次性反映所有本次掃描配對的最終狀態，不得選擇性更新部分配對
- 輸出文件格式：以可讀方式呈現各 valid edge 的 {counterexample + proposition}；包含覆蓋率宣告區段

**oracle**：
- 輸出文件路徑與格式是否符合 user 預期：user oracle，在寫入前確認
- 某限定語是否構成例外子句（還是合法的語境說明）：agent 識別候選，user 最終確認

**validation**：
- 正向：所有命題已完成例外子句掃描；命題集合文件已寫入且含覆蓋率宣告；manifest 已更新且三域涵蓋 C(n,2) 配對；ratchet 已通過（或有 user 授權）
- 反向：若 ratchet 未通過且無 user 授權即覆寫、例外子句掃描未完成即寫入、manifest 未更新、或覆蓋率宣告缺失，則此 commit 未通過

**completeness-termination**：新版命題集合是否已通過 ratchet 比較驗證且已寫入輸出文件，且 manifest 已更新，且覆蓋率宣告已包含於輸出文件中？（宣告依賴型：在已掃描的配對集合內完整，含強度標示）

**output-compression**：N/A（chain 終點；最終輸出為命題集合文件 + manifest，持久化至對應路徑）

**context-requirements**：Commit G output-compression（ratchet 通過 + user_override）；Commit F output-compression（manifest_state）；Commit E output-compression（valid_edges + 雙元素結構）

---

## Edges

```
讀入 lens 前置義務
  → 讀入 lens/SKILL.md 必須是執行前的第一個動作（先於 Commit A）
  → lens 跨越視角是設計判斷的前提框架，不是執行中的查找表
  → 跨越視角 [commit-principles × harness-principles] 直接適用此 skill：
    「命題讓 agent 在執行前改變認知框架」是 commit 層級的輸出屬性宣告，
    不是「當遇到 X 時應用 Y」的查找表——設計者在此 skill 中需持有此跨越視角

Ratchet 前置義務（F6 防禦）
  → 必須在讀取並保存舊版命題集合後才執行任何掃描或命題產出（Commit A 前置）
  → 不得在 ratchet 比較（Commit G）完成前覆寫輸出文件
  → 若無舊版（初次建立），Commit A 標記後 Commit G 標記 N/A，直接執行 Commit H

執行路徑診斷義務（行為需求 11，F3 防禦擴展）
  → Commit B 必須在任何配對掃描（Commit C）前完成
  → 偵測範圍：manifest 可讀性、principles 文件可讀性、掃描範圍確認、ratchet 基準鎖定
  → 發現任何缺口 → 必須以診斷報告形式明確呈現給 user，包含：
      (a) 哪個前置步驟被跳過或未完成
      (b) 已知的後續風險（如跳過 manifest 確認直接掃描 → 配對分類不完整）
      (c) 建議的補救路徑
  → 等待 user 確認補救方式；不得靜默繼續
  → 禁止跳過 Commit B 直接進入 Commit C（即使 agent 主觀認為前置條件已滿足）

配對全覆蓋前置義務（F3 防禦）
  → 必須在讀取現有 manifest 並確認 C(n,2) 配對總數後才開始張力判斷（Commit C 前置）
  → manifest 不存在時，所有配對初始為待掃描狀態
  → 掃描範圍由 user 在 Commit B 確認，不得 agent 自行縮小

Anti-lookup-table 守門（F1 防禦）
  → 所有命題文字在寫入前必須通過查找表形式審查（Commit D）
  → 發現「若 X 則用 Y」「遇到 X 時應用 Y」型命題 → 立即打回重寫
  → 不接受「備注有問題但先記錄」的處理方式

Anti-manufactured-edge 守門（F2 防禦）
  → Valid edge 裁定無法描述具體可觀察衝突情境 → 必須向 user 確認並翻轉為 null_edge（Commit D）
  → 不接受以「感覺有張力」替代具體反例
  → 反例充分性由 user 確認，不得以 agent 判斷替代

例外子句守門（F7 防禦）
  → proposition 文字在寫入前必須完成例外子句掃描（Commit H）
  → 發現例外子句 → 優先尋找更一般性表述；確認無更一般性表述才接受保留並標記
  → 辨識採用功能性標準（縮小適用範圍的限定），不只字面匹配

Null edge 合法性宣告
  → Null edge（無張力）是合法的掃描結論，不代表掃描失敗
  → 不得強行賦予無法支撐的張力，以製造更多 valid edge
  → Null edge 裁定本身需要「確實無法描述任何具體可觀察衝突情境」的確認，不是省略反例

退化保護決策（F6、F8 防禦）
  → 任一 ratchet 維度退化 → 必須呈現退化維度、退化配對名稱、退化原因給 user，等待明確授權（Commit G）
  → agent 不得自行宣告「整體仍優」而靜默覆寫
  → F8 防禦：四維度獨立比較，不接受以其他維度改善掩蓋某維度退化

Valid edge 先有反例才進命題（F2 防禦強化）
  → 任何 valid edge 必須先確認 counterexample 充分性（user 確認）後，才進入 proposition 撰寫
  → 某 valid edge 的 counterexample 未通過 user 確認 → 不得進入該配對的 proposition 撰寫
  → 禁止跳過反例充分性確認直接撰寫命題，即使 agent 主觀認為反例顯而易見

建造序列約束
  → Commit A（ratchet 基準鎖定）完成後，才可進入 Commit B
  → Commit B（執行路徑診斷）完成且 user 放行後，才可進入 Commit C
  → Commit C（配對全覆蓋）完成後，才可進入 Commit D
  → Commit D（失效模式排除）完成後，才可進入 Commit E
  → Commit E（valid edge 結構）完成後，才可進入 Commit F
  → Commit F（manifest 三域）完成後，才可進入 Commit G
  → Commit G（ratchet 比較）完成後，才可進入 Commit H
  → 序列不得亂序或跳過；Commit B 不得與 Commit C 合併

Oracle 確認批次化
  → 多個 user oracle 問題（反例充分性 / ratchet 裁定 / 掃描範圍 / 例外子句確認）在同一互動點時可合併向 user 確認
  → 不得以開放式問題取代具體候選確認（候選命題 + 邊界案例形式）
  → 候選反例 + 邊界案例必須在確認前提供給 user，不得僅問「你覺得這個反例夠嗎？」

覆蓋率宣告義務（行為需求 10）
  → 輸出文件中必須明確宣告：已掃描配對比例（本次掃描數 / C(n,2)）
  → 完整性強度標示：宣告依賴型（在已掃描的 C(n,2) 配對集合內，基於 C(n,2) 客觀計算）
  → 可能遺漏類型宣告：agent 感知邊界的誠實揭露，不得以「已全部掃描」取代
```
