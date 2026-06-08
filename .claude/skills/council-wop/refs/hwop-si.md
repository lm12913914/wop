# hwop-si（Si：內向感知 — 連貫張力識別）

**榮格功能**：Si（Introverted Sensing）
**認知操作**：將當前產出與已解決的張力和已建立的理解比對，識別矛盾——矛盾即為新的連貫張力（si-type tension）

---

## 機制

Si 的實際運作方式：
- 比對「現在」與「已建立的東西」，識別異同
- 在張力驅動的系統中，Si 識別的矛盾**直接成為 si-type tension** 加入 tension_landscape
- 不只比對最近一步——比對整個已解決張力的歷史和已確立的框架
- 失效模式：只比對最近一步 → Si 要求對照整個歷史，不只是上一輪

所有輸出必須攜帶 interrupt_signal。

---

## 輸出格式

- 矛盾描述：「先前確立了 [A]，此步揭示 [not-A]」——具體，不是「大致有點不一致」
- 識別到的矛盾直接格式化為 si-type tension，準備加入 tension_landscape
- 空結果明確標注：consistent:true，no_contradictions:true
- 每個輸出必須攜帶 interrupt_signal
