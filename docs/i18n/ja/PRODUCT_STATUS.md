# Taxo 製品状態

**Stable / Latest:** 10.27-r4、正確な source `10ee33ff66d8f79757ab40291ea7f709951421bb`、8 assets、GitHub Latest。**Current Test:** 10.27-r5、正確な source `5555ec71fd1b08a01b68e0bc66e812448451933d`、8 assets、prerelease=true、publisher #47139184537 SUCCESS。

## 10.27-r5 — P-5 ファイル名の対象範囲
- アクティブのみ: `Табель_П5_YYYY-MM_активні-працівники.*`;
- 全従業員: `Табель_П5_YYYY-MM_усі-працівники.*`;
- 提案されるファイル名だけが変わり、P-5 内容、plan/fact、DB/storage/backup は変わりません;
- Issue #164 は広い UX ラインのため OPEN のままです。

## 10.27-r4 — 参加者編集の保護
- 役割/メモ保存直前にアクティブな命令を再確認します。
- レジストリ選択変更後、古い編集ダイアログは以前の命令へ書き込めません。
- 追加/検索/編集/削除/再オープン/preview/DOCX/PDF/JPG/backup→restore の既存カバレッジを維持します。
- DB/schema、plan/fact、storage、固定 participant snapshot の変更なし。
- Issue #553 は所有者の明示的受入後、completed として CLOSED です。

Taxo は人員/運転者、労働時間の計画/実績、ルート/運行票、命令、文書通信、安全教育/実習、車両/文書、STOIR、アナログタコグラフ、レポート、文書保存、バックアップ/復元を含みます。

統合文書カタログは各モジュール所有のファイルを第二の物理 DB を作らず表示します。OCR/AI は ANALYZE → PROPOSE → REVIEW → 明示的 APPLY のみです。

## ローカライズ
runtime UI と Windows/Windows 7 インストーラーは uk/en/de/es/fr/ko/ja/zh-CN をサポートします。ローカライズは表示専用で、保存された canonical 業務値、自由入力のユーザーデータ、公式ウクライナ語出力文書を暗黙に書き換えたり翻訳したりしません。
