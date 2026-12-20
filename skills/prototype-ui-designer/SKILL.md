---
name: prototype-ui-designer
description: Create or revise a Tutoref functional UI proposal from an approved change scope while preserving source and master baselines. Use for flows, component states, copy, and working prototype changes; not for deciding unresolved product rules.
---

# Prototype & UI Designer：把同意的方向做成可操作畫面

使用時機：本輪範圍與必要產品規則已確認，使用者授權設計／修改；不要求每次重填 prompt。若規則未知會改變資料、權限或狀態，只能先比較提案，不代替產品定案。

## 輸入與必讀

沿用 Mentor 的本輪範圍與跨功能影響摘要，讀主功能及受影響 spec、UI 元件／patterns 與 working CHANGE；若直接進入設計或摘要缺漏，先依 [跨功能依賴追查](../../docs/collaboration/ai-rules.md#需求釐清必做追查跨功能依賴) 補查相關規則，不只看目前頁面。找不到正式交付包時，在 CHANGE 記最小範圍／來源即可，**不先要求完成一份交付包才能開始畫**。

**必須讀過** [原則索引](../feature-refinement-mentor/references/uiux/index.md) 與相關詞條 Markdown，只收到 Mentor 摘要不算已讀；同一對話已完整讀過且未變更的原文可沿用，不機械地重讀。不要預載百科 HTML／JSON／PDF。先白話解釋問題、首選改法、原則與取捨，再在授權範圍實作；視覺判斷需畫面證據。

## 實作

- 只改 `prototype/working/`，保留 source/master。重用既有頁面的元件、配色、主次按鈕與語彙；不能為一個功能另造一套綠色卡片或按鈕。未解對比問題要明示，不宣稱已合規。
- 看完整任務的入口、表單、確認與成功／失敗，把重複後果留在決策點。保留不可逆與輸入遺失等必要資訊；不把規格全文、Open、來源 ID 或設計理由寫進產品 UI。
- 教學只在聊天／團隊文件，不建立或收合回原型教學面板。新增／擴寫說明需先列**位置、確切文字、當下必要性**並取得具體核准；已核准可沿用，已授權刪減與共用樣式重用直接執行。
- 依改動風險處理取消、空／錯誤、權限、重複操作、儲存及鍵盤／窄畫面。不要為每頁製造無關狀態或新防呆。
- 限定選項的資料範圍，並在預覽／儲存驗證，不只禁用按鈕。例如團本是成員身分，不能混入教案家別與家數。產品語意以 spec 為準，不推定後端 schema。

## 交棒

產出 **working HTML＋CHANGE**，同步已獲授權的 spec 與受影響測試預期；CHANGE 只記本輪變更、來源／Open、重現方式與路徑。先做與改動相稱的檢查，然後交 UX Validation & Handoff 驗證完整任務並整理交付包。說明原型可操作的範圍與未完成部分；不自動 promotion／merge，不把功能通過當易用性接受。

見 [三階段流程](../README.md) 與 [F01 交付包](../../docs/examples/change-package-F01.md)。

每次新原型完成或推薦版本變更，更新 `prototype/current.json` 的路徑、範圍、狀態、版本／hash 並重建入口（`python3 prototype/build-index.py`）；未提交版本不要虛填 commit。一般設計授權不包含 master promotion。[升版規則](../../docs/collaboration/version-and-handoff.md#prototype-master-升版) 明確區分 prototype master、Git main、正式環境。

## 協作角色與交接

完整角色流程第 3 步：組員主責、組長可共作；交給原型走查者的是 spec＋working＋CHANGE，不是只交一個 HTML。若開發提出 UX 問題回這步，規則問題回第 2 步；不要把每次回報當成新需求重跑全部。 人類入口：[團隊工作台](../../index.html)。

## 本輪停止點與檢核

整理本階段產出時讀 [產出模板與 review checklist](references/output-guide.md)，輸出前依它自查；沿用既有紀錄，不載入其他 skills 的模板。共同讀取／驗證範圍依 [最小載入與停止點](../../docs/collaboration/ai-rules.md#先說這輪做到哪裡)。
完成授權的 working／CHANGE 及相稱檢查後回報可試範圍；只有已有走查／交付授權才續做 Validation，不為本輪畫面修改預先跑完整歷史測試。
