# 角色與責任

## 產品協作角色（Confirmed）

| 角色 | 責任 | 不自動代表 |
|---|---|---|
| Product Decision owner | 整合 UI/UX 與開發意見，確認產品決策 | 每個畫面都由 owner 親自設計 |
| UI/UX 成員 | 研究、提出方案、維護 prototype/spec、驗證 | 可單獨把 Open 升級 Confirmed |
| 開發成員 | 評估可行性、指出邏輯/UX 問題、實作、協助測試 | 工程現況等於產品規則 |
| AI | 整理、找衝突、提出選項、更新工件、執行檢查 | 決策者、真實使用者或來源 |

## 產品內角色（Baseline/Open）

教案組長、家長、撰寫者、驗收者已在來源中出現，但權限矩陣尚未取得完整定義。每個 Fxx spec 必須逐一說明 actor；缺權限資料時用 `Open`，不可用角色名稱推測。

| 角色 | 來源中的 baseline 能力 | 成熟度 |
|---|---|---|
| 教案組管理者 | 最初 Milestone 定義為教案組長+管理員，於教案驗收有相同後端管理權限 | Historical Baseline；需比對現況 |
| 家長 | 整理/送出自己家的教案，v15 可決定納入範圍 | Baseline；缺交能力有來源衝突 |
| 撰寫者/教案作者 | 維護自己的教案、查看結果與回覆 | Baseline；共同作者 Open |
| 驗收者/Reviewer | 只處理有效指派任務，不得驗自己；同家限制衝突 | Baseline/Open |
| 管理帳號 | v15 僅看有限頁面，並負責開期 | Baseline；與「管理員」是否同義 Open |

## 決策方式

- 可逆、局部且不改規則的 UI 細節：UI/UX 可先做 working proposal。
- 牽涉資料、權限、狀態、通知、刪除/清空或跨功能流程：進 decision queue。
- 開發提出更佳 UX：記錄方案與限制，UI/UX 整理後和 Product Decision owner 定案。

## F01 權限更新（Confirmed · SRC-F01-REVIEW）

僅管理帳號能開期；教案組長負責開期後的四個截止時間。新期成員重新新增／匯入，先建立本期組長。這項確認取代上表「管理者同權」在 F01 的解讀，不自動改其他功能權限。詳見 [F01](../features/F01-cycle-management.md)。

## 教案組長的身分範圍（Confirmed · SRC-UI-COPY-20261219）

教案組長是跨家別角色，在成員 UI 使用「團本」，不綁某一實際家別；團本僅限教案組長。同一人兼任家長／撰寫者／驗收者時，另以實際家別身分設定。團本不擴充教案家別名單，不改管理帳號與組長的權限差別。見 [F02-R13](../features/F02-member-management.md) 與 [來源](../sources/prototype-copy-review-20261219.md)。
