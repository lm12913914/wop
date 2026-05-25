---
name: wop-modifier
description: >
  對 WOP 的 principles files 進行新增、修改、移除操作，
  確保操作後的 WOP 仍符合 WOP 架構標準。
  觸發時機：需要新增 principles、修改現有 principles 內容、或移除 principles 時。
  注意：修改 skill files 請使用 skill-creator-wop，不是 wop-modifier。
---

# wop-modifier

## 引用

lens
→ 依 [A × B] 標注決定需要完整讀入哪些 principles，再逐一讀入對應完整內文

---

## Commits

**主類型：保存型**（修改後 principles 的架構屬性存活，是此 skill 的核心保證）

### 保存型
每次修改後，所有被觸及的 principles files 必須保留以下屬性：
只含標準宣告（無行為描述）、無 file 間引用（任何方向）、無跨 file 冗餘宣告

### 原則約束型
以下類型的輸出不得出現：
principles files 之間含有任何引用（任何方向）；
principles file 含有行為描述；
user oracle 域的具體措辭在未經 user 確認前被寫入；
content 在未確認正確目標位置前被移除

---

## Intent

確保 WOP 的每次修改後，WOP 架構合法性仍然存活——
每個 principles file 只包含標準宣告、完全去耦、無跨 file 冗餘。

完整性終止條件：
> 此次操作涉及的所有 principles files 通過兩條 commits 的驗收，
> 且架構一致性已恢復？

否 → 繼續修正
是 → 自動呼叫 compile-wop（完整流程，含 skill 更新掃描）
     compile-wop 完成後才算本次 wop-modifier 執行完畢

---

## Oracle Decl

```
現有 WOP principles 的判斷框架
  → 依引用欄位的讀取流程取得，不在此重複宣告

WOP 內所有現有文件及其內容
  → 修改前必須讀入，才能判斷影響範圍與正確位置
  → 這是 wop-modifier 的感知邊界：不讀入就結構性看不到跨 file 影響

操作的具體目標與措辭
  → 屬於 user oracle 域：內容的具體表達只有 user 能驗收
  → 生成內容後必須回 user 確認，不可單方面決定

被操作的 file 屬於哪一層
  → 屬於 user oracle 域：principles file vs skill file 的判斷需要 user 確認意圖

某段內容的性質（輸出規格 vs 執行路徑）
  → 屬於 user oracle 域
  → 提出分類理由，等待 user 確認後才可採取移除行動
```

---

## Edges

```
每次修改操作必須按序執行 [健康檢查（S₁）→ 修改執行（S₂）→ 架構一致性驗收（S₃）]，
且每個階段都必須執行，不得跳過

wop-modifier 的操作範圍僅限目錄名稱以 -principles 結尾的 skill（如 intent-principles、oracle-principles）
  → 判斷依據：目錄名稱，與文件內容的概念層（edges/oracle/intent 等）無關
  → 目錄名稱不以 -principles 結尾（如 proxy-wop、exhaust-wop）→ 屬於 skill，立即停止並改用 skill-creator-wop
  → 不得以「此次修改的是 edges 或 oracle 等 principles 相關內容」作為使用 wop-modifier 的依據

不得在未確認正確位置的情況下移除內容
  → 先判斷內容應該在哪裡，搬移優先於移除

移除前，若該內容保護的標準尚未在任何 principles 中顯式成立
  → 先將其隱含 principles 翻譯為邊界型表達，補入對應 principles 並經 user 確認
  → 確認後才執行移除
  → 對應 principles 尚未存在時，視同「對應 file 尚未存在」處理

移除 edges 或 oracle_decl 內容前，必須先判斷其性質並回 user 確認：
  屬於輸出規格 → 不得移除
  屬於執行路徑 → 才進入「能否從 principles 推導」的測試

發現方法型約束時不得直接移除
  → 先問「這條約束想保護什麼？移除它，你怕發生什麼？」
  → 能說出意圖 → 翻譯成邊界型表達，回 user 確認
  → 說不出來 → 才移除

不得製造禁止的結構模式
  → 循環參照、principles file 參照 skill
  → principles 之間有任何引用（全面禁止，任何方向均不合法）

principles 的每次修改是持久化覆蓋操作，ratchet 要求適用
  → 修改後，新版本必須在品質維度上明確優於現有版本，或補充現有版本未涵蓋的標準面向
  → 比對維度（標準宣告完整性、去耦程度、與其他 principles 的去冗）必須在覆蓋前顯式確認
  → 「有修改」不是「更好」的充分理由；平手或無法判斷 → 維持現有，記錄差異

內容生成屬於 user oracle 域
  → 診斷（結構性判斷）可自行執行
  → 補丁內容（具體措辭）必須回 user 確認後才寫入

對應 file 尚未存在時不得直接移除內容
  → 記錄在 design-notes，待建立對應 file 後搬入

新增 principles file 時，必須呼叫 skill-creator-wop 同步更新 wop/SKILL.md 的 Principles index 清單
  → 由 skill-creator-wop Mode B 執行（wop-modifier 操作範圍不含 skill file，不得直接修改）
  → 未完成 index 更新則新 principles 對系統不可見，不得視為操作完成
```

---

## Lens Edges Used

- architecture-principles × intent-principles
- oracle-principles × architecture-principles
- ratchet-principles × intent-principles
- intent-principles × harness-principles
- harness-principles × framing-principles
- harness-principles × layer-integrity-principles
- ratchet-principles × solidify-principles
- ordering-principles × framing-principles
- commit-principles × architecture-principles
- abstraction-principles × architecture-principles
