---
name: shell-delegation-principles
description: >
  定義空殼技能（shell skill）的合法設計標準：
  技能本身不直接執行核心操作，而是根據子技能可用性進行委派。
  供需要可插拔執行層的技能設計參照。
---

# shell-delegation-principles

**空殼技能將編排層（skill 結構）與執行層（具體工具/子技能）解耦——
子技能存在時委派，不存在時由 agent 直接執行；
兩條路徑必須在相同 commits 下通過驗收。**

## 空殼設計的合法性

1. 在 edges 中顯式宣告自身為空殼並定義委派路由規則
2. 路由規則形式：「若存在 [類型] 子技能 → 委派；否則 → agent 直接執行」
3. 核心 commits 必須對「委派」和「agent 直接執行」兩條路徑均成立（路徑獨立）

隱性空殼（未宣告路由規則但實際依賴子技能存在）不合法。

## 路徑獨立義務

空殼技能的 commits 宣告的輸出屬性必須在兩條執行路徑下均成立。
若某個輸出屬性只在路徑 A 時成立 → 不得進入 commits；
屬於子技能增強效果的 oracle 缺口，在 oracle_decl 中標示。

## 子技能可用性的 oracle 歸屬

「某操作是否存在對應子技能，且 agent 直接執行的品質是否足夠」
→ user oracle，在 oracle_decl 中宣告。

## 職責邊界

shell-delegation-principles 只定義空殼技能設計的合法性標準。
委派路由規則的具體形式與子技能識別方式由各 skill 的 edges 決定。
