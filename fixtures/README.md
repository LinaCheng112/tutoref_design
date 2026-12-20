# 受控 fixtures

`scenarios.json` 是設計/驗證用假資料，不是後端 seed schema。固定 ID 讓不同人與 AI 能重現同一情境；姓名、email、內容全是虛構，不從 dev/prod 複製。

## 使用規則

- 修改既有 fixture 會影響回歸；優先新增 scenario，不偷改預期語意。
- fixture 只描述資料，不替 Open decision 指定結果。
- 多家、多角色、零角色、待認領、已改派、未送出與錯誤狀態都要有代表。
- 真實資料只能用匿名化衍生特徵，不提交原值。

先從 [scenario matrix](../docs/validation/scenario-matrix.md) 選情境，用 ID 對照 `scenarios.json` 的 `scenarios`。依 `actors` 找操作者，依 `focus` 找本次要用的成員、教案或指派。驗收輪次可從指派的 `round` 確認。

F02 試行使用 `S02-04A`（無既有指派）與 `S02-04B`（有未完成指派）。JSON 可直接用於文字走查。若在 HTML prototype 裡實測，先確認或建立相同前置條件，再記錄使用的版本與資料。

F01 working 的團本案例沿用 master 的合成名單，在工作副本中將組長阿凱改為團本身分；不修改 master seed、不把團本加入真實教學家別。新增同人團本／電光雙身分與不合法角色案例在 [polish-checks.js](../prototype/working/F01-cycle-management-v1/validation/polish-checks.js)；這些是新增情境，不改 F02-B 未決的預期。

本次對齊：previous cycle 名稱修正為 26 夏（current 為 27 冬）；組長保留 houseId=null，另註 scope=團本，不新增教學家別、不改既有 scenario ID。這是設計 fixture 的可讀標記，不是後端 schema 定案。

## F07 可執行情境

F07 使用 working HTML 內的固定 seed；根目錄 JSON 的 F07 scenario 只索引前置與建立方式，**不會自動匯入 HTML**。由 URL `?scenario=result`／`final`／`done` 載入既有情境，`decisions_checks.py` 再建立更正中、追加、第 3／4 輪及重試仍失敗情境。全部是假資料，測試時鐘由腳本覆寫，產品時鐘不固定。見 [案例](../docs/validation/test-cases.md#dec-f07-02-跨功能回歸)。
