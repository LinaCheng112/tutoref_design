# 可近用性 / Accessibility

類型：包容性設計／平台指引；查核：2026-12-19
本檔是按需閱讀的文字摘要；不包含 UI 的實際像素與 CSS，不能據此宣稱完成視覺檢查。

## 核心意思
讓不同能力、裝置與使用方式的人，都能感知資訊並完成操作。

## 適用與判斷
設計或檢查任何互動，特別是彈窗、錯誤、顏色狀態與手機排版時。

比喻：只有樓梯的入口，不會因為標示很漂亮就變得人人可用。

## 具體介面對照
情境：聯絡表單。任務：找出錯誤並修正。
比較重點：不要只靠顏色。

### 不佳示範（此情境）
- 聯絡資料
- 欄位：Email｜值：lin.example.com
- 請檢查紅色欄位
- 按鈕：繼續（primary）

問題：只靠紅框，部分人無法判斷是哪個問題。

### 改善示範
- 聯絡資料
- 欄位：Email｜值：lin.example.com｜錯誤：Email 格式不完整，請包含 @。
- 按鈕：繼續（primary）

### 為什麼這樣改
- 加上可讀的欄位錯誤。
- 實作仍需焦點、語意與讀屏驗證。

## 適用邊界
不是只把字放大，也不是通過幾項 DOM 測試就可宣稱合規。Apple 的平台尺寸規範不能不分情境當成網頁標準。

## 討論時的教法
先提出建議與原因，再用下面的問題幫使用者思考；不要只丟術語、要求先找問題或先讀完百科。
不用顏色、不用滑鼠，或放大文字後，是否還能理解並完成這一步？

教學留在對話；新增／擴寫 prototype 的說明、提示、警告前，先提確切文字、位置與必要性，等使用者確認。

## 來源與延伸閱讀
- [Apple HIG · Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- [Figma · UI design best practices](https://www.figma.com/resource-library/ui-design-principles/)

[人類版 HTML 對照](../../../../docs/ui/uiux-wiki.html#accessibility)

[回到索引](index.md)
