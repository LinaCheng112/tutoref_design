# F07 整合交付包：待 review 的 working

目前：朋友的工作成果已從 main b998070 整合並覆核；這份包供 UIUX 走查與 PR review，**設計未接受，未升 master，未授權工程部署**。原始完整 20 檔在 eea315c；後續 commit 為整合修正。

## 範圍與接手

初驗結果批次鎖定、解鎖更正／紀錄、更正公告、寄送失敗重試、新一輪初驗補驗與補送總驗。UIUX 組員先處理第 2 步未決規則；組長第 5 步接受設計，開發可先評估已確認範圍的技術限制。不是要求把整份候選原型照單實作。

- 規則權威：[F07](../features/F07-revision-and-rereview.md)；相關 [F04](../features/F04-submission-tracking.md)、[F05](../features/F05-review-assignment.md)、[F06](../features/F06-review-workspace.md)、[F08](../features/F08-notifications-and-attention.md)。F01 截止與切期保護保留。
- 畫面及怎麼試：[working CHANGE](../../prototype/working/F07-initial-result-remedial-v1/CHANGE.md)、[預設初驗已公告原型](../../prototype/working/F07-initial-result-remedial-v1/prototype.html)。隱藏示範進度／模擬按鈕，情境由獨立 URL 或測試建立。
- 來源：[朋友交付的決策摘要](../sources/F07-m3-review-20261220.md)，非逐字稿；只沿用明確記錄的決策，完整 Milestone、設計推論與後加說明不因此全部定案。
- 案例：[TC-F07-02–10](../validation/test-cases.md#f07-初驗結果發布與初驗補驗)；[本輪結果及限制](../../prototype/working/F07-initial-result-remedial-v1/validation/README.md)。57/57 行為檢查、728 個畫面組合及新增 20/20 回歸通過，0 runtime errors；不等同產品整體驗收。最終僅更正瀏覽器 title 為 F07 Working，除 title 外與完整行為測試版完全一致，另做標題檢查；兩版 hash 分開記錄。

## 本輪 review 處置

| 發現 | 處理 | 狀態 |
|---|---|---|
| 示範進度重新進產品畫面 | 隱藏進度與模擬按鈕，用文件 URL／測試切資料 | 依 F01-R20 修正；master 不變 |
| P6 說公告前都可補送，未交代 F01 截止 | 總驗上傳／換檔／補送沿用分鐘截止；跨截止確認拒絕且不顯示成功 | 既有截止保留；例外 DQ-015 Open／Blocked |
| 概括核准被延伸到後加說明 | 保留四組具體核准文案，刪重複解說；補驗結果公告內容不自動填未核准模板 | 基本標籤仍為候選 UI，待設計接受 |
| P1–P7 只寫待第 5 步接受 | 統一 Open、記 DQ-014／DQ-015；產品規則先由第 2 步確認 | 相關產品驗收 Blocked |
| 管理新動作只靠按鈕可見性、拒絕補送後外層仍可能回報成功 | 補動作端角色／已鎖定狀態檢查、確認期間身分／期別檢查、拒絕後不顯示成功 | 本機回歸通過；後端另驗 |

## 待誰決定與不能宣稱的事

- [DQ-014](../collaboration/decision-queue.md#dq-014)：P1–P5／P7 的限制、加入補驗、預設收件人／分配、可公開欄位，以及補送後加派方式，交第 2 步 UIUX 組員與開發補事實；目前只可走查候選。
- [DQ-015](../collaboration/decision-queue.md#dq-015)：總驗截止後才取得補驗通過資格的處置。原型先保留既有截止，不代替產品決策。
- 其餘：補驗再判補驗、標準版本、M4 更正／歸檔影響；DQ-005 與 DQ-013 不因本次解決，F02-B 產品驗收維持 Blocked。
- 開發需另驗交易、並行／冪等、失敗恢復、通知去重、永久保存及跨使用者權限；原型不寄信。
- 窄畫面仍有繼承的導覽問題；鍵盤／輔助科技及真人走查未完整驗收。圖像檢視不能代替真實任務證據。

master、current.json 與團隊工作台維持 main 的已接受基準。PR 只整合供審查，不代表設計接受或部署批准。
