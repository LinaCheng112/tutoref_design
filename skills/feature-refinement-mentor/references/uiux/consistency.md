# 一致性與慣例 / Consistency and Standards

類型：經驗法則；查核：2026-12-19
本檔是按需閱讀的文字摘要；不包含 UI 的實際像素與 CSS，不能據此宣稱完成視覺檢查。

## 核心意思
相同的概念、狀態與操作，用一致的名稱及方式呈現，減少重新學習。

## 適用與判斷
同樣的按鈕有不同意思，或不同頁面對同一個狀態用不同名稱時。

比喻：同一棟樓的指示牌若使用同樣規則，就不必每層重新猜一次。

## 具體介面對照
情境：訂單管理清單。任務：對多筆訂單做同一操作。
比較重點：同語意維持同名稱與樣式。

### 不佳示範（此情境）
- 訂單管理
- 同列
  - #A2048
  - 按鈕：打開（secondary）
- 同列
  - #A2049
  - 按鈕：詳情（primary）
- 同列
  - #A2050
  - 按鈕：GO（danger）

問題：同一動作忽然改名與改成警示色。

### 改善示範
- 訂單管理
- 同列
  - #A2048
  - 按鈕：查看訂單（secondary）
- 同列
  - #A2049
  - 按鈕：查看訂單（secondary）
- 同列
  - #A2050
  - 按鈕：查看訂單（secondary）

### 為什麼這樣改
- 減少對行為差異的猜測。
- 危險操作仍應與一般檢視區分。

## 適用邊界
不是所有操作外觀都相同。不可逆操作與日常儲存需要適當區別。

## 討論時的教法
先提出建議與原因，再用下面的問題幫使用者思考；不要只丟術語、要求先找問題或先讀完百科。
同一個詞是否真的代表同一件事？不同後果是否被同一個按鈕名稱掩蓋？

教學留在對話；新增／擴寫 prototype 的說明、提示、警告前，先提確切文字、位置與必要性，等使用者確認。

## 來源與延伸閱讀
- [NN/g · Consistency and Standards](https://www.nngroup.com/articles/consistency-and-standards/)
- [Figma · UI design best practices](https://www.figma.com/resource-library/ui-design-principles/)

[人類版 HTML 對照](../../../../docs/ui/uiux-wiki.html#consistency)

[回到索引](index.md)
