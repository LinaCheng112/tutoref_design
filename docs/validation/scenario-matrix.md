# Scenario matrix

| ID | 功能 | Actor | 資料/前置 | 主要任務 | 風險 | 狀態 |
|---|---|---|---|---|---|---|
| S01-01–06 | F01 | 管理帳號／本期組長／一般成員 | [F01 working](../../prototype/working/F01-cycle-management-v1/CHANGE.md) 受控假資料 | 開期、準備、時程、舊頁面、檢索收藏 | 舊資料、權限與截止 | Confirmed 產品路徑與日期規則；本機工作副本驗證、正式環境另驗 · [案例](test-cases.md#f01-工作副本) |
| S02-01 | F02 | 教案組長 | 單家/單角色 | 搜尋、檢視、編輯姓名 | 基本可用 | Baseline |
| S02-02 | F02 | 教案組長 | 同人同期兩家 | 篩選並檢視身份 | 重複計數、錯改 | Baseline/Open |
| S02-03 | F02 | 教案組長 | 待認領、重複 email | 新增/匯入成員 | 合併、認領 | Baseline/Open |
| S02-04A | F02/F05 | 教案組長 | `member-reviewer-unassigned` 只有驗收者角色，無既有指派或名下教案 | 移除最後角色並確認無法再指派 | 失去角色後仍出現在候選名單 | Confirmed · DEC-001 · [TC-F02-04A](test-cases.md#tc-f02-04a--移除最後角色後不可再分配) |
| S02-04B | F02/F05 | 教案組長 | `member-reviewer` 只有驗收者角色，已有未完成指派 `assignment-open` | 走查移除最後角色時的候選處置 | 未完成的指派失去負責人或意外變更 | Open · [DQ-005](../collaboration/decision-queue.md#dq-005) · [TC-F02-04B](test-cases.md#tc-f02-04b--移除角色但仍有未完成分配) |
| S03-01 | F03 | 管理者 | 已有採用中的標準 | 建立/採用新版本 | 進行中任務版本 | Baseline/Open |
| S04-01 | F04 | 家長 | 有納入/不納入教案 | 送出初驗 | 快照、鎖定、0 份 | v15 Baseline |
| S04-02 | F04 | 撰寫者 | 初驗送出後新增教案 | 上傳本期教案 | 總驗資格 | v15 Baseline/Open |
| S05-01 | F05 | 管理者 | 本人/同家候選人 | 編輯分配 | 資格衝突 | Initial milestone vs v15 conflict |
| S05-02 | F05 | 管理者 | 多教案/多驗收者 | 自動/批次分配 | 公平、跳過、固定人數 | v15 Baseline/Open |
| S06-01 | F06 | 驗收者 | 有效已發布任務 | 草稿、自動儲存、提交 | 遺失、重複提交 | v15 Baseline |
| S06-02 | F06 | 驗收者 | 改派/取消指派 | 開啟舊任務 | 越權、舊判定 | initial milestone Baseline |
| S07-01 | F07 | 管理者/作者 | 結果未全數提交/未公告 | 判定、鎖定、發布 | 過早公開 | v15 Baseline；鎖定／發布部分見 S07-03–05 |
| S07-02 | F07 | 作者/驗收者 | 初驗補驗 | 回覆、重驗、保留舊 round | 歷史覆寫 | R10–R13 Confirmed；P4／P6 Open、產品驗收 Blocked · [TC-F07-06–08](test-cases.md#f07-初驗結果發布與初驗補驗) |
| S07-03 | F07 | 管理者 | 部分結果未設定或需重新確認 | 鎖定所選 | 鎖了一半 | Confirmed · DEC-F07-01 · [TC-F07-02](test-cases.md#f07-初驗結果發布與初驗補驗) |
| S07-04 | F07 | 管理者／撰寫者 | 初驗已公告 | 解鎖更正、重新鎖定、發布更正公告 | 撰寫者提早看到未通知的結果、理由外流、驗收者重新可改 | R5–R9 Confirmed；P2 Open、產品驗收 Blocked · [TC-F07-03–04](test-cases.md#f07-初驗結果發布與初驗補驗) |
| S07-05 | F07/F08 | 管理者 | 公告寄送有失敗 | 查詢失敗、重試 | 重複寄送 | Confirmed · DEC-F07-01 · [TC-F07-05](test-cases.md#f07-初驗結果發布與初驗補驗) |
| S07-06 | F07/F04 | 家長／管理者 | 總驗已送出，補驗輪通過 | 補送總驗、加派驗收者 | 補驗教案混進總驗、通過的教案進不了總驗 | R13／F01 截止 Confirmed；P6／加派流程 Open、產品驗收 Blocked · [TC-F07-08](test-cases.md#f07-初驗結果發布與初驗補驗) |
| S08-01 | F08 | 多角色 | 發布任務/結果 | 收到正確公告與 action | 錯收、重複、幽靈待辦 | v15 Baseline |
| S09-01 | F09 | 管理者/一般使用者 | 通過並發布的教案 | 歸檔/公開/檢索 | 可見性混用 | historical Baseline |

「狀態」是 scenario 的證據成熟度，不是執行結果。

S07-07：補送確認跨截止／切期及非管理者操作，見 TC-F07-09–10；Confirmed 的期限／角色保護可獨立檢查，候選規則不隨之定案。
