# 狀態、來源與衝突

## 規則狀態

- `Confirmed`：明確決策，記錄內容、日期、決策者/會議及來源。
- `Baseline`：目前可觀察到的設計/流程，暫供工作，不保證正確。
- `Open`：缺資料、有選項、有衝突或尚待 owner 決策。
- `Deprecated`（只用於 log）：曾使用但被後續 Confirmed 決策取代；保留追溯。

## Source record 最小欄位

`Source ID / 類型 / 標題或檔名 / 日期或版本 / 具體段落或畫面 / 原始說法 / 擷取人`

日期只代表時間，不代表權威性。來源優先序不是固定階層；直接決策紀錄通常比 UI 推論強，但仍需確認是否同範圍、同版本。

## 衝突處理

1. 把兩個原始說法都保留下來，不先改寫成折衷結論。
2. 標出衝突維度：範圍、角色、時間、資料、狀態、文案或實作限制。
3. 檢查是否其實適用不同條件。
4. 若仍衝突，列 2–3 個可選決策及影響，建立 DQ。
5. Product Decision owner 確認後，更新 spec、decision queue 與受影響 test；舊說法標 Deprecated 而非刪除。

## Decision record 格式

```text
Decision ID / 日期 / 問題
決定：
狀態：Confirmed
適用範圍：
理由：
取代：
來源：
受影響：spec / prototype / fixture / tests / dev
```

## 目前已知衝突/缺口

- 新一期後舊驗收資料：「不保存」與「保存但 UI 不顯示」並存，尚未決定。
- 成員帳號建立：「組長建立」與「本人註冊後認領」並存。
- 批次角色/家別的覆蓋方式來自設計註記，是否 final 不明。
- Prototype 與 v15 change log 已取得，但其中「決議」仍缺逐條原始決策紀錄，暫不自動升級 Confirmed。
- 同家驗收：v15 change log/初始 Milestone描述為禁止；HTML 註解描述為只警告可指派。
- 每份驗收者人數：change log 固定 2；HTML 註解至少 1、無上限。
- 缺交：初始 Milestone 要求登記/查詢；v15 明確不做。
- 開新期時程：早期 US/初始 Milestone有設定；v15 改為不在開期填時程。
