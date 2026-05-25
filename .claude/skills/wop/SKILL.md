---
name: wop
description: "WOP（Warrant Output Properties）系統的入口文件與 principles index。 說明 WOP 是什麼、為什麼存在、系統組成與如何開始使用。 呼叫時自動啟用 WOP 常駐 hook 機制。"
---

# WOP — Warrant Output Properties

WOP（Warrant Output Properties）——在執行前宣告輸出不變量的承諾。
每個 skill 的核心是 commits：結構性承諾先於執行，可驗收、帶義務、依類型有對應格式。
WOP 不是執行流程，是輸出空間的結構設計。

WOP 是一套 skill 設計架構。核心主張：skill 只定義 agent 不該進入的空間與任務完成的邊界，不規定路徑。

---

## 初始化

呼叫 `/wop` 時，執行以下步驟：

1. 建立 flag file：`touch .claude/.wop-active`（啟用 hook 機制）
2. 確認 `.claude/scripts/wop-submit.sh` 存在且 `settings.json` 已設定 UserPromptSubmit hook
3. 回報：「WOP 常駐機制已啟用。」
4. 若 flag file 已存在，跳過，繼續執行使用者的指令。

> Hook 機制說明：
> - UserPromptSubmit hook：每輪開始前注入兩條阻斷性條件（`wop-submit.sh`）
>   1. lens 尚未讀入時，必須先呼叫 lens skill
>   2. 任務執行必須以 proxy-wop 為入口（例外：以 WOP 系統本身為操作對象的任務可直呼對應 skill）
> - Flag file `.claude/.wop-active` 存在時 hook 才注入；呼叫此 skill 即視為啟用。
> - 與 personality-wop 共用同一個 UserPromptSubmit hook 觸發點，兩者獨立運作。

---

## 三層架構

```
Layer 1 — Principles（外骨骼）
  結構保證：定義合法標準、防止結構性失效
  天花板：管不到子空間內的推理深度

Layer 2 — Skills（操作編碼）
  編碼 domain-specific 執行邊界：
  劃分方式 + 綜合操作 + 終止條件
  天花板：管不到 model 在子空間裡走多遠

Layer 3 — Fixed Examples（深度錨點）
  住在 skill 內部的高品質走透案例
  補 Layer 1/2 都管不到的深度層
  天花板：model capability
```

三層失效模式正交，各自可獨立診斷。詳細職責邊界見 architecture-principles。

---

## 12 種結構類型

Commits 的承諾對象決定結構類型；類型決定 commit 的措辭格式。

| 類型 | 不變量對象 |
|------|-----------|
| 數學保證型 | 邏輯不變量 |
| 知識提取型 | 樣本不變量 |
| 幾何設計型 | 形狀不變量 |
| 領域分割型 | 覆蓋不變量 |
| 原則約束型 | 邊界不變量 |
| 保存型 | 轉化保存不變量 |
| 關係拓樸型 | 連結圖不變量 |
| 序列完整型 | 狀態遍歷不變量 |
| 層次一致型 | 跨層垂直一致性 |
| 對抗完整型 | 對抗覆蓋不變量 |
| 量化閾值型 | 數量下界 |
| 共振回聲型 | 位置對應不變量 |

**層次對應**：

```
橫跨層：數學保證型
元層次：原則約束型
形狀層：幾何設計型
覆蓋層：領域分割型 / 序列完整型 / 層次一致型
連結層：關係拓樸型 / 共振回聲型
內容層：知識提取型 / 保存型
計量層：量化閾值型
```

多種類型組合以 AND 語義宣告；主類型定義核心保證機制，補充類型定義次要不變量。
commit 措辭格式與識別信號詳見 `skill-creator-wop`。

**完整性強度**：12 種類型分類為枚舉依賴型完整——以「不同不變量對象」為掃描框架，無形式化窮盡保證。可能未覆蓋的方向：機率性不變量、湧現性不變量、過程合法性不變量。

**可論證性邊界**：WOP 保證「若結構選擇正確，則執行完整性可被論證」；但不保證「結構選擇本身正確」——選哪些 commits、不變量對象是否切題，是設計者的責任，不在 WOP 保證範圍內。

---

## Harness（整合視角）

`lens` 是所有 principles 的 compile 產物，包含任何單一 principles 都無法單獨呈現的跨越視角。透過 UserPromptSubmit hook 常駐注入，在所有判斷中持續使用。

讀入 lens 後，以 `[A × B]` 標注做 context 路由——決定需要深讀哪些 principles——再執行任務。

---

## 為什麼需要 WOP

傳統的 skill / prompt 設計有兩個失效模式：

**路徑規格化**：把每一步都寫死——告訴 agent 先做 A、再做 B、然後 C。LLM 能力進步後，這些規格不只多餘，還會成為阻力。

**清單取代目標**：把任務拆成步驟清單，但清單本身無法告訴你自己不完整——缺失的約束永遠不會自己浮現。

WOP 的解法：寫約束清單，不寫步驟清單。約束清單只說 agent 不能去哪（邊界）、走到哪算完（終止條件），路徑由 agent 自己決定。

完整運行的 WOP 系統（lens + proxy-wop + taste-standards + hooks）在結構上等價於 agent 架構。這個架構不是被設計出來的——它從「怎麼寫出好約束」這個問題出發，跟著原則走到底自然長出來。與手寫 agent 的根本差異：路由是推斷的，不是 hardcoded 的。新增 skill 不需要修改 orchestrator；退化時由 LLM 填空而非 exception。

---

## 系統組成

**Principles**（設計標準，給 skill 設計工具讀入）

```
sparse-principles
  → 約束合法性判斷

intent-principles
  → 目標存活與完整性終止條件

architecture-principles
  → WOP 整體設計規範、skill 結構定義

harness-principles
  → Harness 文件的合法設計標準

perspective-principles
  → intent 指定的視角合法性標準

ratchet-principles
  → 持久化輸出覆蓋的合法性標準

oracle-principles
  → oracle 域的歸屬標準與分類判斷規則

execution-principles
  → 執行中模糊與衝突的合法行為標準

averaging-principles
  → 需要深度輸出時，子空間枚舉的合法性標準

solidify-principles
  → Fixed Example 的固化合法性標準

layer-integrity-principles
  → 多層操作 skill 中，結構性結論與評估性操作的層次完整性標準

framing-principles
  → 執行前子空間識別的充分性標準

completeness-principles
  → 完整性保證強度的顯式化標準

validation-principles
  → 雙向驗收的通用標準

phase-splitting-principles
  → 複合任務 phase 切分合法性的判斷標準

grounding-principles
  → 核查步驟可靠性的結構性條件：區分 Type A（可觀察事實核查）與 Type B（依賴相同判斷框架的核查）

applicability-principles
  → 工具與原則適用性判斷的合法性標準：以任務性質為準，不得以表面特徵代理

ordering-principles
  → WOP skill 中步驟與相位順序約束的合法性標準：步驟順序由信息可用性蘊含，非流程慣例

abstraction-principles
  → 遇到現有抽象無法覆蓋新案例時的處理標準：尋找更一般性抽象，不得追加例外條款

mechanism-derivability-principles
  → 引入新 WOP 機制的合法條件：結構性不變量或終止條件必須無法從現有機制推導

evaluation-gated-principles
  → 迭代流程推進合法條件：推進前必須顯式評估當前結果差距，盲目重複不合法

commit-principles
  → commits 宣告合法性標準：描述輸出屬性的宣告合法，描述執行路徑的宣告不合法

invariance-principles
  → 輸出不變量識別標準：對所有有效執行路徑都成立的輸出屬性才是真正的不變量
```

**新增 principles 時，在此處補上路徑——wop-modifier 負責維護這份清單。**

**Skills**（可執行工具，以下僅供人類參考，不列入 principles index）

```
skill-creator-wop  → 從模糊意圖出發，引導建立 WOP 合規的 skill
wop-modifier       → 診斷和修改現有 principles 文件
compile-wop        → 整合所有 principles，產出 lens
taste-mining           → 提取 user 對指定 domain 的隱性品味標準，供 proxy-wop 的 commit 推導使用
proxy-wop              → 以 user 的品味標準為基礎，代替 user 面對任何任務
compile-taste-wop   → 整合所有品味 domain 標準，產出品味 lens 供 proxy-wop routing
```

---

## 如何開始

**建立新 skill 或修改現有 skill：** 呼叫 `skill-creator-wop`

**修改現有 principles：** 呼叫 `wop-modifier`（執行前需讀入所有現有文件）

**重新 compile Harness：** 呼叫 `compile-wop`，產出覆蓋 `lens/SKILL.md`

**判斷某條約束是否合法：** 用 sparse-principles 的核心問題：
> 「移除這條，agent 的有效探索空間會變大嗎？」
> 是 → 不合法（路徑規格）；否 → 合法（邊界定義）

---

## Skill 的基本結構

每個 WOP 合規的 skill 包含四個欄位：

```
intent      → 以可驗收結果或通用問題表達，不以清單表達（含完整性終止條件）
oracle_decl → agent 執行時結構性感知不到的事
commits     → 對輸出不變量的結構性承諾（正向宣告，依結構類型分組）
              取代舊版 validate：不是事後評分，而是執行前的可驗收義務
edges       → domain-specific 約束（禁區邊界 + 補充性約束）
```

**Commit 合法性三要件**（缺任一不合法）：
1. **執行前宣告**：設計時確定的，不是執行中生成的
2. **可被驗收**：有明確的「滿足／不滿足」判斷標準
3. **帶有義務性**：不得以「找不到合法的滿足方式」為由跳過