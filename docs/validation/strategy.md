# 驗證策略

## 三層檢查

1. **Spec check**：狀態/來源齊全、沒有矛盾與隱藏預設。
2. **Prototype walkthrough**：用 fixture 走角色 × 階段 × 例外，不只點每頁能不能開。
3. **Environment check**：在 dev 比對 change package；production 只做被授權的唯讀 smoke check。

## 每個 change 的最小集合

- 1 條主要 happy path
- 1 條權限/資格
- 1 條空或錯誤
- 1 條資料複雜度（多家、多角色、多人或多版本）
- 涉及寫入時加：重複操作/部分失敗/回復

## 結果

- `Pass`：可觀察結果與 Confirmed/Baseline acceptance 一致。
- `Fail`：明確不一致，附步驟/角色/資料/畫面。
- `Blocked`：缺環境、權限或產品決策。
- `Question`：prototype、spec、程式之間不同，先交 Spec Reconciler。

v15 change log 提到 4 進度 × 7 角色 × 12 頁與 51 項端到端檢查全通過；此為歷史 baseline test claim，未附可重跑腳本，因此不能當成本 repo 的驗證結果。
