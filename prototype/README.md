# Prototype：團隊只需要記住這個入口

## [現在該開哪份？打開團隊工作台](../index.html)

根目錄工作台清楚標示目前推薦的可操作版本、內容來源 commit、範圍、狀態與設計基準。一般討論／試用從第一個大按鈕開始；不依檔名或檔案日期猜最新。

舊 prototype/index.html 只轉向工作台，沒有另一套選擇頁。

AI 查版本先讀小份 [current.json](current.json)，需要畫面再開指定 HTML；不必讀整份入口 HTML。它是目前推薦版本的權威索引，可能與 Git HEAD 不同：更新文件／skills 不一定更動原型。

## 結構與目前接受狀態

- source：原始附件，不修改。
- master：目前為 2026-12-20 接受的 F07 初驗結果／多輪補驗及明列相依範圍，延續前版 F01／團本／文案；只接受 [ACCEPTANCE.md](master/ACCEPTANCE.md) 列明範圍，其他功能仍為 Baseline/Open。
- working：提案與試用版本。最新不等於已接受；多個工作副本不會全部自動變成最新。

原始 source 與保留的舊基準 `master/prototype_1123.html` 為 v15，SHA-256：`45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5`，原始來源為使用者附件，2026-12-13 匯入。其註解不自動代表產品定案。

## 維護入口（由 AI 處理，不要求成員寫程式）

每次新 working 完成、推薦版本更換或 master promotion 後，更新 current.json 的路徑／版本／範圍／狀態／內容 hash，再執行根目錄 `python3 build-team-hub.py`（舊 `prototype/build-index.py` 指令仍相容）。工作台、Mermaid 與舊入口會一併更新。內容來源 commit 只填真的包含該份原型內容的 commit，未提交就留空；不把文件的新 commit 當原型新版。

建置會核對路徑與 working hash，避免入口悄悄指到已變動但未重新標示的檔案。這不驗證產品可用性，也不自動升版。

升版時機與記錄：[版本與交付規則](../docs/collaboration/version-and-handoff.md#prototype-master-升版)。Prototype master、Git main 與正式環境是三件事，各有授權與接受步驟。
