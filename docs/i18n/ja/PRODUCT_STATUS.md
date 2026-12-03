# Taxo 製品状態

**Stable / Latest:** 10.27-r1。**Current Test:** 10.27-r4、正確な product source `10ee33ff66d8f79757ab40291ea7f709951421bb`、canonical assets 8 個、prerelease=true、publisher #47074674630 成功。Issue #553 の r4 保護は統合済みで、所有者の手動受入が引き続き必要です。

Taxo は人員/運転者、労働時間の計画/実績、ルート/運行票、命令、文書通信、安全教育/実習、車両/文書、STOIR、アナログタコグラフ、レポート、文書保存、バックアップ/復元を含みます。

統合文書カタログは各モジュール所有のファイルを第二の物理 DB を作らず表示します。OCR/AI は ANALYZE → PROPOSE → REVIEW → 明示的 APPLY のみで、自動 APPLY、黙示的マージ、物理再配置は行いません。

TCC 車両割当は many-to-many で、運用上の運転者↔車両割当とは別です。

## 10.27-r4 — 参加者編集ガード
- 役割/メモを保存する直前にアクティブな命令を再確認します。
- レジストリ選択変更後、古い編集ダイアログは以前の命令へ書き込めません。
- 追加/検索/編集/削除/再オープン/preview/DOCX/PDF/JPG/backup→restore の既存カバレッジは維持されます。
- DB/schema、plan/fact、storage、固定参加者 snapshot は変更しません。
- Stable は 10.27-r1 のままです。

## 10.27-r3
- 正確な release: `v10.27-r3`、START 1875/1875 + Windows/Win7/macOS + Defender/integrity PASS
- 所有者の明示承認までは Stable 10.27-r1 を維持
- UI: uk/en/de/es/fr/ko/ja/zh-CN
- 再起動後に適用される保存済み言語選択
- 保存される選択肢の display↔canonical マッピング
- Windows/Windows 7 インストーラー 8 言語
- 全プロジェクト言語の現行ドキュメント
- 明示的承認までは Stable 10.27-r1 を維持
