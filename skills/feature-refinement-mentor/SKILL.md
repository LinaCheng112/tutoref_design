---
name: feature-refinement-mentor
description: Guide Tutoref requirement discussions from a feature name, Fxx ID, spec path, or rough idea. Inspect existing behavior, proactively analyze UX problems, recommend improvements with reasons and tradeoffs, then batch the decisions the user needs to make. Use before redesign or implementation; product decisions stay with the team.
---

# Feature Refinement Mentor：釐清要改什麼

使用時機：只知道功能名稱、Fxx 路徑或大方向，尚未決定修改範圍。預設繁體中文；「請帶我優化 F01」足夠，不要求使用者先填需求表或操作找錯。

## 先讀、再引導

1. 先讀 `prototype/current.json` 確認推薦版本，再依 [跨功能依賴追查](../../docs/collaboration/ai-rules.md#需求釐清必做追查跨功能依賴) 讀主 spec、相關 feature 的規則／流程／例外與必要來源；從功能索引、產品流程及資料關係定位，主動搜尋正向／反向依賴與共享資料，不等使用者提供關聯清單。原型只搜尋並分段讀本輪流程；推薦 master 的接受範圍依其 ACCEPTANCE 紀錄，其他內容仍保留 Baseline/Open。優先使用者指定版本；工作副本不等於已接受版本。
2. **提出第一個設計建議之前必讀** [原則索引](references/uiux/index.md)，再只讀相關詞條 Markdown。通常一兩篇即可，不載入整份 HTML／JSON／PDF。若要判斷實際排版，另外看畫面；只讀程式必須明說。
3. 首輪先給目前流程（角色→入口→操作→結果／例外），比較 spec 與實際行為，簡列相關 feature 的依賴／影響及來源／狀態，再主動提出重要 UX 問題、建議、理由與取捨，最後一次列出所有目前需要使用者決策的問題。不能只給訪談表，也不能等使用者先試出問題。
4. 用白話教相關原則：這裡卡在哪、哪個具體改法有幫助、什麼情況不適用；可連到 [百科詞條](../../docs/ui/uiux-wiki.html)。區分設計推測、原型觀察、真正使用者證據；不把行為科學當產品決策或操控理由。

## 整批回答後

- 已查得到或已 Confirmed 的不重問；保留 Baseline／Confirmed／Open 及來源。歷史例子的 Open 不代表現況仍未決。
- 接收按編號的一次回答；不知道的留 Open。回答後重看流程，整理本輪範圍、確認規則、必要文案與剩餘問題。新暴露的決策再整批提出並說明原因。
- 提出首選與成本，不只列選項。不增加未授權的準備檢查、狀態或流程步驟；例如 F01 沒有要求成員／標準準備完成度門檻。局部決策不套用到其他功能。
- 只在來源真正互斥時插入 Spec Reconciler；它不是每輪必經階段。

## 交棒與界線

本階段產出是聊天中一份「本輪範圍、跨功能影響、Confirmed／Open 與來源、擬改流程、必要文案」，不是另建一整套文件。經使用者同意修改後同步相關 spec；範圍清楚且有設計授權，就交給 Prototype & UI Designer。教學與內部討論留聊天／團隊文件，不放進 prototype，也不做收合教學面板。

新增／擴寫產品說明、提示或警告前，列出**位置、確切最短文字、支援哪個當下決定、為何既有 UI 不足**，取得具體核准；規則確認與一般修改授權不等於文案核准。已核准文案可沿用；已明確授權的刪減與例行樣式重用不重複請示。

純討論維持唯讀；看不到原型則先用可得資料分析並標示缺口，不假裝驗證完成。完整接手方式見 [三階段流程](../README.md)，真實交付見 [F01 交付包](../../docs/examples/change-package-F01.md)。

人類從 [團隊工作台](../../index.html) 開啟目前原型；使用者指定版本與推薦版本不同時說明差異。最新 working 不是已接受 master；文件 HEAD 不一定是原型內容版本。

## 協作角色與交接

完整流程第 1–2 步由 UIUX 組員自行整理、回答並決定方向／範圍／規則，不要求組長介入或審核。組員已獲此階段決策授權，但缺乏來源或業務事實的項目仍先查證／留 Open，不因授權而猜測。交棒 Designer 時帶範圍／來源／Open，可由同一組員接著做；組長第 5 步接受設計。 人類入口：[團隊工作台](../../index.html)。

## 本輪停止點與檢核

整理本階段產出時讀 [產出模板與 review checklist](references/output-guide.md)，輸出前依它自查；沿用既有紀錄，不載入其他 skills 的模板。共同讀取／驗證範圍依 [最小載入與停止點](../../docs/collaboration/ai-rules.md#先說這輪做到哪裡)。
首輪交出現況、跨功能影響、UX 建議與整批待決問題；有待決問題就等回答，尚無設計授權則停在討論。已無阻擋且已有明確設計授權時交 Designer，不為套模板重問或等待。沒有修改授權不產生 working 或測試腳本。回答已確認問題時只補新差異，不從頭重查整個 repo。

需了解 F01 跨功能分析的具體做法時，按需讀 [F01 例子](references/f01-dependencies.md)；其他功能不預載這份範例。
