# F07 working 驗證

兩支腳本都在本機開啟 `../prototype.html`，不需要伺服器，也不連 dev 或正式站。需要 Python 的 `playwright` 套件和 Chrome／Chromium。如果瀏覽器不在預設位置，用 `CHROME_PATH` 指定路徑。

```bash
cd prototype/working/F07-initial-result-remedial-v1/validation
python3 flow_checks.py /tmp/f07-shots    # 實際點過 F07 流程，截圖存到指定資料夾
python3 smoke_checks.py                  # 每個示範進度 × 角色 × 頁面／分頁／步驟都開一次
```

## 2026-12-20 結果

- `flow_checks.py`：**57 / 57 Pass**，見 [flow-output.txt](flow-output.txt)。涵蓋 TC-F07-02–08：批次鎖定整批不寫入、解鎖理由必填、驗收者不重新開放、更正公告內容與對象、寄送失敗與重試、開啟補驗、補驗輪完整流程、第 1 輪資料不變、補送總驗，以及三個示範進度的狀態標示。
- `smoke_checks.py`：728 個畫面組合，0 個錯誤，見 [smoke-output.txt](smoke-output.txt)。

## 沒有驗證的範圍

- 後端的冪等、並行保護、交易一致性和真實 Email 寄送（M3-T2–T6）。原型只是單頁示範，寄送失敗是固定示範資料，重試一定成功。
- 窄畫面、鍵盤操作和螢幕閱讀器，沒有逐一走查。新元件沿用既有的按鈕、橫幅、表格和抽屜樣式。
- 真人試用。腳本 Pass 只代表畫面行為符合 spec，不代表好不好用；這要在第 4–5 步走查。
