# 四週試行指南

目前完整工作範例為 [F01](team-guide.html#f01-example)；以下 F02 則保留為「未定案也可比較候選方案」的試行。兩者不用同一週全做。

## 建議試點

選 F02「成員中途退團/移除角色」，因為已有一條 Confirmed 規則，但仍有既有分配處理的明確 Open，可測試整套 workflow 是否真的降低誤解。

## 第 0 天（owner 約 45 分鐘）

- 確認 [現有 prototype 基準](../../prototype/README.md) 的版本與 checksum。畫面提案放在 working copy。
- 指定本輪 change owner 與 decision owner。
- 開啟 [F02 change package 範例](../examples/change-package-F02.md)，用 [情境矩陣](../validation/scenario-matrix.md) 和 [假資料](../../fixtures/scenarios.json) 定位 `S02-04A`、`S02-04B`。

## 第 1–2 週

依 [雙週 workflow](biweekly-workflow.md) 進行，並記錄實際耗時與來回次數。

1. **A：無既有指派。** 用假資料走查移除最後角色前後的新指派資格，交付文字流程或 working 畫面。若有可操作的版本，依 `TC-F02-04A` 實測並記錄結果。只有文字走查時，記為設計走查，執行驗收留待實測。
2. **B：有未完成指派。** 走查系統要先向組長說明哪些影響，記錄候選處置與待決問題。可交付文字或標 `proposal` 的畫面。產品驗收記為 `Blocked · DQ-005`。
3. **整理首輪交付。** 把 A 的走查或實測紀錄、B 的方案和阻擋原因放入 change package，開會時決策。若 [DQ-005](decision-queue.md#dq-005) 仍為 Open，首輪可完成設計走查並分享結果給開發討論。B 的實作交付、驗收與 promotion 等定案後再進行。

## 第 3–4 週

由另一位 UI/UX 成員獨立接下一個 F02 小題，owner 只回答 decision queue；觀察是否能在少量協助下完成同樣交付物。

## 成功指標（試行前記 baseline）

- 開發在 handoff 後提出的「規則理解不同」問題數。
- 雙週決策會用時、未決題數與重開決策數。
- 交付後才發現的未設計狀態/edge case 數。
- UI/UX 成員獨立產出 change package 所需時間與 owner 介入次數。
- 維護文件額外時間；若每人每週超過 2–3 小時，刪除低價值步驟。

## 第一次 retro 問四題

1. 哪個工件真的避免了一次誤解？
2. 哪個欄位沒人使用，可刪？
3. 哪個 Open 太晚才被看見？
4. 下一輪只調整哪一條 workflow/skill 指令？

不要以文件數量或 AI 產字量當成功指標。
