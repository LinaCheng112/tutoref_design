# F01 開期流程 working v1

本檔保留歷次實作當時的紀錄，後續章節優先；現行提交範圍與驗證見 [本輪交付](../../../docs/collaboration/release-20261219-f01-trial.md)。歷史的「尚未 commit／push」不代表交付後的遠端狀態，請以 Git 紀錄與實際回報查核。


日期：2026-12-19（Asia/Taipei）。狀態：**Working，待使用者實際試用；不 promotion 到 master**。

## Why / Scope

把本輪已確認的開期規則整理成可操作流程，確認管理帳號開期、組長準備時程、新期驗收鎖定與舊資料保存的關係。沿用完整 v15 的導覽、元件和其餘功能，不重做其他 Fxx。

## Confirmed / Sources

- [F01 spec](../../../docs/features/F01-cycle-management.md)、[SRC-F01-REVIEW](../../../docs/sources/F01-review-20261219.md)。
- 新規則取代舊來源在 F01 的衝突：只管理帳號、自動下一期、完整確認句、未完成提醒、立即切換、保存但隱藏舊驗收 UI、成員重建、正式標準各 v1、組長開期後設時程。
- 開期成功留設定，不增加三個後續入口、不新增公告／通知。檢索與收藏保留；未公開舊教案不得誤公開。
- 原始及 master SHA-256 均應為 `45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5`。

## Prototype / 怎麼試（約 10 分鐘）

打開 [prototype.html](prototype.html)，不需伺服器。預設為管理帳號、27 冬，使用虛構資料。

1. 按「開始新的一期」。檢查 27 冬→27 夏及未完成驗收提醒。先取消一次，重新打開並輸入「新的一期我來啦！」建立。
2. 確認仍在設定頁，新期時程空白、成員為空；沒有三個額外入口。管理帳號無法設定日期。
3. 展開頁面下方「F01 試用工具」。按「模擬舊期頁面送出」並儲存，會看見「目前已切換期別」，不會改到舊期快照。這是單頁模擬，不是真實多使用者連線。
4. 從既有「成員管理」可手動新增；若只想快速試 F01，按試用工具的「重新載入本期假名單」，模擬本期重新匯入。此工具不沿用舊角色，也不寄信；F02 認領與 DQ-005 仍未定案。
5. 上方角色預覽切為「教案組長」，從右上使用者選單進「設定」。先填兩項並儲存，再進「本期驗收管理」，確認仍未開放。
6. 回設定填完四項；試用工具有「代填四項日期」，仍需按正式表單的「儲存時程」。日期與模擬時間均以台北時間顯示。
7. 切成「撰寫者」→「家內教案」→上傳。原型使用示意 PDF，不需真實檔案；按上傳並解析、確認上傳。切「家長」可送出該家初驗。
8. 改試用工具的模擬時間到初驗送件截止，再上傳／送件，觀察截止提示。這部分是 Open 日期方案試作。
9. 點「教案檢索」「已收藏教案」，確認既有公開資料仍可使用。用「重設：無未完成驗收」再開期，確認沒有未完成提醒。

重整頁面會還原；試用工具的重設也會清掉本次記憶體變更。除 F01 變更外，其餘頁面仍是 v15 Baseline/Open。

## Data & edge cases

- 以 `cycleHistory[舊期]` 保留完整舊期快照（含已保存草稿、成員、標準與紀錄），新期驗收集合另行初始化。公開教案與收藏持續存在，未公開教案不自動發布。
- 確認句完全相符、重複建立、同名下一期、錯誤期別格式、權限、過期操作及部分日期都有處理；沒有真實後端交易或失敗重試。
- 原型假資料來自 master 的 seed functions；重載新期名單是顯式試用工具，並非產品自動複製名單。未讀取 dev/prod 個資。

## Acceptance / 驗證

情境：[S01-01–06](../../../docs/features/F01-cycle-management.md)、[TC-F01-01–06](../../../docs/validation/test-cases.md#f01-工作副本)。

- Chrome 159 headless 實際 DOM 操作：原 33 項功能回歸與新增 8 項 UX 互動檢查，共 41 項檢查通過、無 JavaScript runtime error。含開期、取消、權限、重複建立、草稿保留、標準 v1、檢索收藏、新期日期門檻、實際上傳及家長送件、舊期送出拒絕。
- 日期方案的順序／精確截止測試只表示 proposal 互動符合當前設計；產品驗收 **Blocked · DQ-003**。
- 桌面 1000px／窄畫面 390px：檢視確認視窗與時程表單，可閱讀、捲動及操作。未做完整輔助科技稽核。
- 瀏覽器結果：[validation/results.json](validation/results.json)；執行腳本：[validation/browser-checks.js](validation/browser-checks.js)。

## Open / 交付限制

- DQ-003：時區、四截止順序、各動作鎖定邊界、修改時間與提醒口徑仍 Open，畫面與 spec 已標試作。
- DQ-005：維持 Open；F02-B 的產品驗收仍 Blocked，本次不變更移除最後角色的處置。
- 跨使用者／跨頁面的伺服器期別校驗、原子切換、永久保存、校時、網路失敗、稽核及公開歸檔 script 均未實作或驗證。後端需以請求期別比對 active cycle，不能只信任前端。
- 沒有更新 master，也沒有在測試站／正式站寫入。這份工作副本納入本輪 repository 交付；commit／push 以 Git 紀錄為準。

## 維護

`f01.js` 是 scoped overlay；`build.py` 驗證 master checksum 後，組成單檔 `prototype.html`，不覆蓋基準。修改 overlay 後執行 `python3 prototype/working/F01-cycle-management-v1/build.py`，再重跑驗證。

## 本輪 UI/UX 引導補強

依使用者對易用性與引導的回饋，加入 [設計審查與試用觀察](../../../docs/ui/F01-design-review.md)：確認資訊分組、非阻擋警告、期別層級、初驗／總驗表單分組、即時填寫進度、欄位錯誤定位、管理帳號唯讀摘要及鍵盤焦點。畫面中的藍色試用導覽屬教學，不是正式產品成功頁，也不新增三個後續入口。

視覺改動是 Working UI proposal；深綠主按鈕是局部對比改善提案，尚待 UIUX 接受。功能與焦點檢查不能證明易用性已驗收，後續由使用者依三段任務回報理解與停頓。日期規則仍 Open、DQ-005 仍 Open。

**後續使用者修正優先於前述引導方式：**原型內現存的藍色導覽、試用工具與部分長說明，是前幾輪的舊提案，不能視為已核准的產品文案。本次只整理交付，不自行新增或刪改這些 UI。下一輪應先在對話提出哪些保留／移出／精簡及確切文案位置，再依使用者確認修改。此項及日期 Open 未解決前，禁止 promotion 到 master；不可用既有 41 項功能通過宣稱符合新的文案確認流程。

Prototype & UI Designer 與 Feature Refinement Mentor 增補設計理由及引導要求。Skill Creator 的 quick_validate.py 因此環境缺 PyYAML 無法執行，改用 Ruby YAML 檢查 frontmatter、名稱、描述與檔案路徑；這不是行為品質驗證。


## 2026-12-19 本輪試行：移除原型內教學

使用者明確要求移除試用教學與內部討論，之後由聊天說明。本次移除 F01 藍色導覽、導覽按鈕、試用工具面板、工作副本徽章、日期 Open 註記及試作標籤；保留操作所需的既有確認後果、錯誤與狀態回饋。沒有另建教學頁或把文字收合回產品內。原有角色預覽保留作為切換測試角色的控制，內部情境 helper 僅供測試腳本呼叫。

這次變更只清理呈現；使用者本輪確認的規則尚待下一步整理設計方案並更新實作，不能把目前允許部分儲存、固定模擬時間、舊未完成判斷視為最新已確認行為。時間來源／時區語意仍需澄清；本輪不新增準備完成度相依檢查。此前 41 項結果僅代表舊版本，新的檢查結果需另行執行。master/source 不變。

本次清理後以本機 Chrome headless 執行 41 項回歸，全部通過、無頁面 JavaScript runtime error；新增呈現檢查確認沒有導覽、工具面板、內部註記及徽章。[清理驗證結果](validation/cleanup-results.json)。這不代表尚未更新的產品規則已通過新規格驗收。build 驗證 master checksum 不變，git diff --check 通過。Node 語法檢查因主機 Node／macOS 動態函式庫不相容未能執行，已以 Chrome 實際執行驗證。


## 2026-12-19 本輪確認後實作（優先於上方歷史紀錄）

範圍：[F01-R11／R13–R20](../../../docs/features/F01-cycle-management.md)、[SRC-F01-TRIAL-20261219](../../../docs/sources/F01-review-20261219.md)。四項時程一起儲存、嚴格遞增；缺項不儲存且保留原時程與當前輸入。依使用者選 B，以瀏覽器／電腦現在時間和本地時區判斷，到達截止分鐘即停止相應寫入；工作 HTML 不再使用固定模擬時間。組長改日期若會立即關閉操作，先以核准文案確認；取消不改，確認後套用，原資料不撤銷。舊頁面拒絕寫入時保留輸入。未完成提醒涵蓋已存在且應參與的教案，包括未交、待驗與尚需總驗；排除 scope 明確排除與已公布最終結果。沒有新增成員／標準準備完成度門檻。

核准文案只有兩處：缺項按儲存時「請填寫四個截止時間後再儲存。」；立即關閉操作的儲存前確認「儲存後，〈受影響階段〉將立即截止。已保存資料會保留。」及「取消」「儲存變更」。簡化已填 n/4 進度，只保留必要的未儲存回饋；教學／內部討論仍只在聊天。

DQ-003 產品規則已 Confirmed；後端整合、跨裝置時間資料、永久保存、跨使用者切期、歸檔 script 未驗證。現有資料模型無法推算尚未建立教案的缺交人數；不替 DQ-007 發明終止狀態。DQ-005 維持 Open，F02-B 產品驗收維持 Blocked。上述歷史日期 Open、部分儲存、固定模擬時間與內嵌教學設計已被本節取代；歷史結果不刪除。沒有更新 source/master，沒有操作 dev/prod。

六欄交付摘要：Why/Scope 是降低第一版狀態與教學負擔；Confirmed changes 為本節規則／核准文案；Prototype 是同目錄 prototype.html；Data/edge cases 含完整儲存、立即關閉確認、原資料與輸入保留；Acceptance 見 validation/README.md；Open/non-blocking 為上列工程整合與其他功能決策。畫面仍待使用者實際接受，不 promotion。

本輪驗證：Chrome headless 59/59 通過、頁面 runtime errors 為 0；見 [現行結果](validation/approved-results.json)。測試／日期說明見 [驗證 README](validation/README.md)。

交付檢查：本輪修改 Markdown 的 89 個本機檔案連結皆可解析到存在檔案；git diff --check 通過；source/master SHA-256 皆與原始基準一致。尚未 commit／push，等待本輪操作回饋。


## 2026-12-19 試用回饋：團本、全原型精簡與視覺一致性

依 [SRC-UI-COPY-20261219](../../../docs/sources/prototype-copy-review-20261219.md)，在這份 working 中精簡全原型 UI 文案。詳細診斷與項目見 [審查](../../../docs/ui/prototype-copy-review.md)、copy-edits.json；建置時 polish.py 對不可變 master 的記憶體副本套用確切替換，找不到來源即停止，不修改 master。members.js 提供團本選項與角色互斥／驗證；團本只出現在成員身分，不加入 FAMILIES，組長不再綁實際家別。

F01 設定區只留期別操作，確認 modal 縮為目標期別與兩點影響、未完成提醒及不可自行復原；刪除全形驚嘆號教學，確認句仍需完全相符。移除本輪之前額外的綠色卡片／主按鈕，統一回用共用 pattern。沒有新增說明 banner 或教學區。部分儲存、截止時間及舊資料規則不變。

目前本機 Chrome 87/87 通過、0 runtime errors；413 次可見角色／階段／route 走查涵蓋 13 routes，見 validation/polish-results.json。這是功能與呈現檢查，不代表正式環境與完整易用性驗收。DQ-005 仍 Open，F02-B 仍 Blocked；source/master 不變；尚未 commit／push。

本輪最終交付檢查：63 筆文案刪減資料／Python 語法有效；修改與新建 Markdown 的 117 個本機檔案連結有效。87 項全通過，source/master checksum 不變。尚未 commit／push。

## 2026-12-20 接受並升為 prototype master

本次使用者明確要求升 prototype master，F01／團本／文案範圍已接受。內容來源為 42f0c15，原 working 不改寫；新 master 僅改瀏覽器標題標識，腳本／樣式不變，結果見 [接受紀錄](../../master/ACCEPTANCE.md)。歷史重建改讀永久 source v15，避免未來 master 升版破壞此 working 的重現。DQ-005／DQ-013 與其他未接受功能維持原狀。
