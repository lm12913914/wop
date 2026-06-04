---
name: rework-principles
description: >
  定義 WOP commit 達成機制的結構標準。
  核心主張：rework 是設計義務，不是例外處理；commits 間傳壓縮狀態不傳歷史；每次迭代只修一個缺口。
  供所有需要設計有品質要求的 commit 的達成機制的工具參照。
---

# rework-principles

---

## 核心不變量 A：Rework 是設計義務

任何有品質要求的 commit，設計時就必須預先設計「生成 → 評估 → 重寫」的迭代循環。不得依賴「第一次就對」。

```
合法設計：commit 的達成機制包含迭代循環（生成 → 評估 → 重寫），循環終止條件由 completeness termination 定義
不合法設計：commit 假設一次生成就能滿足屬性，無重做機制
```

「第一次就對」不是優化，是賭注。有品質要求的 commit 在結構上要求迭代——這不是實作細節，是 commit 設計的一部分。

判斷問題：
```
「這個 commit 的達成機制是否預設了迭代循環？」
  是 → 合法設計，rework 是設計的一部分
  否 → 不合法，commit 的品質保證依賴運氣
```

---

## 核心不變量 B：Commits 間傳壓縮狀態，不傳歷史

下游 commit 的執行 context 只包含上游 commit 的壓縮輸出，不是完整執行歷史。

傳完整歷史的後果：
- 下游 agent 對所有歷史版本取加權平均
- 每個迭代的改善被歷史均值拉回
- 品質提升被稀釋，不收斂

```
合法：下游 context = 壓縮摘要（約 100 字）＋ 傳遞元素（由 output compression 定義）
不合法：下游 context = 前一 commit 的完整執行歷史
```

壓縮規格的設計責任在 output compression 元素（commit-structure-principles 定義）。rework-principles 只宣告「必須壓縮」。

---

## 核心不變量 C：每次迭代只收一個缺口

每次 rework 迭代的 context 只包含一個缺口——問題段落（直接引用）＋一條修改方向（一句話）。不得同時傳入多個缺口、完整評估報告、或全文草稿。

傳入多個缺口的後果：
- agent 對所有問題取加權平均，每個問題都改了一點，沒有一個改好
- 迭代無方向，每輪產出漂移

傳入完整草稿的後果：
- 重寫的 context 被全文稀釋，改動範圍蔓延
- 無法精準驗收單一缺口是否關閉

材料規格：
```
每次迭代傳入：
  問題段落 → 從草稿直接引用，不改動
  修改方向 → 一句話，從評估結果取
禁止傳入：
  完整草稿、其他未達標項、多條修改方向
```

---

## 失效條件

本 principle 宣稱能防止：rework 被視為例外處理而非設計義務；commits 間傳遞完整歷史；迭代時同時修多個缺口。

失效信號：
- 按不變量 C 操作但品質仍不收斂 → 問題可能在評估階段的缺口識別粒度，不在 rework-principles 覆蓋範圍
- 按不變量 B 傳壓縮狀態但下游丟失關鍵 context → 壓縮規格（output compression）設計不足，非 rework-principles 問題

---

## 職責邊界

- 迭代次數上限 → 由各 commit 的 completeness termination 定義
- 壓縮規格 → 由各 commit 的 output compression 定義
- 哪些 commit「有品質要求」→ 由 commit 的 validation 元素決定
- 每個缺口的問題段落與修改方向的產生 → 由評估階段負責，不在 rework-principles 職責內
