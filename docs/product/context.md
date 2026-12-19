# 產品脈絡

## 目標（Confirmed：使用者於參照對話明確排序）

1. 減少 UI/UX 與開發之間的需求誤解。
2. 減少雙週會議的溝通與決策成本。
3. 提升兩位 UI/UX 成員的獨立設計能力。

## 團隊現況（Confirmed：使用者陳述）

- 2026-12-20 更新：完整流程第 2 步由 UIUX 組員自行確認方向／範圍／規則，不需組長介入；組長在第 5 步接受設計、第 8 步確認 UX。[本輪澄清](../sources/collaboration-workflow-20261220.md) 取代原先由負責人主導的這部分流程。
- UI/UX 目前共同處理，負責人也參與討論，不只 review。
- 兩位 UI/UX 成員做過撰寫者、驗收者；僅一位曾做家長，且記憶可能不完整。
- 開發已有一版產品；等待 UI/UX 調整後精修。工程師發現邏輯/UX 問題時通常先詢問 UI/UX。
- 團隊共享 repository、測試環境與正式環境；Figma 與程式元件可能已不同步。
- 每人每週約 2–3 小時。初期可多投入建立共同知識，之後維護要低。
- 操作以自然語言為優先；成員不需懂程式。
- Functional Prototype 可以繼續作為主要視覺成果，複雜邏輯移到文件。

## 主要風險

- 資料散落，Notion User Story/Workflow 較新但未必最新。
- 所有人改同一份完整 prototype，缺少 working/master 與版本規則。
- 角色曾有實務經驗但不保證流程記憶完整，不能只靠印象補規則。
- 沒有情境矩陣/test cases 時，工程協助測試也容易只覆蓋第一時間想到的 happy path。

## v1 邊界

這是可以立刻試行的協作骨架，不宣稱已還原全部業務規則。F01–F09 中超出現有來源的內容一律標示 Open；試行的成功指標見 [試行指南](../collaboration/trial-guide.md)。

## 已知來源

| Source ID | 內容 | 日期/版本 | 信任方式 |
|---|---|---|---|
| `SRC-CONV-01` | 參照 ChatGPT 對話「改善UIUX協作流程」中的使用者回答 | 截至本次建立 | 使用者對團隊/目標的直接陳述可視為 Confirmed |
| `SRC-US-01` | 使用者貼出的 User Story List 片段 | 未知 | 明確決議可記錄；TBD/選項不可升級 |
| `SRC-MILESTONE-INITIAL` | 最初版本 Milestone 1–5 功能與後端驗收項目 | 日期未知 | 使用者明示與現在可能有許多差異，只作歷史 Baseline |
| `SRC-CHANGELOG-V15` | Prototype v15 更動紀錄、下一版建議、暫用預設、Open questions | 11/22–11/23 線索 | 依章節分層：現況=Baseline；待確認/預設/Open 不得升級 |
| `SRC-PROT-1123` | `prototype_1123.html`，頁面 title 為 Tutoref Prototype v15 | 11/23 檔名線索 | 可執行 Baseline；內含「決議」註解仍需對應原決策來源 |
| `ENV-DEV` | https://dev.tutoref.tw/ | 2026-12-13 登記 | 測試環境觀察來源，不等於規則 |
| `ENV-PROD` | https://www.tutoref.tw/ | 2026-12-13 登記 | 正式環境觀察來源，不等於理想規格 |

完整 provenance、checksum 與使用限制見 [來源登記](../sources/README.md)。
