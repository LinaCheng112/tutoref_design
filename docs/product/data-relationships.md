# 資料關係

這是設計用概念模型，不是資料庫 schema。

```text
Member (帳號)
  └─< Membership (某期的家別 × 角色，可多筆)
         >─ Cycle (期別)
         >─ House (家別)

Cycle
  ├─ Schedule
  ├─ AcceptanceCriteria
  ├─< LessonPlan
  └─< Round (initial/final/remedial) [F07 Confirmed scope; other Open]
        ├─ SubmissionSnapshot >─ LessonPlanVersion
        ├─ RubricVersion
        ├─< ReviewAssignment >─ Member(驗收者)
        ├─< Review / ReviewResult
        └─ Publication / Announcement

LessonPlan
  └─< Version / Attachment / FinalArchiveVersion
```

`Round`、快照與 publication 原來自 v15／初始 Milestone；本輪初驗多輪、不可變正式快照、首次初驗標準參照已依 F07／F04／F03 確認。改派歷史與最終歸檔的其他細節仍 Baseline/Open。這是概念關係，不是資料庫 schema。

## 已知規則

- 同一成員在同期不同家別應分成多筆顯示。`Baseline · SRC-US-01`
- 姓名可搜尋；成員篩選至少含期別（必填）、家別/角色（可複選）。`Baseline`
- 編輯成員時信箱不可編輯；姓名、各期家別與角色可編輯。`Baseline`
- 拿掉本期角色後不能參與驗收流程。`Confirmed · SRC-US-01`

## 需決策的關係

- 教案組長的跨家別身分已確認以「團本」呈現；其他角色與 house membership 的完整後端模型仍待工程對接。
- 同期多家時，驗收者角色是每家一份或全期一份？
- LessonPlan 的作者、家別、期別與版本模型為何？
- 前一期資料全部保存、停止寫入、舊驗收 UI 暫時隱藏；公開教案檢索及收藏保留。`Confirmed · SRC-F01-REVIEW`；未來回看模型仍待定。
- 初驗補驗是獨立的新 initial round、連結來源輪次並保留舊紀錄（Confirmed · F07-R10–R11）；更多補驗輪已由 DEC-F07-02 確認；各輪參照來源輪、首次初驗標準、不可變正式快照；實體 schema 與 M4 仍 Open。
- assignment 為可調整集合，至少 1 位、自動預設 2 位（Confirmed · F05-R8）；其他 schema 留工程設計。
- 初驗結果 publication 與公告須一起建立並避免重送重複（Confirmed · F07-R9）；通知派送與 transaction／重試狀態的後端設計仍需對接，不把單頁原型當已實作。
- 最新草稿不改已送快照，各輪正式快照為該輪驗收來源（Confirmed · F04-R9）；最終歸檔版優先序仍待 M4／M5。

## 團本範圍

`Confirmed · SRC-UI-COPY-20261219`：團本是成員 UI 的跨家別身分選項，僅教案組長可用；不建立新的教學家別，不列入教案家別與應交家數。這是產品概念補充，不要求以 House 實體儲存團本。來源與限制見 [F02](../features/F02-member-management.md)。
