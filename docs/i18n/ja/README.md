# Taxo ドキュメント — 日本語

このツリーは Taxo の現在の日本語ドキュメントです。業務データの正規言語はウクライナ語のままで、ローカライズは表示だけを変更します。

## 現在のバージョン
- **Stable / Latest:** 10.27-r4
- **Current Test:** 10.27-r10、正確な source `57a22e7a3456afb5763748b1daa9de6de986b0eb`、assets 8 個、prerelease=true、publisher #47354066832 SUCCESS
- r8 は Control №340 の提案 PDF ファイル名だけを `Контроль_340_YYYY-MM_<氏名>.pdf` に変更し、計算と PDF 内容は変わりません。
- Issue #164 はより広い UX/レポート名改善のため、Issue #556 は手動 DPI/ナビゲーション確認のため OPEN のままです。
- 以前の Test: 10.27-r8

- r9 は氏名がない単一従業員の簡易月間勤務表のファイル名フォールバックだけを `працівник-<人事番号>` または `працівник-<Taxo-ID>` に変更します。データと文書内容は変わりません。

- r10 は編集可能な準備済み DOCX コピーの提案ファイル名だけを、読みやすいウクライナ語 `копія-для-редагування` 名に変更します。文書内容と保存は変わりません。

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
