# F07 working 驗證

所有腳本只在本機開啟 working HTML，使用假資料、不存取 dev／正式站、不寄真實 Email。需要 Python Playwright 及 Chrome／Chromium；以 CHROME_PATH 指向本機瀏覽器。腳本固定測試時鐘，產品程式仍使用裝置時間。

## 本輪整合結果（2026-12-20）

- [flow-integration-output.txt](flow-integration-output.txt)：57/57 行為檢查通過，包含實際點擊完整補驗流程。含 P2／P4／P6 的候選觀察不等於產品驗收。
- [smoke-integration-output.txt](smoke-integration-output.txt)：728 個輪次／角色／頁面組合，0 個渲染失敗、0 pageerrors。不是 728 個完整任務。
- [integration-results.json](integration-results.json)：20/20 新增檢查通過，含截止前／到達截止、確認期間跨截止、不顯示錯誤成功、保留既有送件、切期／換身分拒絕、非管理者資料保護、R2 無截止但時程未完成仍阻擋、隱藏示範工具及批次列。
- [review-summary.json](review-summary.json)：HTML 與來源／腳本 hash、環境基準、結果及 Open／Blocked。產品 prototype master 未變。

```bash
# 從 repo 根目錄執行；CHROME_PATH 由執行環境設定
python3 prototype/working/F07-initial-result-remedial-v1/validation/flow_checks.py /tmp/f07-flow-shots
python3 prototype/working/F07-initial-result-remedial-v1/validation/smoke_checks.py
python3 prototype/working/F07-initial-result-remedial-v1/validation/integration_checks.py /tmp/f07-integration
```

三支腳本失敗皆以非零退出。未使用截圖 golden assertion；截圖留在指定的暫存目錄，由人／AI另行檢視。

## 原始朋友結果（歷史）

[flow-output.txt](flow-output.txt) 的 57/57 與 [smoke-output.txt](smoke-output.txt) 的 728／0 原封保留；它們對應匯入 commit eea315c 的舊 HTML，不能當整合後證據。原始 20 檔可從該 commit 查閱。

## 沒有通過／沒有驗證

- P1–P7 全 Open；含相關提案的產品驗收 Blocked。預設受眾、補驗後加派、截止後補送等均需決策，不因以上行為檢查通過而升級。
- 後端並行／冪等、交易、永久保存、跨使用者保護、真實 Email 與失敗重試未驗證。此原型單頁資料皆在瀏覽器，功能 guard 不是後端安全控制。
- 檢視 1440×960 及 390×844 截圖：桌面可見結果／動作，未選取不顯示批次列；手機首屏仍主要是繼承的大側欄。未接受手機易用性，也未完整驗收鍵盤／螢幕閱讀器。
- 未做真人試用，未合併、未升 master、未部署。

## 最後的版本標籤修正

完整行為檢查後，僅將瀏覽器 title 從 Master 改為 F07 Working；其餘 HTML／CSS／JS 位元組完全相同。review-summary.json 分別保留行為測試版與最終交付版 hash，獨立 Chrome 檢查標題與隱藏工具；不是把舊 hash 冒充新結果，也不為標籤修改重跑完整業務流程。

本輪少量視覺證據：[桌面結果頁](screenshots/results-desktop.png)、[390px 首屏](screenshots/results-mobile.png)。未保留每一步的大量截圖；這兩張只支援觀察，並非已接受設計或自動視覺回歸基準。
