# F07 修正與重驗

**目的**：處理驗收後的修改、回覆與再次驗收，使每個人知道下一步與目前有效版本。

> 已取得初始 Milestone 的補驗 round 模型與 v15 回饋處理，但使用者明示里程碑可能過時；以下仍以 Baseline/Open 表示。

## Source-derived baseline

- v15：所有驗收者提交後管理者才能選最終結果；鎖定不等於公開，公告後作者/家長才可見。`Baseline · SRC-CHANGELOG-V15`
- 作者可對公開回饋標「已修改」或「不修改＋理由」；總驗驗收者逐則確認。`Baseline`
- 初始 Milestone：更正需理由與 audit；補驗建立新 round，舊快照、評分、結果、公告不變。`Historical Baseline · SRC-MILESTONE-INITIAL`

## Questions before design

- 哪些結果會要求修改？由誰提出、由誰收到？
- 修改是更新原教案還是產生新版本？舊驗收是否保留？
- 有幾輪、截止時間、逾期與結案條件？
- 是否允許爭議、補充說明或改派驗收者？
- 重驗用原標準版本或最新版本？
- 管理者是否能退回驗收者錯誤提交？v15 列為 Open。

## Safety invariants（Baseline proposal）

- 不覆寫歷史教案與驗收結果。
- 所有畫面顯示目前版本/輪次與負責人。
- 狀態轉換失敗時不顯示已完成。

## Candidate acceptance examples（Open）

同一個 scenario 能串起「驗收提出修改 → 撰寫者修正 → 重驗 → 完成」，且每一步都能分辨版本、責任人、截止時間與可用動作。
