# F01 瀏覽器檢查

本機假資料驗證，不是測試站／正式站結果；沒有外部寫入。

1. 在 repo 根目錄：`python3 prototype/working/F01-cycle-management-v1/build.py`。
2. 產生隔離測試頁：`python3 prototype/working/F01-cycle-management-v1/validation/prepare-checks.py /tmp/f01-checks.html`。
3. 用 Chrome 開測試頁；腳本自動操作，最下方 `#f01-test-results` 輸出 JSON。headless 可使用 `--headless --virtual-time-budget=2500 --dump-dom file:///tmp/f01-checks.html`，主機可能需額外啟動權限。
4. 目前必須有 87 項、每項 Pass、沒有 exception，且 errors 為空；不能只看最後幾項。

上一輪 [approved-results.json](approved-results.json) 共 59 項：33 項主流程、8 項焦點／表單／資訊清理，以及 18 項本輪已確認規則。含完整儲存、順序、電腦時間、本地時區、精確截止、修改影響確認／取消、原時程及紀錄保留、未完成提醒範圍、舊表單輸入保留。

固定日期只由 browser-checks.js 注入 f01Now()，確保測試可重現；工作副本以 Date.now() 判斷，沒有時間控制 UI。未完成提醒案例只針對已存在教案；不宣稱完整缺交名冊或 F06/F07 全狀態機已驗證。

[results.json](results.json) 是舊版 41 項結果，[cleanup-results.json](cleanup-results.json) 是僅清理教學後的 41 項結果，都不代表現行產品規格驗收。DQ-003 的產品規則已 Confirmed；功能檢查通過不等於正式環境、整頁易用性或輔助科技已驗收。DQ-005 維持 Open、F02-B 產品驗收 Blocked。

## 全原型精簡／團本限制的現行結果

目前 [polish-results.json](polish-results.json) 預期 87 項：前述 59 項加上團本新增／預覽／儲存／編輯限制、同人團本與一般家別雙身分、反向限制、F01 去除驚嘆號教學／共用主按鈕，以及跨階段頁面巡覽。通過必須全部 Pass、無 exception 且 errors 為空。

頁面巡覽的 pageAudit 記錄 7 個階段、7 個角色的 413 次可見 route，共 13 頁；這不代表每個 modal、所有長內容或輔助科技均已驗證。文案刪減與設計判斷見 [審查文件](../../../../docs/ui/prototype-copy-review.md)。團本只在 MEMBER_FAMILIES，未加入教案 FAMILIES。固定時鐘仍只由測試腳本注入。

實際截圖檢視：桌面開期視窗、桌面新增團本組長表單、CDP 設定的 390×844 viewport 開期視窗；390px 視窗的對話框 x=24、width=342、right=366，未裁切。macOS headless 的 --window-size 最小寬度為 500，因此不把直接裁成 390px 的早期截圖當作窄版驗證。截圖位於本機 /tmp/f01-polish-modal.png、/tmp/f01-polish-member-verified.png、/tmp/f01-polish-mobile-verified.png，非 repo 的永久證據；自動化行為結果保存在本目錄。
