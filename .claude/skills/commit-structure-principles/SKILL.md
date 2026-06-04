---
name: commit-structure-principles
description: >
  定義每個 commit 的七元素內部結構標準，以及 skill 層作為 commit chain 組合規格的角色定義。
  與 architecture-principles 是加法關係：architecture-principles 定義 skill 的四欄位（含 commits 清單），
  本 principles 定義每個 commit 項目的內部展開。
  供所有需要設計或評估單個 commit 結構完整性的工具參照。
---

# commit-structure-principles

---

## 七元素結構

每個 commit 必須完整包含以下七個元素。缺任一，commit 結構不完整。

| 元素 | 定義 |
|------|------|
| **intent** | 此 commit 的 property 宣告本身（輸出必須具備的結構屬性） |
| **edges** | 僅針對此 commit 的 domain 約束（禁區邊界、domain-specific 執行路徑） |
| **oracle** | 僅針對此 commit 的感知缺口（agent 執行此 commit 時結構性感知不到的事） |
| **validation** | 如何驗收此 commit 已滿足（滿足 / 不滿足 的判斷標準） |
| **completeness termination** | 迭代循環的終止條件（何時宣告此 commit 完成，對應 rework 的迭代上限） |
| **output compression** | 傳給下游 commit 的壓縮狀態規格（哪些信息必須傳出，壓縮到什麼粒度） |
| **context requirements** | 執行此 commit 時需要哪些上游 context（從哪些前置 commit 的 output compression 取） |

每個元素只描述「針對此 commit」的約束，不是對整條 chain 的全局宣告。

### completeness-termination 的合法形式

completeness-termination 必須問「X 屬性是否成立？」，而非「步驟 Y 是否已完成？」

前者在步驟執行完但 property 未成立時仍可答「否」，保持迭代可能性；
後者在步驟遍歷後永遠答「是」，使終止條件形式存在但功能失效——
即使目標實際未達成，終止條件仍宣告完成。

---

## 與 architecture-principles 的關係

**加法關係，不衝突。**

architecture-principles 定義 skill 的四欄位：
```
intent      → skill 的 property 宣告（整條 chain 的組合 intent）
oracle_decl → skill 層的感知缺口
commits     → commit 清單（列出哪些 commits）
edges       → skill 層的 domain 約束
```

commit-structure-principles 定義 commits 清單中每個項目的內部展開：
```
commits:
  - commit 1:
      intent: ...
      edges: ...
      oracle: ...
      validation: ...
      completeness termination: ...
      output compression: ...
      context requirements: ...
  - commit 2:
      ...
```

architecture-principles 管「skill 有哪些 commits」；commit-structure-principles 管「每個 commit 內部是什麼形狀」。

---

## Skill 層的組合規格角色

加入 commit-structure-principles 後，skill 層的 intent / oracle_decl / edges 具有明確的組合規格角色：

- **Skill-level intent** = 整條 chain 的組合 intent（所有 commits 完成後，整體輸出是什麼）
- **Skill-level oracle_decl** = 關於整條 chain 的結構性未知（不歸屬於任何單一 commit 的感知缺口）
- **Skill-level edges** = commits 間的依賴關係與全局禁區

Skill 層不直接執行；它是組合規格，描述 commits 如何串聯成一個有意義的整體。

判斷問題：
```
「這個 intent / oracle / edge 是針對某個 commit，還是描述整條 chain 的組合屬性？」
  針對某 commit → 屬於該 commit 的對應元素，不屬於 skill 層
  描述整體 chain → 屬於 skill 層
```

---

## 失效條件

本 principle 宣稱能防止：commit 缺少必要的元素（尤其是 completeness termination 和 output compression 常被遺漏）；skill 層與 commit 層的信息歸屬混淆。

失效信號：
- agent 設計 commit 時自然展開七個元素，但某些元素反覆為空 → 可能是 commit 粒度設計問題，不是 commit-structure-principles 問題
- skill 層 oracle 與某 commit 的 oracle 高度重疊 → layer collapse，需重新識別歸屬

---

## 職責邊界

- 每個元素「寫什麼」的具體標準 → 由對應的 principles 負責（commit-principles、oracle-principles、validation-principles、completeness-principles、rework-principles）
- commit-structure-principles 只宣告「必須有這七個元素」，不定義每個元素的內容標準
