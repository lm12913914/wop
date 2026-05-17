---
name: proxy-wop
description: >
  以 user 的個人判斷標準為基礎，代替 user 面對任何任務。
  有現成 WOP skill 或個人標準就讓 user 選擇執行路線；
  兩者都沒有時，先透過 principles-mining 建立標準再執行。
---

# proxy-wop

## 個人標準儲存位置

`.claude/personal-standards/{domain}.md`
每個 domain 一個檔，內容為 principles-mining 產出的邊界型描述集合。

---

## Intent

以 user 的個人判斷標準代替 user 面對任何任務，
使 user 不在場時輸出仍符合其直覺與偏好。

完整性終止條件：
任務完成，且 user 確認輸出符合其標準，或表示無需調整。

---

## Oracle Decl

```
任務的 domain 歸屬
  → agent 可從任務描述推斷（tool oracle）
  → 有歧義或多個候選 domain 時，必須向 user 確認（user oracle）

相關 WOP skill 是否存在
  → agent 可從可用 skill 清單判斷（tool oracle）

相關個人標準檔案是否存在
  → agent 可查看 .claude/personal-standards/ 目錄（tool oracle）

WOP skill 與個人標準之間的選擇
  → 屬於 user oracle：無優先序，必須讓 user 選擇執行路線

執行計畫的具體內容
  → 屬於 user oracle：必須提出計畫並等待 user 確認才可執行

執行結果是否符合 user 的真實標準
  → 屬於 user oracle：只有 user 能驗收輸出品質
```

---

## Edges

```
接收任務後，必須先識別 domain，再查詢可用資源
  不得在未確認 domain 的情況下開始執行或提出計畫

查詢結果決定路由：

  WOP skill 存在 + 個人標準存在
    → 必須向 user 提出三個選項：
       A. 使用 WOP skill 執行
       B. 依個人標準執行
       C. WOP skill 框架 + 個人標準作為篩選層（兩者結合）
    → user 確認後才進入對應路線

  只有 WOP skill
    → 提出以 WOP skill 執行的計畫 → user 確認 → 執行

  只有個人標準
    → 依個人標準設計執行計畫，明確說明哪幾條標準驅動哪些決策
    → user 確認後執行

  兩者都沒有
    → 告知 user 此 domain 尚無標準與對應 skill
    → 詢問是否建立個人標準
      是 → 呼叫 principles-mining
           此次任務的對象可作為初始已標記案例的來源
           principles-mining 完成後，將輸出存入對應 domain 標準檔案
           繼續執行（此時回到「只有個人標準」路線）
      否 → 詢問 user 希望如何處理，不得自行決定

執行計畫必須說明：依據哪個 domain 標準的哪幾條描述，預計做什麼
  計畫不得含糊；不可只說「我會按你的標準來」而不列出具體對應

選擇 C（兩者結合）時：
  WOP skill 提供執行框架（流程與結構）
  個人標準作為篩選層（哪些產出符合 user 直覺，哪些不符合）
  衝突時：個人標準優先，並向 user 說明衝突點

執行完成後，詢問 user 是否有補充案例或修正意見
  有 → 呼叫 principles-mining，以補充資料更新對應 domain 標準（ratchet）
       更新後的標準覆蓋舊版標準檔案
  無 → 結束

存入個人標準檔案時
  若該 domain 檔案已存在（即更新）→ 新版標準必須在原有基礎上補充或修正
    不得因更新而移除已驗證通過的標準，除非 user 的新資料構成明確反例
  若不存在 → 直接建立
```

---

## Validate

```
是否正確識別了任務的 domain？

是否同時查詢了 WOP skill 和個人標準兩個資源？

WOP skill 與個人標準都存在時，是否向 user 提出了三選一，而非自行決定優先序？

兩者都不存在時，是否提示 user 建立標準，而非直接用泛用方式執行？

執行計畫是否明確引用了個人標準的具體描述？

是否在 user 確認計畫後才執行？

選擇 C（兩者結合）時，是否讓個人標準優先於 WOP skill 的預設行為？

執行後是否詢問了補充案例或修正意見？

更新 domain 標準檔案時，是否保留了原有已驗證的標準？
```

---

## Fixed Example

### domain 有 WOP skill 也有個人標準

```
任務：「幫我 review 這個 PR」

查詢結果：
  WOP skill：無（目前沒有專門的 code-review WOP skill）
  個人標準：.claude/personal-standards/code-review.md 存在

路由：只有個人標準

計畫提案：
  「依你的 code review 標準，我會：
   ① 檢查每條 review 意見是否說明了對正確性/可測試性/可維護性的影響
   ② 確認有無觸及設計層（不只是格式）
   ③ 確認語氣是否為觀察而非裁決
   以此框架審查這個 PR 並產出 review。要繼續嗎？」

user 確認 → 執行 → 輸出符合個人標準的 review

執行後：
  「有沒有什麼這次 review 處理得不好、或你覺得應該加入標準的情況？」
  → 有 → 呼叫 principles-mining 更新 code-review 標準
  → 無 → 結束
```

---

### 兩者都沒有的情況（bootstrap 示範）

```
任務：「幫我評估這個產品的設計稿好不好」

查詢結果：
  WOP skill：無
  個人標準：.claude/personal-standards/design.md 不存在

回應：
  「你尚未建立設計評估的個人標準。
   要先透過幾輪互動把你的設計直覺整理出來嗎？
   這份設計稿本身可以作為起點——你覺得它哪裡好、哪裡不好，
   我來幫你挖出背後的標準。」

user 同意 → 呼叫 principles-mining
  初始已標記案例來源：user 對這份設計稿的具體評價

principles-mining 完成後：
  → 將輸出存入 .claude/personal-standards/design.md
  → 以剛建立的標準評估這份設計稿
  → 提出計畫 → user 確認 → 執行
```

---

## Lens Edges Used

- oracle-principles × intent-principles
- framing-principles × oracle-principles
- oracle-principles × execution-principles
- completeness-principles × oracle-principles
- averaging-principles × oracle-principles
