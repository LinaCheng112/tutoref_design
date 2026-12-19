# 團隊工作台驗證

根目錄 `index.html` 是人類唯一入口，舊 `team-guide.html`／`prototype/index.html` 只轉址。先以 `python3 build-team-hub.py` 從 workflow.json 與 current.json 重建；這不改產品 prototype 或 promotion。

執行 `python3 docs/collaboration/validation/prepare-guide-checks.py /tmp/tutoref-role-hub-checks/index.html`，在本機 Chrome 開該檔，或用 headless dump DOM。檢查頁會在隔離目錄建立 docs／prototype 的連結，以便百科的相對路徑仍可載入。剪貼簿在測試中用替身，不改真實剪貼簿。

結果在 `#guide-test-results`，必須 17 項全部 Pass、無 exception、errors 空；[team-guide-results.json](team-guide-results.json) 是目前保存結果。測試不會實際開工程 ticket、發信或部署。

三種角色的完整情境推演與已發現的設計缺口見 [審查](../repo-review-20261219.md)。Mermaid 與離線 SVG 由同一工作流程資料生成，並列出退回路徑；瀏覽器檢查不等於已完成真實人員的九步循環。
