# AI collaboration rules

## 一句話原則

AI 可以整理、提問、提出選項、修改 working copy 與做檢查；不能替團隊發明產品規則或把看起來合理的內容標為 Confirmed。

## 每次任務只需這樣說

> 請帶我優化 docs/features/F01-cycle-management.md。

AI 能讀 repo 時，會先看規格、未決事項和現有 prototype。首輪就說明現況，主動指出流程或畫面的 UIUX 問題，提出建議、原因與取捨，再一次列出需要你決定的問題；不要求你先操作、找問題或填寫大量背景。你可以按編號一次回答，未知的寫「不知道」或「待確認」。收到回答後，AI 會重新評估設計並收斂共識。新需求也可以只從一句目標開始；尚未有畫面時先分析流程，不假裝已驗證視覺。

設計引導會在對話中說明「依據什麼 → 使用者可能卡在哪裡 → 建議怎麼改 → 為什麼 → 有什麼取捨」。試用操作只作後續驗證，教學留在聊天與團隊教學文件，不能代替 AI 主動分析。範例見 [F01 需求討論示範](../examples/F01-requirements-discussion.md)。你不需要額外寫「請做 UX review」才啟動這項引導。

## 邊討論、邊學設計

AI 會用相關的 UIUX 或行為科學概念解釋建議，並提供關鍵字、[百科詞條](../ui/uiux-wiki.html)與可選的延伸問題；不要求你先讀完整百科。AI 應說明原則如何適用、何時不適用，不能只列術語，也不能把經驗法則或心理研究當成產品決策證據。AI 先讀 [精簡索引](../../skills/feature-refinement-mentor/references/uiux/index.md)，再按需讀單篇 Markdown，不預載 HTML／JSON／PDF。純聊天可附上該篇 Markdown；要評估排版才另看對應畫面。百科每篇都有具體的不佳／改善介面，AI 應解釋修改差異，不能只丟抽象術語。

例如討論 F01 確認畫面時，AI 可先解釋「[辨識優於回想](../ui/uiux-wiki.html#recognition-over-recall)」：顯示目標期別能減少回想負擔；再問「使用者在確認前需要看見哪些對象與後果？」並提出自己的建議。這段教學留在對話，不直接變成產品畫面上的文字。

## 新增 prototype 說明文字前先確認

- F01 本輪試行特別要求：prototype 的試用教學／內部討論只在聊天中告知，不再建立或收合回原型教學面板。
- 完整產品規則、決策背景、設計理由、來源／Open 註記與教學放在對話、spec、CHANGE 或百科；先靠名稱、排列、分組與必要回饋處理理解問題。
- 任何新增／擴寫的說明、提示、警告或 banner，都先列出「畫面與位置／確切最短文案／支援哪個當下決定或風險／為何既有 UI 不足」，讓使用者一次確認該組具體提案後再加入。必要內容也要先確認，不因「重要」就自行寫入。
- 使用者已明確核准的文案與位置可沿用；不用逐次重問。一般「更新 prototype」授權或確認某項規則，不代表額外文案也被核准。等待確認時可繼續獨立、已授權的文件或版面工作。
- tooltip、收合區也屬新增內容，不能當成自動解決雜亂的方式。百科是本次明確要求的學習文件，不能因此自動嵌入產品。

已明確授權的刪減、精簡與既有樣式重用可直接執行；只有新增／擴寫說明需要核准具體文案，避免為例行修正反覆請示。先確認現有頁面與元件 pattern，不另造顏色或準備完成度檢查。

## 四個 skills 的選擇

| 想做的事 | 載入 |
|---|---|
| 看懂現有功能怎麼運作、討論要改哪裡或發現待決事項 | `skills/feature-refinement-mentor/SKILL.md` |
| 做/改 functional prototype 與 UI 狀態 | `skills/prototype-ui-designer/SKILL.md` |
| 用 scenario/test 檢查並整理給開發 | `skills/ux-validation-handoff/SKILL.md` |
| 對齊 Notion、prototype、會議註解與程式現況 | `skills/spec-reconciler/SKILL.md` |

一次以一個 skill 為主，必要時再接下一個；不要同時產生四套重複文件。

## Codex 實際載入

1. Clone/open repository 根目錄；Codex 會讀取 `AGENTS.md`。
2. 在對話說「請帶我優化 F01」或直接給規格路徑，依 `AGENTS.md` 讀 Mentor。若環境提供 skill 選單，也可從選單開啟同一套指引。
3. 要修改檔案時說清楚「只改 working copy/spec，不改 master」。
4. 結束時要求列出：改了什麼、未改什麼、Open decisions、驗證結果、git diff。

## Claude 實際載入

1. 以 repository 根目錄開啟 Claude 專案；`CLAUDE.md` 是入口。
2. 在對話說「請帶我優化 F01」。確認規則、範圍與畫面任務後，才切到 Prototype & UI Designer。
3. 若聊天無法讀取 repo，先依下方清單附上本次資料。
4. 同樣要求只改 working copy，並回報來源/狀態與 diff。

## 純聊天載入（無 repo 存取）

若只想討論方向，可以先說功能和目標。需要 AI 整理既有行為時，附主要 Fxx spec 加一份 prototype HTML 或相關畫面。只有 spec 時，AI 可以先整理文件與未決事項，並指出哪些原型行為還看不到。

附上 [START-HERE](../../START-HERE.md)、[產品脈絡](../product/context.md)、本頁、[F02](../features/F02-member-management.md) 和 [DQ-005 的目前狀態](decision-queue.md#dq-005)。涉及指派資格時也附 [F05](../features/F05-review-assignment.md)。每次挑一個 skill，再附表中對應的 `SKILL.md` 和資料。可以貼相關段落，保留檔名、ID 與狀態。

| 本次要用的 skill | F02 要加附的資料 |
|---|---|
| [Feature Refinement Mentor](../../skills/feature-refinement-mentor/SKILL.md) | [全域規則](../product/global-rules.md)、[資料關係](../product/data-relationships.md)。需要對照衝突時，補[來源登記](../sources/README.md)及原始段落。 |
| [Prototype & UI Designer](../../skills/prototype-ui-designer/SKILL.md) | [F02 change package](../examples/change-package-F02.md)、[元件](../ui/components.md)、[互動指引](../ui/patterns.md)、[情境矩陣](../validation/scenario-matrix.md)、[假資料](../../fixtures/scenarios.json)、[prototype 基準與 working 規則](../../prototype/README.md)。改現有畫面時加附相關截圖或 HTML。 |
| [UX Validation & Handoff](../../skills/ux-validation-handoff/SKILL.md) | [F02 change package](../examples/change-package-F02.md)、本次提案或畫面及版本、[情境矩陣](../validation/scenario-matrix.md)、[測試案例](../validation/test-cases.md)、[驗證策略](../validation/strategy.md)、[假資料與使用方式](../../fixtures/README.md)、[假資料 JSON](../../fixtures/scenarios.json)、[UX 審查指引](../ui/critique-guide.md)和[交付格式](version-and-handoff.md)。 |
| [Spec Reconciler](../../skills/spec-reconciler/SKILL.md) | [狀態與來源規則](status-and-sources.md)、[來源登記](../sources/README.md)、[詞彙表](../product/glossary.md)，以及要比對的兩方原始段落、日期或版本。原文缺失時請一併註明。 |

提示範例：「請依附上的 UX Validation & Handoff，先走查 S02-04A，再把 S02-04B 的產品驗收標為 Blocked · DQ-005。回傳可貼回 change package 的紀錄，註明哪些步驟實際跑過。」只有聊天材料時，可以交付文字或畫面提案。要宣稱檔案已修改或互動已驗證，需在有檔案或可操作原型的環境完成相應步驟。

## 硬性規則

- 不把檔案較新、prototype 已存在、工程已實作或某人留言視為 Confirmed。
- 不靜默解決來源衝突；保留兩個說法與來源，加入 decision queue。
- 不直接覆蓋 `prototype/source/` 或 `prototype/master/`。
- 不把 email、姓名、真實教案等個資寫進 fixture；只用受控假資料。
- 不做超出 change package 的順手重構。
- 沒有足夠來源時，提供選項與影響，不用「最佳實務」假裝產品答案。

## 建議輸出順序

1. 結論/建議
2. 已知與來源
3. 方案與取捨（最多三個）
4. Open decisions（可直接決策的問句）
5. 變更工件與驗證
