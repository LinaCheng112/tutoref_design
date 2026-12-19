# F03 驗收標準

**目的**：讓教案組長在本期維護結構化驗收標準，讓撰寫者與驗收者辨識各任務適用的版本。

## F01 聯動（Confirmed，僅列明範圍）

新期只沿用上期最後正式採用的初驗／總驗標準，各為新期 v1；未採用草稿留舊期。時程未完成仍能管理標準。這只確認開期複製與準備功能，不確認一般版本更新、計分門檻或進行中換版。 來源：[F01-R3–R20](F01-cycle-management.md)；團本見 [F02-R13](F02-member-management.md)。其餘仍保留以下 Baseline/Open。

## 規則

| ID | 規則 | 狀態/來源 |
|---|---|---|
| F03-R1 | 依固定格式編輯驗收標準 | Baseline · SRC-US-01；v15 prototype 可觀察格式但不代表現行定案 |
| F03-R2 | 匯入教案組企劃書並自動解析 | Open / nice-to-have，不屬 v1 必備 |
| F03-R3 | 標準的發布、版本、生效與既有驗收關係 | Open |
| F03-R4 | v15 以初驗/總驗分開、人工編輯/企劃書匯入先成草稿，「檢查並採用」後產生新版本；已分配任務留原版本 | Baseline · SRC-CHANGELOG-V15 |
| F03-R5 | v15 計分為底分 32 扣未達標項目、最低 0，並有四個門檻級距 | Baseline；需與現行業務/後端確認 |
| F03-R6 | 初始 Milestone 要求每期/階段只有一個有效版本，使用過的版本不可原地改寫 | Historical Baseline · SRC-MILESTONE-INITIAL |

## Functional flow（proposal）

目前期別 → 檢視目前標準與狀態 → 編輯草稿 → 預覽 → 發布。若目前系統沒有草稿/發布模型，prototype 不得擅自加入成為 Confirmed，僅可作 proposal。

## States / edge cases

無標準、草稿、已發布、解析失敗、內容缺欄位、發布後再改、驗收進行中。所有狀態名稱目前均 Open。

## Acceptance examples

- 驗收者能辨識正在使用哪一期、哪個版本的標準。
- 編輯未完成不會讓驗收者誤以為已生效。
- 匯入失敗不覆蓋原有內容。

## Open decisions

固定格式欄位、誰可編輯/採用、32 分計分與門檻是否仍適用、版本化、進行中變更、企劃書格式與 AI 解析後的人為確認。
