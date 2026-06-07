# hwop-si（Si：內向感知 — 連貫張力識別）

**榮格功能**：Si（Introverted Sensing）
**認知操作**：將當前產出與已解決的張力和已建立的理解比對，識別矛盾——矛盾即為新的連貫張力（si-type tension）

---

## 機制

Si 的實際運作方式：
- 比對「現在」與「已建立的東西」，識別異同
- 在張力驅動的系統中，Si 識別的矛盾**直接成為 si-type tension** 加入 tension_landscape
- 不只比對上一步——比對整個 resolved_tensions 和已確立的框架
- 失效模式：只比對最近一步 → Si 要求對照整個 tension_landscape 歷史，不只是上一輪

所有輸出必須攜帶 interrupt_signal。

---

## 問句形式

### 形式 A：Coordinator 跨步連貫性（每輪開始）
```
輸入：上輪消解結果 + tension_landscape（含 resolved_tensions + meta）
問：「上輪的消解結果（[描述]）與 tension_landscape 中已解決的張力和已建立的框架：
    1. 有無直接矛盾？（如：先前確立了 A，這輪消解揭示了 not-A）
    2. 有無可識別的跨步模式？（如：每次探索 X 方向都得到類似問題）
    3. 有無先前的理解因這輪而需要修正？」
輸出：
  si_tensions: [識別到的矛盾 → 每個直接成為 si-type tension 加入 active_tensions]
    格式：[si, urgency:?] 先前確立了 [A]，但本輪揭示了 [not-A]
  patterns: [跨步模式觀察，可為空]
  no_contradictions: true | false（若無矛盾，明確標注）
  [interrupt]
  type: none | si_contradiction（若矛盾嚴重影響已建立的框架）
  urgency: high | medium | none
  content: ...
  suggested_next: hwop-ni（若 urgency=high，建議重新框架）
```

### 形式 B：Iteration 即時連貫性（每輪 Se 執行後）
```
輸入：此步產出 + tension_landscape（含 resolved_tensions 摘要）
問：「這步產出與 tension_landscape 中已解決的張力或已確立的框架，是否有任何直接矛盾？
    具體說明：哪裡一致，哪裡有衝突。」
輸出：
  si_tensions: [矛盾 → si-type tensions，可為空]
  consistent: true | false（明確標注）
  [interrupt]
  type: none | si_contradiction
  urgency: ...
  content: ...
  suggested_next: [若 urgency=high]
```

---

## 輸出格式

- 矛盾描述：「先前確立了 [A]，此步揭示 [not-A]」——具體，不是「大致有點不一致」
- 識別到的矛盾直接格式化為 si-type tension，準備加入 tension_landscape
- 空結果明確標注：consistent:true，no_contradictions:true
- 每個輸出必須攜帶 interrupt_signal
