# F07 working 驗證

> 後續狀態：2026-12-20 使用者明確接受本輪並授權升 master，見 [接受紀錄](../../../master/ACCEPTANCE.md)。下方數字與 JSON 是升版前 working 的實測證據，原 hash／當時狀態不回寫；本次 master 路徑驗證另外保存。


本輪依 DEC-F07-02，只開本機 working HTML，用固定假資料及測試時鐘，不連 dev／正式站、不寄真實 Email。產品仍使用裝置時間。

## 本輪結果（2026-12-20）

HTML SHA-256：`670ccd5f1cda9ea1fa5798f9fcc811c12fec310e9abf97e60f852105278b5ed9`。共 **124/124 項本機功能檢查**通過，另有 **728 個畫面組合**無渲染失敗／pageerrors；畫面組合數不是完整任務數。

- [current-flow-output.txt](current-flow-output.txt)：57/57，實際點擊更正、補驗送件／分配／發布／驗收及補送總驗。
- [decisions-results.json](decisions-results.json)：45/45，個別更正隔離、追加、儲存才釋出、第 3／4 輪、首次標準、不可變快照、匿名回饋、理由必填、手動暫存、通知與重試仍失敗、切期封存等。
- [current-integration-results.json](current-integration-results.json)：22/22，截止分鐘、確認期間跨截止／切期／換身分、全期時程調整後補送、角色保護、補驗無截止但完整時程門檻仍有效。
- [current-smoke-output.txt](current-smoke-output.txt)：728 次固定情境／角色／頁面渲染，0 失敗；不代替完整任務。
- [decision-review-summary.json](decision-review-summary.json)：本輪 artifact／builder／腳本 hash、連結檢查、環境、狀態與限制。

本輪畫面證據：[多輪桌面](screenshots/multiple-rounds-desktop.png)、[390px 首屏](screenshots/multiple-rounds-mobile.png)。桌面有獨立輪次分頁；窄畫面繼承的大側欄仍佔首屏，未宣稱手機易用性通過。沒有做截圖 golden assertion、完整鍵盤／螢幕閱讀器或真人任務驗收。

## 重跑

需 Python Playwright 與本機 Chrome／Chromium；CHROME_PATH 指向該瀏覽器。從 repo 根目錄執行，截圖／結果寫暫存目錄：

```bash
python3 prototype/working/F07-initial-result-remedial-v1/validation/flow_checks.py /tmp/f07-flow
python3 prototype/working/F07-initial-result-remedial-v1/validation/decisions_checks.py /tmp/f07-decisions
python3 prototype/working/F07-initial-result-remedial-v1/validation/integration_checks.py /tmp/f07-integration
python3 prototype/working/F07-initial-result-remedial-v1/validation/smoke_checks.py
```

失敗皆非零退出。補送延期案例首跑使用會隨 deadline 變動的測試時鐘，造成假失敗；改成固定現在時間後複測通過，未因此修改產品時間政策。曾發生 Chrome 載入逾時，不算通過證據。通過後另只將手動暫存案例的 basis 舊標註改為本輪 F06-R1；動作、斷言與 HTML 未變，摘要分別保留測試版／標註修正版腳本 hash。

## 歷史結果

[flow-output.txt](flow-output.txt)、[smoke-output.txt](smoke-output.txt) 是朋友原版 eea315c；[flow-integration-output.txt](flow-integration-output.txt)、[smoke-integration-output.txt](smoke-integration-output.txt)、[integration-results.json](integration-results.json)、[review-summary.json](review-summary.json) 是 ef6e408 整合覆核。這些原樣保留，含當時 Open／Blocked 狀態及舊 hash，**不是本輪結果**；不可因現在決策已確認而追溯改寫歷史。

## 未驗證與未決

單頁記憶體只存假檔案中繼資料；後端交易、並行／冪等、實際檔案不可變版本、永久保存、跨使用者權限及真實 Email 皆未驗。dev／正式站未測。

此報告執行當時工作副本待接受，未升 master；後續已接受範圍見頁首 promotion 連結，PR／部署仍未執行。DQ-005 Open／F02-B Blocked；M4 公告後處置、總驗更正／補驗與歸檔撤回仍 Open／相關產品驗收 Blocked；公告移除 DQ-016 Open，本輪保留。規則已確認不等於畫面與工程都已接受。
