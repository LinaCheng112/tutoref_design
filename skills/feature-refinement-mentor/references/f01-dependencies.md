# F01 跨功能分析例子

不是固定讀取清單；規則仍須核對現行 spec。

只說「優化 F01」時，開期／時程本身已跨功能，應讀 F02–F09 的相關內容，不能等組員逐一點名：

| 相關 spec | 要理解的依賴／影響 |
|---|---|
| [F02 成員](../../../docs/features/F02-member-management.md) | 新期重建角色、團本組長及誰可設定時程；不能新增成員準備完成度門檻 |
| [F03 標準](../../../docs/features/F03-acceptance-criteria.md) | 沿用正式採用版為 v1，草稿留舊期；不能連帶確認所有換版政策 |
| [F04 送件](../../../docs/features/F04-submission-tracking.md)、[F05 分配](../../../docs/features/F05-review-assignment.md) | 時程與期別如何限制既有送件／分配流程；原有角色與輪次限制保留 |
| [F06 驗收](../../../docs/features/F06-review-workspace.md)、[F07 重驗](../../../docs/features/F07-revision-and-rereview.md) | 截止與切期後哪些寫入停止、草稿如何保留；補驗與完整狀態機仍有 Open |
| [F08 通知](../../../docs/features/F08-notifications-and-attention.md)、[F09 歷史](../../../docs/features/F09-history-and-reporting.md) | 開期不通知、舊驗收 UI 隱藏而檢索／收藏保留；資料保存不等於提供歷史回看 |

以上是讀取方向，實際規則／來源／狀態仍以各 spec 為準；不能拿這張表取代讀 spec，也不能因此把其他功能全部定案。若本輪只改 F01 按鈕間距，可沿用已確認影響，不必重新討論全部開期政策。
