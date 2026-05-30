---
name: wop-modifier
description: >
  對 WOP 的 principles files 進行新增、修改、移除操作，
  確保操作後的 WOP 仍符合 WOP 架構標準。
  觸發時機：需要新增 principles、修改現有 principles 內容、或移除 principles 時。
  注意：修改 skill files 請使用 skill-creator-wop，不是 wop-modifier。
---

# wop-modifier

## Intent

解決如何在修改 WOP principles 檔案後，仍維持整體架構一致性的問題。

所有失效根源於同一件事：操作前狀態診斷不足，使修改進入不應進入的路徑。
前置健康診斷（偵測行為描述混入、耦合引入、跨檔案語義衝突）是後置品質保護的信息前提——
沒有診斷，修改本身就在錯誤的前提下進行。

完整性終止條件：
> 所有操作涉及的 principles files 通過 commits 驗收，
> 跨檔案影響已顯式宣告（即使影響為零），
> ratchet 對照已執行且新版本明確優於舊版本，
> 若有新增 principles，skill-creator-wop 已同步更新 index？

否 → 回到對應階段補完，不得終止
是 → 自動呼叫 compile-wop（完整流程，含 Skill 更新掃描）
     compile-wop 完成後才算本次 wop-modifier 執行完畢

---

## Oracle Decl

```
結構性診斷（principles 純度、耦合、跨檔案語義衝突）
  → tool oracle：客觀可偵測，agent 有完整判斷權

內容性質判斷（這段內容的意圖是什麼、此 principles 涵蓋了什麼）
  → user oracle：agent 無法確認 user 的意圖邊界
  → 必須提出候選假說，等待 user 確認後才採取行動

措辭品質判斷（新措辭是否比舊措辭更準確捕捉意圖）
  → user oracle：只有 user 能驗收內容是否正確
  → 生成補丁後必須回 user 確認，不可單方面寫入

跨檔案影響是否可接受（影響非零時）
  → user oracle：影響的可接受性由 user 的架構意圖決定

某段內容的分類（輸出規格 vs 執行路徑 vs 標準宣告 vs 行為描述）
  → 分類判斷的歸屬本身屬於 user oracle
  → 提出分類理由與邊界案例，等待 user 確認，才可據此採取移除或搬移行動

新抽象的「更一般性」判斷
  → 形式覆蓋層（新抽象在結構上是否覆蓋了舊抽象的所有案例）：agent 可識別（tool oracle）
  → 意圖覆蓋層（新抽象是否覆蓋了舊案例的設計意圖，而非只有形式覆蓋）：user oracle
  → 兩層不對稱，不得合一：形式覆蓋通過後必須分離升格 user 確認意圖覆蓋

非可導性結論的邊界
  → 「principles 之間是否存在能導出此內容的結構關係」：agent 識別候選（tool oracle）
  → 「已枚舉的導出路徑是否構成充分的子空間覆蓋」：宣告依賴型，但枚舉完整性屬 user oracle
  → 非可導性結論必須在輸出屬性層級建立，不得在執行路徑層級宣告（路徑不同不等於屬性不可導）

引入新機制的任務性質判斷
  → 「現有 principles 是否有無法填補的結構性缺口」：agent 識別候選（tool oracle）
  → 「引入決定是否基於任務性質而非表面特徵（命題複雜度、描述長度等代理指標）」：user oracle
```

---

## Commits

### Commit 1：前置健康診斷
**intent**：診斷結果具備三項結構性屬性——純度結論、耦合結論、語義衝突結論——三項各自獨立得出，並附帶操作意圖摘要。
**edges**：
- 讀入 lens 後依 [A × B] 標注決定需讀入哪些 principles，再逐一讀入完整內文
- 三項診斷（純度／耦合／語義衝突）各自獨立輸出，不得合併
- 診斷本身屬於 tool oracle；診斷結論是否需要修復屬於 user oracle
**oracle**：user 的操作意圖（agent 只能推測，最終確認在 Commit 2）；語義衝突識別的視角依賴性
**validation**：
- 正向：三項診斷結論各自顯式呈現；操作意圖摘要足以讓 Commit 2 識別操作類型
- 反向：診斷結論在未讀入所有涉及 principles 完整內文情況下不合法
**completeness-termination**：三項診斷結論均已顯式輸出，且操作意圖摘要已記錄？
**output-compression**：
  診斷結論：純度=[通過/問題清單] 耦合=[通過/問題清單] 語義衝突=[通過/問題清單]
  操作意圖摘要：[≤ 50 字]
  涉及 principles 清單：[reads清單]
**context-requirements**：N/A（chain 起點）

### Commit 2：操作類型識別與 User Oracle 確認
**intent**：操作類型已識別（新增/修改/移除之一）、目標 principles file 已確認、所有 user oracle 確認項目已逐一取得 user 確認。
**edges**：
- 操作類型識別屬於 tool oracle；確認結果是否符合 user 意圖必須回 user 確認
- 若 user 意圖指向非 -principles 結尾目錄 → 立即停止並改用 skill-creator-wop
- 操作類型確認前，不得預先執行任何修改動作
**oracle**：操作目標 file 是否正確（user oracle）；操作類型邊界案例；內容意圖或性質；搬移後語義等價性
**validation**：
- 正向：操作類型已顯式宣告；目標 file 已確認；所有確認項目均已逐一取得明確 user 回應
- 反向：若 user 對任何確認項目未明確回應，不得視為通過
**completeness-termination**：操作類型已確認、目標 file 已確認、所有 user oracle 確認項目均已取得明確 user 回應？
**output-compression**：
  操作類型：[新增 / 修改 / 移除]
  目標 file：[principles file 路徑]
  user oracle 確認結果：[每項問題 + user 回應摘要]
  搬移目標（若有）：[路徑]
**context-requirements**：從 Commit 1 取「診斷結論」+ 「操作意圖摘要」

### Commit 3：操作執行與四區塊驗收
**intent**：操作已依操作類型執行並通過驗收，驗收記錄具備四區塊形狀完整性——診斷結果引用、跨檔案影響清單（影響為零時顯式宣告）、ratchet 初步判定、操作類型對應的驗收結論。
**edges**：
- 操作執行前確認 Commit 1 診斷通過且 Commit 2 所有 user oracle 確認完成——缺任一屬硬性門禁
- 補丁內容屬於 user oracle，生成後必須回 user 確認再寫入
- 跨檔案影響不得以「只改了目標 file」作為影響為零的依據
- 三種操作類型各自驗收要求：新增（純度+耦合+index義務）、修改（ratchet+語義一致）、移除（搬移或顯式標記）
- 禁止結構模式：操作後必須掃描
- 三類判斷觸發強制停止：內容意圖/措辭準確性/標準是否仍有效
**oracle**：補丁措辭準確性（user oracle）；跨檔案影響可接受性（user oracle）；內容分類（user oracle）；搬移語義等價性（user oracle）
**validation**：
- 正向：四區塊記錄形狀完整；所有 user oracle 確認已完成；目標 file 已寫入
- 反向：補丁未經 user 確認即寫入 / 跨檔案影響清單缺失 / 有效標準未搬移即刪除 → 驗收失敗
**completeness-termination**：四區塊記錄形狀完整、所有 user oracle 確認已取得、操作類型對應驗收要求全部通過？
**output-compression**：
  操作類型：[新增/修改/移除]
  修改後 principles 狀態：[目標 file 路徑 + 修改摘要，≤ 50 字]
  跨檔案影響：[影響清單 / 影響為零（顯式宣告）]
  四區塊驗收：通過
  待同步項目：[新增時：skill-creator-wop 同步 index 義務 / 無]
**context-requirements**：從 Commit 1 取「診斷結論」+ 「涉及 principles 清單」；從 Commit 2 取「操作類型」+ 「目標 file」+ 「user oracle 確認結果」

### Commit 4：Ratchet 對照 + compile-wop 呼叫
**intent**：Ratchet 四維度對照已完成且結論顯式宣告（新版本至少一個維度明確優於舊版本，其餘維度無明確退步）、覆蓋決定已執行、若有新增 principles 則 skill-creator-wop 已完成 index 同步、compile-wop 已呼叫並完成。
**edges**：
- Ratchet 四維度：（1）標準宣告完整性；（2）去耦程度；（3）與其他 principles 去冗；（4）完整性強度顯式化
- 平手或無法判斷 → 維持現有版本，記錄差異
- 若有新增 principles，確認 skill-creator-wop 已完成 index 更新
- compile-wop 呼叫必須在 ratchet 通過且所有同步項目完成後才執行
**oracle**：Ratchet 內容品質維度「明確優於」判斷（user oracle）；compile-wop 執行結果可接受性（user oracle）
**validation**：
- 正向：四維度比對各自顯式宣告；明確優於至少一個；其餘維度無明確退步；compile-wop 完成
- 反向：僅完成正向而未完成反向（舊版本有效標準在新版本中得到覆蓋）→ ratchet 不通過；compile-wop 未完成不得宣告完畢
**completeness-termination**：所有操作 principles 通過驗收、跨檔案影響已顯式宣告、ratchet 通過、skill-creator-wop 同步（若需）、compile-wop 已完成？
**output-compression**：N/A（chain 終點）
**context-requirements**：從 Commit 3 取「修改後 principles 狀態」+ 「操作類型」+ 「待同步項目」

---

## Edges

```
操作範圍邊界

  wop-modifier 的操作範圍僅限目錄名稱以 -principles 結尾的 skill
    → 判斷依據：目錄名稱，與文件內容的概念層（edges/oracle/intent 等）無關
    → 目錄名稱不以 -principles 結尾（如 proxy-wop、exhaust-wop）→ 屬於 skill
      立即停止並改用 skill-creator-wop
    → 不得以「此次修改涉及 principles 相關概念」作為使用 wop-modifier 的依據

---

前置健康診斷的信息依賴性

  修改任何 principles 之前，必須先完成健康診斷：
    0. 讀入 lens/SKILL.md（跨 principles 整合視角的前提；修改 principles 後的漣漪效應判斷依賴此視角）
    1. 讀入所有現有 principles 檔案（感知邊界：不讀入就結構性無法判斷跨檔案影響）
    2. 對目標 principles 執行純度測試：是否含行為描述？
    3. 對目標 principles 執行耦合測試：是否有任何方向的 principles 間引用？
    4. 對整個 principles 集合執行語義衝突偵測：修改後是否有重疊/衝突/空洞？

  信息依賴性：跨檔案影響信息在健康診斷之前不存在
    → 診斷在修改之前不是流程慣例，是信息依賴型約束

---

Oracle 邊界

  結構性診斷（純度、耦合、語義衝突）→ tool oracle，agent 自行執行
  內容性質判斷、措辭品質 → user oracle，必須停止並回 user 確認
    → 確認形式：候選假說 + 邊界案例，不得以開放性問題作為唯一機制

  「此段內容的分類」本身屬於 user oracle
    → 提出分類理由後，等待 user 確認，才可據此採取行動
    → 未經確認的分類判斷，不得作為移除或搬移的依據

---

搬移優先於移除

  任何移除操作之前，必須先確認此內容的正確位置：
    內容有正確位置但放錯 file → 搬移到正確位置，不刪除
    對應 file 尚未存在 → 記錄在 design-notes，待建立對應 file 時搬入
    內容真的沒有任何 file 需要 → 才移除，記錄 design-notes

  被移除的內容若仍有設計背景價值，記錄在 design-notes
    → 避免未來重複犯同樣的錯

  「搬移後語義等價性」屬於 user oracle 域
    → 搬移後必須向 user 確認等價性，不可自行判定

---

方法型約束的翻譯義務

  發現某段內容是方法型描述時，不得直接移除：
    → 先識別：「此約束想保護什麼？移除它，哪種失效會發生？」
    → 能說出失效意圖 → 翻譯為邊界型（標準宣告形式），回 user 確認
    → 說不出來（無可識別意圖）→ 才移除，記錄 design-notes

---

禁止的結構模式

  以下結構模式不得在操作後存在：
    循環參照（A 參照 B，B 參照 A）
    principles file 參照 skill
    同類 files 互相參照
    principles 之間任何方向的引用（全面禁止）

  操作後必須對目標 files 及受影響 files 執行禁止結構模式掃描

---

Ratchet 對照

  principles 的每次修改是持久化覆蓋操作，ratchet 要求適用：
    對照標準必須在覆蓋前顯式聲明（不得隱性存在）
    對照維度：標準宣告完整性、去耦程度、與其他 principles 的去冗、跨檔案語義一致性
    新版本必須在對照標準的至少一個維度上明確優於現有版本
    平手、無法判斷、或更差 → 維持現有，記錄差異，不覆蓋

  Ratchet 對照標準必須量測正確維度（意圖，非代理指標）
    → 對照結果形式正確但維度錯誤，仍可能在品質退步時通過

  比對視角義務（val×per）：
    每個比對維度的「明確優於」判斷所依據的評估視角必須在比對前顯式宣告；
    「這個更好」的宣告在視角未宣告時不具傳遞性——同一修改從不同視角可能評估相反

  維度合法性（cmt×rat + inv×rat）：
    對照維度必須是輸出屬性測試（反映修改後 principles 的功能性質），而非執行路徑代理指標；
    比對結論不得依賴「從哪個修改起點評估整體 principles 集合」——
    若不同評估起點得到不同結論，該維度不是路徑獨立的輸出屬性，需重新定義

---

非可導性與抽象主張的完整性

  判斷「此內容不可從現有 principles 導出」時（mec×avg + mec×com）：
    必須先枚舉所有可能的 principles 子空間組合，確認無導出路徑後，才合法宣告非可導性；
    此宣告是完整性主張（「已枚舉所有子空間且均無導出路徑」）——
    宣告強度必須顯式標示（枚舉依賴型：依賴 agent 的枚舉能力，不保證窮舉）

  宣告「新抽象更一般性」時（abs×com）：
    此宣告是完整性主張——「新抽象覆蓋了舊抽象的所有案例」；
    宣告強度必須顯式標示，並說明可能未覆蓋的邊界情境；
    未標示強度的「更一般性」宣告允許 user 預設最強強度，造成可信度虛增

---

例外條款聯合診斷與機制引入前置條件

  修改後的 commit 若含例外條款（abs×cmt）：
    視為 commit 領域的抽象失效症狀；需尋找能同時覆蓋原命題和例外的更一般性輸出屬性
    若同時存在「以表面特徵作為 applicability 判斷依據」的跡象，聯合診斷為同根因（app×abs）

  引入新 principles（新機制）的前置條件（mec×rat + app×mec）：
    1. 非可導性閘門：必須先建立「現有 principles 無法在輸出屬性層級導出此標準」的結論
       此閘門獨立於 ratchet；通過 ratchet 不代表通過非可導性閘門
    2. 任務性質分析義務：引入決定須基於任務性質分析，不得以「現有命題描述不夠詳細」等表面特徵代替

---

新增 principles 的 index 更新義務

  新增 principles file 後，必須呼叫 skill-creator-wop 同步更新 wop/SKILL.md 的 Principles index
    → 由 skill-creator-wop 執行（wop-modifier 操作範圍不含 skill file）
    → 未完成 index 更新則新 principles 對系統不可見，不得視為操作完成
```

---

## Lens Edges Used

- ratchet-principles × validation-principles（ratchet 對照必須雙向執行：新版本在正向確實優於舊版本；舊版本被替換在反向有合法理由，而非因對照缺失而被通過）
- oracle-principles × architecture-principles（內容性質判斷歸屬 user oracle，結構性診斷歸屬 tool oracle；此邊界由 oracle-principles 定義、由 architecture-principles 的兩種節點性質支撐）
- invariance-principles × commit-principles（每條 commit 保護的不變量通過路徑獨立性測試：不同修改路徑下，有效標準不遺失、去耦合性不破壞，屬性仍成立）
- sparse-principles × architecture-principles（edges 中只編碼 principles 無法推導的約束；「搬移優先於移除」由此 edge 合法化——agent 在不知道正確位置的情況下自然不會搬移，需顯式約束）
- abstraction-principles × architecture-principles（principles 設計問題應更新抽象而非追加例外；wop-modifier 修改時須偵測「例外條款增殖」模式並標記為抽象失效症狀）
- intent-principles × ratchet-principles（ratchet 對照標準必須量測正確維度，即意圖而非代理指標；否則對照形式存在但意圖不存活，ratchet 通過品質仍可能退步）
- harness-principles × architecture-principles（建造過程中路由到的 lens edges 效果燒入 commits / edges / oracle_decl；wop-modifier 本身依此設計）
- applicability-principles × architecture-principles — 非可導性與機制引入判斷須基於任務性質分析，表面特徵（命題長度、複雜度）不是合法判斷依據
- abstraction-principles × perspective-principles — 「更一般性」主張依賴評估視角：形式覆蓋通過 ≠ 意圖覆蓋通過，視角必須顯式宣告
- mechanism-derivability-principles × ratchet-principles — 機制引入需通過非可導性閘門與 ratchet 兩個獨立閘；ratchet 通過不等同非可導性確立
- commit-principles × ratchet-principles — ratchet 比對維度須為輸出屬性測試，不得以執行路徑代理指標作為比對依據
- invariance-principles × ratchet-principles — ratchet 比對結論需路徑獨立：不同評估起點得到不同結論時，維度本身需重定義
- abstraction-principles × oracle-principles — 新抽象「更一般性」判斷在 oracle 上分層：形式覆蓋（tool），意圖覆蓋（user）
- mechanism-derivability-principles × oracle-principles — 非可導性結論 oracle 分層：候選路徑識別（tool），枚舉完整性確認（user）
- mechanism-derivability-principles × averaging-principles — 宣告非可導性前必須枚舉所有 principles 子空間，避免因未探索的子空間導致假性非可導性結論
- abstraction-principles × completeness-principles — 「更一般性」主張是完整性主張，強度類型須顯式標示
- mechanism-derivability-principles × completeness-principles — 非可導性結論是完整性主張（枚舉依賴型），強度須顯式標示
- applicability-principles × abstraction-principles — 表面特徵 applicability 失效與 commit 例外條款回應聯合診斷為同根因
- abstraction-principles × commit-principles — commit 例外條款是 commit 領域的抽象失效症狀，需尋找更一般性輸出屬性
- mechanism-derivability-principles × commit-principles — 非可導性須在輸出屬性層級確立，執行路徑不同不等於屬性不可導
- validation-principles × perspective-principles — ratchet 比對前須顯式宣告評估視角，未宣告的比對結論不具可靠傳遞性
- commit-principles × abstraction-principles — commit 例外條款的修復優先序：抽象修復（尋找更一般性輸出屬性）優先於形式修復（移除例外語言）；wop-modifier 修改 principles commits 時適用此優先序（已在 Edges 中體現：「需尋找能同時覆蓋原命題和例外的更一般性輸出屬性」）
