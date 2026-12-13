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
2. 說「請讀 `skills/prototype-ui-designer/SKILL.md`，以 F02 和 scenario S02-04 為範圍…」。
3. 若用聊天介面而非專案，附上 `CLAUDE.md`、相關 Fxx spec 與該 skill；不用一次貼整個 repo。
4. 同樣要求只改 working copy，並回報來源/狀態與 diff。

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
