# Taxo ドキュメント — 日本語

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-07:** **Stable/Latest = v10.29-r1**、exact product source `f91b204013de3eed8ce475dd88cfb422e39dffdf`、同じ 8 個の canonical assets。START **1949/1949 PASS**、Windows/Windows 7/macOS Intel+ARM SUCCESS、Defender/integrity PASS。Test publisher #47823128673 と Stable promotion publisher #47826029577 はともに SUCCESS。promotion は同じ tag/source/assets を再利用し、rebuild や tag move は行っていません。Previous Stable / rollback は **v10.28-r3**。r1 はトップレベルの **タイムシート / スケジュール / レポート**への直接入口を復元し、**従業員 → 登録 / 計画 / タイムシート / レポート**も追加経路として維持します。DB/schema、plan/fact、storage/backup、公式帳票は変更ありません。Issues #164/#556 は広範な手動 UX 受入れのため OPEN のままです。

> **Stable assets:** 公開済み 10.29-r1 ファイルは内部用 `candidate` 表記のない整理された名前を使用します。version/tag/product source は変更されず、パッケージの再ビルドも行っていません。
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
