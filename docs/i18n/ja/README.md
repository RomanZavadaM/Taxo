# Taxo ドキュメント — 日本語

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-05:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r7**、exact product source `3395ca9bdc08f9c9c5f332912d53664323b1e6c3`、8 assets で、START 1929/1929、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS、publisher #47552575001 SUCCESS です。r7 は **「セクション」** メニューを人事 navigation と統一します。通常 navigation には **「従業員」** → 登録 の canonical route だけを残し、重複した **「勤務表」** と **「運転者スケジュール」** の section entry はこのメニューからのみ削除します。legacy/core/service route と実機能は従業員/compatibility route 経由で保持されます。DB/schema、plan/fact、計算、storage/backup、レポート内容、ファイル名 helper、公式フォームは変更していません。
<!-- TAXO_RELEASE_STATE_END -->

このツリーは Taxo の現在の日本語ドキュメントです。業務データの正規言語はウクライナ語のままで、ローカライズは表示だけを変更します。

- r5 は Issue #164 の UX 変更です。P-5、車両文書状態、勤務時間レポートで形式選択 + 1つの保存操作を使い、Control №340 の表記を統一します。
- r4 は Issue #290 のアーキテクチャのみの変更です。duration-value helper を `src/taxo/duration_values.py` に移し、`main.py` は 15,473 → 15,414 行になりました。動作とデータ契約は変更していません。
- r3 は Issue #290 のアーキテクチャのみの変更です。ルートスケジュール/時間ヘルパーを `src/taxo/route_schedule.py` に移し、`main.py` は 15,580 → 15,473 行になりました。動作、DB/schema、storage は変更していません。

## 現在のリリース状態
- **Stable / Latest:** 10.28-r3、exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`、変更なしの 8 assets、prerelease=false、GitHub Latest。promotion #47406626938 SUCCESS。
- **Current Test:** v10.28-r6、exact source `b67b9b5a1019d84afdb2fa5533aa712003bd3b6c`、8 assets、prerelease=true。START 1924/1924 + platform/security PASS、publisher #47541771131 SUCCESS。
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
