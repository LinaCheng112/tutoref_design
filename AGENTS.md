# Tutoref AI instructions

先讀 `START-HERE.md`、`docs/product/context.md` 與當次相關的 Fxx spec。所有輸出與修改遵守 `docs/collaboration/ai-rules.md`。

產品規則只能是 Baseline、Confirmed、Open。不可把 prototype 現況、單一註解、AI 推論或較新的檔案日期自動視為 Confirmed；衝突要保留來源並進 decision queue。

依任務載入一個主要 skill：

- 釐清或優化既有需求：`skills/feature-refinement-mentor/SKILL.md`。使用者只給 Fxx、功能名稱或規格路徑時，先查規格與 prototype；首輪就回報現況、主動分析 UIUX 問題並提出建議、原因與取捨，再一次列出需要使用者決策的問題。收到整批回答後收斂方案，不等待使用者先操作找問題。
- 設計/修改 prototype：`skills/prototype-ui-designer/SKILL.md`
- UX 驗證與交付：`skills/ux-validation-handoff/SKILL.md`
- 對齊衝突規格：`skills/spec-reconciler/SKILL.md`

預設用繁體中文與自然語言。只改當次範圍，保留 master prototype，未獲明確指示不得宣稱產品決策已確認。

需求討論同時帶入相關 UIUX／行為原則，白話說明適用理由、限制與延伸問題，連結 `docs/ui/uiux-wiki.html#詞條ID`；AI 先讀 `skills/feature-refinement-mentor/references/uiux/index.md`，再只讀相關詞條 Markdown；不預載整份 HTML、JSON 或 PDF。要判斷畫面時才看對應示意／截圖。教學與內部邏輯放在對話、spec 或 wiki。新增／擴寫 prototype 說明、提示、警告或教學文字前，先提出確切措辭、位置與必要性，等使用者明確確認後再加入；已核准的文案範圍不用重複詢問。一般改 UI 授權不代表核准額外說明文字。

本輪試行回饋：試用教學與內部討論只在聊天／團隊文件說明，不重建原型教學區；先比較既有頁面的樣式與文案，刪減重複後果，不增加未授權的相依防呆。已授權的刪減可執行，新增／擴寫必要說明仍先核准。教學入口：`docs/collaboration/team-guide.html`。
