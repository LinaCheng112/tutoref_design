# F01 瀏覽器檢查

這些是功能原型檢查，不是測試站或正式站的測試。假資料來自 master seed，過程中沒有外部寫入。

1. 在 repo 根目錄重建：`python3 prototype/working/F01-cycle-management-v1/build.py`。
2. 產生測試頁：`python3 prototype/working/F01-cycle-management-v1/validation/prepare-checks.py /tmp/f01-checks.html`。
3. 用 Chrome 開 `/tmp/f01-checks.html`。腳本會自動操作，頁面最下方 `#f01-test-results` 輸出逐項結果。亦可用 Chrome `--headless --virtual-time-budget=2000 --dump-dom file:///tmp/f01-checks.html` 擷取結果；主機可能需要額外啟動權限。
4. 所有 assertion 都應為 Pass，errors 應為空。例外會停止該次檢查；不可只數前面已通過項目。

[results.json](results.json) 是本次記錄。日期 proposal 檢查通過只表示目前試作方案可操作，DQ-003 的產品驗收仍 Blocked。

共 41 項：browser-checks.js 的 33 項功能回歸，加 ui-review-checks.js 的 8 項表單、引導與焦點檢查。整頁易用性及輔助科技測試尚未完成。
