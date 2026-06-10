---
name: stabilizer-principles
description: >
  定義 WOP 把輸出推離 averaging center 的穩定機制，及穩定器選擇的合法性標準。
  供所有需要判斷「某任務該用哪種輸出穩定器」的工具參照。
---

# stabilizer-principles

定義 WOP 把輸出推離 averaging center 的穩定機制，及穩定器選擇的合法性標準。

## 核心：兩種輸出穩定器

任務空間 P 存在 averaging center（各維度取訓練分佈中間值的平庸區）。把輸出推離它的穩定機制有兩種，皆為 WOP：

- **commits（結構穩定器）**：宣告輸出必須具備的、路徑無關的屬性，把平庸區設為非法。作用於整體（宣告 + 約束所有生產 + 對整體驗收）。
- **navigation（對齊穩定器）**：朝開場錨定的原始目標、在學來的指南針下一次一個 bare-agent 單元貪婪推進，不支撐就問 user。作用於局部 + 持續校準。

## 核心不變量 A：穩定器選擇必須匹配任務的綁定約束

- 結構綁定（全局受限 / 需 warrant / 貪婪會走進死巷）→ commits。
- 對齊綁定（可貪婪導航 / 變異主要來自不知使用者要什麼）→ navigation。

判據：此任務可貪婪走嗎？

## 核心不變量 B：不得把單一穩定器當萬用

- commits 當萬用 → 對齊綁定任務不穩：commits 穩結構、穩不了對齊。
- navigation 當萬用 → 全局受限任務漏結構 warrant：greedy 不保證全局不變量（無全局枚舉 → 漏覆蓋；只握壓縮前態 → 漏 all-pairs 一致；不能回頭 → foreclosure；局部最優 ≠ 全局可行）。

## 核心不變量 C：兩穩定器本體統一、可組合

navigation 的指南針條目本身是 commits（學來的、使用者特定的輸出屬性承諾，來源是觀察使用者而非設計者宣告），可與設計者宣告的 commits 以 AND 組合；對齊綁定任務需全局結構不變量時，navigation 委派結構工具（coverage-wop / think-wop）接入 commits 那半。

## 失效條件

本 principles 宣稱防止「把單一穩定器過度一般化」。失效信號：

- 結構綁定任務只用 navigation → 對齊住了但結構破。
- 對齊綁定任務硬鎖 commits → 重且仍不穩（持續校正迴圈）。

## 職責邊界

不涵蓋：

- commits 內部結構（commit-principles / commit-structure-principles）。
- navigation 執行細節（attune-wop skill）。
- 「任務是否可貪婪導航」的判定方法（領域知識）。
