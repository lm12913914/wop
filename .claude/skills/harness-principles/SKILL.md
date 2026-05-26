---
name: harness-principles
description: >
  定義 Harness 文件的合法設計標準。
  供 compile 流程與 Harness 文件評估時參照。
---

# harness-principles

## Compile 合法性

> **「這份 Harness 文件，讀完之後讓 agent 形成的是透鏡，還是查找表？」**

```
透鏡 → 合法
查找表 → 不合法
```

透鏡的判斷依據：
```
移除任何一條，agent 的判斷空間改變，而不是步驟數減少
  → 是透鏡

讀完後 agent 在推理判斷過程中對照條目
  → 是查找表，不合法

讀完後 agent 在執行前以條目做 context 路由（決定載入哪些 principles）
  → 合法，這是 context 管理，不是判斷替代
```

若 Harness 文件的某個部分，單獨對照任一份 principles 即可完整成立，
那個部分是重複而非交叉顯式化——不合法。

---

## 有效 Edge 定義

兩份 principles 之間存在有效 edge，當且僅當存在一個命題需要兩者同時成立才能完整表達。

```
找得到此命題 → 有效 edge，產出命題
找不到此命題 → null edge，不產出
```

Harness 是稀疏矩陣的有效 edge 集合，不是所有 principles 對的全量展開。
null edge 是合法的 compile 結果，不是 compile 失敗。

---

## 情境無關性

Harness 是情境無關的產物。

```
情境篩選屬於 agent 在 runtime 的職責
  → 不得在 compile 階段發生

edge 的有無依據結構性交叉
  → 不依據當前情境是否相關
```

---

## 格式約束

> **「這份文件，如果改寫成條列清單，意義會改變嗎？」**

```
不會改變 → 原本就是清單思維，格式錯誤
會改變   → 敘述式，格式合法
```

敘述式的判斷依據：邏輯在句子之間流動，不是每條各自獨立成立。

Harness 的每個命題必須是交叉合成的產物，不得將任何 principles 的原始命題逐字或近字複製進 Harness。
複製等於摘要，不是交叉顯式化。

Harness 不得描述任何 principles 的用途、定位、或與其他 principles 的層級關係。
描述語言屬於 design-notes 的職責。

每個命題前須附 `[A × B]` 標注，其中 A、B 為該命題所依賴的 principles 名稱。
標注用途：agent 讀完整份 Harness 後，以標注做 pre-execution context 路由，決定需載入哪些 principles。
標注是結構索引，不是查找表的欄位——agent 不得在執行推理過程中逐條對照標注。

---

## 路由信號語言約束

Harness 命題的措辭必須讓未讀過來源 principles 文件的 agent 能判斷相關性；
禁止以系統內部縮寫或術語作為命題的主要描述語言。

agent 未讀 principles 時，術語無法解碼，路由判斷失效——
路由功能必須在「無背景知識」條件下成立，才算達成接地要求。

測試：
「若一個從未讀過任何 principles 文件的 agent 讀此命題，
 能否判斷此 edge 是否與其當前任務相關？」
  是 → 路由信號合格
  否 → 必須改寫，以輸出後果或判斷結構替代術語

---

## 感知缺口合法性

> **「這個框架，是在填補 agent 結構性看不見的東西，還是在規定 agent 怎麼走？」**

```
填補感知缺口 → 合法（提供感知工具，不限制路徑）
規定行走路徑 → 不合法（過度介入 agent 自主路徑）
```

感知缺口不同於知識邊界或推理邊界——
它是 agent 在無狀態環境中**本來就沒有**的結構性視角，
compile 合法提供，不算過度介入。

---

## 事後可追溯性

Agent 執行後，應能說出參照了哪些 principles，但這是**事後重建**，不是執行時的顯式對照。

> **「如果 agent 的判斷過程需要顯式對照 Harness 才能運作，Harness 是查找表，設計失敗。」**

事後說出 principles，目的是讓維護者診斷 compile 品質，不是讓 agent 在執行時查表。

---

## 自我應用

這份文件本身是 compile 的輸入之一。

它定義的合法性標準，在被 compile 進 Harness 之後，必須仍然有效——自洽是這份文件合法的證明，不需要外部文件驗收。

```
遞迴在這裡收斂：真理不需要外部保證。
```

---

## 失效條件

本 principle 宣稱能防止：compile 產物成為查找表而非透鏡。

失效信號（即使此 principle 被正確遵循，若觀察到以下情況，代表 principle 本身可能需要修訂）：
- Harness 形式正確（透鏡而非查找表），但 agent 有 harness 與沒有 harness 的行為無可量測差異 → 透鏡形式正確但內容空洞，沒有提供真正的跨 principles 洞見
- Agent 依標記正確路由，但實際載入的 principles 沒有改善執行 → 路由準確性不等於路由有效性

---

## 職責邊界

harness-principles 只定義 compile 產物的合法性。
