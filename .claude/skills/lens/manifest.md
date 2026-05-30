# lens manifest

Scope: 18 principles files, C(18,2)=153 pairs.

## architecture-principles pairs（本次 recheck，arc 已修改）

| pair | status | note |
|---|---|---|
| architecture-principles × abstraction-principles | valid_edge | stable |
| architecture-principles × applicability-principles | valid_edge | stable |
| architecture-principles × averaging-principles | valid_edge | stable |
| architecture-principles × commit-principles | valid_edge | edge updated — Sequential Chain vs Output Property 可觀察性測試對象差異 |
| architecture-principles × commit-structure-principles | valid_edge | edge updated — 七元素語義義務隨架構類型條件性改變 |
| architecture-principles × completeness-principles | valid_edge | stable |
| architecture-principles × harness-principles | valid_edge | stable |
| architecture-principles × intent-principles | valid_edge | stable |
| architecture-principles × invariance-principles | valid_edge | edge updated — 路徑獨立語義範圍隨架構類型不同 |
| architecture-principles × mechanism-derivability-principles | valid_edge | stable |
| architecture-principles × oracle-principles | valid_edge | stable |
| architecture-principles × perspective-principles | valid_edge | stable |
| architecture-principles × ratchet-principles | valid_edge | stable |
| architecture-principles × rework-principles | valid_edge | stable |
| architecture-principles × solidify-principles | valid_edge | stable |
| architecture-principles × sparse-principles | valid_edge | stable |
| architecture-principles × validation-principles | valid_edge | stable |

## null edges（15 條，全部 stable）

| pair | status |
|---|---|
| validation-principles × sparse-principles | null_edge |
| mechanism-derivability-principles × intent-principles | null_edge |
| mechanism-derivability-principles × harness-principles | null_edge |
| invariance-principles × harness-principles | null_edge |
| mechanism-derivability-principles × perspective-principles | null_edge |
| applicability-principles × ratchet-principles | null_edge |
| abstraction-principles × averaging-principles | null_edge |
| commit-principles × averaging-principles | null_edge |
| applicability-principles × solidify-principles | null_edge |
| abstraction-principles × solidify-principles | null_edge |
| mechanism-derivability-principles × solidify-principles | null_edge |
| applicability-principles × commit-principles | null_edge |
| applicability-principles × invariance-principles | null_edge |
| commit-structure-principles × harness-principles | null_edge |
| rework-principles × harness-principles | null_edge |

## 其他 121 組 valid edges（stable，非 arc pairs，非 null edges）

status: stable — 所有條目保留自上次 compile，本次未重新掃描（無涉 arc 之修改）。

涵蓋的 principles 組合：abstraction, applicability, averaging, commit-principles, commit-structure-principles, completeness, harness, intent, invariance, mechanism-derivability, oracle, perspective, ratchet, rework, solidify, sparse, validation 之間的兩兩 valid edges（排除上述 null edges）。
