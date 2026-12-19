# 雙週 workflow（每人每週 2–3 小時）

## Week 1：釐清與提案

**30 分鐘共同 kickoff**：先選一個需求，例如「開始新的一期」或「進行初驗驗收」，由 Mentor 查資料後拆成這輪可完成的 1–2 個 scenario；確認本輪成功條件與 owner。

**各自 60–90 分鐘**：

- UI/UX A 用 Feature Refinement Mentor 整理現況、主動提出 UX 建議與原因，再一次列未決問題。兩位成員可共同討論，不要求固定 A/B 分工。
- UI/UX B 用 Prototype & UI Designer 做 working proposal 與狀態。
- Product owner 可參與設計討論，至少集中回答 blocking questions；開發補可行性/現況，不需參與所有細節。

**30 分鐘 synthesis**：Spec Reconciler 對齊來源、prototype、程式現況；產出 decision queue（最多 3 題）。

## Week 2：決策、驗證、交付

**45 分鐘決策會**：每題先看推薦方案與取捨；記錄決定、owner、適用範圍，不在會中共同修畫面。

**60–90 分鐘修正與驗證**：更新 working/spec/fixtures；UX Validation & Handoff 走 scenario matrix/test cases。

**30 分鐘 handoff**：開發確認 change package；只解釋 Confirmed change 與 blocking Open。通過門檻後 promotion 到 master。

若有 blocking Open，會議仍可交付已走查的情境、候選方案與阻擋紀錄供討論。受影響的行為等定案後再進實作與驗收。F02 如何拆開兩條路徑，見 [試行指南](trial-guide.md)。

## 非同步訊息最小格式

`[Fxx / Change ID] 需要誰在何時前做什麼｜1 句背景｜連結｜若未回覆的影響`

## 控制工時

- 每輪只做一個功能，不順手清全 repo。
- Decision queue 最多三題；其餘排下輪或標 non-blocking。
- 文件只更新變更的規則/情境，不重新寫整份。
- 同一內容只留一個 authority，其他地方只連結。
