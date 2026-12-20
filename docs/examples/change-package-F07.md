# F07 交付包：已接受的 prototype master

目前：**本輪明列設計已由使用者接受並升 prototype master；尚未部署**。可供工程接手已確認範圍，不代表已送給開發或已排入實作。接受與未決隔離見 [ACCEPTANCE.md](../../prototype/master/ACCEPTANCE.md)。

## 交付與接手

- 規則：[F07](../features/F07-revision-and-rereview.md) R1–R26；相依：[F01](../features/F01-cycle-management.md)、[F02](../features/F02-member-management.md)、[F03](../features/F03-acceptance-criteria.md)、[F04](../features/F04-submission-tracking.md)、[F05](../features/F05-review-assignment.md)、[F06](../features/F06-review-workspace.md)、[F08](../features/F08-notifications-and-attention.md)、[F09](../features/F09-history-and-reporting.md)。只按規則列的 Confirmed 範圍實作。
- 來源：[19 題＋公告保留回答](../sources/F07-decisions-20261220.md)；朋友原始摘要仍保留。P2 全輪阻擋、P4 家別群發、P5 不沿用來源驗收者已被本輪直接決策取代。
- 畫面：[prototype master](../../prototype/master/prototype.html)；版本、來源 hash 與接受範圍：[接受紀錄](../../prototype/master/ACCEPTANCE.md)。根目錄工作台推薦 master；[working CHANGE](../../prototype/working/F07-initial-result-remedial-v1/CHANGE.md) 保留來源與人類操作步驟。
- 驗證預期：[TC-F07-02–16／TC-F05-03／TC-F06-02／TC-F08-02](../validation/test-cases.md#f07-初驗結果發布與初驗補驗)；受控資料：[fixtures](../../fixtures/README.md)；**本輪執行結果／hash／限制以 [validation](../../prototype/working/F07-initial-result-remedial-v1/validation/README.md) 為準**，此包不重貼測試數字。

## 這輪包含

初驗批次鎖定、理由解鎖與更正紀錄／公告；個別更正隔離、補驗輪追加與多輪歷史；來源驗收者、全輪人數與同家政策；不可變正式快照、首次初驗標準參照、手動暫存與鎖定前更新；匿名公開回饋；總驗補送／全期截止及儲存新分配後釋出任務；精確通知與手動重試仍失敗名單。

## 尚未決定與工程需確認

- DQ-005 Open，F02-B 驗收 Blocked；不順便決定失去角色後既有任務與紀錄如何處置。
- M4／DQ-015：總驗公告後不加入本輪，但之後怎麼處理、總驗更正／補驗、歸檔撤回尚未決定；不可照候選猜做。
- DQ-016 公告移除 Open；這輪明確保留公告。重試頻率／上限待工程設計，不新增自動重試。
- 開發需驗正式檔案不可變版本、資料表與來源輪參照、交易／並行／冪等、通知去重、權限與永久保存。單頁記憶體 guard 和假寄送不是後端保證；dev／正式站未測。
- 窄畫面側欄、鍵盤／輔助科技、真人任務尚未完整驗收；目前結果不等於整體易用性接受。

下一步：第 5 步接受已完成，工程依 master、spec 與案例接手第 6 步；依 dev 結果回報程式／UX／規則問題，組長在第 8 步確認實作 UX。交接不等於工程已收到或已部署；規則問題回第 2 步、畫面問題回第 3 步。使用者後續已授權核對描述後合併，Git main 的實際合併狀態見 [PR #4](https://github.com/LinaCheng112/tutoref_design/pull/4)；合併不代表部署。
