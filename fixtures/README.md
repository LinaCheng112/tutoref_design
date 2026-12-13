# 受控 fixtures

`scenarios.json` 是設計/驗證用假資料，不是後端 seed schema。固定 ID 讓不同人與 AI 能重現同一情境；姓名、email、內容全是虛構，不從 dev/prod 複製。

## 使用規則

- 修改既有 fixture 會影響回歸；優先新增 scenario，不偷改預期語意。
- fixture 只描述資料，不替 Open decision 指定結果。
- 多家、多角色、零角色、待認領、已改派、未送出與錯誤狀態都要有代表。
- 真實資料只能用匿名化衍生特徵，不提交原值。

載入時先選 `scenarioId`，再依 `actorId` 與 `phase` 走 [scenario matrix](../docs/validation/scenario-matrix.md)。
