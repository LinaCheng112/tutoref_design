# UI/UX critique guide

每次 critique 只針對 change package，先走 scenario，再看單張畫面。輸出問題、證據、影響與建議，不用「感覺怪」作結論。

## 1. 任務與脈絡

- 使用者是誰、此刻要完成什麼？期別/家別/輪次是否明確？
- 主要動作是否符合 workflow，而非只符合畫面順序？
- 看得見的資料是否超過角色權限？

## 2. 資訊與狀態

- 狀態名稱互斥且可理解嗎？誰/何時/如何進入下一狀態？
- 摘要數與明細是否同口徑？
- Baseline/Open 是否被 UI 文案偽裝成 Confirmed？

## 3. 操作與回復

- 主要/次要動作是否可預測？
- 破壞性、批次與發布是否先顯示影響範圍？
- 取消、返回、失敗重試、重複點擊、部分成功、同時編輯如何處理？

## 4. 完整狀態

至少看：default、loading、empty、error、no permission、disabled、success、long content、many items、multi-house、no role。只做 happy path 不算完成。

## 5. 可近用與內容

- 鍵盤順序、focus、label、非顏色提示、對比、縮放與小螢幕。
- 文案是否說明對象、動作與結果；避免「資料」「狀態異常」等無下一步文字。
- 表格在窄畫面如何讀，dialog 是否可捲動且保留主要動作。

## 嚴重度

- `P0`：資料/權限/不可逆錯誤，阻擋交付。
- `P1`：核心任務無法完成或高機率誤操作，阻擋 promotion。
- `P2`：可完成但成本高、資訊不清，排入近期。
- `P3`：一致性或 polish，不阻擋。

## 輸出格式

`[P?] scenario/畫面｜觀察到｜為何有影響｜證據/來源｜建議｜需決策嗎`
