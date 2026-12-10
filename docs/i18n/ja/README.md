# Taxo ドキュメント — 日本語

<!-- TAXO_RELEASE_STATE_START -->
- **Stable / Latest:** **10.29-r8**、不変の正確なソース `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、クリーンな Stable アセット 8 個、prerelease=false、GitHub Latest。Stable promotion #48631111429 / run #159 SUCCESS。
<!-- TAXO_RELEASE_STATE_END -->

このツリーは Taxo の現在の日本語ドキュメントです。業務データの正規言語はウクライナ語のままで、ローカライズは表示だけを変更します。

- r5 は Issue #164 の UX 変更です。P-5、車両文書状態、勤務時間レポートで形式選択 + 1つの保存操作を使い、Control №340 の表記を統一します。
- r4 は Issue #290 のアーキテクチャのみの変更です。duration-value helper を `src/taxo/duration_values.py` に移し、`main.py` は 15,473 → 15,414 行になりました。動作とデータ契約は変更していません。
- r3 は Issue #290 のアーキテクチャのみの変更です。ルートスケジュール/時間ヘルパーを `src/taxo/route_schedule.py` に移し、`main.py` は 15,580 → 15,473 行になりました。動作、DB/schema、storage は変更していません。

## 現在のリリース状態
- **Stable / Latest:** **10.29-r8**、不変の正確なソース `7b0138dd6fa384024a6400bba85aa05b76d5ecc0`、クリーンな Stable アセット 8 個、prerelease=false、GitHub Latest。Stable promotion #48631111429 / run #159 SUCCESS。
- **以前の Stable / rollback:** 10.29-r1。
- r1 は準備済み DOCX の提案ファイル名から内部 snapshot ID を除き、読みやすい時刻 + 編集 revision を使用します。
- Issue #164 は広い UX/ファイル名作業のため OPEN、Issue #556 は手動 DPI/ナビゲーション確認のため OPEN です。
- **Current Test:** Stable 10.29-r8 より新しいテスト版はありません。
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
