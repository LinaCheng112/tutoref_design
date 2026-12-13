# 版本、working copy 與交付規則

## 三層 prototype

| 位置 | 用途 | 可否直接改 |
|---|---|---|
| `prototype/source/` | 外部取得的原始檔，附來源與 checksum | 否；只新增原樣副本 |
| `prototype/master/` | 上次已接受、可供團隊檢視的基準 | 不直接改；由已驗收 working promotion |
| `prototype/working/<change-id>/` | 一次變更的實驗與提案 | 可以，需有 change package |

若只是設計提案，檔名/畫面明確標 `proposal`；不可把 Open 邏輯藏在互動中。

## Git 規則

- 一個變更使用 `change/<Fxx>-<short-topic>` 分支；小型文件修正可在共同協作分支。
- commit 以使用者可理解的結果命名，例如 `docs: clarify F02 role removal states`。
- 不 force push、不重寫別人的歷史、不提交真實個資/秘密。
- 提交前看 `git diff`、`git status`、連結檢查與 skill 驗證。

## Promotion 到 master 的門檻

1. Change package 範圍清楚。
2. 規則狀態與來源齊全，Open 邏輯沒有偽裝成定案。
3. 相關 scenario/test 跑過，結果記錄。
4. Product/UIUX 接受畫面；涉及資料/權限/狀態者已由 owner 確認。
5. 把原 master 版本保留在 git history，更新 master 的 provenance。

## 給開發的 handoff 六欄

1. **Why/Scope**：為什麼、包含與不包含。
2. **Confirmed changes**：真正要實作的規則。
3. **Prototype**：master/working 路徑與畫面狀態。
4. **Data & edge cases**：資料影響、空/錯誤/權限/部分成功。
5. **Acceptance**：scenario/test IDs。
6. **Open/non-blocking**：不阻擋本次與會阻擋的問題分開。
