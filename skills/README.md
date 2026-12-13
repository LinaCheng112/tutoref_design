# Skills

四個 skill 的核心內容不依賴特定 AI 工具；`SKILL.md` 可被 Claude、Codex 或其他能讀 repository 的模型直接載入。`agents/openai.yaml` 只是 Codex/OpenAI 介面的選用 metadata，不改變核心流程。

| Skill | 何時用 | 主要產出 |
|---|---|---|
| [Feature Refinement Mentor](feature-refinement-mentor/SKILL.md) | 行為/角色/狀態仍模糊 | 小範圍提案、選項、DQ、acceptance |
| [Prototype & UI Designer](prototype-ui-designer/SKILL.md) | 已有 scope，要做 working UI | functional proposal、states、CHANGE |
| [UX Validation & Handoff](ux-validation-handoff/SKILL.md) | 已有 proposal，要驗證/交付 | results、critique、change package |
| [Spec Reconciler](spec-reconciler/SKILL.md) | 來源衝突或規則不確定 | evidence map、衝突、status、sync list |

實際 Claude/Codex 載入方式見 [AI collaboration rules](../docs/collaboration/ai-rules.md)。
