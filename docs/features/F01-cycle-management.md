# F01 期別與時程

**目的**：讓教案組長開始新一期、設定/編輯時程，同時避免誤清除或誤用前一期資料。

## Actors / entry

- Actor：教案組長 `Baseline`
- 候選入口：右上角 profile → 設定 →「開始新的一期」`Baseline · SRC-US-01`

## 規則

| ID | 規則 | 狀態/來源 |
|---|---|---|
| F01-R1 | 開始新一期前需確認，並說明對本期驗收資料的影響 | Baseline · SRC-US-01 |
| F01-R2 | 建立時可設定新一期時程，後續可編輯 | Baseline · SRC-US-01 |
| F01-R3 | 舊資料是否保存、是否在 UI 顯示 | Open；來源存在「不保存」與「保存但 UI 不顯示」選項，未見定案 |
| F01-R4 | 新一期建立後的 active cycle 切換、權限、回復方式 | Open |
| F01-R5 | v15 開期 baseline：舊期轉唯讀、切到新期、標準帶入上期最新版並從 v1 起算、成員清空、輪次重設 | Baseline · SRC-CHANGELOG-V15；其中 D20 明列「待確認」 |
| F01-R6 | v15 開期不填時程；初始 Milestone 與早期 US 要求設定期別時程 | Open conflict · SRC-CHANGELOG-V15 / SRC-MILESTONE-INITIAL / SRC-US-01 |

## Functional flow

1. 開啟開始新一期操作。
2. 看見影響說明與新一期時程欄位。
3. 系統檢查必填與日期順序。
4. 使用者再次確認後建立；完成畫面清楚顯示 active cycle。

第 3–4 步為 v1 建議，不代表產品規則已確認。

## States / edge cases

取消、欄位錯誤、建立中、建立成功、建立失敗、重複提交、已有未完成驗收、跨期回看。舊資料保留規則未定前，不製作會暗示「已刪除」或「已封存」的定案文案。

## Acceptance examples

- 使用者在確認前可安全退出，資料不變。
- 確認畫面能指出受影響的期別與資料類型。
- 建立失敗不會顯示新一期已生效。

## Open decisions

`DQ-001` 舊驗收資料的保存/顯示；`DQ-002` active cycle 與回復；`DQ-003` 是否仍由開期 UI 設時程、欄位與時區；`DQ-009` 新期的成員/標準帶入規則。
