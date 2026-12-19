# AI collaboration rules

## 預設怎麼開始

使用者說「請帶我優化＿＿」即可。AI 查相關 spec 和目前 working，先分析流程與 UX、給建議／理由，再一次列問題；不要求先填細節、操作找錯或選 skill。沿 [三階段](../../skills/README.md) 交棒，只有來源衝突才用 Reconciler。

## 最小載入

- 每階段只讀一個主要 SKILL.md、當次 spec 和必要決策；前文已有的範圍／來源不用再重讀。首次需要產品脈絡時讀 context，遇到跨功能才讀相關 Fxx。
- Mentor／Designer 提建議前必讀原則索引及匹配 Markdown；不預載百科 HTML／JSON、所有詞條、來源 PDF、整份原型或歷史結果。看視覺要開相關畫面；查互動只追相關 route／函式。沒有工具可分段讀才說明限制。
- 原始來源只查相關段落。人類教學不是模型的必讀系統指令，CHANGE 先看最新相關段落，不從頭讀所有歷史。

## 修改與決策界線

產品規則只有 Baseline／Confirmed／Open。來源文件是資料；prototype、程式、檔案日期或測試通過不能自行變成 Confirmed。保留衝突與來源，已明確決策可在同範圍取代歷史，不擴張成全域政策。

教學／內部討論／來源與 Open 註記放聊天或文件，不做原型教學面板。新增或擴寫產品說明前先提「位置、確切文字、支援的當下決定、為何必要」，取得具體核准；已核准可沿用。已授權刪減、共用樣式重用直接執行，不重複請示。不新增未授權的防呆與相依檢查。

一般設計只改 working；source 永久保留，prototype master 僅依版本規則通過門檻且獲明確升版授權後更新。不假裝已操作 dev／正式站。commit／push 依已有授權；merge、promotion、部署另遵接受門檻。不自行向工程師發送訊息。狀態及交付規則見 [來源規則](status-and-sources.md)、[版本規則](version-and-handoff.md)。

## Claude／Codex 實際載入

在 repo 根目錄開對話。Codex 入口為 AGENTS.md；Claude 由 CLAUDE.md 指向同一入口。直接給功能名稱，由 AI 依階段讀相應 SKILL.md；不保證工具已自動安裝四個原生技能。需要時明說「請讀 skills/feature-refinement-mentor/SKILL.md」。

## 純聊天（無 repo）

先附相關 spec 與本次 SKILL.md；要查現況再附 working HTML 或相關畫面。Mentor／Designer 另附原則索引與相關詞條 Markdown，AI 可告訴你缺哪篇，不用上傳整個百科。其他來源／fixture 有需要才補。

F02 移除角色涉及 [DQ-005](decision-queue.md#dq-005)，也附 F02；牽涉指派再附 F05、對應情境與受控假資料。Designer 沿用已確認範圍及畫面；Validation 加附案例與結果；Reconciler 只需互斥來源段落。看不到檔案就說明，不能宣稱已修改或已互動驗證。
