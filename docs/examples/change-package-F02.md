# Example change package：F02 移除最後角色

> 這是格式與討論範例，不代表 Open 內容已確認。

- **Change ID**：`F02-role-removal-v1`
- **狀態**：proposal
- **範圍**：單一成員編輯中移除本期最後一個角色；不含批次操作、帳號停用、跨期歷史。

## 1. Why / scope

已 Confirmed「中途退團以移除角色處理；沒有角色不能參與驗收流程」。目前缺少既有未完成驗收分配如何處理，若直接實作可能留下無人負責工作。

## 2. Confirmed change

- 最後角色移除成功後，該成員不可再被新增為本期驗收者。`DEC-001`
- 姓名/歷史不因移除角色而刪除。後半句僅為安全 proposal，仍需確認保存規則。

## 3. Prototype proposal

在 `prototype/working/F02-role-removal-v1/` 呈現：編輯成員 → 移除最後角色 → 若有未完成分配則顯示具體數量與下一步。不得直接更新 master。

## 4. Data & edge cases

- 0 個既有分配：可繼續確認。
- 有未完成分配：`Open`，候選為阻擋並先移轉（推薦）、自動取消、或允許保留。
- 已完成分配：保留歷史 `Open`。
- 儲存部分失敗：角色與分配不可落在不一致狀態。

## 5. Acceptance

- `S02-04` / `TC-F02-04A`：最後角色移除後不可再分配。
- `TC-F02-04B`：有未完成分配時依 DQ-005 的最終決定處理。
- `TC-G-ERROR-01`：失敗時保留原狀並提供下一步。

## 6. Open / handoff

- **Blocking**：`DQ-005` 既有教案與未完成分配。
- **Non-blocking**：帳號狀態名稱、跨期報表樣式。
- 來源：`SRC-US-01`、`DEC-001`、F02、F05、GR-03。
