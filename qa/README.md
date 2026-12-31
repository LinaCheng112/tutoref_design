# Tutoref 自主驗收

從設計 repo 根目錄對 Agent 下指令。入口見 [autonomous-qa](../skills/autonomous-qa/SKILL.md)，過去的[分端交接摘要](../docs/validation/M2-M3-qa-20261231.md)可供審查格式。

| 目的 | 可以直接說 | 範圍 |
|---|---|---|
| 只交付結果 | 將這份驗收報告分給 UI/UX 與開發端 | 提供報告或指定批次，不啟動服務 |
| 本機驗收 | 請跑本機 M2、M3 驗收 | 依[環境說明](local/README.md)核對前後端版本、執行後端測試及瀏覽器流程 |
| dev 前置檢查 | 請唯讀檢查 dev M3 | 登入四角色，核對期別、時程與頁面。未測的交易不算通過 |

## 維護者審查

只讀交接文件不需任何測試帳號。從根目錄執行 `npm --prefix qa test` 可用 Node 24 離線檢查期別保護。此命令不連 dev，也不啟動 Docker。執行瀏覽器測試前在首次安裝時執行 `npm ci --ignore-scripts --prefix qa`，並確認本機已安裝 Chrome。

## dev 設定

只在需要連 dev 時建立本機 `qa/.env`，填入已授權的四組獨立測試帳號。下列欄位均不含真實資料，請勿將填好的檔案提交到 Git。

```dotenv
tpleader_EMAIL=
tpleader_PASSWORD=
familyleader_EMAIL=
familyleader_PASSWORD=
writer_EMAIL=
writer_PASSWORD=
reviewer_EMAIL=
reviewer_PASSWORD=
QA_SUMMER_ID=
```

執行 `npm --prefix qa run m3`。未設定 QA_SUMMER_ID 時無法將 27 夏判為可操作期別。退出碼 2 表示前置條件受阻，0 僅表示檢查就緒。已另獲授權建立時程、核對該期 ID 且時程清單空白時，才可使用 `node qa/m3.mjs --initialize-summer` 寫入四個每隔一週的期限。dev 會實際寄信，不執行邀請或寄送測試。

## 如何交付

1. 測試成員保留 `qa/runs/<批次>/report.md` 與證據。註明環境、兩端 commit、已測與未測項目。
2. 交付給團隊的摘要放在 `docs/validation/`，只列去識別的事實、案例、負責人和下一步。以同一份文件的兩個章節分別交接。需要截圖時，先遮蔽帳號、個資和連結，再依授權提供。
3. UI/UX 組員處理設計觀察及待決規則。開發／測試成員核對可重現缺陷和補測結果。維護者合併工具 PR 不代表已接受 UX 或同意部署。
4. 測後停止服務、列出確切待清理範圍，刪除前另取得核准。不要提交 .env、runs、node_modules、原始日誌、測試信件及容器資料。
