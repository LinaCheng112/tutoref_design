# Test cases

第一次使用請看 [完整 F01 例子](F01-test-case-examples.md)：每案有角色、前置、步驟、預期及實際結果格式。下面是案例索引／候選，不表示全部都在原型或 dev 跑過。

## Core

### TC-F02-04A — 移除最後角色後不可再分配

- Given：載入 [S02-04A](../../fixtures/scenarios.json)。`member-reviewer-unassigned` 的本期唯一角色是驗收者，沒有既有指派或名下教案。先確認該成員可被指派驗收 `lesson-ready`，不儲存指派。
- When：以 `member-lead` 清空該成員本期角色並儲存，回到同一教案的新驗收者候選名單。
- Then：原本可選的成員已無法被新增為本期驗收者。
- Evidence：DEC-001。帳號狀態、歷史保存與可見性不在本案例驗收範圍。

### TC-F02-04B — 移除角色但仍有未完成分配

- Given：載入 [S02-04B](../../fixtures/scenarios.json)。`member-reviewer` 的本期唯一角色是驗收者，已有 `lesson-ready` 的未完成指派 `assignment-open`。
- When：以 `member-lead` 走查清空角色前如何呈現受影響指派，比較阻擋、移轉或取消等候選處置。可用文字或標記為 `proposal` 的畫面模擬，無需儲存變更。
- Then：產品預期仍待 [DQ-005](../collaboration/decision-queue.md#dq-005) 定案。在測試紀錄標 `Blocked · DQ-005`，另記走查結果、候選處置及待決問題。定案後再補正式預期與執行結果。

### TC-F05-01 — 不合法分配

- Given：候選人是作者本人、同家成員、無有效本期驗收者角色或跨期角色。
- When：管理者儲存分配。
- Then：v15 與 initial milestone 對「同家」多數描述為禁止，但 HTML 註解另出現「同家只警告可指派」；此 case 必須先過 Spec Reconciler，不能宣稱 expected 已確認。

### TC-F06-01 — 草稿與提交

- Given：驗收者有已發布的有效 assignment 與鎖定 rubric version。
- When：填寫、離開/返回、提交、再次開啟。
- Then：草稿可恢復；提交前確認；提交後唯讀；取消/改派後不可再寫入。以上為 change log／歷史候選；HTML 支援手動暫存、鎖定前更新，與「自動儲存／提交後唯讀」不一致（DQ-013），不能作 Confirmed Pass。F01 已確認的截止／切期規則另行驗證。

### TC-F07-01 — 結果可見性

- Given：仍有驗收者未提交，或結果尚未公告。
- When：管理者/作者查看。
- Then：不能設定最終結果（前者）；作者/家長不能看通過/補驗（後者）。`Baseline · SRC-CHANGELOG-V15`

### TC-G-ERROR-01 — 寫入失敗

- Given：任何會改資料的 dialog 已填有效內容。
- When：儲存失敗或連線中斷。
- Then：不顯示成功、不丟失可恢復輸入、說明影響與重試方式；重複點擊不建立重複資料。

## v15 regression candidates

- 開新期：舊期唯讀、全站切新期、成員重新新增、正式標準各複製為 v1（F01 Confirmed）。
- 家長送件：納入 0 份按鈕停用；送出快照、納入項目鎖定，不參與者不鎖。
- 標準：新版本不改已分配任務使用的版本。
- 結果：未鎖定不發布；發布與公告一致、重試不重複。
- 搜尋：多條 filter 是交集，empty 與 no permission 分開。

每次執行追加到 change package 或 PR 描述，不在此文件堆積執行紀錄。

## F01 工作副本

參照 [F01 情境表](../features/F01-cycle-management.md) 與 [CHANGE](../../prototype/working/F01-cycle-management-v1/CHANGE.md) 的執行證據。

- TC-F01-01 / S01-01：管理帳號進設定；取消不改資料，確認句須完整，27 冬→27 夏、24 夏→25 冬。非管理帳號不能開期；重複送出不再建一期。
- TC-F01-02 / S01-02：有未完成驗收時在確認句前提醒，仍可建立；無未完成則不提醒。採用標準內容沿用 v1，未採用草稿留舊期。
- TC-F01-03 / S01-03：新期成員空、時程空；標準、成員頁可開，驗收寫入拒絕；檢索收藏存在；新期 UI 不列舊驗收歷史。
- TC-F01-04 / S01-04：管理帳號不能儲存時程；重新新增組長後可填四項。缺項不能儲存且原時程不變；四項嚴格依序、完整儲存後依既有權限／輪次與電腦時間放行；分鐘到達即截止。提前使操作立即截止時先確認影響，取消不修改。DQ-003 產品規則已 Confirmed，正式環境另驗。
- TC-F01-05 / S01-05：驗證腳本模擬舊頁面送出，須拒絕寫入、保留當前輸入且不改舊快照；此為單頁模擬，後端跨頁同步另驗。
- TC-F01-06 / S01-06：記下開期前公開教案／收藏集合；開期後集合保留，未公開舊教案沒有進檢索。歸檔 script 不在本次測試範圍。

本輪補充 TC-F01-02：應交未交、初驗已公布但總驗未交均提醒，明確排除與最終已公布不提醒。驗證腳本／結果見 [F01 validation](../../prototype/working/F01-cycle-management-v1/validation/README.md)。

## 團本身分與全原型文案精簡

依 [F02-R13](../features/F02-member-management.md)：教案組長使用團本、一般家別不能設定教案組長，團本不能設定其他角色。驗證單人新增、預覽／寄送、列表／篩選、編輯保存及同一人另有一般家別身分。團本不計入教案家數。完整腳本與結果見 [polish-checks.js](../../prototype/working/F01-cycle-management-v1/validation/polish-checks.js)／[polish-results.json](../../prototype/working/F01-cycle-management-v1/validation/polish-results.json)。
