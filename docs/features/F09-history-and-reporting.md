# F09 歷史與報表

**目的**：查詢跨期的成員與驗收歷史，支援追蹤與決策，同時避免把「UI 不顯示」誤當「資料不存在」。

## F01 聯動（Confirmed，僅列明範圍）

舊期時程、成員與驗收紀錄暫不提供 UI 回看，不得在新流程安排選回舊期；教案檢索與收藏保留。過期舊頁面不能寫入。公開歸檔 script 仍在本輪使用流程之外，不宣稱已實作。 來源：[F01-R3–R20](F01-cycle-management.md)；團本見 [F02-R13](F02-member-management.md)。其餘仍保留以下 Baseline/Open。

## F07 歷史與邊界（Confirmed · DEC-F07-02）

初驗補驗可手動再開多輪；每輪送件快照、標準參照、分配、回饋、結果、公告獨立保留。這不增加跨期回看 UI，也不更改 F01 舊期隱藏規則。總驗已公告後不再收本輪補送；後續總驗更正／補驗與公開歸檔撤回留 M4 Open。來源：[SRC-F07-DECISIONS-20261220](../sources/F07-decisions-20261220.md) 第 9、11–13、18 題。

## 規則

| ID | 規則 | 狀態/來源 |
|---|---|---|
| F09-R1 | 成員詳細資料顯示期別、家別、角色歷史；同期多家分多筆 | Baseline · SRC-US-01 |
| F09-R2 | 開期保存全部舊資料，舊時程／成員／驗收紀錄暫不顯示、不可切回；公開教案檢索與收藏不受影響 | Confirmed · SRC-F01-REVIEW；[F01](F01-cycle-management.md) |
| F09-R3 | 報表、匯出、保存期間、個資與稽核 | Open |
| F09-R4 | v15 教案檢索只收歷屆與本期總驗通過且已公告教案；支援搜尋/篩選/收藏/優良標記 | Baseline · SRC-CHANGELOG-V15 |
| F09-R5 | 初始 Milestone：最終歸檔版優先，否則用最後正式總驗快照；NAS 以 checksum/批次安全重試；archive/publish 與驗收結果分離 | Historical Baseline · SRC-MILESTONE-INITIAL |

## Functional flow

目前舊期驗收管理 UI 不開放；公開教案檢索與收藏仍可使用（Confirmed · F01）。未來歷史報表的候選流程：選資料範圍 → 搜尋／篩選 → 看明細 → 視權限匯出；此為 proposal。

## States / edge cases

沒有歷史、資料已封存、資料缺漏、跨期同名、同期多家、權限不足、匯出大量資料。來源資料缺失時要顯示未知，不以 0 取代。

## Acceptance examples

- 成員歷史底層能區分每一期及同期不同家別；舊期 UI 暫不開放，F09-R1 為歷史 baseline。
- UI 隱藏與資料刪除是兩種明確不同的規則。
- 報表計數口徑有來源，可追到明細。

## Open decisions

舊驗收歷史日後的回看設計、檢索收錄細節、公開/archive 定義、是否實作 NAS 流程、最終版來源、可見角色、匯出、個資、稽核、數字定義。
