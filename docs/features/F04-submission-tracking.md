# F04 教案與繳交進度

**目的**：讓教案組長掌握各家繳交進度與缺交名單，讓相關角色找到需要處理的教案。

## F01 聯動（Confirmed，僅列明範圍）

缺任一截止時間不得開放驗收相關上傳／換檔／送件；四項必須完整一起儲存且嚴格依序。依電腦時間到達各輪送件截止分鐘即停止該輪上傳、換檔、送件。團本是組長身分，不加入教案家別或應交家數。提醒涵蓋已存在的應交未交教案，不代表缺交名冊功能已定案。 來源：[F01-R3–R20](F01-cycle-management.md)；團本見 [F02-R13](F02-member-management.md)。其餘仍保留以下 Baseline/Open。

## 規則

| ID | 規則 | 狀態/來源 |
|---|---|---|
| F04-R1 | 教案組長可查看待驗收教案清單 | Baseline · US-08 / SRC-US-01 |
| F04-R2 | 可確認各家繳交進度與缺交名單 | Baseline · US-08 / SRC-US-01 |
| F04-R3 | 初驗／總驗送件截止依 F01；遲交例外、補交、撤回與版本 | 部分 Confirmed；其餘 Open |
| F04-R4 | 「待驗收」與「已繳交」是否同義 | Open |
| F04-R5 | v15 由家長決定本輪納入/不參與並送出；納入 0 份不能送；送出後納入項目鎖定且顯示送出版本 | Baseline · SRC-CHANGELOG-V15 |
| F04-R6 | v15 不做缺交登記/缺交狀態；最初 Milestone 要求家長標缺交、管理者看缺交 | Open conflict · SRC-CHANGELOG-V15 / SRC-MILESTONE-INITIAL |
| F04-R7 | v15 規則：初驗送出後新增的教案本期不進驗收，總驗只收初驗送驗過的教案 | Baseline/decision claim · SRC-CHANGELOG-V15 / SRC-PROT-1123；需補原決策紀錄 |
| F04-R8 | 初始 Milestone 以不可變正式送件快照作為後續分配來源 | Historical Baseline · SRC-MILESTONE-INITIAL |

## Functional flow

目前期別 → 看整體/各家摘要 → 篩選狀態 → 開啟教案或缺交對象。摘要與清單的計數口徑必須一致並可解釋。

## States / edge cases

未建立、未繳、已繳、待驗收、逾期、退回、免繳等狀態均需業務確認，不可由名稱直接實作。另需考慮同期多家、同一教案多作者及計數重複。

## Acceptance examples

- 使用者可從摘要追到組成該數字的清單。
- 空清單說明「沒有資料」或「目前篩選無結果」，不混為一談。
- 缺交口徑與截止時間可在 spec/test 找到。

## Open decisions

教案單位與共同作者、完整狀態機、截止後例外與補驗時程、是否保留缺交能力、快照/鎖定邊界、晚新增規則、家別權限、家長送錯的退回方式。
