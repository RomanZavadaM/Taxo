# Taxo ドキュメント — 日本語

<!-- TAXO_RELEASE_STATE_START -->
> **リリース状態 — 2026-12-04:** Stable/Latest は **v10.28-r3** です。Current Test は **v10.28-r4**、exact product source `2e08336a507d2599d666b3354870964e8a7f40df`、8 assets で、START 1918/1918、Windows/Windows 7/macOS Intel+ARM、Defender/integrity はすべて PASS です。r4 はアーキテクチャのみの変更で、duration-value helper を `src/taxo/duration_values.py` に移しました。ユーザー動作、DB/schema、plan/fact、storage/backup、ユーザーデータ、公式ウクライナ語出力は変更していません。
<!-- TAXO_RELEASE_STATE_END -->

このツリーは Taxo の現在の日本語ドキュメントです。業務データの正規言語はウクライナ語のままで、ローカライズは表示だけを変更します。

- r4 は Issue #290 のアーキテクチャのみの変更です。duration-value helper を `src/taxo/duration_values.py` に移し、`main.py` は 15,473 → 15,414 行になりました。動作とデータ契約は変更していません。
- r3 は Issue #290 のアーキテクチャのみの変更です。ルートスケジュール/時間ヘルパーを `src/taxo/route_schedule.py` に移し、`main.py` は 15,580 → 15,473 行になりました。動作、DB/schema、storage は変更していません。

## 現在のリリース状態
- **Stable / Latest:** 10.28-r3、exact source `18a3109524e5ca935d05e89f65baf6f9171d1747`、変更なしの 8 assets、prerelease=false、GitHub Latest。promotion #47406626938 SUCCESS。
- **Current Test:** Current Test は v10.28-r4、Stable/Latest は v10.28-r3 です。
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
