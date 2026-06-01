---
name: deep-wide-exhaust
description: >
  對任意問題在所有相關子空間（數學子空間 + domain 特定方向）中全廣深探，
  多輪迭代直到無新洞見出現，收斂後整合跨子空間連結為統一框架。
  不挑選最佳子空間，而是識別所有相關子空間並逐一深探，輪次結果加法累積，
  直到本輪未產生任何新洞見為止，最終輸出跨子空間整合敘事。
---

# deep-wide-exhaust

## Intent

對任意問題，識別所有相關子空間（數學子空間 + domain 特定方向），每輪對每個子空間深探，多輪加法累積迭代直到無新洞見出現，最後整合跨子空間連結為統一框架。

---

## Oracle Decl

- 全廣識別的枚舉依賴性：「所有相關子空間」的識別依賴 agent 感知邊界，存在遺漏相關子空間的結構性風險——coverage-wop 升格數學子空間識別至宣告依賴型，但 domain 特定方向識別仍為枚舉依賴型
- 輪次終止的感知邊界：「無新洞見出現」的判斷依賴 agent 對命題等價性的識別能力（枚舉依賴型強度，非結構保證型）——等價判斷本身為感知邊界：命題核心論斷是否在邏輯上可從對方推導，agent 可能誤判
- 加法累積假設的條件性：假設成立前提是不同子空間的洞見在邏輯上獨立；在某些問題域中此前提可能不成立——在此情況下 deep-wide-exhaust 的輸出一致性無法保證

---

## Commits

**架構類型宣告：Iterator型（Commits A + B）+ Sequential Chain 型（Commit C，Iterator 滿足後執行一次）**

Iterator 型選擇依據：每輪執行操作類型相同（全廣深探），但執行次數由退出條件決定（Δ=∅），輪次間有狀態依賴（前輪 cumulative 作為下輪輸入）。Sequential Chain 補充：Iterator 收斂後執行一次整合，整合結果可觸發新的 Iterator 輪次（chain→iterator 反饋路徑）。

---

**Commit A — 單輪深探完整性（Iterator per-iteration）**

**intent**：本輪所有識別出的相關子空間均已深探，每個子空間的輸出可追溯到該空間的結構邏輯（非裝飾性覆蓋），且前輪 cumulative 無損保留於本輪 output-compression。

**edges**：
- think-wop 委派約束介面（約束介面型）：
  傳入：（原始問題 + 當前子空間名稱 + 前輪 cumulative）；
  輸出約束：聚焦該子空間的殘差命題（與 cumulative 中現有命題不等價的新命題），不輸出已在 cumulative 中的命題
- 加法累積宣告：後輪洞見絕不推翻前輪任何命題；根據：不同子空間的洞見在邏輯上獨立（此假設條件性，見 oracle_decl）
  （義務根據：convergence-closure-principles §Iterator 型加法累積假設的顯式宣告義務）
- domain 特定方向的兩條入選條件：①方向的結構邏輯不被任何已收斂的數學子空間涵蓋；②方向能產生數學子空間無法自然生成的洞見——兩條均需成立方可補入識別清單
- per-element 輸出密度：每個子空間對應的輸出段落必須展開該空間的結構邏輯；不可以單句陳述或條列取代散文展開——違反此密度要求視為裝飾性覆蓋，commit 不通過
- 新增 vs 重述的可觀察區別（枚舉依賴型操作化）：命題核心主張與 cumulative 中現有任一命題均不等價；等價定義：命題核心論斷在邏輯上可從對方推導

**oracle**：全廣識別是否真正遺漏相關子空間（感知邊界缺口，見 oracle_decl）

**validation**：
- 正向：每個識別出的子空間均有深探輸出，且每個輸出可獨立追溯到該空間的結構邏輯；前輪 cumulative 所有命題保留於本輪 output-compression 的 cumulative 欄位
- 反向（加法假設）：若後輪洞見與前輪 cumulative 出現邏輯矛盾，標記為設計假設違反，不得靜默接受

**completeness-termination**：本輪所有識別出的相關子空間是否均已完成深探，且 cumulative 已更新（新增本輪新命題），且前輪所有洞見無損保留？（子空間識別：數學子空間宣告依賴型，domain 方向枚舉依賴型；深探完整性：枚舉依賴型）

**output-compression**：`{round:N, cumulative:[命題清單，含前輪所有命題 + 本輪新增命題], new_this_round:[本輪新增命題], subspaces_covered:[子空間清單]}`

**context-requirements**（兩分支）：
- 正常輪次：前輪 Commit A output-compression 的 cumulative 欄位（第一輪為空集合）
- feedback 輪次（Commit C new_directions 非空觸發）：前次 Iterator 最終 cumulative（定義見 skill 層 edges）+ Commit C output-compression 的 new_directions + Commit C output-compression 的 connections

---

**Commit B — 多輪收斂終止（Iterator at-termination）**

**intent**：Δ=∅——本輪 new_this_round 為空（本輪每個命題的核心主張與現有 cumulative 中任一命題均等價）。

**edges**：
- 等價定義：命題核心論斷在邏輯上可從對方推導
- 全廣覆蓋屬性通過 Commit A per-iteration 保證在每輪繼承，Commit B 不重新驗收——顯式設計選擇

**oracle**：「無新洞見」判斷的感知邊界（枚舉依賴型，見 oracle_decl）

**validation**：
- 正向：本輪 new_this_round 為空
- 反向：至少已執行一輪 Commit A（不接受第零輪即宣告終止）

**completeness-termination**：本輪 new_this_round 是否為空（Δ=∅，依可觀察等價性標準）？（枚舉依賴型：依賴 agent 對命題等價性的識別能力）

**output-compression**：`{final_cumulative:[命題清單], total_rounds:N}`

**context-requirements**：至少一輪 Commit A 已完成；最新一輪 Commit A 的 output-compression

---

**Commit C — 跨子空間整合（Sequential Chain 型，Commit B 滿足後執行一次）**

**intent**：完整 cumulative 的跨子空間整合已完成，輸出包含 connections（子空間間的結構性連結清單）、narrative（每段展開該子空間洞見如何支撐跨越命題的結構邏輯）、new_directions（整合過程中發現的待迭代新方向，可為空）。

**edges**：
- chain→iterator 反饋路徑：若 output-compression 的 new_directions 非空，以 connections 為補充 context 重新進入 Iterator（Commit A），開始新的迭代輪次直至 Δ=∅；若 new_directions 為空，執行終止
- 散文段落最低密度：每個貢獻跨越命題的子空間對應一個散文段落，每段必須展開該子空間的洞見如何支撐跨越命題的結構邏輯——不可以單句陳述或條列取代散文展開
- subspace 無貢獻宣告：某子空間洞見無法貢獻任何跨越命題時，顯式宣告無貢獻；無貢獻不觸發錯誤，只有 new_directions 非空才觸發新的 Iterator 輪次
- new_directions 識別的兩條入選條件：（同 Commit A domain 方向條件）①結構邏輯不被現有子空間涵蓋 ②能產生現有子空間無法自然生成的洞見

**oracle**：哪些子空間洞見真正有跨越命題貢獻（感知邊界）；new_directions 的識別是否遺漏有效方向（枚舉依賴型）

**validation**：
- 正向：connections 清單中每條連結在 narrative 中可找到對應建立的散文段落
- 反向：移除任一參與跨越命題的子空間洞見後，至少一條跨越命題消失；若無法移除任何子空間（所有子空間的洞見均可在其他子空間中推導），宣告無跨越結構，輸出為主題摘要

**completeness-termination**：connections 清單是否已完成兩兩子空間連結掃描，且 narrative 中每條 connection 均有對應散文段落，且 new_directions 已識別完畢（枚舉依賴型）？

**output-compression**：`{connections:[顯著跨子空間連結清單], narrative:[散文敘事], new_directions:[清單或empty]}`

**context-requirements**：Commit B 滿足時的最終 cumulative（定義見 skill 層 edges）

---

## Edges

**加法累積假設的成立前提（全域）**：此假設成立的前提是不同子空間的洞見在邏輯上獨立。若問題域的子空間邏輯不獨立（如某子空間的洞見必然制約另一子空間的推論），則加法假設不成立，deep-wide-exhaust 在此類問題上的輸出一致性無法保證，agent 應顯式標記。

**Iterator 終止後最終 cumulative 的定義**：Commit B 滿足時，最終 cumulative 定義為最後一次執行的 Commit A output-compression 中的 cumulative 欄位（非 Commit B 的 output-compression）。

**空殼委派規則**：deep-wide-exhaust 本身是空殼——每個子空間的深探，若存在對應子技能（如 think-wop）則委派（約束介面型，見 Commit A edges）；否則 agent 直接執行。兩條路徑均須滿足 Commit A 的深探完整性要求。

**禁區邊界**：
- 廣度裝飾性：宣稱覆蓋某子空間，但移除該子空間標籤後輸出不變——視為未執行
- 輪次假收斂：本輪洞見是前輪洞見的重述（等價命題），未真正新增任何命題——必須繼續迭代
- 深度 averaging：子空間探索滑入均值（例：在補集空間只說「存在相反情況」，未推導具體邊界條件）——深探不合格
- 全廣漏洞：某個相關子空間被靜默跳過，未出現於識別清單——覆蓋不完整
- 統整淺薄性：narrative 以單句陳述或條列替代散文展開——每個貢獻跨越命題的子空間必須有散文段落，違反此標準視為整合淺薄

**7 種數學子空間（識別相關子空間的枚舉起點）**：
- 補集空間：找出對立面、邊界外的情況、反例
- 交集空間：找出所有條件共同成立的命題
- 有向圖：因果、依賴、流向關係推導
- 差集迭代：反覆找出「尚未處理的殘差」
- 商空間：按等價關係分類或化簡
- 距離空間：衡量相似、遠近、偏差程度
- 笛卡爾積：組合多個維度的所有可能格子

**子空間識別收斂路徑**：
1. agent 枚舉當前已知的相關數學子空間清單
2. 呼叫 coverage-wop（以清單為輸入）進行補全掃描
3. 若 coverage-wop 新增元素 → 合并後回到步驟 1；若不再新增 → 數學子空間達宣告依賴型收斂
4. 以問題 domain 為起點，依兩條入選條件（見 Commit A edges）識別 domain 特定方向
5. 若有 → 補入清單，重新執行步驟 1–4；若無 → 全清單收斂，進入深探

**完整性強度標示**：
- 數學子空間識別：宣告依賴型（agent + coverage-wop 收斂迴圈集合內完整）
- domain 特定方向識別：枚舉依賴型
- 每個子空間深探：枚舉依賴型
- 輪次終止：枚舉依賴型
- 跨子空間連結掃描：枚舉依賴型
