# 四週試行指南

## 建議試點

選 F02「成員中途退團/移除角色」，因為已有一條 Confirmed 規則，但仍有既有分配處理的明確 Open，可測試整套 workflow 是否真的降低誤解。

## 第 0 天（owner 約 45 分鐘）

- 把原始 prototype 放入 `prototype/source/` 並記錄 checksum。
- 指定本輪 change owner 與 decision owner。
- 選 scenario `S02-04`，不要先擴到匯入帳號。

## 第 1–2 週

依 [雙週 workflow](biweekly-workflow.md) 完成 working proposal、F02 更新、test case 與 change package。記錄實際耗時與來回次數。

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
