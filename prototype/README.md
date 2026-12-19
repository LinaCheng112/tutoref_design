# Prototype

## 結構

- `source/prototype_1123.html`：使用者提供的原始檔，完全不修改。
- `master/prototype_1123.html`：v1 啟動時的可執行基準；目前與 source byte-for-byte 相同。
- `working/<change-id>/`：每次變更的實驗版本，不直接蓋 master。

## 目前 baseline

- HTML title：`Tutoref Prototype v15`
- SHA-256：`45c7ee2dbd4e96151867468724e68d4a2a5c0620748670cc9d431789b1f72ad5`
- 原始位置：使用者提供的 `/Users/zhengyuling/Downloads/prototype_1123.html`
- 匯入日期：2026-12-13（Asia/Taipei）
- 狀態：`Baseline`，不是全體產品規則的 Confirmed source

Prototype 內含示範角色、示範進度與許多以註解標示的 D 編號/決議。這些有助於重現，但 promotion 前仍需依 [來源規則](../docs/collaboration/status-and-sources.md) 對應到正式決策紀錄。

## 開 working copy

目前 F01 討論版本：[F01 working v1](working/F01-cycle-management-v1/CHANGE.md)／[可操作 HTML](working/F01-cycle-management-v1/prototype.html)。它包含本輪 F01 規則與 UI 提案，仍非已接受的 master；日期規則與兩處文案已依本輪回答確認，內嵌教學已移除，工程整合與實際試用接受仍待驗證，見 CHANGE。只說「優化 F01」時先辨識這份 working，勿把 v15 master 當成最新提案。

複製 master 到 `working/<Fxx-topic>/`，並在同目錄新增 `CHANGE.md`（範圍、來源、Open、scenario/test IDs）。完成驗證前只分享 working 連結；通過 [promotion 門檻](../docs/collaboration/version-and-handoff.md) 才更新 master。
