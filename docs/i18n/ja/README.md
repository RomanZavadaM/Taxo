# Taxo ドキュメント — 日本語

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-08:** **Stable/Latest = v10.29-r1**、正確なソースは `f91b204013de3eed8ce475dd88cfb422e39dffdf`、クリーンな名前の Stable アセットは 8 個です。**Current Test = v10.29-r3**、不変の正確なソースは `8aaf225787548759f9e2c31416a16d9e1c809159`、8 アセット、prerelease=true。START **1968/1968 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/整合性 PASS、publisher #48076529394 / run #153 SUCCESS。r3 は Issue #290 の小さな動作維持型の分割で、`monthly_shift_report_filename`、`_monthly_shift_print_cell`、`_split_month_days_a4` を `main.py` から `src/taxo/monthly_shift_values.py` へ移しました。`main.py` は 15,120 → 15,057 行です。UI、DB/schema、plan/fact、計算・レポート内容、storage/backup、公式帳票、ユーザーデータは変更されていません。Issues #164/#290/#556 は OPEN のままです。
<!-- TAXO_RELEASE_STATE_END -->

このツリーは Taxo の現在の日本語ドキュメントです。業務データの正規言語はウクライナ語のままで、ローカライズは表示だけを変更します。

- r5 は Issue #164 の UX 変更です。P-5、車両文書状態、勤務時間レポートで形式選択 + 1つの保存操作を使い、Control №340 の表記を統一します。
- r4 は Issue #290 のアーキテクチャのみの変更です。duration-value helper を `src/taxo/duration_values.py` に移し、`main.py` は 15,473 → 15,414 行になりました。動作とデータ契約は変更していません。
- r3 は Issue #290 のアーキテクチャのみの変更です。ルートスケジュール/時間ヘルパーを `src/taxo/route_schedule.py` に移し、`main.py` は 15,580 → 15,473 行になりました。動作、DB/schema、storage は変更していません。

## 現在のリリース状態
- **Stable / Latest:** **10.29-r1**、exact source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、変更なしの 8 assets、prerelease=false、GitHub Latest。Stable promotion #47826029577 SUCCESS。
- **Previous Stable / rollback:** 10.28-r3。
- r1 は準備済み DOCX の提案ファイル名から内部 snapshot ID を除き、読みやすい時刻 + 編集 revision を使用します。
- Issue #164 は広い UX/ファイル名作業のため OPEN、Issue #556 は手動 DPI/ナビゲーション確認のため OPEN です。
- 以前の Test: 10.28-r2.
## ガイド
- [クイックスタート](guides/QUICK_START.md)
- [ユーザーマニュアル](guides/USER_MANUAL.md)
- [管理とバックアップ](guides/ADMIN_GUIDE.md)
- [人員](guides/PERSONNEL_GUIDE.md)
- [レポート](guides/REPORTS_GUIDE.md)
- [運行と STOIR](guides/OPERATIONS_STOIR_GUIDE.md)
- [タコグラフ](guides/TACHOGRAPH_GUIDE.md)
- [トラブルシューティング](guides/TROUBLESHOOTING.md)

## システム
- [システム概要](SYSTEM_OVERVIEW.md)
- [データモデルと保存](DATA_MODEL_AND_STORAGE.md)
- [文書保存と AI 分類](DOCUMENT_STORAGE_AND_AI_CLASSIFICATION.md)
- [製品状態](PRODUCT_STATUS.md)
- [法務・著作権](LEGAL_AND_COPYRIGHT.md)

過去の WORKLOG、リリースノート、監査記録は正規の履歴として保持し、遡及的には翻訳しません。
