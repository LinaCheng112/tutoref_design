# AI collaboration rules

## 一句話原則

AI 可以整理、提問、提出選項、修改 working copy 與做檢查；不能替團隊發明產品規則或把看起來合理的內容標為 Confirmed。

## 每次任務只需這樣說

> 請先讀 START-HERE、F02 與 Feature Refinement Mentor。我要處理「成員中途退團後既有驗收分配怎麼辦」。先整理已知、衝突與最多 3 個方案，不要直接改 master；最後給我需要決策的問題。

AI 開始前應回述：目標、範圍、使用的來源、哪些是 Confirmed/Baseline/Open、預計更新的檔案。若可從現有資料合理前進，不用要求成員填長表格。

## 四個 skills 的選擇

| 想做的事 | 載入 |
|---|---|
| 把模糊需求變成可討論方案與驗收條件 | `skills/feature-refinement-mentor/SKILL.md` |
| 做/改 functional prototype 與 UI 狀態 | `skills/prototype-ui-designer/SKILL.md` |
| 用 scenario/test 檢查並整理給開發 | `skills/ux-validation-handoff/SKILL.md` |
| 對齊 Notion、prototype、會議註解與程式現況 | `skills/spec-reconciler/SKILL.md` |

一次以一個 skill 為主，必要時再接下一個；不要同時產生四套重複文件。

## Codex 實際載入

1. Clone/open repository 根目錄；Codex 會讀取 `AGENTS.md`。
2. 在對話直接說「讀 `skills/feature-refinement-mentor/SKILL.md` 後處理 F02…」。若環境支援 repo-local skill，也可用 `$feature-refinement-mentor`；不支援時，明確檔案路徑就是標準載入方式。
3. 要修改檔案時說清楚「只改 working copy/spec，不改 master」。
4. 結束時要求列出：改了什麼、未改什麼、Open decisions、驗證結果、git diff。

## Claude 實際載入

1. 以 repository 根目錄開啟 Claude 專案；`CLAUDE.md` 是入口。
2. 說「請讀 `skills/prototype-ui-designer/SKILL.md`，以 F02 的 S02-04A 和 S02-04B 為範圍」。
3. 若聊天無法讀取 repo，先依下方清單附上本次資料。
4. 同樣要求只改 working copy，並回報來源/狀態與 diff。

## 純聊天載入（無 repo 存取）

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
