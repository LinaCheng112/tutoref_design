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
  └─< Round (initial/final/remedial) [Baseline/Open]
        ├─ SubmissionSnapshot >─ LessonPlanVersion
        ├─ RubricVersion
        ├─< ReviewAssignment >─ Member(驗收者)
        ├─< Review / ReviewResult
        └─ Publication / Announcement

LessonPlan
  └─< Version / Attachment / FinalArchiveVersion
```

`Round`、不可變送件快照、鎖定 rubric version、改派歷史、publication 與最終歸檔來源來自 v15/初始 Milestone Baseline。這不是資料庫 schema，也不表示全部仍適用。

## 已知規則

- 同一成員在同期不同家別應分成多筆顯示。`Baseline · SRC-US-01`
- 姓名可搜尋；成員篩選至少含期別（必填）、家別/角色（可複選）。`Baseline`
- 編輯成員時信箱不可編輯；姓名、各期家別與角色可編輯。`Baseline`
- 拿掉本期角色後不能參與驗收流程。`Confirmed · SRC-US-01`

## 需決策的關係

- 角色是否綁定 house membership，或獨立綁定 cycle？
- 同期多家時，驗收者角色是每家一份或全期一份？
- LessonPlan 的作者、家別、期別與版本模型為何？
- 前一期資料全部保存、停止寫入、舊驗收 UI 暫時隱藏；公開教案檢索及收藏保留。`Confirmed · SRC-F01-REVIEW`；未來回看模型仍待定。
- initial/final/補驗是同一種 Round 還是不同資料模型？
- assignment 是固定 A/B、可變集合，或由輪次設定？
- publication、announcement、notification 是否同 transaction/同狀態？
- current file、送件快照、總驗快照與最終歸檔版的權威順序？
