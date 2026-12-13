# F06 執行驗收

**目的**：驗收者依同一份標準檢視教案並保存可理解的結果。

> 現已取得 v15 與最初 Milestone 的 baseline；兩者仍可能與現況不同，不視為 Confirmed。

## Open model

- Actor 與入口：誰能開始、是否只能處理被分配教案？
- Input：教案版本、驗收標準版本、附件/連結。
- Output：通過、需修改、分數、逐項結果、留言或其他？
- Save：草稿、自動儲存、送出、撤回、逾期。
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
