# 元件清單與使用契約

## 原則

先重用程式與 prototype 已有元件；若外觀不同但用途相同，先記差異，不在 change package 內另造一套。元件文件描述「必須表達什麼」，不以硬編碼樣式取代設計系統。

不把規格全文或設計教學搬進元件。新增說明／提示／警告前，提出最短確切文案、放置位置與當下必要性，經使用者明確確認才加入；能以結構或命名解決時優先提案。原則與理由可連結 [入門百科](uiux-wiki.html)。

| 元件 | 必須表達 | 必測狀態 | 已知 baseline |
|---|---|---|---|
| App sidebar | 目前位置、依角色可見項、未讀數、目前登入者 | active、collapsed、無權限、badge | v15 有分組側欄與角色差異 |
| Page header | 頁名、期別/輪次、主要動作 | 長標題、無動作、窄畫面 | 期別顯示仍需全站檢查 |
| Filter bar | 已套用條件、清除、結果數 | 無條件、複選、0 結果 | v15 使用多選與 tags |
| Data table | row identity、排序/選取、空/錯誤 | loading、empty、partial、multi-house | 同人多家顯示仍有待確認方案 |
| Status chip | 使用者可理解的狀態，不只靠顏色 | 所有狀態、長文字、色盲 | v15 稍微加深文字色 |
| Modal / dialog | 影響範圍、確認/取消、focus | 500/760/1040、錯誤、忙碌 | v15 三種尺寸 |
| Drawer | 保留列表脈絡的詳細資訊 | loading、deep link、關閉返回 | v15 用於教案/家別明細 |
| Stepper | 多步匯入/上傳的進度與返回 | 驗證錯誤、重試、取消 | v15 新增成員與教案上傳 |
| Sticky action bar | 當前選取/送出摘要與唯一主動作 | 0、禁用、scroll | v15 家長送件 |
| Banner / inline alert | 狀態、影響與可行下一步 | info/warning/error/success | 不以 banner 代替正式狀態資料 |
| Audit/change summary | 儲存前/後具體變更 | no-op、partial fail、undo | v15 成員編輯有儲存前摘要 |

## 新元件前的四問

1. 現有程式或 prototype 是否已有同用途元件？
2. 差異是產品狀態還是純外觀？
3. 鍵盤、焦點、錯誤與窄畫面怎麼工作？
4. 若開發重用現有元件，spec 的必要資訊是否仍能成立？
