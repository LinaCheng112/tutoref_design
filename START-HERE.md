# START HERE

這套 v1 把「互動式 prototype 是主要溝通橋樑」改成「Functional Prototype + 輕量 living spec + 可重複驗證」。不要求成員寫程式，也不要求一次補完所有舊資料。

## 第一次使用（15 分鐘）

1. 讀 [產品脈絡](docs/product/context.md) 與 [AI 協作規則](docs/collaboration/ai-rules.md)。
2. 從 [F01–F09 索引](docs/features/README.md) 選本次只處理的一個功能。
3. 複製 [Change package 範例](docs/examples/change-package-F02.md) 的六個欄位，用自然語言補上這次變更。
4. 請 AI 使用最適合的 skill；Claude/Codex 載入方式見 [AI 協作規則](docs/collaboration/ai-rules.md)。
5. 開會前把真正需要人決策的項目放進 [Decision queue](docs/collaboration/decision-queue.md)。

## 每個變更的最小交付物

- 一份更新後的 feature spec（只改一個 Fxx）
- working prototype 或清楚的畫面說明；不直接覆蓋 master
- 受影響的 scenario/test case
- decision log：新增、確認、保留 open 或作廢
- 給開發的 change package（變更、未變更、驗收、open、來源、資產）

## 真相與狀態

| 狀態 | 意義 | 誰可升級 |
|---|---|---|
| `Baseline` | 目前看得到或曾被使用，但未確認仍是正確規則 | 不可由 AI 自行升級 |
| `Confirmed` | Product Decision 討論後明確定案，且有來源/日期 | Product Decision owner 或被授權的會議紀錄 |
| `Open` | 有歧義、缺資料、衝突或尚待選擇 | 解決後才可轉 Confirmed |

若來源互相衝突，先依 [狀態與來源衝突規則](docs/collaboration/status-and-sources.md) 保留雙方，不做靜默覆寫。

## 導覽

- 產品：[`docs/product/`](docs/product/README.md)
- 功能：[`docs/features/`](docs/features/README.md)
- UI：[`docs/ui/`](docs/ui/README.md)
- 驗證：[`docs/validation/`](docs/validation/README.md)
- 協作：[`docs/collaboration/`](docs/collaboration/README.md)
- Prototype：[`prototype/`](prototype/README.md)
- Fixtures：[`fixtures/`](fixtures/README.md)
- Skills：[`skills/`](skills/README.md)
