# START HERE

這套 v1 把「互動式 prototype 是主要溝通橋樑」改成「Functional Prototype + 輕量 living spec + 可重複驗證」。不要求成員寫程式，也不要求一次補完所有舊資料。

先看 [團隊圖文教學](docs/collaboration/team-guide.html)：通用步驟與填空提示在前，F01 完整工作範例／F02 未決案例需要時展開。

## 第一次使用（15 分鐘）

1. 讀 [產品脈絡](docs/product/context.md) 與 [AI 協作規則](docs/collaboration/ai-rules.md)。
2. 從 [F01–F09 索引](docs/features/README.md) 選本次只處理的一個功能。
3. 直接說「請帶我優化〈功能名稱或 spec 路徑〉」。AI 先讀現有資料、主動分析 UIUX 問題並提出建議、原因及取捨，再一次列出需要你決策的問題。你不需要先填 change package 或自行操作找問題。
4. AI 依任務選擇主要 skill，收到你的整批回答後收斂方案；準備交付時再協助整理 [Change package](docs/examples/change-package-F02.md)。載入方式見 [AI 協作規則](docs/collaboration/ai-rules.md)。
5. 開會前把真正需要人決策的項目放進 [Decision queue](docs/collaboration/decision-queue.md)。

遇到 AI 提到的設計關鍵字，可按 [UIUX 入門小百科](docs/ui/uiux-wiki.html) 查白話解釋與例子，不必先讀完。教學會在需求對話中進行；prototype 只呈現必要的產品內容，新增說明文字前需先確認確切文案與位置。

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

下一輪可依 [完整流程試用](docs/collaboration/end-to-end-trial.md)，直接說「請帶我優化 F01」。Mentor 與 Designer 均須先讀原則索引及相關詞條。
