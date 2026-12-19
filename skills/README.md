# Skills

四個 skill 的核心內容不依賴特定 AI 工具；`SKILL.md` 可被 Claude、Codex 或其他能讀 repository 的模型直接載入。`agents/openai.yaml` 只是 Codex/OpenAI 介面的選用 metadata，不改變核心流程。

| Skill | 何時用 | 主要產出 |
|---|---|---|
| [Feature Refinement Mentor](feature-refinement-mentor/SKILL.md) | 給功能名稱、Fxx 或 spec 路徑，想看懂或優化既有流程 | 首輪就分析 UIUX 問題、提出建議與原因，再一次列決策問題；收到回答後收斂 |
| [Prototype & UI Designer](prototype-ui-designer/SKILL.md) | 已有 scope，要做 working UI | 先說明設計判斷，再做 functional proposal、states、CHANGE |
| [UX Validation & Handoff](ux-validation-handoff/SKILL.md) | 已有 proposal，要驗證/交付 | 主動審查與改善建議、results、change package；區分功能通過與易用性證據 |
| [Spec Reconciler](spec-reconciler/SKILL.md) | 來源衝突或規則不確定 | evidence map、衝突選項的 UX 影響與建議、status、sync list |

實際 Claude/Codex 載入方式見 [AI collaboration rules](../docs/collaboration/ai-rules.md)。

只需說「請帶我優化 F01」，不需先操作找問題。具體討論示範見 [F01](../docs/examples/F01-requirements-discussion.md)。

四個 skills 共用 [人類版介面對照百科](../docs/ui/uiux-wiki.html)。AI 先讀 [精簡索引](feature-refinement-mentor/references/uiux/index.md)，再只讀相關的詞條 Markdown；不預載 HTML、整份 JSON、所有詞條或 PDF。討論時解釋相關原則、適用限制與思考問題，不把教學塞入產品 UI。新增 prototype 說明文字前，先取得使用者對具體文案、位置及必要性的確認。

本輪試用整理：Mentor 先分析再整批提問；Designer 優先共用樣式與刪減重複文案；Validation 區分目前與歷史結果、頁面巡覽與完整任務；Reconciler 同步舊教學與決策狀態。F01 現況以 spec 為準，不把歷史示例的 Open 問題重新詢問。人類的 [step-by-step 教學](../docs/collaboration/team-guide.html) 包含通用填空模板及收合的 F01 完整例子，不需要 AI 每次讀整份 HTML。
