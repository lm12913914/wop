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

[architecture-principles × perspective-principles] 技能內容「能否從 principles 推導」——architecture 用這個判斷來決定某段內容是否屬於需要 user 確認的內容決策域——是視角依賴的。WOP 框架設計者與領域專家對「可推導」的邊界可能不同，不是因為推理錯誤，而是因為推導起點的知識基礎不同。Architecture 的 oracle 分類標準內建了一個視角假設，這個假設必須被顯式持有，否則「可推導」看起來像客觀判斷，實際上是站位決定的結論。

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

[oracle-principles × perspective-principles] Oracle 邊界——哪些操作屬於結構性診斷、哪些屬於需要 user 確認的內容生成——本身是視角依賴的判斷，不是自明的分類。從系統健康視角看似客觀的結構缺陷，從意義創建視角看可能是內容決策。邊界劃定的可靠性取決於「結構性」的定義從哪個視角建立，而這個視角假設必須顯式到足以讓邊界的合法性可以被辨識和爭論。以候選命題加邊界案例提出確認的互動形式，為這個視角對齊問題提供了具體的交點機制：agent 的候選命題是 agent 視角的顯式化，user 的確認是 user 視角的驗收——候選命題讓 oracle 邊界的視角假設可見到足以讓 user 辨識自己的視角是否與命題匹配。缺少候選命題，雙方站在不同視角但彼此不可見；有了候選命題，oracle 互動從視角未對齊的對話，變成有確定對照基準的視角確認。

[oracle-principles × execution-principles] Execution 要求 agent 在 runtime 即時將模糊分類為工具模糊或感知模糊並採取不同行為，但 oracle 說「分類判斷本身屬於需要 user 確認的內容決策域」。這產生實踐張力：如果每次分類都送出確認，execution 的「工具模糊不得升級」就失效；如果 agent 單方面分類，oracle 的保護就被繞過。兩者同時成立才能看到解法的形狀：agent 可以即時做出分類判斷並行動，但必須將這個分類視為暫時性的——如果後續發現分類錯誤（把需要 user 確認的問題誤判為 agent 可自行解決的問題），必須回溯修正，而非讓錯誤分類隨任務結束而被帶出去。以候選命題加邊界案例提出確認的互動形式，揭示了這個張力在執行序列中的解法形狀：候選命題的形成是 oracle 確認請求的前置步驟，必須在 execution 序列中先完成，才能發出合法的 user oracle 確認請求。把候選命題的形成推遲到 user 回應後才做，等於把本屬於 agent 的推導責任靜默轉移給 user——oracle 確認請求在形式上存在，但 user 面對的是一個 agent 尚未完成 framing 的開放問題，而非可對照的候選命題。

[oracle-principles × sparse-principles] Agent 單方面將某個操作分類為「結構性診斷」（agent 可自行判斷）而實際上它屬於「內容生成」（需要 user 確認），是一種 user 決策空間的無正當理由收窄——與 sparse 定義的不合法約束具有相同的失效結構。需要 sparse 的代價/收益框架才能辨識這個收窄是不合法的（代價：user 失去一個屬於自己的決策；收益：agent 沒有獲得任何合法的覆蓋），需要 oracle 才能辨識被收窄的是什麼。以候選命題加邊界案例提出確認的互動形式，提供了此類不合法收窄在 oracle 互動層的具體形狀：以開放式問題替代候選命題確認，是把「從 context 推導候選命題」這個 agent 應完成的推導步驟省略，要求 user 從零建構答案骨架——sparse 框架下，這個步驟不是可選的認知快捷，而是 agent 的結構性義務；省略等於把義務轉移為 user 的認知負擔，收益是 agent 節省推導步驟，代價是 user 在沒有任何對照基準的情況下回應。

[oracle-principles × intent-principles] 當任務涉及 oracle domain 判斷時，完整性終止條件（intent）不能在 user oracle 問題仍開放的情況下被宣告閉合。「工作完成了」的閉合條件，在 agent 可自行解決的問題和需要 user 確認的問題之間是結構不同的。涉及 oracle 判斷的任務，其終止條件必須明確區分這兩種開放狀態——否則 agent 可以形式上滿足終止條件，但實質上將需要 user 確認的問題遺留在未解決的狀態帶出任務。

[oracle-principles × architecture-principles] 填寫 oracle_decl 欄位——宣告 agent 結構性感知不到的事——本身是需要 user 確認的內容決策行為。Agent 無法透過內省或讀入 principles 來確定自身結構性盲區的完整範圍；oracle_decl 的內容邊界屬於 user 的知情權而非 agent 的推導能力。Architecture 定義 oracle_decl 作為這類宣告的指定欄位；oracle-principles 確立填寫 oracle_decl 是需要 user 確認的內容決策行為，不是 agent 的結構性診斷行為。依賴 principles 推導 oracle_decl 內容的 skill 設計者，在形式上完成了欄位，但實質上做了不屬於自己域的內容決策。

[oracle-principles × harness-principles] Compile 時要求 user 確認每個候選命題（harness-principles 規定的程序），不是程序性謹慎，而是結構性必要。判斷一個命題是否真正表達了跨越視角的結構（而非重述單一 principles 的內容），是內容品質判斷，屬於需要 user 確認的決策域——agent 無法透過結構分析確認「這是交叉，不是鄰近並列」。Harness 規定確認必須發生；oracle 解釋為什麼 agent 無法代替這個確認：它位於 agent 結構性感知的邊界之外。

[ratchet-principles × sparse-principles] 覆蓋比對所要求的對照標準本身必須通過 sparse 的合法性評估。一個過度指定「好的輸出長什麼樣」的對照標準（例如「輸出必須包含這幾個節點」），在形式上是 ratchet 要求的宣告，但實質上是嵌入評估邏輯的路徑約束——它收窄了 agent 的有效輸出空間，而非定義品質邊界。兩個 principles 同時成立才能看見問題：ratchet 要求宣告，sparse 檢測宣告的內容是否為合法約束。

[ratchet-principles × intent-principles] 持久化輸出 skill 的完整性終止條件（intent）與覆蓋比對（ratchet）是結構上獨立的兩個閘，都必須通過。「輸出完整」不蘊含「輸出優於現有版本」，反之亦然——一個 skill 可以在產出合格完成物的同時，該完成物仍劣於現有版本；也可以產出明確更好的版本，但技術上任務尚未完成。兩個閘各自防禦不同的失效，不能互相取代。

[ratchet-principles × architecture-principles] 持久化輸出 skill 的對照標準屬於輸出規格，依 architecture 的 oracle 分類永遠是需要 user 確認的內容決策域，不得遷移進 principles 或由 agent 從 principles 推導。Ratchet 要求對照標準被宣告；architecture 確立了宣告的位置（edges）與性質（需要 user 確認的內容決策）。Agent 無法透過讀入任何組合的 principles 來自行決定「更好」的定義，這是結構性而非程序性的限制。

[ratchet-principles × harness-principles] 判斷 fresh compile 是否應覆蓋現有 lens，需要同時應用 ratchet 的「明確優於」判斷結構與 harness 的品質定義。Ratchet 提供決策結構（比對後才覆蓋）；harness 提供比對的內容（更強的透鏡效果、更完整的 edge 覆蓋、不是查找表）。兩者缺一，「明確優於」就只是一個沒有度量衡的形式判斷，比對可以完成但結論不可信任。

[ratchet-principles × perspective-principles] Ratchet 的比對判斷（「此次產出是否明確優於現有版本？」）是視角依賴的：同一組新舊輸出，從不同視角評估可能得到不同結論。若對照標準所依賴的評估視角未被顯式化，比對可以形式完成但實質任意——評估者得到不同結論而不知道分歧點在哪裡。Ratchet 說比對必須發生；perspective 說比對的評估站位必須可見到足以讓分歧可被識別與追溯。

[ratchet-principles × oracle-principles] Ratchet 的覆蓋比對包含兩種性質不同的子判斷，oracle 域歸屬不同。結構完整性（「輸出是否滿足所有必要的結構條件？」）屬於 agent 可自行判斷的域——agent 可自行判斷。內容品質（「輸出是否比現有版本更好地服務於意圖？」）屬於需要 user 確認的決策域——需要 user 確認。Ratchet 說比對必須發生；oracle 劃分哪些判斷 agent 可以單方面完成，哪些必須送出確認。忽略這個劃分，比對要麼錯誤自動通過了需要 user 確認的判斷，要麼錯誤地把 agent 可自行判斷的問題也上升為待確認事項。這個交叉還延伸到確認機制的形式：ratchet 要求必須宣告對照維度；oracle-principles 解釋了為什麼這是結構必要而非程序謹慎——需要 user 確認的完整性核查不得只以開放性問題（「你覺得哪版好？」）作為唯一機制，必須以具體的比對維度作為錨點，否則 user 在沒有確定感知的情況下無法有效判斷「明確優於」。oracle 說確認必須有錨點，ratchet 提供錨點的具體形式（對照維度）——缺任一，user oracle 確認機制形式存在但功能失效。

[averaging-principles × solidify-principles] Solidify 的兩個必要條件——深度與完整性——的度量單位都由 averaging 提供。深度的基線是 averaging 定義的「在未劃分的整體空間取平均值」的輸出；完整性的結構是 averaging 定義的「劃分已宣告、所有子空間已操作、終止條件已確認」的完成模式。沒有 averaging，solidify 的兩個條件只是抽象要求，缺乏可操作的度量基準；沒有 solidify，averaging 的標準不知道自己在 Fixed Example 層（principles 與 skill 設計均無法直接提供的深度層）中被用作固化合法性的判定框架。兩者互為對方在各自不足的層面上的具體化。

[framing-principles × averaging-principles] 兩者是序列關係但不可互替。Framing 決定哪個子空間對 user intent 是正確的；averaging 確保在那個子空間內的深度。失效模式正交：framing 失效產出的是不管多深都跟 user intent 無關的結果；averaging 失效產出的是切題但淺層的結果。兩者都沒有感知對方失效的機制——averaging 無法偵測子空間選錯了，framing 無法偵測子空間內執行太淺。只有同時成立才能在切題性與深度兩個維度上同時評估輸出品質。

[framing-principles × intent-principles] Intent 可在兩個不同時間點丟失。Framing 處理執行前的丟失：agent 在錯誤子空間執行，使目標達成結構性不可能，無論 intent-principles 在執行 loop 內應用得多完整都無法補救。Intent-principles 處理執行中的丟失：agent 在正確子空間內從目標漂移向清單完成。兩者不可互替——對一個 framing 錯誤的執行正確應用 intent-principles，結果是 agent 忠實地把錯誤目標追到完成。意圖保護需要兩個時間點都守住。

[framing-principles × oracle-principles] Framing 的預設策略——假設後宣告執行——是一個 agent 可自行決定的動作：agent 自行決定子空間假設。宣告這個要求是讓 oracle 邊界可見的機制：顯式宣告假設，才能讓後續的錯誤假設有機會被 user 識別並修正。沒有 framing 提供的脈絡，oracle 看不到這個具體的動作為何需要可見性機制；沒有 oracle，framing 無法解釋為何「假設」必須伴隨「宣告」——靜默假設是 oracle 邊界違反，顯式宣告是可逆的 agent 自主行為。條件性 oracle 回應（「在 X 情況下才成立」）是 framing 缺失維度的 oracle 表達形式——使元素可接受的條件，在 framing-principles 框架下是讓子空間識別仍未完成的缺失維度。Oracle-principles 要求此回應被繼續分解而非錄入；framing-principles 解釋了為何：在缺失維度填補前宣告的任何假說，是對一個尚未識別的子空間所做的靜默判斷。此外，當 framing 指定某個維度為必要而該維度的實際狀態無法從 context 建立時，oracle-principles 的義務被觸發：agent 不得以「預設中性」自行關閉此維度。以候選命題加邊界案例提出確認的互動形式，為 framing 的假設宣告義務在 oracle 互動層提供了具體落點：oracle 確認請求發出前，agent 必須完成候選命題的 framing（「我推導的命題是 X，邊界情境的預期結果為 Y」）。未完成候選命題的 framing 就發出的 oracle 請求，user 面對的不是可對照的候選命題，而是需要 user 自行完成 framing 才能站立的開放問題——framing 的顯式假設宣告義務在此成為 oracle 確認機制是否有效的必要前置。

[framing-principles × execution-principles] 模糊有時間結構，兩個 principles 各管一段。Framing 處理輸入模糊：足以讓 agent 選擇不同子空間的模糊必須在執行 loop 開始前解決。Execution-principles 處理執行中浮現的模糊。兩者同時成立才能看到：把 framing 問題延遲到執行中處理，是用錯工具——在錯誤子空間裡跑完整個 loop 後才浮現模糊，代價結構根本不同於執行中途遭遇的工具模糊或感知模糊。

[framing-principles × perspective-principles] Framing 的「可從 context 推斷」是視角依賴的。哪些維度算是可合理推斷、哪些算是真正缺失，取決於評估者對 user context 的認識站位。Framing 提供測試問題，但沒有指定從哪個視角評估可推斷性。Perspective 說這個評估站位必須被顯式持有。兩者同時成立：從錯誤視角做 framing 判斷，會把真正缺失的維度誤判為可推斷——framing 問題看起來已解決，原始模糊仍在。

[layer-integrity-principles × sparse-principles] 層次分離要求——結構性結論必須在評估性因素進入前完成——本身是需要通過 sparse 代價/收益框架才能確立合法性的約束。Sparse 問：移除這條，agent 的有效探索空間增加嗎？層次分離的回答是：增加的只有評估性因素提前混入結構性綜合的空間，但那個空間產出方向不穩定的結論，不是有效探索。兩者同時成立才能看到：層次分離不是路徑規格（代價大於收益），而是封閉系統性錯誤入口的邊界定義——代價等於封閉的是無效探索，不是有效路徑。

[layer-integrity-principles × intent-principles] 層次污染（評估性因素進入結構性綜合）與目標污染（清單取代意圖）共享同一個失效特徵：agent 的可見輸出在形式上滿足某個操作的完成條件，但被執行的實質操作已被悄悄替換。一個被評估性因素污染的結構性結論，看起來是綜合輸出；一個被清單取代的意圖，看起來是目標追蹤。兩種失效都無法從被污染的操作內部被偵測到——這是為何兩者都需要外部約束（層次分離要求、意圖存活原則的完整性終止條件）而非操作內的推理改進。兩個 principles 同時成立，才能辨識污染模式的共同結構，不把它們誤診為兩個獨立問題。

[layer-integrity-principles × averaging-principles] Averaging 的子空間優先約束與層次分離約束是正交的——agent 可以同時違反任意一個而不被另一個偵測到。一個 agent 可以正確枚舉子空間（滿足 averaging）而在各子空間的綜合步驟中混入評估性因素（違反層次分離要求）；也可以層次分離（滿足層次分離要求）而在未劃分的整體空間直接操作（違反 averaging）。確認輸出滿足深度要求，需要兩個正交約束同時成立，任一缺失讓另一個的存在不足夠。

[layer-integrity-principles × architecture-principles] 當 skill 的綜合步驟混入了結構性結論與評估性操作，正確的診斷層次是 Layer 2（skill 的 edges 缺少分離約束），而非 Layer 3（model 在子空間內的推理品質）。補入 Layer 2 邊界恢復結構；Layer 3 的深度天花板不因此改善。Architecture 的三層正交診斷是必要工具；層次完整性分析確定層次污染具體位於哪一層，以及修補應發生在哪裡。

[layer-integrity-principles × perspective-principles] 「哪些因素屬於結構性操作層，哪些屬於評估性操作層」——層次完整性的核心分類——是視角依賴的判斷。從一個視角看是客觀關係定性的因素，從另一個視角看可能是嵌入了評估假設的結論。層次分離要求分層，但不問分類的視角是否被顯式化。Perspective 說視角假設必須顯式到足以讓缺口有機會被辨識。兩者同時成立：以隱性視角做層次分類的 層次分類執行，看起來在分離，實際上是把未顯式化的評估假設藏進了「結構性結論」的外殼中。

[layer-integrity-principles × ratchet-principles] Ratchet 的「明確優於」比對本身是一個兩層操作，受層次完整性標準約束。比對的第一層是結構性操作：新產出是否在 edge 覆蓋、命題強度等客觀維度上更好？第二層是評估性操作：結構性改善是否足夠合理化覆蓋的成本？混入評估性因素在結構比對尚未完成之前，產出情境相關而非結構依據的覆蓋決策。Ratchet 要求比對必須發生；層次完整性要求比對本身的兩層操作分離，以確保決策的結構依據可被獨立驗證。

[layer-integrity-principles × solidify-principles] Solidify 的深度標準——「沒有 Fixed Example 的 agent 能輸出這個深度嗎？」——在層次分離約束管轄的綜合操作中有一個具體的度量基準：正確執行層次分離的案例，展示了未進行子空間劃分的 agent 結構性無法達到的深度，因為未帶入層次分離約束的 agent 在綜合步驟中自然混入評估因素。層次分離本身是深度標記，而非只是程序合規。沒有 solidify，層次分離沒有判斷展示是否達到固化標準的框架；沒有層次分離，solidify 在綜合操作中缺乏深度錨點的具體形狀。

[layer-integrity-principles × oracle-principles] 層次完整性框架的結構性操作層（關係定性）與評估性操作層（成本/優先度判斷）在 oracle 域歸屬上各有不同的對應：結構性結論通常屬於 agent 可自行判斷的域，評估性判斷通常屬於需要 user 確認的決策域。但「通常」不等於「必然」——某些關係定性需要 user 確認，某些評估判斷有客觀工具依據。層次完整性分析創造分層序列要求；oracle 決定序列中每一層的確認責任。兩者缺一，分層操作看起來完整，但確認責任可能錯置。以候選命題加邊界案例提出確認的互動形式，具體揭示了 oracle 互動本身的層次結構：候選命題的形成（「我推導命題 X，邊界情境預期為 Y」）是結構性操作，屬於 agent 可自行完成的域；候選命題的驗收（user 確認 X 是否成立、Y 是否可接受）是評估性操作，屬於需要 user 確認的域。Agent 在未完成候選命題 framing 的情況下直接發出確認請求，是 oracle 互動層的層次完整性違反——結構性操作尚未完成，評估性確認已被要求啟動。

[completeness-principles × architecture-principles] Skill 的封閉操作集合宣告了完整性，但完整性屬於哪種強度，architecture 的設計規範不要求顯式標示。兩者同時成立才能看到缺口：一個封閉集合可能是結構保證型（集合由數學結構窮舉）、宣告依賴型（集合由設計者宣告，遍歷完 = 在集合內完整）、或枚舉依賴型（集合本身是 agent 主觀判斷的產物）。三種強度的集合對 agent 後續操作的授權範圍截然不同。Architecture 要求封閉集合存在；completeness 要求封閉集合的完整性強度在 skill edges 中被顯式標示。

[completeness-principles × averaging-principles] 閉合機制的強度類型決定了合法的完整性宣告上限。Averaging 要求枚舉型終止條件補入外部可驗證的閉合機制；completeness 要求完整性強度被顯式標示。兩者同時成立才能看到：閉合機制本身帶有強度——數學結構閉合 → 結構保證型；宣告集合遍歷 → 宣告依賴型；主觀判斷沒有更多了 → 枚舉依賴型（即使補了機制，若機制本身仍依賴主觀感知，強度不提升）。沒有 completeness，averaging 補入閉合機制後不知道需要標示強度；沒有 averaging，completeness 不知道枚舉型必須補入外部機制才能構成任何有效宣告。

[completeness-principles × execution-principles] 完整性強度的判斷在 runtime 涉及兩個性質不同的操作，oracle 域歸屬不同。識別當前操作屬於哪種完整性強度（結構保證型、宣告依賴型、枚舉依賴型）——屬於 agent 可自行判斷的域，agent 可從操作結構自行確定。確認這個強度是否足以滿足 user 的實際需求——屬於需要 user 確認的決策域，取決於 user 對精確度的要求與所在情境。兩者不可混同：agent 自行宣告「此操作屬於結構保證型完整」是合法的 agent 自主判斷；agent 自行決定「宣告依賴型完整對這個 user 而言已足夠」是未授權代理 user 決策，不合法。

[completeness-principles × harness-principles] Harness 自身的 edge 覆蓋是以 agent 主觀判斷「已無新的結構性交叉」作為終止條件的完整性——沒有數學結構保證所有有效 edges 都被找到。Completeness 對此類主觀終止型輸出有額外要求：除標示強度外，必須同時說明可能未覆蓋的方向，否則免責聲明不具可行動性。Harness 在顯示完整性強度的同時，需要指出 compile 可能系統性遺漏的 edge 類型（例如：高度不對稱的跨越結構、需要三方 principles 才能表達的命題）——這讓 Harness 的使用者知道在哪些方向補充掃描。

[completeness-principles × intent-principles] 完整性終止條件的充分性（intent 要求）與完整性強度的誠實性（completeness 要求）是不可分離的。一個終止條件若以「完整」作為閉合宣告，但未標示這個「完整」屬於哪種強度，充分性驗收在形式上通過，但實質上允許了強度降格而不被察覺——agent 可以以枚舉依賴型完整通過原本需要結構保證型完整的終止條件。兩者同時成立：真正充分的終止條件，必須同時宣告完整性強度；強度誠實性是充分性的必要條件，不是獨立的附加要求。在行為推斷型提取中，這個交叉有更具體的形狀：雙向驗證（正案例符合 + 反案例拒絕）是讓終止條件從枚舉依賴型升格為宣告依賴型的具體機制——它讓 intent 要求的「完成清單後目標仍可以答否」有了外部結構依據，不依賴 agent 主觀感知邊界。

[completeness-principles × oracle-principles] 完整性強度涉及兩種性質不同的判斷，oracle 域歸屬不同，不可合一。識別某操作屬於哪種完整性強度——屬於 agent 可自行確定的域。確認這種強度對 user 的當前需求是否充分——屬於需要 user 確認的決策域，依賴 user 對精確度的要求、風險容忍度、情境脈絡。混同這兩個操作的結果：要麼 agent 代替 user 決定「宣告依賴型已足夠」，要麼把純粹的強度識別也送出確認請求。在行為推斷型提取中，user oracle 完整性確認所需的具體錨點（oracle-principles 要求），與雙向驗證所需的正/反案例集合（completeness-principles 要求），結構上是同一組物件——案例集合同時承擔錨點職責與驗證職責。以開放性問題替代具體案例，在這個域中同時違反了兩個 principles：失去了 oracle 確認的錨點，也失去了 completeness 雙向驗證的基礎。

[completeness-principles × perspective-principles] 「完整」作為輸出標籤，隱含了對完整性強度的視角假設——且這個假設在強度未顯式化時，使用者的預設是最強的一種（結構保證型）。這個視角偏移是系統性的：以主觀判斷作為終止條件的輸出若未標示強度，使用者在後續決策中的信心校準基準就被扭曲。Perspective 說視角假設必須顯式；completeness 具體指出「完整」標籤內建的視角假設是什麼、它如何在不同強度間系統性地向最強方向偏移。

[completeness-principles × ratchet-principles] Ratchet 的「明確優於」比對必須將完整性強度納入比對維度。一個完整性強度從枚舉依賴型提升為宣告依賴型的新版本，在這個維度上明確優於舊版本——即使輸出在其他維度持平。反向亦然：一個強度降格（或強度未標示）的新版本，在 completeness 維度上明確劣於標示了強度的舊版本。沒有 completeness，ratchet 的比對缺少這個維度，強度降格可能在其他維度的改善中被掩蓋而通過比對；沒有 ratchet，completeness 無法阻止強度標示在覆蓋時被靜默移除。

[completeness-principles × solidify-principles] Solidify 的完整性必要條件——「劃分已宣告、所有子空間都已被操作、終止條件已確認」——屬於遍歷已宣告集合即視為完整的強度，不是結構保證型。這個區別有實質意涵：此強度的保證上限是「在宣告的劃分內完整」，而宣告的劃分本身是否覆蓋了所有應覆蓋的子空間，不在保證範圍內。Fixed Example 若以「完整性條件已滿足」作為深度宣告的基礎，需要同時標示這個「完整」屬於宣告依賴型。Solidify 定義完整性條件的結構；completeness 定義這個結構所能宣告的強度上限。

[completeness-principles × sparse-principles] 完整性強度顯式化的要求，在 sparse 框架下是代價最低、收益最高的合法約束形式。代價：在輸出或終止條件中附加一個強度標示。收益：消除 user 在強度未標示時系統性地採用最強假設的認知偏移——這個偏移影響所有後續基於此輸出的決策。Sparse 問移除這條約束是否讓有效探索空間增大；completeness 的回答是：移除後增大的是「以錯誤強度假設做決策」的空間，不是有效探索空間。

[averaging-principles × intent-principles] 以主觀枚舉作為終止條件，在結構上封閉了 intent 要求的「否」的可能性。Intent 的完整性終止條件要求：完成清單後，目標是否達成的問題仍然可以答「否」——這是充分性的核心。但主觀枚舉的終止判斷是「agent 認為已無新元素」，這個判斷的邊界是 agent 的知識範圍，而 agent 的知識範圍就是它枚舉結果的來源。因此主觀枚舉的終止條件結構性地讓「否」消失：agent 永遠能在自己的知識邊界內找到「沒有更多了」的確認，無法從外部結構偵測到探索尚未完成。此外，子空間操作完成但未通過綜合步驟品質驗收（統一框架 vs 串接），是 intent 終止條件允許的第二個「否」方向：所有子空間已操作不等於目標已達成，若綜合步驟產出串接而非統一框架，清單完成與目標達成在此點分叉。Averaging 定義綜合步驟的合法性；intent 要求目標達成是終止的必要條件——兩者同時成立才能看到綜合步驟品質是終止條件的必要驗收維度，不只是執行細節。

[averaging-principles × oracle-principles] 枚舉型操作中，需要閉合機制這件事的識別與閉合機制應採用何種形式，分屬兩個 oracle 域。識別「當前終止條件屬於主觀枚舉型，因此需要補入外部可驗證的閉合機制」——屬於 agent 可自行確定的域。決定閉合機制的具體形式——屬於需要 user 確認的決策域，依賴對問題領域的深度知識與 user 對精確度的要求，agent 無法單方面確定哪種外部結構構成「可驗證的閉合」。沒有 oracle，averaging 的「補入外部可驗證閉合機制」看起來是單一的 agent 任務；沒有 averaging，oracle 不知道這個特定的判斷責任分割點存在（agent 識別到需要閉合機制後，閉合機制形式的確認責任歸屬）。兩者同時成立：agent 識別需要閉合機制後，閉合機制的形式選擇必須浮現給 user 確認，不是 agent 自行決定。

[sparse-principles × solidify-principles] Fixed Example 的深度門檻本身是一條約束，它的合法性需要 sparse-principles 的框架來確立：門檻設太高關閉了合法的錨點（有效探索被移除）；設太低允許 averaging 水準的案例進入（無效雜訊固化為錨點）。Sparse 提供的校準問題（移除這條，開放的是有效還是無效探索空間？）需要 solidify 提供的領域語義（什麼是 Fixed Example 層的深度（principles 和 skill 設計均無法直接提供的深度））才有對象可以問。兩者缺任一，深度門檻只是任意數字；兩者同時，它才有結構性依據。

[sparse-principles × framing-principles] Framing 解析策略各自帶有約束代價，sparse-principles 的代價/收益框架是唯一能從外部識別其中不合法策略的工具。一個「規定 agent 進入哪個子空間」的策略，在 framing-principles 的視角內看起來是解析方案，在 sparse-principles 的視角看是路徑規格——兩者視角不同，診斷不同。缺少 framing，sparse 沒有評估對象；缺少 sparse，framing 無法自我診斷哪些策略本身就是它禁止的路徑約束。

[intent-principles × solidify-principles] Fixed Example 的固化合法性需要同時通過兩個不能互相取代的測試。Solidify 的完整性測試（劃分宣告、所有子空間操作、終止確認）確保案例在結構上走透；intent 的意圖存活測試確保案例走透的是正確目標，而非清單行為。一個案例可以完整地走完所有步驟，同時錨定的是清單執行而非意圖達成。固化前未同時運行兩個測試，製造出的 Fixed Example 可能完整且深入地示範了錯誤的事情。

[architecture-principles × execution-principles] 執行中遭遇 skill edges 缺失的約束時，這個缺失的 oracle 域歸屬取決於 architecture-principles 的責任地圖：若缺失的約束在架構上屬於 principles 層（跨 skill 通用標準），agent 可從 principles 推導，是 agent 可自行解決的問題；若它屬於 skill 的需要 user 確認的內容決策域（輸出規格、意圖特定邊界），agent 無法從結構自行確定，需要 user 確認。Architecture 提供定位，execution 提供分類框架；缺少定位，分類沒有結構依據；缺少分類框架，定位沒有執行時後果。

[architecture-principles × averaging-principles] Architecture-principles 要求 skill 在 edges 中定義領域特定的劃分方式（skill 設計層的職責）；averaging-principles 要求在執行時顯式枚舉劃分並逐子空間操作。這是兩件獨立的事：skill 設計時定義了劃分，不等於 agent 執行時會自動顯式枚舉它；agent 執行時顯式枚舉的劃分，若偏離 skill 設計意圖，則在架構上不合法。設計責任（architecture）和執行責任（averaging）不可互相取代，且各自有各自的失效模式，只有兩者同時讀入才能看見這個落差。

[architecture-principles × solidify-principles] Fixed Example 的合法性需要兩個可以獨立失敗的測試：architecture 的測試問它是否補充了 Layer 1（principles）和 Layer 2（skill）管不到的深度層；solidify 的測試問案例本身是否夠深夠完整。案例可以通過架構測試（確實補了缺口）而不通過品質測試（補得太淺）；也可以通過品質測試（深且完整）而不通過架構測試（深度在 principles 或 skill 已覆蓋的區域）。兩個必要條件各自獨立，缺任一都無法確認 Fixed Example 的合法性。

[architecture-principles × framing-principles] Architecture-principles 定義的兩種執行層類型——預先定義合法操作集合後從中選取、以及開放生成——對 framing 的充分性要求有結構性差異。預先定義集合的執行預限制了子空間範圍，framing 只需要識別哪些操作適用，signal 充分性標準較低；開放生成沒有預設限制，framing 必須完整識別子空間，signal 充分性標準顯著更高。Framing-principles 的充分性測試必須依 architecture 定義的執行類型校準——同一個 input signal，對封閉集合可能已足夠，對開放生成可能嚴重不足。

[harness-principles × execution-principles] 提供可逐條對照條目而非整合透鏡的 Harness，把 pre-execution principles routing 推進執行中途，讓 routing 失效偽裝成執行中的 agent 可自行解決問題。這些問題在 execution-principles 的框架下看起來是 agent 應能自行解決的工具模糊，實際上是 Harness 設計失效製造的假問題——它們的根本來源是需要 user 確認的內容判斷（哪些 principles 適用於這個任務）。Harness 的透鏡品質（harness-principles）直接調節執行中 agent 自行解決問題的表面積（execution-principles）；兩者分離時，Harness 失效的執行成本是隱形的。

[harness-principles × averaging-principles] Harness 的 routing 功能在 principles 選擇的 meta 層履行了 averaging-principles 的枚舉要求：讀入 Harness 使 agent 在執行前能顯式識別哪些 principles 與當前任務相關，而不是對所有 principles 空間取平均。一個未提供有效 routing 的 Harness（提供可逐條對照條目的失效形態），強迫 agent 進入 meta 層的 averaging——對所有 principles 同等權重應用，或在執行中途才做 principles 識別，違反 averaging 的「枚舉優先」要求。Harness 的設計合法性（harness-principles）和 principles 選擇的枚舉結構（averaging-principles）互相定義：前者說明 routing 的形式，後者說明為何 routing 必須在執行前發生。

[harness-principles × solidify-principles] Solidify-principles 要求 Fixed Example 展示的深度超越「沒有 Fixed Example 的 agent」的基線，但這個基線 agent 有一個被隱藏的參數：它是否配備了 Harness？一個 Harness 裝備完整的 agent，在 cross-principles 整合判斷上的基線深度，顯著高於裸 agent。Fixed Example 若只超越裸 agent 基線、未超越 Harness-equipped agent 的基線，在有 Harness 的系統裡不構成有效的 Fixed Example 深度錨點。Harness-principles 定義的透鏡功能（agent 能力提升的結構性來源）改變了 solidify-principles 深度評估的有效基線；不同時讀入兩者，固化的深度門檻是錯位的。

[harness-principles × layer-integrity-principles] Harness 的情境無關性（harness-principles 的核心要求）是 compile 過程遵守 layer-integrity-principles 的可觀測產物：結構性邊掃描（哪些 principles 對存在真正的結構性交叉？）必須在任何情境評估（這個交叉對當前任務相關嗎？）進入前完成。一份情境相關的 Harness，是 compile 過程中結構性分析被情境因素污染的直接証據——layer-integrity-principles 定義了違反的過程形態，harness-principles 定義了違反後產出的形態。兩者互相解釋彼此的存在原因。

[harness-principles × framing-principles] Harness 是 principles 選擇這個 meta 層的 framing 工具：讀入 Harness 提供了識別哪個 principles 子空間相關所需的 signal，這是 framing-principles 的充分性要求在 meta 層的實例。一份有豐富跨 principles 洞見但 routing signal 不足的 Harness，讓 agent 擁有知識但缺乏 framing 依據，無法正確識別相關 principles——它同時失敗於 harness-principles（透鏡要求）和 framing-principles（充分性要求），但失敗原因不同。Harness 設計需要同時通過透鏡測試（harness-principles）和 meta 層 framing 充分性測試（framing-principles）；缺任一只看見問題的一半。

[perspective-principles × execution-principles] 隱性視角假設（perspective-principles 的禁止對象）在執行中系統性地製造 oracle 分類錯誤（execution-principles 的關鍵操作）。當視角假設未被宣告，agent 面對的模糊看起來是 agent 可自行解決的——「哪個視角？」這個問題似乎可以從 context 推斷；但實際上它需要 user 確認——只有 user 知道意圖站在哪個視角。Agent「選一個視角繼續」在形式上完成了自主解決，實質上是未授權的 oracle 域越界。Perspective-principles 防止假設被隱藏；execution-principles 揭示假設被隱藏後的執行代價是 oracle 分類系統性錯誤。

[perspective-principles × solidify-principles] Fixed Example 展示的深度是視角特定的：它在特定的問題站位上展示了超越 averaging 的深度，但這個站位若不顯式聲明，讀取案例的 agent 無法判斷自己的當前視角是否與案例吻合——錨定功能在不同視角下是不可靠的。Solidify-principles 的深度標準必須從顯式聲明的視角評估（perspective-principles 的要求），否則「足夠深」這個判斷自身就是視角依賴而未宣告的結論。一個視角隱含的 Fixed Example，深度表面上達標，實際上只對特定視角的 agent 有錨定效果。

[ratchet-principles × execution-principles] Ratchet 比對產出不確定結果（新舊版本無法明確判斷孰優孰劣）時，ratchet-principles 說「維持現有」；但這不是終結動作——execution-principles 揭示了它的後續義務：比對不確定性屬於需要 user 確認的決策域，agent 無法從結構自行確定「哪個版本更好地服務於意圖」，必須浮現給 user。「維持現有」是安全預設行為，不是 oracle 問題的解答。缺少 execution-principles，ratchet 的「維持現有」看起來是完整的決策規則；加入 execution-principles，它被揭示為一個暫時性行為，後面仍有浮現義務。

[ratchet-principles × averaging-principles] Ratchet 的比對操作本身必須遵循 averaging-principles 的枚舉要求：對整體輸出做比對（未枚舉子空間）等同於 averaging，可能以整體持平的結論掩蓋子空間層面的局部退步。新版本在覆蓋子空間改善而在深度子空間退步的情況下，整體比對可能稱之為「持平」，子空間比對揭示的是「深度維度明確退步」。Ratchet-principles 要求比對必須發生；averaging-principles 要求比對本身必須是子空間層級的，而非整體平均化的結論——缺任一，比對形式上完成但可能結構上失效。

[ratchet-principles × solidify-principles] 固化（solidify-principles）是一種持久化覆蓋操作，ratchet-principles 的要求完全適用：深度比對必須有顯式標準，且測試方向必須是雙向的——不只是「這個案例值得成為 Fixed Example？」，也必須是「這個案例值得取代現有的 Fixed Example？」。一個隱性感受的「這個更好」，在 ratchet 框架下是不合法的覆蓋依據，即使它通過了 solidify 的深度和完整性測試。固化的雙重屬性（品質操作 + 持久化覆蓋）只有同時讀入兩個 principles 才可見。

[ratchet-principles × framing-principles] Framing 失敗（framing-principles 的違反）讓後續的 ratchet 比對（ratchet-principles 的要求）在結構上失效：在錯誤子空間執行產生的輸出，與正確子空間建立的比對基準，分屬不同子空間——跨子空間邊界的比對在結構上沒有意義。Ratchet-principles 要求比對必須在覆蓋前發生；framing-principles 的充分性要求是這個比對在結構上有效的前提條件。Framing 失敗不是 ratchet 決策場景，它是 ratchet 前置條件的失效——這個依賴方向只有兩者同時讀入才可見。

[oracle-principles × solidify-principles] Solidify-principles 的兩個必要條件在 oracle-principles 的框架下有截然不同的確認責任。結構完整性（劃分已宣告、所有子空間已操作、終止條件已確認）是 agent 可自行核查的域：agent 可從執行軌跡自行驗證，不需要 user 介入。深度評估（「這個案例是否展示了超越 averaging 基線的深度？」）是需要 user 確認的決策域：它依賴 user 對 skill 深度標準的意圖，agent 結構性無法自行確認。未讀入 oracle-principles，solidify 的兩個條件看起來對稱可並行驗證；讀入後，固化流程需要在深度評估這個節點顯式地浮現給 user 確認。

[execution-principles × averaging-principles] Averaging-principles 要求在執行前識別並顯式枚舉劃分方式，而這個識別步驟本身可能產生模糊——「我不確定如何劃分這個空間」。Execution-principles 的 oracle 分類框架必須應用於此：若劃分結構內建於任務（agent 可從任務定性自行確定），這是 agent 可自行解決的問題，解決並繼續；若劃分取決於 user 意圖（不同劃分方式對 user 意義不同），這是需要 user 確認的問題，必須浮現。錯誤分類製造不必要打斷或製造不服務 user 意圖的劃分——兩種方向的錯誤各自只有同時讀入兩個 principles 才可見。

[execution-principles × solidify-principles] Solidify-principles 的深度評估屬於需要 user 確認的決策域，因此它在 execution-principles 的框架下有具體的執行後果：固化決策不能是 agent 在執行中途靜默自行完成的動作，它必須在執行流程中產生一個顯式的浮現暫停點。Execution-principles 定義了需要 user 確認的問題在執行中的合法行為（浮現，不得用推論填補）；solidify-principles 定義了固化操作的存在；兩者同時成立才能建立：固化是執行流程中的結構性暫停點，不是 agent 可以自行決定的內部動作。

[execution-principles × layer-integrity-principles] Execution-principles 的核心操作——將模糊分類為 agent 可自行解決或需要浮現給 user——本身是一個結構性操作，受 layer-integrity-principles 的層次完整性要求約束：分類必須在評估性因素（浮現的代價、任務緊迫性、打斷的成本）進入前完成。「浮現代價太高所以歸為 agent 可自行解決」是把評估性判斷混入了結構性分類——layer-integrity-principles 定義的違反；這個模糊被錯誤地關閉為 agent 可自行解決，而非正確地被識別為需要 user 確認然後評估成本。Layer-integrity-principles 要求分類操作保持層次純度；execution-principles 定義了被保護的是哪個操作。

[solidify-principles × framing-principles] Fixed Example 的深度錨定是子空間特定的：它展示的深度假設了特定的子空間情境，這個情境若不在案例中顯式宣告（framing-principles 的要求），讀取案例的未來 agent 無法判斷自己是否在相同子空間——錨定的可靠性對不匹配視角的 agent 是未知的。Solidify-principles 定義了 Fixed Example 作為深度錨點的功能；framing-principles 定義了這個錨點要可靠地被讀取，必須包含顯式的子空間 framing。Fixed Example 設計必須同時滿足品質要求（solidify）和可讀性要求（framing）；缺任一，錨定功能形式存在但實際失效。

[layer-integrity-principles × completeness-principles] 識別完整性類型（completeness-principles 的三種：結構保證型、宣告依賴型、枚舉依賴型）是一個結構性操作，layer-integrity-principles 要求它必須在任何評估性判斷（「這個強度對我們的目的足夠嗎？」）進入前先閉合。評估性問題預設了「哪種類型」已被確認；在類型未閉合時進入充分性評估，等同於以隱性假設（通常是最強類型）替代了結構性確認。缺少 layer-integrity-principles，completeness 的三種類型看起來是可以同時被考量的選項；加入 layer-integrity-principles，類型識別被確立為必須先閉合的結構性操作。

[layer-integrity-principles × framing-principles] 子空間識別（framing-principles 的核心要求）是一個在 layer-integrity-principles 要求下必須有二元閉合的結構性操作：子空間識別了或沒有識別，沒有「差不多識別了」的中間狀態。「差不多 framed 了」混合了結構性問題（子空間識別是否完成？）和評估性問題（識別的精確度是否對我們的目的足夠？），layer-integrity-principles 禁止這種混合——結構性問題必須以二元閉合完成，才能進入充分性的評估性判斷。Framing-principles 定義識別的內容；layer-integrity-principles 揭示識別是需要二元閉合的結構性操作，不是程度問題。此外，子空間活躍性判斷（此類問題是否存在）是結構性操作層；輸入可答性判斷（材料是否有答案）是評估性操作層。以可答性替代活躍性，讓評估性因素在結構性操作尚未完成前提前閉合——跨層污染在子空間識別步驟中的第二個具體形狀（第一個是程度問題取代二元閉合）。兩個 principles 缺任一，見不到：oracle gap 靜默略過不是 framing 充分性問題，而是評估性因素污染了結構性活躍性確認。

[completeness-principles × framing-principles] Framing 充分性宣告（「我已識別正確的子空間」）是一種完整性宣告，必須繼承 completeness-principles 的強度顯式化要求。Framing 充分性可以是結構保證型（任務定義讓子空間無歧義）、宣告依賴型（agent 明確命名所採用的假設子空間）、或枚舉依賴型（agent 判斷已收斂到某個子空間）。未宣告強度時，user 採用最強假設（結構保證型），而 agent 可能只達到了枚舉依賴型識別。兩者同時成立才能看到：framing 的充分性宣告也需要強度誠實性。

[validation-principles × completeness-principles] 行為推斷型提取中，雙向驗證（正向：正案例符合此規則；反向：反案例違反此規則）是讓完整性強度從枚舉依賴型升格為宣告依賴型的結構性閘門。completeness-principles 定義升格的條件，validation-principles 定義任何升格宣告必須通過雙向驗收才算有效——兩者缺一無法表達這個命題。只完成正向驗證後宣告「宣告依賴型完整」，是隱性降格操作：宣告的強度高於操作結構所能支撐的強度，但 agent 在沒有這條命題的情況下不會察覺這個缺口。

[validation-principles × oracle-principles] Oracle Decl 的有效性需要雙向驗收。正向宣告（「agent 結構性感知不到 X」）確認了感知盲區的存在；反向要求（「agent 在 X 不存在時不會誤判 X 存在」）確認盲區不會製造假陽性感知。兩者缺一，Oracle Decl 防禦了感知缺失，但對感知污染毫無屏障——宣告形式完整但保護只有一半。Oracle-principles 定義宣告的必要性；validation-principles 定義宣告必須覆蓋兩個方向才算有效確認。以候選命題加邊界案例提出確認的互動形式中，邊界案例是 validation-principles 的雙向驗收在 oracle 互動層的具體承載：正向確認候選命題成立，反向確認邊界情境的預期結果可接受——兩個方向缺一，oracle 確認只是單向宣告，不是有效的驗收。Oracle-principles 對確認機制的錨點義務（不得以開放式問題作為唯一機制）與 validation-principles 的雙向要求在此共振：邊界案例同時承擔了錨點職責與反向驗收職責。

[validation-principles × ratchet-principles] Ratchet 的「明確優於」判斷需要雙向驗收才能有效：正向（新版本在宣告的比對維度上確實優於舊版本）和反向（新版本在非宣告維度上沒有明確退步）必須同時通過。只完成正向驗收的「明確優於」宣告，允許局部改善掩蓋整體退步——在 edge 覆蓋上改善的同時靜默退步於命題深度，整體比對形式通過，實質批准了品質降格的覆蓋。Ratchet-principles 定義比對必須發生；validation-principles 定義比對必須在兩個方向上閉合。

[validation-principles × layer-integrity-principles] 層次分離的有效性需要雙向驗收：正向確認（評估性因素在結構性結論閉合前確實未進入）和反向確認（結構性分析本身未嵌入隱性評估假設）必須同時通過。缺少反向，「結構性結論」可能是把評估假設以結構語言偽裝後的產物——agent 完成了層次分離的形式要求，但把評估假設藏進了結構性外殼，且不產生可見的失效信號。Layer-integrity-principles 定義分層要求；validation-principles 定義分層有效性的確認必須覆蓋兩個方向。

[validation-principles × intent-principles] Intent 的完整性終止條件需要雙向驗收才能成為有效閘門：正向確認（清單完成後目標確實可以宣告達成）是必要的但不足夠；反向確認（目標不能在清單未完成的情況下被意外宣告達成）防止終止條件從充分條件退化為必要條件。只驗收正向的終止條件允許「過充足」路徑——若任何單一子空間的結果已足以觸發終止，終止條件在反向失效，但 agent 在沒有 validation-principles 的情況下不會察覺需要問這個方向的問題。

[validation-principles × execution-principles] 執行中的 oracle 分類需要雙向驗收：正向確認（「這確實是 agent 可自行解決的問題，我能解決」）和反向確認（「這不是被我誤判為 agent 可自行解決的需要 user 確認的問題」）必須同時通過。只確認正向，讓感覺能解決的需要 user 確認的問題有了不被偵測的通道——agent 把框架選擇、視角假設等屬於需要 user 確認的問題靜默關閉，execution-principles 的分類框架被形式滿足但實質繞過。Execution-principles 定義分類後的行為規範；validation-principles 定義分類本身的有效性需要雙向確認。

[validation-principles × averaging-principles] 合法的綜合輸出（統一框架）與不合法的串接輸出在形式上可以非常相似——加了連接詞的串接在表面上涵蓋所有子空間。正向驗收（這是統一框架嗎？）無法偵測外觀整合的串接；反向方向才能捕捉它：若這個輸出實際上是串接，驗收應當失敗。Averaging 定義統一框架 vs 串接的判斷問題；validation 定義品質驗收必須雙向。兩者缺任一，見不到：綜合步驟的 validate 必須包含反向測試，且反向方向是專門針對外觀整合的串接設計的。

[validation-principles × framing-principles] 活躍判斷的失效有兩個方向：假陽性（不活躍誤判為活躍）和假陰性（活躍以可答性為由被靜默略過）。正向驗收只能偵測前者，偵測不到後者。反向測試才能捕捉：是否有活躍但因材料不可答而被靜默略過的子空間？Framing 定義活躍判斷的正確基準（問題存在性，非可答性）；validation 定義驗收必須雙向。兩者缺任一，見不到：活躍判斷的 validate 必須加入反向方向，且反向是專門針對 oracle gap 靜默略過的具體失效形狀。

[validation-principles × architecture-principles] Commits（skill 的結構性承諾）宣告輸出的不變量，而任何宣告需要通過雙向驗收才算有效確認（validation-principles）。正向驗收（輸出確實具備宣告的不變量）在設計時通常被意識到；反向驗收（宣告的不變量沒有意外排除合法的輸出）卻在 commits 措辭過窄時 silent 失效——architecture 掃描確認 commits 欄位存在且以結構類型分組，但無法偵測宣告本身是否排除了應通過的輸出類型。Architecture-principles 定義 commits 欄位的結構性承諾角色；validation-principles 要求這些宣告必須通過雙向測試才算有效設計。缺任一，commits 設計的合法性只以單向形式確認，反向失效不可見。

[phase-splitting-principles × sparse-principles] Phase-splitting 的「充分細緻性」要求——識別到合法內部邊界就必須切分——需要通過 sparse 框架才能確立它是邊界定義而非路徑規格。Sparse 問：移除「必須切」，開放的是什麼探索空間？開放的是「選擇性忽略合法邊界」的空間，但這個空間的探索結果是錯誤的 phase 識別，不是有效探索。缺少 sparse，agent 可能把強制切分視為過度約束而跳過；缺少 phase-splitting，sparse 沒有具體域可以問這個問題。

[phase-splitting-principles × framing-principles] Phase 識別是 meta 層的 framing 問題：在執行任何 phase 之前，input signal 必須足以識別所有合法的 phase 邊界——否則是在 meta 層犯了 framing 錯誤。Framing 說子空間識別失敗等於深度失效；phase-splitting 定義了 phase 子空間識別的充分性標準（自包含移交產物）。兩者同時成立才能看到：mid-execution 才識別出 phase 邊界，不是 adaptive planning，是 framing 失效在執行中途浮現。

[phase-splitting-principles × intent-principles] Phase-splitting 要求每個 phase 的終止條件獨立；但獨立性是必要條件，不是充分條件——intent 要求終止條件必須是 phase 目標的驗收，不能是步驟完成的清單閉合。一個在 phase-splitting 意義上合法的終止條件（獨立於後續 phase），仍可能違反 intent-principles（清單勾完 = phase 完成，而非目標達成）。兩個閘各自防禦不同的失效，不可互替。

[phase-splitting-principles × oracle-principles] Phase-splitting 的「自包含」判斷在 oracle 域上不對稱：產物結構性完整性（格式、內容是否完整）屬於 agent 可自行判斷的域；「後續 phase 是否真的只需要此產物、不依賴前置執行 context」取決於 user 對任務結構的意圖，屬於需要 user 確認的決策域。Phase-splitting 提供判斷標準，oracle 劃分標準內的兩個子判斷各自屬於哪個域。缺少這個交叉，agent 把整個 phase 邊界合法性判斷歸為 agent 可自行完成的域，靜默越界。

[phase-splitting-principles × averaging-principles] Phase 識別是 averaging 要求在任務規劃層的實例：執行任何 phase 之前，必須先完成所有 phase 的識別（枚舉），再逐一執行（操作）。Averaging 要求枚舉優先於操作；phase-splitting 定義了「合法 phase」的識別標準。兩者同時成立才能看到：「執行中途才識別下一個 phase」是對 averaging 枚舉優先要求的違反，在任務規劃層的具體形狀。

[phase-splitting-principles × completeness-principles] 「所有合法 phase 邊界已識別」的宣告是以 agent 主觀判斷「已無新的合法邊界」作為終止條件的完整性——沒有數學結構保證所有邊界都被找到。Completeness 要求此類輸出必須顯式標示強度，並說明可能遺漏的方向；phase-splitting 的充分細緻性要求是這個完整性宣告的具體對象。缺少這個交叉，phase 識別「完成」的宣告看起來是結構保證型，實際上只是 agent 的主觀感知邊界。

[phase-splitting-principles × validation-principles] 驗收 phase 邊界合法性需要雙向驗收：正向（後續 phase 確實可以用此產物執行）和反向（後續 phase 確實不需要前置執行 context）是兩個不同的測試，必須同時通過。只做正向確認的邊界，可能通過了「產物足夠」但沒有排除「context 也是隱性依賴」——後者是實質不同的失效方向。

[phase-splitting-principles × perspective-principles] Phase-splitting 的「自包含移交產物」判斷是視角依賴的：從生產 phase 的 agent 視角看足夠的產物，從接收 phase 的全新 agent 視角可能不足夠——因為兩者對「需要什麼才能執行」的認識起點不同。Perspective 說這個視角假設必須被顯式持有；phase-splitting 提供了這個視角假設需要被問到的具體域。缺少這個交叉，「自包含性」判斷看起來是客觀標準，實際上是評估者站位決定的結論。

[applicability-principles × averaging-principles] 以任務外觀、輸出形式等表面特徵代替任務性質進行工具路由，是在路由 meta 層做了 averaging-principles 禁止的同一件事：agent 沒有逐一枚舉任務性質的各個維度再分別評估工具適合程度，而是取最易存取的整體信號直接決定路由。Averaging-principles 在輸出生成層要求先枚舉子空間再分別操作；applicability-principles 識別出相同的結構缺陷在路由選擇層的形態——被跳過的枚舉步驟是任務性質維度，而非輸出子空間。兩個 principles 各自只能看到自己管轄層的 averaging 失效，只有同時成立才能識別這兩層是同一個失效的不同實例。

[applicability-principles × framing-principles] 以任務外觀確認工具適用性的路由判斷，在 framing 充分性測試中製造假陽性：agent 以「輸出形式已知、任務看起來清楚」確認子空間已識別，充分性測試在形式上通過，但識別依賴的是任務外觀而非任務性質。Framing-principles 的充分性判斷問題要求確認 signal 是否足以讓合理 agent 收斂到同一子空間；applicability-principles 識別出任務外觀是其中最常見的假陽性來源——「輸出形式確定」不等於「子空間已識別」，但兩者在表面特徵路由下不可區分。只有同時成立才能看到 framing 充分性測試的可靠性前提是工具路由不能依賴表面特徵。

[applicability-principles × oracle-principles] 任務性質真正無法從 context 推斷時，適用性判斷觸發需要外部確認的問題——不是能力問題，而是 agent 結構性感知不到「此任務需要什麼類型的認知操作」，任何以任務外觀填補這個缺口的嘗試均不合法。Oracle-principles 提供升格的操作形式（agent 先形成候選命題，user 確認候選命題是否成立），applicability-principles 提供觸發條件（任務性質無法從 context 推斷、表面特徵不得代理填補）。缺少觸發條件，oracle 有互動形式但不知何時因工具路由需求而啟動；缺少操作形式，applicability 知道要升格但沒有合法的互動機制。

[applicability-principles × layer-integrity-principles] 在尚未識別任務性質的情況下，以任務外觀等表面特徵直接閉合「應路由到此工具嗎？」這個問題，是路由層的層次完整性違反：任務性質識別（結構性操作——這個任務需要什麼類型的認知操作？）尚未完成，路由決策（評估性操作——此工具是否服務於已識別的認知操作？）已以表面特徵代理閉合。Layer-integrity-principles 定義此混入為禁止的操作序列；applicability-principles 具體說明路由層的結構性操作是什麼以及表面特徵路由如何讓評估性結論在結構性操作完成前被宣告。兩者缺任一，路由層的層次混入在各自的診斷框架下都不可見。

[applicability-principles × perspective-principles] 以輸出形式或任務表面複雜度判斷工具適用性，隱含了一個從未宣告的視角假設：「任務外觀決定工具需求」。這個視角假設是隱性的——agent 直接從中行動而不宣告它——這是 perspective-principles 定義的不合法形態。Perspective-principles 要求視角假設顯式化到足以讓缺口有機會被辨識；applicability-principles 識別這個隱性假設的具體內容，並宣告它為不合法代理。工具路由的系統性偏誤，根本上是一個隱性視角假設問題，而非工具評估品質問題，後者的診斷方向會持續偏離根本原因。

[applicability-principles × harness-principles] 提供可逐條對照條目的 Harness 讓以表面特徵代替任務性質的路由判斷獲得合法外觀：「此工具在不在清單裡？」成為可直查的路由決策依據，而這恰好是一個不合法的代理指標——清單是否顯式列出不等於任務性質。以整合判斷框架形成跨越視角的 Harness 在結構上不提供可直查的清單介面，迫使 agent 以任務性質評估工具適用性。Harness-principles 定義這兩種 Harness 形式的合法性差異；applicability-principles 說明可查條目列表 Harness 的具體危害是讓不合法的路由標準看起來有 Harness 背書。

[applicability-principles × intent-principles] 工具路由評估退化為清單執行時，路由層的意圖（以任務性質正確識別適用工具）被清單（逐一確認預設工具列表）取代——這是 intent-principles 的清單取代目標失效在路由層的同構重現。被取代後，路由「完成」的標準變成清單遍歷結束，而非任務性質已正確評估；以任務外觀遍歷清單，與以任務性質遍歷清單，在清單取代目標後看起來完全相同。Intent-principles 提供失效診斷框架；applicability-principles 提供路由層真正的目標是什麼以及它被什麼取代。

[applicability-principles × validation-principles] 驗收工具路由判斷的品質需要雙向測試：正向（以任務性質為標準時，適用工具確實被識別出來）和反向（以任務外觀等表面特徵為標準時，無法通過適用性標準）必須同時通過。只驗收正向，允許以表面特徵恰好給出正確答案的路由判斷無聲通過——判斷建立在不合法依據上，但輸出恰好正確，驗收看不到問題。反向方向的具體測試是「同一個路由決定，能否用表面特徵推論單獨達到？」——這是讓路由標準不合法性顯現的唯一形態。Validation-principles 確立雙向形式要求；applicability-principles 識別反向方向在路由驗收中的具體測試內容。

[applicability-principles × grounding-principles] 以任務外觀等表面特徵代替任務性質做出的路由判斷，在驗收步驟中形成閉合迴路：當驗收問「你的適用性判斷正確嗎？」，回答這個問題需要評估「任務性質是否被正確識別」——但同一個以表面特徵為依據的路由框架回答這個問題，用相同的表面特徵推論得到「判斷正確」，不產生矛盾信號，失效不可見於執行內部。Applicability-principles 識別判斷的偏差來源（以表面特徵代替任務性質）；grounding-principles 識別驗收步驟在結構上無法捕捉此偏差的原因（用被核查的判斷框架回答判斷品質問題）。兩者缺任一，失效鏈只能看到一半。

[applicability-principles × completeness-principles] 「已正確評估所有工具的適用性」這個完整性宣告，在評估標準是任務外觀等表面特徵時，連宣告依賴型完整也不成立——宣告集合（評估標準集）本身已是不合法的代理指標，遍歷一個不合法的標準集無法保證覆蓋任務性質所定義的適用範圍。Completeness-principles 提供完整性強度分類框架；applicability-principles 識別當評估標準本身不合法時，宣告強度的正確表述是「在不合法標準集內完整，不保證覆蓋任務性質所定義的適用域」。兩者缺任一，完整性宣告的有效強度在評估標準不合法的情況下無法被準確表達。

[applicability-principles × sparse-principles] Skill edges 中編碼了以任務外觀等表面特徵代替任務性質的路由約束（如「若輸出為說明性文字，不路由到思考型工具」）在 sparse 框架下是不合法約束：移除後開放的是以任務性質合法路由的探索空間（有效探索），代價是真實的（阻斷合法路由），收益為零（以任務外觀為標準不構成對路由品質的結構性保證）。Sparse-principles 提供約束合法性評估框架；applicability-principles 識別表面特徵路由標準是最常以 skill edge 約束形式固化的不合法指標，也是 sparse 框架在路由域中需要識別的最常見隱蔽違規形態。

[grounding-principles × completeness-principles] 用同一判斷框架核查「此判斷是否正確」的驗收步驟，在完整性強度上有結構性上限：最高只能宣告「此步驟已執行」（宣告依賴型），無法宣告「核查結果可信因此判斷正確」（結構保證型）——後者要求參照點獨立於被核查的判斷框架，而此類自我參照的驗收步驟在結構上不滿足這個前提。Completeness-principles 提供三種完整性強度的分類框架；grounding-principles 識別此類驗收步驟所在的強度上限，並確立這個上限是結構性的，不因執行更徹底而提升。缺任一，設計者可以在 validate 欄位填入自我參照的判斷品質核查，並誠實地宣告結構保證型完整性，卻沒有工具識別這是一個超出結構能力的宣告。

[grounding-principles × averaging-principles] 在枚舉型操作中，「我是否已枚舉所有子空間？」這個完整性核查，是用同一套枚舉判斷核查枚舉是否完整的自我參照驗收：若枚舉系統性地遺漏某個維度，同一遺漏框架回答「沒有更多了」，不產生矛盾信號。Averaging-principles 要求補入外部可驗證的閉合機制；grounding-principles 提供這個要求的結構性原因——外部閉合機制將自我參照的完整性核查轉化為參照點獨立的核查，使枚舉終止條件具有結構可靠性，而非依賴 agent 的主觀感知邊界。缺 grounding，averaging 的閉合機制要求看起來是謹慎措施；有了 grounding，它是結構性必要的可靠性轉化路徑。

[grounding-principles × oracle-principles] 當某個判斷品質的核查步驟無法被轉化為參照點獨立的可觀察標準時，它必須升格為需要外部確認的問題——不是因為判斷內容不確定，而是因為用同一判斷框架核查自身品質在結構上不可靠：框架出現系統性偏差時，核查不產生矛盾信號。Oracle-principles 提供升格的操作形式（agent 先形成候選命題，user 確認候選命題是否成立）；grounding-principles 識別升格觸發條件（判斷品質的自我參照核查且無外部可觀察的轉化路徑）。缺少觸發條件，oracle 有升格機制但不識別這類核查是必須升格的具體情況；缺少操作形式，grounding 知道何時需要升格但沒有合法的互動機制。

[grounding-principles × framing-principles] 子空間識別的充分性驗證——「我已識別正確的子空間嗎？」——是用同一 framing 判斷核查自身正確性的自我參照驗收：系統性偏差的 framing 以相同偏差回答充分性問題，不產生矛盾信號。Framing-principles 確立充分性要求，並宣告執行前必須確認信號充分；grounding-principles 揭示充分性驗證本身有結構性可靠性問題——解法路徑是將充分性標準外化為可觀察指標（使核查參照點獨立於 framing 判斷），或在任務性質真正模糊時升格為外部確認。缺 grounding，framing 充分性測試的可靠性看起來取決於執行謹慎程度，而非核查結構。

[grounding-principles × validation-principles] 雙向驗收（validation-principles 的形式要求）對用同一判斷框架核查自身品質的驗收步驟而言是必要條件但不充分條件：即使正向和反向都測試了，若兩個方向均由同一偏差框架回答，雙向迴路在系統性偏差狀態下閉合，不產生矛盾信號。對此類自我參照的驗收步驟，雙向測試本身必須以外化的可觀察標準為基礎，才讓雙向形式有實質意義；有形式沒有參照點獨立性的雙向驗收，和單向一樣無法偵測框架偏差。Validation-principles 確立方向覆蓋要求；grounding-principles 確立方向覆蓋的可靠性前提是參照點獨立性，而非形式本身。

[grounding-principles × ratchet-principles] Ratchet 的「明確優於」比對分解為兩種性質不同的子判斷：「新輸出是否滿足已宣告的比對維度清單？」這是可觀察標準的核查，參照點獨立於品質判斷；「這些結構改善是否實質代表更好？」這是用品質判斷核查品質的自我參照問題，在未外化前不可靠。Ratchet-principles 要求外化比對維度；grounding-principles 說明這個要求的結構性原因——維度外化是將自我參照的品質判斷轉化為可觀察標準核查的路徑，讓「更好？」的問題具有參照點獨立性。缺 grounding，ratchet 的外化要求看起來是程序謹慎；有了 grounding，它是結構性必要的可靠性轉化。

[grounding-principles × intent-principles] 完整性終止條件的充分性驗證——「完成清單後目標仍可以答否嗎？」——是用目標追蹤框架核查自身是否正確追蹤目標的自我參照驗收：若清單取代目標已發生，同一替換回答充分性問題，「此終止條件充分嗎？」由已替換了目標的框架回答「充分」，不產生矛盾信號。Intent-principles 要求設計能讓執行 loop 真正以目標達成為出口的終止條件；grounding-principles 揭示終止條件的充分性驗證本身是自我參照問題，其可靠性需要將「目標達成」外化為與清單完成獨立的可觀察標記，而非依賴目標追蹤框架的自我確認。

[grounding-principles × layer-integrity-principles] 「結構性結論中沒有評估性污染」的驗證是用結構/評估分類框架核查自身分類是否正確的自我參照驗收：將評估假設嵌入結構性外殼的輸出，以同一分類框架回答「是否已層次分離」得到「已分離」，不產生矛盾信號。Layer-integrity-principles 定義污染的形態和分層要求；grounding-principles 解釋污染缺失的驗證需要將可觀察的污染標記外化（例如：若「結構性結論」隨情境不同而改變方向，是評估假設已滲入結構層的可觀察標記），使核查參照點獨立於分類框架本身。缺 grounding，層次分離的驗證看起來是執行深度問題；有了 grounding，它被識別為需要外化可觀察標記的結構性核查問題。

[grounding-principles × execution-principles] 執行時將模糊分類為「agent 自行解決」或「需要浮現給 user」，在事後驗證「此分類是否正確？」時，是用同一分類框架核查自身分類品質的自我參照驗收：系統性將需要 user 確認的問題誤判為 agent 可自行解決的問題，以相同誤判框架回答「分類正確嗎？」得到「正確」，不產生矛盾信號。解法路徑：將分類標準外化為可觀察清單（哪些可觀察特徵表明這是 agent 可解決的模糊，哪些表明需要浮現？），使分類核查的參照點獨立於分類判斷。Execution-principles 定義分類行為；grounding-principles 識別分類的事後驗證有自我參照的結構性可靠性問題。

[grounding-principles × solidify-principles] 「此案例的輸出深度是否超過未配備 Fixed Example 的 agent 的輸出基線？」是用同一深度估計核查自身深度是否充分的自我參照驗收：系統性低估深度充分性標準的 agent，允許淺層案例通過固化門檻而不產生矛盾信號。解法路徑：在固化評估前將深度標準外化為可觀察的認知操作清單（此案例是否展示了未配備 Fixed Example 的 agent 結構性無法產出的具體操作？），使深度核查的參照點獨立於評估者的深度直覺。Solidify-principles 要求深度超越 averaging 基線；grounding-principles 揭示此要求的驗證是自我參照問題，需要外化標準才可靠。

[grounding-principles × architecture-principles] Skill 的核查設計可以通過 architecture-principles 的結構掃描（欄位存在、格式正確、commits 以結構類型分組宣告）同時包含全部「用被核查的判斷框架核查判斷品質」的自我參照核查步驟而無外部錨點——architecture 合規在形式上，核查設計在結構可靠性上失效。Architecture-principles 保證 skill 欄位的形式；grounding-principles 定義一個與形式合規正交的可靠性維度：核查步驟的參照點是否獨立於被核查的判斷過程。Skill 設計的完整架構審查需要兩個獨立維度，缺任一只能看見問題的一半。

[grounding-principles × harness-principles] Harness 透鏡品質的驗證——「讀完後 agent 的判斷空間改變了嗎？而非步驟數減少了？」——是用 agent 的判斷能力評估 agent 判斷能力是否改變的自我參照驗收：具備有限判斷能力的 agent 在評估 Harness 是否提升了自己的判斷能力時，不可靠地得到肯定答案。這是 compile-wop 要求 user 確認每個命題候選的結構性原因——不只是 oracle 域的程序謹慎，更是自我參照核查不可靠性的直接後果。Harness-principles 建立 user 確認的程序必要性；grounding-principles 說明此確認是結構性必要（自我參照核查不可靠），不得因執行謹慎而省略。

[grounding-principles × perspective-principles] 「回答此驗收問題是否依賴同一套判斷框架？」這個分類本身是視角依賴的：「同一套框架」的邊界怎麼劃，取決於評估者對框架範圍的隱性假設——這個假設必須被顯式持有。隱性的框架邊界假設可以讓用同一判斷框架核查自身品質的驗收步驟看起來像參照點獨立的可觀察核查：評估者不意識到自己仍在使用同一框架，因為框架邊界從未宣告。Perspective-principles 要求視角假設顯式到足以讓缺口有機會被辨識；grounding-principles 提供一個視角假設的隱匿特別重要的具體域：若判斷框架邊界的視角假設不顯式，驗收步驟的可靠性分類本身就建立在未宣告的假設上。

[abstraction-principles × sparse-principles] 例外條款的增殖是抽象失效的症狀，sparse-principles 的框架可以直接識別每一條例外追加為代價真實、收益為零的不合法操作：代價是永久封閉了通往更一般性抽象的探索路徑（agent 把例外當成合法出口，不再尋找能同時覆蓋兩個案例的更大抽象），收益是零（例外條款本身不提供任何結構性保證，只是把失效的抽象打了一個補丁）。Abstraction-principles 定義正確回應（尋找更一般性抽象）；sparse-principles 解釋例外條款在探索空間結構上的失效形態。兩者缺任一，例外條款的合法性問題只能以直覺判斷，而無法在代價/收益結構下評估。

[abstraction-principles × validation-principles] 引入更一般性抽象需要雙向驗收才能確認其合法性：正向確認（新抽象是否覆蓋了所有原有案例？）防止以新案例為由放棄舊的結構保護；反向確認（新抽象是否比「例外 + 原抽象」更簡潔，且不遺漏任何原有保護？）防止以更複雜的結構替代更簡單的結構卻宣稱這是一次合法的抽象提升。Abstraction-principles 要求雙向驗收作為更一般性抽象的必要條件；validation-principles 解釋為何雙向形式是結構性必要的，而非程序謹慎。缺任一，單向驗收看起來已完成對照，但正反各自的失效方向只有兩者同時成立才可見。

[abstraction-principles × ratchet-principles] 引入更一般性抽象是一個持久化覆蓋操作（用新抽象取代舊抽象），ratchet-principles 的比對閘門完全適用：新抽象必須明確優於「原抽象 + 例外條款」的組合，且比對標準必須在覆蓋前宣告。一個「感覺更好」或「結構上更漂亮」的抽象，在沒有顯式比對維度的情況下通過替換，是 ratchet 框架下的不合法覆蓋，即使它通過了 abstraction-principles 的雙向驗收測試。Abstraction-principles 定義何時應引入新抽象；ratchet-principles 定義引入後覆蓋操作的合法性門檻。兩個閘必須獨立通過，缺任一讓另一個無法保護的失效靜默發生。

[abstraction-principles × intent-principles] 更一般性抽象尋找義務的終止條件不能以「找到了一個涵蓋新案例的新抽象」閉合——必須同時確認新抽象覆蓋了所有原有案例，且原有的結構保護沒有在新抽象中流失。這是 intent-principles 的意圖存活要求在抽象更新域的同構實例：清單（「我已找到一個更大的抽象」）不能取代目標（「原有保護是否仍然成立？」）。缺少 intent-principles 的框架，abstraction-principles 的終止條件可以在新抽象放棄舊有結構保護的情況下被宣告閉合，而不被察覺。

[abstraction-principles × architecture-principles] 例外條款的系統性積累是 WOP 架構層的可觀察診斷信號：skill edges 中逐步增加的例外條款，比任何顯式失效更早地表明此 skill 的核心抽象在某個維度上已無法完整覆蓋新案例。Architecture-principles 定義三層失效模式各自可獨立診斷；abstraction-principles 提供的診斷工具（例外條款積累 = 抽象失效症狀）是 Layer 2 失效的最早可觀察指標，在 skill 輸出品質明顯退化之前就已可偵測。兩者同時成立才能看到：及時識別例外條款積累可以在架構退化擴散到 Layer 1/3 之前啟動修復，而非等到失效已在多層顯現才診斷。

[ordering-principles × intent-principles] 方法型步驟順序（ordering-principles 定義的違反）是清單取代目標（intent-principles 的失效）在 skill 設計層的具體形態：步驟序列的存在理由變成了「先做 A 再做 B」這個流程慣例，而不是「B 所需的信息在 A 之前不可用」這個信息依賴；步驟遍歷完成變成了任務完成的替代判斷。兩個失效的根本結構相同：顯式枚舉（方法型步驟清單）取代了定向結構（信息依賴型約束），agent 的封閉世界假設讓「清單遍歷完成」變成「任務完成」的等同表達。Intent-principles 提供失效診斷框架；ordering-principles 提供 skill 設計層的可觀察診斷標準（步驟順序是否有信息依賴依據？）。

[ordering-principles × sparse-principles] 方法型步驟順序在 sparse-principles 框架下是可直接識別的不合法約束：移除方法型步驟約束後開放的探索空間，正是有效探索空間（agent 可以根據信息可用性自行決定執行路徑），而非無效探索。代價（步驟固定順序封閉了 agent 的合法路徑選擇）是真實的，收益為零——若存在信息依賴，ordering-principles 說此順序是自然成立的，不需要被規定；若不存在信息依賴，固定順序封閉的是真實的有效路徑。Ordering-principles 提供識別方法型順序的域特定標準；sparse-principles 提供評估其合法性的通用代價/收益框架。兩者同時成立：每一條方法型順序約束都可以通過 sparse 測試被識別為不合法。

[ordering-principles × architecture-principles] 信息依賴型步驟順序（ordering-principles 定義的合法順序）在 architecture-principles 的三層框架下屬於 Layer 1 可推導的內容：若 B 的執行確實需要 A 的輸出，這個順序不需要在 skill edges 中規定——agent 在面對任務時可以從信息可用性自然推導。將可推導的信息依賴順序編碼為 skill 的顯式約束，是在 Layer 2（skill）中記錄 Layer 1（principles 推導）可以覆蓋的內容，這是 architecture-principles 定義的層次混淆。Ordering-principles 說信息依賴型順序合法；architecture-principles 說合法但可推導的內容不需要在 skill 中顯式編碼——兩者同時成立才能看到哪些步驟順序記錄是必要的，哪些是冗餘的。

[ordering-principles × phase-splitting-principles] Phase 邊界的合法性判斷（phase-splitting-principles）與 phase 執行順序的合法性判斷（ordering-principles）共享同一個信息依賴測試：「後續 phase 是否需要前置 phase 的自包含移交產物？」是 phase 邊界合法性的定義（phase-splitting），同時也是前置 phase 必須在後置 phase 之前執行的信息依賴理由（ordering）。兩個 principles 在同一個測試點共振：phase 邊界的合法性充分條件，正好也是 phase 執行順序的信息依賴充分依據——識別合法 phase 邊界即同時識別了合法執行順序，無需獨立聲明。

[ordering-principles × layer-integrity-principles] Layer-integrity-principles 要求結構性操作在評估性操作之前閉合，而這個「結構性優先於評估性」的序列要求，在 ordering-principles 的框架下是信息依賴型（合法）而非方法型（不合法）：評估性操作的輸入需要結構性操作的輸出，因此結構性操作必須先執行，不是因為慣例，而是因為信息依賴。Ordering-principles 提供判斷框架（此順序是信息依賴型還是方法型？）；layer-integrity-principles 的分層要求在這個框架下獲得信息依賴的合法性依據，而不是被識別為一條方法型規格被清除。兩者缺任一，分層順序的合法性無法從結構性原因推導，只能作為外加規則被記住。

[ordering-principles × evaluation-gated-principles] 評估閘（evaluation-gated-principles 的核心要求）在結構上就是信息依賴型順序（ordering-principles 的合法形態）的迭代域實例：迭代 N+1 所需的方向信息（差距診斷的結論）在評估步驟執行前不存在，因此評估必須在推進前發生——這不是方法型順序（「先評估再推進」的慣例），而是信息依賴型順序（「推進的方向需要評估的輸出」）。兩者同時成立才能看到：無評估的盲目推進不只是 evaluation-gated-principles 的違反，也是 ordering-principles 的違反——推進步驟的前提信息不可用，但步驟仍然被強行執行，是方法型執行在迭代域的具體顯現。

[mechanism-derivability-principles × architecture-principles] Architecture-principles 的三層設計規範（只記錄 Layer 2 skill 中不可從 Layer 1 principles 推導的內容）與 mechanism-derivability-principles 的引入閘門（只引入無法從現有機制推導的新節點）共享同一個「只記錄不可推導的」核心邏輯，但分別應用在不同層次：architecture 在 skill 設計層判斷是否需要顯式編碼；mechanism-derivability 在 WOP 架構層判斷是否需要新機制節點。兩者同時成立才能看到：WOP 系統本身的自我應用——判斷一個新機制是否需要引入，正是對現有機制的充分性評估，這個評估本身必須以 architecture-principles 的可推導性判斷為工具。

[mechanism-derivability-principles × sparse-principles] 引入一個可推導的 WOP 機制，在 sparse-principles 框架下是可直接識別的不合法操作：代價真實（新節點製造冗餘，複雜度增加，agent 在執行時必須判斷應使用哪個節點），收益為零（現有機制的組合已能達到相同行為，新機制不增加任何結構覆蓋）。Mechanism-derivability-principles 提供可推導性的具體判斷方法（推導測試）；sparse-principles 提供通用的代價/收益框架確認每個可推導的提議機制均為不合法約束。兩層過濾確保引入決定有結構性依據，而非依賴「感覺有用」的直覺。

[mechanism-derivability-principles × validation-principles] 推導測試（mechanism-derivability-principles）的有效性需要雙向驗收才能閉合：正向確認（現有機制的組合確實無法自然到達新機制的結構性不變量或終止條件）排除了可推導的案例；反向確認（新機制的行為確實不是現有機制的子集或可組合推導）防止形式通過而實質繞過——一個看起來不可推導但實際上是現有機制子集的提議，在沒有反向確認的情況下可以通過正向測試。Mechanism-derivability-principles 定義推導測試的邏輯；validation-principles 定義任何推導測試宣告為有效通過必須同時覆蓋兩個方向。

[evaluation-gated-principles × intent-principles] 無評估的迭代推進（evaluation-gated-principles 定義的盲目重複）是清單取代目標（intent-principles 的失效）在迭代型執行中的同構重現：agent 把「再執行一次」當成可以勾掉的清單項，「完成 N 次迭代」成為執行 loop 的出口條件，取代了「差距是否清零、目標是否達成」的實質驗收。評估閘的缺失讓「我執行了一次」直接等同於「我朝目標前進了一步」，而這個等同在清單取代目標後是不可見的偽命題。Intent-principles 提供失效診斷框架；evaluation-gated-principles 在迭代推進點設置評估閘，是阻斷此類清單取代目標在迭代域發生的具體機制。

[evaluation-gated-principles × ratchet-principles] 評估閘（evaluation-gated-principles）與覆蓋比對閘（ratchet-principles）在結構上共享同一個「推進前必須顯式評估」的門控邏輯，但分別應用在迭代推進和持久化覆蓋兩個域。Ratchet 說在用新版本覆蓋現有版本前，必須顯式確認「新版本明確優於現有版本」；evaluation-gated 說在推進到下一次迭代前，必須顯式確認「當前結果已被評估，差距已被診斷」。兩個閘的結構相同（推進前的顯式評估義務），應用域不同（覆蓋 vs. 迭代）；只有同時讀入才能看到這個跨域的共同模式——設計任何推進閘時，結構性評估義務都應以顯式確認形式存在。

[evaluation-gated-principles × validation-principles] 評估閘的有效性需要雙向驗收才能閉合：正向確認（迭代 N 的結果確實已被評估，差距確實已被診斷，下一次迭代的方向確實由差距引導）；反向確認（若差距未被診斷，推進確實無法發生——評估閘確實是閘，而非提醒）。只通過正向確認的評估閘允許以下失效靜默通過：形式上「評估了」但評估內容未觸及差距，形式上「診斷了」但方向未由診斷引導——這些只有反向測試才能識別。Evaluation-gated-principles 定義閘的結構；validation-principles 定義閘有效性的確認必須覆蓋兩個方向。

[evaluation-gated-principles × sparse-principles] 評估步驟（evaluation-gated-principles 的核心要求）在 sparse-principles 框架下是信息依賴型存在（合法），而非方法型（不合法）：下一次迭代的方向由當前差距診斷提供，差距診斷在評估步驟執行前不存在，因此評估步驟具有強的信息依賴合法性。移除評估步驟後開放的探索空間，正是「在未知差距方向盲目重複」的無效探索——sparse 的移除測試直接確認評估步驟是封閉無效探索的邊界定義，不是封閉有效探索的路徑規格。Evaluation-gated-principles 定義評估步驟的必要性；sparse-principles 提供通用框架確認其為合法約束。

[evaluation-gated-principles × completeness-principles] 迭代型終止條件有兩種不同的完整性強度：「已執行 N 次迭代」（計數型）是枚舉依賴型完整性——agent 在達到計數後宣告完成，但實際差距是否清零不在保證範圍內；「差距已清零、評估已確認目標達成」（評估型）是宣告依賴型完整性——終止的合法性由顯式的差距評估驗收支撐，不依賴迭代次數。Evaluation-gated-principles 要求以評估型而非計數型作為迭代推進的閘門；completeness-principles 提供強度分類框架，使這個要求的完整性保證上限可以被顯式標示。缺 completeness，「N 次後完成」和「差距清零後完成」在形式上看起來相同，但強度截然不同且無法被識別。

[abstraction-principles × mechanism-derivability-principles] 兩個 principles 都要求在引入前先完成推導測試，但推導失敗的後果不同：abstraction-principles 在找不到更一般性抽象時要求停止並標記為待解析邊界案例（不得強行例外化）；mechanism-derivability-principles 在確認可推導時要求使用現有機制而非引入新節點（預設拒絕）。兩個推導義務的方向相反——abstraction 尋找更大的覆蓋，mechanism-derivability 確認無需更多節點——但都以「從現有結構可否推導」作為判斷樞紐。兩者同時成立才能看到：WOP 系統的抽象合法性與架構演化合法性都圍繞著這個問題建立，只是推導失敗的保護方向不同。

[mechanism-derivability-principles × evaluation-gated-principles] 兩個 principles 共享「診斷後才推進」的門控結構，但應用在不同的決策點：evaluation-gated 要求在每次迭代推進前完成當前結果的差距診斷；mechanism-derivability 要求在每次 WOP 機制引入前完成可推導性的結構診斷。兩個閘的設計意圖相同——防止在缺乏診斷依據的情況下推進——但一個保護執行序列的合法性（每一輪的方向由診斷引導），一個保護架構演化的合法性（每一個新節點的引入由不可推導性支撐）。兩者同時讀入才能看到：「診斷後才推進」是一個跨域的設計原則，在執行和架構兩個不同層次各自有對應的閘門形態。

[evaluation-gated-principles × grounding-principles] 評估閘的信任性依賴工具追溯性：使用不可追溯工具的評估閘，其評估輸出是 Type B 核查步驟（用評估工具核查評估可信度的閉合迴路），不得直接作為推進決定的依據，必須升格為需要 user 確認的問題。Evaluation-gated 宣告評估必須發生；grounding 宣告不可追溯的評估輸出不得直接作為結論——兩者同時成立才能識別「評估閘形式合規但實質失效」的模式：形式上評估發生了，但評估結論來自黑盒工具，信任性未被驗收，推進依據在結構上不可靠。

[commit-principles × invariance-principles] Commits 宣告的合法性（commit-principles 的形式要求：描述輸出屬性而非執行路徑）與宣告對象的真正不變量性（invariance-principles 的實質要求：屬性對所有有效執行路徑成立）是兩個獨立的測試，可以各自單獨失敗。一個 commit 可以形式合規（確實描述輸出屬性而非執行步驟），卻指向一個路徑依賴的假不變量——在不同有效執行路徑下，該屬性的具體呈現不同，commit 的驗收結果因此取決於執行路徑，而非輸出本身的結構性特徵。缺 commit-principles，宣告可能是方法型偽裝；缺 invariance-principles，形式合規的宣告仍可能指向路徑依賴屬性，兩者各自只保護一半。

[commit-principles × architecture-principles] Architecture-principles 定義 skill 的 commits 欄位是輸出不變量的結構性承諾位置；commit-principles 定義進入該欄位的宣告必須通過輸出屬性測試（可觀察性：僅憑觀察輸出本身即可驗收，無需了解執行過程）。兩個 principles 各自只保護一半：architecture 確保欄位存在且以正向宣告形式填寫，但無法偵測宣告內容是否為執行路徑的偽裝；commit-principles 定義合法性測試，但需要 architecture 確立 commits 欄位的結構性承諾角色。兩者缺一，commits 欄位可能被形式正確但實質為方法型的宣告填滿而不被察覺。

[invariance-principles × architecture-principles] Architecture-principles 定義 commits 欄位的結構性承諾角色；invariance-principles 定義承諾對象的資格（路徑獨立的輸出屬性才是真正的不變量）。這是兩個不同層次的要求——architecture 確保欄位存在，invariance-principles 確保欄位內容有效。一個 skill 可以有完整的 commits 欄位（architecture 合規），其中的宣告也以輸出屬性形式出現（commit-principles 形式合規），但指向的屬性是路徑依賴的（invariance-principles 失效）——commits 欄位成為假不變量宣告的容器，結構存在但內容無效。Architecture-principles 讓結構存在；invariance-principles 確保結構內容有效。

[invariance-principles × sparse-principles] 以路徑依賴屬性作為 commit 目標，在 sparse-principles 框架下是一種隱蔽的不合法約束：移除這個 commit，開放的是透過不同有效執行路徑達到同等輸出品質的探索空間——這是有效探索，不是無效探索。代價（被路徑依賴 commit 封閉的合法路徑多樣性）是真實的；收益為零（路徑依賴屬性作為 commit 不提供結構性輸出保護，只封閉了與目標無關的執行路徑多樣性）。缺任一，設計者以輸出屬性語言設計 commit 的同時封閉了有效探索空間，卻看不到這是不合法約束——sparse 識別代價/收益失衡，invariance 識別屬性的路徑依賴性，兩者同時成立才能揭示連結。

[invariance-principles × validation-principles] 路徑獨立性測試（invariance-principles 的核心：此屬性對所有有效執行路徑都成立嗎？）在結構上是一個雙向驗收（validation-principles）：正向方向確認屬性在測試執行路徑下確實成立；反向方向確認屬性在不同的有效執行路徑下仍然成立。只完成正向方向所得到的是「在測試路徑下成立」，而非「路徑獨立」——反向方向是將「路徑成功」提升為「路徑獨立」的結構性閘門。只有兩個方向都通過，才能宣告不變量身份；兩者缺一，不變量識別流程在形式上完成但只是單向驗收。

[invariance-principles × framing-principles] Invariance-principles 定義的「所有有效執行路徑」是相對於 framing 的——framing 決定了什麼算是「有效執行路徑的範疇」。不同的 framing 定義不同的有效路徑集合；一個屬性在一個 framing 下是路徑獨立的，在另一個 framing 下可能是路徑依賴的。以錯誤 framing 識別的不變量，在正確 framing 下可能是假不變量。缺 framing-principles，invariant 識別不問「我是否以正確 framing 定義了有效路徑範疇？」；缺 invariance-principles，framing-principles 不揭示 framing 錯誤在 commit 設計層的具體後果——以錯誤路徑範疇識別的屬性成為假不變量。

[invariance-principles × intent-principles] 真正的不變量是連結 commit 滿足與意圖達成的結構性橋樑：一個路徑獨立的輸出屬性，若其缺失意味著意圖未達成，就是一個有效的 commit 目標。路徑依賴屬性作為 commit 目標會讓 commit 滿足與意圖達成脫鉤：agent 可以在意圖達成的情況下（透過不包含該屬性的有效路徑）「不通過」commit，也可以在 commit 通過的情況下意圖實際未達成（屬性存在但與意圖無關）。兩者缺一，commit 與意圖的連結在路徑依賴條件下結構性斷裂而不被察覺。

[invariance-principles × completeness-principles] Invariance-principles 的路徑獨立性宣告（「此屬性對所有有效執行路徑都成立」）隱含了一個關於「所有有效執行路徑」的完整性主張，這個主張的強度必須顯式標示（completeness-principles）：基於數學結構窮舉的路徑識別是結構保證型；基於設計者命名的路徑清單是宣告依賴型；基於已知路徑的主觀判斷是枚舉依賴型。未標示強度的不變量宣告讓使用者默認採用最強假設（結構保證型），而實際上可能只是枚舉依賴型識別——後續 commit 設計依賴此識別，誤差被放大。

[invariance-principles × abstraction-principles] 當一個新的有效執行路徑出現，它不滿足現有 commit 所承諾的屬性，這是路徑依賴的可觀察信號（invariance-principles）——這個信號在 abstraction-principles 框架下是抽象失效的症狀：正確回應是尋找更一般性的路徑獨立屬性（更大的抽象），而非為新路徑追加例外條款。追加「此 commit 在路徑 X 下不適用」等同於把路徑依賴寫成例外，讓假不變量以帶注釋的形式繼續存在。兩者同時成立才能看到：路徑依賴的發現是要求抽象提升的具體觸發條件；缺 invariance-principles，abstraction 無法識別「新路徑導致 commit 失效」與「抽象需要提升」是同一件事；缺 abstraction-principles，invariance 的路徑依賴發現沒有指向的回應義務。

[invariance-principles × grounding-principles] 識別一個屬性是否路徑獨立，通常以設計者能想到的執行路徑進行測試。但「設計者能想到的路徑」往往是產生該屬性的路徑——同一個框架同時生成了屬性候選和測試路徑，使路徑獨立性測試成為自我參照的核查：系統性遺漏的路徑（那些不產生此屬性的有效路徑）在測試中不出現，路徑依賴屬性被確認為不變量。解法路徑是外化可觀察錨點——從不同框架或使用情境生成測試路徑，使測試參照點獨立於屬性識別的生成框架。缺 grounding，invariant 識別的可靠性問題看起來是測試數量問題；加入 grounding，它被識別為測試路徑生成與屬性候選生成的框架耦合問題。

[commit-principles × framing-principles] 方法型 commits（commit-principles 的違反）在 framing-principles 的框架下是一種框架錯誤：它把 agent 的執行任務框定為「遵循特定方法」，而非「達成特定輸出品質」。agent 在方法合規子空間而非輸出目標子空間中執行，framing 指向了一個錯誤的子空間——不是因為 agent 無法識別正確子空間，而是因為 commits 本身提供了方法而非目標作為框定依據。確保 commits 描述輸出屬性（commit-principles）是讓執行 framing 指向輸出目標子空間的結構性機制；缺 framing-principles，方法型 commit 被視為格式問題；缺 commit-principles，framing 不知道 commits 本身是 framing 信號的來源之一。

[commit-principles × evaluation-gated-principles] 評估閘（evaluation-gated-principles）以「當前 commits 是否通過」作為是否推進迭代的判斷依據。若 commits 描述執行路徑而非輸出屬性（commit-principles 違反），評估閘測量的是「方法是否被遵循」而非「輸出品質是否改善」——閘門形式存在，但推進條件是路徑合規性，不是品質收斂。盲目重複（evaluation-gated-principles 的核心失效）以隱蔽形式發生：每一輪都通過了評估閘，每一輪都推進了，但輸出從未朝目標品質改善。兩者缺一，方法型 commits 讓評估閘退化為合規核查而不被察覺。

[invariance-principles × evaluation-gated-principles] 評估閘（evaluation-gated-principles）若以路徑依賴屬性 commit 作為推進標準，測量的是「當前執行路徑下屬性是否出現」，而非「輸出品質是否朝意圖收斂」。agent 選擇合規路徑（產出該屬性的路徑），每輪都通過閘門，但輸出品質可能毫無進展——閘門測量的是路徑選擇合規性，不是輸出質量。盲目重複（evaluation-gated violation）以「每輪都有評估」的形式隱蔽發生。缺 invariance-principles，evaluation-gated 無法識別 commit 目標的路徑依賴性讓閘門功能失效；缺 evaluation-gated-principles，invariance 不揭示路徑依賴屬性在迭代型執行中的具體代價形態。

[commit-principles × completeness-principles] 宣告輸出「完整覆蓋所有子空間」的 commit，在 commit-principles 框架下看起來是合法的輸出屬性宣告——格式符合可觀察性測試（能從輸出本身驗收）；但若未標示完整性強度，它在 completeness-principles 框架下隱含了最強假設（結構保證型）而未宣告。兩個框架各自只看到自己的問題：commit-principles 確認格式合法，completeness-principles 確認強度誠實，兩者缺一，「完整」宣告通過格式審查的同時植入了未宣告的強度假設，且不產生可見的失效信號。

[commit-principles × validation-principles] Commits 的可觀察性要求（只憑觀察輸出本身即可驗收此屬性是否成立）與雙向驗收要求（正向確認輸出具備此屬性，反向確認宣告措辭未意外排除合法輸出變體）在同一個驗收節點上各自防禦不同的失效。一個 commit 可以通過可觀察性測試（格式合法），但只完成正向驗收——「輸出確實具備此屬性」——而沒有完成反向驗收——「此 commit 的措辭是否意外排除了某些仍合法的輸出路徑？」措辭過窄的 commit 讓本可合法通過的執行路徑被宣告不合格，而正向驗收無法偵測這個方向的失效。

[framing-principles × ordering-principles] Framing 的前置義務（執行前必須完成子空間識別）在 ordering-principles 的框架下是信息依賴型順序（合法），而非方法型順序（不合法）——執行步驟的目標子空間在 framing 完成前不可知，執行步驟的前提信息缺失，因此 framing 必須先完成，不是因為流程慣例，而是因為信息可用性蘊含。缺少這個交叉，agent 可能把「先 framing 後執行」的前置義務識別為可疑的方法型約束而放棄，或把它當成方法型規格在 skill 中顯式編碼而後被 ordering-principles 清除——兩種方向的錯誤各自只有同時讀入兩個 principles 才可見。

[oracle-principles × ordering-principles] Oracle 確認請求的時機有信息依賴約束：agent 必須先完成候選命題的形成（邊界壓測、候選假說推導），才能發出合法的 user oracle 確認請求——因為確認請求的有效性取決於 user 有可對照的候選命題作為錨點，而候選命題在形成步驟執行前不存在。Ordering-principles 說步驟順序應由信息依賴蘊含；oracle-principles 說有效確認請求需要候選命題作為錨點。兩者缺一，oracle 確認請求的時機看起來是程序慣例（「先推導再確認」），實際上是信息依賴型強制約束——在候選命題未形成的情況下發出確認請求，user 面對的是一個需要自行完成 framing 的開放問題，oracle 互動形式存在但功能失效。

---

此 Harness 的 edge 覆蓋以主觀判斷「已無新的結構性交叉」作為終止條件（枚舉依賴型完整性）。可能系統性遺漏的 edge 類型：需要三方 principles 才能表達的命題（目前只掃描 pair）；高度不對稱的跨越結構（A 對 B 的單向依賴強於 B 對 A）。
