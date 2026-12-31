# 設計與驗收技能在完整角色流程中的位置

人類只用 [團隊工作台](../index.html)，可看三種角色的完整交接。AI 的三階段對應步驟 1–2 的 Mentor、3 的 Designer、4–5 的 Validation & Handoff；開發／測試在 6–9 依工程流程執行，可直接使用自主驗收技能。

AI 工作順序：**Mentor → Designer → Validation & Handoff**。使用者不需每次指定 skill；AI 在換階段時簡短說明「現在做什麼、將交出什麼」。同一聊天沿用上一步內容和授權，不重填 prompt。

| 何時 | Skill | 最少輸入 | 產出 | 交棒條件 |
|---|---|---|---|---|
| 只有需求或想優化功能 | [Feature Refinement Mentor](feature-refinement-mentor/SKILL.md) | 功能名／spec 路徑 | 聊天中的範圍、跨功能影響、來源、Confirmed/Open、擬改流程 | 組員確認範圍並授權設計 |
| 要看可操作畫面 | [Prototype & UI Designer](prototype-ui-designer/SKILL.md) | 沿用範圍與規則 | spec＋working HTML＋簡短 CHANGE | 有可驗證版本 |
| 要整理案例、確認結果或交工程 | [UX Validation & Handoff](ux-validation-handoff/SKILL.md) | spec、working、CHANGE | 按請求產出案例／結果；需交工程才整理一份 change package | 本輪案例可照做；交付時工程知道範圍、證據及阻擋 |
| 本機或 dev 自主驗收、複測、依讀者整理既有結果 | [Autonomous QA](autonomous-qa/SKILL.md) | 目標環境與版本，或指定的既有報告 | 同一份報告分列 UI/UX 觀察、開發缺陷與待補測項目，交回第 7–8 步 |
| 任一階段來源互斥 | [Spec Reconciler](spec-reconciler/SKILL.md) | 互斥說法或路徑 | 一張衝突表；需追蹤才更新 DQ／spec | 回原階段，不另開固定關卡 |

沒有交付包也能開始設計和驗證；由最後階段整理。不要每階段重寫一份 spec／交付包。真正權威：規則在 spec，畫面在 working，預期在 test case，本輪執行結果與工程入口在 change package。

Mentor、Designer 都必須讀過 [原則索引](feature-refinement-mentor/references/uiux/index.md) 及相關 Markdown；同一對話已完整讀過且未變更可沿用，只收到摘要不算已讀。不預載 [人類版小百科](../docs/ui/uiux-wiki.html)、JSON 或 PDF。人類看 [完整角色流程與同頁小百科](../index.html)，工程看 [F01 真實交付包](../docs/examples/change-package-F01.md)。

Codex／Claude／純聊天共用相同 SKILL.md，實際載入見 [AI 規則](../docs/collaboration/ai-rules.md)。`agents/openai.yaml` 是介面 metadata，不是另一套工作流程。

原型查找：[團隊工作台](../index.html)；AI 讀 current.json。升為設計 master 的時機是驗證完成且畫面獲接受／授權，與 Git main 合併、正式部署分開；細則以 [版本規則](../docs/collaboration/version-and-handoff.md) 為準。

## 人的交接不能省略

組員負責整理／設計／原型走查並交出一份包；第 2 步組員自行決定方向／規則；組長於第 5 步接受設計、第 8 步確認 UX 結果，不介入第 2 步；開發／測試負責實作與 dev 證據，組長／組員核對 UX 差異。完整輸入／輸出與退回路徑由 [team-workflow.md](../docs/collaboration/team-workflow.md) 說明，不在每個 skill 重複整份。master、Git main、正式環境仍分開，接受設計不等於部署批准。

## 小題怎麼避免每次跑很久

只要求釐清就先做 Mentor，主動讀主功能及相關 feature、追查上下游依賴，交出現況／影響／建議／整批問題；有待決就等回答，尚未授權設計則停在討論，已無阻擋且明確授權就接著做；不自動做原型和完整驗證。已授權後才接著做下一階段。局部修正只重跑相關任務與必要回歸；涉及權限、資料與共用流程仍需足夠驗證。四個 skills 不是每次全部載入。

AI 的 [產出模板與 review checklist](../docs/collaboration/skill-output-templates.md) 已備好；組員不用先填表。規則、畫面、案例、交付包各保留一份，不每一步重新寫一套。若覺得慢，可直接說「先告訴我目前階段、已讀哪些檔案、還要做什麼」，不需要知道技術細節。耗時是否合理需看實際工作紀錄，沒有固定分鐘保證。

## 技能內的模板怎麼放

每個 SKILL.md 只保留任務、必要界線、交接與載入時機；該階段的產出模板及 review checklist 放在自己的 `references/output-guide.md`，產出／review 時才讀。F01 分析例子另放 Mentor 的 `references/f01-dependencies.md`，需要示例時才讀。團隊工作台連到 [人類查找頁](../docs/collaboration/skill-output-templates.md)，該頁只有索引，不重複維護模板。共用產品規則與協作規則維持原有單一來源。
