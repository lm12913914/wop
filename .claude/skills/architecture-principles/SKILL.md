---
name: architecture-principles
description: >
  定義 WOP 本身應該怎麼被設計。
  被所有需要新增或修改 WOP 節點的工具參照。

---

# architecture-principles

WOP 的 principles 只記錄無法從其他 principles 推導出來的標準宣告。

## 兩種節點，兩種性質

**Principles files = 內部思考**
- 宣告標準、定義合規、提供判斷依據
- 不產生任何外部可觀測的輸出
- 不包含行為描述——出現行為描述代表越界

**Skill files = 外部思考**
- 產生行為、生成輸出、執行驗證
- 對外可觀測
- 只記錄 WOP 無法幫你推導的東西

責任歸屬：
- 標準缺失 → principles file 的問題
- 行為缺失 → skill file 的問題
- 兩者可獨立診斷，不互相歸咎

## 去耦合原則

每個 file 只編碼無法從它參照的 files 推導出來的東西。

- 能從參照的 files 推導的 → 移除，交給執行時推斷
- 不能推導的 → 保留，這是這個 file 存在的理由

違反去耦合的信號：
- 修改某個 principles file → 大量 skill files 需要同步更新
  → skill 直接編碼了 principles 裡已有的知識，耦合過深

## 標準的放置規則

把標準放在最接近需要它的位置。

- 只有一個 skill 需要 → 放在那個 skill 的 edges
- 多個 skills 需要 → 放入負責該類標準的 principles file

## Skill 結構

一個設計良好的 skill 包含以下欄位，全部屬於 user oracle 域：

- `intent` → 這個 skill 要達成什麼（含完整性終止條件）
- `oracle_decl` → agent 執行時結構性感知不到的事
- `commits` → 對輸出不變量的結構性承諾（依架構類型組織：順序鏈 / 輸出屬性，見下方）
- `edges` → domain-specific 約束（禁區邊界 + 補充性約束）

## Commit 架構類型

兩種合法的 commits 組織方式：

**Sequential Chain（順序鏈型）**
- 適用條件：skill 有 2 個以上執行階段，且各階段有狀態輸入 / 輸出依賴
- 設計原則：每個 commit = 一個執行階段
- 每個 commit 具備 commit-structure-principles 定義的七元素，其中 output-compression / context-requirements 為實質性內容（非 N/A）
- Commits 集合的語義：階段序列（不可亂序）

**Output Property（輸出屬性型）**
- 適用條件：skill 的質量要求不對應特定執行階段，或 skill 無多個狀態依賴階段
- 設計原則：每個 commit = 一條輸出不變量宣告，對所有執行路徑成立
- output-compression / context-requirements 標記 N/A（說明原因）
- completeness-termination 仍需為 property 條件，非步驟清單
- Commits 集合的語義：AND 集合（順序無關）

兩者可並存：Sequential Chain commits（執行階段）+ Output Property commits（跨階段品質宣告）。

**判斷義務**：
「這個 skill 有 2 個以上明顯的執行階段，且各階段有狀態輸入 / 輸出依賴嗎？」
- 是 → 優先採用 Sequential Chain；Output Property 只用於無法對應到特定階段的跨階段品質要求
- 否 → Output Property
此判斷在 skill 設計的 Framing 階段完成，結果明確記錄。

---

Edges 欄位內容分為兩種性質，判斷依據不同：

**輸出規格（output must look like X）**
- 描述輸出必須具備的性質或結構
- 永遠屬於 user oracle——principles 不定義輸出長相
- 不可移除，不進入「能否推導」的測試

**執行路徑（how to produce output）**
- 描述 agent 怎麼從輸入走到輸出
- 進入合法性測試：
  「移除這段內容，agent 讀入 principles 後仍然推導不出來嗎？」
  - 是 → 屬於 user oracle，保留合法
  - 否 → 不屬於 user oracle，應移除或提取進 principles

方法論框架若 agent 能從 principles 推導，不屬於 user oracle——存在 skill 裡是耦合，不是需求。

Skill file 不需要宣告引用——skill 在建造過程中由 skill-creator-wop 常駐 lens 並路由到 principles，效果已燒入 skill 的 commits、edges、oracle_decl 中。

Principles files 之間不得引用——compile 負責整合交叉。

## Ratchet 機制

Principles 更新後 skill 不需要手動同步的演化機制。

定義：
- `best_skill` = 在（skill + current_principles）條件下，通過 skill.commits 驗收的最佳執行結果

性質：
- Principles 更新時，下一次執行自動使用新 principles 生成 current_skill
- current_skill 優於 best_skill 時自動晉升，劣於時維持 best_skill
- Framework（領域知識框架）不固化在 skill 裡，由 ratchet 動態演化

合法性：
- commits 的驗收標準 = 對現有 WOP 的 query，不是新節點
- best_skill 是 skill 的衍生物，不是獨立維護的文件
- skill 本身不因 principles 更新而需要修改（去耦合）

## 內容搬遷規則

移除是最後手段，不是預設動作。

- 內容有正確位置但放錯 file → 搬移到正確位置，不刪除
- 對應 file 尚未建立 → 記錄在 design-notes，待建立對應 file 時搬入
- 內容真的沒有任何 file 需要 → 才移除，記錄 design-notes

被移除的內容若仍有設計背景價值，記錄在 design-notes——避免未來重複犯同樣的錯。

## Skill 執行層設計

Skill 的執行層必須明確屬於以下其中一種，設計需求不同：

**封閉操作集合**
- 定義：agent 從預先定義的合法操作集合中選取並組合
- 合法條件：
  - 集合覆蓋率高 + 完整性終止條件存在 → 保留
  - 覆蓋率存疑 或 無完整性終止條件 → 拆解或補完
- 代價：集合外的有效探索永久消失，agent 不知道自己找不到

**開放生成**
- 定義：agent 自由生成內容，方向、詞彙、步驟數都不固定
- 必須配備：
  - 合法性約束（edges）→ 防止做錯
  - 完整性終止條件 → 防止做不完整
  - 兩者缺一不可

## 目標的位置

Skill 的 intent 必須出現在兩個位置，缺一不可：

1. 完整性終止條件的問題裡（執行 loop 的出口）
2. skill 的第一句聲明（讓 agent 在執行任何步驟時有參照點）

目標不能放在執行清單裡——清單裡的目標會被當成清單項目執行，勾掉即完成。

## 對外輸出的術語邊界

Skill 對 user 輸出時，不得出現對 user 而言屬於系統內部標籤、而非思考實質的詞。

識別標準：此詞能否用實質描述替代而不損失思考實質？
- 能 → 屬於系統內部標籤，必須替代
- 不能 → 屬於思考實質，保留

範圍涵蓋 WOP 系統的全部術語，以及各 skill 自身的內部結構名稱。

思考的實質內容必須以實質形式呈現，不受此邊界影響——具體哪些內容屬於該 skill 的「思考實質」由 skill 自己宣告。

## 三層架構

WOP 系統由三層組成，各層職責不同，不得越界：

**Layer 1 — Principles（外骨骼）**
- 職責：結構保證
- → 定義合法標準、防止結構性失效
- → 保證 agent 進入正確的子空間
- 做不到：
  - → 保證子空間內的推理品質
  - → 提供深度執行的錨點
  - → 替代 model capability

**Layer 2 — Skills（操作編碼）**
- 職責：編碼 domain-specific 的執行邊界
- → 劃分方式：子空間怎麼切
- → 綜合操作：子空間結果怎麼整合
- → 終止條件：什麼叫做完成
- 做不到：
  - → 保證 agent 在子空間裡走多深
  - → 取代 principles 的標準宣告

**Layer 3 — Fixed Examples（深度錨點）**
- 職責：提供 model 執行時的對齊目標
- → 住在 skill 內部，不獨立維護
- → 高品質走透案例，不累積、不隨意覆蓋
- → 補 principles 和 skill 都管不到的深度層
- 做不到：
  - → 定義標準（那是 Layer 1 的事）
  - → 定義邊界（那是 Layer 2 的事）

三層失效模式正交，各自可獨立診斷：
- Layer 1 失效 → 結構性錯誤，追溯到具體 principles 違反
- Layer 2 失效 → 操作性錯誤，追溯到具體 skill 邊界缺失
- Layer 3 失效 → 深度不足，model capability 問題，Layer 1/2 均管不到

## 禁止的結構模式

**循環參照**
- A 參照 B，B 參照 A → 責任邊界模糊，無法獨立診斷

**Principles file 參照 skill**
- Principles 不應該知道具體 skill 的存在
- → 反轉依賴，破壞 WOP 的方向性

**同類 files 互相參照**
- 同類 files 應保持獨立，各自只參照 principles files
- → 同類 files 不互相引用，避免新增 file 時產生查找修改需求

**Principles 之間的引用（全面禁止）**
- 任何方向均禁止——compile 負責整合交叉
- Principles 各自自足，不依賴其他 principles 的存在

---

## 失效條件

本 principle 宣稱能防止：過度耦合、標準放錯位置、principles 互相引用。

失效信號（即使此 principle 被正確遵循，若觀察到以下情況，代表 principle 本身可能需要修訂）：
- 架構乾淨（無循環引用、位置正確），但 principles 每次更新仍需手動同步多個 skill → 去耦合的粒度可能定義錯誤
- Skill 持續出現無法透過 principles 層表達的 workaround → Layer 1 / Layer 2 邊界可能劃錯位置
