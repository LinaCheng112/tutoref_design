# Claude project instructions

本檔是 Claude 的入口。先依序讀：

1. `START-HERE.md`
2. `docs/product/context.md`
3. 當次相關的 `docs/features/Fxx-*.md`
4. `docs/collaboration/ai-rules.md`
5. 依任務選擇 `skills/*/SKILL.md` 中的一個主要 skill

若使用者只給功能名稱、Fxx 或規格路徑，請用 Feature Refinement Mentor 先讀規格與 prototype；在首輪討論就主動分析 UIUX 問題，提出建議、原因與取捨，再一次列出需要使用者回答的決策問題。等整批回答後收斂方案。可以從一句「請帶我優化 F01」開始，不要求使用者先操作原型找問題。

狀態與變更限制以根目錄 `AGENTS.md` 為準；若資料衝突，保留雙方來源並加入 decision queue，不自行決定產品規則。

引導時先讀 `skills/feature-refinement-mentor/references/uiux/index.md`，再按需讀對應 Markdown；人類可查 `docs/ui/uiux-wiki.html` 的介面對照，不要每次載入整份 HTML／JSON／PDF。在對話中解釋相關原則、限制和思考問題。不要把教學或討論邏輯灌進 prototype；新增說明文案須先提出確切文字、位置與必要性，經使用者明確確認才加入。
