# 互動 patterns

## List → detail → edit

列表負責找資料，drawer/modal 負責理解，編輯明確進入 edit mode。關閉後回到原篩選、頁碼與捲動位置。適用成員、教案、送件與分配。

## Preview before consequential changes

對開新期、家長送件、批次覆寫、發布任務/結果、移除最後角色：先列出範圍、會變與不會變、不可逆處；Open 風險留在討論／交付文件，不放成產品 UI 註記；確認按鈕用具體動詞，不只寫「確定」。

## Draft → check → publish/adopt

適用驗收標準、驗收表單、公告。draft 的可見性與生效時點需由 spec 定義；不能只靠按鈕名稱推定。v15 的標準草稿/採用可作 Baseline pattern。

## Selection + batch

未選取時不顯示批次提醒區；選取後顯示數量與影響。`不變更`、`清空`、`覆蓋` 必須是不同選項。部分失敗要列出未成功項目，不顯示整批成功。

## Snapshot + lock

送件/發布若使用不可變快照，UI 清楚顯示「送出時版本」、鎖定範圍與下一次可編輯時點。v15 另有家長送件鎖定與全團上傳鎖定兩種概念，後者是否保留仍 Open，不得混用。

## Two views, one model

分配的「從教案」與「從驗收者」只改觀看方式，數量與 underlying assignments 一致。切換檢視不可遺失未儲存變更；若目前實作不支援，需明確阻擋或提示。

## Empty / unavailable / zero

「資料為 0」「篩選後無結果」「尚未開放」「無權限」「載入失敗」使用不同說明與下一步。不要用空白表格統一代替。

## Progressive disclosure

預設顯示當下決策需要的內容；歷史、稽核、計分細節可展開。隱藏不是刪除，摘要數字必須可追到明細。
