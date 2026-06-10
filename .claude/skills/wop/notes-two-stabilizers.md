# WOP 架構筆記：兩種穩定器（commits + navigation）

> 本檔是耐久決策記錄，供未來 clean-context agent 直接讀取。自含——不依賴任何特定對話歷史。
> 由 wop/SKILL.md 引用以確保可被發現。其中標「→ 待路由」者尚未進入 principles/lens，是 TODO。

---

## 核心命題：WOP 有兩種輸出穩定器，不是只有 commits

任務空間 P 存在 averaging center（各維度取訓練分佈中間值的平庸區）。把輸出推離 averaging center 的穩定機制有兩種，**都是 WOP**：

| 穩定器 | 鎖什麼 | 適合的任務 | 失效若缺 |
|---|---|---|---|
| **commits（結構穩定器）** | 鎖**輸出屬性**（路徑無關），把平庸區設為非法輸出 | 全局受限 / 需結構 warrant 的任務 | 結構漂移、averaging |
| **navigation（對齊穩定器）** | 持續朝**錨定的原始目標**轉向（學來的指南針 + 貪婪走 + 目標錨終止） | 可貪婪導航 / 對齊綁定的任務（多數日常工作） | 方向漂移、對齊成本（校正迴圈） |

**歷史脈絡**：最早的 WOP 無 commits（只有 intent/edges/oracle），跑起來不穩——因為**沒有任何穩定器**（intent 是軟靶、edges 管路徑、oracle 管問不問，無一排除 averaging center）。加 commits 是正確的修法，但 commits 被**過度一般化**成唯一穩定器。實情：commits 穩的是**結構**，穩不了**對齊**；對齊綁定的任務（大多數真實工作）因此一直「WOP 沒有使用時機」。attune-wop 就是 WOP 補上的對齊穩定器。

**wop/SKILL.md 的舊自我模型只有「SOP 步驟 vs WOP commits」兩格，沒有 navigation 這第三格**——這是 output-centric 框架的盲點。新自我模型：**commits（結構）+ navigation（對齊），按任務類型選，兩者皆 WOP。**

→ 待路由：升格為 architecture-principles 的一條，並 recompile lens。

---

## commits 不是歪路；歪路是 exec graph

- **commit 鎖輸出屬性、放掉路徑** → 正路（commit-principles 自身禁止路徑型 commit）。
- **pre-drawn exec graph（ground-wop Phase 3）鎖路徑/拓樸** → 歪路（已隨 ground-wop 刪除）。

兩者是反面，別一起丟。攻擊「靜態結構」時要分清：鎖輸出（好）vs 鎖路徑（壞）。

---

## freeze vs live：判斷活著、狀態外部化成「指南針」而非「拓樸」

- 判斷該**保持活的**（持續重判）；只有穩定到可安全凍結時才凍成強制結構（hook / principle / commit）。
- 外部化的**不是拓樸（路徑）**——劃複雜拓樸 ≈ 解它（自噬）。外部化的是**指南針（導航函數）**：成本只隨「使用者偏好複雜度」走（有界、穩定），不隨任務複雜度爆炸。
- 「可推導 ≠ 會被推導」（封閉世界假設）：lens 在 context ≠ agent 會自發套用。因此相關 principles 必須被**顯式路由**到使用點，否則 principles 形同無用。

---

## 複雜度的兩種解：縮小 vs 撐大

- **縮小 ask（navigation/attune）**：定一個 bare-agent 吃得下的 grain，貪婪走一格、指南針導航、目標錨終止。便宜、躲開自噬。適合可貪婪導航任務。
- **撐大 agent（commits/think-wop）**：分解子空間 / 外部化結構 / 預排階段。貴但必要。適合全局受限任務（貪婪會走進死巷）。
- 選擇器：**此任務可貪婪走嗎？** 可 → 縮小；全局受限 → 撐大。

---

## navigation 穩定器的內部設計結論（attune-wop 應實現）

1. **grain = commit-可驗單元**（不是「使用者第一眼看哪」的黑盒）：grain = 一個單元的輸出能攜帶**一條掃一眼可驗、不必讀過程的 commit** 的最大尺寸。源頭 = commit-principles + 「不讀過程即可信」這個使用者起點痛。上界來自 commit（不能大過可驗），下界來自 averaging（別碎到重組變串接）。可改進：校正落在更細處 → 縮 grain；grain 本身學進指南針。

2. **目標保證 = intent 錨定**（greedy 不自動達標）：原始目標在開場捕為**不可取代的錨**（指南針只豐富、不取代它，防 intent-principles 的「清單取代目標」）；每輪 self-check 加**漂移檢查**（本單元服務原始錨嗎？）；終止 = 「原始目標（被豐富後）達成？」且**必須能答否**（堵住「想不到更多單元就停」的主觀枚舉終止，[averaging × intent]）；foreclosure 由 greedy-hostile 偵測擋。

3. **兩個 lens 路由 scope**（否則 principles 無用武之地）：
   - **Navigation edges**（固定 5：oracle/validation/completeness/scope-matching/averaging）：靜態，design-time 烤死，供 self-check。
   - **Production edges**（任務特定）：**每任務開場路由一次**（穩定跨單元），供 Do 步實際產出——principles 在此被套用。per-unit 不重路由（保持輕）；per-task 路由可正當地用 phase-preproc 一次。

4. **oracle 分流**：結構健全/完整 = tool-oracle，agent 自行清償（coverage-wop/averaging/think-wop），**絕不問 user**（user 沒重做一遍答不了）；只有「要多嚴」是可學的 user-oracle。需求歧義（underdetermined）= user-oracle（attune 補上 disciple 漏掉的這半）。

---

## WOP 的重定位（disciple 對照後的結論）

- WOP 不可取代的價值 = **(a) build-time 設計紀律**（用 WOP 原則審/建 runtime 工具——已驗證能對 disciple 榨出 4 條真改進）+ **(b) 全局受限任務的 output warrant**。
- **runtime 對齊導航讓給 navigation 層（attune）**，不跟它搶。
- **ground-wop 已刪**：其「無 user 自答 grounding」前提是非 WOP（那是別的 repo 在做的脫離人 grounding）。WOP 立身是 user-oracle + agent 執行。
- intake 軸無關：對齊缺口 → 指南針（attune/intake 迴圈）；結構/建工具缺口 → WOP commits/principles。

→ 待路由：(a)(b) 與「ground-wop 退役理由」升格為 architecture-principles，recompile lens。

---

## prescriptive repo vs WOP

- prescriptive：見裸 agent 失敗 → 凍一條讓當前 agent 做好的路徑 → skill。**對每個失敗都凍路徑**（無路由分流）。帶兩種陳舊（規格漂移 + 模型能力漂移）、框架盲（用錯時靜默跑完）。
- WOP：失敗 → intake 路由 → 只在「新材料 + 可凍結 + 全局受限」才建 skill；且凍在 **commit 層（輸出屬性）非路徑層** → 對新情境穩、且自帶適用性檢查（用錯被偵測非靜默）。
- prescriptive = WOP 拔掉路由 + 凍錯層的退化版。WOP 在小靜域輸於攤提經濟學（建工廠不划算），在會演化/情境變的域壓倒性勝。

---

## Validation 的牙齒 ∝ 可觀察性（→ 已升格：validation-principles 新增「驗收的牙齒」一節 + lens 加 [validation × IR]、[coordinator-purity × validation] 2 條 edge。oracle-split〔結構完整=tool-oracle〕經判定為 oracle-principles 已覆蓋〔結構性缺口 + 偏好=user-oracle + 混淆後果〕，③ 可推導、不另升格〔sparse〕。）

validation 閘的有效性正比於被驗屬性的**可觀察性**（commit-principles 的可觀察性測試）：
- **可觀察屬性**（看輸出即可驗，如「有無 file:line link」）→ 同一 agent 事後自驗有牙。
- **判斷型屬性**（要重做可能含同一盲點的認知，如「有無套用某 principle／有無 averaging」）→ **同一 agent 自驗是 theater**：生產時的盲點原封不動帶進自驗。

判斷型屬性的真驗證需**結構獨立**的檢查者：subagent（council challenger）／user（外部審查方）／independent-rederivation。因此：設計 commit 的 validation 時，判斷型屬性不要設「同一 agent 自驗閘」（自欺），改交結構獨立者；只有可觀察屬性才設自驗閘。attune 即據此：production-edge 是否套用（判斷型）不自驗，交 user（asymmetric-termination 外部審查）+ 結構 tool-oracle 委派。

---

## 陳舊管理結論

- 工廠升級後舊產品不自動升 → renovate-wop（skill）/ compile-wop（lens）再製造，ratchet 把關（保存全能力 + 明確優於）。
- **需求驅動的懶惰翻新**：stale 產品造成真缺口時才翻（intake → renovate）；付帳只在造成傷害時（sparse）。
- **沉默陳舊**（不喊痛卻已劣）的殘餘風險 → 事件驅動 fingerprint（付出與收穫成正比，非 sweep）。→ **已建**：`.claude/scripts/wop-check-stale.sh`——中央存 principle 內容 hash，被呼叫時比對；hash 變了的 principle，用 grep 即時推導引用它的 skills 列為待重評。由 wop-modifier Commit 4 在改完 principle、compile 後自動呼叫，把清單呈報 user。完整性枚舉依賴型（字面引用為判據，可能漏隱式依賴/誤報提及未依賴；distributed fingerprint〔每產物顯式宣告依賴〕更精確但較重）。
- 最小化凍結面、最大化可推導/可編譯面（architecture-principles 的「只編碼不可推導的」本身就是抗陳舊策略：編譯產物 re-compile 即繼承升級，authored 產物累積債）。

---

## 候選 principle 種子（provisional，待 IR + ratchet 才升格）

intake 跑出、判為「新材料」但尚未過 independent-rederivation + ratchet 的種子。家：暫存於此 notes（轉運站）；驗證通過後畢業到 principle → lens。

- **audit-placement（審計佈點）**：人類審計 commit 應佈設在執行鏈的**放大邊界之前**——一處上游單一改動會扇出為多處下游依賴的點（schema→call sites、interface→implementations、config→consumers）。在放大邊界前攔截，錯誤尚未被乘上扇出因子。與 deficiency-tracing 成對偶書擋：資訊盡早進（首次可能存在點）／驗證盡晚進但趕在扇出前（放大邊界）。來源：intake 第一張卡（卡 C，審計時機）分解出的預測啟發式。待驗：(1) IR 確認非現有組合子集（asymmetric-termination 給代價邏輯、commit-structure 給 commit 位置，但「佈在扇出點之前」的拓樸啟發式兩者皆無）(2) ratchet 確認該獨立成節點或併入 asymmetric-termination。

## disciple review 收穫（不抄作業、學東西）

對外部工具 disciple 用 WOP lens 審出的 4 條真改進——**已內建於 attune**（學到的東西，非抄）；同時是可交給 disciple 作者的改進清單：

1. **雙向驗證**：disciple 蒸餾 L2/L3 只正向（≥2 同向），降格只在事後撞反例——一條錯但沒撞反例的偏好頂著「信心:高」永久誤導。修：升信心前跑反向探針；信心編碼證據強度。WOP 依據 validation-teeth / completeness。
2. **oracle 涵蓋需求歧義**：disciple self-check 明文排除「任務資訊」，把 underdetermined 需求當 agent 自答——漏掉需求歧義這類真 user-oracle。修：升格涵蓋偏好 + 不可推導需求。WOP 依據 oracle-principles。
3. **指南針所有層 bounded**：disciple 用 ttl bound 了 L1，但 L3 無界且每任務全量載入——L1 層解掉的稀釋病在 L3 層復發。修：最高層也蒸餾/ttl。WOP 依據 scope-matching / convergence-closure。
4. **慢模式安全**：disciple ttl 過期硬刪、無偵測——慢成形偏好（跨多任務才顯著）湊不到 ≥2 就先過期、靜默丟失。修：過期降弱先驗/留 signature，不硬刪。WOP 依據 sparse / completeness。

（第 5 條「無 output warrant」判為設計邊界非 bug——disciple 是導航層、不該管結構 warrant，那是 commits 穩定器的事。）
