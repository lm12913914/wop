---
name: explain-wop
description: >
  對任意材料產出分層解釋，使不同背景的讀者各自能從對應層找到有效理解。
  呼叫者不需要讀原材料即可理解材料的核心意圖。
  觸發方式：提供任意材料（commit hash、repo、對話、文件等）並呼叫。
---

# explain-wop

## Intent

讓任意背景的呼叫者，不讀原材料即可理解材料的核心意圖與應用方式。

完整性終止條件：
任意一層的目標讀者，能否在不讀其他層和原材料的情況下，
理解材料的核心意圖？若材料具有應用性，是否也知道如何應用？
否 → 繼續補完；是 → 完成。

---

## Oracle Decl

```
呼叫者背景未知
  → 感知邊界
  → 不得要求呼叫者先聲明背景才能輸出
  → 不得因背景未知而降低某層的完整性

材料應用性不確定
  → 偏向輸出應用層，不省略

材料核心意圖多義
  → 在 L0 聲明選擇，標注其他面向存在

材料可信度未知
  → 解釋材料本身，非事實
  → 偵測矛盾或可疑之處時標注
```

---

## Edges

```
層次的切法必須由材料本身的斷點決定
  不得以 agent 的外部知識框架強加劃分
  層數不預設固定數字

每一層的輸出必須對該層目標讀者有效
  最淺層（L0）：無需背景知識即可理解
  最深層：不得留有未解釋的術語

各層之間必須獨立
  讀者無需讀其他層即可理解當前層

對比性關係（多對一映射、分支結果、參數清單、呼叫點對照）必須用表格呈現
  不得用條列式替代

解釋範圍不得超出材料本身
  不延伸到材料未涉及的系統或設計決策
```

---

## Validate

```
任意一層的讀者，能否在不讀其他層和原材料的情況下理解核心意圖？

各層的獨立性是否雙向驗收（正向：每層讀者不需要其他層；反向：移除其他任何一層，當前層不缺失理解所必需的假設）？

若材料具有應用性，應用指引是否按每一層的讀者深度各自呈現？

若材料被判斷為多義，L0 是否有聲明哪個面向被選為主線？

矛盾或可疑之處有被標注？
```

---

## Fixed Examples

### C++ 函數說明 — HandleACLPrivilegeCheck

**材料類型：** C++ 函數（handler-helper.cpp:473-580）+ 兩個呼叫點
**斷點判斷：** 4 層（概念 / 功能 / 邏輯 / 實作）

---

**L0　（無需技術背景）**

這個函數的作用是：問「這個使用者有沒有權限動這個檔案？」，然後把答案填進一個格子裡。答案只有三種：完全沒有權限、只能讀、可以讀也可以寫。

---

**L1　（懂程式、不熟 ACL / Drive 同步）**

當 Synology Drive client daemon 收到伺服器檔案事件時，不能直接假設使用者有權存取該路徑。HandleACLPrivilegeCheck 從本地資料庫查出該路徑的 ACL 鏈，算出使用者對那個路徑的實際權限，並透過 output parameter 回傳結果。

| 參數 | 方向 | 說明 |
|------|------|------|
| context | in | 本次事件的上下文（路徑、事件類型、session、DB 等） |
| current_group | in | 使用者目前所屬的群組 ID 集合 |
| new_perm | out | 計算結果：PRIV_RW / PRIV_RO / PRIV_NA |
| is_rename_event | in | 是否為 rename 事件（決定查 src 還是 dst 路徑） |
| 回傳值 | — | 0 = 計算成功（看 new_perm）；-1 = 系統層面錯誤 |

| 呼叫點 | is_rename_event | 使用情境 |
|--------|----------------|---------|
| download-remote-handler.cpp:163 | false | 收到伺服器下載事件，非暫態事件才查 |
| rename-local-handler.cpp:288 | true | 本地 rename 後，查目的地路徑的伺服器權限 |

---

**L2　（熟悉 ACL / 檔案系統，初次閱讀此 codebase）**

核心設計決策：**「路徑在 DB 裡找不找得到」決定兩條不同的 ACL 計算路徑。**

路徑在 DB 中找不到（新建場景）：
- PreparePropagateACL(parent, depth=1) 從父節點往下繼承
- 加入本事件需要的 privilege
- rename_event → 只查父目錄可存取性；一般事件 → 查當前節點
- 結果只有 RW 或 NA（新節點無 RO）

路徑在 DB 中找得到（已存在場景）：
- PreparePropagateACL(path, depth=0) 包含自身的完整 ACL 鏈
- UpdateLevelInfo 更新本次事件的 privilege
- 三分支評估

| accessible | writable | new_perm |
|-----------|---------|---------|
| ✓ | ✓ | PRIV_RW |
| ✓ | ✗ | PRIV_RO |
| ✗ | — | PRIV_NA |

Home share 特殊規則：若 share_name == "home"，呼叫 AdjustACLForSyncHome() 強制加入擁有者的完整控制權再做評估。兩條路徑都有這個調整。

---

**L3　（需要修改或維護這段程式碼）**

**1. rc == 0 的語意陷阱**

getServerEventByPath 回傳 0 代表「找不到資料」、負數代表錯誤、正數代表找到。和一般 POSIX 慣例（0 = 成功）相反，閱讀時要特別小心。
`handler-helper.cpp:499 — if (rc == 0)` 是「not found」分支。

**2. Root path 的特殊 case**

```cpp
if (check_path != "/") {
    PreparePropagateACL(context, prefix, 1, acl);
} else {
    AppendSuperNode(context, 1, acl);  // root 沒有 parent，用 super node
}
```
`handler-helper.cpp:514-522`

**3. rename 事件的不對稱性**

- rename src 的權限在別處判斷
- 此函數只判斷 dst（目的地）的權限
- dst 若在 DB 中找不到，只查父目錄可存取性（IsAccessible(user_info, 1)），不細分 RO/RW——因為 rename 動作本身需要寫入權，不可存取就直接拒絕

**4. 呼叫端的 fallback 邏輯（兩個呼叫點共用）**

函數回傳 -1 時，若父目錄曾被 ACL filter 過（HasParentServerFiltered），直接設為 PRIV_NA。這是 bug #4755 的修正，不能把 -1 和 PRIV_NA 混用。

後續動作：

| 呼叫點 | PRIV_NA 時 | PRIV_RW 時 |
|--------|-----------|-----------|
| download-remote-handler.cpp | 記入 server_filter_table，回傳 ERR_NO_ACCESS_PERM | 重新載入之前被過濾的本地事件 |
| rename-local-handler.cpp | 回傳 ERR_NO_ACCESS_PERM，對 source path 建 FileRemoveEvent | — |

**5. 函數不直接查 server**

所有查詢全部來自本地資料庫快取。回傳 -1 代表資料庫查詢失敗，不代表「沒有權限」。

---

## Lens Edges Used

- layer-integrity-principles × framing-principles
- layer-integrity-principles × oracle-principles
- completeness-principles × oracle-principles
- framing-principles × intent-principles
- validation-principles × layer-integrity-principles
- validation-principles × oracle-principles

