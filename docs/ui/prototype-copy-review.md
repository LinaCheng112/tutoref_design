# 全原型文案與一致性審查

日期：2026-12-19。來源：[SRC-UI-COPY-20261219](../sources/prototype-copy-review-20261219.md)。範圍：[F01 working](../../prototype/working/F01-cycle-management-v1/CHANGE.md) 的完整原型，不修改 master。審查採用精簡設計、一致性及介面文案三篇原則 Markdown；原則是設計判斷依據，不等於使用者測試證據。

## 診斷與實作

- 同一後果在設定區與 modal 重複：設定區保留「期別管理」與操作，後果只在最後確認處呈現；modal 保留目標期別、兩點影響、未完成提醒及不可自行復原。移除驚嘆號教學，確認句機制不改。
- F01 額外綠色卡片／深綠主按鈕與全站不一致：移除局部配色，沿用白色卡片、既有主按鈕與警告 banner token；不重新打造品牌系統。
- 多頁把操作步驟、規則與內部討論都寫進說明：刪除可由欄位／按鈕理解的操作教學、重複說明、Prototype 待決註記。保留不可逆、鎖定、未保存資料等當下重要後果與正式內容。
- 成員家別先於角色，遇到團本時依賴不清：改為先選角色、教案組長自動選團本；以選項限制與預覽／儲存檢查解決，不加長段落。

實際逐項刪減見 [copy-edits.json](../../prototype/working/F01-cycle-management-v1/copy-edits.json)（before／after／area）；F01 文案與樣式另在 [f01.js](../../prototype/working/F01-cycle-management-v1/f01.js)、[build.py](../../prototype/working/F01-cycle-management-v1/build.py)。沒有把資料內容、驗收標準條文或使用者公告內容當成可任意刪減的介面說明。

| 範圍 | 靜態文案刪減項目 |
|---|---:|
| 家內教案 | 4 |
| 上傳 | 3 |
| 檔案預覽 | 1 |
| 總驗修改版 | 3 |
| 我的驗收任務 | 3 |
| 驗收工作區 | 5 |
| 驗收管理 | 2 |
| 驗收標準 | 5 |
| 上傳鎖定 | 2 |
| 標準匯入 | 2 |
| 送件管理 | 2 |
| 驗收分配 | 6 |
| 驗收進度 | 1 |
| 結果公告 | 1 |
| 成員管理 | 2 |
| 成員新增 | 9 |
| 成員資訊 | 3 |
| 成員編輯 | 4 |
| 認領 | 1 |
| 收藏 | 1 |
| 公告 | 2 |
| 公告模板 | 1 |

## 證據與邊界

[polish-results.json](../../prototype/working/F01-cycle-management-v1/validation/polish-results.json)：87 項檢查通過；7 種階段、7 種角色中所有可見 route 共 413 次走查，涵蓋 13 個頁面。另測新增、預覽、寄送、編輯的團本限制，以及原有 F01 59 項回歸。畫面擷取檢視桌面開期 modal、成員表單，以及 CDP 指定的 390×844 開期 modal；對話框寬 342px、左右皆在 viewport 內。功能回歸不代表所有易用性／輔助科技皆已驗收。13 routes 的巡覽不等於每個彈窗、每種長資料組合均已自動遍歷。

未改其他 Baseline/Open 業務規則、沒有真實發信、沒有測試站／正式站寫入。DQ-005 維持 Open、F02-B 產品驗收 Blocked。2026-12-20 已依使用者升版授權接受本輪文案／樣式範圍，詳見 [master 接受紀錄](../../prototype/master/ACCEPTANCE.md)；其他功能未因此定案。
