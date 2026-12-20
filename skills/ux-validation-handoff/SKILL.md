---
name: ux-validation-handoff
description: Validate a Tutoref change through controlled role-and-state scenarios, critique the UX, and assemble a concise development handoff. Use after a proposal exists; not for inventing expected behavior when product decisions remain open.
---

# UX Validation & Handoff：確認做對，整理工程接手資料

使用時機：已有畫面提案或 working，需要整理案例、執行走查或準備交付。依本輪請求選擇產出，不預設三件事全部執行；**不要求先有交付包才能驗證**。

## 驗證

先讀本輪 scope、跨功能影響摘要及相關 spec。只整理案例時讀必要案例／fixture 定義，不啟動環境；執行走查時才載入實際假資料與 [審查指引](../../docs/ui/critique-guide.md)。走查時主動提出有證據的 UX 問題、建議與理由，不只要求使用者找錯。需要原則時讀 [精簡索引](../feature-refinement-mentor/references/uiux/index.md) 和相關 Markdown，不預載百科。

依影響摘要選跨功能銜接及與改動相關的主要任務、權限、缺項／失敗及複雜資料情境；涉及寫入再看取消／重複／回復。每個 test case 記 **版本與環境、角色、前置資料、操作步驟、預期、實際結果／證據**。產品預期只取有來源的規則；Open 記 Blocked 或 Question，不由測試腳本反推定案。

區分三件事：可觀察的功能結果、專業設計判斷、真正使用者任務證據。13 個頁面能 render 不是 13 個任務完成，本機假資料 Pass 不代表 dev／正式站／後端交易通過。歷史結果不替代目前版本。根據來源核對新增文案與共用樣式，檢查相鄰畫面有無重複後果；團本等局部範圍不能污染其他模型。

## 產出與交付

1. 整理案例時沿用 [測試案例](../../docs/validation/test-cases.md)，只有本輪規則／範圍改變才更新相應預期；結果未執行記未測。獲授權執行時，本輪結果留一份紀錄，不在每份文件重貼同一結果。
2. 需要工程交付時才建立／更新 **一份 change package**：目的／範圍、Confirmed 規則與來源、working 版本／路徑、資料與例外、test cases／實際結果、Open／工程限制與下一步。規則全文指向 spec，畫面指向 working，避免複製三份。
3. 交付時告訴使用者應交給工程師哪些檔案、哪些可開始實作、哪些只能先討論，以及待誰決定；未實際傳送不能聲稱工程師已收到。可以先交付已確認部分，不必等整個 Fxx 全部定案。
4. commit／push 依已有授權；merge 與 master promotion 需各自符合授權和接受門檻。不得自行發送訊息給開發。

具體格式見 [F01 交付包](../../docs/examples/change-package-F01.md) 與 [可照做的 test cases](../../docs/validation/F01-test-case-examples.md)。正式環境未測就明寫未測；已知產品阻擋不可用通過數掩蓋。

驗證與交付結束後，只有本輪規則／文件／案例一致、檢查通過且 Product/UIUX 明確接受畫面並授權，才升 prototype master；不用等工程完成。依 [升版規則](../../docs/collaboration/version-and-handoff.md#prototype-master-升版) 記接受人／日期、來源版本、接受範圍、證據與保留未決，更新入口；無法隔離的本輪阻擋先解決。不把整份 Baseline/Open 升為 Confirmed，不把 promotion 當 Git main 合併或正式部署。

## 協作角色與交接

完整角色流程第 4–5 步由組員／AI 走查並交包、組長接受；第 7 步也可協助測試成員整理 dev 結果。工程成員可按案例測試而不用此 skill。交付包要寫交給誰、接受範圍、測試版本和回報路徑：程式缺陷→開發第 6 步，UX→組員第 3 步，規則→組員第 2 步；修正後複測。UX 接受不替代工程部署權責，也不宣稱流程 6–9 已完成。 人類入口：[團隊工作台](../../index.html)。

已接受後若 UX／規則改動，回原設計／決策步驟，同步 spec／案例、重新驗證並接受新範圍；不能直接把修正中的 working 覆蓋已接受 master。單純程式缺陷依原預期修復並複測，不要求重新走完整產品決策。交接紀錄只標目前待誰／下一動作，不另建一套任務管理系統。

## 本輪停止點與檢核

整理本階段產出時讀 [產出模板與 review checklist](references/output-guide.md)，輸出前依它自查；沿用既有紀錄，不載入其他 skills 的模板。共同讀取／驗證範圍依 [最小載入與停止點](../../docs/collaboration/ai-rules.md#先說這輪做到哪裡)。
先選與改動有關的案例及風險，記下為何需要擴大；不把所有歷史腳本當每次必跑。只要求整理案例時不宣稱執行，也不自動跑環境。完成授權驗證／交付後停止，升版仍需獨立接受與授權。
