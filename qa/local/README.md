# Tutoref 本機 M2 → M3 驗收

在設計 repo 對 Agent 說「請跑本機 M2、M3 驗收並回報缺陷」，或執行 `npm --prefix qa run e2e`。首次使用在根目錄執行 `npm ci --ignore-scripts --prefix qa`。需 Node 24、Chrome、OrbStack 或 Docker，以及同層 tutoref 已安裝的 node_modules、tutoref_backend 已安裝的 .venv。映像為 postgres:17.5 與 axllent/mailpit:v1.22.3。

每次建立獨立暫存資料庫與 Mailpit，沿用同層工作目錄的前後端原始碼副本，不複製服務 .env。Next.js、Django 在主機執行。僅用 127.0.0.1，前端 23000、API 28000、SMTP 21025、Mailpit 28025、PostgreSQL 25439。請勿同時啟動兩輪。執行後只停止服務，保留本機容器、資料庫、Mailpit 信件、暫存目錄、qa/runs/local-*/report.md 和截圖。容器 ID 和暫存路徑由執行紀錄輸出。每輪建立獨立環境，重跑會增加硬碟使用量。刪除資料需先取得使用者核准。pytest 個案仍會回滾或重設隔離測試資料，報告及截圖是重現證據。需要手動觀察時可執行 `bash qa/local/start.sh --serve`，只啟動與建立資料，Ctrl+C 結束。

- 以一次性密碼和 example.test 假帳號登入。僅建立組長、初始標準、假教案、無關同家作者等前置資料，家長、撰寫者和驗收者由邀請信認領取得角色。
- Playwright 操作登入並檢查四個角色頁面。家長取消、確認送件與驗收者手動暫存、重載、完成初驗由瀏覽器操作。分配、判定、鎖定、發布、重試及開補驗經 HTTP API。依 F07-R3、R9、R10、R18 與 F08-R1、R2 核對結果、重送、來源輪及收件人。
- 單次模擬 writer 結果信寄送失敗，由管理者重試 API 補寄，核對 Mailpit 實收名單及資料庫。未覆蓋管理者重試按鈕、真實 SMTP、背景排程、實際雲端檔案、完整補驗與總驗。結果僅涵蓋本機工作目錄，部署版另驗。


## 版本與複測

先核對同層兩個 repo 的 commit。歷史 M3 驗收使用前端 bd4cdf0、後端 2e2a15a，該批次的暫存副本已清理。重現本次結果請在設計 repo 根目錄執行下列命令。新版本驗收應改指當次要測的目錄，先核對版本。QA_SRC 須包含 tutoref 及 tutoref_backend，執行依賴使用同層 repo 的 node_modules 與 .venv。

```bash
# 同層 repo 已在目標版本時使用預設路徑。若使用其他副本，請設定絕對路徑。
# export QA_SRC="/path/to/checkouts"
bash qa/local-backend.sh
bash qa/local-backend.sh tests/review/test_acceptance.py
npm --prefix qa run e2e
```

第一組跑原有 review、organization 測試，第二組只跑補充的規格驗收。第三組跑本機瀏覽器與 Mailpit。請將兩份 results.xml、pytest.log 按組別分開保存至本輪報告目錄，不要將不同版本的通過數混算。
