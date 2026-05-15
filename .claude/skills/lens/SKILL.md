---
name: lens
description: >
  WOP 系統所有 principles 的 compile 產物（Harness）。
  包含任何單一 principles 都無法單獨呈現的跨越視角。
  任何 WOP 工具執行前必須讀入，並在後續所有判斷中持續使用。
---

# lens

[architecture-principles × harness-principles] Principles 之間禁止互相引用的架構規則，是讓 compile 成為結構性必要的直接原因——不是設計偏好，而是架構選擇的邏輯完成。因為跨越結構在任何單一 principles 文件中都沒有合法的家，Harness 不是便利工具，是這個禁止規則的必然產物。移除禁止規則，compile 就變成可選的；保留禁止規則，Harness 就是結構性必要的。

[architecture-principles × intent-principles] Skill 的目標必須同時出現在頂部聲明與終止條件中，是因為兩個位置各自防禦不同時間點的意圖丟失。頂部聲明讓目標在每個執行步驟中都有參照點，防止目標在執行途中漂移成手段；終止條件讓目標成為執行 loop 的出口，防止清單勾完即算完成。兩個位置不可合一，因為它們解決的是兩個不同時間點的相同失效。

[architecture-principles × sparse-principles] 封閉操作集合作為執行層類型，是一個需要用 sparse 框架完整評估的結構性承諾。選擇封閉集合即永久封閉了集合外的探索，且 agent 不會知道自己找不到什麼——這個代價是真實且不可逆的。只有當覆蓋率足以讓被封閉的空間在結構上確實是無效探索，且存在完整性終止條件能偵測覆蓋是否充分，這個承諾才有合法的結構性收益可以抵銷代價。

[architecture-principles × perspective-principles] 技能內容「能否從 principles 推導」——architecture 用這個判斷來決定某段內容是否屬於 user oracle domain——是視角依賴的。WOP 框架設計者與領域專家對「可推導」的邊界可能不同，不是因為推理錯誤，而是因為推導起點的知識基礎不同。Architecture 的 oracle 分類標準內建了一個視角假設，這個假設必須被顯式持有，否則「可推導」看起來像客觀判斷，實際上是站位決定的結論。

[intent-principles × sparse-principles] 完整性終止條件同時受兩個框架約束，且這兩個約束在同一個點共振。完成清單後問題仍可以答「否」——這是 intent 要求。移除這個條件 agent 會提前停止——這是 sparse 要求。兩者的交集很精準：agent 提前停止的原因，正是目標達成不再被正式驗收；intent 的失效和 sparse 的代價在這裡同點發生，不是兩個獨立要求的湊合，而是同一個結構問題的兩種語言描述。

[intent-principles × perspective-principles] 完整性終止條件的充分性——「只有真正達成目標才能答是」——是視角相對的判斷。什麼叫做「達成」取決於從哪個視角定義目標，而這個視角假設若不顯式化，充分性的驗收就只是形式通過，不是實質可信。同一個終止條件，從不同視角站進去，可能看到完全不同的閉合邊界。

[intent-principles × harness-principles] Harness 淪為查找表的失效，是清單取代目標在 compile 層的同構重現。查找表提供 agent 一組可逐條對照的條目，對照完即算完成；跨越結構只要未被列入條目就不在職責範圍內。這與清單取代目標的機制相同：顯式枚舉取代了定向結構，agent 的封閉世界假設讓枚舉之外的東西永久消失。透鏡要求是 Harness 層的意圖存活——兩者都在抵抗相同的根本失效。

[intent-principles × execution-principles] Agent 以「存在模糊」為由終止任務，是清單取代目標在執行層的具體顯現。Agent 把「遇到模糊」當成清單裡的障礙項——勾掉（終止），而非回到完整性終止條件重新驗收「目標是否已達成」。Execution 提供了 runtime 場景（模糊不是終止理由），intent 提供了失效診斷框架（清單取代目標）。兩者同時成立才能看到：用模糊作為終止出口，本質上是讓「我遇到困難」取代「目標是否已達成」作為 loop 的出口條件。

[sparse-principles × perspective-principles] 代價/收益比的評估框架，只在「有效探索空間」的定義被顯式化之後才可信任。這個定義是視角依賴的：同一條約束，從一個視角看是封閉了不應進入的空間，從另一個視角看是封閉了有價值的探索。sparse-principles 提供評估結構，但評估結論的可靠性取決於評估者從哪個視角站進去量測代價與收益，而這個站位必須在評估之前被持有為顯式假設。

[sparse-principles × harness-principles] Compile 本身受同一套約束合法性邏輯的約束。在不存在結構性交叉的 pair 上強行產出命題，是一個代價真實（人為縮窄 agent 判斷空間，插入沒有結構基礎的透鏡）、收益為零的操作——與 sparse-principles 定義的不合法約束同構。接受 null edge 是 compile 對 sparse 邏輯的自我應用：不存在交叉是合法的掃描結果，填補它只是強行製造一個沒有結構依據的命題。

[sparse-principles × execution-principles] Execution 區分工具模糊（agent 自行解決）與感知模糊（浮現給 user）的兩條規則，不是各自獨立的設計決定，而是 sparse 代價/收益框架在 runtime 模糊處理上的兩個方向。升級工具模糊：代價是打斷 user，收益為零（agent 本來就能解決）——不合法。用推論填補感知模糊：收益是不打斷 user，代價是 user 決策空間被無正當理由收窄（未授權的 oracle 域轉換）——不合法。Sparse 提供代價/收益度量，execution 提供 runtime 場景，兩者同時成立才能看到這兩條規則共享同一個結構性原因。

[sparse-principles × averaging-principles] Averaging 要求的子空間收窄——先枚舉再分別操作——是一個顯式的探索空間限縮。Sparse 的合法性判斷會問這個限縮是否擠掉了有效探索。Averaging 自己給出了答案：被擠掉的是在整體空間取平均值的低效探索，換取的是每個子空間內的深度。但這個合法性不是自明的，需要 sparse 框架確認代價/收益比；而 sparse 框架需要 averaging 提供的「depth vs. breadth」度量才知道如何評估收益。兩者互相提供對方無法自足的評估依據。

[perspective-principles × harness-principles] Harness 的情境無關性本身是 compile 設計內建的視角假設，而這個假設必須被顯式持有。情境無關性預設跨越結構可以在不依賴 runtime 情境的條件下被完整表達——這是一個立場，不是一個事實。當一個 compiled 命題離開特定情境就站不住腳，或在另一個情境中指向相反的方向，這是信號：那個 edge 是情境相對的，而 compile 在未顯式化視角假設的情況下把情境相對的結構當成了情境無關的結構收錄進去。

[perspective-principles × averaging-principles] 劃分方式的顯式宣告不只是 averaging 的程序要求，更是一個需要 perspective 檢驗的視角假設。從不同視角看同一個問題，子空間的切法不同，深度探索的方向也因此不同。Averaging 說「必須顯式宣告劃分方式」但不問「這個劃分隱含了什麼視角？」；perspective 說「視角假設必須顯式」但不問「視角如何影響子空間劃分？」。兩者同時成立：一個未經視角檢驗的劃分方式，看起來是客觀的技術選擇，實際上是站位決定的結論——劃分本身已經預先決定了哪些深度會被探索、哪些會被永久略過。

[oracle-principles × perspective-principles] Oracle 邊界——哪些操作屬於結構性診斷、哪些屬於需要 user 確認的內容生成——本身是視角依賴的判斷，不是自明的分類。從系統健康視角看似客觀的結構缺陷，從意義創建視角看可能是內容決策。邊界劃定的可靠性取決於「結構性」的定義從哪個視角建立，而這個視角假設必須顯式到足以讓邊界的合法性可以被辨識和爭論。

[oracle-principles × execution-principles] Execution 要求 agent 在 runtime 即時將模糊分類為工具模糊或感知模糊並採取不同行為，但 oracle 說「分類判斷本身屬於 user oracle domain」。這產生實踐張力：如果每次分類都送出確認，execution 的「工具模糊不得升級」就失效；如果 agent 單方面分類，oracle 的保護就被繞過。兩者同時成立才能看到解法的形狀：agent 可以即時做出分類判斷並行動，但必須將這個分類視為暫時性的——如果後續發現分類錯誤（把 user oracle 誤判為 tool oracle），必須回溯修正，而非讓錯誤分類隨任務結束而被帶出去。

[oracle-principles × sparse-principles] Agent 單方面將某個操作分類為「結構性診斷」（tool oracle domain）而實際上它屬於「內容生成」（user oracle domain），是一種 user 決策空間的無正當理由收窄——與 sparse 定義的不合法約束具有相同的失效結構。需要 sparse 的代價/收益框架才能辨識這個收窄是不合法的（代價：user 失去一個屬於自己的決策；收益：agent 沒有獲得任何合法的覆蓋），需要 oracle 才能辨識被收窄的是什麼。

[oracle-principles × intent-principles] 當任務涉及 oracle domain 判斷時，完整性終止條件（intent）不能在 user oracle 問題仍開放的情況下被宣告閉合。「工作完成了」的閉合條件，在 tool oracle 問題（agent 可解決）和 user oracle 問題（需要確認）之間是結構不同的。涉及 oracle 判斷的任務，其終止條件必須明確區分這兩種開放狀態——否則 agent 可以形式上滿足終止條件，但實質上將 user oracle 問題遺留在未解決的狀態帶出任務。

[oracle-principles × architecture-principles] 填寫 oracle_decl 欄位——宣告 agent 結構性感知不到的事——本身是 user oracle 行為。Agent 無法透過內省或讀入 principles 來確定自身結構性盲區的完整範圍；oracle_decl 的內容邊界屬於 user 的知情權而非 agent 的推導能力。Architecture 定義 oracle_decl 作為這類宣告的指定欄位；oracle-principles 確立填寫 oracle_decl 是 user oracle 行為，不是 tool oracle 行為。依賴 principles 推導 oracle_decl 內容的 skill 設計者，在形式上完成了欄位，但實質上做了不屬於自己域的內容決策。

[oracle-principles × harness-principles] Compile 時要求 user 確認每個候選命題（harness-principles 規定的程序），不是程序性謹慎，而是結構性必要。判斷一個命題是否真正表達了跨越視角的結構（而非重述單一 principles 的內容），是內容品質判斷，屬於 user oracle domain——agent 無法透過結構分析確認「這是交叉，不是鄰近並列」。Harness 規定確認必須發生；oracle 解釋為什麼 agent 無法代替這個確認：它位於 agent 結構性感知的邊界之外。

[ratchet-principles × sparse-principles] 覆蓋比對所要求的對照標準本身必須通過 sparse 的合法性評估。一個過度指定「好的輸出長什麼樣」的對照標準（例如「輸出必須包含這幾個節點」），在形式上是 ratchet 要求的宣告，但實質上是嵌入評估邏輯的路徑約束——它收窄了 agent 的有效輸出空間，而非定義品質邊界。兩個 principles 同時成立才能看見問題：ratchet 要求宣告，sparse 檢測宣告的內容是否為合法約束。

[ratchet-principles × intent-principles] 持久化輸出 skill 的完整性終止條件（intent）與覆蓋比對（ratchet）是結構上獨立的兩個閘，都必須通過。「輸出完整」不蘊含「輸出優於現有版本」，反之亦然——一個 skill 可以在產出合格完成物的同時，該完成物仍劣於現有版本；也可以產出明確更好的版本，但技術上任務尚未完成。兩個閘各自防禦不同的失效，不能互相取代。

[ratchet-principles × architecture-principles] 持久化輸出 skill 的對照標準屬於輸出規格（output spec），依 architecture 的 oracle 分類永遠是 user oracle domain，不得遷移進 principles 或由 agent 從 principles 推導。Ratchet 要求對照標準被宣告；architecture 確立了宣告的位置（edges）與性質（user oracle）。Agent 無法透過讀入任何組合的 principles 來自行決定「更好」的定義，這是結構性而非程序性的限制。

[ratchet-principles × harness-principles] 判斷 fresh compile 是否應覆蓋現有 lens，需要同時應用 ratchet 的「明確優於」判斷結構與 harness 的品質定義。Ratchet 提供決策結構（比對後才覆蓋）；harness 提供比對的內容（更強的透鏡效果、更完整的 edge 覆蓋、不是查找表）。兩者缺一，「明確優於」就只是一個沒有度量衡的形式判斷，比對可以完成但結論不可信任。

[ratchet-principles × perspective-principles] Ratchet 的比對判斷（「此次產出是否明確優於現有版本？」）是視角依賴的：同一組新舊輸出，從不同視角評估可能得到不同結論。若對照標準所依賴的評估視角未被顯式化，比對可以形式完成但實質任意——評估者得到不同結論而不知道分歧點在哪裡。Ratchet 說比對必須發生；perspective 說比對的評估站位必須可見到足以讓分歧可被識別與追溯。

[ratchet-principles × oracle-principles] Ratchet 的覆蓋比對包含兩種性質不同的子判斷，oracle 域歸屬不同。結構完整性（「輸出是否滿足所有必要的結構條件？」）屬於 tool oracle——agent 可自行判斷。內容品質（「輸出是否比現有版本更好地服務於意圖？」）屬於 user oracle——需要 user 確認。Ratchet 說比對必須發生；oracle 劃分哪些判斷 agent 可以單方面完成，哪些必須送出確認。忽略這個劃分，比對要麼錯誤自動通過了 user oracle 判斷，要麼錯誤地把 tool oracle 判斷也上升為待確認事項。

[averaging-principles × solidify-principles] Solidify 的兩個必要條件——深度與完整性——的度量單位都由 averaging 提供。深度的基線是 averaging 定義的「在未劃分的整體空間取平均值」的輸出；完整性的結構是 averaging 定義的「劃分已宣告、所有子空間已操作、終止條件已確認」的完成模式。沒有 averaging，solidify 的兩個條件只是抽象要求，缺乏可操作的度量基準；沒有 solidify，averaging 的標準不知道自己在 Layer 3 中被用作固化合法性的判定框架。兩者互為對方在各自不足的層面上的具體化。

[framing-principles × averaging-principles] 兩者是序列關係但不可互替。Framing 決定哪個子空間對 user intent 是正確的；averaging 確保在那個子空間內的深度。失效模式正交：framing 失效產出的是不管多深都跟 user intent 無關的結果；averaging 失效產出的是切題但淺層的結果。兩者都沒有感知對方失效的機制——averaging 無法偵測子空間選錯了，framing 無法偵測子空間內執行太淺。只有同時成立才能在切題性與深度兩個維度上同時評估輸出品質。

[framing-principles × intent-principles] Intent 可在兩個不同時間點丟失。Framing 處理執行前的丟失：agent 在錯誤子空間執行，使目標達成結構性不可能，無論 intent-principles 在執行 loop 內應用得多完整都無法補救。Intent-principles 處理執行中的丟失：agent 在正確子空間內從目標漂移向清單完成。兩者不可互替——對一個 framing 錯誤的執行正確應用 intent-principles，結果是 agent 忠實地把錯誤目標追到完成。意圖保護需要兩個時間點都守住。

[framing-principles × oracle-principles] Framing 的預設策略——假設後宣告執行——是一個 tool oracle 動作：agent 自行決定子空間假設。宣告這個要求是讓 oracle 邊界可見的機制：顯式宣告假設，才能讓後續的錯誤假設有機會被 user 識別並修正（user oracle 保護）。沒有 framing 提供的脈絡，oracle 看不到這個具體的 tool oracle 動作為何需要可見性機制；沒有 oracle，framing 無法解釋為何「假設」必須伴隨「宣告」——靜默假設是 oracle 邊界違反，顯式宣告是可逆的 tool oracle 行為。

[framing-principles × execution-principles] 模糊有時間結構，兩個 principles 各管一段。Framing 處理輸入模糊：足以讓 agent 選擇不同子空間的模糊必須在執行 loop 開始前解決。Execution-principles 處理執行中浮現的模糊。兩者同時成立才能看到：把 framing 問題延遲到執行中處理，是用錯工具——在錯誤子空間裡跑完整個 loop 後才浮現模糊，代價結構根本不同於執行中途遭遇的工具模糊或感知模糊。

[framing-principles × perspective-principles] Framing 的「可從 context 推斷」是視角依賴的。哪些維度算是可合理推斷、哪些算是真正缺失，取決於評估者對 user context 的認識站位。Framing 提供測試問題，但沒有指定從哪個視角評估可推斷性。Perspective 說這個評估站位必須被顯式持有。兩者同時成立：從錯誤視角做 framing 判斷，會把真正缺失的維度誤判為可推斷——framing 問題看起來已解決，原始模糊仍在。

[layer-integrity-principles × sparse-principles] LIP 的分層要求——結構性結論必須在評估性因素進入前完成——本身是需要通過 sparse 代價/收益框架才能確立合法性的約束。Sparse 問：移除這條，agent 的有效探索空間增加嗎？LIP 的回答是：增加的只有評估性因素提前混入結構性綜合的空間，但那個空間產出方向不穩定的結論，不是有效探索。兩者同時成立才能看到：層次分離不是路徑規格（代價大於收益），而是封閉系統性錯誤入口的邊界定義——代價等於封閉的是無效探索，不是有效路徑。

[layer-integrity-principles × intent-principles] 層次污染（評估性因素進入結構性綜合）與目標污染（清單取代意圖）共享同一個失效特徵：agent 的可見輸出在形式上滿足某個操作的完成條件，但被執行的實質操作已被悄悄替換。一個被評估性因素污染的結構性結論，看起來是綜合輸出；一個被清單取代的意圖，看起來是目標追蹤。兩種失效都無法從被污染的操作內部被偵測到——這是為何兩者都需要外部約束（LIP 的分離要求、IP 的完整性終止條件）而非操作內的推理改進。兩個 principles 同時成立，才能辨識污染模式的共同結構，不把它們誤診為兩個獨立問題。

[layer-integrity-principles × averaging-principles] Averaging 的子空間優先約束與 LIP 的層次分離約束是正交的——agent 可以同時違反任意一個而不被另一個偵測到。一個 agent 可以正確枚舉子空間（滿足 averaging）而在各子空間的綜合步驟中混入評估性因素（違反 LIP）；也可以層次分離（滿足 LIP）而在未劃分的整體空間直接操作（違反 averaging）。確認輸出滿足深度要求，需要兩個正交約束同時成立，任一缺失讓另一個的存在不足夠。

[layer-integrity-principles × architecture-principles] 當 skill 的綜合步驟混入了結構性結論與評估性操作，正確的診斷層次是 Layer 2（skill 的 edges 缺少分離約束），而非 Layer 3（model 在子空間內的推理品質）。補入 Layer 2 邊界恢復結構；Layer 3 的深度天花板不因此改善。Architecture 的三層正交診斷是必要工具；LIP 確定層次污染具體位於哪一層，以及修補應發生在哪裡。

[layer-integrity-principles × perspective-principles] 「哪些因素屬於結構性操作層，哪些屬於評估性操作層」——LIP 的核心分類——是視角依賴的判斷。從一個視角看是客觀關係定性的因素，從另一個視角看可能是嵌入了評估假設的結論。LIP 要求分層，但不問分類的視角是否被顯式化。Perspective 說視角假設必須顯式到足以讓缺口有機會被辨識。兩者同時成立：以隱性視角做層次分類的 LIP 執行，看起來在分離，實際上是把未顯式化的評估假設藏進了「結構性結論」的外殼中。

[layer-integrity-principles × ratchet-principles] Ratchet 的「明確優於」比對本身是一個兩層操作，受 LIP 的層次完整性標準約束。比對的第一層是結構性操作：新產出是否在 edge 覆蓋、命題強度等客觀維度上更好？第二層是評估性操作：結構性改善是否足夠合理化覆蓋的成本？混入評估性因素在結構比對尚未完成之前，產出情境相關而非結構依據的覆蓋決策。Ratchet 要求比對必須發生；LIP 要求比對本身的兩層操作分離，以確保決策的結構依據可被獨立驗證。

[layer-integrity-principles × solidify-principles] Solidify 的深度標準——「沒有 Fixed Example 的 agent 能輸出這個深度嗎？」——在 LIP 管轄的綜合操作中有一個具體的度量基準：正確執行層次分離的案例，展示了 averaging agent 結構性無法達到的深度，因為未帶入 LIP 約束的 agent 在綜合步驟中自然混入評估因素。層次分離本身是深度標記，而非只是程序合規。沒有 solidify，LIP 沒有判斷展示是否達到固化標準的框架；沒有 LIP，solidify 在綜合操作中缺乏深度錨點的具體形狀。

[layer-integrity-principles × oracle-principles] LIP 的結構性操作層（關係定性）與評估性操作層（成本/優先度判斷）在 oracle 域歸屬上各有不同的對應：結構性結論通常屬於 tool oracle（agent 可從邏輯結構自行確定），評估性判斷通常屬於 user oracle（依賴 user 的情境與偏好）。但「通常」不等於「必然」——某些關係定性需要 user 確認，某些評估判斷有客觀工具依據。LIP 創造分層序列要求；oracle 決定序列中每一層的確認責任。兩者缺一，分層操作看起來完整，但確認責任可能錯置：agent 自行關閉了屬於 user oracle 的結構性結論，或把屬於 tool oracle 的評估判斷不必要地上升為確認請求。
