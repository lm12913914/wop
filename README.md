# WOP — Warrant Output Properties

一套以「結構性承諾」取代「導航步驟」的 AI Agent skill 設計架構。

核心主張：**commits** 只宣告輸出必須具備的結構屬性，不描述執行路徑；**edges** 可以包含執行路徑，但只有 agent 讀入 principles 後仍無法推導的部分才合法——能推導的是耦合，應移除。

---

## 為什麼需要 WOP

傳統 skill / prompt 設計有兩個失效模式：

**路徑規格化**：把每一步都寫死。LLM 能力進步後，這些規格不只多餘，還會成為阻力。

**清單取代目標**：把任務拆成步驟清單，但清單本身無法告訴你自己不完整——缺失的約束永遠不會自己浮現。

WOP 的解法：commits 宣告「輸出必須是什麼形狀」，不寫「每步怎麼走」的導航指令。edges 可以有執行路徑，條件是 agent 讀入 principles 後推導不出來——推導得出就是耦合，應從 skill 移除。終止條件對應 intent，不對應步驟清單。

**一個意料之外的觀察**：完整運行的 WOP 系統在結構上等價於一個 agent——lens 是 system prompt、ground-wop 是 execution orchestrator、skill 系統是工具集。但這個架構從來不是被設計出來的：WOP 從「怎麼寫出好約束」這個問題出發，跟著原則走到底，routing、orchestration 自然從第一性原理裡長出來。這說明 agent 的核心組件不是設計選擇，而是足夠嚴格的約束系統的必然結果。與手寫 agent 的根本差異：WOP 的路由是推斷的，不是 hardcoded 的——新增 skill 不需要修改 orchestrator。

**Sequential Chain 的排序來源**：SC 架構中，commits 的排序義務來自問題域的邏輯依賴——下游 commit 的不變量以上游的滿足為邏輯前提，在上游未滿足時無從評估——而非設計者的執行偏好。排序反映問題域的結構事實，不是對 LLM 執行順序的規格化：每個 commit 內部的達成方式完全開放，被約束的只有 LLM 無從繞過的問題域邏輯結構。

---

## 三層架構

```
Layer 1 — Principles（外骨骼）
  定義合法標準、防止結構性失效

Layer 2 — Skills（操作編碼）
  編碼 domain-specific 執行邊界：劃分方式 + 綜合操作 + 終止條件

Layer 3 — Fixed Examples（深度錨點）
  住在 skill 內部的高品質走透案例，補 Layer 1/2 管不到的深度層
```

---

## Skill 結構

每個 WOP 合規的 skill 包含四個欄位：

```
intent      → 以可驗收結果表達，不以清單表達
oracle_decl → agent 執行時結構性感知不到的事
commits     → 對輸出不變量的結構性承諾（正向宣告，依結構類型分組）
edges       → domain-specific 約束（禁區邊界 + 不可從 principles 推導的執行路徑）
```

---

## 任務執行：ground-wop

ground-wop 是所有非基礎建設 skill 的執行入口。每次執行，ground-wop 透過 think-wop 從任務情境動態生成 commits，再以 coverage-wop 補全遺漏維度——目標 skill 的 commits 欄位不進入執行，僅作為設計時參考。

兩種執行模式由 **oracle 問題的回答者** 決定：

```
任意任務
  │
  └── ground-wop
        │
        ├── Mode B（預設）
        │     think-wop 以任務情境生成 commits → coverage-wop 補全
        │     oracle 問題 agent 自問自答
        │
        └── Mode A（明確指定）
              elicit-wop 建立 A-source 表 → think-wop 以 A-source 生成 commits → coverage-wop 補全
              oracle 問題由 user 實際回答
```

**基礎建設工具**（skill-creator-wop / think-wop / internal-think-wop / compile-wop / renovate-wop / coverage-wop）直接呼叫，不透過 ground-wop。

---

## 如何開始

| 目標 | 呼叫 |
|---|---|
| 執行任意 WOP skill | `/ground-wop` |
| 建立新 skill | `/skill-creator-wop` |
| 修改現有 principles | `/wop-modifier` |
| 重新 compile Harness（lens） | `/compile-wop` |
| 翻新現有 skill | `/renovate-wop` |
| 了解 WOP 系統 | `/wop` |
