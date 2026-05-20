---
name: phase-splitting-principles
description: >
  定義複合任務 phase 切分合法性的判斷標準。
  供所有需要將複合任務切分為順序執行單元的 skill 參照。
---

# phase-splitting-principles

**任何宣稱將任務切分為多個 phase 的設計，phase 邊界必須由自包含移交產物確立，
不得由 context 管理需求或任意步驟劃定確立。**

---

## 自包含移交產物

Phase 邊界合法，當且僅當前置 phase 的產物是自包含的：

「若只提供此產物給沒有前置 phase 執行 context 的全新 agent，
 它能否完整執行後續 phase？」
  能 → 產物自包含，邊界合法
  不能 → 產物依賴前置 context，邊界不合法

不構成自包含產物的情形：
  只有在前置 phase 的執行 context 中才有意義的輸出
  正在進行中的分析過程、中間狀態
  只是「讀入過某些檔案」這個事實

---

## Phase 完整性

每個 phase 必須有獨立的終止條件，不依賴後續 phase 是否可以開始：

「此 phase 是否完成」的問題必須只依賴此 phase 自身的產物進行判斷
  → 不得以「下一個 phase 可以開始了」代替此 phase 的終止條件
  → 不得以「任務整體完成了一部分」作為此 phase 完成的依據

---

## Phase 依賴結構

Phase 之間的依賴必須是對產物的依賴，不得是對執行過程的依賴：

合法的依賴結構：
  線性：Phase A 的產物 → Phase B 的輸入
  並行：Phase A 的產物 → Phase B 的輸入，且 → Phase C 的輸入
  扇入：Phase A 的產物 + Phase B 的產物 → Phase C 的輸入

不合法的依賴：
  Phase B 的執行依賴「Phase A 執行時讀入的 context」
  → 不是產物依賴，是過程依賴，邊界不合法

---

## Phase 切分合法性

Phase 切分封閉了部分執行路徑，需要結構性收益抵銷代價：

合法：
  任務在此點有自然的交接語義
  交接點存在可被獨立命名與描述的自包含產物

不合法：
  以 context 管理為唯一理由切分（動機與任務結構無關）
  切分點沒有對應的自包含產物（只是任意劃定步驟邊界）

---

## Phase 切分的充分細緻性

若在一個已宣告的 phase 內部存在合法的 phase 邊界，此 phase 必須進一步切分：

「此 phase 內部是否存在一個點，其前置執行產物是自包含的，
 且此點之後的執行只需要此產物（不依賴前置執行 context）？」
  是 → 此點是合法的內部邊界，必須切分
  否 → 此 phase 粒度合法，不需要進一步切分

以粗粒度 phase 覆蓋多個自然切分點，不是合法的執行選擇——
這是切分識別的失效，等價於未識別出合法邊界就宣告切分完成。

---

## Phase 與 Step 的邊界

Phase 和 step 是兩種不同的執行單元：

  Phase = 有自包含移交產物的執行單元
  Step  = phase 內部的操作步驟，沒有獨立移交產物

判斷問題：
「移除這個執行單元，後續單元能在沒有它的執行 context 的情況下運作嗎？」
  能 → phase（有自包含產物）
  不能 → step（依賴 context，為 phase 內部結構）

---

## 職責邊界

phase-splitting-principles 只定義 phase 切分合法性的判斷標準。

Phase 切分的識別時機與具體操作方式由各 skill 的 edges 決定。
