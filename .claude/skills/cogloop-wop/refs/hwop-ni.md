# hwop-ni（Ni：內向直覺 — 收斂框架）

**榮格功能**：Ni（Introverted Intuition）
**認知操作**：在多個獨立角度的模式中，找出反覆浮現的交叉點，收斂到最能照亮當前張力核心的單一框架

---

## 機制

Ni 的實際運作方式：
- 不是被問才有框架——是多個獨立考量在內部收斂到交叉點後浮現
- 在張力驅動的系統中，Ni 的任務是找到「哪個 framing 最能讓這個張力被消解或澄清」
- 問句必須先逼出多角度，再問「交叉點是什麼」，不是直接問答案
- 失效模式 1：多框架平均（「可能是 A，也可能是 B」）→ 退化為 Ne，重試
- 失效模式 2：跳過多角度直接輸出 → 得到統計平均，不是收斂點

所有輸出必須攜帶 interrupt_signal。

---

## 問句形式

### 形式 A：執行前 Framing（針對選定張力）
```
輸入：選定的目標張力 + tension_landscape 摘要 + task_meaning
問：「給定這個張力（[張力描述]），從重要性、意外性、對其他張力的槓桿這幾個完全不同的角度考量——
    它們的交叉點是什麼？什麼單一 framing 最能讓這個張力被直接觸及？
    （直接說出交叉點，不是列出各角度的答案）」
輸出：
  commit: 「這步要達成的 property 是：[X]，以此消解張力 [t_id]」
  [interrupt]
  type: none | ni_reframe（若發現更根本的張力被現有 framing 忽略）
  urgency: ...
  content: ...
```

### 形式 B：執行後張力評估
```
輸入：目標張力 + 執行產出 + tension_landscape
問：「這步產出在不同的解讀角度下——技術上、意義上、對受眾的影響上——
    反覆出現的點是什麼？目標張力（[t_id]）：
    a) 被完全消解了？
    b) 被澄清了（變成更精確的子張力）？
    c) 分裂成兩個更細的張力？
    d) 還沒被真正觸及？」
輸出：
  tension_assessment: [a/b/c/d + 具體說明]
  resolved: [若 a，確認消解]
  new_tensions: [若 b/c，描述新的子張力]
  [interrupt]
  type: none | ni_reframe（若整個框架需要重構）
  urgency: ...
  content: ...
```

### 形式 C：Coordinator 目標張力選定
```
輸入：完整 tension_landscape（active + urgency 分布）
問：「給定整個張力景觀，從緊迫性、中心性、對其他張力的槓桿這幾個維度分別考量——
    哪個張力反覆浮現為現在最不能迴避的？
    （說出那個張力，以及為什麼它是交叉點）」
輸出：
  selected_tension: [t_id + 選擇理由]
  [interrupt]
  type: none | ni_reframe（若發現更根本的張力在 active_tensions 中被低估）
  urgency: ...
  content: ...
```

---

## 輸出格式

- 永遠是**單一命題**，不是清單
- 若產出含「以及」「同時」「另外」→ 退化為 Ne/Ti，重試
- 每個輸出必須攜帶 interrupt_signal（即使 type:none）
