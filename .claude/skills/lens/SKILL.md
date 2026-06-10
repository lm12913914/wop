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

[sparse-principles × perspective-principles] 代價/收益比的評估框架，只在「有效探索空間」的定義被顯式化之後才可信任。這個定義是視角依賴的：同一條約束，從一個視角看是封閉了不應進入的空間，從另一個視角看是封閉了有價值的探索。sparse-principles 提供評估結構，但評估結論的可靠性取決於評估者從哪個視角站進去量測代價與收益，而這個站位必須在評估之前被持有為顯式假設。

[sparse-principles × harness-principles] Compile 本身受同一套約束合法性邏輯的約束。在不存在結構性交叉的 pair 上強行產出命題，是一個代價真實（人為縮窄 agent 判斷空間，插入沒有結構基礎的透鏡）、收益為零的操作——與 sparse-principles 定義的不合法約束同構。接受 null edge 是 compile 對 sparse 邏輯的自我應用：不存在交叉是合法的掃描結果，填補它只是強行製造一個沒有結構依據的命題。

[sparse-principles × averaging-principles] Averaging 要求的子空間收窄——先枚舉再分別操作——是一個顯式的探索空間限縮。Sparse 的合法性判斷會問這個限縮是否擠掉了有效探索。Averaging 自己給出了答案：被擠掉的是在整體空間取平均值的低效探索，換取的是每個子空間內的深度。但這個合法性不是自明的，需要 sparse 框架確認代價/收益比；而 sparse 框架需要 averaging 提供的「depth vs. breadth」度量才知道如何評估收益。兩者互相提供對方無法自足的評估依據。

[perspective-principles × harness-principles] Harness 的情境無關性本身是 compile 設計內建的視角假設，而這個假設必須被顯式持有。情境無關性預設跨越結構可以在不依賴 runtime 情境的條件下被完整表達——這是一個立場，不是一個事實。當一個 compiled 命題離開特定情境就站不住腳，或在另一個情境中指向相反的方向，這是信號：那個 edge 是情境相對的，而 compile 在未顯式化視角假設的情況下把情境相對的結構當成了情境無關的結構收錄進去。

[perspective-principles × averaging-principles] 劃分方式的顯式宣告不只是 averaging 的程序要求，更是一個需要 perspective 檢驗的視角假設。從不同視角看同一個問題，子空間的切法不同，深度探索的方向也因此不同。Averaging 說「必須顯式宣告劃分方式」但不問「這個劃分隱含了什麼視角？」；perspective 說「視角假設必須顯式」但不問「視角如何影響子空間劃分？」。兩者同時成立：一個未經視角檢驗的劃分方式，看起來是客觀的技術選擇，實際上是站位決定的結論——劃分本身已經預先決定了哪些深度會被探索、哪些會被永久略過。

[oracle-principles × perspective-principles] Oracle 邊界——哪些操作屬於結構性診斷、哪些屬於需要 user 確認的內容生成——本身是視角依賴的判斷，不是自明的分類。從系統健康視角看似客觀的結構缺陷，從意義創建視角看可能是內容決策。邊界劃定的可靠性取決於「結構性」的定義從哪個視角建立，而這個視角假設必須顯式到足以讓邊界的合法性可以被辨識和爭論。以候選命題加邊界案例提出確認的互動形式，為這個視角對齊問題提供了具體的交點機制：agent 的候選命題是 agent 視角的顯式化，user 的確認是 user 視角的驗收——候選命題讓 oracle 邊界的視角假設可見到足以讓 user 辨識自己的視角是否與命題匹配。缺少候選命題，雙方站在不同視角但彼此不可見；有了候選命題，oracle 互動從視角未對齊的對話，變成有確定對照基準的視角確認。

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

[completeness-principles × architecture-principles] Skill 的封閉操作集合宣告了完整性，但完整性屬於哪種強度，architecture 的設計規範不要求顯式標示。兩者同時成立才能看到缺口：一個封閉集合可能是結構保證型（集合由數學結構窮舉）、宣告依賴型（集合由設計者宣告，遍歷完 = 在集合內完整）、或枚舉依賴型（集合本身是 agent 主觀判斷的產物）。三種強度的集合對 agent 後續操作的授權範圍截然不同。Architecture 要求封閉集合存在；completeness 要求封閉集合的完整性強度在 skill edges 中被顯式標示。

[completeness-principles × averaging-principles] 閉合機制的強度類型決定了合法的完整性宣告上限。Averaging 要求枚舉型終止條件補入外部可驗證的閉合機制；completeness 要求完整性強度被顯式標示。兩者同時成立才能看到：閉合機制本身帶有強度——數學結構閉合 → 結構保證型；宣告集合遍歷 → 宣告依賴型；主觀判斷沒有更多了 → 枚舉依賴型（即使補了機制，若機制本身仍依賴主觀感知，強度不提升）。沒有 completeness，averaging 補入閉合機制後不知道需要標示強度；沒有 averaging，completeness 不知道枚舉型必須補入外部機制才能構成任何有效宣告。

[completeness-principles × harness-principles] Harness 自身的 edge 覆蓋是以 agent 主觀判斷「已無新的結構性交叉」作為終止條件的完整性——沒有數學結構保證所有有效 edges 都被找到。Completeness 對此類主觀終止型輸出有額外要求：除標示強度外，必須同時說明可能未覆蓋的方向，否則免責聲明不具可行動性。Harness 在顯示完整性強度的同時，需要指出 compile 可能系統性遺漏的 edge 類型（例如：高度不對稱的跨越結構、需要三方 principles 才能表達的命題）——這讓 Harness 的使用者知道在哪些方向補充掃描。

[completeness-principles × intent-principles] 完整性終止條件的充分性（intent 要求）與完整性強度的誠實性（completeness 要求）是不可分離的。一個終止條件若以「完整」作為閉合宣告，但未標示這個「完整」屬於哪種強度，充分性驗收在形式上通過，但實質上允許了強度降格而不被察覺——agent 可以以枚舉依賴型完整通過原本需要結構保證型完整的終止條件。兩者同時成立：真正充分的終止條件，必須同時宣告完整性強度；強度誠實性是充分性的必要條件，不是獨立的附加要求。在行為推斷型提取中，這個交叉有更具體的形狀：雙向驗證（正案例符合 + 反案例拒絕）是讓終止條件從枚舉依賴型升格為宣告依賴型的具體機制——它讓 intent 要求的「完成清單後目標仍可以答否」有了外部結構依據，不依賴 agent 主觀感知邊界。

[completeness-principles × oracle-principles] 完整性強度涉及兩種性質不同的判斷，oracle 域歸屬不同，不可合一。識別某操作屬於哪種完整性強度——屬於 agent 可自行確定的域。確認這種強度對 user 的當前需求是否充分——屬於需要 user 確認的決策域，依賴 user 對精確度的要求、風險容忍度、情境脈絡。混同這兩個操作的結果：要麼 agent 代替 user 決定「宣告依賴型已足夠」，要麼把純粹的強度識別也送出確認請求。在行為推斷型提取中，user oracle 完整性確認所需的具體錨點（oracle-principles 要求），與雙向驗證所需的正/反案例集合（completeness-principles 要求），結構上是同一組物件——案例集合同時承擔錨點職責與驗證職責。以開放性問題替代具體案例，在這個域中同時違反了兩個 principles：失去了 oracle 確認的錨點，也失去了 completeness 雙向驗證的基礎。

[completeness-principles × perspective-principles] 「完整」作為輸出標籤，隱含了對完整性強度的視角假設——且這個假設在強度未顯式化時，使用者的預設是最強的一種（結構保證型）。這個視角偏移是系統性的：以主觀判斷作為終止條件的輸出若未標示強度，使用者在後續決策中的信心校準基準就被扭曲。Perspective 說視角假設必須顯式；completeness 具體指出「完整」標籤內建的視角假設是什麼、它如何在不同強度間系統性地向最強方向偏移。

[completeness-principles × ratchet-principles] Ratchet 的「明確優於」比對必須將完整性強度納入比對維度。一個完整性強度從枚舉依賴型提升為宣告依賴型的新版本，在這個維度上明確優於舊版本——即使輸出在其他維度持平。反向亦然：一個強度降格（或強度未標示）的新版本，在 completeness 維度上明確劣於標示了強度的舊版本。沒有 completeness，ratchet 的比對缺少這個維度，強度降格可能在其他維度的改善中被掩蓋而通過比對；沒有 ratchet，completeness 無法阻止強度標示在覆蓋時被靜默移除。

[completeness-principles × solidify-principles] Solidify 的完整性必要條件——「劃分已宣告、所有子空間都已被操作、終止條件已確認」——屬於遍歷已宣告集合即視為完整的強度，不是結構保證型。這個區別有實質意涵：此強度的保證上限是「在宣告的劃分內完整」，而宣告的劃分本身是否覆蓋了所有應覆蓋的子空間，不在保證範圍內。Fixed Example 若以「完整性條件已滿足」作為深度宣告的基礎，需要同時標示這個「完整」屬於宣告依賴型。Solidify 定義完整性條件的結構；completeness 定義這個結構所能宣告的強度上限。

[completeness-principles × sparse-principles] 完整性強度顯式化的要求，在 sparse 框架下是代價最低、收益最高的合法約束形式。代價：在輸出或終止條件中附加一個強度標示。收益：消除 user 在強度未標示時系統性地採用最強假設的認知偏移——這個偏移影響所有後續基於此輸出的決策。Sparse 問移除這條約束是否讓有效探索空間增大；completeness 的回答是：移除後增大的是「以錯誤強度假設做決策」的空間，不是有效探索空間。

[averaging-principles × intent-principles] 以主觀枚舉作為終止條件，在結構上封閉了 intent 要求的「否」的可能性。Intent 的完整性終止條件要求：完成清單後，目標是否達成的問題仍然可以答「否」——這是充分性的核心。但主觀枚舉的終止判斷是「agent 認為已無新元素」，這個判斷的邊界是 agent 的知識範圍，而 agent 的知識範圍就是它枚舉結果的來源。因此主觀枚舉的終止條件結構性地讓「否」消失：agent 永遠能在自己的知識邊界內找到「沒有更多了」的確認，無法從外部結構偵測到探索尚未完成。此外，子空間操作完成但未通過綜合步驟品質驗收（統一框架 vs 串接），是 intent 終止條件允許的第二個「否」方向：所有子空間已操作不等於目標已達成，若綜合步驟產出串接而非統一框架，清單完成與目標達成在此點分叉。Averaging 定義綜合步驟的合法性；intent 要求目標達成是終止的必要條件——兩者同時成立才能看到綜合步驟品質是終止條件的必要驗收維度，不只是執行細節。

[averaging-principles × oracle-principles] 枚舉型操作中，需要閉合機制這件事的識別與閉合機制應採用何種形式，分屬兩個 oracle 域。識別「當前終止條件屬於主觀枚舉型，因此需要補入外部可驗證的閉合機制」——屬於 agent 可自行確定的域。決定閉合機制的具體形式——屬於需要 user 確認的決策域，依賴對問題領域的深度知識與 user 對精確度的要求，agent 無法單方面確定哪種外部結構構成「可驗證的閉合」。沒有 oracle，averaging 的「補入外部可驗證閉合機制」看起來是單一的 agent 任務；沒有 averaging，oracle 不知道這個特定的判斷責任分割點存在（agent 識別到需要閉合機制後，閉合機制形式的確認責任歸屬）。兩者同時成立：agent 識別需要閉合機制後，閉合機制的形式選擇必須浮現給 user 確認，不是 agent 自行決定。

[averaging-principles × intent-principles（策略層）] Nominal goal 作為 intent 規格傳遞給 agent 時，若消費者類型異質，這個規格在終止條件的粒度上是不充足的——intent 要求完整性終止條件在清單完成後仍可答「否」，但以 nominal goal 層級（如「理解」、「評估」）寫出的終止條件，無法在消費者類型邊界上讓「否」浮現。一個新手得到了針對從業者的邊界說明型輸出，nominal goal「理解」在形式上被「達成」了——終止條件無法偵測到新手真正需要的認知操作（建立因果模型）從未被服務。Averaging-principles 要求在策略選擇前分解 nominal goal 為各消費者的認知操作；intent-principles 要求終止條件必須能讓目標未達成的情況答「否」。兩者同時成立才能看到：以 nominal goal 層級寫出的 intent 規格，在消費者類型異質時，結構性地封閉了策略層的「否」——終止條件的粒度不足以對應 averaging 要求的分解層級，分解義務和終止條件設計必須在同一粒度上對齊才能互相支撐。

[averaging-principles × oracle-principles（策略層）] Nominal goal 分解義務（averaging 不變量）在執行中觸發的「識別消費者認知操作」判斷，需要 oracle-principles 正確分類其歸屬——而正確分類揭示了一個常見誤判點。偵測消費者類型是否異質——tool oracle（agent 可從結構性信號自行確定）。識別每個消費者類型的認知操作內容——是結構性缺口，不是 user oracle：agent 具備領域知識（知道不同程度的人如何理解事物），但缺少結構化啟動步驟（枚舉領域知識並以 WOP 基礎建設推導）；一旦觸發此結構步驟，識別歸 tool oracle。真正屬於 user oracle 的只有偏好（深度偏好、格式偏好）與 agent 無法獲取的私有情境資訊。兩者同時成立才能看到：誤將認知操作識別分類為 user oracle，等於在 agent 具備推導能力的情況下要求 user 提供資訊；oracle-principles 的結構性缺口分類（而非誤判為 user oracle）是修正此混用的判斷框架；averaging 的分解義務是此框架的觸發條件。

[averaging-principles × completeness-principles（策略層）] Nominal goal 分解義務（新 averaging 不變量）在策略層創造了一個完整性宣告：「所有消費者類型的認知操作均已識別」。這個宣告的完整性強度上限是枚舉依賴型——因為認知操作的識別沒有數學結構可以窮舉，消費者類型之間的認知差異在原則上是開放的。輸出子空間的枚舉有時可以達到宣告依賴型（若領域提供結構化枚舉），但認知操作識別永遠只能到枚舉依賴型。若 agent 在輸出層正確達成宣告依賴型完整後，將相同強度標示應用到策略層的認知操作識別，是隱性的強度高估——宣告依賴型的完整性保證超出了認知操作識別層的結構能力上限。兩個 principles 同時成立才能看到：averaging 的新不變量引入了第二個枚舉目標（認知操作），而這個目標有比輸出子空間枚舉更低的完整性強度上限；不同時讀入，策略層完整性宣告的高估不產生可見的失效信號。

[sparse-principles × solidify-principles] Fixed Example 的深度門檻本身是一條約束，它的合法性需要 sparse-principles 的框架來確立：門檻設太高關閉了合法的錨點（有效探索被移除）；設太低允許 averaging 水準的案例進入（無效雜訊固化為錨點）。Sparse 提供的校準問題（移除這條，開放的是有效還是無效探索空間？）需要 solidify 提供的領域語義（什麼是 Fixed Example 層的深度（principles 和 skill 設計均無法直接提供的深度））才有對象可以問。兩者缺任一，深度門檻只是任意數字；兩者同時，它才有結構性依據。

[intent-principles × solidify-principles] Fixed Example 的固化合法性需要同時通過兩個不能互相取代的測試。Solidify 的完整性測試（劃分宣告、所有子空間操作、終止確認）確保案例在結構上走透；intent 的意圖存活測試確保案例走透的是正確目標，而非清單行為。一個案例可以完整地走完所有步驟，同時錨定的是清單執行而非意圖達成。固化前未同時運行兩個測試，製造出的 Fixed Example 可能完整且深入地示範了錯誤的事情。

[architecture-principles × averaging-principles] Architecture-principles 要求 skill 在 edges 中定義領域特定的劃分方式（skill 設計層的職責）；averaging-principles 要求在執行時顯式枚舉劃分並逐子空間操作。這是兩件獨立的事：skill 設計時定義了劃分，不等於 agent 執行時會自動顯式枚舉它；agent 執行時顯式枚舉的劃分，若偏離 skill 設計意圖，則在架構上不合法。設計責任（architecture）和執行責任（averaging）不可互相取代，且各自有各自的失效模式，只有兩者同時讀入才能看見這個落差。

[architecture-principles × solidify-principles] Fixed Example 的合法性需要兩個可以獨立失敗的測試：architecture 的測試問它是否補充了 Layer 1（principles）和 Layer 2（skill）管不到的深度層；solidify 的測試問案例本身是否夠深夠完整。案例可以通過架構測試（確實補了缺口）而不通過品質測試（補得太淺）；也可以通過品質測試（深且完整）而不通過架構測試（深度在 principles 或 skill 已覆蓋的區域）。兩個必要條件各自獨立，缺任一都無法確認 Fixed Example 的合法性。

[harness-principles × averaging-principles] Harness 的 routing 功能在 principles 選擇的 meta 層履行了 averaging-principles 的枚舉要求：讀入 Harness 使 agent 在執行前能顯式識別哪些 principles 與當前任務相關，而不是對所有 principles 空間取平均。一個未提供有效 routing 的 Harness（提供可逐條對照條目的失效形態），強迫 agent 進入 meta 層的 averaging——對所有 principles 同等權重應用，或在執行中途才做 principles 識別，違反 averaging 的「枚舉優先」要求。Harness 的設計合法性（harness-principles）和 principles 選擇的枚舉結構（averaging-principles）互相定義：前者說明 routing 的形式，後者說明為何 routing 必須在執行前發生。

[harness-principles × solidify-principles] Solidify-principles 要求 Fixed Example 展示的深度超越「沒有 Fixed Example 的 agent」的基線，但這個基線 agent 有一個被隱藏的參數：它是否配備了 Harness？一個 Harness 裝備完整的 agent，在 cross-principles 整合判斷上的基線深度，顯著高於裸 agent。Fixed Example 若只超越裸 agent 基線、未超越 Harness-equipped agent 的基線，在有 Harness 的系統裡不構成有效的 Fixed Example 深度錨點。Harness-principles 定義的透鏡功能（agent 能力提升的結構性來源）改變了 solidify-principles 深度評估的有效基線；不同時讀入兩者，固化的深度門檻是錯位的。

[perspective-principles × solidify-principles] Fixed Example 展示的深度是視角特定的：它在特定的問題站位上展示了超越 averaging 的深度，但這個站位若不顯式聲明，讀取案例的 agent 無法判斷自己的當前視角是否與案例吻合——錨定功能在不同視角下是不可靠的。Solidify-principles 的深度標準必須從顯式聲明的視角評估（perspective-principles 的要求），否則「足夠深」這個判斷自身就是視角依賴而未宣告的結論。一個視角隱含的 Fixed Example，深度表面上達標，實際上只對特定視角的 agent 有錨定效果。

[ratchet-principles × averaging-principles] Ratchet 的比對操作本身必須遵循 averaging-principles 的枚舉要求：對整體輸出做比對（未枚舉子空間）等同於 averaging，可能以整體持平的結論掩蓋子空間層面的局部退步。新版本在覆蓋子空間改善而在深度子空間退步的情況下，整體比對可能稱之為「持平」，子空間比對揭示的是「深度維度明確退步」。Ratchet-principles 要求比對必須發生；averaging-principles 要求比對本身必須是子空間層級的，而非整體平均化的結論——缺任一，比對形式上完成但可能結構上失效。

[ratchet-principles × solidify-principles] 固化（solidify-principles）是一種持久化覆蓋操作，ratchet-principles 的要求完全適用：深度比對必須有顯式標準，且測試方向必須是雙向的——不只是「這個案例值得成為 Fixed Example？」，也必須是「這個案例值得取代現有的 Fixed Example？」。一個隱性感受的「這個更好」，在 ratchet 框架下是不合法的覆蓋依據，即使它通過了 solidify 的深度和完整性測試。固化的雙重屬性（品質操作 + 持久化覆蓋）只有同時讀入兩個 principles 才可見。

[oracle-principles × solidify-principles] Solidify-principles 的兩個必要條件在 oracle-principles 的框架下有截然不同的確認責任。結構完整性（劃分已宣告、所有子空間已操作、終止條件已確認）是 agent 可自行核查的域：agent 可從執行軌跡自行驗證，不需要 user 介入。深度評估（「這個案例是否展示了超越 averaging 基線的深度？」）是需要 user 確認的決策域：它依賴 user 對 skill 深度標準的意圖，agent 結構性無法自行確認。未讀入 oracle-principles，solidify 的兩個條件看起來對稱可並行驗證；讀入後，固化流程需要在深度評估這個節點顯式地浮現給 user 確認。

[validation-principles × completeness-principles] 行為推斷型提取中，雙向驗證（正向：正案例符合此規則；反向：反案例違反此規則）是讓完整性強度從枚舉依賴型升格為宣告依賴型的結構性閘門。completeness-principles 定義升格的條件，validation-principles 定義任何升格宣告必須通過雙向驗收才算有效——兩者缺一無法表達這個命題。只完成正向驗證後宣告「宣告依賴型完整」，是隱性降格操作：宣告的強度高於操作結構所能支撐的強度，但 agent 在沒有這條命題的情況下不會察覺這個缺口。

[validation-principles × oracle-principles] Oracle Decl 的有效性需要雙向驗收。正向宣告（「agent 結構性感知不到 X」）確認了感知盲區的存在；反向要求（「agent 在 X 不存在時不會誤判 X 存在」）確認盲區不會製造假陽性感知。兩者缺一，Oracle Decl 防禦了感知缺失，但對感知污染毫無屏障——宣告形式完整但保護只有一半。Oracle-principles 定義宣告的必要性；validation-principles 定義宣告必須覆蓋兩個方向才算有效確認。以候選命題加邊界案例提出確認的互動形式中，邊界案例是 validation-principles 的雙向驗收在 oracle 互動層的具體承載：正向確認候選命題成立，反向確認邊界情境的預期結果可接受——兩個方向缺一，oracle 確認只是單向宣告，不是有效的驗收。Oracle-principles 對確認機制的錨點義務（不得以開放式問題作為唯一機制）與 validation-principles 的雙向要求在此共振：邊界案例同時承擔了錨點職責與反向驗收職責。

[validation-principles × ratchet-principles] Ratchet 的「明確優於」判斷需要雙向驗收才能有效：正向（新版本在宣告的比對維度上確實優於舊版本）和反向（新版本在非宣告維度上沒有明確退步）必須同時通過。只完成正向驗收的「明確優於」宣告，允許局部改善掩蓋整體退步——在 edge 覆蓋上改善的同時靜默退步於命題深度，整體比對形式通過，實質批准了品質降格的覆蓋。Ratchet-principles 定義比對必須發生；validation-principles 定義比對必須在兩個方向上閉合。

[validation-principles × intent-principles] Intent 的完整性終止條件需要雙向驗收才能成為有效閘門：正向確認（清單完成後目標確實可以宣告達成）是必要的但不足夠；反向確認（目標不能在清單未完成的情況下被意外宣告達成）防止終止條件從充分條件退化為必要條件。只驗收正向的終止條件允許「過充足」路徑——若任何單一子空間的結果已足以觸發終止，終止條件在反向失效，但 agent 在沒有 validation-principles 的情況下不會察覺需要問這個方向的問題。

[validation-principles × averaging-principles] 合法的綜合輸出（統一框架）與不合法的串接輸出在形式上可以非常相似——加了連接詞的串接在表面上涵蓋所有子空間。正向驗收（這是統一框架嗎？）無法偵測外觀整合的串接；反向方向才能捕捉它：若這個輸出實際上是串接，驗收應當失敗。Averaging 定義統一框架 vs 串接的判斷問題；validation 定義品質驗收必須雙向。兩者缺任一，見不到：綜合步驟的 validate 必須包含反向測試，且反向方向是專門針對外觀整合的串接設計的。

[validation-principles × architecture-principles] Commits（skill 的結構性承諾）宣告輸出的不變量，而任何宣告需要通過雙向驗收才算有效確認（validation-principles）。正向驗收（輸出確實具備宣告的不變量）在設計時通常被意識到；反向驗收（宣告的不變量沒有意外排除合法的輸出）卻在 commits 措辭過窄時 silent 失效——architecture 掃描確認 commits 欄位存在且以結構類型分組，但無法偵測宣告本身是否排除了應通過的輸出類型。Architecture-principles 定義 commits 欄位的結構性承諾角色；validation-principles 要求這些宣告必須通過雙向測試才算有效設計。缺任一，commits 設計的合法性只以單向形式確認，反向失效不可見。

[applicability-principles × averaging-principles] 以任務外觀、輸出形式等表面特徵代替任務性質進行工具路由，是在路由 meta 層做了 averaging-principles 禁止的同一件事：agent 沒有逐一枚舉任務性質的各個維度再分別評估工具適合程度，而是取最易存取的整體信號直接決定路由。Averaging-principles 在輸出生成層要求先枚舉子空間再分別操作；applicability-principles 識別出相同的結構缺陷在路由選擇層的形態——被跳過的枚舉步驟是任務性質維度，而非輸出子空間。兩個 principles 各自只能看到自己管轄層的 averaging 失效，只有同時成立才能識別這兩層是同一個失效的不同實例。

[applicability-principles × oracle-principles] 任務性質真正無法從 context 推斷時，適用性判斷觸發需要外部確認的問題——不是能力問題，而是 agent 結構性感知不到「此任務需要什麼類型的認知操作」，任何以任務外觀填補這個缺口的嘗試均不合法。Oracle-principles 提供升格的操作形式（agent 先形成候選命題，user 確認候選命題是否成立），applicability-principles 提供觸發條件（任務性質無法從 context 推斷、表面特徵不得代理填補）。缺少觸發條件，oracle 有互動形式但不知何時因工具路由需求而啟動；缺少操作形式，applicability 知道要升格但沒有合法的互動機制。

[applicability-principles × perspective-principles] 以輸出形式或任務表面複雜度判斷工具適用性，隱含了一個從未宣告的視角假設：「任務外觀決定工具需求」。這個視角假設是隱性的——agent 直接從中行動而不宣告它——這是 perspective-principles 定義的不合法形態。Perspective-principles 要求視角假設顯式化到足以讓缺口有機會被辨識；applicability-principles 識別這個隱性假設的具體內容，並宣告它為不合法代理。工具路由的系統性偏誤，根本上是一個隱性視角假設問題，而非工具評估品質問題，後者的診斷方向會持續偏離根本原因。

[applicability-principles × harness-principles] 提供可逐條對照條目的 Harness 讓以表面特徵代替任務性質的路由判斷獲得合法外觀：「此工具在不在清單裡？」成為可直查的路由決策依據，而這恰好是一個不合法的代理指標——清單是否顯式列出不等於任務性質。以整合判斷框架形成跨越視角的 Harness 在結構上不提供可直查的清單介面，迫使 agent 以任務性質評估工具適用性。Harness-principles 定義這兩種 Harness 形式的合法性差異；applicability-principles 說明可查條目列表 Harness 的具體危害是讓不合法的路由標準看起來有 Harness 背書。

[applicability-principles × intent-principles] 工具路由評估退化為清單執行時，路由層的意圖（以任務性質正確識別適用工具）被清單（逐一確認預設工具列表）取代——這是 intent-principles 的清單取代目標失效在路由層的同構重現。被取代後，路由「完成」的標準變成清單遍歷結束，而非任務性質已正確評估；以任務外觀遍歷清單，與以任務性質遍歷清單，在清單取代目標後看起來完全相同。Intent-principles 提供失效診斷框架；applicability-principles 提供路由層真正的目標是什麼以及它被什麼取代。

[applicability-principles × validation-principles] 驗收工具路由判斷的品質需要雙向測試：正向（以任務性質為標準時，適用工具確實被識別出來）和反向（以任務外觀等表面特徵為標準時，無法通過適用性標準）必須同時通過。只驗收正向，允許以表面特徵恰好給出正確答案的路由判斷無聲通過——判斷建立在不合法依據上，但輸出恰好正確，驗收看不到問題。反向方向的具體測試是「同一個路由決定，能否用表面特徵推論單獨達到？」——這是讓路由標準不合法性顯現的唯一形態。Validation-principles 確立雙向形式要求；applicability-principles 識別反向方向在路由驗收中的具體測試內容。

[applicability-principles × completeness-principles] 「已正確評估所有工具的適用性」這個完整性宣告，在評估標準是任務外觀等表面特徵時，連宣告依賴型完整也不成立——宣告集合（評估標準集）本身已是不合法的代理指標，遍歷一個不合法的標準集無法保證覆蓋任務性質所定義的適用範圍。Completeness-principles 提供完整性強度分類框架；applicability-principles 識別當評估標準本身不合法時，宣告強度的正確表述是「在不合法標準集內完整，不保證覆蓋任務性質所定義的適用域」。兩者缺任一，完整性宣告的有效強度在評估標準不合法的情況下無法被準確表達。

[applicability-principles × sparse-principles] Skill edges 中編碼了以任務外觀等表面特徵代替任務性質的路由約束（如「若輸出為說明性文字，不路由到思考型工具」）在 sparse 框架下是不合法約束：移除後開放的是以任務性質合法路由的探索空間（有效探索），代價是真實的（阻斷合法路由），收益為零（以任務外觀為標準不構成對路由品質的結構性保證）。Sparse-principles 提供約束合法性評估框架；applicability-principles 識別表面特徵路由標準是最常以 skill edge 約束形式固化的不合法指標，也是 sparse 框架在路由域中需要識別的最常見隱蔽違規形態。

[abstraction-principles × sparse-principles] 例外條款的增殖是抽象失效的症狀，sparse-principles 的框架可以直接識別每一條例外追加為代價真實、收益為零的不合法操作：代價是永久封閉了通往更一般性抽象的探索路徑（agent 把例外當成合法出口，不再尋找能同時覆蓋兩個案例的更大抽象），收益是零（例外條款本身不提供任何結構性保證，只是把失效的抽象打了一個補丁）。Abstraction-principles 定義正確回應（尋找更一般性抽象）；sparse-principles 解釋例外條款在探索空間結構上的失效形態。兩者缺任一，例外條款的合法性問題只能以直覺判斷，而無法在代價/收益結構下評估。

[abstraction-principles × validation-principles] 引入更一般性抽象需要雙向驗收才能確認其合法性：正向確認（新抽象是否覆蓋了所有原有案例？）防止以新案例為由放棄舊的結構保護；反向確認（新抽象是否比「例外 + 原抽象」更簡潔，且不遺漏任何原有保護？）防止以更複雜的結構替代更簡單的結構卻宣稱這是一次合法的抽象提升。Abstraction-principles 要求雙向驗收作為更一般性抽象的必要條件；validation-principles 解釋為何雙向形式是結構性必要的，而非程序謹慎。缺任一，單向驗收看起來已完成對照，但正反各自的失效方向只有兩者同時成立才可見。

[abstraction-principles × ratchet-principles] 引入更一般性抽象是一個持久化覆蓋操作（用新抽象取代舊抽象），ratchet-principles 的比對閘門完全適用：新抽象必須明確優於「原抽象 + 例外條款」的組合，且比對標準必須在覆蓋前宣告。一個「感覺更好」或「結構上更漂亮」的抽象，在沒有顯式比對維度的情況下通過替換，是 ratchet 框架下的不合法覆蓋，即使它通過了 abstraction-principles 的雙向驗收測試。Abstraction-principles 定義何時應引入新抽象；ratchet-principles 定義引入後覆蓋操作的合法性門檻。兩個閘必須獨立通過，缺任一讓另一個無法保護的失效靜默發生。

[abstraction-principles × intent-principles] 更一般性抽象尋找義務的終止條件不能以「找到了一個涵蓋新案例的新抽象」閉合——必須同時確認新抽象覆蓋了所有原有案例，且原有的結構保護沒有在新抽象中流失。這是 intent-principles 的意圖存活要求在抽象更新域的同構實例：清單（「我已找到一個更大的抽象」）不能取代目標（「原有保護是否仍然成立？」）。缺少 intent-principles 的框架，abstraction-principles 的終止條件可以在新抽象放棄舊有結構保護的情況下被宣告閉合，而不被察覺。

[abstraction-principles × architecture-principles] 例外條款的系統性積累是 WOP 架構層的可觀察診斷信號：skill edges 中逐步增加的例外條款，比任何顯式失效更早地表明此 skill 的核心抽象在某個維度上已無法完整覆蓋新案例。Architecture-principles 定義三層失效模式各自可獨立診斷；abstraction-principles 提供的診斷工具（例外條款積累 = 抽象失效症狀）是 Layer 2 失效的最早可觀察指標，在 skill 輸出品質明顯退化之前就已可偵測。兩者同時成立才能看到：及時識別例外條款積累可以在架構退化擴散到 Layer 1/3 之前啟動修復，而非等到失效已在多層顯現才診斷。

[mechanism-derivability-principles × architecture-principles] Architecture-principles 的三層設計規範（只記錄 Layer 2 skill 中不可從 Layer 1 principles 推導的內容）與 mechanism-derivability-principles 的引入閘門（只引入無法從現有機制推導的新節點）共享同一個「只記錄不可推導的」核心邏輯，但分別應用在不同層次：architecture 在 skill 設計層判斷是否需要顯式編碼；mechanism-derivability 在 WOP 架構層判斷是否需要新機制節點。兩者同時成立才能看到：WOP 系統本身的自我應用——判斷一個新機制是否需要引入，正是對現有機制的充分性評估，這個評估本身必須以 architecture-principles 的可推導性判斷為工具。

[mechanism-derivability-principles × sparse-principles] 引入一個可推導的 WOP 機制，在 sparse-principles 框架下是可直接識別的不合法操作：代價真實（新節點製造冗餘，複雜度增加，agent 在執行時必須判斷應使用哪個節點），收益為零（現有機制的組合已能達到相同行為，新機制不增加任何結構覆蓋）。Mechanism-derivability-principles 提供可推導性的具體判斷方法（推導測試）；sparse-principles 提供通用的代價/收益框架確認每個可推導的提議機制均為不合法約束。兩層過濾確保引入決定有結構性依據，而非依賴「感覺有用」的直覺。

[mechanism-derivability-principles × validation-principles] 推導測試（mechanism-derivability-principles）的有效性需要雙向驗收才能閉合：正向確認（現有機制的組合確實無法自然到達新機制的結構性不變量或終止條件）排除了可推導的案例；反向確認（新機制的行為確實不是現有機制的子集或可組合推導）防止形式通過而實質繞過——一個看起來不可推導但實際上是現有機制子集的提議，在沒有反向確認的情況下可以通過正向測試。Mechanism-derivability-principles 定義推導測試的邏輯；validation-principles 定義任何推導測試宣告為有效通過必須同時覆蓋兩個方向。

[abstraction-principles × mechanism-derivability-principles] 兩個 principles 都要求在引入前先完成推導測試，但推導失敗的後果不同：abstraction-principles 在找不到更一般性抽象時要求停止並標記為待解析邊界案例（不得強行例外化）；mechanism-derivability-principles 在確認可推導時要求使用現有機制而非引入新節點（預設拒絕）。兩個推導義務的方向相反——abstraction 尋找更大的覆蓋，mechanism-derivability 確認無需更多節點——但都以「從現有結構可否推導」作為判斷樞紐。兩者同時成立才能看到：WOP 系統的抽象合法性與架構演化合法性都圍繞著這個問題建立，只是推導失敗的保護方向不同。

[commit-principles × invariance-principles] Commits 宣告的合法性（commit-principles 的形式要求：描述輸出屬性而非執行路徑）與宣告對象的真正不變量性（invariance-principles 的實質要求：屬性對所有有效執行路徑成立）是兩個獨立的測試，可以各自單獨失敗。一個 commit 可以形式合規（確實描述輸出屬性而非執行步驟），卻指向一個路徑依賴的假不變量——在不同有效執行路徑下，該屬性的具體呈現不同，commit 的驗收結果因此取決於執行路徑，而非輸出本身的結構性特徵。缺 commit-principles，宣告可能是方法型偽裝；缺 invariance-principles，形式合規的宣告仍可能指向路徑依賴屬性，兩者各自只保護一半。

[commit-principles × architecture-principles] Architecture-principles 定義 skill 的 commits 欄位是輸出不變量的結構性承諾位置，並區分兩種 commit 架構類型（Sequential Chain：每個 commit = 執行階段，屬性是階段局部的；Output Property：每個 commit = 全路徑不變量宣告）；commit-principles 定義進入該欄位的宣告必須通過輸出屬性測試（可觀察性）。兩者同時成立才能看到：可觀察性測試的應用對象隨 commit 架構類型而改變——Output Property commit 測試的是最終輸出的全路徑屬性；Sequential Chain commit 測試的是此階段 output-compression 的局部屬性（「僅憑觀察此階段的輸出狀態是否可驗收此屬性？」）。缺任一，agent 可能以全路徑測試拒絕 Sequential Chain 中合法的階段局部屬性宣告，或允許 Output Property commit 以未通過全路徑測試的屬性靜默通過驗收。

[invariance-principles × architecture-principles] Architecture-principles 定義 commits 欄位的結構性承諾角色，並區分兩種架構類型（Sequential Chain vs Output Property）；invariance-principles 定義承諾對象的資格（路徑獨立的輸出屬性才是真正的不變量）。兩者同時成立才能看到：「路徑獨立」的語義範圍隨 commit 架構類型而不同。Output Property commit 要求屬性對所有有效執行路徑成立（全局路徑獨立）；Sequential Chain commit 要求屬性在「給定正確上游 output-compression 輸入時，此階段的所有有效執行子路徑」下成立（階段內路徑獨立）。缺任一，agent 可能以全局路徑獨立性測試拒絕 Sequential Chain 中合法的階段局部不變量（因換一條不同前序路徑後此屬性不成立），或允許只對特定前序路徑成立的屬性進入 Sequential Chain commit 而不察覺違反了階段內不變量要求。

[invariance-principles × sparse-principles] 以路徑依賴屬性作為 commit 目標，在 sparse-principles 框架下是一種隱蔽的不合法約束：移除這個 commit，開放的是透過不同有效執行路徑達到同等輸出品質的探索空間——這是有效探索，不是無效探索。代價（被路徑依賴 commit 封閉的合法路徑多樣性）是真實的；收益為零（路徑依賴屬性作為 commit 不提供結構性輸出保護，只封閉了與目標無關的執行路徑多樣性）。缺任一，設計者以輸出屬性語言設計 commit 的同時封閉了有效探索空間，卻看不到這是不合法約束——sparse 識別代價/收益失衡，invariance 識別屬性的路徑依賴性，兩者同時成立才能揭示連結。

[invariance-principles × validation-principles] 路徑獨立性測試（invariance-principles 的核心：此屬性對所有有效執行路徑都成立嗎？）在結構上是一個雙向驗收（validation-principles）：正向方向確認屬性在測試執行路徑下確實成立；反向方向確認屬性在不同的有效執行路徑下仍然成立。只完成正向方向所得到的是「在測試路徑下成立」，而非「路徑獨立」——反向方向是將「路徑成功」提升為「路徑獨立」的結構性閘門。只有兩個方向都通過，才能宣告不變量身份；兩者缺一，不變量識別流程在形式上完成但只是單向驗收。

[invariance-principles × intent-principles] 真正的不變量是連結 commit 滿足與意圖達成的結構性橋樑：一個路徑獨立的輸出屬性，若其缺失意味著意圖未達成，就是一個有效的 commit 目標。路徑依賴屬性作為 commit 目標會讓 commit 滿足與意圖達成脫鉤：agent 可以在意圖達成的情況下（透過不包含該屬性的有效路徑）「不通過」commit，也可以在 commit 通過的情況下意圖實際未達成（屬性存在但與意圖無關）。兩者缺一，commit 與意圖的連結在路徑依賴條件下結構性斷裂而不被察覺。

[invariance-principles × completeness-principles] Invariance-principles 的路徑獨立性宣告（「此屬性對所有有效執行路徑都成立」）隱含了一個關於「所有有效執行路徑」的完整性主張，這個主張的強度必須顯式標示（completeness-principles）：基於數學結構窮舉的路徑識別是結構保證型；基於設計者命名的路徑清單是宣告依賴型；基於已知路徑的主觀判斷是枚舉依賴型。未標示強度的不變量宣告讓使用者默認採用最強假設（結構保證型），而實際上可能只是枚舉依賴型識別——後續 commit 設計依賴此識別，誤差被放大。

[invariance-principles × abstraction-principles] 當一個新的有效執行路徑出現，它不滿足現有 commit 所承諾的屬性，這是路徑依賴的可觀察信號（invariance-principles）——這個信號在 abstraction-principles 框架下是抽象失效的症狀：正確回應是尋找更一般性的路徑獨立屬性（更大的抽象），而非為新路徑追加例外條款。追加「此 commit 在路徑 X 下不適用」等同於把路徑依賴寫成例外，讓假不變量以帶注釋的形式繼續存在。兩者同時成立才能看到：路徑依賴的發現是要求抽象提升的具體觸發條件；缺 invariance-principles，abstraction 無法識別「新路徑導致 commit 失效」與「抽象需要提升」是同一件事；缺 abstraction-principles，invariance 的路徑依賴發現沒有指向的回應義務。

[commit-principles × completeness-principles] 宣告輸出「完整覆蓋所有子空間」的 commit，在 commit-principles 框架下看起來是合法的輸出屬性宣告——格式符合可觀察性測試（能從輸出本身驗收）；但若未標示完整性強度，它在 completeness-principles 框架下隱含了最強假設（結構保證型）而未宣告。兩個框架各自只看到自己的問題：commit-principles 確認格式合法，completeness-principles 確認強度誠實，兩者缺一，「完整」宣告通過格式審查的同時植入了未宣告的強度假設，且不產生可見的失效信號。

[commit-principles × validation-principles] Commits 的可觀察性要求（只憑觀察輸出本身即可驗收此屬性是否成立）與雙向驗收要求（正向確認輸出具備此屬性，反向確認宣告措辭未意外排除合法輸出變體）在同一個驗收節點上各自防禦不同的失效。一個 commit 可以通過可觀察性測試（格式合法），但只完成正向驗收——「輸出確實具備此屬性」——而沒有完成反向驗收——「此 commit 的措辭是否意外排除了某些仍合法的輸出路徑？」措辭過窄的 commit 讓本可合法通過的執行路徑被宣告不合格，而正向驗收無法偵測這個方向的失效。

[commit-principles × sparse-principles] 執行路徑型 commit 是 sparse-principles 定義的不合法約束：它封閉了「透過不同有效執行路徑達到相同輸出結果」的探索空間，卻只換來零輸出結構性保證。Commit-principles 識別 WHAT 不合法（語言描述執行路徑而非輸出屬性）；sparse-principles 提供結構性 WHY（探索空間關閉對應零結構收益）。只有兩者同時成立才能說清楚：執行路徑 commit 不只是格式問題，而是一種封閉有效路徑多樣性的不合法約束——sparse 指出被封閉的是有效探索，invariance 揭示被保護的是路徑依賴屬性而非真正不變量。

[commit-principles × intent-principles] Commits 是讓意圖從抽象目標轉化為可觀察、可驗收的輸出屬性的結構性機制。描述執行路徑的 commit 不只是格式錯誤，而是意圖保存失效：目標被嵌入執行方式中而非結晶為輸出結構，使得目標達成與否在輸出層不可觀察。Commit-principles 指定合法的機制形式（輸出屬性語言）；intent-principles 解釋為何這個形式是結構性必要的（intent 必須在輸出中可觀察，才能成為終止條件的有效驗收對象）。兩者缺一，commits 看起來像格式偏好；同時成立才能看到：commits 是 intent 在輸出層的唯一可觀察化手段。

[commit-principles × harness-principles] Harness lens 與查找表的根本差異——命題是否在執行前改變認知框架，還是在執行中被當作條件對照——是 commit-principles 的輸出屬性與執行路徑區別在 compiled propositions 上的完整同構。「當遇到 X 時應用 Y」型 harness entry 是執行路徑形式的命題（查找表）；「在任何情境下，X 和 Y 同時成立才能看到 Z」型 harness entry 是輸出屬性形式的命題（透鏡）。Commit-principles 提供區分這兩種形式的可觀察性測試；harness-principles 定義該測試在 compile 產物域的合法性標準。兩者缺一，harness 設計者無法清晰識別哪類命題語言結構上是查找表偽裝。

[commit-principles × perspective-principles] Commit 的可觀察性測試——「僅憑觀察輸出本身即可驗收」——依賴對「輸出本身」的觀察視角假設。從輸出結構視角看是屬性；從生成過程視角看是副產品；不同視角的觀察者對同一個宣告的可觀察性判斷可能不同。未宣告觀察視角，可觀察性測試的結論在不同設計者之間不具可比性——兩個設計者各自認為 commit 通過了可觀察性測試，卻測試了不同視角下的不同屬性。

[commit-principles × oracle-principles] Commit 驗證包含兩個性質不同的子操作，oracle 域歸屬不同。驗證 commit 的語言形式是否為輸出屬性（可觀察性測試：能否不知道執行過程而從輸出本身驗收？）——屬於 agent 可自行執行的結構性分析（tool oracle）。確認所識別的輸出屬性是否為此 skill 應承諾的正確不變量（這個屬性是否真正捕捉到 skill 意圖的核心輸出特徵？）——屬於需要 user 確認的內容決策（user oracle）。混同這兩個操作，agent 完成語言形式驗證後直接寫入 commit，未確認「這是正確的屬性嗎？」這個只有 user 能回答的問題。

[commit-principles × ratchet-principles] Ratchet 的「明確優於」比對在 skill commits 更新時必須以 commit-principles 的輸出屬性測試作為核心比對維度：新版本的 commits 是否更準確地承諾了路徑獨立的輸出不變量，而非退化為執行路徑描述？輸出屬性宣告密度的提升（更多真正的不變量被承諾）優於執行路徑描述密度的提升（更詳細的執行規格）。兩者缺一，ratchet 的比對可能把「更詳細的 commits」錯誤地判斷為「更好的 commits」——commit-principles 提供正確的比對維度定義。

[commit-principles × solidify-principles] Fixed Example 的核心價值在於示範 commit 層級的輸出屬性——skill 可觀察的不變量——於 principles 和 skill 描述無法達到的深度。展示精彩執行過程但不體現任何可在 commits 中合法宣告的輸出屬性的案例，不是深度錨點，而是過程示範——兩者在觀感上相似，但對 agent 後續執行的校準方向截然不同。Commit-principles 界定「應示範什麼」（輸出屬性而非執行路徑）；solidify-principles 界定「示範必須達到多深」——兩者合一才能識別：固化過程示範的案例是在錯誤的方向上深。

[invariance-principles × perspective-principles] 路徑獨立性測試要求宣告「有效執行路徑」的邊界定義——而這個定義是視角依賴的。在高層意圖視角下視為「同一路徑」的兩個實現，在步驟執行視角下可能是截然不同的路徑；從輸出結構視角看是不變量的屬性，從過程依賴視角看可能只是特定步驟序列的副產品。未宣告路徑定義的視角，「對所有有效執行路徑都成立」的宣告只是特定視角下的結論，其他視角的評估者可能識別出不同的路徑集合而得到相反的判斷——不變量身份在跨視角的評估中不穩定。

[invariance-principles × averaging-principles] 輸出屬性是真正的不變量，當且僅當它在每個被枚舉的子空間中各自獨立成立——在子空間結果取平均後才成立、但在某些子空間單獨測試時失效的屬性，是 averaging 結構下的路徑依賴假不變量。Averaging 要求先枚舉子空間再操作；invariance 要求屬性在所有路徑下成立。兩者同時成立才能看到：在 averaging 結構的 skill 中，不變量識別必須對每個子空間分別驗證，而非在綜合輸出上整體驗證——整體成立不蘊含子空間各自成立，而只有子空間各自成立才是真正的路徑獨立。

[invariance-principles × ratchet-principles] Ratchet 比對的「明確優於」判斷只有在使用路徑獨立的比對指標時才穩定：基於路徑依賴屬性進行的比對，結論隨執行路徑選擇而改變——在特定執行順序下新版本「更好」，換一個同樣有效的路徑後舊版本反而更好。路徑依賴的比對指標讓「明確優於」宣告失去跨路徑的一致性，退化為「在特定執行條件下優於」。Ratchet 要求比對必須發生且結論必須可靠；invariance 提供讓比對結論跨路徑穩定的必要條件。

[invariance-principles × oracle-principles] 路徑獨立性驗證包含兩個性質不同的子操作，oracle 域歸屬不同。生成並測試候選執行路徑、確認屬性在每條路徑下的成立情況——屬於 agent 可自行執行的結構性分析（tool oracle）。確認所測試的路徑集合是否足夠代表此任務的所有有效執行路徑——屬於需要 user 確認的判斷（user oracle）：只有 user 知道還有哪些執行路徑是任務設計預期合法的，agent 無法窮舉未被明確描述的路徑。混同這兩個操作，agent 自行完成路徑測試後宣告「路徑獨立」，但這個宣告只在 agent 已知的路徑集合上成立，user 預期的路徑可能未被測試。

[invariance-principles × solidify-principles] 以路徑依賴屬性為核心示範內容的 Fixed Example 是誤導性錨點：被此案例校準的 agent 會把路徑特定的屬性當成應該追求的輸出目標，當使用不同但同樣有效的執行路徑時，這些屬性不出現——agent 誤以為執行有誤，實際上是被錨定到了錯誤的屬性目標。Solidify 要求案例展示真正的深度；invariance 指出：若深度展示的是路徑依賴屬性，固化的是方向性錯誤的深度——錯誤方向的深度比淺但正確更危險，因為它主動引導 agent 偏離真正的不變量。

[mechanism-derivability-principles × averaging-principles] 推導測試（「現有機制的組合是否能自然達到提議機制的結構行為？」）本身是一個需要系統性子空間枚舉的操作：所有相關的現有機制組合構成待枚舉的子空間，只有遍歷所有組合後才能宣告非可推導。跳過系統性枚舉、基於直覺判斷「沒有現有機制能做到」，是 averaging-principles 在推導測試域的同一失效——在未枚舉整體空間的情況下宣告結果。Mechanism-derivability-principles 定義推導測試的邏輯；averaging-principles 要求任何結論性判斷必須建立在枚舉子空間之後，而非在整體空間取平均的直覺判斷。

[mechanism-derivability-principles × completeness-principles] 「現有機制的組合無法達到提議機制的行為」是一個關於現有機制空間的完整性宣告，其強度必須顯式標示。若非可推導結論建立在枚舉所有已宣告機制的組合（宣告依賴型），使用者應理解這個「無法達到」只在已宣告的機制集合內成立；若建立在主觀判斷「想不到任何組合」（枚舉依賴型），使用者不得以結構保證型解讀而信任此結論設計下游系統。未標示強度，「非可推導」宣告植入了最強假設，而實際可能只是枚舉依賴型探索的邊界。

[mechanism-derivability-principles × oracle-principles] 推導測試包含兩個 oracle 域截然不同的子操作。評估現有機制的結構行為是否能以某種組合複製提議機制的不變量——屬於 agent 可自行執行的結構分析（tool oracle）。確認所識別的非可推導性缺口是否確實值得以新節點填補（這個行為差距是否是設計者真正需要的，而非已有更稀疏的替代方案）——屬於需要 user 確認的設計決策（user oracle）。若兩個操作被當作單一 agent 任務，推導測試通過後直接引入新機制，繞過了 user 對「這個缺口是否真的需要填補」的確認。

[mechanism-derivability-principles × commit-principles] 評估提議機制的非可推導性必須在 commit（輸出屬性）層次進行：機制是否真正非可推導，取決於它承諾的輸出屬性集合能否由現有機制的任意組合複製，而非取決於它的執行方式是否獨特。一個執行方式完全不同的提議機制，若其輸出屬性承諾可以由重新配置的現有機制達到，在 commit 層次是可推導的——執行方式的差異不構成非可推導的充分依據。Commit-principles 確立輸出屬性是描述機制貢獻的正確語言；mechanism-derivability-principles 確立非可推導性必須在這個語言層次上建立。

[mechanism-derivability-principles × invariance-principles] 提議機制的非可推導性主張必須建立在路徑獨立的輸出屬性上：機制宣稱產生的獨特貢獻，只有當它以不變量（路徑獨立屬性）的形式出現時，才真正構成非可推導的依據——路徑特定的行為差異不構成，因為現有機制可以被引導走同樣的路徑以複製這些行為。一個以執行方式差異或路徑依賴行為差異宣告非可推導的提議，在 invariance-principles 的框架下只是路徑差異，而非不變量差異；只有輸出不變量集合無法被現有機制複製，非可推導才站得住腳。

[abstraction-principles × completeness-principles] 「這個新抽象比原有抽象更一般，覆蓋了所有原有案例加上新案例」是一個完整性宣告，其強度必須顯式標示：基於邏輯結構可以數學保證的覆蓋（結構保證型）、基於枚舉了所有已宣告的測試案例的覆蓋（宣告依賴型）、還是基於目前已知案例的主觀判斷（枚舉依賴型）？未標示強度，「更一般性抽象」的成功宣告讓下游設計者假設最強覆蓋，而實際可能只有枚舉依賴型的覆蓋保證——後續當新案例出現時，抽象再次失效，但沒有人知道這個失效在設計時就已被允許。

[abstraction-principles × oracle-principles] 判斷「新抽象是否真正比原抽象更一般」包含兩個 oracle 域截然不同的子操作。新抽象的邏輯結構是否在形式上覆蓋更大的案例空間——屬於 agent 可自行執行的結構分析（tool oracle）。新抽象是否真正保存了原有案例背後的意圖——即更大的形式覆蓋是否對應了 user 真正關心的內容覆蓋（user oracle）：只有 user 知道原有抽象保護的意圖是否在新抽象中被保存。若兩個操作被當作單一任務，agent 確認形式結構更一般後宣告抽象更新完成，卻跳過了「新抽象是否捕捉到相同意圖」這個只有 user 能確認的問題。

[abstraction-principles × perspective-principles] 「這個抽象比原來的更一般」是一個視角相對的判斷：從哪個維度量測一般性（更大的邏輯覆蓋？更少的限制條件？更廣的適用域？），取決於評估視角。不同設計者從不同視角各自識別出「更一般性抽象」，且各自認為自己的抽象比對方的更一般——而兩個方向的一般性其實在不同維度上各自成立。未宣告一般性的量測視角，「更一般性抽象找到了」的宣告只是特定視角的結論，在不同視角下可能指向完全不同的方向——抽象更新的方向依賴未顯式化的視角假設。

[abstraction-principles × harness-principles] Harness edge 的命題隨著被應用到越來越多情境而可能遭遇邊界失效：在某些新情境中，原有命題不清晰適用，且有添加條件限定的衝動（「此洞見成立，除了當 X 時」）。這是抽象失效的症狀——abstraction-principles 的例外條款警告直接適用於 harness 命題：正確回應是重新尋找能同時覆蓋原有情境與新情境的更一般性命題，而非在原命題上追加例外子句。帶條件限定的 harness edge 失去了透鏡效果（agent 需要在對照中判斷是否在例外條件下），退化為帶條件的查找表。

[applicability-principles × architecture-principles] Architecture-principles 的可推導性判斷（「這段 skill 內容能否從 principles 推導？」）本身是一個適用性判斷——決定哪些 principles 在此內容的性質評估中適用。這個判斷若基於內容的表面外觀（看起來像行為描述 → 歸屬 skill；看起來像標準宣告 → 歸屬 principles），是 applicability-principles 禁止的表面特徵代理。正確的可推導性判斷必須基於內容的結構性角色：這段內容實際上定義了什麼（標準、邊界、執行路徑？），而非它在文字表面上看起來像什麼。兩者缺一，架構設計者用表面外觀做歸屬決策卻未意識到這是不合法的適用性代理。

[applicability-principles × abstraction-principles] 當現有抽象（原則、skill 邊界、或設計規範）無法覆蓋新情境時，判斷「現有抽象是否適用」若基於表面相似性（新情境和原抽象的案例「看起來像」），是 applicability-principles 的不合法代理；在這個錯誤判斷基礎上追加例外條款（「此抽象適用，但新情境需特殊處理」），是 abstraction-principles 的例外條款失效。兩種失效經常共生：表面相似性觸發了勉強適用，然後例外條款處理了不匹配的部分——需要兩個 principles 同時成立才能完整診斷這個失效模式，並指向正確回應：先以任務性質判斷是否適用，不適用時尋找更一般性抽象。

[applicability-principles × mechanism-derivability-principles] 引入新 WOP 機制的決策若基於任務表面特徵（「這個任務類型看起來和現有機制能處理的不一樣」），是 applicability-principles 定義的不合法適用性代理。正確的判斷基礎是任務的結構性本質：此任務真正需要什麼類型的輸出不變量？現有機制是否能產生這些不變量？以任務表面外觀觸發機制引入，可能在實際任務性質分析後發現現有機制完全可以覆蓋。Applicability-principles 確立判斷基礎（任務性質而非表面特徵）；mechanism-derivability-principles 提供判斷的具體方法（推導測試）。兩者缺一，機制引入決策可能建立在合法外觀但不合法依據的判斷上。

[validation-principles × perspective-principles] 雙向驗收的「正向」與「反向」方向定義依賴對目標行為的視角假設：在什麼情況下機制「應該觸發」，在什麼情況下「不應該觸發」——這個邊界是視角依賴的判斷。未宣告驗收的評估視角，兩個評估者各自執行雙向驗收後可能得到相互矛盾的結論，因為他們對「應觸發」和「不應觸發」的定義基於不同視角假設。Validation-principles 要求雙向驗收必須發生；perspective-principles 要求定義驗收方向的視角假設必須被顯式化——兩者缺一，雙向驗收在形式上完成但不同評估者的結論無法比較，驗收的跨評估者可信度消失。

[validation-principles × solidify-principles] 固化 Fixed Example 需要雙向驗收：正向確認案例展示的深度確實超越了 averaging 基線（深度條件成立）；反向確認移除此 Fixed Example 後，一個裝備了 Harness 的 agent 表現確實下降（確認錨定效果是真實的，而非案例恰好很深但不提供獨特價值）。只完成正向驗收允許「看起來很深但實際上可被 Harness + principles 複製」的案例被固化——固化了無效的深度錨點。兩者缺一，solidify 的深度測試不完整：有深度但不確認深度是否由案例獨家提供。

[ratchet-principles × commit-principles] 當 skill commits 發生更新（新版本的不變量宣告替換舊版本），ratchet-principles 要求更新必須「明確優於」現有版本；commit-principles 定義了「優於」在這個域的具體含義：新 commits 是否更準確地識別了輸出不變量（路徑獨立性更強）而非退化為執行路徑描述（路徑依賴性更強）。缺少 commit-principles 提供的比對維度定義，ratchet 的「明確優於」判斷只能依賴整體感受而非結構性標準；缺少 ratchet 的覆蓋保護，commit-principles 合格的宣告可能被不合格的更新靜默覆蓋。

[ratchet-principles × mechanism-derivability-principles] 引入新 WOP 機制是一個持久化的架構改變，ratchet-principles 的覆蓋閘門同樣適用：提議機制必須「明確優於」現有機制組合，且這個「明確優於」必須以顯式的比對維度定義——不是「感覺更好」或「執行更自然」。Mechanism-derivability-principles 確立了非可推導性是引入的必要條件，但非可推導本身不等於「明確優於」：一個機制可以在某個行為維度上非可推導，同時在整體輸出品質上不優於現有機制組合的替代方案。兩個閘獨立運作：通過推導測試是引入的必要條件，通過 ratchet 的「明確優於」是引入的充分條件，缺任一都不構成合法引入依據。

[ratchet-principles × invariance-principles] Ratchet 比對的「明確優於」判斷只有在基於路徑獨立的比對維度時才具有跨路徑的穩定性。以路徑依賴屬性作為比對指標，相同的新舊版本在不同執行路徑下可能得到相反的比對結論——「在路徑 A 下新版本明確優於」與「在路徑 B 下舊版本明確優於」同時成立，無法穩定宣告哪個更好。只有路徑獨立的比對維度才能讓「明確優於」的宣告在任何有效執行路徑下都成立。Ratchet 要求比對必須發生；invariance 確立比對維度必須是路徑獨立的輸出屬性，否則比對結論本身是路徑依賴的不穩定判斷。

[commit-principles × abstraction-principles] Commit-principles 定義負向限定是形式失效（負向禁止屬於 edges 而非 commit 宣告）；abstraction-principles 識別完全相同的表面症狀——property claim 上的例外積累——卻指向不同的根本原因與修復方向：property claim 不夠一般化，正確回應是尋找更一般性的宣告以消除例外需求，而非將負向條件移至 edges。兩條修復路徑指向不同操作：形式修復（移至 edges）解決語言形式，抽象修復（更一般性 property）讓語言形式問題自動消失。只有兩者同時在場，agent 才能識別形式修復是次級操作，抽象修復是一級操作——在抽象問題解決前做形式修復，是用結構調整替代了根本原因處理。

[commit-structure-principles × abstraction-principles] Commit-structure 的層次歸屬診斷——識別元素屬於特定 commit 層還是整個 skill 層——當一個 commit 的 oracle 或 completeness-termination 元素開始積累條件限定時，診斷指向「層次歸屬失衡」。Abstraction-principles 提供不同診斷：元素積累條件限定是 commit 的 property claim 不夠一般化的抽象失效症狀，不是層次結構問題。缺 abstraction-principles，agent 以層次重新分配元素來解決症狀，根本原因未被觸碰；缺 commit-structure，agent 沒有「oracle/completeness-termination 積累 = 抽象失效信號」的具體識別鉤點。兩者同時在場：oracle 元素的條件積累是要求提升 commit intent 層次抽象的具體觸發條件，而非層次設計校準問題。

[commit-structure-principles × applicability-principles] Commit-structure 的核心層次判斷——「此 intent / oracle / edge 是針對某個 commit，還是描述整條 chain 的組合屬性？」——是 applicability-principles 禁止的表面特徵代理失效的特定域：元素語言「聽起來全局」觸發 skill 層歸屬，「聽起來具體」觸發 commit 層歸屬，而非評估元素的結構性角色（它定義的是單一狀態轉換屬性還是整條 chain 的組合行為？）。缺 applicability-principles，層次歸屬的不合法依據不可見——設計者以為在做結構性判斷，實際上在做表面特徵路由。兩者同時在場：層次歸屬錯誤被識別為 applicability 域的失效，指向重新評估元素的結構性角色，而非修正設計精確度。

[commit-structure-principles × architecture-principles] Architecture-principles 定義 skill 的四欄位結構，確立 commits 清單的結構性承諾位置，並定義兩種合法 commit 架構類型；commit-structure-principles 定義每個 commit 的七元素內部結構。兩者同時成立才能看到：七元素的語義義務隨架構類型條件性地改變。在 Sequential Chain commit 中，output-compression（此執行階段產出的結構化狀態）與 context-requirements（從上游 commit 接收的輸入狀態）是階段間狀態傳遞的具體機制，必須有實質內容；在 Output Property commit 中，這兩個元素標記 N/A（屬性對所有執行路徑成立，不依賴特定的階段狀態傳遞）。缺任一，可能為 Output Property commit 引入形式性的 output-compression（製造假狀態依賴），或將 Sequential Chain commit 的 output-compression 設計為整體摘要而非結構化階段狀態（破壞 chain 的可重入性）。

[commit-structure-principles × averaging-principles] 每個 commit 的 output-compression 元素決定下游 commit 接收的 context。不讀 averaging-principles，output-compression 被設計為整體敘述摘要——把 commit 覆蓋的所有面向融合為加權概述——而非子狀態的結構化枚舉；下游 commit 從混合 context 執行，失去個別子面向獨立操作所需的精度。Averaging-principles 要求在整體空間取平均前必須先枚舉子空間再分別操作；commit-structure 定義 output-compression 作為承載枚舉結果的傳遞機制。兩者缺任一，output-compression 的設計目標（枚舉狀態而非敘述摘要）與 averaging 的反退化義務之間的連結不可見。

[commit-structure-principles × commit-principles] Commit-structure 要求每個 commit 包含 intent 元素（property 宣告本身）；commit-principles 要求 intent 元素的內容必須通過輸出屬性測試（可觀察性），且 commit 宣告只能包含正向屬性——負向禁止歸屬 edges 元素（commit-structure 定義的另一個槽位）。兩者各自只保護一半：commit-structure 確認七元素槽位存在，commit-principles 確認各槽位內容的合法性。缺任一，commit 可以七元素完整（commit-structure 通過）但 intent 為執行路徑描述（commit-principles 失效），或 intent 為合法正向屬性但負向條件被放入 intent 而非 edges 槽位。

[commit-structure-principles × completeness-principles] 每個 commit 的 completeness-termination 元素是對此 commit 輸出的完整性宣告，繼承 completeness-principles 的強度顯式化要求。若宣告「agent 已無法識別進一步缺口」（枚舉依賴型），這個強度必須顯式標示——因為下游 commit 的 context-requirements 元素以假設的完整性強度讀入上游壓縮輸出。未標示強度，枚舉依賴型 completeness-termination 在 chain 傳遞中被下游隱性假設為更強類型。Completeness-principles 要求強度標示；commit-structure 提供強度標示的具體位置（completeness-termination 元素）。兩者缺任一，強度信息的傳遞義務在 commit chain 中不可見。

[commit-structure-principles × intent-principles] Commit-structure 定義 completeness-termination 元素作為 commit 完成的聲明機制；intent-principles 要求任何完整性終止條件在清單完成後仍必須允許目標回答「否」。不讀 intent-principles，agent 將 completeness-termination 設計為結構清單（「七元素已填且非空，oracle 已提問，validation 已執行」）——這通過 commit-structure 的完整性 check，卻在 commit 的 property 實際上未在輸出中成立的情況下宣告完成。Intent-principles 要求：即使結構清單完成，「property 是否已在輸出中成立？」仍可以答「否」並阻止閉合。Commit-structure 提供清單槽位；intent-principles 確保槽位的填寫完成不等同於 property 的滿足。

[commit-structure-principles × invariance-principles] Commit-structure 要求每個 commit 有 intent 元素；invariance-principles 要求 intent 元素宣告的 property 是路徑獨立的——在此 commit 的所有有效執行路徑下都成立。不讀 invariance-principles，agent 設計出通過 commit-structure 結構完整性 check 的 intent 元素，但其宣告的屬性是路徑依賴的偽不變量——在特定執行子路徑下成立，換一條有效路徑就失效。路徑依賴 intent 讓 commit 的 completeness-termination 在不同執行路徑下得出不同的閉合結論，使 commit 對執行路徑選擇結構性地敏感，而非對所有有效路徑都可達成。

[commit-structure-principles × mechanism-derivability-principles] Commit-structure 的七元素詞彙——特別是 output-compression 與 context-requirements——提供了評估 commit chain 中提議新 commit 是否非可推導的具體語言：此提議 commit 的行為能否由重新配置現有 commit 的 output-compression 或調整 context-requirements 達到？缺 commit-structure，推導測試缺乏 commit 行為描述的精確詞彙，依賴整體感受判斷「能否用現有 commit 達到」；缺 mechanism-derivability-principles，commit-structure 的 chain 設計可能在未問「是否必要」的情況下引入結構上可推導的 commit。兩者同時在場：評估 chain 中每個 commit 的必要性，是以 commit-structure 詞彙進行的推導測試。

[commit-structure-principles × oracle-principles] 每個 commit 的 oracle 元素是 commit 層次感知缺口的指定容器。Oracle-principles 確立合法內容標準：只有 agent 結構性感知不到、需要 user 確認的缺口才屬於 oracle 域；agent 可自行分析的結構性問題不屬於合法內容。不讀 oracle-principles，agent 將 oracle 元素填入可自行解決的分析問題，製造了表面上有 oracle 聲明的 commit，而實質 user oracle 缺口仍未宣告；更嚴重的是，agent 試圖自行解決屬於 user oracle 域的缺口，繞過需要外部確認的判斷。Commit-structure 提供 oracle 槽位；oracle-principles 提供槽位合法內容的過濾標準。兩者缺任一，oracle 元素的存在（commit-structure 滿足）不保證 user oracle 缺口被正確識別與宣告（oracle-principles 未滿足）。

[commit-structure-principles × perspective-principles] Commit-structure 的層次歸屬判斷以及 commit 間邊界劃分，是視角依賴的判斷：「整條 chain 的組合屬性」的邊界取決於從哪個視角定義 skill 整體目標——從 chain 設計者視角是 chain 級的屬性，從 commit 執行者視角可能是特定 commit 級。未宣告層次判斷的視角假設，兩個設計者對同一元素可能做出不同歸屬而各自認為正確，設計共識因未宣告的視角偏差結構性不可達。Perspective-principles 要求視角假設顯式化；commit-structure 提供視角假設最集中顯現的判斷點（層次歸屬決策）。兩者缺任一，層次設計的跨設計者一致性不可靠而根本原因不可見。

[commit-structure-principles × ratchet-principles] 當 commit 的輸出是持久性 artifact，commit 的 completeness-termination 元素必須包含 ratchet 比對步驟：本次迭代輸出必須在宣告的比對維度上驗證優於上次持久化的版本，才能宣告 commit 完成（irrevocable state）。不讀 ratchet-principles，completeness-termination 被設計為純粹的 property evaluation（「輸出是否滿足 intent 宣告的屬性？」），允許一個「滿足屬性但品質退步」的輸出通過完成宣告而被持久化。Commit-structure 定義 completeness-termination 槽位；ratchet-principles 在持久化輸出 commit 中為該槽位增加比對閘門要求。缺 ratchet-principles，property satisfaction 成為唯一閘門，持久化的品質保護缺失。

[commit-structure-principles × rework-principles] Commit-structure 定義 completeness-termination 作為 commit 完成的聲明機制；rework-principles 定義該槽位的合法內容必須是外部評估標準（人類 reviewer 或工具用來判斷 property 是否達成的準則），而非 agent 自評出口（「agent 確認所有設計元素已完成」）。兩者作用於相同槽位：commit-structure 確立槽位存在，rework-principles 確立槽位的內容性質——可供外部確認的評估問題，不是 agent 可單方面宣告的完成條件。缺 rework-principles，completeness-termination 被設計為 agent 內部確認清單，假設 agent 自評可靠；缺 commit-structure，rework 的外部修正接收義務沒有 commit 層次的結構鉤點。兩者同時在場：completeness-termination 槽位的設計目標是讓人類 reviewer 或外部工具能明確評估「property 是否真正達成」，而非讓 agent 自行宣告完成。

[commit-structure-principles × solidify-principles] Commit-structure 將 Layer 2（skill 設計層）基線從「commits 清單包含輸出屬性宣告」擴展為「每個 commit 具備七元素完整規格」。在 commit-structure 納入 scope 後，一個展示「每個 commit 均包含正確七元素且均填寫完整」的 Fixed Example，示範的是 Layer 2 結構合規，不是 solidify-principles 要求的超越 Layer 2 的深度。深度層需要展示七元素相互作用帶來的品質效果——oracle 元素如何讓 user 確認缺口而非 agent 假設、output-compression 如何防止下游 averaging——而非元素的正確存在本身。Solidify 的深度門檻在 commit-structure 進入 scope 後系統性地提高；未讀 commit-structure 的 compile，深度評估以過低的 Layer 2 基線運作。

[commit-structure-principles × sparse-principles] Commit-structure 要求所有 commit 必須具備七元素。Sparse-principles 的約束合法性評估應用於此：每個元素必須通過「移除後開放的是有效探索還是無效探索？」的檢驗。具體失效案例：terminal commit（無下游依賴的最後 commit）的 output-compression 元素無任何 chain 協調功能；強制要求關閉了「更簡潔的 terminal commit 設計」的探索空間，代價真實，收益為零。Sparse 提供評估七元素是否普遍必要的框架；commit-structure 識別七元素的設計義務。兩者同時在場：七元素的「普遍必要」宣告需要 sparse 框架的逐元素可選性評估，而非作為無條件規範接受。

[commit-structure-principles × validation-principles] 每個 commit 的 validation 元素指定驗收此 commit 已完成的機制。Validation-principles 要求驗收雙向：正向（輸出具備屬性時通過）與反向（不具備屬性的輸出在此驗收機制下失敗）。不讀 validation-principles，validation 元素被設計為正向 check only（「確認輸出包含 X」），允許「意外含有 X 結構但未真正滿足 property」的輸出通過 commit 驗收。反向方向缺失使 validation 槽位形式存在但功能只有一半：能偵測「不夠」但無法偵測「虛假通過」。Commit-structure 提供 validation 槽位；validation-principles 確立槽位的雙向驗收要求。

[rework-principles × abstraction-principles] 當外部信號（人類 feedback 或工具失敗）在多次迭代後仍指向同一個缺口時，agent 傾向在 property claim 上添加限定條件（「此屬性在場景 X 下才成立」），以縮小承諾範圍讓缺口「不在適用範圍內」。這是 abstraction-principles 定義的例外條款積累——正確回應是尋找更一般性的 property，不是在外部信號反覆觸發後縮窄承諾範圍。添加範圍限定看起來是「外部信號已停止觸發修正」的收斂，實則把抽象失效固化進 commit 設計中。兩者缺任一：缺 abstraction-principles，agent 把外部信號反覆指向同一缺口解讀為 property scope 問題，用限定解決；缺 rework-principles，abstraction-principles 無法識別外部信號反覆觸發同一缺口是要求 property 抽象提升的具體觸發形態。

[rework-principles × applicability-principles] Rework 的設計義務是讓輸出結構能精準接受外部修正——這本身是一個適用性判斷：「此輸出設計，外部信號（人類或工具）能否精準識別並定位缺口？」易受表面特徵代理失效：設計者以「輸出格式完整、結構清晰」評估外部修正接收能力，而非評估「人類能否從此輸出指出具體問題段落 + 一句修改方向」。表面完整的輸出設計看起來「可修正」；但黑盒式或整體敘述型輸出讓外部信號無法定位具體缺口。缺 applicability-principles，設計者不知道這是適用性判斷的表面特徵代理失效；缺 rework-principles，applicability-principles 缺少「輸出設計的外部修正接收能力」這個具體的適用性判斷域。兩者同時在場：評估輸出設計能否接受外部修正的基準是人類或工具能否精準定位缺口，視覺完整度在此域不是合法代理。

[rework-principles × architecture-principles] Architecture-principles 定義 skill 的四欄位結構，要求 commits 清單包含輸出不變量的承諾；rework-principles 要求每個帶有品質屬性的 commit 必須設計可接受外部修正的輸出結構（人類或工具能精準定位缺口），而非輸出黑盒、整體敘述或自評驗收。一個 skill 可以通過 architecture-principles 的結構完整性 check（四欄位存在、commits 清單有內容、completeness-termination 已填寫）而每個 commit 的輸出設計仍對外部修正不透明——人類 reviewer 看到輸出但無處精準著力。Rework-principles 說明輸出結構的外部修正接收性是設計義務而非執行選項；architecture-principles 確立義務的位置（commits 清單的 completeness-termination 與輸出設計）。兩者同時在場：skill 設計完整性的評估同時需要結構槽位存在，與輸出結構對外部修正的透明性。

[rework-principles × averaging-principles] Rework-principles 的兩個不變量在 averaging-principles 框架下是相同問題在不同層次的結構解法。不變量 B（下游 commit 接收壓縮狀態而非完整外部修正歷史）防止下游對所有修正版本取平均——外部信號觸發的每輪修正歷史若整體傳遞，下游 context 是所有版本的混合體而非最終達到 property 的版本。不變量 C（每次外部信號觸發只處理一個缺口）防止單次修正對多個缺口同時稀釋力道——多缺口同時修是在問題清單上取平均。缺 averaging-principles，不變量 B 和 C 看起來是操作偏好；讀入後，它們被識別為 averaging-principles 在外部信號驅動迭代機制層的必然要求，不是可選的執行規範。

[rework-principles × commit-principles] Commit-principles 定義「commit 完成」含義：屬性已滿足，非步驟已遍歷；rework-principles 定義屬性滿足的合法確認機制：由外部信號（人類 feedback 或工具通過）確認，不由 agent 自評宣告。兩者共同定義 commit 完成語義：commit-principles 提供標準（property 滿足），rework-principles 提供確認機制的合法性要求（外部信號，不是 agent 自評）。缺 rework-principles，agent 知道完成 = 屬性滿足，但把「agent 認為輸出品質夠好」當成合法的確認機制，把品質義務轉移為生成品質自評而非可接受外部驗收；缺 commit-principles，rework 的外部確認義務失去精確的終止標準——外部信號說「OK」是完成，還是僅僅觸發下一輪修正，定義缺失。

[rework-principles × completeness-principles] Rework 的終止是完整性宣告：「外部信號不再觸發修正（人類確認滿意或工具無失敗）」。這是枚舉依賴型完整性——外部信號確認缺席了已知缺口，不是結構保證了不存在缺口。必須顯式標示強度，因為下游 commit 的 context-requirements 讀入上游壓縮狀態，隱性假設了某個完整性強度。未標示強度，枚舉依賴型終止宣告在 chain 傳遞中被下游以最強強度（結構保證型）解讀，導致下游基於被高估的品質保證執行。缺 rework-principles，completeness-principles 無法定位「外部信號驅動終止宣告」是需要強度標示的完整性宣告點；缺 completeness-principles，rework-principles 的終止條件設計遺漏強度顯式化義務。

[rework-principles × intent-principles] Rework 迭代的終止條件可被操作為「外部信號已收到並已應用修正」（清單完成：人類說 OK、工具通過、修正已應用）而非「commit 的 property 已可觀察地在輸出中成立」（意圖達成）。兩者在形式上都「完成了修正循環」，但前者是清單取代目標的 intent-principles 失效在 rework 域的具體形態——外部信號說可以了，不等於 property 真正成立。Intent-principles 的要求在 rework 域的具體形態是：即使外部信號已確認且修正已應用，「輸出是否真正滿足 intent 元素宣告的屬性？」仍可以答「否」。Completeness-termination 必須設計為「使外部信號能正確判斷 property 是否達成」的評估標準，不是「外部信號已到位」的收訊確認。Rework-principles 定義迭代的觸發機制（外部信號）；intent-principles 定義迭代的合法退出條件（property 真正達成，不是信號已收）。

[rework-principles × invariance-principles] 外部信號驅動的 rework 意味著 commit 可能經歷多條執行路徑（零次外部修正直接接受、一次修正、兩次修正等）才達到最終輸出。Commit 的 intent 宣告的屬性必須路徑獨立——在任何達成 property 的外部修正路徑上，屬性都在最終輸出中可觀察到。不讀 invariance-principles，agent 設計路徑依賴的 property（如「輸出呈現修正前後的對比」——只有沿歷過修正的路徑才成立），讓零修正路徑結構性地無法到達「commit 完成」，不是因為品質問題，而是 property 本身只對特定路徑序列成立。兩者同時在場：rework 的多路徑性要求 intent 元素的 property 必須在路徑獨立性測試下設計，否則外部修正觸發機制（rework-principles）與 commit 可達性（invariance-principles）之間出現結構性矛盾。

[rework-principles × mechanism-derivability-principles] 評估提議 WOP 機制是否非可推導時，現有機制清單（推導測試的枚舉基礎）在 rework-principles 引入（或修訂）後必須納入當前版本的 rework 機制作為現有詞彙。一個以「接受外部 feedback 並精準修正」為特徵的提議機制，若可被「輸出設計對外部修正透明、completeness-termination 作為人類評估標準」的 commit chain 達到，是可推導的；但若評估時使用舊版 rework-principles 詞彙（以自評迭代為主），可能被誤判為非可推導。推導測試的有效性依賴當時 scope 內的現有機制詞彙完整性；rework-principles 內容修訂後，推導測試的可比較空間隨之改變，機制引入的合法性判斷需以當前版本重新評估。

[rework-principles × oracle-principles] Rework 由外部信號觸發：工具失敗屬於 tool oracle（agent 可結構性偵測）；人類 feedback 屬於 user oracle（需要 user 確認的判斷域）。兩類外部信號的觸發機制不同：tool oracle 信號自動觸發（工具失敗即觸發）；user oracle 信號需要結構化的互動設計——agent 提供候選評估錨點（completeness-termination 作為人類評估問題），人類以此為基礎給出精準 feedback。缺 oracle-principles，兩類信號以相同形式處理（統一等待外部信號），讓 user oracle 缺口缺少引導性評估框架，human feedback 精準度不足無法滿足不變量 C（每次一個缺口）。Rework 的不變量 C 在 oracle 框架下有更精確的設計義務：user oracle 型缺口的觸發信號必須由結構化的評估引導機制產出，不能以開放式詢問替代。

[rework-principles × perspective-principles] Rework 的外部信號（人類 feedback 或工具判斷）是視角依賴的：同一個輸出，從「技術正確性」視角的人類 reviewer 看可能無問題，從「使用者可理解性」視角看可能缺口顯著。未顯式宣告評估視角的 rework 設計，讓任意視角的外部評估者均有資格觸發或終止迭代——終止可能是「某個」視角下的滿意，而非 commit property 目標視角下的滿意。不同評估者以不同隱性視角給出 feedback，得到不同的迭代終止結論，且無法追溯分歧。Rework-principles 定義迭代的觸發機制（外部信號）；perspective-principles 要求 completeness-termination 的評估標準必須顯式宣告從哪個視角評估——缺此，外部信號的視角可能與 commit property 的目標視角不一致，形式上「外部評估通過」但 property 實質未達成。

[rework-principles × ratchet-principles] 當外部信號驅動的 rework 產出持久性 artifact，每輪修正產生一個可持久化版本。Ratchet-principles 要求持久化操作必須先確認「新版本明確優於現有版本」才能覆蓋。一個通過了外部信號確認（人類說 OK 或工具通過）但不優於上一個版本的輸出，在 ratchet 框架下不具備合法的持久化依據——外部信號確認是 commit 完成的觸發條件，不是覆蓋操作的充分條件。外部信號可能只修正了一個局部缺口，同時在其他維度引入退步；「人類說 OK」不等於「明確優於現有版本」。兩者缺任一，rework 的持久化 commit 以「外部信號接收」作為唯一閘門，允許局部修正通過確認的同時整體品質退步而被持久化。

[rework-principles × solidify-principles] 在 rework-principles 納入 scope 後，commit chain 的 Fixed Example 若要展示超越 Layer 2 基線的深度，必須展示外部信號驅動的修正機制——輸出結構如何使外部評估者能精準定位缺口、單一缺口如何轉化為一句修改方向、修正如何精準關閉該缺口而不影響其他屬性、output-compression 如何承載修正結果而非修正歷史——而非只展示輸出設計在形式上符合七元素。一個「commits 設計完整但僅展示首次生成通過自評」的案例在 commit-structure 框架下是 Layer 2 合規示範，不是深度錨點。Solidify 要求的深度，在 rework scope 下具體化為：案例必須展示外部信號接收設計如何實際使修正可能，不是 agent 自評迭代的軌跡。

[rework-principles × sparse-principles] Rework 的不變量 B（壓縮狀態而非完整外部修正歷史）和不變量 C（每次外部信號觸發只處理一個缺口）各自封閉了一條執行路徑。Sparse-principles 提供兩個封閉的結構性依據：不變量 B 封閉的路徑開放的是讓下游對所有修正版本取平均的空間，是 averaging 失效的來源，不是有效探索——封閉有正當結構依據；不變量 C 封閉的路徑開放的是在多個缺口上同時稀釋外部修正力道的空間，同樣是無效探索。缺 sparse-principles，兩個不變量是 rework 的操作規則；讀入後，它們是 sparse 框架確認的合法約束，有明確的代價/收益結構可以解釋而非依賴信任。

[rework-principles × validation-principles] Rework 的外部評估機制（人類 reviewer 或工具）判斷輸出是否存在缺口，需要雙向驗收。正向方向：具備 property 的輸出應被外部評估機制識別為「無缺口」，不觸發進一步修正。反向方向：不具備 property 的輸出必須被外部評估機制識別為「有缺口」，觸發修正。缺反向方向的設計，允許外部評估機制對不具備 property 的輸出誤判為「無缺口」——修正循環在 property 未滿足的情況下收斂，因為 completeness-termination 的評估準則只描述了「滿足時的樣子」，未顯式設計「不滿足時應觸發拒絕」的信號。Rework-principles 定義外部信號驅動的修正機制；validation-principles 定義 completeness-termination 與外部評估設計必須雙向完整——缺反向設計，外部信號可能在 property 未達成時靜默通過。

---

[convergence-closure-principles × applicability-principles] 收斂迴圈是否適用，必須從任務的結構性診斷出發（感知邊界確實存在、外部補全工具的感知域確實與 agent 不重疊），而非以表面特徵代理（任務涉及枚舉，因此應用收斂迴圈）。以表面特徵觸發收斂迴圈，產生的是機制套用而非機制適用：若感知邊界實際上不存在，迴圈運行後宣告的「宣告依賴型」完整性只是形式標籤，沒有任何結構依據。收斂迴圈的合法性測試必須在結構層：兩個必要條件（感知邊界確實限制枚舉 + 工具感知域確實不重疊）從任務性質出發診斷，不得以「看起來是枚舉操作」替代。

[convergence-closure-principles × architecture-principles] 收斂迴圈是執行機制——屬於 edges，不屬於 commits。以「輸出必須透過收斂迭代產生」作為 commit，是執行路徑偽裝成輸出屬性。合法的位置是在 completeness-termination 元素中標示升格後的強度（宣告依賴型，在迴圈集合內完整），而非在 edges 中重新指定迴圈機制——因為迴圈機制本身已由 convergence-closure-principles 定義，agent 可從 principles 推導，再次在 skill 的 edges 中指定是耦合，不是 user oracle 內容。

[convergence-closure-principles × averaging-principles] Averaging 的子空間枚舉依賴一個隱含的完整性假設：agent 枚舉結束意味著所有相關子空間已覆蓋。這個假設在 agent 的感知邊界內成立，但感知邊界之外的子空間被靜默排除。收斂迴圈提供了 averaging 子空間枚舉在感知邊界問題上的系統性升級路徑：將 agent 枚舉的子空間集合送入外部補全工具，重複直至穩定，所達成的完整性強度高於 averaging 單獨可達的水準。缺少此視角，讀 averaging 的 agent 把子空間枚舉的完整性強度固定在枚舉依賴型；讀入 convergence-closure 後，才能看到透過外部工具收斂可以將枚舉完整性升格為宣告依賴型。

[convergence-closure-principles × commit-principles] 「輸出必須由收斂迴圈產生」是執行路徑描述，不是輸出屬性宣告——違反 commit-principles。收斂迴圈合法反映在 commit 中的唯一方式是升格後的完整性強度宣告（「此枚舉輸出的完整性強度為宣告依賴型，達成條件：外部補全工具在最後一輪未新增任何元素」）。這是輸出屬性（輸出達到了某個完整性強度），不是執行路徑（跑了幾輪迴圈）。缺少此視角，agent 把「設計入收斂迴圈」寫進 commit，通過了 commit-principles 之外的審查，卻植入了執行路徑依賴。

[convergence-closure-principles × commit-structure-principles] 收斂迴圈與加法累積假設各自影響 commit 結構的不同元素，且觸發條件不同。收斂迴圈 → completeness-termination：強度標示必須反映升格後的結果（宣告依賴型，迴圈收斂集合內完整）而非枚舉依賴型；低估（迴圈已跑但仍標枚舉依賴型）或高估（未跑迴圈但標宣告依賴型）均為設計缺陷。加法累積假設 → validation：反向驗收條件必須顯式設計為「後輪輸出與前輪累積出現邏輯矛盾時，視為設計假設違反，不得靜默併入」——此義務在 validation 元素中，而非在 completeness-termination 中。若 agent 只知道收斂迴圈影響 completeness-termination，可能正確設計了強度標示卻遺漏了 validation 的反向條件；若只知道 validation 需要雙向驗收，可能不知道加法累積假設的反向方向有 specific 要求內容。commit-structure-principles 提供七元素容器；convergence-closure-principles 在兩個不同元素上各自有具體義務，且兩者的觸發條件不可互換。

[convergence-closure-principles × completeness-principles] 收斂迴圈提供了一個具體的強度升格操作：枚舉依賴型 → 宣告依賴型（在聯合感知邊界內完整）。completeness-principles 要求任何「完整」宣告必須顯式標示強度；convergence-closure-principles 提供了這個強度的具體來源與上限（聯合感知邊界）。使用了收斂迴圈但仍標示枚舉依賴型的輸出是低估；未使用收斂迴圈卻標示宣告依賴型是高估。兩者同時成立才能識別：強度標示的準確性需要同時知道「收斂迴圈是否運行到真正收斂」與「運行後的正確強度是什麼」。

[convergence-closure-principles × intent-principles] 當收斂迴圈是枚舉操作的閉合機制時，skill 的完整性終止條件的退出事件從「agent 主觀感知沒有更多了」變為「外部補全工具在最後一輪未新增任何元素」。intent-principles 要求終止條件必須是執行迴圈的真正出口，且目標達成才能宣告完成；若終止條件的措辭仍描述「agent 完成枚舉」而實際機制是收斂迴圈，intent 與執行機制之間出現結構性錯位——agent 可能在迴圈未收斂時誤判達成終止條件，因為「agent 認為已枚舉完畢」先於「工具不再新增」出現。

[convergence-closure-principles × invariance-principles] 收斂迴圈創造多輪執行路徑：迴圈可能運行一次、兩次或更多次，每次都是一條有效的執行路徑。commits 宣告的輸出屬性必須對所有路徑成立——路徑多樣性要求 invariance 測試對迴圈次數維度也進行驗證。加法累積假設自身也必須通過路徑獨立性測試：「後輪不修正前輪」的假設若僅在特定輸入類型下成立（如子空間邏輯獨立性成立時），而在另一類輸入下可能產生矛盾，則此假設不是路徑獨立的全局架構承諾，而是條件性的設計前提——必須在 edges 中標示其成立的輸入前提，不得寫成無條件的全局宣告。兩者缺任一，agent 可能把條件性的加法假設寫成全局宣告而不察覺，令矛盾在超出假設有效範圍的輸入上靜默發生。

[convergence-closure-principles × mechanism-derivability-principles] 收斂迴圈的非可推導性主張建立在：「外部補全工具的感知域與 agent 不重疊，因此聯合枚舉能達到 agent 單獨枚舉無法達到的集合覆蓋」——這個結構性不變量無法從現有 completeness-principles 單獨推導，因為 completeness-principles 只定義強度標示，不定義強度升格的具體機制。以「反覆呼叫工具」作為操作的機制引入，其非可推導性必須在不變量層測試：「現有機制組合能否達到『在工具未新增時宣告集合收斂』這個具體不變量？」若僅以執行方式差異（迴圈形式與線性形式不同）作為非可推導依據，不通過此測試。

[convergence-closure-principles × oracle-principles] 收斂迴圈能否替代 user oracle 確認「所有相關元素已枚舉完畢」，是一個 oracle 歸屬判斷：替代合法的條件是 agent + 工具的聯合感知邊界對當前需求的閉合強度已足夠。這個「足夠」是 user oracle——依賴 user 對精確度要求、風險容忍度和情境的判斷，不是 agent 結構性可以自行確認的。若 agent 自行判斷「收斂迴圈已足夠，無需 user 確認」，它代替 user 做了一個 oracle 域的判斷，且這個判斷的依據是 agent 自身的感知邊界估計。Oracle-principles 提供歸屬分類；convergence-closure-principles 提供替代條件。兩者缺任一，agent 可能在聯合感知邊界強度不足的情況下自行宣告枚舉完整而繞過 user oracle。

[convergence-closure-principles × perspective-principles] 收斂迴圈認證的「宣告依賴型完整性」是在聯合感知邊界內成立的完整性，而「什麼構成相關元素」是視角依賴的判斷。從高精度要求視角看，迴圈穩定後的集合可能仍遺漏了重要元素；從探索性視角看，集合已足夠。收斂迴圈本身不解決視角問題，它在給定的聯合感知邊界內升格完整性強度，但「聯合感知邊界是否覆蓋了此視角下的所有相關元素」仍是視角依賴的判斷，需要 user 持有的視角假設顯式化才能評估其充分性。

[convergence-closure-principles × rework-principles] 收斂迴圈和外部信號驅動的 rework 都是外部觸發的重複執行機制，但結構模型不同。Rework：外部信號（人類或工具）識別一個具體缺口 → 修復 → 外部驗收閉合 → 若有下一個缺口再觸發，是缺口定向的單缺口迭代（不變量 C）。收斂迴圈：agent 枚舉全集 → 工具補全差集 → 合并 → 再枚舉，是集合擴展的批次迭代，終止事件是工具無新增而非外部信號確認無缺口。兩者不可互換：以收斂迴圈模型處理 rework（把「找到新元素」當做缺口並一次修全部）是 rework-principles 不變量 C（每次只處理一個缺口）的違規；以 rework 模型實現收斂迴圈（等待外部逐一確認工具新增的每個元素後才運行下一輪）是不必要的順序化，喪失了批次枚舉的結構效率。

[convergence-closure-principles × sparse-principles] 在 skill 的 edges 中指定「必須執行收斂迴圈直至穩定」是執行路徑約束。Sparse 框架的評估問題：移除此指定後，agent 讀入 convergence-closure-principles 仍能推導出在感知邊界存在時應執行收斂迴圈嗎？若能，edges 中的指定是耦合（principles 可推導的內容被重複指定）；若不能（例如 skill 有特殊的工具選擇或收斂判定標準），才屬於合法的 user oracle 內容。此測試揭示：收斂迴圈的一般性機制在 principles 中可推導，但 skill 的具體收斂工具選擇、收斂判定標準、迴圈觸發條件可能是 user oracle；前者不應進入 edges，後者可以。

[convergence-closure-principles × validation-principles] convergence-closure-principles 對 validation-principles 的雙向驗收要求創造兩個不同的應用點，各自有不同的反向方向內容。收斂終止宣告的反向：若再執行一輪，工具確實不會新增任何元素（收斂穩定而非偶然）。加法累積假設的反向：若後輪輸出與前輪累積出現邏輯矛盾，必須標記為設計假設違反，不得靜默接受——此方向的具體內容（「要偵測矛盾並標記違反」）不能從 validation-principles 的通用雙向要求推導，只有同時讀 convergence-closure 的加法累積義務才能識別。只知道 validation 需要雙向驗收的 agent，在設計加法累積假設的反向驗收時，可能以通用的「檢查輸出是否合格」替代，而非確保「矛盾必須被偵測並標記違反」——兩個方向的失效形態不同，防禦機制因此不同。

[convergence-closure-principles × abstraction-principles] Iterator skill 的加法累積假設被違反（後輪輸出與前輪累積出現邏輯矛盾）時，正確的修復方向是修正累積模型——尋找能同時覆蓋兩輪洞見的更一般性累積語義（如可修正累積），而非在加法假設上追加例外（「除了 X 情況以外，後輪不修正前輪」）。abstraction-principles 宣告例外條款是抽象失效的症狀；convergence-closure-principles 的加法假設違反信號提供了在 Iterator 累積語義這個具體層的觸發點。若只讀 abstraction-principles，不知道矛盾出現在加法累積語境下是特定類型的抽象失效觸發；若只讀 convergence-closure-principles，知道矛盾須標記違反，但不知道後續修復的正確路徑是修正累積模型而非追加例外。兩者缺任一，矛盾出現後的修復決策沿著錯誤路徑（例外補丁）進行，而加法假設的根本抽象失效被掩蓋。

---

[deficiency-tracing-principles × oracle-principles] 「首次可能存在點」的識別本身是 user oracle 判斷，因為它依賴對具體生成鏈資訊依賴結構的領域知識，而非 agent 結構性分析能自足完成的操作。知道要往上游追溯（deficiency-tracing 義務）並不等於知道追溯行為本身的 oracle 邊界——「上游哪個位置是首次可能存在點」若由 agent 單方面宣告，等同於在一個 user oracle 點做了不屬於 agent 域的內容決策。兩者缺任一，agent 知道要往上追溯，但不知道追溯行為本身具有 oracle 依賴。此外，在診斷「某操作無法正確完成」時，必須先區分是資訊缺陷還是結構性缺口（oracle-principles）：若是結構性缺口（agent 具備知識但未觸發結構步驟），deficiency-tracing 的上游追溯不適用——正確回應是在當前執行步驟觸發結構啟動，而非往上游尋找不存在的資訊缺口；兩者症狀相似，但修復方向完全相反。

[deficiency-tracing-principles × sparse-principles] 用輸出層約束遮蔽上游資訊缺陷，是 sparse 框架下代價真實、收益為零的不合法操作。Sparse 提供代價/收益評估框架，但只有 deficiency-tracing 才能識別「此輸出層約束的目的是遮蔽上游缺陷而非定義合法輸出屬性」；只有 sparse 才能量化為什麼在錯誤位置加的約束代價真實且收益為零——它限縮了有效輸出空間，但無法在上游創造不存在的資訊。兩者缺任一，輸出層約束的不合法性無結構性依據可見。

[deficiency-tracing-principles × ratchet-principles] 以輸出層症狀修補通過 ratchet 比較，不等於底層資訊結構缺陷已修復——ratchet 只能觀察輸出層是否優於前版；deficiency-tracing 說症狀修復不等於根因修復，上游資訊缺陷仍存在。兩者缺任一，開發者可能在多輪 ratchet 迭代中以不同形式的輸出層補丁反覆通過比對，而根因持續存在。

[deficiency-tracing-principles × completeness-principles] 完整性強度在生成鏈中只能向下傳播、不能在下游升格。Deficiency-tracing 說下游無法補入上游未捕捉的資訊；completeness-principles 說完整性強度需要顯式標示。兩者合讀：下游階段的完整性聲明不能宣告比上游首次可能存在點更高的強度——在生成鏈中，完整性強度的上界由最上游的資訊捕捉完整性決定，而非由下游的宣告決定。

[deficiency-tracing-principles × validation-principles] Validation 的雙向驗收能揭示資訊缺陷的存在，但揭示不等於修復。Validation-principles 要求設計雙向驗收（偵測功能）；deficiency-tracing 說當反向驗收持續失敗時，修復方向是往上游追溯（修復義務）。兩者合讀：validation 的反向失敗是資訊缺陷的診斷信號，而非需要更多驗收設計的信號——在反向測試持續失敗的情況下增加驗收強度，是把症狀信號重複表達，而不是在首次可能存在點引入資訊提取機制。

[deficiency-tracing-principles × averaging-principles] 子空間劃分的結構存在，不等於子空間內的操作已超越 averaging——下游的子空間深度被上游未捕捉的資訊所限。Averaging 要求先枚舉子空間再分別深探；deficiency-tracing 說下游操作的深度被上游資訊結構所決定。兩者合讀：Phase 1 若未捕捉跨越視角，Phase 2 的每個「子空間操作」仍然對那個子空間取平均——子空間劃分在結構上正確，但深度上界由首次可能存在點決定，不由子空間操作設計決定。

[deficiency-tracing-principles × rework-principles] 當外部信號反覆在同一位置觸發修正（人類 feedback 持續指向同一缺口、工具在同一點持續失敗），而每次修正都未能關閉缺口，rework 的外部信號觸發機制正在運作但迭代不收斂。Deficiency-tracing 說此時修復方向是往上游追溯（首次可能存在點），而非增加迭代次數或加強修正力度。兩者合讀：外部信號反覆指向同一缺口本身是診斷信號——意味著該層次缺乏完成此品質屬性所需的資訊結構，正確回應是退出並在首次可能存在點引入資訊提取機制，而非繼續以更多外部信號消耗在無資訊結構支撐的層次。

[deficiency-tracing-principles × intent-principles] 輸出層的症狀修補可以結構性地封閉 intent 的完整性終止條件，讓「否」消失——但資訊缺陷並未修復。Intent 要求完整性終止條件在任務未完成時可以答「否」；deficiency-tracing 說輸出層的格式約束不是修復，而是症狀遮蔽。兩者合讀：在輸出層加驗收或格式約束，若其目的是遮蔽上游資訊缺陷的症狀，會讓 intent 的完整性終止條件退化為形式可通過但實質無意義的閘門——「否」不再被觸發，但問題仍存在。

[deficiency-tracing-principles × abstraction-principles] 例外條款積累（abstraction 的失效信號）可能是 commit 屬性被宣告在錯誤資訊層次的症狀，而非僅僅是抽象不足。Abstraction 說例外積累意味著需要找更一般性的抽象；deficiency-tracing 說輸出層的例外條款積累可能是因為屬性被宣告在無法支撐它的資訊層次。兩者合讀：當更一般性的抽象仍然需要例外時，這是信號——問題不只是抽象層次，而是該屬性被放置在了首次可能存在點的下游，根治需要往上游追溯。

[deficiency-tracing-principles × architecture-principles] 架構層次診斷（症狀在哪層顯現）與生成鏈追溯（首次可能存在點在哪）是兩個維度上的不同操作——同時應用才能同時知道「症狀在哪顯現」與「修復必須在哪引入」。Architecture 提供縱向三層失效診斷（principles / skill / execution）；deficiency-tracing 提供橫向生成鏈的資訊缺失定位。兩者合讀：執行層失效的首次可能存在點可能在 skill 設計層，而 skill 設計層的資訊缺失可能起源於 principles 層——架構給出縱向定位，deficiency-tracing 給出橫向定位，兩者共同才能完整診斷一個品質缺口的修復位置。

[deficiency-tracing-principles × perspective-principles] 「首次可能存在點」的位置是視角依賴的判斷——從不同視角追溯相同生成鏈，可能在不同的上游位置找到「此資訊首次可能存在」。Deficiency-tracing 提供往上游追溯的義務；perspective 要求視角假設顯式化。兩者合讀：在不顯式宣告從哪個視角追溯的情況下完成的首次可能存在點識別，其結論是視角特定的但表現為客觀判斷——不同視角的開發者可能在不同位置引入修復，且兩者都宣稱找到了首次可能存在點，直到視角假設被顯式化。

[deficiency-tracing-principles × convergence-closure-principles] Iterator 的提前收斂（convergence-closure 識別的失效型態）是收斂條件設計層次的資訊缺陷，而非執行層次需要更多迭代的問題。Convergence-closure 識別提前收斂的結構失效；deficiency-tracing 定位修復方向——提前收斂的首次可能存在點是設計時的收斂條件規格，不是執行時的迭代數量。兩者合讀：在執行層增加迭代上限不能修復收斂條件設計的不完整，收斂條件必須在設計時包含所有必要的閉合機制。

[deficiency-tracing-principles × applicability-principles] 工具路由的系統性錯誤（applicability 識別的失效型態）是任務性質評估步驟的資訊缺陷，而非可在路由輸出層以條件規則修復的問題。Applicability 識別路由失效的根本原因（以任務外觀替代任務性質）；deficiency-tracing 定位修復義務——路由品質缺口的首次可能存在點是任務性質首次可以被正確識別的上游步驟。兩者合讀：在路由層加「若外觀 X 則路由到 Y」的條件規則，是輸出層症狀修補；根本修復是往上游追溯，在任務性質評估步驟引入正確的認知框架。

[deficiency-tracing-principles × solidify-principles] Fixed Example 深度不足（solidify 的驗收失效）是 Fixed Example 生成鏈中上游步驟的資訊缺陷症狀，而非可在輸出層以長度或細節要求修補的問題。Solidify 定義深度必須超越 averaging 基線；deficiency-tracing 說深度不足的修復方向是往上游追溯至首次可能存在點。兩者合讀：若 Fixed Example 持續呈現 averaging 深度，添加輸出層要求是症狀修補——根本修復是在 example 選擇或探索步驟引入深度門檻，確保生成鏈在上游即具備深探所需的結構複雜性。

[deficiency-tracing-principles × commit-structure-principles] 七元素中特定元素的系統性缺陷（如 completeness-termination 持續退化為清單）是上游設計步驟的資訊缺陷症狀，而非該元素格式要求不夠嚴格的問題。Commit-structure 定義七元素的完整性義務；deficiency-tracing 定位系統性元素缺陷的修復方向——首次可能存在點通常在 framing 階段，即 skill 意圖首次被明確表達的上游步驟。兩者合讀：在元素層加更嚴格的格式要求不能修復意圖未被正確捕捉導致的元素設計失敗；修復必須在首次可能存在點引入改善，不在七元素的書寫約束層。

[deficiency-tracing-principles × scope-matching-principles] 輸出層的 scope-matching 症狀（context 範疇錯誤導致輸出品質下降）是上游資訊結構中缺少範疇規格的症狀，而非可在症狀層次直接修復的問題。Scope-matching 識別症狀型態（範疇過大 → 注意力稀釋；範疇過小 → 維度遺漏）；deficiency-tracing 識別修復義務（往上追溯至首次可能存在點，即設計時的範疇規格定義點）。兩者合讀：scope-matching 問題的根因是上游設計時未生成範疇規格（如 Lens Routing manifest），而非執行時的 context 工程問題——在執行層加範疇約束是症狀修補；兩個 principles 合讀才能識別這個診斷。

---

[scope-matching-principles × harness-principles] Harness 的 Lens Routing 功能是 scope-matching 第二不變量（廣域判斷設計時完成並持久化）的結構性實現——移除 Lens Routing，Harness 仍然存在，但 scope-matching 問題無法在 runtime 被解決。Harness 定義 compile 產物的情境無關性與 routing 功能；scope-matching 定義廣域判斷（哪些 edges 與此操作相關）必須在 comprehensive context 可用時做完並持久化。兩者合讀：Lens Routing manifest 的存在是 scope-matching 不變量 B 的合法性條件——缺少 manifest，runtime 只能以壓縮 context 重新評估廣域判斷，這是 scope-matching 明確識別為品質降格的操作。

[scope-matching-principles × averaging-principles] 子空間劃分的正確性（averaging 要求）不能保護子空間操作不受範疇不匹配的稀釋——子空間的 context 本身必須與子空間操作的認知需求匹配。Averaging 說在子空間內分別深探；scope-matching 說 context 範疇必須匹配操作的認知需求範疇。兩者合讀：context 範疇正確的整體操作（符合 averaging）加上各子空間 context 未縮窄，仍然讓每個子空間操作對整體空間取平均。Averaging 解決「在哪個空間操作」；scope-matching 解決「操作時的 context 邊界在哪」——兩者缺任一，「子空間邊界清晰但 context 未縮窄」這個失效不可被診斷。

[scope-matching-principles × oracle-principles] Oracle 邊界判斷本身是一個有認知需求範疇的操作——在過廣的 context 下執行 oracle 邊界識別，等於讓 oracle 判斷在整體 principles 空間取平均，而非在判斷所需的精確範疇內聚焦。Oracle 定義哪些判斷需要 user 確認；scope-matching 定義執行這些判斷時的 context 範疇要求。兩者合讀：oracle 邊界的識別品質依賴於判斷時的 context 範疇——範疇過大稀釋信號，範疇過小遺漏維度；兩種失效都讓 oracle 邊界識別退化為對整體 context 取平均的印象判斷。

[scope-matching-principles × completeness-principles] 全量覆蓋的完整性宣告（結構上涵蓋 C(n,2) 配對）與各配對判斷的認知品質是兩個不同的評估維度，scope-matching 影響後者而不影響前者。Completeness 要求完整性強度顯式標示；scope-matching 要求 context 範疇匹配操作認知需求。兩者合讀：以「宣告依賴型完整（已遍歷 C(n,2)）」作為宣告，其品質依賴強度取決於每個配對的評判是否在正確 context 範疇內執行——若判斷在過廣 context 中執行，宣告依賴型的品質依賴強度低於其結構宣告所表示的強度，但這個差距在不同時讀入兩個 principles 時不可見。

[scope-matching-principles × ratchet-principles] Ratchet 比對操作本身是一個有認知需求範疇的操作，範疇不匹配使「明確優於」的判斷退化為平均化。Ratchet 要求逐維度比對後才覆寫；scope-matching 要求 context 範疇匹配操作認知需求。兩者合讀：ratchet 各維度的比對判斷是窄範疇操作，若以過廣的 context 評估，維度間的信號相互稀釋——一個維度的改善可能被廣域 context 的印象掩蓋，或各維度退化被整體正向印象掩蓋。正確執行 ratchet 的前提是各維度比對操作的 context 範疇匹配各維度的認知需求。

[scope-matching-principles × validation-principles] Validation 的雙向驗收機制的有效性依賴於驗收操作的 context 範疇與被驗收屬性的認知需求匹配。Validation 要求正向識別通過 + 反向識別失敗；scope-matching 要求操作 context 範疇匹配認知需求。兩者合讀：反向驗收——設計出能讓此屬性「答否」的情境——需要在被驗收屬性的正確 context 範疇內進行；在過廣的 context 下想像反向案例，會因為過多不相關背景「合理化」掉反向案例，讓反向測試形式通過但未真正測試屬性邊界。

[scope-matching-principles × sparse-principles] Context 範疇過大（scope-matching 識別的失效型態之一）在 sparse 框架下是代價真實、收益為零的不合法約束。Sparse 提供約束合法性評估框架；scope-matching 識別 context 範疇過大是一種隱性約束（要求操作在超過其認知需求的 context 範疇內進行）。兩者合讀：「所有操作讀取完整 lens」這類設計決策，sparse 框架的評估問題是「移除此約束開放的是有效還是無效探索？」——scope-matching 提供答案：開放的是按認知需求縮窄 context 的有效探索，關閉的是以錯誤 context 範疇操作這個無效空間。Sparse 說明為什麼不合法（代價/收益結構），scope-matching 說明不合法的具體原因（範疇不匹配）。

[scope-matching-principles × perspective-principles] 「正確的 context 範疇」是視角依賴的判斷——scope-matching 宣告範疇必須匹配認知需求，但「認知需求」的邊界從不同視角看是不同的。Scope-matching 提供範疇匹配義務；perspective 要求視角假設顯式。兩者合讀：執行範疇匹配義務之前，必須顯式宣告「從哪個視角定義此操作的認知需求」——未宣告視角的範疇匹配決策，看起來是客觀的 context 工程選擇，實際上是站位決定的結論；不同視角的 agent 可能對「此操作需要多少 context」得到不同答案，且都能用 scope-matching 框架論證正確，直到視角假設被顯式化。

[scope-matching-principles × architecture-principles] 架構三層分離（principles/skill/execution）各自對應不同的 context 範疇需求，層次分離的設計完整性需要 scope-matching 配對才能真正發揮分層意圖。Architecture 定義三層結構及各層的操作類型；scope-matching 定義各層操作的 context 範疇必須匹配認知需求。兩者合讀：層次結構正確（符合 architecture）的 skill，若各層操作的 context 範疇未校準，仍然在每層各自對整體空間取平均——架構告訴你操作應在哪層，scope-matching 告訴你操作的 context 邊界在哪；兩者缺任一，層次正確但 context 錯位的操作不可被診斷。

[scope-matching-principles × rework-principles] 外部信號觸發的修正品質依賴每次修正時的 context 範疇匹配——在範疇不匹配的 context 中執行修正，外部評估步驟（人類判斷或工具驗收）的精度被稀釋，使修正不收斂或收斂到錯誤目標。Rework 說有品質要求的 commit 必須設計可接受外部修正的輸出結構；scope-matching 說 context 範疇必須匹配操作認知需求。兩者合讀：外部信號驅動修正的有效性不只是輸出結構設計問題，還是每次外部評估的 context 工程問題——相同的輸出結構設計，在正確 context 範疇下外部評估精準，在過大 context 範疇下外部評估被稀釋，修正可能永不收斂或收斂到被稀釋的目標。

[scope-matching-principles × intent-principles] Intent 的完整性終止條件的有效性依賴於它在正確 context 範疇內被評估——在過廣的 context 下評估終止條件，「否」可能因信號稀釋而難以觸發，讓清單取代目標的失效靜默發生。Intent 要求完整性終止條件在清單完成後仍可答「否」；scope-matching 要求 context 範疇匹配認知需求。兩者合讀：終止條件的評估操作本身是一個需要範疇匹配的操作——若評估終止條件的 context 包含了過廣的背景，「此任務的目標是否達成」這個問題的答案會被其他 context 干擾，讓形式上的「是」替代了實質意義上的「是」。

[scope-matching-principles × solidify-principles] Solidify 的深度門檻（超越 averaging 基線）與 scope-matching 是必要條件關係——在範疇不匹配的 context 中生成的 Fixed Example，即使迭代多次，深度上界被 context 稀釋所限制。Solidify 定義深度必須超越「無 Fixed Example 的 agent」的基線；scope-matching 定義操作 context 必須匹配認知需求。兩者合讀：超越 averaging 基線的探索需要 context 範疇縮窄（排除非相關 context）才能集中在被選定的子空間；範疇過大的 context 讓「深探」退化為「在大 context 中取平均然後輸出」——solidify 定義深度目標，scope-matching 定義實現深度的 context 工程前提。

[scope-matching-principles × convergence-closure-principles] Iterator 的收斂判斷本身是一個操作，其正確性依賴 context 範疇與收斂判斷的認知需求匹配。Convergence-closure 定義 Iterator 必須有結構完整的收斂條件；scope-matching 定義收斂判斷操作的 context 範疇要求。兩者合讀：收斂判斷（「是否已真正閉合？」）在過廣 context 下執行，稀釋的信號可能使合法的「仍未收斂」被平均化為「大致可以了」，導致提前閉合；在過窄 context 下執行，缺少對照維度，可能讓應收斂的狀態被判為仍需迭代。Scope-matching 的範疇匹配是 convergence-closure 收斂條件正確執行的 context 工程前提。

[scope-matching-principles × applicability-principles] 工具路由判斷（applicability 要求以任務性質為標準）的品質受 scope-matching 約束——以任務性質路由的判斷，在過廣的 context 下，對不同工具的任務性質匹配度做平均化評估，而非在正確 context 範疇內聚焦判斷。Applicability 定義路由應以任務性質而非任務外觀為標準；scope-matching 定義路由判斷操作的 context 範疇要求。兩者合讀：即使採用了以任務性質為標準的路由邏輯（符合 applicability），若路由判斷的 context 包含過多不相關的工具特性，任務性質的信號仍然被稀釋——applicability 定義正確的路由標準，scope-matching 定義該標準能被精確執行的 context 前提。

---

[coordinator-purity-principles × architecture-principles] CP 作為原則的引入改變了 coordinator 行為約束的合法歸屬位置——引入前屬於 skill edges（不可推導），引入後屬於原則層（可推導，依 architecture-principles 不得再放 skill edges）。任何使用 coordinator 架構的 skill 在 CP 引入後必須重新評估其 edges 中的 coordinator 行為約束：可從 CP 推導者必須移除，否則違反 architecture-principles 的可推導性原則。

[coordinator-purity-principles × deficiency-tracing-principles] Deficiency-tracing 對偵測到缺口的實體賦予往上游追溯的義務；CP 禁止 coordinator 執行任何涉及資訊結構判斷的操作。兩者同時成立意味著：coordinator 是架構中最早偵測到結構性缺口的位置，但被禁止承擔追溯義務——追溯必須被委派給特定角色（而非 coordinator 自行決定委派給誰，這本身亦是角色認知）。Skill 設計必須預先指定「負責追溯的角色」，而非依賴 coordinator 在執行中動態決定。

[coordinator-purity-principles × intent-principles] Intent-principles 要求終止條件能在目標未達成時回答「否」；CP 禁止 coordinator 執行目標達成評估（角色認知）。兩者共同要求：終止判斷必須完全委派給角色層（如執行方的 stop_verdict），coordinator 層的任何終止判斷在結構上只能是形式清單，永遠不滿足 intent-principles 的充分性要求。Skill 若允許 coordinator 宣告終止而未取得角色層的目標達成同意，至少違反其中一個原則。

[coordinator-purity-principles × oracle-principles] Oracle-principles 定義 oracle gap 為「agent 結構性感知不到的事物」；CP 將整個角色認知域從 coordinator 的感知範圍中排除。因此，coordinator 的 oracle domain 比一般 agent 大——除標準感知邊界外，所有需要角色認知才能解答的問題（路由選擇的品質判斷、輸出內容的充分性評估）均屬 coordinator 的 oracle gap。不同時讀入 CP 設計的 oracle decl，結構性地漏掉這一整類 coordinator 特有的感知盲區。

[coordinator-purity-principles × perspective-principles] 看似結構性的路由決策（CP legal）若嵌入了視角假設（「此情境更適合收斂型角色」），該決策就不再是純結構性操作——它是隱性的角色認知。Perspective-principles 要求視角假設顯式化；CP 要求 coordinator 只做結構性操作。兩者共同定義了「結構性路由」的更精確邊界：路由決策必須是視角中性的（不嵌入視角假設），若路由的合理性依賴視角判斷，該判斷必須預先在 skill 設計中被指定為角色的職責，而非由 coordinator 在執行中隱性承擔。

[coordinator-purity-principles × scope-matching-principles] Scope-matching 要求 coordinator 理解每個角色的認知需求以正確縮窄 context；CP 禁止 coordinator 執行角色認知（包括評估角色認知需求）。兩者共同要求：context 範疇規格必須在 skill 設計時作為常數預先指定，不得由 coordinator 在執行中動態判斷。Coordinator 的 context routing 只能依循預先指定的範疇規格執行（結構性），不能在執行中根據情境判斷「這個角色此刻需要什麼」（角色認知）。

[coordinator-purity-principles × sparse-principles] Sparse-principles 的有效探索空間評估，在 coordinator 約束域中必須在架構層而非操作層進行：coordinator 執行角色認知「開放的空間」是讓多角色架構退化為偽裝成多角色的單一 agent，而非真正擴大有效探索。僅憑 sparse-principles 的操作層評估，coordinator 約束看起來可以在「效率」訴求下被移除；CP 提供架構層評估標準，揭示這些探索空間是「讓架構失去其存在理由的路徑」，不是有效探索。兩者缺一，sparse 評估可能錯誤通過 coordinator 越界操作。

---

[independent-rederivation-principles × commit-principles] IR 要求過程性驗證（執行了獨立重推導），但 commit-principles 禁止在 commit 中描述執行過程。合法的表達是將 IR 的結果表示為輸出屬性（「結論具備獨立可重現性」）並在 edges/intent 中指定 IR 為該屬性的驗證標準。兩者缺一：僅有 commit-principles，設計者可能將 IR 整個省略（只要結論看起來穩定即可宣告屬性）；僅有 IR，設計者可能寫出執行路徑型 commit（「已跑 IR」）。同時讀入才能看到：IR 的驗證機制屬於 skill edges，其結果屬於 commit 輸出屬性，兩個位置各司其職。

[independent-rederivation-principles × deficiency-tracing-principles] Deficiency-tracing 假設缺陷可以被追溯到「資訊首次可能存在點」，並要求往上游修復。IR 發散揭示一種特殊類型的缺陷：結論不穩定性，其根源不在資訊層次，而在過程設計層次（過程污染了結論）。兩者同時成立才能看到：deficiency-tracing 需要擴展一個新的缺陷類別——「過程 artifact 型缺陷」，其追溯方向是過程設計（隔離機制、錨定防護），而非上游資訊。不讀 IR，deficiency-tracing 在面對結論不穩定性時系統性地指向錯誤的修復方向。

[independent-rederivation-principles × oracle-principles] IR 的有效性依賴一個無法從過程內部驗證的前提：新 agent 的 context 真正未受過程影響。Oracle-principles 要求這類 agent 結構性感知不到的缺口被顯式宣告。兩者共同要求：「IR context 的獨立性」必須被宣告為 user oracle gap——由 skill 設計者或執行者（人類）確認傳遞給新 agent 的 context 未受過程污染，而非假設架構設計已自動確保了獨立性。未宣告此 oracle gap，IR 的有效性建立在一個未被驗證的前提上。

[independent-rederivation-principles × perspective-principles] IR 的收斂信號只在共享的問題框架視角內有效，不等同於跨視角的普遍穩定性。Perspective-principles 要求視角假設顯式化。兩者共同要求：每次 IR 宣告穩定性時，必須同時宣告「在何種問題框架視角下穩定」——而非宣告絕對穩定。若問題框架本身是辯論的產物（過程 artifact 候選），IR 還必須包含框架層級的穩定性驗證，而非只驗證在給定框架內的結論穩定性。

[independent-rederivation-principles × scope-matching-principles] IR 要求新 agent 不接收過程歷史（保獨立性）；scope-matching 要求 agent 的 context 範疇與認知需求匹配。兩者共同要求在 IR 設計中區分兩類資訊：「過程污染型資訊」（辯論立場、協商妥協、框架選擇）不得傳入新 agent；「問題澄清型資訊」（對原始問題的事實說明，與過程無關）必須傳入以滿足 scope-matching。不加區分地「清空所有過程資訊」違反 scope-matching；不加區分地「保留所有辯論資訊」違反 IR。兩者缺一，設計者無法識別這個必要的二分類。

[independent-rederivation-principles × sparse-principles] Sparse-principles 的「是否需要此約束」評估，在 IR 上不能在個別結論層級應用——因為評估「此結論是否需要 IR」本身需要 IR 提供的資訊（結論是否是過程 artifact？）。Sparse 對 IR 的正確應用層級是 skill 設計層（「此 skill 的結論是否系統性地依賴多方辯論過程？」），而非執行層（「此次特定結論看起來是否需要驗證？」）。執行層的 sparse 應用讓 IR 在最需要時被跳過；設計層的 sparse 應用讓 IR 在結構上需要時被系統性地包含。

---

[asymmetric-termination-principles × intent-principles] AT 的非對稱授權只在審查方使用目標導向（而非清單導向）的終止標準時才是結構性安全的。Intent-principles 要求終止條件能回答「否」；AT 賦予審查方更高的覆蓋權重。兩者共同要求：設計使用 AT 的 skill 時，審查方的終止標準必須先通過 intent-principles 驗收（能回答「否」的目標導向標準），而非只設計「雙方均同意」的對稱性要求。若審查方的標準本身是清單導向，AT 的非對稱性將清單型延伸的優先級放大到比目標型終止更高——這不是 AT 提供的保護，而是 AT 放大了 intent 失效。

[asymmetric-termination-principles × oracle-principles] AT 的非對稱覆蓋規則假設雙方均有獨立且充分的判斷作為依據——即不同意來自不同的有效視角，而非來自一方不確定。Oracle-principles 要求當 agent 結構性無法確定某判斷時，升格外部確認。兩者共同定義兩種不同意情境：真實分歧（雙方均有確定判斷，適用 AT 規則）vs. 不確定性不同意（一方或雙方不確定，應升格 user oracle 而非應用 AT）。未同時讀入兩者，「審查方說 continue」可能是真實判斷，也可能是「我不確定要 stop，所以繼續」——AT 對兩種情況應用相同規則，oracle-principles 要求不確定性情況被識別並升格。

[asymmetric-termination-principles × perspective-principles] AT 的代價非對稱論據（提前終止不可逆 > 多一輪有界代價）在特定視角下成立，而非對所有情境普遍成立。Perspective-principles 要求此視角假設被顯式宣告。使用 AT 的 skill 必須在設計時宣告其成立的前提視角（如：「在探索完整性優先於執行效率的情境下」），讓使用者能判斷當前任務情境是否滿足 AT 的適用前提，而非預設 AT 的代價非對稱論據普遍適用。

[asymmetric-termination-principles × rework-principles] AT 的非對稱覆蓋機制與 rework-principles 的外部信號觸發要求共同確定：審查方必須在架構上「外部於」執行方（結構性隔離），其 continue 信號才具備觸發延伸的合法性。同一 agent 或同一 coordinator 下的兩個內部判斷，即使一個扮演「審查」角色，其 continue 信號不構成 rework 定義的外部信號。AT + rework 共同要求：實現審查方時必須使用結構性獨立的 subagent（而非 coordinator 內部判斷），否則 AT 的延伸觸發違反 rework。

---

[scope-rejection-principles × oracle-principles] SR 的升格路徑（分類爭議無法內部解決時升格外部確認）要求此類情境在 skill 設計時被預先宣告為 user oracle gap。Oracle-principles 確立：oracle gap 必須在設計時宣告，不能在執行中臨時發現。兩者共同要求：任何使用挑戰/回應架構的 skill 必須在 oracle decl 中明確宣告「分類爭議升格」為 user oracle 觸發條件——SR 提供升格義務，oracle-principles 確立該義務在設計時的宣告形式。缺少 oracle 宣告，SR 的升格義務有法但無道。

[scope-rejection-principles × perspective-principles] SR 的挑戰方驗證機制假設挑戰方持有足夠獨立的視角以偵測不合法的分類。但當挑戰方與被挑戰方共享相同的範疇邊界視角假設時，驗證成為同質視角的循環確認，不是真正的獨立核查。Perspective-principles 要求範疇邊界定義（「什麼算框架層，什麼算執行層」）被顯式宣告為視角前提，而非內嵌為共識。SR 的驗證機制若沒有這個顯式視角前提，只能偵測到跨視角明顯錯誤的分類，無法偵測共享視角內部的分類偏誤。

[scope-rejection-principles × validation-principles] SR 的 classification_agreed 機制實現了 validation-principles 的正向驗收（有不合法分類時被捕捉）；但 validation-principles 的反向方向要求：確保 in-scope 挑戰不被錯誤地通過為 out-of-scope。SR 內部無法完全保證這個反向方向——當雙方共享視角偏誤時，錯誤分類會靜默通過。兩者共同定義 SR 的完整驗收：SR 機制本身覆蓋了過程內部的正向方向；反向方向的充分性需要外部視角驗收（user oracle），不能只依賴 classification_agreed 的形式存在。

---

[coordinator-purity-principles × independent-rederivation-principles] IR 需要 context 獨立性判斷（區分「過程污染型」vs.「問題澄清型」資訊）；CP 禁止 coordinator 執行此類內容判斷。兩者共同要求：IR 所需的 context 規格必須在 skill 設計時以常數形式預先確定（設計者的角色認知），不能交由 coordinator 在執行中動態判斷。Coordinator 的 IR 設置職責僅限於依照預先指定的 context 規格進行結構性路由，不得在執行中判斷「此資訊是否屬於過程污染」。

[coordinator-purity-principles × asymmetric-termination-principles] AT 的審查方覆蓋權威，依賴審查方接收到完整且正確的狀態資訊；CP 禁止 coordinator 在執行中評估狀態完整性（那是角色認知）。兩者共同要求：傳遞給審查方的狀態格式和完整性標準必須在 skill 設計時被預先指定為可驗證的結構性規格，讓 coordinator 能做「格式是否符合規格」的結構驗證（CP legal），而非「資訊是否足以判斷」的內容評估（CP illegal）。未預先指定狀態規格，AT 的覆蓋權威建立在 coordinator 無法合法保證的資訊完整性前提上。

[independent-rederivation-principles × asymmetric-termination-principles] AT 的延伸機制改變了 IR 的驗證對象（更多輪次的辯論產生更不同的結論，且可能更深度錨定）。兩者共同要求：使用 AT + IR 的 skill 必須在設計時明確指定 IR 的觸發點與 AT 的關係：IR 是否在 AT 延伸週期之外的固定點執行（AT 無法推遲 IR），或 IR 在 AT 終止後才執行（AT 可能改變 IR 驗證的結論版本）。未指定此關係，AT 和 IR 在同一 skill 中各自成立，但其交互作用不確定，可能讓 IR 驗證了一個 AT 意外延伸產生的更深度錨定版本。

[asymmetric-termination-principles × scope-rejection-principles] AT 的合法終止條件（雙方均同意 stop）和 SR 的未解決分類爭議升格義務，可以同時存在——此時兩個原則各自有效但指向不同的操作。正確的操作序列由兩者共同定義：SR 的分類爭議升格（或解決）是 AT 合法終止的前置條件；AT 不能被用來「終止過」未解決的 SR 爭議。使用 AT + SR 的 skill 必須在 completeness-termination 中明確：「雙方均同意 stop，且所有分類爭議均已解決或升格」才構成合法終止，不可將兩個條件分開判斷。

---

[stabilizer-principles × architecture-principles] WOP 的舊自我模型只有「SOP 步驟 vs WOP commits」兩格，把 commits 當成唯一的輸出穩定器；stabilizer-principles 加入第三格 navigation（對齊穩定器）。兩者同時成立才能看到：architecture 的 skill 四欄位（intent/oracle_decl/commits/edges）與 commit 架構類型（Sequential Chain / Output Property）只描述了結構穩定器這一半——一個對齊綁定的 skill（attune 型）的穩定機制不住在 commits 欄位裡，而住在「學來的指南針 + 朝目標錨貪婪推進」這個執行結構中。可觀察衝突：一個對齊綁定任務若被迫塞進 architecture 的 commits 架構設計流程，會產出形式合規但穩不住對齊的 skill——architecture 的設計掃描通過，輸出卻持續落在 averaging center 附近。stabilizer 補上的是：穩定器類型的選擇必須先於四欄位設計，且 navigation 型 skill 的「穩定器」不以 commits 欄位為唯一載體。

[stabilizer-principles × averaging-principles] averaging-principles 定義 averaging center 並給出推離它的一種機制——枚舉子空間、逐一深探；stabilizer-principles 指出推離 averaging center 的機制有兩種，navigation 是另一種（縮 grain 到 bare-agent 單元、朝目標錨貪婪走）。兩者同時成立才能看到：averaging 的「子空間枚舉」是結構穩定器（commits）那一側的反 averaging 手段，對全局受限任務有效；但對齊綁定任務的 averaging 失效不是「沒枚舉子空間」，而是「沒朝使用者的目標轉向、從訓練先驗自答」——對它強行套用子空間枚舉，是用錯穩定器。可觀察衝突：一個對齊綁定任務若以 averaging 的子空間枚舉作為唯一反 averaging 手段，輸出在每個子空間內都有深度卻整體偏離使用者要的方向（深而不對齊）。averaging 定義一種推離機制；stabilizer 定義機制有兩種、且須按任務綁定約束選對。

[stabilizer-principles × mechanism-derivability-principles] navigation 作為「第二種穩定器」是一個新引入的 WOP 機制，mechanism-derivability 的推導測試直接適用：navigation 的結構性不變量（朝開場錨定原始目標貪婪推進 + 不支撐就問 user）能否從 commits 機制完整推導？兩者同時成立才能看到：navigation 不可推導的核心是「對齊穩定」這個 commits 結構性提供不了的不變量——commits 鎖路徑無關的輸出屬性，但「持續朝使用者特定目標轉向」不是任何單一輸出屬性，而是一個局部、持續校準的過程不變量。可觀察衝突：若以為 navigation 可由 commits 推導（「指南針條目不就是 commits 嗎」），會把它折疊回 commits 而漏掉「貪婪 + 一次一單元 + user 校正迴圈」這層 commits 推導不出的執行結構——mechanism-derivability 的推導測試在此給出「不可推導 → 合法引入」的裁定，stabilizer 提供被測試的具體機制。

[stabilizer-principles × commit-principles] stabilizer-principles 的不變量 C 宣稱 navigation 的指南針條目本身是 commits（學來的、使用者特定的輸出屬性承諾，來源是觀察使用者而非設計者宣告）；commit-principles 的合法性測試（描述輸出屬性而非執行路徑、可觀察性測試）對這類「學來的 commit」同樣適用。兩者同時成立才能看到：指南針條目要成為合法 commit，必須通過同一個可觀察性測試——「這條使用者偏好能僅憑觀察輸出驗收嗎？」可觀察的偏好（如「函式命名用 snake_case」）是合法的學來 commit；判斷型偏好（如「程式碼要優雅」）若進指南針，是路徑型偽裝。可觀察衝突：一個 navigation skill 把判斷型使用者偏好當 commit 鎖入指南針，每單元自驗「是否優雅」——這正是 commit-principles 禁止的不可觀察承諾，且自驗是 theater。commit-principles 的可觀察性測試是指南針條目合法性的閘門；stabilizer 確立指南針條目屬於 commit 範疇、須過此閘。

[stabilizer-principles × intent-principles] navigation 朝「開場錨定的原始目標」貪婪推進，並以「原始目標（被指南針豐富後）是否達成」為終止；intent-principles 的「清單取代目標」失效在此有具體形態——指南針（學來的偏好集）可能膨脹成一份清單，逐條滿足即宣告完成，而原始目標被偏好清單取代。兩者同時成立才能看到：navigation 的指南針只能豐富目標、不能取代目標，且終止條件必須能在「指南針條目全滿足但原始目標未達成」時答「否」。可觀察衝突：一個 navigation 任務把每個指南針偏好都滿足了（命名對、格式對、風格對），但使用者最初要的功能根本沒做出來——指南針清單遍歷完成，原始目標未達成。intent 提供「否」必須可觸發的終止結構；stabilizer 指出 navigation 的指南針正是清單取代目標在對齊穩定器中的高發位置。

[stabilizer-principles × oracle-principles] stabilizer-principles 的 navigation「不支撐就問 user」與「結構健全交 tool-oracle 不問 user」是一組 oracle 分流；oracle-principles 提供分流的歸屬標準。兩者同時成立才能看到：穩定器選擇本身觸發兩種不同的 oracle。對齊綁定任務的變異「主要來自不知使用者要什麼」——這是 user-oracle，navigation 必須升格問；但「結構是否健全/完整」（需 commits 那半時）是 tool-oracle，由結構工具（coverage-wop / think-wop）清償，使用者重做一遍也答不了，不該問。可觀察衝突：一個 navigation skill 把「結構是否完整」也丟給 user 確認（user-oracle 誤用），或把「使用者要哪個方向」從訓練先驗自答（漏 user-oracle）——兩種都是穩定器與 oracle 域的錯配。oracle 劃哪個判斷歸誰；stabilizer 指出兩種穩定器恰好對應兩種 oracle 域（對齊→user，結構→tool），選錯穩定器會連帶錯配 oracle。

[stabilizer-principles × sparse-principles] stabilizer-principles 的不變量 B（不得把單一穩定器當萬用）在 sparse 框架下是可直接識別的不合法操作：對齊綁定任務硬鎖 commits，代價真實（持續校正迴圈、重且不穩），收益為零（commits 穩不了對齊，鎖再多輸出屬性也不對齊使用者目標）；反向同理，全局受限任務只用 navigation，代價真實（漏全局結構 warrant），收益為零（greedy 不保證全局不變量）。兩者同時成立才能看到：穩定器誤用不只是「選錯工具」，而是嵌入了一個 sparse 意義上的不合法約束——把不匹配任務綁定約束的穩定機制當成唯一手段，封閉了正確穩定器的探索空間。sparse 提供代價/收益框架；stabilizer 指出「單一穩定器萬用化」是這個框架在穩定器選擇層需要識別的失效形態。

[stabilizer-principles × applicability-principles] 穩定器選擇是 meta 層的路由判斷，applicability-principles 的核心失效（以可觀察的表面特徵代理任務性質）在此有具體形態：以任務外觀（「這看起來像要鎖結構」「這是程式碼任務」）代替任務性質（「此任務可貪婪走嗎」）來選穩定器。兩者同時成立才能看到：commits 被過度一般化成唯一穩定器，根源往往是表面特徵崩塌——commits 是 WOP 最顯眼的標誌，agent 直接抓它而不推論任務的綁定約束。可觀察衝突：一個對齊綁定任務僅因「它是 WOP 任務」就被路由到 commits 設計流程，而非問「可貪婪走嗎」。applicability 定義路由須以任務性質為準；stabilizer 提供穩定器路由的合法標準（綁定約束 / 貪婪可走性），並指出 commits 的顯眼性是表面特徵崩塌的高發誘因。

[stabilizer-principles × invariance-principles] invariance-principles 定義真正的 commit 不變量須對所有有效執行路徑成立（路徑無關）；stabilizer-principles 的 navigation 穩定器鎖的不是路徑無關的輸出屬性，而是「持續朝目標轉向」這個局部、過程性的對齊。兩者同時成立才能看到：路徑無關性是結構穩定器（commits）的識別標準，但不是 WOP 全部穩定機制的識別標準——navigation 是合法的 WOP 穩定器卻不產生路徑無關不變量。可觀察衝突：若以 invariance 的路徑無關測試作為「是否為合法 WOP 穩定機制」的唯一閘，navigation 會被誤判為非 WOP（它鎖的對齊屬性是路徑相關的、隨使用者目標而定的方向校準）。invariance 給出 commit 不變量的資格標準；stabilizer 限定該標準的適用範圍在結構穩定器側，對齊穩定器以「朝錨定目標的持續轉向」而非「路徑無關屬性」為穩定機制。

[stabilizer-principles × completeness-principles] stabilizer-principles 的不變量 B 指出 navigation 的 greedy 不保證全局完整性（無全局枚舉 → 漏覆蓋；只握壓縮前態 → 漏 all-pairs 一致；不能回頭 → foreclosure）；completeness-principles 的完整性強度分類在此給出精確語言——navigation 單獨產出的完整性上限是枚舉依賴型（局部貪婪、無全局窮舉保證），對齊綁定任務若需更強完整性（宣告依賴型 / 結構保證型）必須委派結構工具接入 commits 那半。兩者同時成立才能看到：穩定器選擇隱含了完整性強度上限的承諾，而這個上限隨穩定器而異。可觀察衝突：一個 navigation 任務宣告「已覆蓋完整」，但其完整性實為 greedy 的枚舉依賴型，使用者預設採最強假設 → 漏覆蓋未被察覺。completeness 提供強度語言與顯式化義務；stabilizer 指出 navigation 的結構完整性上限就是枚舉依賴型，需更強時必須切換或組合結構穩定器。

[stabilizer-principles × scope-matching-principles] navigation 的 grain = 一個 bare-agent 吃得下的單元，這是 context 範疇縮窄到「一次一個可貪婪走的單元」；scope-matching-principles 定義操作 context 範疇須匹配認知需求。兩者同時成立才能看到：穩定器選擇決定了 context 範疇規格——navigation 要求 per-unit 縮窄到 bare-agent grain（過大則貪婪走不動，過小則重組變串接），而 commits 的整體驗收要求加載全局 context。可觀察衝突：一個 navigation 任務若在每單元都加載全局 context（範疇過大），grain 被稀釋、貪婪推進退化為大 context 取平均；反之若結構穩定器的整體驗收只看單一 grain 的 context（範疇過小），漏掉跨單元的全局一致。scope-matching 定義範疇匹配義務；stabilizer 指出兩種穩定器各自隱含不同的 context 範疇規格（navigation：per-unit 縮窄；commits：整體加載），選對穩定器才知道該縮到多窄。

[stabilizer-principles × convergence-closure-principles] navigation 是 Iterator 型穩定器（一次一單元加法累積推進）；convergence-closure-principles 的收斂閉合要求與 navigation 的 greedy「不能回頭」在 foreclosure 點上正面相遇。兩者同時成立才能看到：navigation 的加法累積假設（後一單元不破壞前一單元的成果）必須顯式宣告並以 validation 加反向條件（若後單元與前單元矛盾 → 加法假設違反），否則 greedy 的不可回頭性會讓矛盾累積到無法閉合。可觀察衝突：一個 navigation 任務貪婪走到第 N 單元時發現與第 3 單元的決定矛盾，但 greedy 不能回頭、且未設加法假設的反向 validation → 收斂迴圈無法觸發、輸出帶著未解矛盾閉合。convergence-closure 定義收斂閉合與加法假設的顯式宣告義務；stabilizer 指出 navigation 正是 Iterator 型穩定器、其 greedy 不可回頭性使加法假設的反向驗證成為結構必要。

[stabilizer-principles × rework-principles] navigation 的校正由 user feedback（外部信號）觸發、不由 agent 自評觸發，且指南針只傳壓縮狀態（grain）不傳歷史——這正是 rework-principles 三條核心主張（外部信號觸發、傳壓縮狀態不傳歷史、每次迭代只收一個缺口）在對齊穩定器中的實例。兩者同時成立才能看到：navigation 的「一次一單元 + user 校正回流」不是隨意的執行選擇，而是 rework 結構的具體承載——每單元是一次迭代，user 校正是外部觸發信號，grain 是 commits 間傳遞的壓縮狀態。可觀察衝突：一個 navigation 任務若以 agent 自評（而非 user 外部信號）觸發單元間的修正，或在單元間傳遞完整歷史而非壓縮 grain，違反 rework 且讓 navigation 退化為自我循環的不收斂迴圈。rework 定義迭代結構標準；stabilizer 指出 navigation 是此標準在對齊穩定器側的完整實例化。

[stabilizer-principles × validation-principles] 穩定器各自的有效性需雙向驗收：commits 那半驗「結構是否成立」，navigation 那半驗「是否朝原始目標對齊」；validation-principles 要求任何機制須通過雙向驗收。兩者同時成立才能看到：對齊綁定任務需全局結構不變量、委派結構工具接入 commits 那半時，兩個穩定器各自的驗收方向不同——結構閘（可觀察 → 可同 agent 自驗）與對齊閘（判斷型 → 須交 user 外部審查，自驗是 theater）。可觀察衝突：一個組合穩定器的 skill 只驗收結構閘（正向：結構成立）而漏驗對齊閘的反向（這個結構成立的輸出是否仍偏離使用者目標），或反過來把對齊閘交給同一 agent 自驗 → 生產時的對齊盲點原封帶進自驗。validation 定義雙向驗收的形式；stabilizer 指出兩穩定器的驗收方向與驗收者（自驗 vs 外部）因穩定器類型而異，組合時兩個閘須各自雙向且驗收者正確。

[stabilizer-principles × ratchet-principles] navigation 的指南針是持久化狀態（intake 蒸餾寫入共享 store），更新指南針是一次覆蓋操作，ratchet-principles 的覆蓋合法性閘完全適用：新指南針必須明確優於舊指南針，且比對標準須在覆蓋前宣告。兩者同時成立才能看到：對齊穩定器的「學」這一半（intake → 指南針）本身受 ratchet 約束——新蒸餾出的偏好覆蓋舊偏好時，不得靜默移除舊偏好已提供的對齊保護。可觀察衝突：一次 intake 蒸餾把一條新使用者偏好寫入指南針，覆蓋了舊偏好但未比對 → 舊偏好對齊的某個方向被靜默丟失，後續 navigation 在該方向漂移而無人察覺。ratchet 定義持久化覆蓋的比對閘；stabilizer 指出 navigation 的指南針更新是 ratchet 適用的持久化覆蓋，對齊穩定器的可靠性依賴指南針更新通過 ratchet。

[stabilizer-principles × harness-principles] harness-principles 的「可推導 ≠ 會被推導」（封閉世界假設：lens 在 context ≠ agent 會自發套用，相關 principles 須顯式路由）在 navigation 穩定器中有具體形態：navigation per-unit 推進為保持輕量不重讀 lens，因此結構 commits 那半的 principles 若未在開場 per-task 路由一次並烤進 production-edge，就不會在執行中被套用。兩者同時成立才能看到：navigation 必須有兩層 lens 路由（design-time 烤死的固定 self-check edges + per-task 路由一次的 production edges），否則 harness 形同無用——穩定器選對了但相關透鏡沒被路由到使用點。可觀察衝突：一個 navigation 任務需要某條結構 principle，但因 per-unit 不重讀 lens、且開場未路由該 principle → 該透鏡在 context 中卻從未被套用，結構那半靜默失守。harness 定義 routing 必須在執行前發生；stabilizer 指出 navigation 的 per-unit 輕量性使「開場 per-task 路由一次」成為對齊穩定器套用結構透鏡的結構必要。

[stabilizer-principles × perspective-principles] 穩定器選擇的判據「此任務可貪婪走嗎」是視角依賴的判斷，perspective-principles 要求此視角假設顯式化。兩者同時成立才能看到：同一任務從不同 framing 看，貪婪可走性不同——把任務 framing 為「逐格填入」看起來可貪婪走（→ navigation），framing 為「保證全表 all-pairs 一致」看起來全局受限（→ commits）。若「可貪婪走」的判斷視角未顯式持有，穩定器選擇看似客觀的技術判斷，實為站位決定的結論。可觀察衝突：兩個 agent 對同一任務選了不同穩定器，各自都「對」，因為他們站在不同 framing 視角而彼此不可見 → 穩定器選擇分歧無法被識別與追溯。perspective 要求視角顯式化；stabilizer 指出「可貪婪走嗎」這個穩定器選擇樞紐本身是視角依賴的，必須顯式宣告 framing 視角才能讓穩定器選擇的合法性可被爭論。

[stabilizer-principles × abstraction-principles] 當對齊綁定任務硬鎖 commits 卻穩不住，常見的錯誤回應是在 skill edges 追加例外（「此情境 commits 驗收放寬」）——abstraction-principles 會把這診斷為抽象失效、要求尋找更一般性抽象。兩者同時成立才能看到：此處的正確回應不是「找一個同時涵蓋結構綁定與對齊綁定的更大抽象」，而是承認穩定機制有兩種並列、按任務綁定約束選——強行尋找一個涵蓋兩者的更大單一抽象，正是「把單一穩定器當萬用」的另一種形態。可觀察衝突：對齊綁定任務的 commits 失效，abstraction 的標準回應（找更大抽象把新案例納入現有 commits 框架）會把對齊問題塞回結構框架而仍不穩；stabilizer 的回應（換穩定器）才是正解。abstraction 定義「例外增殖 = 抽象失效、應找更大抽象」；stabilizer 標出一個邊界——當失效根源是穩定器類型錯配而非抽象不夠大時，正確回應是切換並列穩定器，不是擴大單一抽象。

[stabilizer-principles × deficiency-tracing-principles] navigation 的 greedy「不能回頭」（foreclosure）與 deficiency-tracing-principles 的「缺口須追溯到首次可能存在點並往上游修」在缺口出現於已封死上游時正面衝突。兩者同時成立才能看到：navigation 的貪婪推進若把某缺口的「首次可能存在點」留在已不可回頭的上游單元，deficiency-tracing 要求的上游修復路徑被 foreclosure 擋住——缺口只能在下游打補丁（局部繞），違反往上游修的義務。可觀察衝突：一個 navigation 任務在第 N 單元發現缺口源於第 2 單元的決定，deficiency-tracing 要求回第 2 單元修，但 greedy 不可回頭 → 只能在第 N 單元局部繞過，缺口的根源未被修復。deficiency-tracing 定義修復方向義務（往首次可能存在點）；stabilizer 指出 navigation 的 greedy 不可回頭性是此義務的結構性障礙——對齊綁定任務若預期會出現需上游修復的缺口，grain 切分必須讓首次可能存在點落在仍可回頭的範圍內，或委派結構穩定器預先鎖定全局約束。

[validation-principles × independent-rederivation-principles] 雙向驗收是必要不充分；一次驗收的牙齒還取決於驗收者相對生產者的結構獨立性。判斷型屬性（驗收需重做可能含同一盲點的認知，如「有無套用某原則／覆蓋是否完整／有無 averaging」）由生產者自身事後自驗時，生產時的盲點原封不動帶進自驗——形式上完成雙向、實質 theater。independent-rederivation 的「不持有過程歷史的獨立重推」正是此類判斷型屬性的有效驗收者：它讓反向驗收脫離生產者的封閉世界。兩者同時成立才能看到：validation 的反向方向對判斷型屬性無法由同一 agent 自填，必須由 IR 式結構獨立代理執行；只有可觀察屬性（不需重做認知即可驗）的反向自驗才有牙。缺此視角，validation 的雙向看似只要「自己也測反向」即足，實則對判斷型屬性的自測反向是空轉。

[coordinator-purity-principles × validation-principles] 判斷型屬性的有效驗收需結構獨立的驗收者（validation 牙齒的前提）；coordinator-purity 的 subagent 架構（角色以獨立 context 的 subagent 實現、coordinator 不代執行角色認知）正是提供此結構獨立性的機制。兩者同時成立才能看到：多角色架構中，一個角色產出的判斷型屬性，其反向驗收不能由同一角色自驗，必須交給結構獨立的另一 subagent（如 council 的 challenger 之於 executor）；且 coordinator 因不執行角色認知，本身也不能充當判斷型驗收者，只能路由給獨立角色。缺 validation 牙齒視角，subagent 獨立性看似只為防錨定；缺 coordinator-purity，validation 要求的「結構獨立驗收者」在多角色架構中沒有具體承載。

---

此 Harness 的 edge 覆蓋以主觀判斷「已無新的結構性交叉」作為終止條件（枚舉依賴型完整性）。本次 compile 新增 1 個 principle（stabilizer-principles），掃描 25 個新配對（1 新 × 25 既有；無新兩兩，因僅新增 1 個 principle）。產出 19 valid_edge 及 6 null_edge。例外子句掃描通過（全部 19 條命題無縮小適用範圍的限定語）。本次 6 個 null_edge：solidify-principles（Fixed Example 深度與穩定器選擇無可觀察結構衝突）、commit-structure-principles（七元素內部結構，stabilizer 職責邊界明示排除 commits 內部結構）、coordinator-purity-principles（navigation 非多角色協調架構）、scope-rejection-principles（挑戰/回應架構，與穩定器選擇無交叉）、asymmetric-termination-principles（navigation 終止為 user-oracle 目標錨，非推進/審查雙重機制）、independent-rederivation-principles（指南針來源是觀察使用者偏好，非多方辯論結論，IR 觸發條件不成立）。Ratchet 比較 N/A（25 個新配對均為初次建立，既有 edges 未重寫）。總 principles 數更新為 26，C(26,2)=325 配對。當前總計：231 條 valid edge，101 條 null edge，覆蓋 C(26,2)=325 配對（valid/null 計數以命題條目計，故總數＞配對數）。

後續定向增補（validation-teeth 升格）：validation-principles 新增「驗收的牙齒：可觀察性 + 驗收者獨立性」一節（判斷型屬性的同一-agent 自驗是 theater，需結構獨立驗收者）。此為 clause 加法（既有 validation 內容與 edges 未變、未重寫），定向新增 2 條既不存在的 edge：[validation × independent-rederivation]、[coordinator-purity × validation]。**此非對 validation × 全體的完整 re-scan**——完整 compile-wop re-scan 可能再surface 更多 edge（如 validation × averaging/completeness 的判斷型驗收面），列為已知限制，留待未來完整重編。

可能系統性遺漏的 edge 類型：需要三方 principles 才能表達的命題；高度不對稱的跨越結構；本次 validation-teeth 定向增補未做完整 re-scan 的 validation × 其餘配對。
