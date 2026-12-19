# F08 通知與待辦

**目的**：在不製造噪音的前提下，讓人知道現在需要處理的事情與截止時間。

> v15 提供可執行 Baseline，但通知規則仍需確認；不能因 prototype 有徽章或提示就推定已 Confirmed。

## F01 聯動（Confirmed，僅列明範圍）

開新期成功不通知其他使用者，也不新增三個後續入口。開期操作者仍看成功回饋；舊頁面送出時仍顯示切期說明，兩者不是站內／Email 通知。團本不是新的教案家別；一般角色／家別通知及改時程通知政策未因此確認。 來源：[F01-R3–R20](F01-cycle-management.md)；團本見 [F02-R13](F02-member-management.md)。其餘仍保留以下 Baseline/Open。

## Source-derived baseline

- v15：側欄未讀數、action banner、全部已讀；成員只見寄給自己的公告。
- 新增公告先選輪次與模板，再選角色+家別對象；可選 Email、同步開任務/結果，條件不符時禁用。
- 初始 Milestone：發布結果與公告同 transaction；失敗通知可查與重試，已成功者不重寄。

以上分別是 `SRC-CHANGELOG-V15` 與 `SRC-MILESTONE-INITIAL` 的 Baseline，不是已確認完整規則。

## Event inventory（待確認）

新分配、即將截止、逾期、驗收送出、要求修改、重驗、角色/家別變更、標準更新。期別切換已確認不通知，不列待選事件。

## 決策欄位

每個事件需定義：收件人、觸發條件、通道、是否去重、時間、連結目的地、讀取狀態與權限變更後處理。

## Candidate acceptance examples（Open）

- 通知數字可追溯到實際待辦，沒有無法處理的幽靈項目。
- 失去角色後不再收到不具權限的內容。
- 同一事件重試不產生重複通知。

## Open decisions

是否需要站內通知、email/其他通道、提醒頻率、使用者偏好、誰可看全體逾期、已讀定義。
