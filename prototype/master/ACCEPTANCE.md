# Prototype master 接受紀錄：F07 · 2026-12-20

## 接受與來源

- 接受／授權人：本工作對話使用者（UIUX 組長），2026-12-20（Asia/Taipei）明確指示「我要升 master」。承接剛完成的 F07 走查／交付與已揭露限制，按下表明列範圍接受；未視為所有 Baseline/Open 定案。
- 版本：`prototype master F07 · 2026-12-20`；可操作檔案：[prototype.html](prototype.html)。
- 來源 working：[F07-initial-result-remedial-v1/prototype.html](../working/F07-initial-result-remedial-v1/prototype.html)，原型內容 commit `9923cfa83dd163efa5c2ccaa8493d251f75668c5`；升版前 repo commit `adb60beb28ff5c353e4f5ad81b527752cc225170`。
- Working SHA-256：`670ccd5f1cda9ea1fa5798f9fcc811c12fec310e9abf97e60f852105278b5ed9`。
- Master SHA-256：`c7e62f06b2bedf1cc707c6466b59f111abb67aaf1ef97396f0412a5c4c913fee`。只將瀏覽器 title 改為 master，正規化 title 後位元組完全相同；未增加業務邏輯、文案或試用教學。
- 前版：[F01／團本／文案接受紀錄](ACCEPTANCE-F01-20261220.md)；前版 master SHA-256：`75bfa1a311aa40d67e212f967c9c788fd5455597639a50b0ef8993b122d5f244`，可由升版前 `adb60beb28ff5c353e4f5ad81b527752cc225170` 的 Git 歷史還原。原始 v15 保留於 source／[prototype_1123.html](prototype_1123.html)。

## 本輪接受範圍

| 範圍 | 接受的流程／情境 |
|---|---|
| F07 結果管理 | 初驗／初驗補驗單筆與批次鎖定、理由解鎖、稽核紀錄、更正公告、公開時點與來源輪被使用後禁止更正（F07-R1–R9、R14） |
| F07 多輪補驗 | 個別更正只排除該教案；穩定候選可開輪；公告前追加且不改舊作業；手動再開後續初驗輪、無固定輪數上限，不自動循環（R10–R16、R21） |
| F03／F04 | 補驗沿首次初驗正式標準版本；最新草稿不改各輪正式送件快照；補送只追加；待處理回饋提醒可繼續，部分修改／不修改必填理由（F03-R7、F04-R9–R12、F07-R22／R24） |
| F05／F06 | 至少 1、自動預設 2、本人不可驗、自動避同家、手動同家警告可存；補驗優先來源輪合資格者；已發布輪的新教案儲存新分配才釋出與通知，不重平衡舊任務（F05-R8–R11、F06-R4） |
| F06 工作區與公開 | 手動暫存、鎖定前更新、鎖定後更正不重開驗收者；作者／家長僅看公開結果／回饋與驗收者編號，無分數、真名、更正理由（F06-R1–R3、F07-R23／R25） |
| F01／F04／F07 | 總驗補送依完整全期截止；組長可調整全期時程，無個別教案例外、不自動展延；總驗已公告不補進該輪。補驗無截止但完整時程／角色／切期檢查仍有效（F07-R19–R20） |
| F08／F09 | 公告保留，精確作者／對應家長與任務受眾；失敗手動重試仍失敗留名單；各輪快照與歷史保存，切期歸入舊期、UI 暫不回看（F08-R1–R5、F07-R26） |
| 繼承設計 | 前版 F01／團本／文案接受範圍延續，並適用本輪明列的 F07 聯動；其他頁面仍只作繼承 Baseline/Open 參考 |

規則權威：[F07 spec](../../docs/features/F07-revision-and-rereview.md) 與連結的 F01–F09；直接來源：[DEC-F07-02](../../docs/sources/F07-decisions-20261220.md)。交給開發：[F07 交付包](../../docs/examples/change-package-F07.md)。設計接受可供工程接手，不表示已實作或已傳送給工程師。

## 驗證與證據

- 來源 working [本輪結果](../working/F07-initial-result-remedial-v1/validation/README.md)：124/124 功能檢查（完整流程 57、跨功能 45、截止／權限 22）及 728 個畫面組合無錯誤；結果各有 working hash，不冒充 master 重跑。
- [本次 promotion 驗證](validation/F07-promotion-20261220.json)：記 master／working hash、title 正規化相等、固定基底後重建不變、master 路徑的瀏覽器檢查與工作台入口結果。僅 title 差異，因此不再重跑全部 124 項業務案例；直接在 master 做初始化／多輪及角色渲染回歸。
- 案例：[TC-F07 與跨功能回歸](../../docs/validation/test-cases.md#f07-初驗結果發布與初驗補驗)；受控資料與步驟見 working CHANGE。本機合成資料、測試時鐘與假寄送，不碰 dev／正式站。

## 保留未決與隔離

- **DQ-005 Open，F02-B Blocked**：本輪只檢查新指派資格，不接受失去角色後既有未完成／已完成教案或指派的處置。
- **M4／DQ-015 部分 Open**：只接受已公告總驗不補進該輪；之後如何另處理、總驗更正／補驗與公開收錄撤回未定，不列本輪產品驗收。
- **DQ-016 Open**：移除公告另議；本輪保留，依精確對象通知，與移除決策可隔離。
- 通知頻率／重試上限與其他 F01–F09 未列明規則仍待工程／產品；不得因本 HTML 含有頁面推定全產品已確認。
- 窄畫面繼承大側欄、完整鍵盤／螢幕閱讀器及真人易用性研究未驗收；本次接受不宣稱行動版或無障礙完整通過。後端並行、交易／冪等、真實檔案內容與不可變版本、永久保存、真實 Email、dev／正式環境未驗證。

上述 Open 不進本輪接受案例；未來變更如無法隔離，先回第 2 步釐清。歷史結果保持原狀態與 hash，不追溯改寫。

## 版本與授權界線

工作台／current.json 指向本 master；working 保留為來源快照。F07 builder 固定讀取已存在的 F01 working（含 hash 檢查）再套本輪 patch，避免對新 master 重複套用 F07。後續新設計另開 working，不能直接在此 master 探索。

第 5 步設計接受完成，可進第 6 步工程接手。本紀錄的升版授權僅涉及 prototype master；使用者後續另行授權「確認完 PR 描述無誤就可以合併」，Git main 的實際狀態見 [PR #4](https://github.com/LinaCheng112/tutoref_design/pull/4)。正式部署仍未授權，設計接受與合併不代表工程完成。
