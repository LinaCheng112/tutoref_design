# Example change package：F02 移除最後角色

> 這是格式與討論範例，不代表 Open 內容已確認。

- **Change ID**：`F02-role-removal-v1`
- **狀態**：proposal
- **範圍**：單一成員編輯中移除本期最後一個角色；不含批次操作、帳號停用、跨期歷史。

## 1. Why / scope

已 Confirmed「中途退團以移除角色處理；沒有角色不能參與驗收流程」。目前缺少既有未完成驗收分配如何處理，若直接實作可能留下無人負責工作。

## 2. Confirmed change

- 中途退團以移除本期角色處理。最後角色移除成功後，該成員不能參與本期驗收，也不能被新增為本期驗收者。`DEC-001`

## 3. Prototype proposal

從 [working copy 說明](../../prototype/working/F02-role-removal-v1/CHANGE.md) 開始。A 情境可用文字或 working prototype 示範已確認路徑。B 情境可用提案畫面顯示未完成指派的數量及候選處置，實際儲存與分配變更等 DQ-005 定案後再設計與驗收。

## 4. Data & edge cases

- A 的測試資料沒有既有指派或名下教案，可單獨驗證移除角色後的新指派資格。
- B 的測試資料有未完成指派。候選處置見 [DQ-005](../collaboration/decision-queue.md#dq-005)，狀態為 `Open`。
- 名下教案、既有指派及已完成紀錄的處置仍待確認。帳號狀態及歷史資料的保存與可見性也不列入這次驗收。
- 儲存部分失敗：角色與分配不可落在不一致狀態。

## 5. Acceptance

- [S02-04A](../validation/scenario-matrix.md) / [TC-F02-04A](../validation/test-cases.md#tc-f02-04a--移除最後角色後不可再分配)：驗證移除角色前後的新指派資格。
- [S02-04B](../validation/scenario-matrix.md) / [TC-F02-04B](../validation/test-cases.md#tc-f02-04b--移除角色但仍有未完成分配)：設計走查可先做，產品驗收記為 `Blocked · DQ-005`。
- `TC-G-ERROR-01`：失敗時保留原狀並提供下一步。

## 6. Open / handoff

- **Blocking**：`DQ-005` 既有教案與未完成分配。
- **Non-blocking**：帳號狀態名稱、跨期報表樣式。
- 來源：`SRC-US-01`、`DEC-001`、F02、F05、GR-03。
