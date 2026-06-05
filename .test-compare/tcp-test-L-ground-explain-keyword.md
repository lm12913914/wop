# Test L：ground-wop + 明確「解釋」關鍵字 + think-wop procedural-schema

**Prompt**: `/ground-wop 解釋 TCP 三次握手：為什麼不能是兩次`

**設定**:
- ground-wop 完整流程（Phase 1–5）
- Phase 1 新增 [procedural-schema] 激活（think-wop 呼叫：方法空間探索）
- Phase 5 條件式 📄 產物邊界（說明型任務 → 啟動）
- 無目標技能（純任務描述驅動）

**Phase 1 摘要**:
- 任務類型：必要性論證說明型
- [procedural-schema] 方法空間：反例法、對稱性論證、狀態機分析、資訊論視角
- Domain 風險：類比誤導、確認層次混淆、誤以為只是省一步
- 消費者類型：**兩種**（初學者 + 開發者）← 因「解釋」關鍵字觸發
- [cognitive-ops]：初學者→直覺場景辨識+反例理解；開發者→對稱性論證評估+充分性確認

**Phase 2–4 摘要**:
- 動態 invariants：6 維度（問題動機、失效反例、修復機制、對稱性、充分性、ISN同步）
- 拓樸：SC，6個節點，無 back-edge
- coverage-wop 識別 3 個 GAP（domain 風險處理、初學者直覺路徑、對稱性 partial）→ 全部以執行約束解決，不補新節點

---

## 📄 產物

---

# TCP 三次握手：為什麼不能是兩次

---

## 一、為什麼需要握手？

TCP 的設計目標是在不可靠的網路上建立**可靠的雙向通道**。在 client 與 server 開始傳輸資料之前，雙方都不知道：

- 對方是否還活著（網路可達？）
- 對方是否準備好接收資料（port 在監聽？）
- **自己送出去的訊號，對方是否真的能收到**

最後一點最關鍵，也是三次握手存在的核心理由。

---

## 二、兩次握手為什麼不夠？

先看兩次握手的流程：

```
Client  ──SYN──►  Server
Client  ◄──SYN-ACK──  Server
（雙方各自進入 ESTABLISHED）
```

**問題：server 在第二步就進入 ESTABLISHED，但此時它不知道 client 是否收到了 SYN-ACK。**

### 具體失效場景：過期的 SYN

1. Client 發出一個 SYN（假設序號 x），但因網路嚴重延遲，這個封包在網路中滯留了很久
2. Client 逾時重傳，建立了新連線（或直接放棄）
3. 舊的 SYN 封包延遲到達 server
4. Server 誤以為這是新的連線請求，回傳 SYN-ACK
5. **兩次握手的問題：** server 立刻進入 ESTABLISHED，開始等待 client 的資料
6. 但 client 根本不認識這個連線（它已經是舊的了），不會送來任何資料
7. **結果：server 白白佔用資源等待，直到逾時**

### 確認不對稱的本質

兩次握手後：
- ✅ Server 確認「client 能發出訊號」（因為 server 收到了 SYN）
- ✅ Client 確認「server 能收到訊號且能回應」（因為 client 收到了 SYN-ACK）
- ❌ **Server 無法確認「client 能收到 server 的訊號」**

這個不對稱就是兩次握手的根本缺陷。

---

## 三、第三次握手如何修復問題

加入第三步之後：

```
Client  ──SYN──►  Server
Client  ◄──SYN-ACK──  Server
Client  ──ACK──►  Server   ← 關鍵
（雙方均進入 ESTABLISHED）
```

**ACK 的語義：** "我（client）收到了你（server）的 SYN-ACK，我們可以通訊了。"

Server 只有在收到這個 ACK 之後，才進入 ESTABLISHED 狀態。

### 回到失效場景：過期 SYN 的處理

- 舊 SYN 到達 → server 發出 SYN-ACK
- Client 看到這個 SYN-ACK 後認出「這不是我發起的連線」→ **不發送 ACK，或發送 RST**
- Server 沒有收到 ACK → 不進入 ESTABLISHED → **不佔用資源**

問題解決。

---

## 四、對稱性論證：四個確認，三個訊息

雙向通道建立，雙方各自需要確認兩件事：

| 誰需要確認 | 確認事項 | 由哪個訊息完成 |
|-----------|---------|-------------|
| Server | Client 能發出訊號 | SYN（第1步）到達 server |
| Client | Server 能收到訊號且能回應 | SYN-ACK（第2步）到達 client |
| Server | Client 能收到 server 的訊號 | ACK（第3步）到達 server |
| Client | （已在第2步同時確認） | — |

**第三個訊息同時承載兩個語義：**
1. "我收到了你的 SYN-ACK"（完成 server 的第二個確認）
2. "我們的雙向通道已建立"（宣告雙方可以開始通訊了）

四個確認事項，三個訊息恰好完成，且第三個訊息的「效率」來自它同時完成最後一個確認與開始宣告。

---

## 五、為什麼三次夠了，不需要四次？

在 server 收到第三個 ACK 後：

| 確認事項 | 狀態 |
|---------|------|
| Client 能發送 | ✓ |
| Server 能接收 | ✓ |
| Server 能發送 | ✓ |
| Client 能接收 | ✓ |

四個確認事項全部滿足。

若再加第四次（server 再確認 ACK 收到）：
- Server 確認什麼？「我收到了你說你收到了我的回應」——這沒有新增任何未確認的事項
- 確認鏈會無限延伸：理論上任何一方都能再確認對方的確認，但這不增加通道可靠性

**第三次 ACK 丟失的情況：**
- Server 逾時後重傳 SYN-ACK
- Client 再次發送 ACK
- 這是 TCP 的重傳容錯機制在發揮作用，而非需要第四次握手

**結論：三次握手是達成雙向通道建立的資訊理論最小值。**

---

## 六、附：ISN 序號同步（三次握手的附帶功能）

三次握手除了確認雙向可達性，同時完成了**初始序號（ISN）的雙向同步**：

- **SYN**：client 宣告自己的初始序號 `seq=x`
- **SYN-ACK**：server 確認 `ack=x+1`，並宣告自己的初始序號 `seq=y`
- **ACK**：client 確認 `ack=y+1`

序號用於 TCP 流的排序與去重。ISN 隨機化（而非從 0 開始）避免舊連線的遲到封包被新連線誤收。

三次握手的設計使得雙向確認與雙向 ISN 同步在相同訊息數內同時完成，這也是為什麼這個數字（3）是最優的，而非偶然。

---

**總結一句話：兩次握手讓 server 在無法確認 client 接收能力的情況下建立連線，三次握手以最少的訊息數完成了雙向確認的四個必要事項。**
