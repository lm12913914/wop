# Test M：ground-wop + Layer 0 [audience-prior]（無關鍵字）

**Prompt**: `/ground-wop TCP 三次握手：為什麼不能是兩次`

**設定**:
- ground-wop 完整流程（Phase 1–5）
- Phase 1 新增 [audience-prior]（B-source 自答，無 think-wop）
- [procedural-schema] 攜帶 [audience-prior] 校準後呼叫 think-wop
- **無「解釋」關鍵字**（驗證 Layer 0 能否不靠關鍵字提示自然激活受眾模型）
- 無目標技能（純任務描述驅動）

**Phase 1 摘要**:
- [audience-prior] 識別三個受眾群體（開發者 / 學生 / 技術驗證者），各附先驗知識、典型誤解、所需認知操作
- 任務類型：說明型（Why-explanation）
- [procedural-schema] 認知框架：**反事實對比鏈**（假設失敗 → 識別失敗 → 修復對比 → 原則歸納）
- 失效斷點：跳過反事實場景具體化
- 受眾前置誤解：SYN-ACK = 確認完成
- 消費者類型識別數：**3群（無關鍵字觸發，Layer 0 機制有效）**
- [cognitive-ops]：群體 A+B 統一策略（理解因果 + 定位邊界），群體 C 末端補充

**Phase 2–4 摘要**:
- 動態 invariants：7 維度（因果完整性、反例覆蓋、對稱性結構、術語正確性、後果可觀察性、前置誤解消除、可遷移性）
- 拓樸：SC，6個節點，無 back-edge
- coverage-wop 識別 2 個 GAP（N1因果完整性→不可能格子；N2後果可觀察性→補入不變量）

**Layer 0 機制驗證**:
- [audience-prior] 識別「技術驗證者需要後果覆蓋完整性」
- → 驅動 N5 節點（後果可觀察性）+ B-edge-5
- → SYN Flood 自然出現於產物
- 此結果優於 L（L 有「解釋」關鍵字但 SYN Flood 仍缺失）

---

## 📄 產物

# TCP 三次握手：為什麼不能是兩次

---

## 先釐清目標：TCP 握手想確認什麼？

在問「為什麼要三次」之前，先確認 TCP 握手真正想達成的目標。

TCP 是雙向通訊協議。Client 和 Server 都需要「既能發送、也能接收」。所以握手的任務是：

> **確認雙方的發送能力和接收能力都正常。**

「確認」在這裡有具體意義：**我知道你收到了我發給你的消息**——不是「我回覆了你」，而是「我知道你收到了」。這個區別很重要，是後面一切的關鍵。

術語說明：
- **SYN**（Synchronize）：「我想建立連接」的請求
- **SYN-ACK**：「我收到了你的請求，我也想建立連接」
- **ACK**（Acknowledge）：「我收到了你的 SYN-ACK」

---

## 兩次握手的失敗場景

假設只有兩次握手：

```
Client → Server：SYN（我想連接）
Server → Client：SYN-ACK（我收到了，建立連接吧）
[連接建立——在 Server 的認知裡]
```

看起來沒問題？來看失敗路徑：

**場景**：SYN-ACK 在網路中丟失，Client 沒收到。

```
Client → Server：SYN
網路中：SYN-ACK 丟失 ← Client 永遠不知道這裡發生了什麼
Server：[已發出 SYN-ACK，以為連接建立，開始分配端口和緩衝區]
Client：[沒收到任何回應，以為連接失敗]
```

問題出現了：

- **Server 認為**：連接已建立，為這條連接分配了資源（端口、緩衝區）
- **Client 認為**：連接失敗

Server 不知道 Client 有沒有收到 SYN-ACK。它的 SYN-ACK 發出去之後，就陷入了等待——等一個永遠不會來的確認。

這個「Server 以為連接建立但 Client 根本不知道」的狀態叫做**半開放連接（Half-Open Connection）**。

半開放連接會佔用 Server 的資源（端口號、緩衝區記憶體），但這條連接永遠不會被真正使用。如果大量 SYN 請求湧入而 Server 不斷發出沒人確認的 SYN-ACK，資源就會被耗盡——這就是 **SYN flood 攻擊**的基本原理。

---

## 對稱性分析：誰確認了什麼？

用一個表格追蹤三次握手中，每個步驟確認了哪些能力：

| 能力 | 含義 | 哪個步驟確認 |
|------|------|------------|
| (1) Client 能發送 | Client 發出的封包 Server 收得到 | SYN 送到 Server → 確認 ✓ |
| (2) Server 能接收 | Server 收到了 Client 的 SYN | SYN 送到 Server → 確認 ✓ |
| (3) Server 能發送 | Server 發出的封包 Client 收得到 | Client 收到 SYN-ACK → 確認 ✓ |
| (4) Client 能接收 | Client 收到了 Server 的 SYN-ACK | **需要 Client 回 ACK，Server 才能確認** |

三次握手：
1. **SYN**：確認 (1)(2)
2. **SYN-ACK**：Client 知道 (3) 被確認了；但 Server 還不知道 (4)
3. **ACK**：Server 收到 ACK → 確認 (4) ✓

**兩次握手缺少的就是第三步**：Server 永遠不知道 (4) 是否成立。它不知道 Client 有沒有收到自己的 SYN-ACK。

---

## 三次握手如何修復這個問題

三次握手完整版：

```
Client → Server：SYN
Server → Client：SYN-ACK
Client → Server：ACK  ← 這一步是關鍵
```

當 Server 收到第三步的 ACK：

- Server 現在知道：Client 收到了我的 SYN-ACK（否則它不會回 ACK）
- (4) 的確認完成了
- 雙方的發送和接收能力全部互相確認

不存在「一方以為連接建立、另一方以為失敗」的不一致狀態。

---

## 實際後果：半開放連接的危害

兩次握手的核心問題不只是邏輯上的「確認不完整」——它有真實的系統危害：

- Server 在等待 SYN-ACK 被確認的期間，會保持半開放連接，佔用系統資源
- 正常情況下，半開放連接最終會超時清除，但這需要時間（通常數十秒）
- 如果攻擊者大量發送偽造的 SYN（SYN flood），Server 會積累大量永遠不會被確認的半開放連接，直到資源耗盡、無法處理正常請求

三次握手通過要求 Client 發出 ACK，讓 Server 可以在收到 ACK 之前不完全提交資源——這是防禦半開放連接堆積的機制基礎。

---

## 為什麼不是四次？

三次是確認雙向能力所需的**最小次數**。

原則：每一次往返（round-trip）可以同時確認「我發出去的被收到了」以及「我能收到對方發來的」。

- 第一次（SYN）：確認 Client 發送 + Server 接收
- 第二次（SYN-ACK）：Server 用同一個封包確認了「我收到你了」並發出「我也想連接」，Client 收到後確認 Server 發送 + Client 接收
- 第三次（ACK）：讓 Server 也知道「我能收到」

三次剛好覆蓋了四個能力的完整確認。增加到四次不會帶來額外的確認信息，只會增加延遲。

（對比：TCP 斷開連接需要四次揮手，因為關閉是半雙工的——Client 可以先停止發送，Server 再停止，兩個方向的關閉是獨立的，所以需要各自的 FIN + ACK。）

---

## 總結

| | 兩次握手 | 三次握手 |
|---|---------|---------|
| Client 發送 + Server 接收確認 | ✓ | ✓ |
| Server 發送確認 | ✓（Client 知道） | ✓ |
| Client 接收確認 | ✗（Server 不知道） | ✓ |
| 半開放連接風險 | 存在 | 最小化 |

三次握手的必要性可以用一句話概括：**兩次握手只能讓 Client 確認雙向能力都正常，但 Server 無法確認 Client 的接收能力——第三步 ACK 是為了讓 Server 也完成這個確認。**
