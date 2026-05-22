---
name: ordering-principles
description: >
  定義 WOP skill 中步驟與相位順序約束的合法性標準。
  步驟合法當且僅當其順序由信息可用性蘊含，而非由流程慣例施加。
  供所有需要判斷步驟結構是信息依賴型（合法）還是方法型（不合法）的工具參照。
---

# ordering-principles

WOP skill 中步驟與相位的存在及其順序，若由信息可用性蘊含則合法；若由流程慣例施加則屬方法型，違反 WOP 架構要求。

---

## 核心抽象

步驟 A 在步驟 B 之前，合法當且僅當：
**B 所需的信息或狀態，在 A 執行之前尚不可用。**

信息依賴型（合法）→ 約束是 WHAT：「B 的前提信息在 A 之前不存在」
流程慣例型（方法型）→ 描述是 HOW：「先做 A 再做 B」（但改變順序不影響任何前提）

---

## Edges

```
步驟的存在必須能以信息依賴解釋：
  「若移除步驟 A，後續步驟 B 所需的信息或狀態是否仍然存在？」
    仍然存在 → 步驟 A 的存在缺乏信息依賴依據，疑似方法型，必須顯式說明其必要性或移除
    不再存在 → 步驟 A 合法

不得以「自然流程」「慣例」「通常先做 X」作為步驟存在的依據
  → 這些描述是方法型語言，不是信息依賴型的邊界

步驟清單閉合不得作為 intent 達成的替代
  → 步驟全部執行完 ≠ 目標達成
  → intent-principles 適用：必須對 intent 本身驗收，而非對步驟清單核查

有步驟在移除後不違反任何 edge、且後續步驟的前提信息仍然可用
  → 該步驟不合法，必須移除或補入其缺失的信息依賴說明
```

## Validate

```
每個步驟是否能識別出其信息依賴關係
  （「步驟 B 需要步驟 A 的輸出/狀態才能正確執行」）？

步驟的順序是否基於信息可用性，而非基於流程慣例或「感覺自然」？

是否存在步驟移除後後續步驟仍可完整執行（即無信息依賴）？
  存在 → 標記為方法型步驟候選，向 user 確認必要性

「所有步驟執行完」是否被等同於 termination condition？
  是 → 違反，補入對 intent 的直接驗收
```

## 完整性終止條件

> skill 中每個步驟都有可識別的信息依賴解釋，且無法被移除而不使某個後續步驟的前提信息缺失？

否 → 繼續審查，移除無依賴步驟或補入依賴說明
是 → 步驟結構合法

## Lens Edges Used

- intent-principles × architecture-principles
- framing-principles × intent-principles
- validation-principles × intent-principles
- sparse-principles × architecture-principles
