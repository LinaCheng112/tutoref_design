# 視覺層級 / Visual Hierarchy

類型：視覺設計指引；查核：2026-12-19
本檔是按需閱讀的文字摘要；不包含 UI 的實際像素與 CSS，不能據此宣稱完成視覺檢查。

## 核心意思
用位置、大小、字重、留白與對齊，安排資訊被注意與理解的順序。

## 適用與判斷
畫面所有內容都一樣醒目，或主要動作被次要資訊淹沒時。

比喻：一份清楚的公告先讓你看到主題，再找到與你有關的細節。

## 具體介面對照
情境：出貨工作台。任務：先找到阻擋出貨的問題。
比較重點：同內容，調整注意順序。

### 不佳示範（此情境）
- 今日出貨
- 12 筆訂單
- 2 筆地址待確認
- 按鈕：處理地址問題（primary）

問題：每個內容同樣醒目，關鍵問題淹沒在總數中。

### 改善示範
- 今日出貨
- 2 筆地址待確認
- 按鈕：處理地址問題（primary）
- 12 筆訂單

### 為什麼這樣改
- 依任務重要性排序。
- 用字重和視覺強度分出層級。

## 適用邊界
不是每個區塊都放大或塗色。若處處醒目，就失去層級；Apple 平台樣式也不能原封不動套到網頁。

## 討論時的教法
先提出建議與原因，再用下面的問題幫使用者思考；不要只丟術語、要求先找問題或先讀完百科。
使用者第一眼應看到什麼？現在真的會先看到它嗎？

教學留在對話；新增／擴寫 prototype 的說明、提示、警告前，先提確切文字、位置與必要性，等使用者確認。

## 來源與延伸閱讀
- [Apple HIG · Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- Michael Filipiuk · UI Design Principles（使用者提供 PDF，未附原檔）；PDF 實際頁次：30, 77
- [Figma · UI design best practices](https://www.figma.com/resource-library/ui-design-principles/)

[人類版 HTML 對照](../../../../docs/ui/uiux-wiki.html#visual-hierarchy)

[回到索引](index.md)
