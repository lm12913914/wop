---
name: oracle-principles
description: >
  定義 oracle 域的歸屬標準。
  供所有需要區分「agent 可自行判斷」與「需要 user 確認」的工具參照。
---

# oracle-principles

## Oracle 域定義

任何操作屬於以下其中一種性質：

```
結構性診斷（tool oracle 域）
  判斷 file 或 skill 在結構上是否健康
  → 客觀缺陷，tool 有完整判斷權，不需要 user 確認

內容生成（user oracle 域）
  決定補丁或約束的具體措辭
  → 只有 user 知道內容是否正確捕捉到意圖
  → 必須回 user 確認，不可單方面決定
```

跨越 oracle 邊界是感知邊界問題，不是能力問題。

---

## 分類判斷的歸屬

判斷某段內容「屬於哪個 oracle 域」這個動作本身，屬於 user oracle 域。

```
agent 無法確認 user 的意圖邊界
  → 性質判斷可以提出，不可單方面執行
  → 提出分類理由 → 等待 user 確認 → 才可採取行動
```

未經 user 確認的性質判斷，不得作為移除或修改的依據。

---

## 職責邊界

oracle-principles 只定義 oracle 域的歸屬標準。
