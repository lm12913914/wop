---
name: perspective-principles
description: >
  定義 intent 指定的視角合法性標準。
  供所有需要評估 intent 指定是否覆蓋充分視角的工具參照。
---

# perspective-principles

## 視角合法性

> **「這份 intent 指定，它所依賴的視角假設，有沒有被顯式化到足以讓缺口有機會被辨識？」**

```
有 → 合法
沒有 → 不合法
```

顯式化的判斷依據：
```
移除視角假設的陳述，intent 指定仍然成立
  → 假設是隱性的，尚未顯式化，不合法

視角假設的陳述存在，但換一個視角站進去，intent 會指定成不同的東西
  → 顯式化不足，缺口尚未有機會被辨識，不合法
```

---

## 職責邊界

perspective-principles 只定義 intent 指定的視角合法性。
