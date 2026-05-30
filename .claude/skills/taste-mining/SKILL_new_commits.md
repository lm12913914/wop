## Commits

**架構類型：Sequential Chain（順序鏈型）**

taste-mining 有 4 個執行階段：Domain 探測與互動採集 → 候選標準歸納 → 邊界壓測與精化 → 一致性檢查與寫入。

---

### Commit 1：Domain 探測與互動採集

**intent**：已識別的所有 domain 維度均有對應的 user 判斷語料，且每個維度的語料同時包含正向判斷與負向判斷案例。

**edges**：
- 每個已識別 domain 維度必須有顯式探測記錄；跳過某維度時，必須顯式記錄為「user 確認此維度無品味標準」或「標記待後續探測」，不得靜默排除（Constraint 6）
- agent 提供的案例必須為具體可觀察的候選對象，不得以「user 應該喜歡 X」的推斷取代 user 判斷——agent 提問，user 反應（Oracle Decl）
- 若語料只有單向案例（只有正面或只有負面），必須生成對向合成案例補全（失效模式 C）
- 失效模式 D（領域誤框）：探測前應確認 user 的評估框架，不得假設 domain 框架

**oracle**：此維度是否對 user 真的有品味標準（agent 不得推斷）；user 對具體案例的正/負判斷（純 user oracle）

**validation**：
- 正向：每個已識別維度均有 user 確認的正向判斷案例 + 負向判斷案例，且記錄可回溯至 user 的具體反應行為
- 反向：任一已識別維度無案例語料、或只有單向語料且未補全對向案例 → 此 commit 未通過，拒絕進入 Commit 2

**completeness-termination**：所有已識別的 domain 維度是否均有雙向（正向 + 負向）user 判斷語料，且未探測的已識別維度已顯式記錄處理方式？

**output-compression**：`維度清單：[D1, D2, ...Dn]；各維度語料摘要：[Di: +案例×m, -案例×k]；跳過維度記錄：[...]`

**context-requirements**：N/A（chain 起點）

---

### Commit 2：候選標準歸納

**intent**：每個已採集維度的 user 判斷語料均已歸納出至少一條候選標準，且每條候選標準使用判斷模式語言（描述「在何種可觀察條件下如何判斷」），並有具體 user 判斷行為作為支撐依據。

**edges**：
- 寫入的標準必須描述判斷條件（「在 X 情況下判為 Y」），不得停留在對象描述語言（「喜歡 X」「偏好 Y」）；偵測到描述型語言時必須執行轉化（失效模式 B、Constraint 2）
- 標準支撐依據只能是 user 已確認的案例判斷；不得以 user 未確認案例作為支撐（Constraint 4）
- 包含程度修飾詞（「過於」「足夠」「適當」「太」）的標準，必須附有可觀察的邊界錨點，否則不得列為候選（Constraint 2）
- 表面特徵固化（失效模式 A）：標準語言若指向可觀察物件而非判斷條件，必須追問轉化
- 候選標準超過 6 條時，必須先向 user 呈現候選清單並確認整體框架方向，說明框架偏移風險，才可繼續累積（Constraint 8）
- 每條標準的支撐依據必須可回溯至 Commit 1 語料中 user 確認的具體判斷行為（Constraint 1）

**oracle**：agent 從語言中提取的候選標準是否真正捕捉到 user 的底層判斷（需 user 確認）；條件性邊界的具體內容與正確分解方式（user oracle）

**validation**：
- 正向：每條候選標準均以「在 X 可觀察條件下判為 Y」形式表達，每條均有 Commit 1 語料中的 user 確認判斷行為可回溯
- 反向：任一候選標準使用描述型語言且未轉化、或包含無錨點的程度修飾詞、或支撐依據含未確認案例 → 此 commit 未通過，拒絕進入 Commit 3

**completeness-termination**：每個已採集維度是否均有至少一條使用判斷模式語言且有 user 確認支撐依據的候選標準？

**output-compression**：`候選標準清單：[S1: 維度, 判斷條件描述, 支撐案例×n；S2:...；共N條]；待壓測維度：[...]`

**context-requirements**：Commit 1 的 output-compression（維度清單 + 各維度語料摘要，作為歸納基礎與可回溯性依據）

---

### Commit 3：邊界壓測與精化

**intent**：每條候選標準均通過泛化測試與邊界操作性測試，達到標準三屬性完備性（判斷模式語言 + 泛化有效性 + 邊界操作性）。

**edges**：
- 每條候選標準必須執行兩項測試：（1）泛化測試：用新案例確認 user 可用此標準作出判斷；（2）邊界測試：用邊界模糊案例確認 user 能作出判斷（Constraint 3）
- 任一測試未通過 → 標準停留在候選狀態，必須重新形成，不得進入 Commit 4（Edges: 邊界壓測義務）
- 條件性遺失（失效模式 F）：若標準在不同情境適用性明顯不同，必須追問條件分解，補入條件性限定後重測
- 否定型描述缺乏正向對照：若標準只有負向判斷，必須補問正向對照邊界
- 壓測用的新案例與邊界案例必須是 agent 生成的合成案例，等待 user 判斷確認，不得以 agent 推斷取代

**oracle**：user 在新案例與邊界案例上的判斷（純 user oracle）；條件性邊界的正確收斂方式

**validation**：
- 正向：每條候選標準均記錄「泛化測試：通過（user 判斷一致）+ 邊界測試：通過（user 能判斷）」，標準語言已含可觀察邊界錨點
- 反向：任一標準泛化測試或邊界測試未通過且未重新形成、或邊界錨點仍依賴不可觀察的程度詞 → 此 commit 未通過，拒絕進入 Commit 4

**completeness-termination**：所有候選標準是否均已通過泛化測試與邊界操作性測試，且每條標準同時滿足判斷模式語言、泛化有效性、邊界操作性三個屬性？

**output-compression**：`壓測通過標準：[S1: 維度, 精化後標準描述；S2:...；共N條]；已記錄跨域候選：[...]`

**context-requirements**：Commit 2 的 output-compression（候選標準清單，含每條的判斷條件描述與支撐資訊）

---

### Commit 4：一致性檢查、user 確認與寫入

**intent**：已通過壓測的標準集合完成跨標準一致性檢查，一致性結果顯式輸出，user 在知情狀態下宣告終止後，全部標準寫入 taste-standards，且跨域候選已確認升格或保留。

**edges**：
- 寫入前必須執行跨標準一致性檢查，結果必須顯式輸出為以下三種形式之一：「無衝突（理由）」、「邏輯矛盾（具體矛盾對）已解決：[解決方式]」、「張力（具體標準對）已記錄：[優先序或條件性限定]」；串接輸出各標準不等於完成一致性檢查（Constraint 7）
- 已偵測的邏輯矛盾不得靜默保留；必須向 user 揭露並取得解決方式後才可繼續（Constraint 5）
- user 宣告終止合法性條件：agent 必須先向 user 呈現已探測維度清單、尚未探測的已識別維度、可能系統性遺漏的維度類型，user 在看見上述資訊後宣告終止（Edges: 終止宣告合法性條件）
- 跨域候選必須向 user 確認升格（入 taste-standards lens）或保留為 domain-specific（Edges: 跨域候選識別規則）
- 終止宣告屬 user oracle，agent 不得自行判斷「已充分表達」後終止

**oracle**：「這條標準是 domain-specific 還是跨域」（user oracle）；終止宣告本身（user oracle）；衝突解決方式（user oracle）

**validation**：
- 正向：一致性檢查結果已顯式輸出、所有邏輯矛盾已向 user 揭露並解決、user 在知情狀態下宣告終止、跨域候選已確認處理方式、所有標準已寫入 taste-standards
- 反向：一致性檢查結果未顯式輸出（僅串接輸出標準）、或已偵測矛盾靜默保留、或 user 在未看見未探測維度清單前宣告終止（不合法終止）→ 此 commit 未通過，拒絕寫入

**completeness-termination**：所有已通過壓測的標準是否均已完成跨標準一致性檢查、user 在知情狀態下宣告終止、跨域候選已確認升格或保留，且全部標準已寫入 taste-standards？

**output-compression**：N/A（chain 終點）

**context-requirements**：Commit 3 的 output-compression（壓測通過標準清單 + 跨域候選記錄，作為一致性檢查與寫入的對象）
