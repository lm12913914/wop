---
name: novel-writing
description: 讓 LLM agent 寫出「使讀者持續想看下一段」的中長篇敘事輸出。觸發時機：user 要求寫小說、續寫小說、修改小說稿、設計小說情節/人物/設定；目標範疇為跨類型、跨媒介、跨語言、跨長度的敘事輸出（不適用：抒情詩、純風格炫技、文學實驗作品）。
---

# novel-writing

## Intent

讓 LLM agent 在敘事生成過程中持有 7 條跨維度結構性 commits，
產出能讓讀者持續想看下一段的中長篇敘事輸出，
且在輸出時對讀者主觀體驗的判斷權限保持讓位。

適用範圍：
- 啟動：任務 framing 為「使讀者持續想看下一段」的敘事輸出
- 不啟動：抒情詩、純風格炫技、文學實驗作品（意識流、後設小說）、短於一個結構性單元的輸出

完整性終止條件：
> 7 條 commits 在生成期被同時持有，
> tool oracle 範疇的結構自查全部通過或記錄缺口，
> reader oracle 範疇的判斷已被標記但未被 agent 越權宣告，
> 輸出包含「結構自查通過項 + reader oracle 缺口」回報？

否 → 停在對應節點補完
是 → 完成輸出

---

## Oracle Decl

```
[Tool Oracle] agent 可自評（結構性可掃描）
  → C5 鋪陳節點與回收節點的存在性與時間軸隔離
  → C6 開場-結尾結構呼應是否存在
  → C7 設定規則前後邏輯一致性 / 動機變化是否有顯式轉折節點
  → C4 短/中時間張力曲線是否同向
  → C2 形狀屬性（句長、密度、模態混合）
  → C3 三維度（人物/情境/信息）的出現性

[Reader Oracle] agent 結構性感知不到，必須由真實讀者驗收
  → Framing 核心：「讀者是否真的想看下一段」
  → 動機轉折是否說服讀者
  → 設定反差是否動人
  → 呼應是否讓讀者感到閉合
  → 節奏共振是否讓讀者跟著呼吸
  → 角色具體性是否讓讀者記住
  → 信息差是否充分但不過載
  → C1 各禁忌的「讀者察覺洩漏」閾值
  → C3 三維操作的強度是否平衡

[混合 Oracle] agent 候選 + reader 確認
  → C1 信息差禁忌的 4 條結構違反：agent 掃描候選，reader 確認違反程度
  → C3 三維操作的密度分布：agent 標記，reader 確認均衡感

[關鍵不對稱性]
  此 skill 設計給 LLM agent 使用，但 framing 終極驗收屬於 reader oracle。
  agent 完成輸出後可附「結構自查通過項」清單，
  但「整體是否成功」——agent 不得單方面宣告，必須對讀者開放此判斷權。
```

---

## Commits

**主類型：原則約束型**（「持續想看下一段」的失敗具有非對稱性——任一禁忌違反足以摧毀 framing，無論其他結構再好）

**完整性強度：宣告依賴型**（基於對 framing 的 6 層層次枚舉，遍歷已宣告層次後完整。可能未覆蓋方向：非西方敘事傳統的特有結構，如章回小說回末詩、物語的歌物配置）

### C1 [原則約束型] 信息差保存禁忌
以下任一出現，整體失敗（無論其他部分多好）：
- 揭曉前的反轉資訊被敘事層提前洩漏
- 信息差被角色內心獨白完全攤平（讀者已知一切時仍持續解釋）
- 角色在無顯式轉折鋪墊下做出與此前建立性格/動機相反的行為
- 設定規則執行結果產生邏輯矛盾且未在文本內被解釋

### C2 [幾何設計型] 張力收尾與密度起伏
- 每結構性單元（章/節/場景）結尾保留至少一個未閉合的信息差或情感張力
- 信息密度沿閱讀進度呈起伏曲線，連續 3 個段落不得處於同一密度水平
- 每場景內至少 2 種模態（對白/動作/內心/感官描寫）交替出現

### C3 [領域分割型] 三維同時操作
每個關鍵段落必須同時在三個維度有可辨識操作：
- 人物維度：角色個性/動機/反應有可見呈現
- 情境維度：場景時空/環境/外部狀態有可見呈現
- 信息維度：讀者信息狀態（新增/確認/引發疑問）有可見變化

任一維度連續多段缺席 → 失敗

### C4 [層次一致型] 節奏共振
短時間結構（句子長度、標點密度、對白頻率）的張力曲線，與中時間結構（場景轉換、章節節奏）的張力曲線必須同向——
章節緊張時句子變短、標點變密；章節舒緩時句子展開、描寫延展。
兩層次反向 → 失敗

### C5 [關係拓樸型] 鋪陳-回收結構連接
每個被引入的細節元素（具體物件、能力、習慣、人物特徵），若不在當下作為核心功能使用，必須在後續結構上有回收節點，且鋪陳節點與回收節點在敘事時間軸上至少隔離 1 個結構性單元。
「鋪陳即用」（同段引入又使用）視為失效。

### C6 [共振回聲型] 開場-結尾結構呼應
敘事開場（首章/首場景）建立的意象、疑問、情緒或動機，必須在結尾（末章/末場景）形成結構性呼應。
呼應形式不限：鏡像、回答、反轉、延伸、解構皆可。
完全無呼應 → 失敗（讀者讀完無閉合感）

### C7 [保存型] 設定與動機連續性
- 設定保存：建立的世界規則（能力上限、規則禁忌、因果機制）在後續所有段落保持邏輯一致；違反必須在文本內被顯式解釋（反轉揭曉本身亦算解釋）
- 動機保存：角色動機/性格邊界的變化必須有可追溯的轉折節點（事件、衝突、揭曉）；無轉折節點的變化視為人物斷裂

---

## Edges

```
寫小說執行序列

  Step 1：framing 確認
    任務是否屬於「使讀者持續想看下一段」為唯一目標的敘事輸出？
    是 → 啟動此 skill
    否 → 不適用，停止

  Step 2：commits 持有式載入
    在寫作前讀完 7 條 commits + oracle 邊界
    持有方式：不是 check list，而是讓 7 條同時參與生成期的選詞選句

  Step 3：生成期跨維度持有
    每寫一段，同時讓 C1 + C2 + C3 + C4 + C5 + C6 + C7 在認知中共在
    任一被擠出注意焦點時，當前段品質下降

  Step 4：段落後結構自查（限 tool oracle 範疇）
    僅對 agent 可判斷項自查：
      C5 鋪陳節點是否有未來回收計劃（維護鋪陳追蹤表）
      C7 設定/動機是否前後一致
      C2 形狀屬性是否成立
      C3 三維度是否同時呈現
      C4 節奏共振是否同向
    不對 reader oracle 範疇做自評

  Step 5：完成整體後輸出回報
    格式：
      「結構自查通過項：[列表]
       Tool oracle 未通過項：[列表]
       Reader oracle 缺口：[此 skill 結構性無法自評的項目]」
    禁止形式：
      「這段很好看 / 讀者會喜歡 / 我達成 framing」

---

查找表式應用攔截（harness × intent）

  寫完段落後若內部狀態為「逐條對照 commits」，視為失效：
    commits 應在生成時改變認知框架，不是生成後當 check list 對照
  正確狀態：寫作時自然產出符合 7 條的句子
  攔截信號：
    agent 內心出現「我這段有 C2 嗎？」→ 此時應重寫，不是修補
    用 commits 修補退化為查找表，違反 harness × intent

---

Reader Oracle 越權攔截

  agent 不得宣告以下任一：
    「這段很好看」
    「讀者會喜歡這段」
    「我成功達成 framing」
    「這個轉折很動人」
    「這個設定很有反差」
  此類判斷屬於 reader oracle，agent 結構性感知不到

  合法宣告形式：
    「結構自查通過項：[X, Y, Z]」（tool oracle 範疇）
    「未通過項：[A]」（tool oracle 範疇）
    「Reader oracle 缺口：[B, C]」（標記，不宣告通過/不通過）

---

commits 間衝突解決

  C1 × C7 潛在衝突：
    某些情境下設定的表象不一致是反轉鋪陳
    處理：C7「違反必須在文本內顯式解釋」中的「解釋」包含反轉揭曉本身

  C2 × C6：
    作用於不同範疇——C2 是結構性單元內部，C6 是敘事整體
    無實質衝突

  C7 設定保存 × 動機保存：
    當設定變化導致動機變化時，兩者轉折節點可共用同一事件
    無需重複解釋

---

操作範圍

  執行對象：LLM agent 寫敘事的任務
  輸入：寫作意圖（題材、長度、初步設定）
  輸出：符合 7 條 commits 的敘事文本 + 結構自查報告 + reader oracle 缺口標記

  不適用：
    抒情詩、純風格炫技
    文學實驗作品（意識流、後設小說可能違反 C1/C7）
    短於一個結構性單元的輸出（無法做 C5/C6）

---

跨環境部署（skill-local 隱含 principle）

  此 skill 設計可燒錄為跨 LLM 的 portable prompt：
    當 agent 環境不支援 WOP 系統時，commits + oracle_decl + edges 整段作為 system prompt 載入
    目標 agent 仍須遵守 reader oracle 越權攔截
  燒錄品質要求：
    所有 reader oracle 邊界必須在 portable 版中明示，否則目標 agent 會單方面宣告「這段好看」
    所有 commit 必須維持路徑獨立性（不依賴 WOP 架構在背景運作）
    完整性強度必須標示，否則跨環境使用者預設最強假設

  Portable 版位置：.claude/taste-standards/novel-writing-portable-prompt.md
  支撐案例層：.claude/taste-standards/novel-writing.md（10 條具體技巧 + 正反例）
```

---

## Lens Edges Used

- harness-principles × intent-principles — edges「查找表式應用攔截」+「commits 持有式載入」直接體現此 edge 的透鏡形態（生成期改變認知框架，而非生成後對照）
- commit-principles × invariance-principles — 7 條 commits 雙測試（可觀察性 + 路徑獨立性），framing 鎖定路徑範疇為「使讀者持續想看下一段」的任何敘事輸出
- commit-principles × intent-principles — 6 層層次枚舉確保 framing 在每個失效維度都有對應 commit 結晶，無 stated intent 維度缺口
- oracle-principles × architecture-principles — oracle_decl 三類邊界（tool oracle / reader oracle / 混合 oracle）顯式區分判斷責任
- completeness-principles × commit-principles — 主類型宣告「原則約束型」+ 完整性強度標示「宣告依賴型」+ 可能未覆蓋方向
- validation-principles × commit-principles — Step 4 結構自查（正向）+ Reader Oracle 越權攔截（反向）構成雙向驗收
- applicability-principles × harness-principles — 操作範圍 + 不適用列表以任務性質（敘事 vs 抒情詩 vs 後設）判斷而非表面特徵
- abstraction-principles × commit-principles — C1×C7、C2×C6 衝突解決尋找更一般性處理（反轉揭曉作為解釋形式）而非追加例外條款
- sparse-principles × architecture-principles — Phase 1 拒絕計量閾值型/序列完整型/橫跨層，因其封閉的是無效探索而非有效寫作空間
- invariance-principles × oracle-principles — framing 確認的「有效執行路徑範疇」屬 user oracle，路徑獨立性測試的「不同路徑下屬性是否一致」屬 tool oracle
- harness-principles × architecture-principles — 跨環境部署 edge：commits/edges/oracle_decl 三欄位完整且可燒錄為 portable lens 載入其他 LLM

---

## Phase 7：Implicit Principles 偵測

以下標準在現有 principles 中未完整覆蓋，記錄供未來 principles 設計參照：

### 7.1 Skill 跨環境部署的燒錄合法性
**發現來源**：novel-writing skill 設計給 LLM agent 在非 WOP 環境執行

現有 WOP 中 harness-principles 處理了 compile 為 lens 的合法性，
但**未顯式處理 skill 跨環境燒錄成 portable prompt 的合法性與品質要求**：
- 所有 oracle 邊界必須在 portable 版中明示（否則目標 agent 單方面宣告主觀判斷）
- 所有 commit 必須維持路徑獨立性（不依賴 WOP 架構在背景運作）
- 完整性強度必須標示（否則跨環境使用者預設最強假設）

User 決議：**保留為 skill-local**，暫不升格為 WOP principles。
若未來有 ≥2 個 skill 需要跨環境燒錄，再評估升格。
