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
```

---

## Commits

**主類型：保存型**（有效標準在操作後不遺失，是此 skill 的核心保證——標準遺失等同於整體失敗，無論操作在結構上多麼乾淨）

### 保存型
操作後，所有原有的有效標準要麼在原位置保留，要麼已在新位置顯式建立。
有效標準的「消失」只有一種合法情況：已在新位置等價建立，且等價性已顯式確認。

### 原則約束型
以下輸出模式一旦出現即視為完全失敗，無論其他部分品質：
- 在未執行前置健康診斷的情況下直接修改 principles 內容
- 以「agent 判斷此標準不再需要」為依據執行移除（跨越 user oracle 邊界）
- 新版本未通過 ratchet 對照即覆蓋舊版本（「有修改」不等於「更好」）
- 涉及措辭或性質判斷時未回 user 確認即寫入

### 幾何設計型
每次操作後的執行記錄必須具備以下四個區塊，缺任一即形狀錯誤：
1. **診斷結果**：前置健康檢查的發現（純度問題 / 耦合問題 / 跨檔案衝突），或顯式宣告「診斷無發現」
2. **跨檔案影響清單**：此次操作影響了哪些其他 principles 的覆蓋範圍，影響為零時顯式宣告
3. **ratchet 判定**：對照標準、新舊版本對照結果、是否明確優於現有版本的判定
4. **操作類型驗收**：依新增 / 修改 / 移除各自的驗收要求完成驗收

### 領域分割型
操作類型（新增 / 修改 / 移除）必須各自對應其驗收要求：
- 新增：principles 純度通過（只含標準宣告）、無耦合引入、skill-creator-wop 已同步 index
- 修改：ratchet 對照通過、跨檔案語義一致性維持
- 移除：有效標準已搬移到正確位置或顯式標記為待建立；不得以「直接刪除」代替搬移

不得以「通用驗收」代替操作類型對應的驗收——三種操作的失效模式不同，通用驗收無法覆蓋各自的邊界。

### 關係拓樸型
操作後必須顯式追蹤跨檔案語義影響的拓樸：
「此修改是否使其他 principles 的覆蓋範圍出現重疊 / 衝突 / 空洞？」
不得以「只修改了目標檔案」作為跨檔案影響為零的依據——語義影響可以跨越無顯式引用的邊界。

### 量化閾值型
涉及以下判斷時，必須停止操作並回 user 確認，不得自行決定：
- 某段內容的意圖或性質
- 新版措辭是否比舊版更準確
- 某條標準是否仍然有效（而非僅在結構上是否存在）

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
- framing-principles × ordering-principles（前置健康診斷在修改之前由信息依賴型蘊含：跨檔案影響信息在診斷前不存在，修改步驟的前提信息尚不可用）
- abstraction-principles × architecture-principles（principles 設計問題應更新抽象而非追加例外；wop-modifier 修改時須偵測「例外條款增殖」模式並標記為抽象失效症狀）
- intent-principles × ratchet-principles（ratchet 對照標準必須量測正確維度，即意圖而非代理指標；否則對照形式存在但意圖不存活，ratchet 通過品質仍可能退步）
- harness-principles × architecture-principles（建造過程中路由到的 lens edges 效果燒入 commits / edges / oracle_decl；wop-modifier 本身依此設計）
