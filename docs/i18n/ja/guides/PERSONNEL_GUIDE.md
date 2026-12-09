# 人員管理

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-09:** **Stable/Latest = v10.29-r1**、正確なソースは `f91b204013de3eed8ce475dd88cfb422e39dffdf`、クリーンな名前の Stable アセットは 8 個です。**Current Test = v10.29-r6**、不変の正確なソースは `637356e7c5df694d68f4119e2231e696a8887308`、8 アセット、prerelease=true。START **1990/1990 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS、publisher #48389929945 / run #156 SUCCESS。r6 は Issue #290 の小さな動作維持型の分割で、`format_hours`、`_month_export_items`、`_default_export_day_type` を `main.py` から `src/taxo/report_export_values.py` へ移しました。`main.py` は 15,018 → 15,004 行です。UI、DB/schema、plan/fact、計算・レポート内容、storage/backup、公式帳票、ユーザーデータは変更されていません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->



## Stable 10.29-r1 — 更新

- Stable/Latest は **v10.29-r1**、exact product source は `f91b204013de3eed8ce475dd88cfb422e39dffdf`、canonical asset は 8 個です。
- トップレベルの直接入口 **タイムシート / スケジュール / レポート**を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**は追加経路として維持します。
- 公開済み Stable パッケージは内部用 `candidate` 表記のない `Taxo_v10_29_r1_...` 名を使用します。7 個の ZIP/EXE/START asset は再ビルドせず同じ asset ID/SHA-256 を維持し、checksum manifest のみ新しいファイル名に合わせて更新しました。
- Workspace データは release に含まれません。更新前に backup を作成してください。10.29-r1 ではデータ移行は不要です。
