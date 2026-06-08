# lens manifest

Scope: 25 principles files, C(25,2)=300 pairs. 153 stable pairs (pre-convergence-closure) + 18 convergence-closure pairs + 39 pairs (deficiency-tracing-principles + scope-matching-principles) + 90 pairs (coordinator-purity-principles + independent-rederivation-principles + asymmetric-termination-principles + scope-rejection-principles，compile-wop 已完成，24 valid_edge + 66 null_edge)。全部 300 配對已覆蓋。

## commit-structure-principles pairs（本次 recheck，cs 措辭補丁）

| pair | status | note |
|---|---|---|
| commit-structure-principles × abstraction-principles | valid_edge | stable — recheck 確認 edge 不變（P1 補丁未改變語義範疇） |
| commit-structure-principles × applicability-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × architecture-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × averaging-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × commit-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × completeness-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × harness-principles | null_edge | stable |
| commit-structure-principles × intent-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × invariance-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × mechanism-derivability-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × oracle-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × perspective-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × ratchet-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × rework-principles | valid_edge | recheck 確認 edge 不變（rework-principles 刪除不變量 A，命題已更新反映外部信號觸發模型） |
| commit-structure-principles × solidify-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × sparse-principles | valid_edge | stable — recheck 確認 edge 不變 |
| commit-structure-principles × validation-principles | valid_edge | stable — recheck 確認 edge 不變 |

## architecture-principles pairs（上次 recheck，arc 已修改）

| pair | status | note |
|---|---|---|
| architecture-principles × abstraction-principles | valid_edge | stable |
| architecture-principles × applicability-principles | valid_edge | stable |
| architecture-principles × averaging-principles | valid_edge | stable |
| architecture-principles × commit-principles | valid_edge | edge updated — Sequential Chain vs Output Property 可觀察性測試對象差異 |
| architecture-principles × commit-structure-principles | valid_edge | stable |
| architecture-principles × completeness-principles | valid_edge | stable |
| architecture-principles × harness-principles | valid_edge | stable |
| architecture-principles × intent-principles | valid_edge | stable |
| architecture-principles × invariance-principles | valid_edge | edge updated — 路徑獨立語義範圍隨架構類型不同 |
| architecture-principles × mechanism-derivability-principles | valid_edge | stable |
| architecture-principles × oracle-principles | valid_edge | stable |
| architecture-principles × perspective-principles | valid_edge | stable |
| architecture-principles × ratchet-principles | valid_edge | stable |
| architecture-principles × rework-principles | valid_edge | recheck 確認 edge 不變（rework-principles 修訂，命題已更新） |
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

## 其他 valid edges

涵蓋的 principles 組合：abstraction, applicability, averaging, commit-principles, commit-structure-principles, completeness, harness, intent, invariance, mechanism-derivability, oracle, perspective, ratchet, rework, solidify, sparse, validation 之間的兩兩 valid edges（排除上述 null edges）。

**Rework-principles 相關配對**（本次 recheck，rework-principles 刪除不變量 A，命題已全部更新）：
rework × abstraction、rework × applicability、rework × averaging、rework × commit-principles、rework × completeness、rework × intent、rework × invariance、rework × mechanism-derivability、rework × oracle、rework × perspective、rework × ratchet、rework × solidify、rework × sparse、rework × validation — 共 14 對，全部保留 valid_edge，命題已更新反映外部信號觸發模型。

**其餘 107 對**（stable）：所有條目保留自上次 compile，本次未重新掃描。

## convergence-closure-principles pairs（stable）

| pair | status |
|---|---|
| convergence-closure-principles × abstraction-principles | null_edge |
| convergence-closure-principles × applicability-principles | valid_edge |
| convergence-closure-principles × architecture-principles | valid_edge |
| convergence-closure-principles × averaging-principles | valid_edge |
| convergence-closure-principles × commit-principles | valid_edge |
| convergence-closure-principles × commit-structure-principles | valid_edge |
| convergence-closure-principles × completeness-principles | valid_edge |
| convergence-closure-principles × harness-principles | null_edge |
| convergence-closure-principles × intent-principles | valid_edge |
| convergence-closure-principles × invariance-principles | valid_edge |
| convergence-closure-principles × mechanism-derivability-principles | valid_edge |
| convergence-closure-principles × oracle-principles | valid_edge |
| convergence-closure-principles × perspective-principles | valid_edge |
| convergence-closure-principles × ratchet-principles | null_edge |
| convergence-closure-principles × rework-principles | valid_edge | recheck 確認 edge 不變（rework-principles 修訂，命題已更新） |
| convergence-closure-principles × solidify-principles | null_edge |
| convergence-closure-principles × sparse-principles | valid_edge |
| convergence-closure-principles × validation-principles | valid_edge |

## deficiency-tracing-principles pairs（本次新增）

| pair | status |
|---|---|
| deficiency-tracing-principles × abstraction-principles | valid_edge |
| deficiency-tracing-principles × applicability-principles | valid_edge |
| deficiency-tracing-principles × architecture-principles | valid_edge |
| deficiency-tracing-principles × averaging-principles | valid_edge |
| deficiency-tracing-principles × commit-principles | null_edge |
| deficiency-tracing-principles × commit-structure-principles | valid_edge |
| deficiency-tracing-principles × completeness-principles | valid_edge |
| deficiency-tracing-principles × convergence-closure-principles | valid_edge |
| deficiency-tracing-principles × harness-principles | null_edge |
| deficiency-tracing-principles × intent-principles | valid_edge |
| deficiency-tracing-principles × invariance-principles | null_edge |
| deficiency-tracing-principles × mechanism-derivability-principles | null_edge |
| deficiency-tracing-principles × oracle-principles | valid_edge |
| deficiency-tracing-principles × perspective-principles | valid_edge |
| deficiency-tracing-principles × ratchet-principles | valid_edge |
| deficiency-tracing-principles × rework-principles | valid_edge | recheck 確認 edge 不變（rework-principles 修訂，命題已更新） |
| deficiency-tracing-principles × scope-matching-principles | valid_edge |
| deficiency-tracing-principles × solidify-principles | valid_edge |
| deficiency-tracing-principles × sparse-principles | valid_edge |
| deficiency-tracing-principles × validation-principles | valid_edge |

## scope-matching-principles pairs（本次新增）

| pair | status |
|---|---|
| scope-matching-principles × abstraction-principles | null_edge |
| scope-matching-principles × applicability-principles | valid_edge |
| scope-matching-principles × architecture-principles | valid_edge |
| scope-matching-principles × averaging-principles | valid_edge |
| scope-matching-principles × commit-principles | null_edge |
| scope-matching-principles × commit-structure-principles | null_edge |
| scope-matching-principles × completeness-principles | valid_edge |
| scope-matching-principles × convergence-closure-principles | valid_edge |
| scope-matching-principles × harness-principles | valid_edge |
| scope-matching-principles × intent-principles | valid_edge |
| scope-matching-principles × invariance-principles | null_edge |
| scope-matching-principles × mechanism-derivability-principles | null_edge |
| scope-matching-principles × oracle-principles | valid_edge |
| scope-matching-principles × perspective-principles | valid_edge |
| scope-matching-principles × ratchet-principles | valid_edge |
| scope-matching-principles × rework-principles | valid_edge | recheck 確認 edge 不變（rework-principles 修訂，命題已更新） |
| scope-matching-principles × solidify-principles | valid_edge |
| scope-matching-principles × sparse-principles | valid_edge |
| scope-matching-principles × validation-principles | valid_edge |

## coordinator-purity-principles pairs（本次新增）

| pair | status |
|---|---|
| coordinator-purity-principles × abstraction-principles | null_edge |
| coordinator-purity-principles × applicability-principles | null_edge |
| coordinator-purity-principles × architecture-principles | valid_edge |
| coordinator-purity-principles × averaging-principles | null_edge |
| coordinator-purity-principles × commit-principles | null_edge |
| coordinator-purity-principles × commit-structure-principles | null_edge |
| coordinator-purity-principles × completeness-principles | null_edge |
| coordinator-purity-principles × convergence-closure-principles | null_edge |
| coordinator-purity-principles × deficiency-tracing-principles | valid_edge |
| coordinator-purity-principles × harness-principles | null_edge |
| coordinator-purity-principles × intent-principles | valid_edge |
| coordinator-purity-principles × invariance-principles | null_edge |
| coordinator-purity-principles × mechanism-derivability-principles | null_edge |
| coordinator-purity-principles × oracle-principles | valid_edge |
| coordinator-purity-principles × perspective-principles | valid_edge |
| coordinator-purity-principles × ratchet-principles | null_edge |
| coordinator-purity-principles × rework-principles | null_edge |
| coordinator-purity-principles × scope-matching-principles | valid_edge |
| coordinator-purity-principles × solidify-principles | null_edge |
| coordinator-purity-principles × sparse-principles | valid_edge |
| coordinator-purity-principles × validation-principles | null_edge |

## independent-rederivation-principles pairs（本次新增）

| pair | status |
|---|---|
| independent-rederivation-principles × abstraction-principles | null_edge |
| independent-rederivation-principles × applicability-principles | null_edge |
| independent-rederivation-principles × architecture-principles | null_edge |
| independent-rederivation-principles × averaging-principles | null_edge |
| independent-rederivation-principles × commit-principles | valid_edge |
| independent-rederivation-principles × commit-structure-principles | null_edge |
| independent-rederivation-principles × completeness-principles | null_edge |
| independent-rederivation-principles × convergence-closure-principles | null_edge |
| independent-rederivation-principles × deficiency-tracing-principles | valid_edge |
| independent-rederivation-principles × harness-principles | null_edge |
| independent-rederivation-principles × intent-principles | null_edge |
| independent-rederivation-principles × invariance-principles | null_edge |
| independent-rederivation-principles × mechanism-derivability-principles | null_edge |
| independent-rederivation-principles × oracle-principles | valid_edge |
| independent-rederivation-principles × perspective-principles | valid_edge |
| independent-rederivation-principles × ratchet-principles | null_edge |
| independent-rederivation-principles × rework-principles | null_edge |
| independent-rederivation-principles × scope-matching-principles | valid_edge |
| independent-rederivation-principles × solidify-principles | null_edge |
| independent-rederivation-principles × sparse-principles | valid_edge |
| independent-rederivation-principles × validation-principles | null_edge |
| independent-rederivation-principles × coordinator-purity-principles | valid_edge |

## asymmetric-termination-principles pairs（本次新增）

| pair | status |
|---|---|
| asymmetric-termination-principles × abstraction-principles | null_edge |
| asymmetric-termination-principles × applicability-principles | null_edge |
| asymmetric-termination-principles × architecture-principles | null_edge |
| asymmetric-termination-principles × averaging-principles | null_edge |
| asymmetric-termination-principles × commit-principles | null_edge |
| asymmetric-termination-principles × commit-structure-principles | null_edge |
| asymmetric-termination-principles × completeness-principles | null_edge |
| asymmetric-termination-principles × convergence-closure-principles | null_edge |
| asymmetric-termination-principles × deficiency-tracing-principles | null_edge |
| asymmetric-termination-principles × harness-principles | null_edge |
| asymmetric-termination-principles × intent-principles | valid_edge |
| asymmetric-termination-principles × invariance-principles | null_edge |
| asymmetric-termination-principles × mechanism-derivability-principles | null_edge |
| asymmetric-termination-principles × oracle-principles | valid_edge |
| asymmetric-termination-principles × perspective-principles | valid_edge |
| asymmetric-termination-principles × ratchet-principles | null_edge |
| asymmetric-termination-principles × rework-principles | valid_edge |
| asymmetric-termination-principles × scope-matching-principles | null_edge |
| asymmetric-termination-principles × solidify-principles | null_edge |
| asymmetric-termination-principles × sparse-principles | null_edge |
| asymmetric-termination-principles × validation-principles | null_edge |
| asymmetric-termination-principles × coordinator-purity-principles | valid_edge |
| asymmetric-termination-principles × independent-rederivation-principles | valid_edge |

## scope-rejection-principles pairs（本次新增）

| pair | status |
|---|---|
| scope-rejection-principles × abstraction-principles | null_edge |
| scope-rejection-principles × applicability-principles | null_edge |
| scope-rejection-principles × architecture-principles | null_edge |
| scope-rejection-principles × averaging-principles | null_edge |
| scope-rejection-principles × commit-principles | null_edge |
| scope-rejection-principles × commit-structure-principles | null_edge |
| scope-rejection-principles × completeness-principles | null_edge |
| scope-rejection-principles × convergence-closure-principles | null_edge |
| scope-rejection-principles × deficiency-tracing-principles | null_edge |
| scope-rejection-principles × harness-principles | null_edge |
| scope-rejection-principles × intent-principles | null_edge |
| scope-rejection-principles × invariance-principles | null_edge |
| scope-rejection-principles × mechanism-derivability-principles | null_edge |
| scope-rejection-principles × oracle-principles | valid_edge |
| scope-rejection-principles × perspective-principles | valid_edge |
| scope-rejection-principles × ratchet-principles | null_edge |
| scope-rejection-principles × rework-principles | null_edge |
| scope-rejection-principles × scope-matching-principles | null_edge |
| scope-rejection-principles × solidify-principles | null_edge |
| scope-rejection-principles × sparse-principles | null_edge |
| scope-rejection-principles × validation-principles | valid_edge |
| scope-rejection-principles × coordinator-purity-principles | null_edge |
| scope-rejection-principles × independent-rederivation-principles | null_edge |
| scope-rejection-principles × asymmetric-termination-principles | valid_edge |

