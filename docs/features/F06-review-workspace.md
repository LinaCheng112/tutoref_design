# F06 執行驗收

**目的**：驗收者依同一份標準檢視教案並保存可理解的結果。

> 現已取得 v15 與最初 Milestone 的 baseline；兩者仍可能與現況不同，不視為 Confirmed。

## F01 聯動（Confirmed，僅列明範圍）

四項時程未完整儲存前不得驗收；到達該輪驗收截止分鐘時，草稿儲存與正式送出皆停止，每次寫入檢查最新時程。切期後舊頁面拒絕寫入，已存草稿留舊期，當前未存輸入留頁面供複製，不保證重整保存。這不等於自動儲存已定案。 來源：[F01-R3–R20](F01-cycle-management.md)；團本見 [F02-R13](F02-member-management.md)。其餘仍保留以下 Baseline/Open。

## F07 聯動（Confirmed，僅列明範圍）

管理者鎖定結果後，驗收者就不能再修改；之後管理者解鎖更正，也不會重新開放驗收者修改（F07-R6）。補驗輪的工作區和初驗相同，標示「初驗補驗」，紀錄另外保存，不寫回第 1 輪（F07-R11）。這不解決 DQ-013 的儲存模型。 來源：[F07](F07-revision-and-rereview.md)。

## 其餘 Open model

- Actor 與入口：誰能開始、是否只能處理被分配教案？
- Input：教案版本、驗收標準版本、附件/連結。
- Output：通過、需修改、分數、逐項結果、留言或其他？
- Save：是否自動儲存、送出後如何更新、撤回仍 Open；截止與切期拒絕規則見上節。
- Collaboration：多人驗收如何合併或裁決？

## Source-derived baseline

- v15 初驗：鎖定的送出版本 + 同一 rubric；分類勾選、試算、分類說明、作者評語、管理內部備註；自動儲存，提交確認後唯讀。`Baseline · SRC-CHANGELOG-V15`
- v15 總驗：追蹤作者對初驗回饋的處理，分別檢核教案紙/投影片並判定。`Baseline`
- 初始 Milestone：Reviewer 只能讀寫已發布且有效指派給自己的任務；作者不可讀 private note；改派保留歷史。`Historical Baseline`

## 必須設計的 states

載入、無權限、未分配、資料更新、未儲存、送出中、送出成功/失敗、標準已變更。名稱與產品動作均為 Open。

## Candidate acceptance examples（Open）

- 驗收者在送出前知道正在驗收的教案與標準版本。
- 意外離開時不會無提示遺失已填內容。
- 送出失敗保留輸入並給可行下一步。

## Open decisions

現行表單是否仍同 v15、自動儲存/提交/退回、private note、結果狀態機、多人驗收、改派與舊判定、修改後版本關係。

## 原型差異待決

change log 描述自動儲存、提交後唯讀；目前 HTML 以 `saveDraftWs` 手動暫存，已完成驗收在結果鎖定前仍可更新（F01 截止／切期規則優先）。兩種說法皆不自行升級 Confirmed，見 DQ-013。
