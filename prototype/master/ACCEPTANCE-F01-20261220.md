# Prototype master 接受紀錄：2026-12-20

> 歷史接受紀錄：僅反映 F01／團本／文案升版當時的範圍、未決與結果。最新接受狀態見 [ACCEPTANCE.md](ACCEPTANCE.md)；DQ-013 後由 DEC-F07-02 確認，不回寫當時結果。


## 接受與版本

- 接受／授權人：本工作對話的使用者（UIUX 組長）。
- 日期：2026-12-20（Asia/Taipei）。
- 來源：使用者在核對並推送工作台後，明確指示「升 prototype master」。依前述 F01／團本／文案脈絡，接受範圍限下表，不推定全產品規則定案。
- 設計版本：`prototype master 2026-12-20`；可操作檔案 [prototype.html](prototype.html)。
- 來源 working：[F01-cycle-management-v1/prototype.html](../working/F01-cycle-management-v1/prototype.html)，內容來源 commit `42f0c155814b63ba9e7436348dc5cd4ba17a8ba2`；升版前 repo 為 `ad19320cd27326b81410c05ba8c402d81501142f`。
- Working SHA-256：`433d8b558da7c5fda91ec8a1cd6cbfca289b937fd4e67307c41c6616b18b999f`。
- Master SHA-256：`75bfa1a311aa40d67e212f967c9c788fd5455597639a50b0ef8993b122d5f244`。僅瀏覽器 title 改為 master；腳本／樣式與來源 working 相同，沒有新增業務邏輯或產品說明。

## 本次接受的設計範圍

| 範圍 | 規則／情境 |
|---|---|
| F01 開期 | 管理帳號自動下一期、確認句、未完成提醒、不阻擋、立即切換；舊資料保存／停止寫入／舊驗收 UI 隱藏；檢索收藏保留 |
| F01 新期準備 | 成員重新建立，正式初驗／總驗標準各為 v1，草稿留舊期；不新增成功頁三入口、不通知其他使用者 |
| F01 時程與過期表單 | 四項完整一起儲存、嚴格順序、電腦時間 B 到截止分鐘停止操作；提前立即關閉先確認，舊期拒絕寫入保留當前輸入 |
| F02 團本身分（僅 R13） | 教案組長跨家別使用團本；團本僅此角色，一般家別不用組長角色；可另有一般家別身分，團本不加入教案家數 |
| 本輪呈現 | 已整理的文案刪減、移除內部教學／Open 註記、沿用共用配色與 pattern；必要風險與兩處已核准提示保留 |

規則權威：[F01](../../docs/features/F01-cycle-management.md)、[F02-R13](../../docs/features/F02-member-management.md)；工程入口：[交付包](../../docs/examples/change-package-F01.md)。設計接受不是完整真人可用性研究、工程完成或正式站驗收。

## 未接受內容與阻擋隔離

- DQ-005 仍 Open；F02-B 移除最後角色後的既有教案／指派處置仍 Blocked。本次僅接受團本合法組合，未接受角色清空／退團處置；不以同一 HTML 有此頁面作為交付依據。
- DQ-013 仍 Open；F06 自動儲存或手動暫存、完成後更新模型未決。本次只接受 F01 的日期／切期寫入邊界，不確認 F06 全表單狀態機。
- F03–F09 的其餘 Baseline/Open、同家限制、人數、認領／批次政策均未由本次升版定案。相關頁面作繼承基準參考，不是全部已接受設計。
- 原型只操作本機假資料。跨使用者同步、後端交易／永久保存、失敗回復、時區資料傳遞、歸檔 script 及 dev／正式環境仍未驗證，留給工程實作／測試。
- 已確認情境可獨立按案例驗證，未決情境不計為接受；若未來同一變更必須碰觸上述未決行為，先回第 2 步釐清，不可引用本紀錄聲稱已通過。

## 證據與重現

- [master 本機回歸結果](validation/results-20261220.json)：針對本次 master 路徑重新執行。含繼承功能的回歸，不能把所有 Pass 解讀為所有規則 Confirmed。
- [工作台互動結果](../../docs/collaboration/validation/team-guide-results.json)：推薦連結指向 master，接受狀態與角色／百科操作一致。
- 原型驗證可由 repo 根目錄執行：`python3 prototype/working/F01-cycle-management-v1/validation/prepare-checks.py /tmp/tutoref-master-checks.html prototype/master/prototype.html`，再用 Chrome 開檢查頁。腳本只在檢查頁注入固定時間；master 仍使用電腦現在時間。
- 未新增或宣稱本輪實際真人任務測試；舊畫面檢視證據仍依 [設計審查](../../docs/ui/F01-design-review.md)。

## 舊基準與授權界線

舊 v15 保留於 [prototype_1123.html](prototype_1123.html)，也可從升版前 `ad19320` 的 Git 歷史追溯；原始 source 永久不改，SHA-256 為 `45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5`。後續新設計先開 working，本 master 不作未確認探索。

本紀錄表示 prototype master 接受／promotion。Git main 合併與正式環境部署仍是其他動作，未由本次授權執行。第 5 步完成，可供第 6 步接手，不宣稱工程已收到或已開發。

本輪執行結果：master 本機回歸 87/87 Pass、runtime errors 為 0；工作台 17/17 Pass、runtime errors 為 0。標題正規化後 master 與來源 working 完全相同；來源 v15 未變。
