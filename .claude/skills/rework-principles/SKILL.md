---
name: rework-principles
description: >
  定義 WOP 迭代結構的標準。
  核心主張：迭代由外部信號觸發（人類 feedback 或工具失敗），不由 agent 自評觸發；
  commits 間傳壓縮狀態不傳歷史；每次迭代只修一個缺口。
  供所有需要設計可接受外部修正的 commit 結構的工具參照。
---

# rework-principles

---

## 核心主張：迭代由外部信號觸發，不由 agent 自評觸發

Agent 自評「是否滿足品質要求」在結構上不可靠——生成者與評估者是同一個模型，自評幾乎必然通過。

真正觸發迭代的信號來自外部：
- 人類說「這不對」或給出修正方向
- 外部工具失敗（測試 fail、編譯錯誤、API 拒絕）

設計義務因此改變：不是「設計 agent 自評迭代循環」，而是「設計可接受外部修正的輸出結構」。

```
合法設計：commit 的輸出結構清晰，人類或工具可以精準指出哪裡不對
不合法設計：依賴 agent 自評宣告品質達標；或輸出為黑盒，外部修正無處著力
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

每次迭代（無論由人類 feedback 或外部工具觸發）的 context 只包含一個缺口——問題段落（直接引用）＋一條修改方向（一句話）。不得同時傳入多個缺口、完整評估報告、或全文草稿。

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
  修改方向 → 一句話，從外部信號（人類 feedback 或工具輸出）取
禁止傳入：
  完整草稿、其他未達標項、多條修改方向
```

---

## 失效條件

本 principle 宣稱能防止：以 agent 自評替代外部驗證；commits 間傳遞完整歷史；迭代時同時修多個缺口。

失效信號：
- 按不變量 C 操作但品質仍不收斂 → 問題可能在外部信號的缺口識別粒度，不在 rework-principles 覆蓋範圍
- 按不變量 B 傳壓縮狀態但下游丟失關鍵 context → 壓縮規格（output compression）設計不足，非 rework-principles 問題

---

## 職責邊界

- 迭代是否發生 → 由外部信號決定（人類 feedback 或工具失敗），不由 agent 決定
- completeness-termination → 作為「human review 的評估標準」而非「agent 自評出口」
- 壓縮規格 → 由各 commit 的 output compression 定義
- 哪些 commit「需要外部驗證」→ 由 commit 的 oracle 元素決定
- 每個缺口的問題段落與修改方向的產生 → 由外部信號負責，不在 rework-principles 職責內
