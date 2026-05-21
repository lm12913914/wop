# 個人 Lens（自動產出，請勿手動編輯）

產出時間：2026-05-18；增量更新：2026-05-21（V–GG、GG3 精化、D4、HH1-3 新增；II–LL 新增後重掃描，所有 pair 維持 null_edge）
來源：compile-taste-wop

---

## Domain 路由表

### novel（小說品質標準）

**載入規則：**

| 任務特徵 | 載入檔案 |
|----------|----------|
| 任何小說相關評估或創作 | `novel/shared.md`（必載） |
| 文學性修仙風格（人物弧線、情感、詩意敘事） | `novel/shared.md` + `novel/文學性修仙.md` |
| 系統流爽文風格（系統選擇、爽點機制、信息差） | `novel/shared.md` + `novel/系統流爽文.md` |
| 風格未明確指定 | `novel/shared.md` + 詢問 user 確認風格後載入對應檔案 |

**風格識別線索：**
- 文學性修仙：強調人物成長、情感轉折、意象語言、師徒/兄弟情誼
- 系統流爽文：強調主角碾壓、系統數字、信息差笑點、決策透明

---

## Cross-Proposition 總表

本次 compile 所有 domain pair 均為 null edge，無跨 domain 命題。

| Pair | Edge 類型 | 說明 |
|------|-----------|------|
| 文學性修仙 × 系統流爽文 | null | 共同邊界已提取至 shared.md（S1、S2）；shared 本身即跨風格 layer |
| shared × 文學性修仙 | null | 結構性父子關係（S1=E1, S2=D2+C4），非獨立跨 domain 命題 |
| shared × 系統流爽文 | null | 結構性父子關係（S1=E4, S2=B2 暗含），非獨立跨 domain 命題 |

---

## WOP 候選掃描結果

S1、S2 均已掃描，均非 WOP 候選（domain-specific 跨風格標準，非結構性判斷模式）。
