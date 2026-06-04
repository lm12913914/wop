---
name: renovate-wop
description: >
  對任意現有 WOP skill，以乾淨 context subagent 執行翻新，保存舊版所有能力並產出更好的設計。
  三階段：能力萃取 → 乾淨設計執行 → 多輪退化驗收。
  不向 subagent 洩漏任何現有設計細節；新版本必須在靜態與動態比較上全方位勝出才能覆寫。
  觸發時機：需要翻新現有 skill 而非從零建立。
---

# renovate-wop

## Intent

對任意現有 WOP skill 進行結構性翻新：萃取舊版所有行為能力、以完全隔離的 subagent 重新設計、並透過多輪靜態與動態比較驗收退化，確保新版本在所有能力維度上不低於舊版，且至少在一個架構面向上明確更好。

---

## Oracle Decl

```
能力清單完整性
  → 執行者的感知邊界無法自行確認是否涵蓋了 user 認為重要的所有能力
  → 能力清單草稿完成後，向 user 確認：「以下清單是否覆蓋了您認為此 skill 應具備的所有行為能力？」

Subagent 隔離審計
  → 執行者無法自我認證 oracle 回應是否完全無設計錨定語言
  → Phase 2 完成後，審計方法與結論須向 user 呈現確認

動態比較測試任務代表性
  → 執行者選擇測試任務，但只有 user 能確認該任務代表此 skill 的核心使用情境
  → 每輪動態比較前，向 user 確認測試任務選擇

靜態比較 "partial" 裁定
  → 某能力項目在新版中「部分覆蓋」是否算「通過」或「缺失」，屬 user 判斷
  → 每個 partial 裁定須向 user 確認

最終覆寫決策
  → 是否以新版覆寫舊版 SKILL.md、是否刪除中間產物，完全由 user 在收到完整比較報告後決定
  → 報告送出後等待 user 明確確認，不得預設任何行動
```

---

## Commits

**主類型宣告：Sequential Chain（順序鏈型）**

renovate-wop 有 3 個執行階段，Phase 1（能力萃取）的輸出（能力清單）是 Phase 2（乾淨設計執行）的必要輸入，Phase 2 的輸出（新版 SKILL.md）是 Phase 3（多輪退化驗收）的必要輸入。三階段有明確的狀態輸入/輸出依賴，屬 Sequential Chain。

---

### Phase 1：能力萃取（Capability Extraction）

**intent**：目標 skill 的行為能力清單已完整建立——涵蓋四類屬性（能做什麼、失效模式、輸入/輸出形狀、依賴的外部工具），執行者已明確宣告感知終止且 user 已確認清單充分。清單只含行為屬性，不含任何設計語言（commit 結構、架構類型名稱、模板形式等）。

**edges**：
- 執行第一個動作前讀入 lens/SKILL.md 全文（lens 跨越視角是所有後續設計判斷的前提框架）
- 讀取目標 skill 的完整 SKILL.md，不可僅讀部分段落
- 萃取範圍嚴格限定於行為屬性：
  - **能做什麼**：skill 可執行的操作清單（可觀察輸出行為）
  - **失效模式**：已知的可觀察失效型態及其觸發條件
  - **輸入/輸出形狀**：輸入格式、必要前提、輸出結構與格式
  - **外部工具依賴**：執行時需要呼叫的子技能或外部工具
- 設計語言過濾：若萃取項描述的是「skill 如何結構化」而非「skill 做什麼」，立即分類為設計語言並排除；範例排除項：「使用 9-commit 流程」「架構為 SC 型」「包含七元素 commit 結構」
- **Per-type 執行義務屬行為屬性，不屬設計語言**：即使這些義務在原 SKILL.md 的 commits 內描述（如「遇到[情境X]時，輸出必須包含[Y]」「[類型X]活躼時，達成路徑為[Z]」），仍須萃取為能力清單項目；只有「執行此義務的 commit 結構本身（欄位名稱、架構類型）」才屬設計語言。失效測試：「這條描述的是 skill 在某個情境下的輸出行為嗎？」是 → 行為屬性；「描述的是 skill 文件的組成方式嗎？」是 → 設計語言
- 新項目可觀察區別標準：新增項目必須描述現有清單未結構性涵蓋的不同觸發條件、輸出形狀或失效模式——僅重述現有項目的項目不算新項目
- 清單草稿完成後，向 user 呈現並確認充分性；若 user 認為不充分，繼續補充萃取後再次確認；循環直至確認

**oracle**：
- 能力清單是否涵蓋了 user 認為重要的所有行為能力（執行者感知邊界可能遺漏 user 重視的能力）
- 某萃取項是否為行為屬性還是設計語言（只有 user 能確認此分類是否符合其意圖）

**validation**：
- 正向：清單包含四類屬性的具名項目；執行者已明確宣告「無法識別更多能力」並附感知依據；user 已確認清單充分
- 反向：若清單包含描述結構設計的項目（如「使用迭代流程」）、或宣告終止但未附感知依據、或任一屬性類別完全缺失、或 user 未確認充分性，則此 commit 未通過

**completeness-termination**：行為能力清單是否涵蓋四類屬性，執行者是否已明確宣告感知終止，且 user 是否已確認清單充分？（**枚舉依賴型**：完整性依賴執行者感知邊界；無外部結構保證所有能力均已被找到。）

**output-compression**：`phase:1 target:[skill_path] capabilities:[N items] types:[can-do|failure|io|tools] termination_basis:[stated] confirmed:true`

**context-requirements**：N/A（chain 起點；輸入為 user 提供的目標 skill 路徑）

---

### Phase 2：乾淨設計執行（Clean Design Execution）

**intent**：一份新版 SKILL.md 已由乾淨 context subagent 產出——subagent 只接收從能力清單轉化的行為需求 brief（不含任何現有設計細節），且完整執行了 skill-creator-wop 的全 9-commit 流程；執行者在擔任 oracle 期間以能力清單補洞察、以原有 skill 內文補細節，但輸出給 subagent 的永遠是行為描述語言，無設計錨定語言。

**edges**：
- Domain brief 建構：將能力清單轉化為行為需求陳述，每項需求以「此 skill 應能 [行為]」語言撰寫；禁止在 brief 中出現：目標 skill 名稱、架構類型名稱（SC/OP/Iterator 等）、commit 數量、七元素名稱、任何來自舊版 SKILL.md 的結構性內容
- Subagent 隔離協議：subagent 只收到 domain brief；執行者不告知 subagent 自己正在翻新任何現有 skill
- Oracle 雙來源協議：執行者回答 subagent 問題時，可同時參照兩個來源——
  - **能力清單（Phase 1 產出）**：補洞察，提供更豐富的行為方向與失效模式識別
  - **原有 skill 內文（SKILL.md 原文）**：補細節，防止萃取步驟遺漏的能力或邊界條件被丟失
  - 執行者作為語義過濾介面：兩個來源均可查閱，但翻譯後才輸出——從「這個 skill 應該能做什麼」的角度表達，不暴露結構語言
  - 合法回答形式：「這個 skill 應該能夠 [行為]」「使用者需要 [功能]」「失敗情境是 [條件]」「這個能力的邊界條件是 [條件]」
  - 禁止語言（完整清單）：「現有設計」「目前版本」「舊版」「原本」「之前有」「現在的 skill」「已經有」，及任何引用舊版 SKILL.md 具體結構（commit 名稱、架構類型、七元素名稱等）的語言
  - 若執行者發現某回應含禁止語言，必須立即重新回答並記錄
- Subagent 完整性義務：subagent 必須完成 skill-creator-wop 全 9 個 commits（C0–C8）；部分完成不允許
- 隔離審計：subagent 完成後，執行者逐條審計所有 oracle 回應，確認無禁止語言；若發現任何違反，Phase 2 必須重新開始（以全新 subagent context）
- 隔離審計結果須向 user 呈現確認

**oracle**：
- Domain brief 是否在不洩漏設計語言的前提下正確捕捉了所有能力清單項目（只有 user 能確認此平衡）
- Oracle 回應是否存在設計錨定（執行者不可自我認證；審計方法和結論須向 user 確認）

**validation**：
- 正向：新版 SKILL.md 具備四欄位結構；oracle 互動記錄無禁止語言；subagent 完成全 9 commits；domain brief 不含目標 skill 名稱或舊版結構描述；user 確認隔離審計結論
- 反向：若新 SKILL.md 由執行者直接設計（非 subagent 產出）、或 oracle 記錄含禁止語言、或 subagent 跳過任何 commit、或 user 未確認審計結論，則此 commit 未通過

**completeness-termination**：新版 SKILL.md 是否存在且由完全隔離的 subagent 透過全 9-commit 流程產出，oracle 隔離審計是否通過且 user 已確認？（**宣告依賴型**：隔離缺口的缺失以禁止語言清單為宣告集合；遍歷審計即視為在此集合內完整。）

**output-compression**：`phase:2 new_skill_path:[path] subagent_complete:true isolation_audit:clean oracle_responses:[N] confirmed:true`

**context-requirements**：Phase 1 output-compression（能力清單項目數與感知終止依據，用於建構 domain brief）；目標 skill 的原始 SKILL.md 全文（oracle 雙來源之一，用於補細節；執行者持有但不轉發給 subagent）

---

### Phase 3：多輪退化驗收（Multi-round Regression Acceptance）

此 commit 為 Iterator 型，最多 5 輪；每輪包含迭代不變量（3a）和終止不變量（3b）。

**加法累積假設**：後輪比較觀察只累加，不推翻前輪已關閉的項目。若後輪發現前輪已標為「通過」的能力項目在新輪中重新出現退化，必須標記為設計假設違反，不得靜默接受。

**intent（3a — 每輪不變量）**：當輪的靜態比較（能力清單逐項對照新版 SKILL.md）和動態比較（分別以新舊版 skill 執行 subagent、比較兩份產物品質）均已完成，產物已持久化儲存，當輪裁定已記錄——任何輪次不得在缺少靜態或動態比較任一的情況下宣告完成。

**intent（3b — 終止不變量）**：在終止時，唯有以下兩種狀態之一被宣告：（a）靜態比較全部通過且動態比較在所有觀察維度上新版勝出或持平且至少一個維度明確更好 → 宣告成功；（b）已完成 5 輪仍有退化項目 → 宣告失敗。不允許任何其他終止狀態。

**edges**：
- **靜態比較**：能力清單每個項目作為一行；每行裁定：present（完整覆蓋）/ partial（部分覆蓋）/ absent（未覆蓋）；partial 裁定須向 user 確認是否算「通過」
- **動態比較**：
  - 執行者向 user 確認測試任務選擇（代表性確認）
  - 分別開兩個 subagent：一個讀舊版 SKILL.md 執行、一個讀新版 SKILL.md 執行，使用相同測試任務
  - 以 think-wop subagent 直接讀取兩份產物文件進行結構性比較，產出初始判斷表（含各維度的新舊裁定）
  - 將 think-wop 初始判斷表輸入 coverage-wop，識別判斷表尚未覆蓋的正交評估維度，產出補充判斷項清單；補充維度直接用於評估，無需 user 確認（即使部分維度最終無法區分新舊版，仍記入總表並附「無差異」裁定）
  - 對兩份產物逐一執行補充判斷項評估，結果與初始判斷表合併為當輪完整判斷總表
  - 最終裁定依判斷總表（初始維度 + coverage-wop 補充維度）全面進行，不得僅依初始判斷表宣告勝負
  - 不得以整體印象替代逐維度比較
- **每輪產物儲存**：進入下一輪前，必須持久化儲存：當輪 SKILL.md 文字快照 + 舊版 subagent 動態產物 + 新版 subagent 動態產物；產物遺失導致當輪無效
- **Ratchet 遞進比較**（第 2 輪起）：必須顯式對照前輪已識別的退化點，確認當輪是否有改善；改善與否須記入當輪裁定
- **成功終止條件**：全部能力清單項目 present（或 user 確認 partial 算通過）AND 判斷總表（初始維度 + coverage-wop 補充維度）全維度新版 ≥ 舊版 AND 至少一個維度明確更好
- **失敗終止條件**：第 5 輪結束後任何能力項目 absent 或動態比較在任何維度新版明確劣於舊版 → 宣告失敗，不得宣告部分成功
- **加法累積違反偵測**：若後輪觀察顯示前輪已關閉的退化項目重新出現，立即標記「加法假設違反」，暫停執行，向 user 報告並等待指示
- **終止後行動**：
  1. 向 user 提供完整比較報告（各輪靜態+動態結果、退化項清單、改善軌跡）
  2. 等待 user 確認：（a）是否刪除中間產物（b）是否以新版覆寫舊版 SKILL.md
  3. 未收到 user 明確確認前，禁止任何覆寫或刪除操作

**oracle**：
- 動態比較測試任務的代表性（執行者選擇，user 確認）
- Static "partial" 裁定應算通過或缺失（user 判斷）
- 完整比較報告是否足以讓 user 做覆寫決策

**validation（3a）**：
- 正向：當輪包含靜態比較表（每個能力項目各一行）AND 動態比較輸出對（兩份 subagent 產物）AND think-wop 初始判斷表 AND coverage-wop 補充判斷項清單 AND 補充維度評估結果（無差異者附「無差異」裁定）AND 合併完整判斷總表 AND 持久化儲存完成 AND 當輪裁定記錄
- 反向：若當輪缺少靜態或動態比較任一即宣告完成、或缺少 think-wop 初始判斷表、或未執行 coverage-wop 補充維度評估、或判斷總表未整合補充維度結果、或產物在進入下一輪前未儲存、或任何 partial 裁定未向 user 確認，則此輪未通過

**validation（3b）**：
- 正向：終止狀態符合成功或失敗之一（有明確依據），完整比較報告已送出，user 明確確認後續行動
- 反向：若宣告「部分成功」或「大致通過」等非許可狀態、或未同時參考靜態與動態結果即宣告終止、或在 user 確認前執行覆寫或刪除，則此 commit 未通過

**completeness-termination（3a）**：當輪是否包含靜態比較表（所有能力項目）、動態比較產物對、持久化產物，且裁定已記錄？（**宣告依賴型**：靜態比較以能力清單為宣告集合；遍歷清單即視為在此集合內完整。）

**completeness-termination（3b）**：是否已達成兩個許可終止狀態之一（全維度勝出或第 5 輪耗盡），且 user 已確認後續行動？（**宣告依賴型**：終止條件以定義的成功/失敗標準為宣告集合；對照儲存產物即可核查。）

**output-compression（3a）**：`phase:3 round:[N] static:[pass_count/total] dynamic:[win|tie|regression on dims] artifacts_stored:true verdict:[improving|regressing|neutral]`

**output-compression（3b）**：`phase:3 termination:[success|failure] rounds_completed:[N] final_static:[all_pass|gaps:[list]] final_dynamic:[all_win|regressions:[dims]] user_confirmed_action:[delete_artifacts:Y/N overwrite:Y/N]`

**context-requirements（3a）**：Phase 2 output-compression（新版 SKILL.md 路徑）；Phase 1 output-compression（能力清單，作為靜態比較參照集合）；前輪 output-compression（用於 ratchet 遞進比較，第 1 輪無此依賴）

**context-requirements（3b）**：所有前輪 output-compression（用於核實輪數與累積退化/改善記錄）

---

## Edges

```
讀入 lens 前置義務
  → 讀入 lens/SKILL.md 必須是 Phase 1 的第一個動作，先於任何能力萃取操作
  → lens 跨越視角是所有設計判斷的前提框架，不是執行中的查找表

階段序列約束
  → Phase 1（能力清單確認）完成後，才可進入 Phase 2
  → Phase 2（新版 SKILL.md 產出 + 隔離審計 user 確認）完成後，才可進入 Phase 3
  → 階段序列不得亂序或跳過

Subagent 隔離全域約束
  → Phase 2 中任何 oracle 回應若含以下禁止語言，整個 Phase 2 必須重新開始（全新 subagent context）：
    「現有設計」「目前版本」「舊版」「原本」「之前有」「現在的 skill」「已經有」
    以及任何引用舊版 SKILL.md 具體內容（commit 名稱、架構類型、具體設計元素）的語言

覆寫保護
  → 新版 SKILL.md 只能在 user 收到完整比較報告且明確確認後才可覆寫舊版
  → 在 user 確認前，任何覆寫或刪除操作均被禁止
  → Phase 3 宣告失敗（5 輪耗盡仍有退化）時：交付失敗報告、不覆寫舊版、等待 user 指示下一步

Phase 3 終止狀態枚舉
  → 唯有「全維度勝出成功」或「第 5 輪耗盡失敗」兩種終止狀態
  → 「部分成功」「大致可以」「大部分通過」等非許可狀態：識別為設計失效，立即回到 Phase 3 繼續迭代
    或（若已達第 5 輪）宣告失敗

中間產物持久化義務
  → Phase 3 每輪進入下一輪前，當輪三份產物（SKILL.md 快照、舊版動態產物、新版動態產物）必須持久化儲存
  → 任何輪次的產物遺失導致該輪無效，無法作為 ratchet 比較基準
  → 儲存格式：文件或顯式文字記錄均可，但必須可在全新 context 中識別和引用

SC → Iterator 邊界
  → Phase 3（Iterator）為整條 chain 的終止點
  → Phase 3 終止後（無論成功或失敗），chain 不觸發新的 skill-creator-wop 迭代
  → 此 chain 為不可逆終點；覆寫決策完全由 user 在收到報告後做出

加法累積假設宣告（Phase 3 Iterator）
  → 後輪觀察只累加，不推翻前輪已關閉項目的結論
  → 若後輪觀察與前輪已關閉結論矛盾，立即標記為「加法假設違反」並暫停執行，向 user 報告
  → 此假設的有效前提：能力項目的評估結論在不同測試任務下具有跨路徑一致性；若測試任務差異過大導致一致性不成立，此假設即告失效

動態比較維度記錄義務
  → 每輪動態比較必須以明確維度（而非整體印象）記錄品質差異
  → 判斷總表包含兩個來源：think-wop 初始維度（由 think-wop subagent 直接讀取產物文件後產出）+ coverage-wop 補充維度（由 coverage-wop 從初始判斷表識別未覆蓋正交維度後產出）
  → 維度例示（初始）：能力覆蓋完整性、執行結構清晰度、oracle 機制有效性、edges 約束精確性、per-type 執行義務保存度（針對特定輸入類型的義務性輸出要素是否在新版產物中可觀察）
  → 「整體感覺新版更好」不構成有效動態比較記錄

持久化輸出 Ratchet 閘門
  → 覆寫舊版 SKILL.md 前，必須確認新版在靜態比較（所有能力項目 present）AND 動態比較（所有維度 ≥ 舊版且至少一維明確更好）上均通過
  → 兩個閘門獨立，不可互相替代：靜態全過不等於動態全過，反之亦然
```
