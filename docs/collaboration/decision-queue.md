# Decision queue

會議只處理「沒有決定就會影響下一步」的項目；背景研究與 UI polishing 不放進來。每題預設 5 分鐘，會前要有推薦選項與影響。表內 Product 指決策職責，目前第 2 步由 UIUX 組員獲授權處理，不需組長介入；不代表 Open 已解決。

| ID | 問題 | 選項摘要 | 阻擋 | Owner | 狀態/來源 |
|---|---|---|---|---|---|
| DQ-001 | 新一期後舊驗收資料如何處理？ | 全保存、舊驗收 UI 隱藏；檢索收藏保留 | 不再阻擋 F01 | Product Decision | Confirmed · DEC-F01-01；舊來源衝突保留 |
| DQ-002 | active cycle 能否切回及回復？ | 管理帳號開期立即全站切換、不可切回，工程師處理誤開 | 不再阻擋 F01 | Product + Dev | Confirmed · DEC-F01-01 |
| DQ-003 | 時程如何鎖定各輪操作？ | 瀏覽器／電腦時間 B、分鐘到達即截止、嚴格順序、完整儲存、修改影響確認及未完成口徑皆已確認 | 不再阻擋產品規則；正式環境整合另驗 | Product + Dev | Confirmed · DEC-F01-02；保留工程邊界見 F01 |
| DQ-004 | 新成員帳號如何建立/認領？ | 組長建帳號／本人註冊+驗證碼 | F02 | Product + Dev | Open · SRC-US-01 |
| DQ-005 | 移除最後角色時，既有教案與驗收分配怎麼處理？ | 阻擋／先移轉／保留歷史並取消未完成 | F02、F05 | Product + Dev | Open；零角色規則已 Confirmed |
| DQ-006 | 批次家別是否直接覆蓋原值？ | 覆蓋／新增移除分開／不變更 | F02 | Product | Open（設計註記） |
| DQ-007 | 驗收結果與重驗狀態機為何？ | 需先取得完整 workflow | F06、F07 | Product + domain users | 部分 Confirmed · DEC-F07-01（初驗結果發布、更正與初驗補驗）；補驗未通過後的下一步、總驗更正與補驗（M4）仍 Open |
| DQ-008 | Prototype 內標為「決議」的規則是否都有原始決策紀錄？ | 逐條補 source／先維持 Baseline | 全域基準 | Product Decision | Open；HTML 已匯入 |
| DQ-009 | 新期成員、標準、時程如何準備？ | 成員重新匯入；最後正式採用標準各為 v1，草稿留舊期；開期後組長設時程 | 不再阻擋 F01；F02 匯入細節另議 | Product + Dev | Confirmed · DEC-F01-01；取代 F01 舊來源 |
| DQ-010 | 同家驗收是禁止還是警告可繼續？ | 硬擋／警告可覆寫 | F05、F06 | Product | Open conflict：change log/Milestone vs HTML 註解 |
| DQ-011 | 每份教案需要幾位驗收者？ | 固定 2／至少 1 無上限／依輪次設定 | F05、F07 | Product + Dev | Open conflict：change log vs HTML 註解 |
| DQ-012 | 缺交功能是否保留？ | 不做／家長登記+管理總覽／只從狀態推算 | F04 | Product | Open conflict：v15 vs initial Milestone |
| DQ-013 | 驗收是自動儲存或手動暫存？完成後能否更新？ | change log 自動儲存／提交唯讀；HTML 手動暫存／鎖定前可更新；F01 截止與切期優先 | F06 儲存與更新模型的產品驗收 | Product + Dev | Open；見 F06 原型差異 |

### DQ-005

**狀態：Open。** 本輪獲授權的 UIUX 組員於第 2 步與開發討論後確認名下教案、未完成指派及已完成紀錄各自如何處理。會議前可用 [S02-04B](../validation/scenario-matrix.md) 走查候選方案。決策前，B 的產品驗收及相關實作交付維持 `Blocked`，A 的已確認路徑可以獨立試行。定案時，一併更新 F02、F05 和 TC-F02-04B。

## 已確認決策

| Decision | 決定 | 日期 | 來源 |
|---|---|---|---|
| DEC-001 | 中途退團以移除角色處理；沒有角色不能參與驗收流程 | 日期未知 | SRC-US-01 中明確箭頭決議 |
| DEC-F01-01 | F01 本輪確認的開期權限、下一期、保存與可見性、標準與成員、確認提醒及新期準備，詳見 F01；當時日期細節 Open，後由 DEC-F01-02 取代 | 2026-12-19 整理 | [SRC-F01-REVIEW](../sources/F01-review-20261219.md) |
| DEC-F01-02 | 本輪 F01-R14–R20、R11／R13 補充及兩處最小文案已確認；B 為使用者明選，不改為伺服器時鐘；DQ-005 不變 | 2026-12-19 | [SRC-F01-TRIAL-20261219](../sources/F01-review-20261219.md) |
| DEC-F07-01 | 初驗結果可單筆或批次判定與鎖定；填理由解鎖更正並留稽核；公告後更正要發更正公告（只寄撰寫者與該家家長，不含理由）；解鎖不重新開放驗收者；初驗補驗是新的一輪初驗，不設截止，可與總驗同時進行，通過後補送總驗；寄送失敗可查詢與重試。詳見 F07-R1–R13、F08-R1–R2 | 2026-12-20 | [SRC-F07-M3-REVIEW-20261220](../sources/F07-m3-review-20261220.md) |
| DEC-UI-COPY-01 | 教案組長跨家別使用團本，團本僅限此角色；精簡全原型重複文案、移除驚嘆號教學並沿用共用視覺 pattern；其他 Open 不變 | 2026-12-19 | [SRC-UI-COPY-20261219](../sources/prototype-copy-review-20261219.md) |
