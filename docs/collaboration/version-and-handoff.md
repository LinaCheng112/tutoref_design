# 版本、working copy 與交付規則

## 三層 prototype

| 位置 | 用途 | 可否直接改 |
|---|---|---|
| `prototype/source/` | 外部取得的原始檔，附來源與 checksum | 否；只新增原樣副本 |
| `prototype/master/` | 上次已接受、可供團隊檢視的基準 | 不直接改；由已驗收 working promotion |
| `prototype/working/<change-id>/` | 一次變更的實驗與提案 | 範圍清楚且獲設計授權即可；交付時再完成 change package |

最新推薦版本由 [原型入口](../../prototype/index.html)／current.json 指向；working／proposal 狀態在入口與 CHANGE 明示，不把內部註記塞進產品 UI。

## Git 規則

- 一個變更使用 `change/<Fxx>-<short-topic>` 分支；小型文件修正可在共同協作分支。
- commit 以使用者可理解的結果命名，例如 `docs: clarify F02 role removal states`。
- 不 force push、不重寫別人的歷史、不提交真實個資/秘密。
- 提交前看 `git diff`、`git status`、連結檢查與 skill 驗證。

## Prototype master 升版

時機：完整角色流程第 5 步，UIUX 組員完成原型走查／交付包、UIUX 組長接受設計時，也就是 AI 三階段的「驗證與交付」結束、使用者實際接受這輪畫面後。**不必等工程實作完成。** 最新 working、功能檢查通過、push 或 merge 都不單獨代表接受。

升版需同時具備：

1. 本輪範圍、規則與來源明確，會影響本輪行為的 Open 已解決。
2. spec、prototype、test cases 與交付包一致。
3. 相關情境檢查通過，沒有本輪阻擋問題；未測工程範圍明確，不把本機 Pass 當正式站驗收。
4. Product/UIUX 明確接受畫面並授權升為 prototype master。

完整原型仍含其他功能 Baseline/Open 時，接受紀錄只列本次接受的範圍，不把整份內容都升為 Confirmed。若阻擋與本輪行為無法隔離，先不 promotion；不以「其餘未決」掩蓋會影響本輪的問題。

使用者可說：「我接受＿＿範圍的畫面，請確認升版門檻後升為 prototype master；其他 Baseline/Open 保留。」AI 應先完成範圍與證據核對，再執行已獲授權的升版，不因記錄格式再重複詢問相同授權。

升版操作：保留舊基準的 Git 歷史／來源 → 將接受的可操作版本及所需資產納入 master → 建立／更新 `prototype/master/ACCEPTANCE.md` → 更新 current.json 與原型入口。不能只改檔名或複製 HTML 就宣稱升版完成；此次新增入口本身不授權這些操作。

接受紀錄最小欄位：

| 欄位 | 填什麼 |
|---|---|
| 來源版本 | working 路徑、commit／版本、內容 hash |
| 接受 | 接受人、日期、明確接受的功能／情境 |
| 驗證 | case／結果連結、未測範圍 |
| 保留 | 不在本次接受範圍的 Baseline/Open、阻擋如何隔離 |
| 舊基準 | 可追溯的 Git 版本／來源 |

## 三個名稱的差別

| 名稱 | 用途 | 需要的動作 |
|---|---|---|
| prototype master | 團隊接受的設計基準，讓工程對照 | 畫面接受與 promotion；不等於已開發 |
| Git main | repository 的主要分支 | PR／分支合併；不代表所有內容已定案或已部署 |
| 正式環境 | 實際給使用者操作的產品 | 工程實作、測試與部署接受；不由原型升版自動完成 |

三者可在不同時間點完成；每項依各自授權。工程拿 working 討論或估算也可以，但須明示它尚未接受。

## 給開發的 handoff 六欄

1. **Why/Scope**：為什麼、包含與不包含。
2. **Confirmed changes**：真正要實作的規則。
3. **Prototype**：master/working 路徑與畫面狀態。
4. **Data & edge cases**：資料影響、空/錯誤/權限/部分成功。
5. **Acceptance**：scenario/test IDs。
6. **Open/non-blocking**：不阻擋本次與會阻擋的問題分開。

完整交接圖在 [團隊工作台](../../index.html)。設計接受後工程依包實作、dev 測試／分類回報、UIUX 確認 UX，最後依既有工程權責交付；不能把 prototype promotion 當成這些後續工作已完成。
