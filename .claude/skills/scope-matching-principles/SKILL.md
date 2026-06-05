# scope-matching-principles

資訊輸入範疇應與操作的認知需求範疇匹配。過大造成注意力稀釋，過小造成維度遺漏。
有效解法的充分條件是 context 真正隔離（agent 完全未曾 attend 到無關 context）；
告知 agent「忽略你看過的 token」不是有效解法——agents 無法 un-attend。

---

## 核心不變量 A：範疇匹配義務

對任何操作，資訊輸入範疇與認知需求範疇不匹配時，兩種失效必然發生其一：

**過大**（為窄範疇操作加載廣域 context）：
  注意力稀釋——相關信號被無關 context 均化，操作退化為 averaging。
  加載廣域 context 後嘗試「只關注相關部分」無效：
  agent 已注意到所有 context，過濾是事後認知，不是事前限制。

**過小**（缺少操作所需的跨越視角）：
  維度遺漏——操作在整體空間取平均而不自知，缺少識別跨越維度的觸發條件。

---

## 核心不變量 B：廣域判斷設計時完成並持久化

需要 full context 才能做好的判斷（如：哪些 edges 與此操作相關），
應在設計時（comprehensive context 可用時）一次性做完，判斷結果持久化。
Runtime 操作取出對應子集，不在壓縮 context 下重新評估廣域判斷。

持久化形式的例示：
  `## Lens Routing`（per-phase lens edge 清單）
  lens/SKILL.md（cross-principles harness）
  commit structure（per-commit 輸出不變量）

Runtime 重新評估廣域判斷的後果：
  在壓縮 context 下評估「什麼是相關的」→ 以當前 context 取平均 → 品質下降。

---

## 解法充分條件：Context 真正隔離

偵測到範疇不匹配時，有效解法必須確保 agent 在執行操作時完全未曾見過無關 context。

合法機制：
  獨立 subagent（主要機制）——fresh context，agent 從未 attend 到無關 context
  其他任何能確保「完全未見」的架構安排

不合法機制：
  指令式過濾（「請忽略 X，只看 Y」）——agent 已 attend 到所有 context，指令無法逆轉
  摘要替代（「以下是相關部分的摘要」）——若 agent 同時看得到完整原文，原文仍影響 attention
  在連續 context 中嘗試任何形式的「選擇性關注」——技術上是對全部 context 的 averaging

---

## 失效條件

本 principles 宣稱能防止：廣域 context 稀釋窄範疇操作信號；runtime 重新評估廣域判斷。

失效信號：
- 相關 edges 存在，但 agent 執行窄範疇操作時仍對全部 context 取平均
- 設計時已識別的相關子集，runtime 被「重新評估相關性」後得到不同結果
- 加了「請忽略不相關內容」的指令後，操作品質仍未提升

---

## 職責邊界

本 principles 不涵蓋：
- 廣域判斷在設計時如何識別哪些子集相關（屬 user oracle，依賴對 domain 的理解）
- Context 隔離架構的具體設計（由各 skill 的 subagent 策略決定）
