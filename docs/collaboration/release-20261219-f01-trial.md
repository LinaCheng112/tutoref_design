# 2026-12-19 F01 試用後交付

本輪提交至既有分支 `docs/mentor-prototype-first`；不合併 main、不 promotion prototype master。Commit／push 實際結果由 Git 紀錄及交付回報查核，不將本檔自身 commit hash 寫入本檔。

## 變更與來源

- [F01](../features/F01-cycle-management.md)：四項截止一起儲存、嚴格依序；採使用者明選的電腦時間 B，到達截止分鐘即關閉操作。調整會立即關閉時先確認；已保存資料與舊期遭拒表單輸入保留。來源為 [F01 整批回答與補充](../sources/F01-review-20261219.md)。DQ-003 產品規則已 Confirmed。
- [F02-R13](../features/F02-member-management.md)：教案組長是跨家別角色，團本僅供此角色，其他角色使用一般家別；團本不計入教案家數。來源為 [試用回饋](../sources/prototype-copy-review-20261219.md)。
- [working prototype](../../prototype/working/F01-cycle-management-v1/prototype.html)：63 筆全頁文案刪減，另精簡開期確認，移除驚嘆號教學及內部註記；F01 回用共用卡片／按鈕／警告 pattern。不是刪掉產品規則，也不是確認其他 Baseline/Open 行為。詳見 [審查](../ui/prototype-copy-review.md) 與 [CHANGE](../../prototype/working/F01-cycle-management-v1/CHANGE.md)。
- [四個 skills](../../skills/README.md)：保留 Mentor／Designer 必讀原則 Markdown；強化簡潔第一版、共用樣式、情境／結果成熟度，以及同步歷史教學的規則。教學與內部討論不再放入 prototype。
- [團隊 HTML 教學](team-guide.html)：從原本只存在本機 outputs 的教學整理進 repo；通用填空提示、簡單流程圖、收合的 F01 全流程與 F02 未決案例、repo／skill 地圖。連結採同一 checkout 的相對路徑，不指向尚未更新的 main。

## 驗證證據

- [polish-results.json](../../prototype/working/F01-cycle-management-v1/validation/polish-results.json)：87/87 Pass，runtime errors 為 0。另有 13 routes、7 階段與角色的 413 次頁面巡覽；不等於 413 個完整業務任務。
- [驗證執行方法](../../prototype/working/F01-cycle-management-v1/validation/README.md)；41 項舊結果、59 項上一輪結果保留為歷史，不混用為現行驗收。
- 已檢視桌面與真正 390×844 viewport 的開期 modal、桌面團本表單。窄畫面對話框 x=24、width=342、right=366，沒有裁切；不是完整輔助科技／易用性驗收。
- Source／master SHA-256 均維持 `45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5`。
- [團隊教學互動結果](validation/team-guide-results.json)：11/11 Pass，涵蓋步驟導覽、收合範例、複製提示及無剪貼簿時的文字選取備援；未寫入真實剪貼簿。可用 `python3 docs/collaboration/validation/prepare-guide-checks.py /tmp/team-guide-checks.html` 產生檢查頁，再以本機 Chrome 開啟。
- 四個 skills 與 agents metadata 以 Ruby YAML 驗證通過；標準 quick_validate.py 因環境缺 PyYAML 未能執行，未宣稱該驗證通過。生成小百科／Markdown 無差異；402 個本機文件／HTML anchor 參照及 git diff --check 通過。

## 未決與限制

- DQ-005 維持 Open，F02-B 產品驗收 Blocked；團本調整不處理移除最後角色的既有指派處置。
- F01 的後端交易、跨使用者切期、跨裝置時間資料、永久保存、失敗回復、歸檔 script 尚未實作／驗證。電腦時鐘不準會影響 B 判斷，不暗改成伺服器時間。
- 原型使用假資料，沒有真實發信／解析上傳內容，沒有測試站／正式站寫入。畫面仍屬 working，需要團隊實際操作接受。
- 本輪不改 `.DS_Store`、不提交私鑰／原始 PDF，不變動其他分支與 main。

## 團隊下一步

先開團隊 HTML 教學找目前步驟；要接著優化可說「請用最新 F01 與 working，繼續處理＿＿」。AI 不重問已確認規則，不要求成員先準備大量 prompt 資訊。每週投入 2–3 小時，未決事項集中帶到雙週會議。
