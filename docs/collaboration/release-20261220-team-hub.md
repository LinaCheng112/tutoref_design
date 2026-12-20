# 2026-12-20 工作台與完整角色流程交付

> 歷史紀錄，內容反映當時狀態。DQ-010／011／013 後續由 [DEC-F07-02](../sources/F07-decisions-20261220.md) 解決；現況以 living specs 與 decision queue 為準，不改寫當時測試結果。


歷史交付紀錄：本節描述 ad19320 工作台交付時狀態。其後使用者已授權 prototype master 升版，目前接受範圍見 [master 接受紀錄](../../prototype/master/ACCEPTANCE.md)。


分支 docs/mentor-prototype-first。本次提交前幾輪累積的 spec 對齊、協作簡化與入口整合；不合併 main、不升 prototype master、不部署。實際 commit／push 以 Git 紀錄與回報查核。

## 交付內容

- 根目錄 [index.html](../../index.html) 是唯一人類工作台：三角色泳道圖、每步輸入／操作／工具／產出／下一位、目前原型與同頁小百科。
- workflow.json 生成圖、卡片與 Mermaid／交接表；current.json 指向推薦原型並核對 hash。舊入口只轉址。
- 第 2 步由組員自行決定，組長不介入；第 5／8 步仍由組長接受設計／確認 UX。共用名稱不附個人稱謂。[使用者澄清](../sources/collaboration-workflow-20261220.md)。
- 四份 skills 與 AI 入口按需載入，解除先有交付包才能設計／驗證的循環；驗證階段整理一份交付包。
- F02–F09 補齊 F01 跨期／時程／通知聯動；F06 的儲存／更新來源衝突記為 DQ-013 Open，不擅改產品行為。
- [F01 工程交付包](../examples/change-package-F01.md) 與 [完整 test cases](../validation/F01-test-case-examples.md) 示範預期、現有證據與 dev 未測。

## 驗證與界線

提交前重建、檢查生成一致性、三角色交接／退回、同頁百科、轉址、skill YAML／路徑、文件互連與 git diff。瀏覽器結果：[team-guide-results.json](validation/team-guide-results.json)，執行方式：[驗證說明](validation/README.md)。

產品原型內容仍為 42f0c15；本輪未改產品 HTML，先前 87 項本機結果不代表新的 dev 驗收。source/master 保留 v15 原樣。F01 仍待設計接受，DQ-005／DQ-013 Open，F02-B 產品驗收 Blocked。沒有真實發信、合併、promotion 或部署。

歷史審查的大小數字、三步教學與「未提交」文字為當時紀錄，不代表本次遠端狀態。本檔不嵌入自身 commit hash，避免循環修改。

本輪實際檢查：工作台 17/17 Pass、無 runtime error；405 個本機文件／HTML anchor 參照有效；角色第 2 步為組員、第 5／8 步為組長；百科詞條有效、重建無差異、fixture JSON 與 Python 語法有效、git diff --check 通過。四份 skills／metadata 另以 Ruby YAML 驗證；Python quick_validate 缺 PyYAML，未宣稱該 validator 通過。

舊 prototype/index.html#promotion 已實際轉到工作台，舊 team-guide.html#phase-1 已轉到工作台並展開第 1 步；相容入口檢查通過。
