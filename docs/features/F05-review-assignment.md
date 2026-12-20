# F05 驗收分配

**目的**：清楚查看及調整教案與驗收者的對應，避免漏分、重分或把任務分給不具資格者。

## F01 聯動（Confirmed，僅列明範圍）

新期不複製舊成員與舊驗收分配；組長使用團本身分，團本不是新的教學家別。這不賦予組長驗收者角色，也不解決每份人數／同家限制／既有指派處置。時程完整是驗收操作的準備門檻，未新增「全部已分配」才開放的檢查；分配頁的具體截止／發布規則仍依本功能 Open。 來源：[F01-R3–R20](F01-cycle-management.md)；團本見 [F02-R13](F02-member-management.md)。其餘仍保留以下 Baseline/Open。

## F07 聯動（依規則分別標狀態）

初驗補驗輪有自己的分配與手動發布，沿用初驗的分配方式；第 1 輪的分配不變。原型的自動分配不沿用第 1 輪驗收者（F07-P5，Open）。補送總驗後使用「調整」加派，是可觀察候選行為，並非 F07-R13 已確認的發布／加派政策；需要第 2 步另確認（DQ-014）。 來源：[F07](F07-revision-and-rereview.md)。其餘人數、同家限制等仍依本功能 Baseline/Open。

## 規則

| ID | 規則 | 狀態/來源 |
|---|---|---|
| F05-R1 | 驗收分配提供「教案」與「人」兩種檢視 | Baseline · US-12 / SRC-US-01 |
| F05-R2 | 可編輯驗收分配 | Baseline · US-13 標題；細節未取得 |
| F05-R3 | 沒有本期角色者不能參與驗收流程 | Confirmed · F02-R7 |
| F05-R4 | 負載限制、自驗限制、家別限制與多人驗收 | Open |
| F05-R5 | v15 change log：每份固定 2 位；本人/同家不可驗；可單筆、批次與自動補齊；總驗優先沿用初驗驗收者 | Baseline · SRC-CHANGELOG-V15，其中人數與優先沿用仍列有待確認內容 |
| F05-R6 | HTML 註解：本人不能驗收為硬性，同家只警告可指派；自動分配仍避開同家 | Conflicting executable Baseline · SRC-PROT-1123 |
| F05-R7 | 初始 Milestone：Reviewer A/B，不得指派自己家、無有效角色或跨期者；取消後舊指派失效 | Historical Baseline · SRC-MILESTONE-INITIAL |

## Functional flow（proposal）

目前期別 → 切換教案/人檢視 → 找未分配/負載異常 → 編輯 → 預覽衝突與影響 → 儲存。兩種檢視必須反映同一份 assignment 資料。

## States / edge cases

未分配、多人、驗收者失去角色、教案撤回、批次變更、部分失敗、同時編輯。狀態名稱與允許動作皆 Open。

## Acceptance examples

- 兩種檢視對同一 assignment 的數量與內容一致。
- 已無本期角色的人不出現在可新增驗收者清單。
- 儲存前能看見變更範圍；失敗不假裝全部成功。

## Open decisions

`DQ-010` 同家限制；每份固定 2 人或至少 1 人/無上限；分配演算法與公平定義；總驗沿用；何時鎖定；改派歷史與通知。

[DQ-005](../collaboration/decision-queue.md#dq-005) 為 `Open`。F05-R3 可用於驗證失去本期最後角色後的新指派資格。既有指派與已完成紀錄的處置另待決策。
